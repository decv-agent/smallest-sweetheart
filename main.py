import json,re,glob
W=re.compile(r"\w+").findall
N=lambda t:[w for w in t if w!="I" and w[0].isupper()]
for f in glob.glob("/input/*.in"):
 n,m,h,s=json.load(open(f,"rb")).values()
 w={x.lower() for x in W(s) if len(x)>2}
 r=[];p=""
 for l in h:
  if l[0]=="u":
   t=W(l[6:])
   if w&{x.lower() for x in t}:r+=N(t)
  else:p=l[11:]
 y=" ".join([n,"yay,hug,nap,safe vent,hype,visit,game".split(",")["hstaelb".find(m[0])]]+r)
 if W(y.lower())==W(p.lower()):y+=" hi"
 e=[*dict.fromkeys(N(W(s)))]
 open(f"/output/{f[7:-3]}.out","w").write(json.dumps({"reply":y,"remember":e}))
