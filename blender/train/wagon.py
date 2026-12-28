"""Vagon Habbins CFR Marfă (seria 2770), după fotografia trenului real (Giurgiu, 17 iul 2011) și datele de pe transport-in-comun.ro:
23,264 m peste tampoane; 17,724 m între pivoții boghiurilor; boghiu Y25, ampatament 1,8 m; roată 0,92 m; cutie utilă 22 m.
x = lungul trenului, z=0 la fața superioară a șinei. Două pereți culisanți pe fiecare parte."""
import math,random
from kit import *
LOB=23.264; PIV=8.862; BL=11.08; FL=1.22
def materials():
    M={}
    M['wall']=paint('perete',(.235,.24,.222),rust=.6,dust=.45)
    M['rib']=paint('nervura',(.33,.30,.215),rust=.75,dust=.55,off=40)
    M['beam']=paint('grinda',(.31,.30,.26),rust=.45,off=11)
    M['roof']=paint('acoperis',(.25,.23,.185),rust=.6,dust=.55,off=60,low=(-9,-8))
    M['frame']=paint('sasiu',(.21,.205,.185),rust=.75,low=(.4,1.3),off=80)
    M['post']=paint('stalp',(.56,.57,.56),rust=.25,dust=.15,off=33)
    M['end']=paint('capat',(.27,.265,.235),rust=.5,off=95)
    M['bogie']=simple('boghiu',(.035,.028,.022),(.11,.07,.042),14,.9,.1,.012)
    M['steel']=simple('otel',(.05,.045,.04),(.13,.10,.075),20,.62,.7,.004)
    M['tread']=simple('bandaj',(.42,.41,.40),(.28,.26,.24),30,.28,1,.001)
    M['wood']=simple('podea',(.20,.145,.09),(.085,.06,.04),5,.9,0,.008,(7,.4,7))
    M['inner']=paint('interior',(.24,.24,.22),rust=.5,off=120,low=(1.2,1.7))
    M['blue']=worn('litere',(.03,.10,.34),.62)
    M['white']=worn('inscriptii',(.62,.62,.58),.62)
    M['tb']=worn('t_albastru',(.05,.12,.33),.63);M['ty']=worn('t_galben',(.62,.36,.02),.66);M['tr']=worn('t_rosu',(.42,.045,.03),.63)
    M['yel']=simple('galben',(.55,.33,.03),(.25,.13,.03),12,.6)
    M['sigiliu']=simple('sigiliu',(.55,.56,.56),(.35,.35,.35),60,.4,.6,.001)
    return M
def prof(y=1.44,z0=1.13,zc=3.02,top=(.36,4.17),n=14):
    """peretele: drept până la streașină, apoi curbă spre coamă"""
    P=[(y,z0),(y,zc)]
    # sfert de super-elipsă
    ty,tz=top
    for i in range(1,n+1):
        a=i/n*math.pi/2; P.append((ty+(y-ty)*math.cos(a)**.80,zc+(tz-zc)*math.sin(a)**.92))
    return P
