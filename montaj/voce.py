"""python core/montaj/voce.py <asr.json> <out voice.json> <folder mp3>: durata și timpii cuvintelor.
Durata = sfârșitul REAL al vocii, măsurat în sunet. Transcrierea scrie anii cu cifre („1961.”) și le dă un sfârșit prea devreme: replica următoare pornea peste ei (ADR 009)."""
import json,sys,subprocess,os,numpy as np
def capat(p):
    """(sfârșitul vocii, începutul vocii), în secunde"""
    x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"]),np.float32); h=160; e=np.sqrt(np.mean(x[:len(x)//h*h].reshape(-1,h)**2,1)); q=np.flatnonzero(e>max(np.percentile(e,95)*.03,1e-4)); return (q[-1]+1)*.01,q[0]*.01
def durata(words,p): return round(max(words[-1][2]+.12,capat(p)[0]+.02),3)
if __name__=="__main__":
    A=json.load(open(sys.argv[1])); D=sys.argv[3]; json.dump({k:dict(d=durata(v["words"],f"{D}/{k}.mp3"),w=[w[:3] for w in v["words"]]) for k,v in A.items() if v["words"]},open(sys.argv[2],"w"),ensure_ascii=False)
