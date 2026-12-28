"""python brand/make.py <assets ep001>: schițe avatar + banner. Ideea: jumătate desen tehnic, jumătate realitate."""
import sys,cairo,cv2,numpy as np
A=sys.argv[1]; INK=(.95,.93,.90); ORG=(1,.545,.16); BG=(.055,.075,.10); BL=(.45,.70,.92)
def surf(w,h): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); return s,cairo.Context(s)
def bgr(s): return np.ndarray((s.get_height(),s.get_width(),4),np.uint8,s.get_data())[...,:3].copy()
def path(c,t,x,y,z,f="Anton"):
    c.select_font_face(f,0,0); c.set_font_size(z); e=c.text_extents(t); c.move_to(x-e.width/2-e.x_bearing,y-e.height/2-e.y_bearing); c.text_path(t)
def grid(c,w,h,st,a=.16):
    c.set_source_rgba(*BL,a); c.set_line_width(2)
    for i in range(0,w+1,st): c.move_to(i,0); c.line_to(i,h)
    for i in range(0,h+1,st): c.move_to(0,i); c.line_to(w,i)
    c.stroke()
N=800
def av1():
    s,c=surf(N,N); c.set_source_rgb(*BG); c.paint(); c.save(); c.rectangle(0,0,N/2,N); c.clip(); grid(c,N,N,100,.34); c.restore()
    c.save(); c.rectangle(N/2,0,N/2,N); c.clip(); path(c,"R",N/2,N/2,690); c.set_source_rgb(*ORG); c.fill(); c.restore()
    c.save(); c.rectangle(0,0,N/2,N); c.clip(); path(c,"R",N/2,N/2,690); c.set_source_rgb(*INK); c.set_line_width(30); c.set_line_join(1); c.stroke(); c.restore(); return bgr(s)
def av2():
    s,c=surf(N,N); c.set_source_rgb(*BG); c.paint()
    c.move_to(275,165); c.line_to(525,165); c.line_to(665,640); c.line_to(135,640); c.close_path(); c.set_line_join(1); c.set_source_rgb(1,.76,.10); c.fill_preserve(); c.set_line_width(26); c.stroke()
    path(c,"R",400,408,370); c.set_source_rgb(*BG); c.fill(); return bgr(s)
def av3():
    s,c=surf(N,N); c.set_source_rgb(*ORG); c.paint(); path(c,"R",N/2,N/2,430); c.set_source_rgb(*BG); c.fill(); c.set_line_width(34); q,L=185,105
    for sx in(0,1):
        for sy in(0,1):
            x=N-q if sx else q; y=N-q if sy else q; dx=-L if sx else L; dy=-L if sy else L; c.move_to(x+dx,y); c.line_to(x,y); c.line_to(x,y+dy)
    c.stroke(); return bgr(s)
