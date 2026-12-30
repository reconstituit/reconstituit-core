"""Subtitrare RO + capitole din cronologie. EP=<repo>/video python core/montaj/subtitrare.py <lines.json> <out.srt> [special.json]
special.json: {"rostit":"scris"} pentru ce nu iese din regula generală. Numerele rostite devin cifre de la 10 în sus."""
import sys,re,json,os; sys.path.insert(0,os.path.dirname(__file__)); import tl
U=dict(zero=0,un=1,unu=1,una=1,o=1,doi=2,două=2,trei=3,patru=4,cinci=5,șase=6,șapte=7,opt=8,nouă=9,zece=10,unsprezece=11,doisprezece=12,douăsprezece=12,treisprezece=13,paisprezece=14,cincisprezece=15,șaisprezece=16,șaptesprezece=17,optsprezece=18,nouăsprezece=19,douăzeci=20,treizeci=30,patruzeci=40,cincizeci=50,șaizeci=60,șaptezeci=70,optzeci=80,nouăzeci=90)
M={"sută":100,"sute":100,"mie":1000,"mii":1000}
def numere(x):
    W=x.split(" "); out=[]; i=0
    while i<len(W):
        j=i; tot=0; cur=0; last=None; n=0; end=i
        while j<len(W):
            w=W[j]; q=w.strip(".,?!:;„”").lower()
            if q in M:
                if n==0: break
                if M[q]==100: cur=max(cur,1)*100 if cur<10 else -1
                else: tot+=max(cur,1)*1000; cur=0
            elif q in U:
                v=U[q]
                if q in("un","o") and not(j+1<len(W) and W[j+1].strip(".,?!:;”").lower() in M): break
                if last=="u" and cur%100: break
                if v<100 and cur%100 and not(W[j-1].lower()=="și" and v<10 and cur%10==0): break
                cur+=v
            elif q=="și" and n and cur%10==0 and cur%100>=20 and w==q and j+1<len(W) and U.get(W[j+1].strip(".,?!:;”").lower(),99)<10 and W[j+1].lower() not in("un","o"): j+=1; continue
            else: break
            if cur<0: break
            n+=1; end=j+1; j+=1
            if w[-1] in ".,?!:;”": break
        v=tot+cur
        if n and v>=10 and not(n==1 and v==10 and False):
            a=re.match(r"^[„]*",W[i]).group(); b=re.search(r"[.,?!:;”]*$",W[end-1]).group(); s=str(v)
            if v>=10000 or (v>=1000 and not 1400<=v<=2100): s=f"{v:,}".replace(",",".")
            out.append(a+s+b); i=end
        else: out.append(W[i]); i+=1
    return " ".join(out)
if __name__=="__main__":
    J=json.load(open(sys.argv[1])); J=J if isinstance(J,list) else J.get("lines",J)
    TX={x["id"]:x.get("text") or x["t"] for x in J} if isinstance(J,list) else {k:(v if isinstance(v,str) else v.get("text") or v["t"]) for k,v in J.items()}
    SP=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}; L,_,_=tl.build(); DLG=getattr(tl.plan,"DIALOG",set()); rows=[]
    f=lambda t:"%02d:%02d:%02d,%03d"%(t//3600,t//60%60,t%60,min(999,round(t%1*1000)))
    for k in sorted((k for k in L if k in tl.V),key=lambda k:L[k][0]):
        t,d=L[k]; x=re.sub(r"\[[^\]]*\] ?","",TX[k]); P=[]; cur=""
        for s in re.split(r"(?<=[.!?,:;]) ",x):
            if len(cur)+len(s)>78 or (cur and cur[-1] in ".!?" and len(cur)>28 and (len(s)>12 or s[-1] not in ".!?")): P.append(cur); cur=s
            else: cur=(cur+" "+s).strip()
        P.append(cur); P=[p for p in P if p]; w=[z[1] for z in tl.V[k]["w"]]; n=sum(len(p.split()) for p in P); c=0; b=[]
        for p in P: b.append(t+(w[min(len(w)-1,round(c/n*len(w)))] if c else 0)); c+=len(p.split())
        b.append(t+d+.25)
        for p,a0,a1 in zip(P,b,b[1:]):
            for q,r in SP.items(): p=p.replace(q,r)
            p=numere(p); rows.append((a0,a1,("– " if k in DLG else "")+p))
    out=[]
    for i,(a,b,p) in enumerate(rows):
        if i+1<len(rows): b=min(b,rows[i+1][0]-.02)
        if len(p)>42: w=p.split(); j=min(range(1,len(w)),key=lambda j:abs(len(" ".join(w[:j]))-len(p)/2)); p=" ".join(w[:j])+"\n"+" ".join(w[j:])
        out.append(f"{i+1}\n{f(a)} --> {f(b)}\n{p}\n")
    os.makedirs(os.path.dirname(sys.argv[2]) or ".",exist_ok=True); open(sys.argv[2],"w").write("\n".join(out)); print(len(out),"replici; linia maximă",max(len(l) for o in out for l in o.split("\n")))
    for k in tl.CAPETE: print("%d:%02d"%(L[k][0]//60,L[k][0]%60),k,TX[k][:60])