def wall(M,side,half,letters=''):
    """un perete culisant; originea lui e chiar vagonul, ca să se poată deplasa pe x"""
    s=Mesh(); sg=side; x0,x1=(-BL+.03,-.055) if half<0 else (.055,BL-.03)
    P=prof(); sgn=lambda p:[(sg*y,z) for y,z in p]
    k=1 if sg>0 else -1
    lo=[(1.44,1.50),(1.44,3.02)]; hi=P[1:]
    inn=-.03 if sg<0 else .03
    s.strip(sgn([(1.405,1.42),(1.405,3.0)]),x0,x1,M['wall'],thick=inn,smooth=False)
    s.strip(sgn(prof(1.42)[1:]),x0,x1,M['roof'],thick=inn)
    # grinda de jos, cu buza rabatuta
    y=lambda a,b:(min(sg*a,sg*b),max(sg*a,sg*b))
    s.box(x0+.006,x1-.006,*y(1.36,1.475),1.13,1.43,M['beam'],.012)
    s.box(x0+.01,x1-.01,*y(1.40,1.50),1.105,1.145,M['beam'],.006)
    s.box(x0+.008,x1-.008,*y(1.37,1.468),2.98,3.10,M['beam'],.014)
    n=10; w=(x1-x0)/n; xs=[x0+i*w for i in range(n+1)]
    for i,x in enumerate(xs):
        e=i in(0,n); a=.05 if e else .032; xx=min(max(x,x0+a),x1-a)
        s.box(xx-a,xx+a,*y(1.40,1.478 if e else 1.462),1.40,3.0,M['post'] if (e and ((half<0)==(i==n))) else M['rib'],.007)
    # nervuri curbe pe acoperis
    pr=[(yy+.018*(1 if j<9 else .4),z+.02*(j/14)) for j,(yy,z) in enumerate(prof(1.42)[1:])]
    for i,x in enumerate(xs):
        a=.045 if i in(0,n) else .022; xx=min(max(x,x0+a),x1-a); s.strip(sgn(pr),xx-a,xx+a,M['post'] if (i in(0,n) and ((half<0)==(i==n))) else M['roof'],thick=inn*1.4)
    # suruburi pe grinda, role si carlige dedesubt
    for i in range(n):
        for d in (.28,.40,.52): s.cyl((xs[i]+w*d,sg*1.475,1.33),(xs[i]+w*d,sg*1.484,1.33),.011,M['bogie'],8)
    for x in (x0+.9,x0+3.6,x1-3.6,x1-.9):
        s.poly([(x-.10,1.12),(x+.10,1.12),(x+.02,.985),(x-.06,.985)],*y(1.38,1.46),M['steel'])
    # maner cu bara de inchidere la capatul dinspre mijloc
    xm=(x1-.16) if half<0 else (x0+.16)
    s.cyl((xm,sg*1.50,1.30),(xm,sg*1.50,2.55),.016,M['steel'],10)
    for z in (1.36,1.9,2.48): s.box(xm-.035,xm+.035,*y(1.46,1.525),z-.03,z+.03,M['steel'],.005)
    s.box(xm-.02,xm+.02,*y(1.515,1.55),1.62,1.86,M['steel'],.006)
    s.tube([(xm+.02,sg*1.54,1.70),(xm+.035,sg*1.565,1.64),(xm+.028,sg*1.57,1.55),(xm+.04,sg*1.565,1.49)],.0022,M['steel'],6)
    s.cyl((xm+.04,sg*1.556,1.475),(xm+.04,sg*1.572,1.475),.017,M['sigiliu'],18)
    o=s.obj(f'perete_{side}_{half}')
    # inscriptii: cate o litera pe panou
    k=0
    for ch,pi in letters:
        cx=xs[pi]+w/2; t=D.curves.new('lit','FONT'); t.body=ch; t.size=.62; t.align_x='CENTER'; t.shear=.22; t.offset=.012
        ob=D.objects.new('lit',t); bpy.context.scene.collection.objects.link(ob); ob.data.materials.append(M['blue'])
        ob.rotation_euler=(math.pi/2,0,0 if sg<0 else math.pi); ob.location=(cx,sg*1.4085,2.34); ob.parent=o
    s2=Mesh()
    if half>0 or 1:
        c=xs[4 if half*sg<0 else 1]+w*.5; e=1.409
        for j,mm in enumerate(('tb','ty','tr')): s2.box(c-.27,c+.27,*y(e,e+.0015),2.02-.075*j-.07,2.02-.075*j,M[mm])
        rnd=random.Random(5+half); c=xs[8 if half>0 else 0]+w*.5
        for r in range(9):
            xa=c-.34
            while xa<c+.25:
                L=rnd.uniform(.03,.11)
                if rnd.random()<.75: s2.box(xa,xa+L,*y(e,e+.0015),2.05-r*.075,2.05-r*.075+.035,M['white'])
                xa+=L+.025
    s2.obj('inscr',o)
    return o
