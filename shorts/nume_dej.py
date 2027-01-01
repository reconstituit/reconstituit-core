"""python3 shorts/nume_dej.py <dej.jpg> <out.mp4> [out_coperta.jpg]: fotografia din arhivă, Gheorghiu-Dej scos în față (ceilalți se întunecă), numele mare; apropiere lentă"""
import sys,os,subprocess
H_=os.path.dirname(os.path.abspath(__file__)); src=open(H_+"/poza.py").read(); IN,OUT=sys.argv[1:3]; CV=sys.argv[3] if len(sys.argv)>3 else None; exec(src[:src.index('D=Image.open')])
im=cv2.imread(IN); s=im.shape[1]/1000
P=np.array([(276,205),(283,172),(305,155),(335,151),(362,160),(377,185),(379,232),(374,256),(352,284),(338,300),(372,335),(390,380),(394,432),(412,442),(440,440),(470,452),(468,482),(440,506),(414,510),(402,560),(392,640),(388,722),(222,722),(207,640),(203,560),(198,470),(192,380),(204,320),(262,250),(278,236)],float)*s
m=np.zeros(im.shape[:2],np.float32); cv2.fillPoly(m,[P.round().astype(np.int32)],1.); m=cv2.GaussianBlur(m,(0,0),5)[...,None]
g=cv2.cvtColor(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR).astype(np.float32); warm=g*np.float32([.90,.98,1.06]); cold=g*np.float32([.50,.36,.30])
W,H=1080,1920; N=190; p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -crf 12 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {OUT}".split(),stdin=subprocess.PIPE)
low=1-.45*np.clip((np.linspace(0,1,H)[:,None,None]-.42)/.12,0,1)
for i in range(N):
    u=i/(N-1); d=min(1,(i+8)/22); f=warm*m+(cold*d+g*(1-d))*(1-m); k=H/im.shape[0]*(1.04+.14*u); cx,cy=(318-8*u)*s,(330-10*u)*s
    ty=min(0,max(H-im.shape[0]*k,H/2-cy*k)); q=cv2.warpAffine(f,np.float32([[k,0,W/2-cx*k],[0,k,ty]]),(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)*low
    Q=Image.fromarray(q.clip(0,255).astype(np.uint8)[...,::-1].copy()); C0=Q.copy(); a=np.asarray(scrie(Q,[("GHEORGHE",200,WH),("GHEORGHIU-DEJ",190,RD)],860)); p.stdin.write(a.tobytes())
    if CV and i==70: scrie(C0,[("GHEORGHE",215,WH),("GHEORGHIU-DEJ",195,RD),("ȘI POVESTEA CUBEI",125,WH)],980).save(CV,quality=95)
p.stdin.close(); p.wait()
