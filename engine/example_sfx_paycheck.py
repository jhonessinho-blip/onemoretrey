import numpy as np; from scipy.signal import butter,sosfilt; from scipy.io import wavfile
SR=44100;N=int(37*SR);dry=np.zeros((N,2));wet=np.zeros((N,2)); rg=np.random.default_rng(1)
def put(x,t,g=1,pan=0,w=.25):
    i=int(t*SR); x=x[:max(0,N-i)]; st=np.stack([x*(1-max(0,pan)),x*(1+min(0,pan))],1)*g; dry[i:i+len(x)]+=st; wet[i:i+len(x)]+=st*w
T=lambda d:np.arange(int(d*SR))/SR
f=lambda m:440*2**((m-69)/12)
def flt(x,a,ty='low'): return sosfilt(butter(2,a,ty,fs=SR,output='sos'),x)
def pluck(m,d=.5): t=T(d);F=f(m);return (np.sin(6.283*F*t)+.4*np.sin(12.566*F*t)*np.exp(-9*t)+.15*np.sin(25.13*F*t)*np.exp(-20*t))*np.exp(-6*t)*np.minimum(1,t*400)
def piano(m,d=2.5): t=T(d);F=f(m);return sum(np.sin(6.283*F*k*(1+.0003*k*k)*t)*np.exp(-(1.3+.8*k)*t)/k**1.4 for k in range(1,7))*np.minimum(1,t*300)*np.minimum(1,(d-t)*8)
def pad(ms,d,cut=1400,at=.3):
    t=T(d);x=sum(((F*z*t+p)%1-.5) for F in map(f,ms) for z,p in((1,0),(1.006,.3),(.995,.6)));return flt(x,cut)*np.minimum(1,t/at)*np.minimum(1,(d-t)/.35)/len(ms)
def bass(m,d=.45): t=T(d);F=f(m);return np.tanh(2*np.sin(6.283*F*t)+.5*np.sin(12.566*F*t))*np.exp(-3*t)*np.minimum(1,(d-t)*40)
def kick(): t=T(.35);return np.sin(6.283*(48*t+9*(1-np.exp(-28*t))))*np.exp(-9*t)
def snare(): t=T(.25);return flt(rg.standard_normal(len(t)),1500,'high')*np.exp(-18*t)*.6+np.sin(1200*t)*np.exp(-25*t)*.5
def hat(): t=T(.06);return flt(rg.standard_normal(len(t)),7000,'high')*np.exp(-60*t)
def boomS(s=1): t=T(2.2);return np.tanh(3*(flt(rg.standard_normal(len(t)),500)*np.exp(-2.6*t)*2.4+np.sin(6.283*(38*t+7*(1-np.exp(-14*t))))*np.exp(-3*t)))*s
def pop(): t=T(.12);return np.sin(6.283*(300*t+2600*t*t))*np.exp(-22*t)
def whoosh(d,a=400,b=3500,pk=.7):
    t=T(d);n=rg.standard_normal(len(t));k=t/d;return (flt(n,[a,a*3],'band')*(1-k)+flt(n,[b/3,b],'band')*k)*np.where(k<pk,(k/pk)**2,((1-k)/(1-pk)))
