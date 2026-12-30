"""Planul de cadre, pe scurt. O linie: replica | id[@cuvânt[#n]][+secunde][~mișcare][*reluare de la secunda][!efecte] ; id ...
id: m_*=3D, g:nume=grafică, a:nume=arhivă, „>”=planul dinainte continuă peste începutul replicii; restul=clip dacă există în clips/, altfel imagine 2.5D (mișcare: in/out/left/right/up/down). Efecte după !: fog,dust,snow,rain,flick,blue."""
import os,re
R=os.environ.get("ASSETS","r"); AUTO=["in","right","out","left"]
def exista(k): return any(os.path.exists(f"{R}/{d}/{k}.mp4") for d in("clips","clips_hd"))
def citeste(txt,extra={}):
    S={}; O=[]; n=0
    for r in txt.strip().split("\n"):
        r=r.strip()
        if not r or r[0]=="#": continue
        k,p=[q.strip() for q in r.split("|",1)]; O.append(k); S[k]=[]
        for i,q in enumerate(p.split(";")):
            if q.strip()==">": S[k].append((0.,">","",{})); continue
            m=re.match(r"^(g:|a:)?([\w]+)(?:@([^\s~*!+]+))?(?:\+([\d.]+))?(?:~(\w+))?(?:\*([\d.]+))?(?:!(.+))?$",q.strip()); assert m,(k,q)
            t,id_,w,sec,mv,ss,ef=m.groups(); n+=1; o={"m":mv or AUTO[n%4]}; o.update({e:1 for e in(ef or "").split(",") if e}); o.update(extra.get((k,id_),{})); 
            if ss: o["ss"]=float(ss)
            kd="g" if t=="g:" else "a" if t=="a:" else "m" if id_[:2]=="m_" else "v" if exista(id_) else "i"
            S[k].append((w if w else float(sec or 0),kd,id_,o))
    return S,O
