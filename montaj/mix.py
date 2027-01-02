"""EP=<repo>/video python core/montaj/mix.py <core> <voce_dir> <sfx_dir> <out.wav>: voce, muzică de acțiune (ADR 007), efecte foarte discrete, -14 LUFS"""
import sys,os,subprocess,numpy as np,pyloudnorm as pyln
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
from scipy.io import wavfile
HERE=os.path.dirname(os.path.abspath(__file__)); CORE,VD,SD,OUT=sys.argv[1:5]; sys.path[:0]=[os.environ.get("EP","video"),HERE,CORE+"/sound"]
import tl,plan,heist_tracks as HT,voice_chain as VC
SR=44100; L,SH,TOT=tl.build(); N=int(TOT/tl.FPS*SR); START={}; END={}
for a_,x in enumerate(SH):   # prima apariție a planului; dacă planul continuă în următorul, efectul ține până la capăt
    if x["id"] not in START: START[x["id"]]=x["t0"]/tl.FPS; END[x["id"]]=x["t1"]/tl.FPS; z=x["id"]
    elif a_ and SH[a_-1]["id"]==x["id"]==z: END[z]=x["t1"]/tl.FPS
def load(p): return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"]),np.float32).astype(np.float64)
def loud(x):
    e=np.sqrt(np.convolve(x*x,np.ones(2205)/2205,"same")); q=e[e>e.max()*.12]; return 20*np.log10(np.sqrt(np.mean(q**2))+1e-9)
def put(b,x,t,g=1.):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(b)-i); 
    if n>0: b[i:i+n]+=x[:n]*g
def fades(x,a,b):
    x=x.copy(); a=int(a*SR); b=int(b*SR)
    if a: x[:a]*=.5-.5*np.cos(np.linspace(0,np.pi,a))
    if b: x[-b:]*=.5+.5*np.cos(np.linspace(0,np.pi,b))
    return x
rng=np.random.default_rng(3); ir=rng.normal(size=int(.35*SR))*np.exp(-np.linspace(0,7,int(.35*SR))); ir=sosfilt(butter(2,[250,4500],"bandpass",fs=SR,output="sos"),ir); ir/=np.sqrt((ir**2).sum())
voice=np.zeros(N); act=np.zeros(N)
for k,v in tl.V.items():
    p=f"{VD}/{k}.mp3"
    fin=k==getattr(plan,"P","")+"Z"   # ADR 013: replica de abonare, pe ecranul de final
    if (k not in L and not fin) or not os.path.exists(p): print("lipsă voce",k); continue
    x=VC.chain(load(p),SR).astype(np.float64); t=L["Z"][0]+.5 if fin else L[k][0]; put(voice,x,t); i=int(t*SR); act[i:i+len(x)]=1
vl=pyln.Meter(SR).integrated_loudness(voice); voice*=10**((-16-vl)/20)
# ---- muzica: de acțiune, din când în când, la momentele-cheie (ADR 007)
mus=np.zeros(N); A=lambda k:L[k][0]; Z=lambda k:sum(L[k])
M=[(n,A(a)+oa,(TOT/30-.1 if b=="END" else A(b))+ob,fi,fo,g) for n,a,oa,b,ob,fi,fo,g in plan.MUZICA]
for q,(n,a,b,fi,fo,g) in enumerate(M):   # piesele alese de proprietar; la reluare, din alt loc al piesei
    of=int(({"heist":17.143,"vault_run":7.742,"memory_piano":0}[n]*sum(z[0]==n for z in M[:q]))*SR); x=getattr(HT,n)(b-a+8+of/SR)[of:of+int((b-a)*SR)]; x=x*10**((-20-pyln.Meter(SR).integrated_loudness(x))/20); put(mus,fades(x,fi,fo),a,10**(g/20)); print("muzică",n,round(a,1),round(b,1))
s=np.ones(int(.5*SR))/int(.5*SR); du=fftconvolve(act,s,"same").clip(0,1); mus*=10**((-12.5+4.5*(1-du))/20)
# ---- lovituri joase
def hit(f0=62,f1=31,d=2.6): t=np.arange(int(d*SR))/SR; f=f1+(f0-f1)*np.exp(-t*7); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.1)*np.minimum(1,t/.008)
def hit(f0=62,f1=31,d=2.6): t=np.arange(int(d*SR))/SR; f=f1+(f0-f1)*np.exp(-t*7); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.1)*np.minimum(1,t/.008)
sfx=np.zeros(N)
def bp(x,a,b): return sosfilt(butter(2,[a,b],"bandpass",fs=SR,output="sos"),x)
def valuri(d): t=np.arange(int(d*SR))/SR; e=.35+.65*(.5+.5*np.sin(2*np.pi*t/6.3-1.2))**2; return bp(rng.normal(size=len(t)),120,2600)*e
def jet(d): t=np.arange(int(d*SR))/SR; e=np.exp(-((t-d*.45)/(d*.28))**2); return bp(rng.normal(size=len(t)),60,900)*e
def bubuit(d=4.): t=np.arange(int(d*SR))/SR; x=sosfilt(butter(2,150,fs=SR,output="sos"),rng.normal(size=len(t))); return x*np.exp(-t*1.5)*np.minimum(1,t/.02)
def motor(d):
    """motor stelar de avion: impulsuri de aprindere la ~95 Hz + elice"""
    t=np.arange(int(d*SR))/SR; f=95+3*np.sin(2*np.pi*.35*t); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(ph*k)/k**.8 for k in(.5,1,1.5,2,3,4)); x*=.75+.25*np.sin(ph/4.5); return sosfilt(butter(2,[45,1500],"bandpass",fs=SR,output="sos"),np.tanh(x*.6)+.35*rng.normal(size=len(t))*(.5+.5*np.sin(ph/2)))
