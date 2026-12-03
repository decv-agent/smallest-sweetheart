import json,re,glob
M={"hap":"yay","sad":"hug","tir":"nap","anx":"safe","ang":"vent","exc":"hype","lon":"visit","bor":"game"}
W=lambda s:re.findall(r"\w+",s)
N=lambda t:[w for w in t if w!="I" and w[0].isupper()]
L=lambda s:[x.lower() for x in W(s)]
for f in glob.glob("/input/*.in"):
 c=json.load(open(f,"rb"))
 n,m,h,s=c["name"],c["mood"],c["history"],c["message"]
 w={x.lower() for x in W(s) if len(x)>2}
 r=[];p=""
 for l in h:
  if l[0]=="u":
   t=W(l[6:])
   if any(len(x)>2 and x.lower() in w for x in t):r+=N(t)
  else:p=l[11:]
 y=" ".join([n,M[m[:3]]]+list(dict.fromkeys(r)))
 if p and L(y)==L(p):y+=" hi"
 e=[]
 for x in dict.fromkeys(N(W(s))):
  if e and len(e[-1])+len(x)<100:e[-1]+=" "+x
  else:e.append(x)
 open("/output/"+f[7:-3]+".out","w").write(json.dumps({"reply":y,"remember":e}))
