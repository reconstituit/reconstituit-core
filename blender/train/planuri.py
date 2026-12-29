"""Planurile 3D scurte ale ep. 002 (în afară de cele două travelling-uri): cadre fixe și clipuri cu trenul.
PLAN=r_cade FR=1-150 (sau 1) SB_RES SB_SAMPLES SB_OUT. Fiecare plan are ora și lumina lui (ADR 006: lumina spune ora)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,math,json
from mathutils import Vector,Quaternion
AICI=os.path.dirname(os.path.abspath(__file__))
def ss(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def L(a,b,t): return tuple(p+(q-p)*t for p,q in zip(a,b))
X13=-214.3   # se recalculează în tren(); aici doar pentru referință
ZI=dict(HAZE='.0009'); SEARA=dict(SUNEL='13',SKY='.20',HAZE='.0014',SUNR='228'); DIM=dict(SUNEL='9',SKY='.36',HAZE='.0100',SUNR='205'); NOAPTE=dict(NOAPTE='1',HAZE='.0022')
# w(x): poziție relativă la vagonul 13; l(x): relativă la locomotivă; altfel absolut
P={
"r_gara":   dict(n=162,loco='da',env=ZI,usa=.42,rel='l',off=lambda t:-13.5*(1-ss(t/4.6))**1.0 if t<4.6 else 0,cam=lambda t:((21,-7.6,1.75),(2,-.3,2.1),30)),
"r_cimpie": dict(n=120,loco='ea',cat=1,env=dict(ZI,SUNEL='28',SUNR='225'),usa=.0,rel='l',off=lambda t:-52+21*t,cam=lambda t:((10,-15,2.3),(-6+3.2*t,0,2.2),30),abs=1),
"r_stanesti":dict(n=126,loco='da',env=ZI,usa=.42,rel='l',off=lambda t:-15*(1-t/4.2)**2,cam=lambda t:((27,-21,3.2),(-4,0,1.9),34)),
"r_cade":   dict(n=162,loco='ea',cat=1,env=DIM,usa=.42,rel='w',lazi=1,cam=lambda t:((11.7-.25*t/5,-5.3,.42),(8.35,-2.0,.62),30),fs=5.6),
"r_cade_v": dict(n=132,loco='ea',cat=1,env=DIM,usa=.42,rel='w',lazi=1,cam=lambda t:((9.9-.18*t/4.4,-5.6,.50),(8.35,-1.55,1.02),34),fs=5.6),
"r_vine_v": dict(n=108,loco='ea',cat=1,env=dict(SEARA,SUNEL='9',HAZE='.0030'),usa=0,rel='l',off=lambda t:-66+26*t,cam=lambda t:((9.5,-3.7,.85),(-26,-.5,2.6),25),blur=.5,fs=8),
"r_langa_v":dict(n=100,loco='ea',cat=1,env=dict(SEARA,SUNEL='9',HAZE='.0030'),usa=0,rel='w',off=lambda t:21*t,cam=lambda t:((12.5+21*t-1.5*t,-3.15,.75+.02*math.sin(t*23)),(-6+21*t,-1.0,1.9),24),blur=.5,fs=8),
"r_final":  dict(n=210,loco='da',env=SEARA,usa=.42,rel='w',leag=1,cam=lambda t:(L((-3.62,-2.75,1.74),(-4.02,-2.30,1.60),ss(t/7)),(-4.40,-1.60,1.575),50),fs=4),
"r_sigiliu_rupt":dict(loco='da',env=ZI,usa=0,sig='rupt',rel='w',cam=lambda t:((.82,-2.28,1.72),(.24,-1.55,1.61),50),fs=4),
"r_deschis":dict(loco='da',env=ZI,usa=.42,rel='w',cam=lambda t:((12.2,-4.4,1.95),(7.2,-.2,1.9),28)),
"r_lazi":   dict(loco='da',env=ZI,usa=.42,rel='w',cam=lambda t:((9.9,-2.15,2.05),(8.55,-.35,1.62),30),fs=5.6),
"r_titlu":  dict(loco='ea',cat=1,env=dict(NOAPTE,HAZE='.0045'),usa=0,rel='l',cam=lambda t:((24,-6.4,1.2),(-10,-.6,3.1),27)),
"r_amestec1":dict(loco='ea',cat=1,env=SEARA,usa=0,rel='v4',cam=lambda t:((15,-13.5,2.0),(-3,0,2.2),30)),
"r_amestec2":dict(loco='ea',cat=1,env=SEARA,usa=0,rel='v7',cam=lambda t:((-13,-10.5,3.6),(4,0,2.2),30)),
"r_sigiliu_zi":dict(loco='ea',cat=1,env=SEARA,usa=0,rel='w',cam=lambda t:((.95,-2.35,1.55),(.22,-1.55,1.65),50),fs=4),
"r_predeal":dict(loco='ea',cat=1,env=dict(NOAPTE,HAZE='.0050'),usa=0,rel='v9',cam=lambda t:((16,-8.8,2.6),(-14,0,2.0),30)),
"r_schimb": dict(loco='da',cat=1,env=dict(ZI,SUNEL='34'),usa=.42,rel='l',cam=lambda t:((-4,-8.2,1.7),(-9.5,-.4,1.5),32)),
"r_giurgiu2":dict(loco='da',env=ZI,usa=.42,rel='l',cam=lambda t:((13,-10.5,1.6),(-3,0,2.3),28)),
"r_stanesti2":dict(loco='da',env=ZI,usa=.42,rel='v5',cam=lambda t:((30,-27,4.2),(-8,0,1.6),32)),
"r_vagon1": dict(loco='da',env=ZI,usa=.42,rel='v1',cam=lambda t:((9,-5.4,5.2),(-20,-.6,1.6),30)),
"r_trece":  dict(loco='ea',cat=1,env=DIM,usa=0,rel='v3',off=lambda t:19*t,cam=lambda t:((8,-7.2,1.9),(-6,0,2.1),30),blur=.5),
"r_chitila":dict(loco='ea',cat=1,env=DIM,usa=0,rel='w',cam=lambda t:((-17,-9.5,2.4),(6,0,2.0),30)),
}
def fizica(o0,cad,n,scrie):
    """patru lăzi împinse din ușă, căzute pe balast: Bullet, o singură dată, salvat în lazi.json"""
    sc=bpy.context.scene; bpy.ops.rigidbody.world_add(); w=sc.rigidbody_world; w.substeps_per_frame=40; w.solver_iterations=60; w.point_cache.frame_end=n+5; sc.render.fps=30
    def rb(o,t,f=.8,b=.12,m=22):
        bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.rigidbody.object_add(type=t); r=o.rigid_body; r.friction=f; r.restitution=b; r.mass=m; r.collision_shape='BOX'; r.collision_margin=.002; r.use_margin=True; o.select_set(False); return r
    bpy.ops.mesh.primitive_cube_add(size=1,location=(o0,-6,-.262-.5)); g=bpy.context.object; g.scale=(40,14,1); bpy.ops.object.transform_apply(location=False,rotation=False); rb(g,'PASSIVE',.95,.05)
    B=[]
    for i,(f0,dx,yaw,vy,sp) in enumerate(cad):
        bpy.ops.mesh.primitive_cube_add(size=1,location=(o0+dx,-1.0,1.345)); o=bpy.context.object; o.scale=(.60,.50,.25); bpy.ops.object.transform_apply(location=False,rotation=False); r=rb(o,'ACTIVE'); r.linear_damping=.02; r.angular_damping=.12
        # împinsă peste prag: cinematic până la f0, apoi liberă
        r.kinematic=True; k0=max(1,f0-16); o.rotation_euler=(0,0,yaw)
        o.location.y=-1.0; o.keyframe_insert('location',frame=k0); o.keyframe_insert('rotation_euler',frame=k0)
        o.location.y=-1.0-vy*16/30; o.location.z=1.345-.03; o.rotation_euler=(sp,0,yaw+.05); o.keyframe_insert('location',frame=f0); o.keyframe_insert('rotation_euler',frame=f0)
        r.keyframe_insert('kinematic',frame=f0-1); r.kinematic=False; r.keyframe_insert('kinematic',frame=f0); B.append(o)
    R=[]
    for f in range(1,n+1):
        sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); q=[]
        for o in B: m=o.evaluated_get(dg).matrix_world; q.append([round(v,5) for v in (*(m.translation-Vector((o0,0,0))),*m.to_quaternion())])
        R.append(q)
    json.dump(R,open(scrie,'w')); return R
CAD=[(22,8.35,.10,1.25,.30),(66,8.95,-.22,1.45,.38),(100,7.75,.35,1.15,.26),(126,8.55,-.05,1.6,.42)]
if __name__=='__main__':
    pn=os.environ['PLAN']; S=P[pn]
    for k,v in S['env'].items(): os.environ.setdefault(k,v)
    from kit import *
    import wagon as W, loco as LO, scena
    import time; t0=time.time(); W.D=D; W.bpy=bpy
    if '--fizica' in sys.argv: reset(); r=fizica(0,CAD,162,AICI+'/lazi.json'); [print(f,r[f-1]) for f in (22,40,90,162)]; sys.exit()
    fr=os.environ.get('FR','1'); FR=list(range(int(fr.split('-')[0]),int(fr.split('-')[1])+1)) if '-' in fr else [int(q) for q in fr.split(',')]
    reset(); sc=bpy.context.scene; M=LO.mats(W.materials()); W.alte_materiale(M)
    M['lada']=simple('lada',(.115,.125,.062),(.06,.062,.033),5,.8,0,.004,(1,7,7)); M['franghie']=simple('franghie',(.42,.33,.2),(.25,.19,.11),60,.95); M['palet']=simple('palet',(.42,.31,.19),(.24,.17,.10),7,.9,0,.004,(1,8,8)); M['rucsac']=simple('rucsac',(.030,.034,.045),(.05,.05,.055),18,.95)
    TREN='A H H Cn G H Cg H H A2 Cn H 13 Cn A2 G'.split(); LG={'H':W.LOB,'13':W.LOB,'A':14.02,'A2':14.02,'Cn':14.0,'Cg':14.0,'G':14.04}; pos=[0.]
    for a,b in zip(TREN,TREN[1:]): pos.append(pos[-1]-(LG[a]+LG[b])/2)
    xl=7.01+(9.9 if S['loco']=='ea' else 8.5); r=S['rel']; X0=pos[12] if r=='w' else xl if r=='l' else pos[int(r[1:])-1]
    c=D.objects.new('tren',None); sc.collection.objects.link(c)
    off=S.get('off',lambda t:0); cam_=S['cam']; mis='off' in S
    # planurile cu trenul în mers se filmează mai în spate, unde decorul e complet pe ambele părți
    S0=-60. if mis else 0.
    p0=[cam_((f-1)/30)[0][0]+X0+S0 for f in FR]; lo=min(p0)-(260 if r=='l' or mis else 130); hi=max(p0)+60
    lc=(LO.ea if S['loco']=='ea' else LO.da)(M); lc.location.x=xl; lc.parent=c
    if S['env'].get('NOAPTE') and S['loco']=='ea':   # farurile aprinse
        em=D.materials.new('far_ap'); em.use_nodes=True; b=em.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.86,.62,1); b.inputs['Emission Strength'].default_value=60
        for y,z,x,e in ((0,3.98,9.08,2600),(.80,1.95,9.36,900),(-.80,1.95,9.36,900)):
            q=Mesh(); q.cyl((x-.02,y,z),(x-.012,y,z),.085,em,24); q.obj('far_ap',lc); l=D.lights.new('far','SPOT'); l.energy=e; l.color=(1,.86,.62); l.spot_size=.42; l.spot_blend=.7; l.shadow_soft_size=.06; o=D.objects.new('far',l); sc.collection.objects.link(o); o.parent=lc; o.location=(x+.02,y,z); o.rotation_euler=Vector((1,0,-.045)).to_track_quat('-Z','Y').to_euler()
    base={}; rupt=None
    for i,(k,x) in enumerate(zip(TREN,pos)):
        if not lo<x+S0<hi and k not in('A',): continue
        n=f'v{i+1}'
        if k=='A': o,_=W.acoperit(M,n,usa=.34,lumina=160)
        elif k=='13':
            o,w13=W.wagon(M,n,opened=S['usa'],cargo=S['usa']>0,sigiliu=S.get('sig')); rupt=w13[(-1,1)]
        elif k in base: o=W.copie(base[k],n)
        else: o={'H':lambda:W.wagon(M,n)[0],'A2':lambda:W.acoperit(M,n)[0],'Cn':lambda:W.cisterna(M,n)[0],'Cg':lambda:W.cisterna(M,n,'cist_g')[0],'G':lambda:W.gondola(M,n)[0]}[k](); base[k]=o
        o.location.x=x; o.parent=c
        if k in('Cn','G','A2') and i%2: o.rotation_euler.z=math.pi
    lz=[]
    if S.get('lazi'):
        T=json.load(open(AICI+'/lazi.json')); src=W.crate(M,7); src.hide_render=True
        for i in range(4): o=D.objects.new(f'cade{i}',src.data); sc.collection.objects.link(o); o.rotation_mode='QUATERNION'; lz.append(o)
    scena.scena(M,bool(S.get('cat')),min(p0),max(p0))
    cd=D.cameras.new('cam'); cam=D.objects.new('cam',cd); sc.collection.objects.link(cam); sc.camera=cam; cam.rotation_mode='QUATERNION'; cd.dof.use_dof=True; cd.dof.aperture_fstop=S.get('fs',8)
    last=None; ql=[None]*4
    for f in sorted({g for q in FR for g in (q-1,q,q+1)}):
        t=(f-1)/30; p,tg,le=cam_(t); p=Vector(p)+Vector((X0+S0,0,0)); tg=Vector(tg)+Vector((X0+S0,0,0)); cam.location=p; q=(tg-p).to_track_quat('-Z','Y')
        if last and last.dot(q)<0: q.negate()
        last=q; cam.rotation_quaternion=q; cd.lens=le; cd.dof.focus_distance=(tg-p).length
        for o,d in ((cam,'location'),(cam,'rotation_quaternion')): o.keyframe_insert(d,frame=f)
        cd.dof.keyframe_insert('focus_distance',frame=f); cd.keyframe_insert('lens',frame=f)
        c.location.x=S0+off(t); c.keyframe_insert('location',frame=f)
        for i,o in enumerate(lz):
            v=T[max(0,min(len(T)-1,f-1))][i]; o.location=(X0+S0+v[0],v[1],v[2]); qq=Quaternion(v[3:]); o.location+=qq@Vector((0,0,-.119))
            if ql[i] and ql[i].dot(qq)<0: qq.negate()
            ql[i]=qq; o.rotation_quaternion=qq; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
    scena.setari(); sc.render.use_motion_blur=mis or bool(S.get('lazi')); sc.render.motion_blur_shutter=S.get('blur',.45); sc.render.fps=30; sc.frame_end=700
    out=os.environ.get('SB_OUT','/tmp/pl/')+pn+'_'; os.makedirs(os.path.dirname(out),exist_ok=True); print('construit',round(time.time()-t0),flush=True)
    for f in FR: sc.frame_set(f); sc.render.filepath=f'{out}{f:04d}'; bpy.ops.render.render(write_still=True); print('gata',f,round(time.time()-t0),flush=True)
