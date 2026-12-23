from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
def score(s,items): return s.impact+s.novelty+s.evidence-s.hype+min(1,.5*(len({items[i].source for i in s.ids})-1))
def render(d,items,now,out):
    from datetime import timedelta
    lines=[f'# Weekly AI Engineering Digest — {now.date()}','',f'Period: {(now-timedelta(days=7)).isoformat()} to {now.isoformat()}','','## Executive TL;DR']+['- '+x for x in d.tldr]
    if len(d.stories)<7 or d.tool_id is None or len({x.source for x in items})<3: lines+=['','**Limited coverage: insufficient stories, sources or tool evidence.**']
    lines+=['','## Top stories']
    for n,s in enumerate(sorted(d.stories,key=lambda s:score(s,items),reverse=True),1):
        lines+=['',f'### {n}. {s.headline}',f'**What happened:** {s.what_happened}',f'**Why it matters:** {s.why_it_matters}',f'**Score:** {score(s,items):g}/11 — {s.reason}','Sources: '+ ' | '.join(f'[{items[i].source}]({items[i].url})' for i in s.ids)]
    lines+=['','## Tool or Repo of the Week']
    if d.tool_id is not None:
        x=items[d.tool_id]; lines += [f'[{x.title}]({x.url})',x.snippet[:350]]
    else: lines+=['No verified tool selected this week.']
    text='\n\n'.join(lines); path=out/f'weekly_digest_{now.date()}.md'; path.write_text(text,encoding='utf-8')
    styles=getSampleStyleSheet(); styles['BodyText'].fontSize=9; styles['BodyText'].leading=11
    flow=[Paragraph(escape(x),styles['Heading2'] if x.startswith('#') else styles['BodyText']) for x in lines if x]
    SimpleDocTemplate(str(path.with_suffix('.pdf')),pagesize=A4).build(flow)
    return path,len(text.split())
