"""Cronologia unui episod, din $EP/plan.py și $EP/voice.json. Verificare: EP=... python core/montaj/tl.py
S[replică]=[(secunda, fel, id, opțiuni)]; fel: v=clip, m=scenă 3D, i=imagine 2.5D, a=arhivă, g=grafică. CAPITOLE: replicile care deschid capitole (trecere prin negru)."""
import json,os,sys
sys.path[:0]=[os.environ.get("EP","video")]
import plan
from plan import S
V=json.load(open(os.environ.get("EP","video")+"/voice.json")); FPS=30; GAP=getattr(plan,"GAP",.45); LEAD=getattr(plan,"LEAD",1.2); TITLE=4.6; END=9.0; PAUSE=getattr(plan,"PAUSE",{})
CAPETE=[k for k in plan.CAPITOLE]
def cuv(k,r):
    """secunda la care începe cuvântul r („cuvânt” sau „cuvânt#2”) din replica k"""
    w,_,af=r.partition("#"); q=[z[1] for z in V[k]["w"] if z[0].strip(".,?!:„”").lower()==w.lower()]
    if len(q)<int(af or 1): print("CUVÂNT LIPSĂ",k,r,[z[0] for z in V[k]["w"]]); return V[k]["d"]*.5
    return q[int(af or 1)-1]-.06
def ordine():
    o=[]
    for k in plan.ORDINE:
        o.append(k)
        if k==plan.TITLU_DUPA: o.append("T")
    return o+["Z"]
def build():
    t=LEAD; L={}; shots=[]; order=ordine()
    for n,k in enumerate(order):
        d=TITLE if k=="T" else END if k=="Z" else V[k]["d"]; L[k]=[t,d]; nx=order[n+1] if n+1<len(order) else None; end=t+d+(0 if k in("T","Z") else PAUSE.get(k,1.0 if nx in plan.CAPITOLE or nx in("T","Z") else GAP)); st=0. if n==0 else t-.10
        for a,(r,kind,id_,o) in enumerate(S[k]):
            if isinstance(r,str): r=cuv(k,r)
            shots.append(dict(line=k,t0=round((st if a==0 and r==0 else t+r)*FPS),kind=kind,id=id_,o=dict(plan.lab(k,kind,id_),**o),L=t))
        t=end
    tot=round(t*FPS)
    for a,b in zip(shots,shots[1:]+[dict(t0=tot)]): a["t1"]=b["t0"]
    N={}   # același clip a doua oară = altă încadrare (camera mai aproape), nu același cadru
    for x in shots:
        if x["kind"]=="v": n=N[x["id"]]=N.get(x["id"],-1)+1; x["o"].setdefault("pz",(1.,1.38,1.2,1.5,1.28)[n%5]); x["o"].setdefault("px",{"left":.12,"right":.88}.get(x["o"].get("m"),.5))
    return L,shots,tot
def check():
    L,s,tot=build(); seen={}; bad=0; real=mv=0
    for x in s:
        d=(x["t1"]-x["t0"])/FPS; lim=9.1 if x["line"]=="Z" else 5.05
        if d>lim or d<.7: print("DURATA",x["line"],x["id"],round(d,2)); bad+=1
        if x["id"] in seen and not x["o"].get("ss"): print("REPETAT",x["id"],seen[x["id"]],x["line"]); bad+=1
        seen[x["id"]]=x["line"]; real+=d*(x["kind"]!="g"); mv+=d*(x["kind"] in "vm")
    print("planuri",len(s),"durata",f"{tot/FPS/60:.2f} min","realist %",round(100*real*FPS/tot,1),"mișcare %",round(100*mv*FPS/tot,1),"probleme",bad); return bad
if __name__=="__main__": check()
