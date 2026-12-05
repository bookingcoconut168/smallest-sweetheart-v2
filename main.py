import json,os,re
F=re.compile(r'[^\W_]+').findall
d=json.load(open('/input/'+(f:=os.listdir('/input')[0])))
m=d['message']
w={x.lower() for x in F(m)if len(x)>2}
N=lambda t:[x for x in F(t)if x!='I'and x[0].isupper()]
r=list(dict.fromkeys(y for h in d['history']if h[0]=='u'and w&{x.lower() for x in F(h[6:])if len(x)>2}for y in N(h[6:])))
M={'hap':'yay','sad':'hug','tir':'nap','anx':'safe','ang':'vent','exc':'hype','lon':'alone','bor':'game'}[d['mood'][:3]]
p='Oh '+d['name']+', '+M+'! '+(f"I recall {' '.join(r)} too."if r else'Tell me.')
open('/output/'+f[:-2]+'out','w').write(json.dumps({'reply':p,'remember':N(m)}))