def rumble(d): t=T(d);return np.tanh(2.5*flt(rg.standard_normal(len(t)),260))+.35*flt(rg.standard_normal(len(t)),[600,2600],'band')
def clank(): t=T(.4);return sum(np.sin(6.283*F*t)*np.exp(-r*t) for F,r in((1250,16),(2130,22),(3370,30)))/2.5+flt(rg.standard_normal(len(t)),3000,'high')*np.exp(-90*t)
def bell(m,d=2): t=T(d);F=f(m);return (np.sin(6.283*F*t)+.4*np.sin(6.283*2.76*F*t)*np.exp(-5*t))*np.exp(-2.4*t)
def thud(): t=T(.2);return np.sin(6.283*(70*t+3*(1-np.exp(-40*t))))*np.exp(-16*t)
# playful sections, muted on fails
def play(a,b):
    t=a;ch=[(45,(69,72,76)),(41,(69,72,77)),(48,(67,72,76)),(43,(67,71,74))]
    while t<b-.01:
        bt=round(t*4);c=ch[int(t//1)%4]
        put(pluck(c[1][(bt*2)%3]+(12 if bt%4==3 else 0)),t,.13,.3*(-1)**bt)
        if bt%2==0: put(bass(c[0]),t,.2)
        if bt%4==0: put(kick(),t,.4)
        if bt%4==2: put(snare(),t,.13)
        put(hat(),t,.07,.2); t+=.25

def ep(m,d=1.6): t=T(d);F=f(m);return (np.sin(6.283*F*t+1.6*np.exp(-5*t)*np.sin(6.283*F*t))+.25*np.sin(6.283*14*F*t)*np.exp(-25*t))*np.exp(-2.1*t)*np.minimum(1,t*200)*np.minimum(1,(d-t)*10)*(1+.15*np.sin(30*t))
LC=[(45,(57,60,64,67)),(41,(57,60,65,69)),(48,(55,60,64,67)),(43,(55,59,62,69))]
def lofi(a,b,lv,g=1):
    s=a
    while s<b-.01:
        i=int(round(s-a)); c=LC[i%4]
        for k,m in enumerate(c[1]): put(ep(m),s+k*.012,.085*g,(k-1.5)*.2,.35)
        for k,m in enumerate(c[1][1:]): put(ep(m,.6),s+.625+k*.01,.05*g,.2,.3)
        put(bass(c[0],.6),s,.26*g);put(bass(c[0]+(7 if i%2 else 12),.3),s+.75,.16*g)
        put(kick(),s,.5*g)
        if i%2==0: put(kick(),s+.375,.3*g)
        put(snare(),s+.5,.16*g,0,.35)
        for q in range(4): put(hat(),s+q*.25+(.03 if q%2 else 0),(.08 if q%2 else .05)*g,.25)
        if lv>=1:
            for q,x in enumerate((0,2,1,3)): put(pluck(c[1][x]+12,.35),s+q*.25,.07*g,.4*(-1)**q,.5)
        if lv>=2: put(pad(tuple(m+12 for m in c[1][:3]),1.05,1800,.05),s,.15*g,0,.4);put(kick(),s+.5,.3*g)
        if lv>=3:
            for q in range(8): put(hat(),s+q*.125,.06*g)
            put(kick(),s+.25,.3*g);put(kick(),s+.75,.3*g)
        s+=1
def beep(t,g=.2):
    for j in range(3): x=T(.07);put(np.sign(np.sin(6.283*1760*x))*.4+np.sin(6.283*1760*x),t+j*.11,g*.6,0,.1)
def ding(t,g=.1): put(bell(84,.8),t,g,.3,.6);put(bell(91,.9),t+.07,g,.3,.6)
def step(t,g=.2): put(thud(),t,g)

def cash(t,g=.12): put(bell(91,.5),t,g,.2);put(bell(96,.9),t+.08,g,.2);put(hat(),t,g*1.5)
def crowd(s,d,g): x=T(d);n=flt(rg.standard_normal(len(x)),[700,3500],'band');put(n*np.minimum(1,x*5)*np.minimum(1,(d-x)*1.2)*(1+.4*np.sin(55*x)),s,g)
def engine(s,d,g,pan=0,f0=70,f1=110): x=T(d);ph=np.cumsum(np.linspace(f0,f1,len(x)))/SR;put(flt(np.tanh(3*((ph%1)-.5)+1.5*((ph*.5%1)-.5)),800)*np.sin(np.pi*x/d)**.7,s,g,pan,.1)
def horn(t,g=.14): x=T(.14);put((np.sin(6.283*440*x)+np.sin(6.283*554*x))*.5,t,g)
def knock(t): put(thud(),t,1.0);put(boomS(.3)[:12000]*np.linspace(1,0,12000),t,.2)

_z=lambda *k,**q:np.zeros(10)
_b=bell
def bell(m,d=2): return _z() if d==1 else _b(m,d)
pad=piano=ep=pluck=bass=kick=snare=hat=_z
def lofi(*k,**q): pass
put(ep(57,3),0,.06,0,.6);put(ep(64,3),.02,.05,0,.6);put(pop(),.03,.35);put(pop(),.52,.35)
put(bell(88,.5),.78,.2);put(bell(93,.9),.9,.2);cash(1.05,.2)
for m in(57,60,64): put(ep(m),1.6,.09,0,.4)
put(kick(),2.2,.6);put(pop(),2.37,.35);put(pop(),2.78,.35);put(whoosh(.5),2.3,.2)
put(clank()[:5000],3.12,.1);put(bell(91,.4),3.14,.08);put(whoosh(.6,300,6000,.97),3.4,.25)
lofi(4,8,0);lofi(8,12,1);lofi(12,16,3,.95);lofi(16,20,1);lofi(20,25,2);lofi(25,28,1,.8)
for s in (8,12,16,20,25): put(pop(),s+.04,.4)
for i in range(6): put(thud(),4.8+i*.38,.45);cash(4.82+i*.38,.05)
for i in range(6): put(clank()[:3000],4.1+i*.35,.05,-.3)
ding(6.2);put(whoosh(.5),5.0,.15)
engine(8,3.9,.07,.2,75,95);horn(8.5);horn(8.68);engine(8.5,2.4,.10,-.2,70,120)
x=T(.9);put(flt(rg.standard_normal(len(x)),[500,5000],'band')*np.exp(-5*x)*np.minimum(1,x*40),9.62,.45);put(pop(),8.5,.2)
crowd(12,3.9,.06)
for i in range(10): put(hat(),12.2+i*.37,.10,-.4)
for i in range(5): x=T(.16);put((np.sin(6.283*1300*x)+np.sin(6.283*1050*x))*np.sign(np.sin(6.283*22*x))*.5,16.0+i*1.0,.06,-.3) if i<4 else None
for i in range(22): x=T(.08);put(flt(rg.standard_normal(len(x)),2500,'high')*np.exp(-40*x),16.5+i*.12,.12,-.2)
for i in range(6): put(clank()[:3000],16.15+i*.33,.06,.3)
ding(18.1,.13);cash(18.15,.14);put(pop(),18.45,.35);put(whoosh(.8),18.4,.3)
engine(20,4.8,.10,-.2,55,65)
for i in range(4): x=T(.25);put(np.sin(6.283*980*x)*np.minimum(1,x*60)*np.minimum(1,(.25-x)*60),20.1+i*.55,.05,-.3)
put(pop(),20.4,.35);put(clank(),20.9,.10)
for i in range(16): put(thud(),21.3+i*.15,.17)
put(thud(),23.95,.6);crowd(20.2,4.5,.05)
for i in range(6): cash(20.4+i*.7,.05)
for i in range(3): ding(20.7+i*1.4,.06)
ding(25.3,.13);cash(25.4,.1);put(pop(),25.4,.25)
put(pad((45,52,57),1.6,500),28,.13,0,.5);put(piano(69),28.05,.16,0,.6);put(piano(64),28.45,.13,0,.6)
knock(28.7);knock(29.0);put(whoosh(.4),28.95,.25);put(clank()[:8000],29.3,.14);put(boomS(.4)[:30000]*np.linspace(1,0,30000),29.3,.3)
for i in range(7): put(thud(),29.4+i*.12,.25);put(pluck(57+i*2,.3),29.4+i*.12,.08)
put(pad((41,53,57,60),1.35,1300,.7),30.2,.24,0,.5);put(pop(),30.47,.4);put(clank()[:4000],30.5,.07)
put(whoosh(.8,300,7000,.97),30.7,.35);put(boomS(.5)[:50000]*np.linspace(1,0,50000),31.5,.35);put(clank(),31.5,.10)
for i,m in enumerate((72,76,79,84,88,91)): put(bell(m,2.2),31.5+i*.06,.10,.1*i-.2,.8)
put(pad((43,55,59,62,67),1.55,2200,.05),31.5,.32,0,.6);put(kick(),31.85,.5);put(pop(),32.6,.4);put(kick(),32.6,.6)
cash(33.3,.22);put(clank()[:4000],33.3,.12)
for i,(b,ch) in enumerate(((41,(57,60,65)),(43,(59,62,67)),(45,(60,64,69)))):
    s=33+i; put(pad((b,)+ch+(ch[0]+12,),1.12,2600,.03),s,.32,0,.4);put(kick(),s,.6);put(kick(),s+.375,.4);put(snare(),s+.5,.3,0,.5)
    for q in range(8): put(pluck(ch[q%3]+(24 if q%4==3 else 12),.4),s+q/8,.10,.4*(-1)**q,.5);put(hat(),s+q/8,.08)
    for q in range(2): put(bass(b),s+q*.5,.3)
for s,m in ((33,81),(33.5,84),(34,86),(34.5,83),(35,84),(35.5,88)): put(piano(m,1.5),s,.15,0,.6);put(bell(m,1),s,.08,0,.7)
put(boomS(.5)[:50000]*np.linspace(1,0,50000),34.2,.4);put(pop(),34.2,.35)
put(pad((36,48,60,64,67,72),1.0,2500,.03),36,.42,0,.6);put(kick(),36,.6);put(piano(84,1),36,.16,0,.6)
# reverb
L=int(1.6*SR);ir=rg.standard_normal((L,2))*np.exp(-4.2*np.arange(L)/SR)[:,None]
M=2**21;rev=np.fft.irfft(np.fft.rfft(wet,M,axis=0)*np.fft.rfft(ir,M,axis=0),M,axis=0)[:N];rev=flt(rev.T,250,'high').T*.022
o=np.tanh((dry+rev)*1.25);o*=.93/abs(o).max();o[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]
wavfile.write('d_sfx.wav',SR,(o*32767).astype(np.int16))
