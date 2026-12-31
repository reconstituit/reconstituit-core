"""python shorts/panou.py <imagine> <iesire.mp4> x0 x1 [z0 z1 cadre cy]: clip vertical 1080x1920, mișcare lină peste o fotografie"""
import sys,cv2,numpy as np,subprocess
W,H=1080,1920; a=sys.argv; x0,x1=float(a[3]),float(a[4]); z0,z1,fr,cy=([float(v) for v in a[5:9]]+[1.,1.06,150,.5][len(a[5:9]):]); fr=int(fr)
im=cv2.imread(a[1]); h,w=im.shape[:2]; p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 12 -pix_fmt yuv420p {a[2]}".split(),stdin=subprocess.PIPE)
for i in range(fr):
    u=i/(fr-1); u=u*u*(3-2*u); k=H/h*(z0+(z1-z0)*u); cx=x0+(x1-x0)*u
    p.stdin.write(cv2.warpAffine(im,np.float32([[k,0,min(0,max(W-w*k,W/2-cx*w*k))],[0,k,min(0,max(H-h*k,H/2-cy*h*k))]]),(W,H),flags=cv2.INTER_LANCZOS4).tobytes())
p.stdin.close(); p.wait()
