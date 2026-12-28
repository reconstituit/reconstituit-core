"""Trenul întreg și travellingul de la jandarmi (primul vagon) la vagonul 13. ADR 006: planul-cheie din scenele 2 și 10.
USA=0 (închisă, sigiliu întreg) sau USA=.42 (deschisă). FR=a-b cadre (30 fps) sau listă 1,200,400. 16 vagoane: 7 cu pereți culisanți (România Liberă: 16 vagoane, 7 cu marfă)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,math,time
from kit import *
import wagon as W, loco as L, scena
W.D=D; W.bpy=bpy; t0=time.time()
FPS=30; DUR=22.0; N=int(FPS*DUR); USA=float(os.environ.get('USA','0')); LOCO=os.environ.get('LOCO','ea')
fr=os.environ.get('FR','1'); FR=list(range(int(fr.split('-')[0]),int(fr.split('-')[1])+1)) if '-' in fr else [int(q) for q in fr.split(',')]
TREN='A H H Cn G H Cg H H A2 Cn H 13 Cn A2 G'.split(); LG={'H':W.LOB,'13':W.LOB,'A':14.02,'A2':14.02,'Cn':14.0,'Cg':14.0,'G':14.04}
pos=[0.]
for a,b in zip(TREN,TREN[1:]): pos.append(pos[-1]-(LG[a]+LG[b])/2)
X13=pos[12]; XL=X13-.215   # incuietoarea vagonului 13
def ss(t): t=max(0,min(1,t)); return t*t*t*(t*(6*t-15)+10)
def drum(t,t0=1.4,t1=19.2,r=4.6):
    """0..1: porneste si se opreste lin, viteza constanta la mijloc"""
    T=t1-t0; u=max(0,min(T,t-t0)); f=lambda u: u/2-r/(2*math.pi)*math.sin(math.pi*u/r); v=T-r
    if u<r: q=f(u)
    elif u>T-r: q=v-f(T-u)
    else: q=r/2+(u-r)
    return q/v
def cadru(f):
    t=(f-1)/FPS; q=drum(t); a=ss((t-1.2)/3.6); b=ss((t-14.8)/4.8); p=ss((t-18.2)/3.8)
    x0=1.9-.25*t/1.4 if t<1.4 else 1.65; xe=XL+1.35; x=x0+(xe-x0)*q-p*.95
    y=-5.0-3.9*a*(1-b)+2.05*b+p*.62; z=1.70+.45*a*(1-b)-.02*b-p*.06
    # privirea: usa jandarmilor -> in lungul trenului -> incuietoarea
    T0=Vector((-.15,.3,2.15)); T1=Vector((x-6.4,0,2.0)); T2=Vector((XL,-1.55,1.66)); tg=T0.lerp(T1,a).lerp(T2,b)
    if USA>0:   # usa deschisa: se opreste in fata deschizaturii, cu lazile in cadru
        xe=X13+11.0; x=x0+(xe-x0)*q-p*1.0; y=-5.0-3.9*a*(1-b)+.35*b+p*1.25; z=1.70+.45*a*(1-b)+.25*b
        T1=Vector((x-6.4,0,2.0)); T2=Vector((X13+8.55,-.2,1.78)); tg=T0.lerp(T1,a).lerp(T2,b)
    return Vector((x,y,z)),tg
if __name__=='__main__':
    reset(); sc=bpy.context.scene; F=lambda n: print(n,round(time.time()-t0),flush=True); M=L.mats(W.materials()); W.alte_materiale(M)
    M['lada']=simple('lada',(.115,.125,.062),(.06,.062,.033),5,.8,0,.004,(1,7,7)); M['franghie']=simple('franghie',(.42,.33,.2),(.25,.19,.11),60,.95); M['palet']=simple('palet',(.42,.31,.19),(.24,.17,.10),7,.9,0,.004,(1,8,8)); M['rucsac']=simple('rucsac',(.030,.034,.045),(.05,.05,.055),18,.95)
    r=(L.ea if LOCO=='ea' else L.da)(M); r.location.x=7.01+(9.9 if LOCO=='ea' else 8.5)
    base={}
    xs=[cadru(f)[0].x for f in FR]
    for i,(k,x) in enumerate(zip(TREN,pos)):
        n=f'v{i+1}'
        if k=='A': o,_=W.acoperit(M,n,usa=float(os.environ.get('JUSA','.34')),lumina=float(os.environ.get('JLUM','160')))   # ochiul de lumina: jandarmii sunt inauntru, usa doar intredeschisa
        elif k=='13': o,_=W.wagon(M,n,opened=USA,cargo=USA>0)
        elif k in base: o=W.copie(base[k],n)
        else: o={'H':lambda:W.wagon(M,n)[0],'A2':lambda:W.acoperit(M,n)[0],'Cn':lambda:W.cisterna(M,n)[0],'Cg':lambda:W.cisterna(M,n,'cist_g')[0],'G':lambda:W.gondola(M,n)[0]}[k](); base[k]=o
        o.location.x=x
        if k in('Cn','G','A2') and i%2: o.rotation_euler.z=math.pi
    F('tren'); scena.scena(M,LOCO=='ea',min(xs),max(xs))
    cd=D.cameras.new('cam'); cam=D.objects.new('cam',cd); sc.collection.objects.link(cam); sc.camera=cam; cd.lens=27; cam.rotation_mode='QUATERNION'; cd.dof.use_dof=True; cd.dof.aperture_fstop=8
    last=None
    for f in sorted({g for q in FR for g in (q-1,q,q+1)}):
        p,tg=cadru(f); cam.location=p; q=(tg-p).to_track_quat('-Z','Y')
        if last and last.dot(q)<0: q.negate()
        last=q; cam.rotation_quaternion=q; cd.dof.focus_distance=(tg-p).length
        cam.keyframe_insert('location',frame=f); cam.keyframe_insert('rotation_quaternion',frame=f); cd.dof.keyframe_insert('focus_distance',frame=f)
    scena.setari(); sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=.32; sc.render.fps=FPS; sc.frame_end=N
    out=os.environ.get('SB_OUT','/tmp/tr/f_'); os.makedirs(os.path.dirname(out),exist_ok=True); print('construit',round(time.time()-t0),'s; X13',round(X13,1),flush=True)
    for f in FR: sc.frame_set(f); sc.render.filepath=f'{out}{f:04d}'; bpy.ops.render.render(write_still=True); print('gata',f,round(time.time()-t0),flush=True)
