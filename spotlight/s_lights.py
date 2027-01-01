from spotmix import *; D,TT=start('lights')
import json; CAPS=json.load(open('lights.json'))['cap']; cue=lambda s,i=0:[a for a,b,x in CAPS if s in x][i]
import synth; from synth import *; X=synth.T
def sad(a,g=.22): put(np.sin(6.283*(300*X(.5)-190*X(.5)**2))*np.exp(-6*X(.5)),a,g,0,.3);put(thud(),a,.45)
def boom(a,g): put(boomS(.5)[:50000]*np.linspace(1,0,50000),a,g)
boom(.1,.25)
for i in range(4): put(pluck(76 if i%2 else 72,.3),.3+i*.38,.10,.4*(-1)**i,.4)
put(bell(84,1.5),1.72,.1,0,.6)
put(pop(),cue('big house')-.03,.28);cash(cue('big house'),.1);engine(cue('fast car')-.1,.9,.16,.4,90,210);put(bell(91,1.2),cue('gold watch')+.05,.12,.4,.6);put(pop(),cue('gold watch'),.22)
engine(TT(2)-.15,1.1,.16,-.4,45,60);put(pop(),cue('old jacket'),.28)
put(pop(),TT(3)+.1,.28);put(bell(79,1.4),TT(3)+.45,.09,0,.6)
q=cue('lights')+.05; put(whoosh(.7,300,5000,.95),q-.68,.2);put(clank()[:9000],q,.4);put(thud(),q,.9);boom(q,.4);put(bell(88,2.4),q+.03,.1,0,.9)
for w in ("bank's",'loan','card'): a=cue(w);put(thud(),a+.05,.9);put(clank()[:6000],a+.05,.16);sad(a+.08,.12)
for i in range(10): put(pop(),TT(6)+.35+i*.09,.12)
for i in range(10): put(whoosh(.3,600,5000),cue('and keeps')-.25+i*.085,.07,.4)
sad(cue('zero.')+.1)
for i in range(5): put(pop(),TT(7)+.35+i*.1,.15)
for i in range(4): put(whoosh(.35,600,4000),cue('keeps one')-.1+i*.1,.06,.4)
cash(cue('keeps one')+.3,.2)
cash(TT(8)+.1,.14);a=cue('stop.');put(flt(rg.standard_normal(15000),2500,'high')*np.exp(-9*np.arange(15000)/SR),a,.3);boom(a,.45);sad(a+.1,.14)
engine(TT(9)+.1,1.5,.16,.5,60,120);put(thud(),TT(9)+.4,.7);sad(cue('*zero* months')+.05,.25)
m0=TT(10)+.75;m1=cue('sixty thousand')+.1
for i in range(30): put(pop(),m0+(m1-m0)*i/30,.07+.003*i,.3*(-1)**i)
cash(m1+.05,.26);put(whoosh(1.1,300,7000,.97),m1-1.1,.18)
for i in range(15): put(pluck(60+i,.3),TT(11)-.05+i*.05,.09,0,.3)
for j in range(3):
    a=TT(11)+1.05+j*.3
    if j<2: put(thud(),a,.5)
    else: [put(bell(m,1.8),a+i*.06,.1,0,.8) for i,m in enumerate((76,79,84,88))]
q=cue('how long',0);put(whoosh(1.2,200,5000,.95),q-1.2,.2);boom(q,.42)
x=X(TT(13)-q);put(flt(rg.standard_normal(len(x)),[300,1400],'band')*(1+.5*np.sin(4*x))*np.minimum(1,x*4)*np.minimum(1,(len(x)/SR-x)*4),q,.07,.2,.2)
k=TT(13);Z=json.load(open('lights.json'))['dur']
for i in range(11): put(thud(),k+.5+i*(Z-k-1.1)/11,.45);put(pop(),k+.5+i*(Z-k-1.1)/11,.1)
synth.finish('lights_sfx.wav')
from motiv import make
L=cue('lights')+.05;st=cue('stop.')
make('lights_mus.wav',D,2,[(0,'m'),(8,'M'),(3,'M'),(10,'M')],[(0,TT(3)-.1,1),(TT(3)-.1,L,4),(L,TT(7)-.1,1),(TT(7)-.1,st,2),(st,TT(10)-.1,0),(TT(10)-.1,m1,4),(m1,TT(12)-.15,3),(TT(12)-.15,q,0),(q,TT(13)-.1,2),(TT(13)-.1,D-1.0,1)],[L,m1,q],(D-1.0,3,'M'),seed=127)
mix('lights',D,'lights_mix.wav')
