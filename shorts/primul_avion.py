"""python3 shorts/primul_avion.py <m_an2_jos_v.mp4> <out.mp4>: coperta „A fugit cu un avion de stropit”, în mișcare (proprietarul, 1 ian 2027, 13:09: „nu zoom pe poză, direct video”)"""
# 2 ian 2027, 13:15 (proprietarul): primul cadru scrie mare „AU FUGIT CU AVIONUL DE STROPIT!”
import sys,os,subprocess
H_=os.path.dirname(os.path.abspath(__file__)); src=open(H_+"/poza.py").read(); IN,OUT=sys.argv[1:3]; exec(src[:src.index('D=Image.open')])
v=cv2.VideoCapture(IN); p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -crf 12 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {OUT}".split(),stdin=subprocess.PIPE)
S=430   # avionul coboară, titlul stă pe cer: jos, butoanele YouTube/TikTok l-ar acoperi
while 1:
    r,f=v.read()
    if not r: break
    h,w=f.shape[:2]; z=1.22; cw,ch=int(w/z),int(h/z); x,y=int((w-cw)*.42),h-ch
    f=cv2.resize(f[y:y+ch,x:x+cw],(1080,1920),interpolation=cv2.INTER_LANCZOS4); f=cv2.addWeighted(f,1.25,cv2.GaussianBlur(f,(0,0),2),-.25,0).astype(np.float32)
    cer=cv2.GaussianBlur(cv2.resize(f[:260],(1080,S+60)),(0,0),45); o=np.empty_like(f); o[S:]=f[:1920-S]; o[:S]=cer[:S]; o[S:S+60]=o[S:S+60]*np.linspace(0,1,60)[:,None,None]+cer[S:]*np.linspace(1,0,60)[:,None,None]; f=o
    im=eticheta(scrie(Image.fromarray(f.clip(0,255).astype(np.uint8)[...,::-1].copy()),[("AU FUGIT",290,RD),("CU AVIONUL",215,RD),("DE STROPIT!",215,RD)],290),60,185); p.stdin.write(np.asarray(im).tobytes())
p.stdin.close(); p.wait()
