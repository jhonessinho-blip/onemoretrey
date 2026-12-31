from spotmix import *; D,TT=start('bucket')
import synth; from synth import *; X=synth.T
def flow(a,b,g): 
    x=X(b-a);put(flt(rg.standard_normal(len(x)),[2500,8000],'band')*(1+.7*np.sign(np.sin(6.283*9*x)))*np.minimum(1,x*6)*np.minimum(1,((b-a)-x)*6),a,g,.15,.15)
def drop(t,g=.10,p=-.4): x=X(.12);put(np.sin(6.283*(900*x-2600*x*x))*np.exp(-26*x),t,g,p,.4)
flow(0,TT(5)-.1,.035);flow(TT(5),TT(9),.018);flow(TT(9),TT(12)-.2,.03);flow(TT(12),TT(13),.045)
t=.4;i=0
while t<TT(9)+2.0: drop(t,.07,.5*(-1)**i); t+=.31;i+=1
for a in (.3,TT(1)+1.5,TT(3)+.35): cash(a,.18)
for a in (2.65,TT(2)+.1,TT(3)+1.4): put(np.sin(6.283*(300*X(.5)-190*X(.5)**2))*np.exp(-6*X(.5)),a,.22,0,.3);put(thud(),a,.45)
put(boomS(.35)[:40000]*np.linspace(1,0,40000),TT(5),.28);put(bell(76,2.5),TT(5)+.1,.07,0,.9)
for k in (6,7,8): put(pop(),TT(k)+.12,.28);put(boomS(.25)[:20000]*np.linspace(1,0,20000),TT(k)+.1,.2)
for j in range(3): a=TT(9)+2.15+j*.42; put(clank()[:9000],a+.12,.2);put(thud(),a+.12,.7);put(bell(79+4*j,1.5),a+.15,.09,0,.6)
cash(TT(10)+.1,.2);h=TT(11)+3.1
for i in range(8): cash(TT(11)+.15+i*.17,.07)
for i in range(10): cash(TT(11)+1.95+i*.12,.08)
put(whoosh(1.0,300,7000,.97),h-1.0,.28);put(boomS(.6)[:60000]*np.linspace(1,0,60000),h,.45)
for i,m in enumerate((72,76,79,84,88)): put(bell(m,2),h+i*.06,.10,0,.8)
t=TT(12)
while t<D-1: drop(t,.09,.5*(-1)**i); t+=.29;i+=1
synth.finish('bucket_sfx.wav')
from motiv import make
make('bucket_mus.wav',D,7,[(0,'m'),(5,'m'),(8,'M'),(7,'M')],[(0,TT(4)-.1,1),(TT(4)-.1,TT(5)-.1,2),(TT(5)-.1,TT(6)-.1,0),(TT(6)-.1,TT(9),1),(TT(9),TT(9)+2.1,4),(TT(9)+2.1,TT(11),2),(TT(11),TT(12)-.15,3),(TT(12)-.15,TT(13)-.1,0),(TT(13)-.1,D-1.0,2)],[TT(9)+2.27,TT(11)],(D-1.0,8,'M'),seed=83)
mix('bucket',D,'bucket_mix.wav')
