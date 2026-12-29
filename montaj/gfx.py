"""Baza comună a graficii (toate episoadele). Fiecare episod își are graficele lui în $EP/grafice.py.
Grafica din cod (cairo) peste fundaluri reale estompate. Fiecare funcție: fn(c, t, d, T) cu t=secunde în plan, T(line,cuv)=momentul cuvântului față de plan."""
import cairo,math,json,os,random
W,H=1920,1080
INK=(.925,.905,.87); ORG=(1.,.545,.16); GREY=(.60,.63,.66); RED=(.90,.25,.20); BLU=(.45,.70,.92); GRN=(.45,.80,.55)
B="Barlow Condensed"; SB="Barlow Condensed SemiBold"; MD="Barlow Condensed Medium"; MONO="Noto Sans Mono"
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def eo(x): x=cl(x); return 1-(1-x)**3
def pr(t,a,d): return cl((t-a)/d)
def font(c,f,s): c.select_font_face(f,0,1 if f==B else 0); c.set_font_size(s)
def tw(c,s,f,z,tr=0): font(c,f,z); return c.text_extents(s).x_advance+tr*max(0,len(s)-1)
def text(c,s,x,y,z,col=INK,a=1.,f=B,al="l",tr=0,sh=True):
    if a<=0: return 0
    w=tw(c,s,f,z,tr); x=x-w/2 if al=="c" else x-w if al=="r" else x
    for dx,dy,cc,aa in (((2,3,(0,0,0),.55*a),) if sh else ())+((0,0,col,a),):
        c.set_source_rgba(*cc,aa)
        if tr:
            X=x
            for ch in s: c.move_to(X+dx,y+dy); c.show_text(ch); X+=c.text_extents(ch).x_advance+tr
        else: c.move_to(x+dx,y+dy); c.show_text(s)
    return w
def line(c,x0,y0,x1,y1,col=INK,a=1.,w=2,p=1.):
    if p<=0 or a<=0: return
    c.set_source_rgba(*col,a); c.set_line_width(w); c.move_to(x0,y0); c.line_to(x0+(x1-x0)*p,y0+(y1-y0)*p); c.stroke()
def rect(c,x,y,w,h,col,a=1.,lw=0):
    c.rectangle(x,y,w,h); c.set_source_rgba(*col,a)
    if lw: c.set_line_width(lw); c.stroke()
    else: c.fill()
def circ(c,x,y,r,col,a=1.,lw=0,p=1.):
    c.new_path(); c.arc(x,y,r,-math.pi/2,-math.pi/2+2*math.pi*p); c.set_source_rgba(*col,a)
    if lw: c.set_line_width(lw); c.stroke()
    else: c.fill()
def fmt(n): return f"{int(n):,}".replace(",",".")
def shade(c,a=.72,side="l"):
    g=cairo.LinearGradient(0,0,W,0) if side=="l" else cairo.LinearGradient(0,H*.45,0,H)
    if side=="l": g.add_color_stop_rgba(0,0,0,0,a); g.add_color_stop_rgba(.62,0,0,0,0)
    else: g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,a)
    c.set_source(g); c.paint()
def pin(c,x,y,t,col=ORG,r=9):
    q=(t*.7)%1; circ(c,x,y,r+34*q,col,.55*(1-q)*cl(t*3),2); circ(c,x,y,r*eo(t*3),col,1)
def kicker(c,s,x,y,t,a0=0.,col=ORG,al="l"): text(c,s,x,y,30,col,eo(pr(t,a0,.4)),MONO,al,2)
def sil(c,x,y,s,col=(.10,.12,.14),a=1.,rim=INK,ra=.5):
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(-105,200); c.curve_to(-105,90,-72,66,-30,52); c.curve_to(-22,46,-22,36,-28,22); c.curve_to(-52,-10,-48,-84,0,-86); c.curve_to(48,-84,52,-10,28,22); c.curve_to(22,36,22,46,30,52); c.curve_to(72,66,105,90,105,200); c.close_path()
    c.set_source_rgba(*col,a); c.fill_preserve(); c.set_source_rgba(*rim,ra*a); c.set_line_width(2.5); c.stroke(); c.restore()
def at(T,l,w,df,after=-1.):
    try: return T(l,w,after)
    except KeyError: print("cuvânt lipsă",l,w); return df
_G=None
def geo(k):
    global _G
    if _G is None: _G=json.load(open(os.environ.get("EP","video")+"/harta.json"))
    return _G[k]
def cam(c0,s,ox=.5,oy=.5): q=math.cos(math.radians(c0[1])); return lambda lon,lat:(W*ox+(lon-c0[0])*q*s,H*oy-(lat-c0[1])*s)
def harta(c,P,k="apr",hl={},a=1.,lw=1.8):
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    for n,R in geo(k).items():
        h=hl.get(n)
        for q in R:
            c.new_path(); [c.line_to(*P(*p)) for p in q]; c.close_path(); c.set_source_rgba(*(h or (.21,.27,.32)),(.55 if h else .62)*a); c.fill_preserve(); c.set_source_rgba(*(h or (.74,.79,.84)),(.95 if h else .38)*a); c.set_line_width(lw*(1.4 if h else 1)); c.stroke()
