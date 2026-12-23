from urllib.parse import urlsplit,parse_qsl,urlencode
from rapidfuzz.fuzz import ratio
def canonical(url):
    p=urlsplit(str(url)); q=sorted((k,v) for k,v in parse_qsl(p.query) if not k.startswith('utm_') and k not in ('fbclid','gclid'))
    return p.netloc.lower()+p.path.rstrip('/')+('?'+urlencode(q) if q else '')
def dedupe(items):
    out=[]; seen=set()
    for x in sorted(items,key=lambda x:x.published,reverse=True):
        key=(canonical(x.url),x.source)
        if key in seen or any(x.source==y.source and ratio(x.title.lower(),y.title.lower())>=95 for y in out): continue
        seen.add(key); out.append(x)
    return out
