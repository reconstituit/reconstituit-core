"""Poze pentru Instagram / TikTok cu text: Dacia pe șine (4:5 și 9:16) și coperta avionului (31 dec 2026, 23:43 și 23:51)"""
import sys,glob,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
A="fonts/Anton-Regular.ttf"; RD=(255,42,32); WH=(255,255,255); O="shorts/coperte/"
def scrie(im,linii,y,maxw=960):
    W=im.width; sh=Image.new("L",im.size,0); L=[]; q=ImageDraw.Draw(im)
    for s,z,c in linii:
        while q.textlength(s,font=ImageFont.truetype(A,z))>maxw: z-=2
        f=ImageFont.truetype(A,z); b=q.textbbox((0,0),s,font=f); L.append((s,f,c,((W-b[2]-b[0])/2,y-b[1]))); y+=b[3]-b[1]+40
    d=ImageDraw.Draw(sh)
    for s,f,c,p in L: d.text(p,s,font=f,fill=190,stroke_width=26,stroke_fill=190)
    im.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(20)).point(lambda v:int(v*.75))); d=ImageDraw.Draw(im)
    for s,f,c,p in L: d.text(p,s,font=f,fill=c,stroke_width=10,stroke_fill=(0,0,0))
    return im
def eticheta(im,x,y):
    f=ImageFont.truetype(A,24); d=ImageDraw.Draw(im,"RGBA"); w=d.textlength("RECONSTITUIRE",font=f); d.rectangle((x,y,x+w+46,y+44),fill=(0,0,0,120)); d.ellipse((x+12,y+17,x+22,y+27),fill=(233,140,40,255)); d.text((x+32,y+4),"RECONSTITUIRE",font=f,fill=(230,230,230,230)); return im
D=Image.open(sys.argv[1]).convert("RGB").resize((1080,1350),Image.LANCZOS)
T=[("DACIA",215,RD),("PE CALEA FERATĂ",128,WH)]
eticheta(scrie(D.copy(),T,84),36,28).save(O+"poza_dacia_4x5.jpg",quality=95)
c=np.asarray(D).astype(np.float32); V=np.zeros((1920,1080,3),np.float32); m=cv2.resize(c[:330][::-1],(1080,570)); V[:570]=cv2.GaussianBlur(m,(0,0),30); V[570:]=c; k=np.clip((np.arange(1920)-570)/160,0,1)[:,None,None]; b=cv2.GaussianBlur(V,(0,0),30); V=V*k+b*(1-k); V+=np.random.default_rng(1).normal(0,1.6,V.shape)*(1-k)
eticheta(scrie(Image.fromarray(V.clip(0,255).astype(np.uint8)),[("DACIA",330,RD),("PE CALEA FERATĂ",200,WH)],330),60,240).save(O+"poza_dacia_9x16.jpg",quality=95)
v=cv2.VideoCapture(sys.argv[2]); v.set(0,2400); f=v.read()[1]; h,w=f.shape[:2]; z=1.22; cw,ch=int(w/z),int(h/z); x,y=int((w-cw)*.42),int((h-ch)*1.0); f=cv2.resize(f[y:y+ch,x:x+cw],(1080,1920),interpolation=cv2.INTER_LANCZOS4); f=cv2.addWeighted(f,1.25,cv2.GaussianBlur(f,(0,0),2),-.25,0).astype(np.float32); f*=1-.72*np.clip((np.linspace(0,1,1920)[:,None,None]-.52)/.16,0,1)
eticheta(scrie(Image.fromarray(f.clip(0,255).astype(np.uint8)[...,::-1].copy()),[("A FUGIT",290,RD),("CU UN AVION DE STROPIT",190,WH),("DIN ROMÂNIA",180,RD)],1130),60,240).save(O+"avion_a_fugit.jpg",quality=95)