def bogie(s,M,cx):
    for ax in (cx-.9,cx+.9):
        s.cyl((ax,-.98,.46),(ax,.98,.46),.075,M['steel'],16)
        for sg in (-1,1):
            s.cyl((ax,sg*.685,.46),(ax,sg*.82,.46),.46,M['tread'],48); s.cyl((ax,sg*.675,.46),(ax,sg*.69,.46),.49,M['steel'],48)
            s.cyl((ax,sg*.815,.46),(ax,sg*.832,.46),.415,M['bogie'],40); s.cyl((ax,sg*.82,.46),(ax,sg*.86,.46),.12,M['bogie'],20)
            y=lambda a,b:(min(sg*a,sg*b),max(sg*a,sg*b))
            s.box(ax-.17,ax+.17,*y(.90,1.13),.33,.60,M['bogie'],.03); s.cyl((ax,sg*1.12,.46),(ax,sg*1.165,.46),.115,M['bogie'],20)
            for d in (-.27,.27):
                s.cyl((ax+d,sg*1.01,.36),(ax+d,sg*1.01,.66),.055,M['bogie'],14)
                for q in range(6): s.torus((ax+d,sg*1.01,.375+q*.05),.078,.017,M['steel'],'Z',18,6)
            s.box(ax-.40,ax+.40,*y(.90,1.12),.30,.365,M['bogie'],.012)
    for sg in (-1,1):
        y=(min(sg*.90,sg*1.10),max(sg*.90,sg*1.10))
        s.poly([(cx-1.42,.66),(cx-1.42,.80),(cx-.5,.86),(cx+.5,.86),(cx+1.42,.80),(cx+1.42,.66),(cx+.62,.66),(cx+.42,.50),(cx-.42,.50),(cx-.62,.66)],*y,M['bogie'])
    s.box(cx-.22,cx+.22,-1.0,1.0,.55,.88,M['bogie'],.02); s.cyl((cx,0,.86),(cx,0,1.0),.22,M['steel'],24)
    for e in (-1.42,1.36): s.box(cx+e,cx+e+.07,-1.05,1.05,.66,.78,M['bogie'],.008)