def ceasf(c,x,y,r,h,m,a=1.,col=INK):
    circ(c,x,y,r,(.04,.05,.07),.72*a); circ(c,x,y,r,col,a,6)
    for i in range(60):
        g=i*math.pi/30; l=.16 if i%5==0 else .06; line(c,x+math.sin(g)*r*.93,y-math.cos(g)*r*.93,x+math.sin(g)*r*(.93-l),y-math.cos(g)*r*(.93-l),col,(.95 if i%5==0 else .4)*a,5 if i%5==0 else 2)
    for g,l,w,cc in(((h%12+m/60)*math.pi/6,.52,13,col),(m*math.pi/30,.80,8,ORG)): line(c,x,y,x+math.sin(g)*r*l,y-math.cos(g)*r*l,cc,a,w)
    circ(c,x,y,13,ORG,a)
def big(c,s,x,y,z,t,a0=0.,col=ORG,al="c",sub=None,sz=64): p=eo(pr(t,a0,.3)); text(c,s,x,y,z*(1.05-.05*p),col,p,B,al); (text(c,sub,x,y+sz*1.35,sz,INK,eo(pr(t,a0+.15,.3)),SB,al,2) if sub else None)
def sub_(c,s,t,a0=.5,y=H-70): text(c,s,W/2,y,34,GREY,eo(pr(t,a0,.4)),MD,"c",1)
def end2(c,t,d,T):
    a=eo(t/.4)*(1-eo(pr(t,d-.9,.9))); text(c,"RECONSTITUIT",W/2,190,96,INK,a,B,"c",9); line(c,W/2-240,220,W/2+240,220,ORG,a,4)
    rect(c,250,360,800,450,(0,0,0),.45*a); rect(c,250,360,800,450,INK,.55*a,3); text(c,"URMĂTORUL DOSAR",650,860,46,INK,a,SB,"c",3)
    circ(c,1430,585,172,(0,0,0),.45*a); circ(c,1430,585,172,ORG,a,5); text(c,"ABONEAZĂ-TE",1430,860,46,ORG,a,SB,"c",3)
def over(c,s,t,d,T):
    """etichete: cr=sursa arhivei, lab=RECONSTITUIRE/SCENARIU/DIALOG…, date, big=(text,sub,cuvânt), nume/rol, title"""
    o=s["o"]
    if o.get("cr"):
        a=.9*eo(pr(t,.1,.4)); g=cairo.LinearGradient(0,H-150,0,H); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.6*a); c.set_source(g); c.paint(); text(c,"Foto: "+o["cr"],W-64,H-44,27,INK,a,MD,"r")
    elif "title" not in o and o.get("lab"):
        lab=o["lab"]; a=.80*eo(pr(t,.1,.4)); w=tw(c,lab,MONO,22,2); rect(c,64,54,w+52,42,(0,0,0),.38*a); circ(c,84,75,5,ORG,a); text(c,lab,100,83,22,INK,a,MONO,tr=2,sh=False)
    if "nume" in o: p=eo(pr(t,.3,.4)); line(c,1010,470,1010,640,ORG,p,7,p); text(c,o["nume"],1050,560,110,INK,p,B); text(c,o["rol"],1052,626,56,GREY,p,MD)
    if "date" in o:
        p=eo(pr(t,.25,.45)); q=1-eo(pr(t,3.4,.5)); shade(c,.55*p*q,"b"); line(c,96,H-150,96,H-92,ORG,p*q,6,p); text(c,o["date"],124,H-98,76,INK,p*q,B,tr=2)
    if "big" in o:
        b=o["big"]; q=at(T,s["line"],b[2],.4) if len(b)>2 and b[2] else .3; k=eo(pr(t,q-.06,.28)); shade(c,.62*k,"b"); z=min(270,270*1500/max(1,tw(c,b[0],B,270,4))); text(c,b[0],W/2,H-190,z*(1.06-.06*k),ORG,k,B,"c",4); text(c,b[1],W/2,H-96,66,INK,eo(pr(t,q+.12,.3)),SB,"c",3)
    if "title" in o:
        a=eo(pr(t,.5,1.0))*(1-eo(pr(t,d-.55,.5))); rect(c,0,0,W,H,(0,0,0),.30*a); tt,sb=o["title"]; z=min(250,250*1640/tw(c,tt,B,250,10)); text(c,tt,W/2,H/2+10,z,INK,a,B,"c",10); line(c,W/2-460,H/2+60,W/2+460,H/2+60,ORG,a,5,eo(pr(t,.9,.8))); text(c,sb,W/2,H/2+140,68,INK,a*eo(pr(t,1.2,.6)),MD,"c",3)
