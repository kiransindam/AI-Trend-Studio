import logging,json
from datetime import datetime,timezone
from pathlib import Path
from collections import Counter,defaultdict
from dotenv import load_dotenv
from .sources import collect
from .dedupe import dedupe
from .llm import generate
from .render import render
ROOT=Path(__file__).resolve().parent.parent
def main():
    load_dotenv(ROOT/'.env'); logging.basicConfig(level=logging.INFO,format='%(levelname)s %(message)s')
    now=datetime.now(timezone.utc); out=ROOT/'output'; out.mkdir(exist_ok=True)
    raw=collect(now); (out/'raw_news.json').write_text(json.dumps([x.model_dump(mode='json') for x in raw],indent=2),encoding='utf-8')
    print('Source counts:',dict(Counter(x.source for x in raw)))
    groups=defaultdict(list)
    for x in dedupe(raw): groups[x.source].append(x)
    items=[]
    while any(groups.values()) and len(items)<60:
        for g in groups.values():
            if g and len(items)<60: items.append(g.pop(0))
    if not items: raise RuntimeError('No recent news collected')
    d=generate(items); path,words=render(d,items,now,out); print(path,words,'words')
    if not 600<=words<=900: logging.warning('Report outside target word count; review before submission')
if __name__=='__main__': main()
