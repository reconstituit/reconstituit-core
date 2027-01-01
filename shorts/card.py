"""python shorts/card.py miniatura.jpg out.mp4: planul „filmul e pe canal”: miniatura pe fundal neclar, 160 de cadre, apropiere lentă"""
import sys,cv2,numpy as np
a=cv2.imread(sys.argv[1]); h,w=a.shape[:2]; W,H=1080,1920; import subprocess
cw=h*W//H; bg=cv2.resize(a[:,(w-cw)//2:(w+cw)//2],(W,H)); bg=(cv2.GaussianBlur(bg,(0,0),42)*.42).astype(np.uint8)
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-c:v","libx264","-crf","14","-pix_fmt","yuv420p",sys.argv[2]],stdin=subprocess.PIPE)
for i in range(160):
    z=(960+50*i/159)/w; M=np.float32([[z,0,W/2-w*z/2],[0,z,900-h*z/2]]); f=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA)
    m=np.zeros((h,w),np.float32); cv2.rectangle(m,(26,0),(w-27,h-1),1,-1); cv2.rectangle(m,(0,26),(w-1,h-27),1,-1); [cv2.circle(m,c,26,1,-1) for c in ((26,26),(w-27,26),(26,h-27),(w-27,h-27))]
    m=cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_LINEAR); s=cv2.GaussianBlur(m,(0,0),22); o=bg*(1-.6*s[...,None])*(1-m[...,None])+f*m[...,None]; p.stdin.write(o.clip(0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