def wagon(M,name='vagon',opened=0,letters=True,cargo=False):
    root=D.objects.new(name,None); bpy.context.scene.collection.objects.link(root)
    s=Mesh()
    for c in (-PIV,PIV): bogie(s,M,c)
    # sasiu: lonjeroane cu burta intre boghiuri
    for sg in (-1,1):
        y=(min(sg*1.27,sg*1.31),max(sg*1.27,sg*1.31))
        pts=[(-BL,1.08),(-BL,.86),(-7.35,.84),(-6.1,.40),(6.1,.40),(7.35,.84),(BL,.86),(BL,1.08)]
        s.poly(pts,*y,M['frame'])
        f=(min(sg*1.20,sg*1.37),max(sg*1.20,sg*1.37))
        s.box(-6.1,6.1,*f,.375,.405,M['frame'],.004); s.box(-BL,BL,*f,1.06,1.095,M['frame'],.004)
        for q in (-1,1): 
            L=math.hypot(1.25,.44); a=math.atan2(.44,1.25)
            s.box(q*6.725-L/2,q*6.725+L/2,*f,.61,.64,M['frame'],rot=Matrix.Rotation(-q*a,4,'Y') if 1 else None,piv=(q*6.725,0,.62))
        for i in range(-5,6): s.box(i*1.12-.008,i*1.12+.008,min(sg*1.31,sg*1.36),max(sg*1.31,sg*1.36),.405,1.06,M['frame'])
        # sina de culisare
        s.cyl((-BL+.1,sg*1.455,.965),(BL-.1,sg*1.455,.965),.021,M['steel'],12)
        for i in range(-9,10): s.box(i*1.2-.025,i*1.2+.025,min(sg*1.30,sg*1.46),max(sg*1.30,sg*1.46),.93,.955,M['steel'],.004)
        # volanul franei, ventil, conducte
        s.torus((-1.9,sg*1.42,.70),.185,.014,M['yel'],'Y')
        for a in range(4): s.cyl((-1.9,sg*1.42,.70),(-1.9+.18*math.cos(a*1.571+.4),sg*1.42,.70+.18*math.sin(a*1.571+.4)),.009,M['yel'],8)
        s.cyl((-1.9,sg*1.30,.70),(-1.9,sg*1.43,.70),.02,M['steel'],10)
        s.box(2.1,2.75,min(sg*1.31,sg*1.33),max(sg*1.31,sg*1.33),.58,.86,M['white'])
        for qx in (-10.6,10.6):
            s.tube([(qx,sg*1.30,.95),(qx,sg*1.36,.60),(qx,sg*1.36,.42)],.013,M['steel'],8); s.box(qx-.19,qx+.19,min(sg*1.22,sg*1.44),max(sg*1.22,sg*1.44),.40,.42,M['steel'],.004)
    s.box(-7.2,7.2,-.17,.17,.62,1.06,M['frame'],.01)
    for i in range(-10,11): s.box(i*1.05-.04,i*1.05+.04,-1.27,1.27,.90,1.06,M['frame'])
    s.cyl((-3.8,.5,.74),(-2.5,.5,.74),.19,M['bogie'],24); s.cyl((1.2,-.35,.70),(1.85,-.35,.70),.17,M['bogie'],20); s.tube([(-11.3,.32,.93),(-8,.32,.93),(-6,.32,.80),(6,.32,.80),(8,.32,.93),(11.3,.32,.93)],.022,M['steel'],10)
    # podea
    s.box(-BL+.05,BL-.05,-1.33,1.33,1.10,FL-.01,M['wood'],0)
    rp=random.Random(4)
    for i in range(-80,81):
        h=rp.uniform(0,.005); s.box(i*.137-.065,i*.137+.065,-1.328,1.328,FL-.02,FL+.001+h,M['wood'],.003)
        for yy in (-1.1,-.4,.4,1.1): s.cyl((i*.137,yy,FL),(i*.137,yy,FL+.002+h),.006,M['steel'],8)
    # capete, coama, stalp central
    for q in (-1,1):
        x=q*BL; xa,xb=sorted((x,x-q*.05)); P=[(yy,zz) for yy,zz in prof(1.38)]; full=[(-a,b) for a,b in P]+[(a,b) for a,b in P[::-1]]
        A=[s.bm.verts.new((xa,a,b)) for a,b in full];B=[s.bm.verts.new((xb,a,b)) for a,b in full]; i0=s.mi(M['end'])
        for f in [s.bm.faces.new(A),s.bm.faces.new(B[::-1])]+[s.bm.faces.new((A[i],A[(i+1)%len(A)],B[(i+1)%len(A)],B[i])) for i in range(len(A))]: f.material_index=i0
        o=(x,x+q*.09); xs=sorted(o)
        for yy in (-1.30,-.45,.45,1.30): s.box(*xs,yy-.05,yy+.05,1.05,3.95 if abs(yy)<1 else 3.1,M['end'],.01)
        for zz in (1.25,2.15,3.0): s.box(min(x,x+q*.072),max(x,x+q*.072),-1.322,1.322,zz-.047,zz+.047,M['end'],.008)
        # traversa frontala, tampoane, cupla cu surub, scara
        s.box(min(x,x+q*.10),max(x,x+q*.10),-1.32,1.32,.88,1.20,M['frame'],.012)
        for yy in (-.875,.875):
            s.box(min(x+q*.09,x+q*.13),max(x+q*.09,x+q*.13),yy-.2,yy+.2,.87,1.24,M['steel'],.01)
            s.cyl((x+q*.10,yy,1.06),(x+q*.36,yy,1.06),.115,M['bogie'],24); s.cyl((x+q*.30,yy,1.06),(x+q*.50,yy,1.06),.085,M['tread'],20); s.cyl((x+q*.50,yy,1.06),(x+q*.545,yy,1.06),.225,M['steel'],36)
        s.box(min(x,x+q*.36),max(x,x+q*.36),-.05,.05,.97,1.09,M['bogie'],.02); s.torus((x+q*.38,0,.98),.07,.026,M['bogie'],'Y',20,8)
        s.cyl((x+q*.36,0,.93),(x+q*.38,0,.55),.028,M['steel'],10); s.torus((x+q*.38,0,.48),.075,.02,M['bogie'],'X',18,6)
        for yy in (-.33,.33): s.tube([(x+q*.1,yy,.93),(x+q*.24,yy,.80),(x+q*.32,yy*.9,.62),(x+q*.40,yy*.8,.66)],.024,M['bogie'],10)
        for yy in (-1.22,1.22): s.tube([(x+q*.09,yy,1.3),(x+q*.15,yy,1.32),(x+q*.15,yy,2.35),(x+q*.09,yy,2.38)],.014,M['yel'],8)
    s.box(-BL-.06,BL+.06,-.43,.43,4.15,4.205,M['roof'],.012); s.box(-BL-.06,BL+.06,-.60,.60,4.203,4.235,M['roof'],.008); s.box(-BL-.06,BL+.06,-.10,.10,4.232,4.27,M['roof'],.01)
    for sg in (-1,1): s.strip([(sg*a,b) for a,b in prof(1.36)],-.05,.05,M['post'],thick=-.06 if sg<0 else .06)
    s.box(-BL+.06,BL-.06,-.16,.16,4.02,4.15,M['inner'],.01)
    for sg in (-1,1): s.box(-BL+.06,BL-.06,sg*.30-.02,sg*.30+.02,4.08,4.15,M['inner'])
    body=s.obj(name+'_corp',root)
    T=[('C',1),('F',2),('R',3),('M',5),('A',6),('R',7),('F',8),('A',9)]; L={(-1,1):T,(-1,-1):[],(1,-1):[(a,9-b) for a,b in T],(1,1):[]}
    W={}
    for sd in (-1,1):
        for h in (-1,1): w=wall(M,sd,h,L[(sd,h)] if letters else []); w.parent=root; W[(sd,h)]=w
    if opened: W[(-1,1)].location=(-opened*(BL-.05),-.115*min(1,opened*8),.0)
    if cargo: crates(M,root)
    return root,W
