from spotmix import *; D,TT=start('chain')
import json; J=json.load(open('chain.json')); CAPS=J['cap']; cue=lambda s,i=0:[a for a,b,x in CAPS if s in x][i]
import synth; from synth import *; X=synth.T
def sad(a,g=.2): put(np.sin(6.283*(300*X(.5)-190*X(.5)**2))*np.exp(-6*X(.5)),a,g,0,.3);put(thud(),a,.45)
def boom(a,g): put(boomS(.5)[:50000]*np.linspace(1,0,50000),a,g)
def munch(a,g=.3): put(thud(),a,g);put(flt(rg.standard_normal(5000),[500,2600],'band')*np.exp(-22*np.arange(5000)/SR),a,g*.5)
def rattle(a,n=5,g=.07):
    for i in range(n): put(clank()[:5000]*np.linspace(1,0,5000),a+i*.07+.02*(i%2),g*(1-.1*i),.3*(-1)**i)
boom(.05,.25)
for j in range(12): put(whoosh(.3,600,4000),max(0,-.35+j*.16),.05);munch(.15+j*.16,.28)
a=cue('still owes');boom(a,.45);sad(a+.05);rattle(a+.15)
for i in range(3): put(bell((76,81,88)[i],1.6),TT(1)+i*.08,.09,.2,.7)
put(pop(),cue('new phone')+.15,.25);put(whoosh(.35,500,5000),cue('credit card')-.15,.14)
put(pop(),TT(2),.25);cash(cue('twenty dollars'),.14);put(whoosh(.4,500,4000),cue('Easy'),.1);cash(cue('Easy')+.4,.12)
boom(TT(3)+.3,.5);put(clank()[:9000],TT(3)+.3,.35);rattle(TT(3)+.4,6);put(thud(),cue('two percent'),.8);sad(cue("That's *twenty"))
k=TT(4)
for j in range(8): put(whoosh(.35,600,4000),k-.3+j*.42,.05);munch(k+.2+j*.42,.35)
for i in range(25): put(pop(),TT(5)-.05+i*.05,.08+.003*i,.3*(-1)**i)
sad(cue('*gone.*'),.22);rattle(TT(5)+.2,8,.05)
a=cue('*dead')-.1;put(clank()[:9000],a+.33,.35);put(thud(),a+.33,.9);a=cue('The *debt* was');boom(a,.35);munch(a+.3,.4);rattle(a+.1)
put(bell(84,2),cue('small thing')-.1,.12,0,.8);q=cue('one dollar')-.1;e=TT(8)-.4
for i in range(30): put(bell(84+(i%5)*2+(i//10)*2,.35),q+.35+(e-q-.35)*i/30,.045,.3*(-1)**i,.3)
cash(e,.2);munch(TT(8)+.5,.4);h=cue('*hits*');put(whoosh(.4,400,6000,.9),h-.4,.2);boom(h,.55);put(clank()[:9000],h,.45);put(bell(88,1.8),h+.1,.09,0,.8)
for i,x in enumerate((TT(9)-.05,cue('smaller')-.05,cue('#bigger')-.05)): put(pop(),x,.28);put(bell(76+i*5,1.3),x+.03,.1,0,.6);put(thud(),x,.6)
rattle(TT(10)+.1,6,.05);q=cue('#Twenty-six#')-.1;br=cue('broke the chain')+.05
for j in range(8): put(thud(),q+.25+j*(br-q-.3)/8,.5);put(pluck(64+j*2,.3),q+.25+j*(br-q-.3)/8,.1,0,.3)
boom(br,.6);put(clank(),br,.5);rattle(br+.05,9,.1);cash(br+.2,.2);put(bell(91,2.2),br+.08,.1,0,.9)
for j in range(3): munch(TT(11)+.1+j*.4,.25)
a=cue('*Extra*');put(whoosh(.6,300,5000,.9),a-.5,.16);[put(bell(m,1.8),a+.1+i*.07,.09,0,.8) for i,m in enumerate((77,81,84,89))]
for j in range(9): a=TT(12)+j/2.6; a<D-1 and put(pop(),a,.16)
synth.finish('chain_sfx.wav')
from motiv import make
S0=cue('still owes');g=cue('small thing')-.1;h=cue('*hits*')
make('chain_mus.wav',D,5,[(0,'m'),(3,'M'),(8,'M'),(5,'m')],[(0,S0,2),(S0,TT(1)-.1,5),(TT(1)-.1,TT(3),6),(TT(3),TT(5)-.1,1),(TT(5)-.1,g,0),(g,TT(8)-.1,1),(TT(8)-.1,h,4),(h,TT(10)-.1,2),(TT(10)-.1,q,0),(q,br,4),(br,TT(12)-.15,3),(TT(12)-.15,D-1.0,1)],[S0,h,br],(D-1.0,3,'M'),seed=411)
mix('chain',D,'chain_mix.wav')
