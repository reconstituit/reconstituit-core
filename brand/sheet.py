from PIL import Image,ImageDraw,ImageFont
f=ImageFont.truetype('/root/.fonts/BarlowCondensed-Bold.ttf',38); f2=ImageFont.truetype('/root/.fonts/BarlowCondensed-Medium.ttf',30)
C=Image.new('RGB',(1640,1610),(38,38,38)); d=ImageDraw.Draw(C)
def circ(i,z):
    im=Image.open(f'brand/avatar_{i}.png').convert('RGB').resize((z,z),Image.LANCZOS); m=Image.new('L',(z*4,z*4),0); ImageDraw.Draw(m).ellipse((0,0,z*4-1,z*4-1),fill=255); return im,m.resize((z,z),Image.LANCZOS)
for i in (1,2,3):
    x=20+(i-1)*540; d.text((x,14),f'Avatar {i}',font=f,fill='white')
    for z,px,py in((340,x,70),(96,x+375,120),(48,x+399,250)): im,m=circ(i,z); C.paste(im,(px,py),m)
d.text((20,425),'Mare = pagina canalului; mici = lângă videoclipuri și la comentarii',font=f2,fill=(200,200,200))
y=490
for n in (1,2):
    b=Image.open(f'brand/banner_{n}.jpg'); d.text((20,y),f'Banner {n}',font=f,fill='white'); d.text((190,y+6),'pe calculator',font=f2,fill=(200,200,200)); C.paste(b.crop((0,508,2560,931)).resize((1600,264),Image.LANCZOS),(20,y+50))
    d.text((20,y+330),'pe telefon',font=f2,fill=(200,200,200)); C.paste(b.crop((507,508,2053,931)).resize((720,197),Image.LANCZOS),(160,y+330)); y+=560
C.save('/mnt/user-data/outputs/reconstituit_canal_schite.jpg',quality=93)