def crate(M,seed=0):
    """lada de lemn cu 20 de focoase: ~58x48x22 cm"""
    r=random.Random(seed); s=Mesh(); w=M['lada']; L,B,H=.58,.48,.22
    for z in (0,.075,.15):
        for sg in (-1,1): s.box(-L/2,L/2,sg*B/2-.009,sg*B/2+.009,z+.003,z+.070,w,.002); s.box(sg*L/2-.009,sg*L/2+.009,-B/2,B/2,z+.003,z+.070,w,.002)
    for i in range(5): s.box(-L/2-.005,L/2+.005,-B/2+i*B/5+.002,-B/2+(i+1)*B/5-.002,H,H+.016,w,.002)
    s.box(-L/2,L/2,-B/2,B/2,-.01,.004,w)
    for x in (-.2,.2):
        for sg in (-1,1): s.box(x-.03,x+.03,sg*(B/2+.010)-.010,sg*(B/2+.010)+.010,0,H,w,.002)
        s.box(x-.03,x+.03,-B/2,B/2,H+.016,H+.034,w,.002)
    for sg in (-1,1): s.tube([(sg*(L/2+.01),-.09,.13),(sg*(L/2+.045),-.07,.10),(sg*(L/2+.045),.07,.10),(sg*(L/2+.01),.09,.13)],.007,M['franghie'],8)
    return s.obj('lada')
def pallet(M,root,x,y):
    s=Mesh();w=M['palet']
    for i in range(7): s.box(x-.6+i*.183,x-.6+i*.183+.10,y-.4,y+.4,FL+.122,FL+.144,w,.002)
    for yy in (-.35,0,.35):
        for xx in (-.53,0,.53): s.box(x+xx-.07,x+xx+.07,y+yy-.05,y+yy+.05,FL+.022,FL+.10,w,.003)
        s.box(x-.6,x+.6,y+yy-.05,y+yy+.05,FL+.10,FL+.122,w); s.box(x-.6,x+.6,y+yy-.05,y+yy+.05,FL,FL+.022,w)
    s.obj('palet',root)
def crates(M,root):
    c=crate(M); c.hide_render=True; r=random.Random(3); top=FL+.15
    def put(x,y,z,a):
        o=D.objects.new('lada_i',c.data); bpy.context.scene.collection.objects.link(o); o.parent=root; o.location=(x,y,z); o.rotation_euler=(0,0,a)
    # doua paleti plini, unul la marginea usii din care lipsesc patru lazi
    for px,py,lay in ((6.0,.25,4),(7.6,.15,3),(9.1,-.72,2)):
        pallet(M,root,px,py)
        for l in range(lay):
            for i in (-1,1):
                for j in (-1,1):
                    if (px==9.1 and (l==1)): continue
                    put(px+i*.30,py+j*.245 if 1 else 0,top+l*.262,r.uniform(-.03,.03))
