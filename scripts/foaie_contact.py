import json,sys,cv2,numpy as np,importlib,os
from PIL import Image,ImageDraw,ImageFont
ep,film,js,out=sys.argv[1:5]; per=20
os.environ["EP"]=f"/home/claude/reconstituit-ep{ep}/video"; sys.path[:0]=[os.environ["EP"],"/home/claude/reconstituit-ep%s/scripts"%ep,"/home/claude/reconstituit-core/montaj"]
import tl; L,SH,T=tl.build()

txt={}; import glob
for d in ("","b","c","d"):
    for p in glob.glob(f"/home/claude/reconstituit-core/voices/ep{ep}{d}/lines.json"):
        for q in json.load(open(p)): txt[q["id"]]=q["text"]
c=cv2.VideoCapture(film); fps=30; F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",15)
cells=[]
for x in SH:
    fr=[]
    for q in (.12,.88):
        c.set(cv2.CAP_PROP_POS_FRAMES,int(x["t0"]+(x["t1"]-x["t0"])*q)); ok,a=c.read(); fr.append(cv2.resize(a,(400,225)) if ok else np.zeros((225,400,3),np.uint8))
    im=Image.new("RGB",(806,268),"white"); im.paste(Image.fromarray(np.hstack(fr)[:,:,::-1].copy()),(0,0)); d=ImageDraw.Draw(im)
    s=x["t0"]/30; d.text((3,227),f"{int(s//60)}:{s%60:04.1f} {x['id']} ({(x['t1']-x['t0'])/30:.1f}s) {x['line']}: "+(txt.get(x['line'],"")[:60]),fill="black",font=F); d.text((3,247),txt.get(x['line'],"")[60:160],fill="black",font=F); cells.append(im)
for p in range(0,len(cells),per):
    S=Image.new("RGB",(1615,268*((min(per,len(cells)-p)+1)//2)),"white")
    for i,im in enumerate(cells[p:p+per]): S.paste(im,((i%2)*809,(i//2)*268))
    S.save(f"{out}_{p//per+1}.jpg",quality=85)
