import logging, re, time, threading
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from calendar import timegm
import requests, feedparser
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from .models import RawItem
log=logging.getLogger(__name__)
local=threading.local()
def get(url,**kw):
    if not hasattr(local,'session'):
        local.session=requests.Session()
        local.session.headers['User-Agent']='StudentAIWeeklyDigest/1.0'
        local.session.mount('https://',HTTPAdapter(max_retries=Retry(total=1,backoff_factor=.5,status_forcelist=[429,500,502,503,504],respect_retry_after_header=False)))
    r=local.session.get(url,timeout=10,**kw); r.raise_for_status(); return r
def item(title,url,source,date,snippet=''):
    return RawItem(title=str(title)[:500],url=url,source=source,published=date,snippet=re.sub(r'<[^>]+>',' ',str(snippet or ''))[:5000])
def rss(url,source):
    for e in feedparser.parse(get(url).content).entries:
        try:
            yield item(e.title,e.link,source,datetime.fromtimestamp(timegm(e.published_parsed),timezone.utc),e.get('media_description',e.get('summary','')))
        except Exception as ex: log.warning('RSS item skipped: %s',type(ex).__name__)
def hn(start):
    for q in ['LLM','AI agents','machine learning','inference']:
        try:
            for h in get('https://hn.algolia.com/api/v1/search',params={'query':q,'tags':'story','numericFilters':f'created_at_i>={int(start.timestamp())},points>=5','hitsPerPage':25}).json()['hits']:
                yield item(h['title'],h.get('url') or 'https://news.ycombinator.com/item?id='+h['objectID'],'hackernews',h['created_at'],h.get('story_text') or '')
        except Exception as ex: log.warning('HN: %s',type(ex).__name__)
def papers(now):
    for i in range(8):
        try:
            for e in get('https://huggingface.co/api/daily_papers',params={'date':(now-timedelta(days=i)).date().isoformat()}).json():
                p=e['paper']; yield item(p['title'],'https://huggingface.co/papers/'+p['id'],'research',p['publishedAt'],p.get('summary'))
        except Exception as ex: log.warning('Papers: %s',type(ex).__name__)
def social():
    from ddgs import DDGS
    for q in ['site:linkedin.com/posts AI model release','AI engineering open source model announcement']:
        try:
            for e in DDGS(timeout=20).news(q,timelimit='w',max_results=10):
                try: yield item(e['title'],e['url'],'social',e['date'],e.get('body'))
                except Exception: continue
        except Exception as ex: log.warning('Social: %s',type(ex).__name__)
def github():
    for repo in ['vllm-project/vllm','ollama/ollama','huggingface/transformers','langchain-ai/langgraph']:
        try:
            for e in get('https://api.github.com/repos/'+repo+'/releases',params={'per_page':5}).json():
                if not e['draft']: yield item(repo+' '+e['tag_name'],e['html_url'],'github',e['published_at'],e.get('body'))
        except Exception as ex: log.warning('GitHub: %s',type(ex).__name__)
def collect(now):
    start=now-timedelta(days=7); jobs=[]
    for cid in ['UCcIXc5mJsHVYTZR1maL5l9w','UCP7jMXSY2xbc3KCAE0MHQ-A','UCZHmQk67mSJgfCCTn7xBfew','UCNJ1Ymd5yFuUPtn21xtRbbw']:
        jobs.append(('youtube',lambda cid=cid:rss('https://www.youtube.com/feeds/videos.xml?channel_id='+cid,'youtube')))
    for url in ['https://openai.com/news/rss.xml','https://deepmind.google/blog/rss.xml','https://huggingface.co/blog/feed.xml','https://blog.google/technology/ai/rss/']:
        jobs.append(('blog',lambda url=url:rss(url,'blog')))
    jobs += [('hn',lambda:hn(start)),('papers',lambda:papers(now)),('social',social),('github',github)]
    def run(job):
        name,fn=job; out=[]
        try:
            for x in fn():
                if start<=x.published<=now: out.append(x)
            log.info('%s: %d recent items',name,len(out))
        except Exception as ex: log.warning('%s failed: %s',name,type(ex).__name__)
        return out
    with ThreadPoolExecutor(max_workers=8) as pool:
        return [x for batch in pool.map(run,jobs) for x in batch]
