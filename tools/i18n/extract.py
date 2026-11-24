import re,glob,json,sys
from html.parser import HTMLParser
CY=re.compile('[А-Яа-яЁё]')
order=[]
seen=set()
def add(v):
    if v not in seen: seen.add(v); order.append(v)
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=False); s.skip=0
    def handle_starttag(s,t,a):
        if t in('script','style'): s.skip+=1
        for k,v in a:
            if k in('alt','title','placeholder','aria-label','content','value') and v and CY.search(v): add(v)
    def handle_startendtag(s,t,a): s.handle_starttag(t,a); 
    def handle_endtag(s,t):
        if t in('script','style'): s.skip-=1
    def handle_data(s,d):
        d=d.strip()
        if not s.skip and d and CY.search(d): add(d)
pages=['index','procurement','finance','construction','ecosystem','solutions','vector1','integrations','partners','pilot','thanks']
for p in pages:
    P().feed(open(f'site/{p}.html').read())
json.dump(order,open('i18n/ru.json','w'),ensure_ascii=False,indent=0)
print(len(order))
