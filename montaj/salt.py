"""Salturi ale solului la granița dintre joburi: diferența reziduală (după fluxul camerei) la fiecare cadru."""
import cv2,sys,os,numpy as np
D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
def f(p,N=60):
    c=cv2.VideoCapture(p); g=[]
    while len(g)<N:
        ok,a=c.read()
        if not ok: break
        g.append(cv2.cvtColor(cv2.resize(a,(960,540),interpolation=cv2.INTER_AREA),6))
    E=[]
    for a,b in zip(g,g[1:]):
        fl=cv2.GaussianBlur(D.calc(b,a,None),(0,0),14); y,x=np.mgrid[0:540,0:960].astype(np.float32); w=cv2.remap(a,x+fl[...,0],y+fl[...,1],cv2.INTER_CUBIC); E.append(np.abs(w.astype(float)-b)[270:520,40:920].mean())
    return np.array(E)
if __name__=="__main__":
    for p in sys.argv[1:]:
        e=f(p); m=np.median(e)+.15; s=(e>1.6*m).sum(); best=(0,0,0)
        for k in (2,3,4,5,6,8,10):
            for o in range(k):
                r=np.median(e[o::k])/(np.median(np.delete(e,np.arange(o,len(e),k)))+.1)
                if r>best[0]*1.08: best=(r,k,o)
        print(f"{os.path.basename(p):20s} median {m-.15:5.2f} max {e.max():5.2f} raport salt/normal {best[0]:4.1f} la fiecare {best[1]} cadre {'<-- SARE' if best[0]>1.5 else ''}",flush=True)