for i,f in enumerate((av1,av2,av3),1): cv2.imwrite(f"brand/avatar_{i}.png",f())
W,H=2560,1440
def wire(c,hy):
    """plan 3D din linii: teren, casă, copaci, stâlpi (perspectivă simplă, camera la 1,7 m)"""
    fo,cx=1150,W/2
    P=lambda x,y,z:(cx+fo*x/z,hy+fo*(1.7-y)/z)
    def ln(ps,w=3,a=.9,cl=False):
        for i,q in enumerate(ps): (c.move_to if i==0 else c.line_to)(*P(*q))
        if cl: c.close_path()
        c.set_source_rgba(*BL,a); c.set_line_width(w); c.set_line_join(1); c.stroke()
    for i in range(-60,1): ln([(i,0,2.2),(i,0,70)],1.6,.30)
    for z in list(range(2,20))+list(range(20,72,3)): ln([(-90,0,z),(0,0,z)],1.6,.30)
    def box(x0,x1,z0,z1,h,r):
        F=[(x0,0,z0),(x1,0,z0),(x1,h,z0),(x0,h,z0)]; c.set_source_rgb(*DK)
        m=(z0+z1)/2; S=[(x1,0,z0),(x1,0,z1),(x1,h,z1),(x1,h+r,m),(x1,h,z0)]; T=[(x0,h,z0),(x1,h,z0),(x1,h+r,m),(x0,h+r,m)]
        for f in(F,S,T):
            for i,q in enumerate(f): (c.move_to if i==0 else c.line_to)(*P(*q))
            c.close_path(); c.set_source_rgb(*DK); c.fill(); ln(f,3.4,.95,True)
        w=x1-x0
        for k in(.12,.62): ln([(x0+w*k,.9,z0),(x0+w*(k+.2),.9,z0),(x0+w*(k+.2),2.1,z0),(x0+w*k,2.1,z0)],2.6,.85,True); ln([(x0+w*(k+.1),.9,z0),(x0+w*(k+.1),2.1,z0)],2,.7)
        ln([(x0+w*.41,0,z0),(x0+w*.53,0,z0),(x0+w*.53,2.1,z0),(x0+w*.41,2.1,z0)],2.6,.85,True)
        d=z1-z0; ln([(x1,.9,z0+d*.35),(x1,.9,z0+d*.65),(x1,2.1,z0+d*.65),(x1,2.1,z0+d*.35)],2.6,.85,True)
    def tree(x,z,h):
        ln([(x,0,z),(x,h*.25,z)],3,.8)
        for k in range(3):
            b=h*(.2+.24*k); r=h*(.24-.055*k); q=[(x-r,b,z),(x+r,b,z),(x,b+h*.36,z)]
            for i,u in enumerate(q): (c.move_to if i==0 else c.line_to)(*P(*u))
            c.close_path(); c.set_source_rgb(*DK); c.fill(); ln(q,2.4,.75,True); ln([(x,b,z),(x,b+h*.36,z)],1.4,.45)
    for x,z,h in((-34,40,7),(-27,38,8),(-20,42,7),(-14,40,8),(-8.5,42,7.5),(-4,44,7)): tree(x,z,h)
    box(-15.2,-9.2,14,20,2.7,1.5); tree(-17.8,15.5,4.6)
DK=(.075,.105,.145)
def banner(n,p,y):
    im=cv2.imread(f"{A}/{p}"); h,w=im.shape[:2]; k=W*1.35/w; im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); Y=int((im.shape[0]-H)*y); im=im[Y:Y+H,-W:]
    im=cv2.LUT(im,np.array([255*(i/255)**.72 for i in range(256)]).astype(np.uint8))
    s,c=surf(W,H); c.set_source_rgb(*DK); c.paint(); wire(c,735); s.flush(); sk=bgr(s)
    m=np.clip((np.linspace(0,1,W)-.40)/.20,0,1); m=(m*m*(3-2*m))[None,:,None]; o=sk*(1-m)+im*m
    yy,xx=np.mgrid[0:H,0:W]; d=np.exp(-(((xx-W/2)/700)**4+((yy-H/2)/215.)**4)); o=o*(1-.72*d[...,None]); o=o.astype(np.uint8)
    s,c=surf(W,H); a=np.ndarray((H,W,4),np.uint8,s.get_data()); a[...,:3]=o; a[...,3]=255; s.mark_dirty()
    path(c,"RECONSTITUIT",W/2,H/2-42,220); q=c.copy_path(); c.new_path()
    c.save(); c.rectangle(W/2,0,W/2,H); c.clip(); c.append_path(q); c.set_source_rgb(*INK); c.fill(); c.restore()
    c.save(); c.rectangle(0,0,W/2,H); c.clip(); c.append_path(q); c.set_source_rgba(*BG,.6); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.set_line_join(1); c.stroke(); c.restore()
    path(c,"CE S-A ÎNTÂMPLAT. CUM. DE CE.",W/2,H/2+130,72,"Barlow Condensed"); c.set_source_rgb(*ORG); c.fill(); s.flush(); cv2.imwrite(f"brand/banner_{n}.jpg",a[...,:3],[1,92])
banner(1,"gpt/a1_forest.png",.75); banner(2,"gpt/a2_depot.png",.35)