def vant(d): t=np.arange(int(d*SR))/SR; return bp(rng.normal(size=len(t)),150,900)*(.55+.45*np.sin(2*np.pi*t/4.7+1))
def sirena(d): t=np.arange(int(d*SR))/SR; f=300+130*np.clip(np.sin(2*np.pi*t/2.2),0,1)**.5; return bp(np.sin(2*np.pi*np.cumsum(f)/SR),200,900)*(np.sin(2*np.pi*t/2.2)>0)
def oras(d): return bp(rng.normal(size=int(d*SR)),180,1400)
def at(k,o=0.): return (START[k] if k in START else L[k][0])+o
for (k,o),g in plan.LOVITURI: t=at(k,o); put(sfx,hit(),t,g)
# ambianțe sintetizate: nume, plan, decalaj, durată, nivel
G=dict(valuri=valuri,jet=jet,bubuit=bubuit,oras=oras,motor=motor,vant=vant,sirena=sirena)
for fn,s_,o,d,lv in plan.AMBIANTE:
    fn=G[fn]
    if s_ in START or s_ in L: x=fades(fn(d),.6,.9); put(sfx,x,at(s_,o),10**((lv-loud(x))/20))
for pre,(fn,lv) in getattr(plan,"AMB_ID",{}).items():   # ambianță automată sub fiecare plan al cărui id începe cu pre; planurile lipite = un singur sunet
    R=[]
    for x in SH:
        if x["id"].startswith(pre):
            q=[x["t0"]/tl.FPS,x["t1"]/tl.FPS]; q[1]=min(q[1],q[0]+getattr(plan,"AMB_MAX",{}).get(x["id"],99))   # sunetul se oprește odată cu motorul
            if R and q[0]-R[-1][1]<.1: R[-1][1]=q[1]
            else: R.append(q)
    for q0,q1 in R: x=fades(G[fn](q1-q0+.9),.35,.8); put(sfx,x,q0-.15,10**((lv-loud(x))/20))
F=plan.EFECTE
F=[q for q in F if q[1] in START]
for n,s_,o,lv in F:
    x=load(f"{SD}/{n}.mp3"); mx=END[s_]-START[s_]-o+.45; x=x[:int(max(.4,mx)*SR)]; x=fades(x,.05 if n not in("wire_snap","breach","pistol_drop","tick","camera_flash","crate_ballast","hammer_crate","coupling") else .003,min(.6,len(x)/SR/3)); g=10**((lv-loud(x))/20); pk=np.abs(x).max()*g
    if pk>.22: g*=.22/pk
    put(sfx,x,START[s_]+o,g)
# aer de noapte, abia perceptibil, ca să nu existe liniște digitală
air=sosfilt(butter(2,[90,900],"bandpass",fs=SR,output="sos"),rng.normal(size=N)); air*=10**(-61/20)/np.sqrt(np.mean(air**2))
st=np.stack([voice+mus+sfx+air]*2,1); w=int(.011*SR); m2=np.roll(mus+.6*sfx,w); m2=sosfilt(butter(1,300,"highpass",fs=SR,output="sos"),m2)*.35; st[:,0]+=m2; st[:,1]-=m2
st=fades(st[:,0],.05,.8)[:,None]*[1,0]+fades(st[:,1],.05,.8)[:,None]*[0,1]
me=pyln.Meter(SR); st*=10**((-14-me.integrated_loudness(st))/20); c=10**(-2.4/20)
for _ in range(2):
    pk=np.abs(st).max(1); g=np.minimum(1,c/np.maximum(pk,1e-9)); from scipy.ndimage import minimum_filter1d,uniform_filter1d
    g=uniform_filter1d(minimum_filter1d(g,441),441); st*=g[:,None]; st*=10**((-14-me.integrated_loudness(st))/20)
st=np.clip(st,-c,c); print("LUFS",round(me.integrated_loudness(st),2),"vârf",round(20*np.log10(np.abs(st).max()),2),"durată",round(len(st)/SR,2))
wavfile.write(OUT,SR,(st*32767).astype(np.int16))
for n,b in(("voce",voice),("muzică",mus),("efecte",sfx)): print(n,"LUFS",round(me.integrated_loudness(b),1))
