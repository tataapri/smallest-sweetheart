import json,os,re,sys
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w[:1].isupper()and w!='I']
D={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
a=sys.argv[1:]or['/input','/output']
f=sorted(x for x in os.listdir(a[0])if x.endswith('.in'))[0]
d=json.load(open(os.path.join(a[0],f),encoding='utf-8'))
m=d['message'];s={w.lower()for w in W(m)if len(w)>2}
u=[];l=[]
for h in d['history']:
 if h.startswith('user: '):u.append(h[6:])
 elif h.startswith('companion: '):l=[x.lower()for x in W(h[11:])]
r=[]
for t in u:
 if s&{x.lower()for x in W(t)}:
  for n in N(t):
   if n not in r:r.append(n)
g=W(d['name']);c=r+[n for n in dict.fromkeys(N(m))if n not in r and n not in g]
w=D[d['mood']]
p=f"{d['name']}, {w} — here with {' and '.join(c)} in mind"if c else f"{d['name']}, {w} — here with you, listening closely"
if[x.lower()for x in W(p)]==l:p+=' today'
e=[];t=''
for n in dict.fromkeys(N(m)):
 if t and len(t)+1+len(n)>100:e.append(t);t=n
 else:t=t+' '+n if t else n
if t:e.append(t)
os.makedirs(a[1],exist_ok=True)
open(os.path.join(a[1],f[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps({'reply':p,'remember':e},ensure_ascii=False)+'\n')
