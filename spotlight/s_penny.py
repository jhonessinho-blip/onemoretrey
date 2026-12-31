from spotmix import *; D,TT=start('penny')
import synth; from synth import *; X=synth.T
def tick(t,g=.1,m=96): put(np.sin(6.283*f(m)*X(.05))*np.exp(-70*X(.05)),t,g,0,.2)
def clink(t,g=.12,m=100): put(bell(m,.7),t,g,.2,.4);put(bell(m+7,.5),t+.02,g*.6,.2,.4)
for i in range(10): put(thud(),.2+i*.06,.22)
cash(.5,.16);clink(TT(1)+.2,.16,96)
for i in range(4): clink(TT(1)+1.05+i*.42,.10,96+2*i)
for i in range(7): put(thud(),TT(2)+.1+i*.17,.15)
import ep_penny as E
prev=0
for a,b,d0,d1 in((TT(3)-.1,TT(3)+.75,1,5),(TT(4)-.05,TT(4)+.7,6,10),(TT(5)-.05,TT(5)+.8,11,20)):
    for d in range(d0,d1+1): tick(a+(b-a)*(d-d0)/max(1,d1-d0),.11,72+d)
put(boomS(.35)[:40000]*np.linspace(1,0,40000),TT(6),.35);put(whoosh(.6,1500,400,.3),TT(6)+.4,.1)
for d in range(21,28): tick(TT(7)+.1+1.65*(d-21)/6.6,.13,72+d)
put(whoosh(.6,300,6000,.97),TT(7)+1.2,.25)
for a,g in((TT(7)+1.78,.35),(TT(8)+.32,.4)): put(boomS(.5)[:40000]*np.linspace(1,0,40000),a,g);cash(a+.05,.16);put(bell(88,2),a,.08,0,.7)
h=TT(8)+1.22;put(whoosh(.7,300,7000,.97),h-.7,.3);put(boomS(.7)[:70000]*np.linspace(1,0,70000),h,.55)
for i in range(10): cash(h+.05+i*.13,.09)
for i,m in enumerate((72,76,79,84,88,91)): put(bell(m,2.2),h+i*.06,.10,0,.8)
put(whoosh(.35,1500,5000,.7),TT(9)+.7,.2)
for a in (.15,.85,1.45): put(pop(),TT(10)+a,.25);put(whoosh(.6,400,4000,.8),TT(10)+a,.08)
put(whoosh(.5,300,7000,.97),TT(11)+.75,.3);put(boomS(.5)[:40000]*np.linspace(1,0,40000),TT(11)+1.25,.4);cash(TT(11)+1.35,.15)
for i in range(10): clink(TT(12)+1.35+i*.11,.08,84+i*2)
synth.finish('penny_sfx.wav')
from motiv import make
make('penny_mus.wav',D,0,[(0,'m'),(8,'M'),(3,'M'),(10,'M')],[(0,TT(3)-.1,1),(TT(3)-.1,TT(6),2),(TT(6),TT(7)+.4,0),(TT(7)+.4,h,4),(h,TT(9)-.1,5),(TT(9)-.1,TT(11),1),(TT(11),TT(11)+1.25,4),(TT(11)+1.25,D-1.0,3)],[h,TT(11)+1.25],(D-1.0,3,'M'),seed=71)
mix('penny',D,'penny_mix.wav')
