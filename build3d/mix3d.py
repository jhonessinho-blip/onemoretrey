# python3 mix3d.py NAME [semente] [tom] : trilha + efeitos automaticos (NAME_ev.json) + narracao -> NAME_mix.wav
import sys
NM=sys.argv[1];SEED=int(sys.argv[2]) if len(sys.argv)>2 else 1;KEY=int(sys.argv[3]) if len(sys.argv)>3 else 0
import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
V=json.load(open(NM+'.json'));SEG={s[0]:s for s in V['segs']};at=lambda i,f=0:SEG[i][1]+(SEG[i][2]-SEG[i][1])*f
sr=48000;n=int(V['dur']*sr);rng=np.random.default_rng(SEED)
v,s0=sf.read(NM+'.wav');v=resample_poly(v,2,1)[:n];v=np.pad(v,(0,n-len(v)))
v=sosfilt(butter(2,80,'hp',fs=sr,output='sos'),v);e=np.sqrt(np.convolve(v**2,np.ones(960)/960,'same'));v=v/np.maximum(e/.13,1)**.45;v=v/np.abs(v).max()*.86
mus=np.zeros((n+sr*3,2));fx=np.zeros((n+sr*3,2))
def put(b,x,t,g=1,p=0):
    i=int(t*sr)
    if i<0 or i>=n:return
    m=min(len(x),len(b)-i);b[i:i+m,0]+=x[:m]*g*(1-max(p,0)*.6);b[i:i+m,1]+=x[:m]*g*(1+min(p,0)*.6)
f=lambda m:440*2**((m-69)/12)
def pluck(m,d=.5):
    t=np.arange(int(d*sr))/sr;return (np.sin(2*np.pi*f(m)*t)+.35*np.sin(4*np.pi*f(m)*t)*np.exp(-t*14)+.18*np.sin(2*np.pi*f(m)*4*t)*np.exp(-t*30))*np.exp(-t*7)*np.minimum(t*400,1)
def bass(m,d=.34):
    t=np.arange(int(d*sr))/sr;return np.tanh(1.6*np.sin(2*np.pi*f(m)*t))*np.exp(-t*4)*np.minimum(t*200,1)*np.minimum((d-t)*60,1)
def pad(ns,d):
    t=np.arange(int(d*sr))/sr;x=sum(np.sin(2*np.pi*f(m)*t*(1+k*.0015))+.3*np.sin(4*np.pi*f(m)*t) for k,m in enumerate(ns));return x*np.minimum(t*4,1)*np.minimum((d-t)*4,1)
t=np.arange(int(.28*sr))/sr;kick=np.sin(2*np.pi*(48*t+16*(1-np.exp(-t*32))))*np.exp(-t*13)
nz=lambda d:rng.standard_normal(int(d*sr))
hat=sosfilt(butter(3,8000,'hp',fs=sr,output='sos'),nz(.06))*np.exp(-np.arange(int(.06*sr))/sr*70)
clap=sosfilt(butter(2,[1100,5000],'bp',fs=sr,output='sos'),nz(.18))*np.exp(-np.arange(int(.18*sr))/sr*26)
PR=[[[60,64,67,71],[57,60,64,67],[53,57,60,64],[55,59,62,65]],[[57,60,64,67],[53,57,60,64],[60,64,67,71],[55,59,62,65]],[[53,57,60,64],[55,59,62,65],[57,60,64,67],[60,64,67,71]],[[60,64,67,71],[55,59,62,65],[57,60,64,67],[53,57,60,64]]]
bp=60/[112,104,118,108,122][SEED%5];ch=[[k+KEY for k in c] for c in PR[SEED%4]];bar=0;T=0
arp=[[0,2,1,3,2,1,3,2],[0,1,2,3,2,3,1,2],[3,2,1,0,1,2,3,1]][SEED%3]
while T<V['dur']:
    c=ch[bar%4];full=T>3.2 and T<V['dur']-2.4
    put(mus,pad(c,bp*4),T,.022)
    for k in range(8):
        put(mus,pluck(c[arp[k]]+12),T+k*bp/2,.085,(-1)**k*.5)
        if full:put(mus,hat,T+k*bp/2+bp/4*0,.05 if k%2 else .03,.3)
    if full:
        for k in range(4):
            put(mus,kick,T+k*bp,.30)
            if k%2:put(mus,clap,T+k*bp,.11)
        for k in(0,1.5,2.5,3.5):put(mus,bass(c[0]-24),T+k*bp,.15)
    T+=bp*4;bar+=1
