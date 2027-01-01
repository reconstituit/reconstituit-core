"""python3 shorts/cer.py <imagine> <iesire> : prelungește cerul în sus, ca titlul să nu acopere fața (N-AU PLĂTIT, 1 ian 2027)"""
import sys,cv2,numpy as np
im=cv2.imread(sys.argv[1]).astype(np.float32); h,w=im.shape[:2]; E=int(h*.44)
s=im[0:170,590:930]; s=cv2.resize(s,(w,E+60),interpolation=cv2.INTER_CUBIC)[:, ::-1]; s=cv2.GaussianBlur(s,(0,0),4)
o=np.zeros((h+E,w,3),np.float32); o[E:]=im; k=np.clip((np.arange(h+E)-E)/58,0,1)[:,None,None]; t=np.zeros_like(o); t[:E+60]=s; o=o*k+t*(1-k)
# casca rămâne întreagă peste îmbinare
a=(cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_BGR2HSV)); m=np.zeros((h,w),np.float32); cv2.ellipse(m,(275,125),(165,112),0,0,360,1,-1); m[18:80,1284:1362]=1; m[24:80,1410:1492]=1; m=cv2.GaussianBlur(m,(0,0),5)[...,None]; o[E:]=im*m+o[E:]*(1-m)
cv2.imwrite(sys.argv[2],o.clip(0,255).astype(np.uint8),[1,96])
