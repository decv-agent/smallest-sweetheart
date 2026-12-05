import glob, json, re
W = re.compile(r"\w+").findall
N=lambda t:[x for x in t if x!="I" and x[0].isupper()]
for f in glob.glob("/input/*.in"):
 n, m, h, s=json.load(open(f, "rb")).values()
 w={x.lower() for x in W(s) if len(x)>2}
 r=[x for l in h if l[0]=="u" for t in [W(l[6:])] if w&{x.lower() for x in t} for x in N(t)]
 json.dump({"reply": " ".join([n, "hug rest yay" if m[0] in "hst" else "safe vent hype" if m[0] in "ae" else "quest alone"]+r), "remember": N(W(s))}, open("/output/" + f[7:-3] + ".out", "w"))
