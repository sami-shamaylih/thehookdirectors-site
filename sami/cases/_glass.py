# Puts every case study into the portfolio's look: links glass.css, sets the brand colour, lifts the name to one big line on top.
import re,glob,html,io
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
f=TTFont('../arch.woff2');f=instantiateVariableFont(f,{'wdth':62,'wght':900});cm=f.getBestCmap();hm=f['hmtx'];U=f['head'].unitsPerEm
em=lambda t:sum(hm[cm.get(ord(c),cm[ord('N')])][0] for c in t.upper())/U
B={'cairo-amman-bank':'#1f8a80','arabian-odyssey':'#8a5a2a','film-arabian-odyssey':'#8a5a2a','startup-project':'#6b5a1c','wadi-rum':'#a03f1c','sound-portrait':'#a8692c','usaid-mercy-corps':'#33527a','kuluud-pharmacy':'#2f6d57','hive-fit-nation':'#8f5a12','sheen':'#6e3f1a','tasdeer':'#37506a','s-clinic':'#7d5a50','theqapp':'#a32a40','film-hook-directors':'#1f3358','film-ctrl-plus':'#173f86','film-ctrl-plus-relay':'#0f5a5c','film-mrs-quilty':'#74202f','film-corner-market':'#245a3a','film-cash-offer':'#7a4a22','film-pauseai':'#7a1520','pauseai':'#0b4a64','sadhana':'#4b3f72','martech-saudi':'#1f3f95','tajroba':'#a8352c','farah':'#94611c','hairball-tonight':'#8a4a1c','connected':'#2f5468','how-i-deliver':'#1f8a80','luminescent-tales':'#1d5f74','base360':'#2446b8','couch-shift':'#a82a62'}
for p in sorted(glob.glob('*.html')):
    k=p[:-5];s=open(p).read()
    if 'glass.css' in s:continue
    m=re.search(r'<h1[^>]*>(.*?)</h1>',s,re.S);t=html.unescape(re.sub('<[^>]+>',' ',m.group(1)));t=re.sub(r'\s+',' ',t).strip()
    w=t.split(' ');best=[t]
    if len(t)>9 and len(w)>1:best=min(([' '.join(w[:i]),' '.join(w[i:])] for i in range(1,len(w))),key=lambda q:max(map(em,q)))
    h='<h1 class="nm" style="--one:%.3f;--two:%.3f">%s</h1>'%(em(t)*1.012,max(em(best[0]),em(best[-1]),2.1)*1.012,' '.join('<span>%s</span>'%html.escape(x) for x in best))
    s=s[:m.start()]+s[m.end():]
    a=re.search(r'<header[^>]*class="[^"]*hero[^"]*"[^>]*>',s) or re.search(r'<header[^>]*>\s*<div class="w">',s)
    s=s[:a.end()]+h+s[a.end():]
    s=s.replace('</head>','<meta name="theme-color" content="#050608"><style>:root{--b:%s}</style><link rel="stylesheet" href="glass.css"></head>'%B[k],1)
    s=re.sub(r'<link[^>]*fonts\.(?:googleapis|gstatic)\.com[^>]*>','',s)
    open(p,'w').write(s);print(k,'|',best,round(em(t),2))