def pop(h=1):
    t=np.arange(int(.11*sr))/sr;return np.sin(2*np.pi*(420*h*t+900*h*t*t*3))*np.exp(-t*38)
def thud(d=.35,f0=70):
    t=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(f0*t+5*(1-np.exp(-t*30))))*np.exp(-t*12)+.25*sosfilt(butter(2,900,'lp',fs=sr,output='sos'),nz(d))*np.exp(-t*25)
def whoosh(d=.6):
    t=np.arange(int(d*sr))/sr;return sosfilt(butter(2,[300,2600],'bp',fs=sr,output='sos'),nz(d))*np.sin(np.pi*t/d)**2
def tick():
    t=np.arange(int(.05*sr))/sr;return (np.sin(2*np.pi*1900*t)*.5+sosfilt(butter(2,[900,4000],'bp',fs=sr,output='sos'),nz(.05)))*np.exp(-t*90)

EV=json.load(open(NM+'_ev.json'));mr=rng
def coin():
    t=np.arange(int(.35*sr))/sr;return (np.sin(2*np.pi*2350*t)+.6*np.sin(2*np.pi*3520*t))*np.exp(-t*16)
last=-1
for t0,st in sorted(EV['an']):
    if t0-last<.035:continue
    last=t0
    if st=='slide':put(fx,whoosh(.6),t0-.05,.12);put(fx,thud(.4,60),t0+.38,.45)
    elif st=='drop':put(fx,thud(.25,95),t0+.2,.15)
    elif st=='pop':put(fx,pop(.9+.4*rng.random()),t0,.1,rng.random()-.5)
    elif st=='rise':put(fx,pop(.6),t0,.06)
for a,b in EV['walls']:
    for i in range(16):put(fx,tick(),a+(b-a)*i/16,.12,(-1)**i*.4)
for t0 in sorted(set(EV['paint'])):put(fx,whoosh(.9),t0,.16)
for t0 in EV['lb']:put(fx,pop(1.2),t0,.16)
for t0 in EV['big']:put(fx,whoosh(.5),t0-.2,.15);put(fx,pop(.8),t0,.22)
lc=-1
for s in sorted(EV['extra'],key=lambda s:s[1]):
    if s[0]=='whoosh':put(fx,whoosh(.8),s[1]-.3,.17)
    if s[0]=='coin' and s[1]-lc>.06:lc=s[1];put(fx,coin(),s[1],.05,rng.random()-.5)
    if s[0]=='lapse':
        d=2.;t=np.arange(int(d*sr))/sr;put(fx,np.sin(2*np.pi*(220*t+160*t*t))*np.sin(np.pi*t/d)**2,s[1],.04)
    if s[0]=='shine':
        for i,k in enumerate((76,79,83,88)):put(fx,pluck(k,.7),s[1]+i*.06,.10)
    if s[0]=='splash':
        sp=nz(.5);t=np.arange(len(sp))/sr;put(fx,sosfilt(butter(2,[500,3500],'bp',fs=sr,output='sos'),sp)*np.exp(-t*9)*np.minimum(t*60,1),s[1],.25)
    if s[0]=='rain':
        d=3.;t=np.arange(int(d*sr))/sr;put(fx,sosfilt(butter(2,[700,7000],'bp',fs=sr,output='sos'),nz(d))*np.minimum(t*3,1)*np.minimum((d-t)*2.5,1),s[1],.05)
env=np.convolve(np.abs(v),np.ones(4800)/4800,'same');duck=1-.45*np.clip(env/.06,0,1)
fade=np.minimum(1,(V['dur']-np.arange(n)/sr)/1.1)
mix=v[:,None]*.95+mus[:n]*(duck*fade)[:,None]*.85+fx[:n]*.7*fade[:,None]
sf.write(NM+'_mix.wav',np.tanh(mix*1.05)*.93,sr);print(np.abs(mix).max(),np.sqrt((mus[:n]**2).mean()),np.sqrt((v**2).mean()),np.sqrt((fx[:n]**2).mean()))
