"""Make /en/ and /he/ copies of the RU site in OUT, add a RU/EN/HE switcher to all pages.
Usage: python3 tools/i18n.py out   (run after build2.py)"""
import re,glob,json,os,sys
from bs4 import BeautifulSoup, NavigableString, Comment
OUT=sys.argv[1] if len(sys.argv)>1 else 'out'
D=json.load(open(os.path.join(os.path.dirname(__file__),'i18n_dict.json')))
CYR=re.compile('[А-Яа-яЁё]')
ATTRS=('alt','title','aria-label','placeholder','content','aria-roledescription','value','data-label')
KEEP=re.compile(r'^(https?:|//|#|mailto:|tel:|data:|[\w-]+\.html(#.*)?$)')
LANGS=[('ru','RU',''),('en','EN','en/'),('he','HE','he/')]
HEEBO='<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;600;700;800&display=swap" rel="stylesheet">'

def switcher(cur,page,prefix):
    a=[]
    for code,lab,sub in LANGS:
        href=prefix+sub+page
        cls=' class="on" aria-current="true"' if code==cur else ''
        a.append(f'<a href="{href}" hreflang="{code}" lang="{code}"{cls}>{lab}</a>')
    return '<div class="lng">'+''.join(a)+'</div>'

def add_switch(soup,cur,page,prefix):
    nav=soup.find('nav',id='nav')
    if nav and not soup.find('div',class_='lng'):
        nav.insert_after(BeautifulSoup(switcher(cur,page,prefix),'html.parser'))

missing=set()
def tr(soup,k):
    for t in soup.find_all(string=True):
        if isinstance(t,Comment) or t.parent.name in ('script','style'): continue
        s=str(t); st=s.strip()
        if st and CYR.search(st):
            if st in D:
                lead=s[:len(s)-len(s.lstrip())]; trail=s[len(s.rstrip()):]
                t.replace_with(NavigableString(lead+D[st][k]+trail))
            else: missing.add(st)
    for el in soup.find_all(True):
        for a in ATTRS:
            v=el.get(a)
            if isinstance(v,str) and CYR.search(v):
                if v.strip() in D: el[a]=D[v.strip()][k]
                else: missing.add(v.strip())
        for a in ('href','src','action'):
            v=el.get(a)
            if isinstance(v,str) and not KEEP.match(v): el[a]='../'+v

pages=sorted(p for p in glob.glob(os.path.join(OUT,'*.html')))
for code,lab,sub in LANGS[1:]:
    os.makedirs(os.path.join(OUT,sub),exist_ok=True)
for p in pages:
    page=os.path.basename(p); src=open(p,encoding='utf-8').read()
    for code,lab,sub in LANGS[1:]:
        soup=BeautifulSoup(src,'html.parser')
        tr(soup,0 if code=='en' else 1)
        h=soup.find('html')
        if h: h['lang']=code
        if h and code=='he':
            h['dir']='rtl'
            soup.head.append(BeautifulSoup(HEEBO,'html.parser'))
        add_switch(soup,code,page,'../')
        open(os.path.join(OUT,sub,page),'w',encoding='utf-8').write(str(soup))
    ru=BeautifulSoup(src,'html.parser'); add_switch(ru,'ru',page,'')
    open(p,'w',encoding='utf-8').write(str(ru))
left=[f for code,lab,sub in LANGS[1:] for f in glob.glob(os.path.join(OUT,sub,'*.html')) if CYR.search(re.sub(r'<script.*?</script>','',open(f,encoding='utf-8').read(),flags=re.S))]
print('pages',len(pages),'missing',len(missing),'files with cyrillic',left)
for m in sorted(missing): print('MISSING:',m[:120])
