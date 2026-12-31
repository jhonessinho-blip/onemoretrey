from spotmix import *; D,TT=start('well')
import synth; from synth import *; X=synth.T
def dig(t,g=.28): x=X(.22);put(flt(rg.standard_normal(len(x)),[300,2600],'band')*np.exp(-16*x)*np.minimum(1,x*60),t,g,.1,.2);put(thud(),t+.02,g*.7)
def ha(t,g,p): x=X(.13);put(flt(np.sign(np.sin(6.283*(190-250*x)*x)),1100)*np.sin(np.pi*x/.13),t,g,p,.4)
put(pop(),.2,.2);put(pop(),.45,.2);put(bell(76,2),1.2,.07,0,.8)
for i in range(4): dig(TT(1)+.15+i*.36)
for a in (TT(2)+.75,TT(3)+.05,TT(3)+.75,TT(3)+1.3,TT(3)+1.65,TT(3)+1.95,TT(4),TT(4)+.2,TT(4)+.4): dig(a,.32)
put(whoosh(.5,300,2500,.5),TT(2)+.1,.15);put(boomS(.4)[:30000]*np.linspace(1,0,30000),TT(4)+.75,.25)
t=TT(5)+.6
while t<TT(9)+.8: dig(t,.2); t+=.57
for j in range(4): ha(TT(8)+.85+j*.17,.10,-.5)
for j in range(4): ha(TT(8)+1.1+j*.16,.08,.5)
put(thud(),TT(9)+1.0,.4);dig(TT(10)-.05,.3);dig(TT(10)+.3,.36)
h=TT(10)+.6;put(boomS(.6)[:60000]*np.linspace(1,0,60000),h,.45);x=X(2.0);put(flt(rg.standard_normal(len(x)),[500,5000],'band')*np.exp(-1.9*x)*np.minimum(1,x*30),h,.30,0,.4)
for i,m in enumerate((72,76,79,84,88)): put(bell(m,2),h+i*.07,.10,0,.8)
for i in range(18): dig(TT(11)+.1+i*.06,.07)
put(whoosh(.4),TT(12)+1.2,.15);put(bell(84,2),TT(12)+1.4,.10,0,.8);put(whoosh(.35,1500,5000,.7),TT(13)+.85,.2)
for i in range(6): dig(TT(14)+.5+i*.29,.24)
put(boomS(.5)[:50000]*np.linspace(1,0,50000),TT(14)+2.2,.35);x=X(1.4);put(flt(rg.standard_normal(len(x)),[500,5000],'band')*np.exp(-2.2*x)*np.minimum(1,x*30),TT(14)+2.2,.25,0,.4)
synth.finish('well_sfx.wav')
from motiv import make
make('well_mus.wav',D,9,[(0,'m'),(8,'M'),(5,'m'),(7,'M')],[(0,TT(5)-.1,0),(TT(5),TT(8),1),(TT(8),TT(9),2),(TT(9),h-1.2,0),(h-1.2,h,4),(h,TT(11),5),(TT(11),TT(13),3),(TT(13),TT(14),1),(TT(14),D-1.0,3)],[h,TT(14)],(D-1.0,8,'M'),seed=44)
mix('well',D,'well_mix.wav')
