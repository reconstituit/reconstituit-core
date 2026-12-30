"""EP=<repo>/video python core/montaj/suprapuneri.py <folder mp3>…: nicio replică nu are voie să înceapă înainte să se termine cea dinainte (ADR 009). Cod de ieșire 1 dacă există suprapuneri."""
import sys,os; sys.path[:0]=[os.environ["EP"],os.path.dirname(os.path.abspath(__file__))]
import tl; from voce import capat
def mp3(k): return next((f"{D}/{k}.mp3" for D in sys.argv[1:] if os.path.exists(f"{D}/{k}.mp3")),None)
L,s,t=tl.build(); o=[k for k in L if k not in("T","Z")]; bad=0; mn=9
for a,b in zip(o,o[1:]):
    if not mp3(a) or not mp3(b): print("LIPSĂ VOCE",a,b); bad+=1; continue
    e=L[a][0]+capat(mp3(a))[0]; g=L[b][0]+capat(mp3(b))[1]-e; mn=min(mn,g)
    if g<.2: print("PREA APROAPE",a,"→",b,round(g,2),"s la",f"{int(e//60)}:{e%60:04.1f}"); bad+=1
print("replici",len(o),"probleme",bad,"cea mai mică pauză",round(mn,2)); sys.exit(bad>0)
