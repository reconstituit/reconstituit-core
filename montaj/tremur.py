"""Caută obiecte care tremură în clipurile 3D (ADR 011). Cadrele oprite nu arată tremuratul, mișcarea da.
python3 montaj/tremur.py clip.mp4 [...]   -> pe fiecare clip: cât sare imaginea de la un cadru la altul (px la 1080p)
Se împarte cadrul în zone; în fiecare se măsoară deplasarea dintre cadre și se scade mișcarea lină (media vecinilor)."""
import cv2,sys,os,numpy as np
W,H=960,540; NX,NY=8,5; PRAG=1.0
def clip(p):
    c=cv2.VideoCapture(p); g=[]
    while True:
        ok,a=c.read()
        if not ok: break
        h,w=a.shape[:2]; g.append(cv2.resize(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),(W,H) if w>h else (H,W)).astype(np.float32))
    h,w=g[0].shape; bw,bh=w//4,h//3; win=cv2.createHanningWindow((bw,bh),cv2.CV_32F); rez=[]
    for i in range(NX):
        for j in range(NY):
            x,y=int((w-bw)*i/(NX-1)),int((h-bh)*j/(NY-1)); d=[]
            for a,b in zip(g,g[1:]):
                (dx,dy),r=cv2.phaseCorrelate(a[y:y+bh,x:x+bw],b[y:y+bh,x:x+bw],win); d.append((dx,dy,r))
            d=np.array(d)
            if np.median(d[:,2])<.45 or len(d)<20: continue       # zonă fără detalii sau cu elice/ceață
            q=np.clip(d[3:-3,:2]*2,-40,40); q=q-np.median(q,0); e=np.sqrt((q**2).mean(0)); k=int(np.argmax(e))
            f=np.abs(np.fft.rfft(q[:,k]*np.hanning(len(q))))**2; hz=np.fft.rfftfreq(len(q),1/30); v=int(np.argmax(f[1:]))+1
            varf=f[max(1,v-2):v+3].sum()/(f[1:].sum()+1e-9)
            if hz[v]<2.2 or varf<.5: continue                     # tremurul are un ritm; mișcarea lină și zgomotul nu
            rez.append((float(e[k]*1.41),round((x+bw/2)/w,2),round((y+bh/2)/h,2)))
    return max(rez) if rez else (0.,0,0)
if __name__=="__main__":
    rau=0
    for p in sys.argv[1:]:
        v,x,y=clip(p); t=v>PRAG; rau+=t; print(f"{os.path.basename(p):28s} {v:5.1f} px  zona {x},{y} {'<-- TREMURĂ' if t else ''}",flush=True)
    print("tremură:",rau); sys.exit(rau>0)
