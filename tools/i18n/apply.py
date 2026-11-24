import re,json,sys,os,shutil
SRC,OUT=sys.argv[1],sys.argv[2]
base=os.path.dirname(os.path.abspath(__file__))
ru=json.load(open(f'{base}/ru.json'))
def load(l):
    d={}
    for line in open(f'{base}/{l}.txt'):
        line=line.rstrip('\n')
        if not line: continue
        i,t=line.split('|',1); d[int(i)]=t
    assert sorted(d)==list(range(len(ru))),(l,len(d),len(ru))
    return {ru[i]:d[i] for i in d}
T={'en':load('en'),'zh':load('zh'),'he':load('he')}
LANGS=[('ru','RU',''),('en','EN','en/'),('zh','中文','zh/'),('he','עברית','he/')]
CSS='''
/* language switcher */
.lang{display:flex;gap:2px;font-size:13px;font-weight:700}
.lang a{text-decoration:none;color:var(--ink2);padding:6px 7px;border-radius:7px}
.lang a.on{background:#eceff5;color:var(--ink)}
:lang(zh) body,body:lang(zh){font-family:Manrope,"PingFang SC","Hiragino Sans GB","Microsoft YaHei","Noto Sans SC",system-ui,sans-serif}
@media (max-width:1180px){.lang{margin-inline-start:auto}.burger{margin-left:6px}}
/* RTL (Hebrew) */
[dir=rtl] body{font-family:Heebo,Manrope,system-ui,sans-serif}
[dir=rtl] .hero-vis .screen{left:auto;right:-48px}
[dir=rtl] .principles-mini span::before{margin-right:0;margin-left:6px}
[dir=rtl] .card .more::after{content:" ←"}
[dir=rtl] .list li{padding:10px 30px 10px 0}
[dir=rtl] .list li::before{left:auto;right:4px}
[dir=rtl] .tbl th,[dir=rtl] th{text-align:right}
[dir=rtl] summary::after{float:left}
@media (max-width:1180px){[dir=rtl] .burger{margin-left:0;margin-right:6px}[dir=rtl] .hero-vis .screen{right:-8px;left:auto}}
.lang a[hreflang=he]{font-family:Heebo,system-ui,sans-serif}
.logo,.lang a,.hdr .btn{white-space:nowrap}
.hdr .wrap{gap:14px}.lang a{padding:6px 5px}.nav a{padding:8px 7px}
@media (max-width:1340px){
  .nav{display:none;position:absolute;top:64px;left:0;right:0;background:#fff;flex-direction:column;padding:12px 16px;border-bottom:1px solid var(--line)}
  .nav.open{display:flex}
  .burger{display:block;margin-left:6px}
  .lang{margin-inline-start:auto}
  [dir=rtl] .burger{margin-left:0;margin-right:6px}
}
@media (max-width:1180px){.hdr .btn{display:none}}
'''
pages=[f for f in os.listdir(SRC) if f.endswith('.html')]
if os.path.exists(OUT): shutil.rmtree(OUT)
shutil.copytree(SRC,OUT)
open(f'{OUT}/style.css','a').write(CSS)
miss={}
def switcher(cur,fn,prefix_up):
    out=[]
    for code,label,sub in LANGS:
        href=prefix_up+sub+fn
        out.append(f'<a href="{href}" hreflang="{code}"{" class=on" if code==cur else ""}>{label}</a>')
    return '<div class="lang">'+''.join(out)+'</div>'
def alternates(fn):
    return ''.join(f'<link rel="alternate" hreflang="{c}" href="/{s}{fn}">' for c,_,s in LANGS)
for fn in pages:
    html=open(f'{SRC}/{fn}').read()
    for code,_,sub in LANGS:
        h=html
        up='../' if sub else ''
        if code!='ru':
            d=T[code]
            def txt(m):
                raw=m.group(1); s=raw.strip()
                if s in d: return '>'+raw.replace(s,d[s])+'<'
                if re.search('[А-Яа-яЁё]',s): miss[s]=fn
                return m.group(0)
            h=re.sub(r'>([^<]+)<',txt,h)
            def att(m):
                v=m.group(2)
                if v in d: return f'{m.group(1)}="{d[v]}"'
                if re.search('[А-Яа-яЁё]',v): miss[v]=fn
                return m.group(0)
            h=re.sub(r'\b(alt|title|placeholder|aria-label|content|value)="([^"]*)"',att,h)
            h=h.replace('<html lang="ru">','<html lang="he" dir="rtl">' if code=='he' else f'<html lang="{"zh-Hans" if code=="zh" else code}">')
            if code=='he':
                h=h.replace('→','←').replace('family=Manrope:','family=Heebo:wght@400;500;700;800&family=Manrope:')
            h=h.replace('href="style.css"','href="../style.css"').replace('src="img/','src="../img/')
        h=h.replace('<button class="burger"',switcher(code,fn,up)+'<button class="burger"',1)
        h=h.replace('</head>',alternates(fn)+'</head>',1)
        os.makedirs(f'{OUT}/{sub}',exist_ok=True)
        open(f'{OUT}/{sub}{fn}','w').write(h)
print('pages',len(pages),'missing',len(miss))
for k,v in list(miss.items())[:20]: print(v,'|',k)
