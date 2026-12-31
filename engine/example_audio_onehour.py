import os,json; TL=json.load(open('tl.json')); LN=TL['lines']; T=lambda i:LN[i][0]
import math; D=math.ceil(TL['dur']*30)/30; os.environ['DUR']=str(D)
import synth; from synth import *; TT=lambda i:LN[i][0]
X=synth.T
def tick(t,g=.1,m=96): put(np.sin(6.283*f(m)*X(.04))*np.exp(-90*X(.04)),t,g,0,.15)
for i in range(24): tick(.3+i*1.3/24,.07,88+i//4)
put(bell(84,1.5),1.62,.10,0,.7)
for j in range(6): put(thud(),TT(1)+.07*j,.16)
for i in range(8): tick(TT(2)+.1+i*.075,.09,76);tick(TT(3)+.1+i*.075,.09,71)
put(whoosh(.35),TT(4),.18)
for i in range(7): put(whoosh(.3,500,3000,.8),TT(4)+.5+i*.19,.13,.3);put(pop(),TT(4)+.88+i*.19,.12,.3)
put(bell(91,2),TT(5)-.02,.12,0,.8);put(whoosh(.7,300,6000,.95),TT(5)-.7,.2)
for i in range(40): tick(TT(6)+2.2*(i/40)**.67,.05,80+i//3)
put(bell(88),TT(6)+2.2,.12,0,.7);put(bell(95),TT(6)+2.27,.09,0,.7);put(boomS(.4)[:30000]*np.linspace(1,0,30000),TT(6)+2.2,.25)
for i in range(9): put(thud(),TT(7)+.28+i*.12,.28);tick(TT(7)+.28+i*.12,.06,79+i)
for a in (TT(8)+.1,TT(9)+.1,TT(10)-.35,TT(10)-.02,TT(10)+.32): put(whoosh(.3,400,2500,.5),a,.14);put(thud(),a+.31,.45)
put(pop(),TT(8)+.45,.2)
for i in range(5): cash(TT(9)+.45+i*.2,.06)
put(bell(84),TT(10)+.7,.10,0,.8);put(bell(91),TT(10)+.78,.08,0,.8);put(pop(),TT(10)+.95,.2)
put(whoosh(.35,1500,5000,.7),TT(11)+.5,.2)
put(boomS(.6)[:60000]*np.linspace(1,0,60000),TT(12),.45);put(bell(79,2.5),TT(12),.12,0,.9)
put(whoosh(.8,200,1600,.6),TT(13)-.05,.22);put(whoosh(1.2,300,7000,.95),TT(13)+1.0,.3);put(boomS(.4)[:40000]*np.linspace(1,0,40000),TT(13)+2.2,.3)
synth.finish('oh_sfx.wav')
import soundfile as sf; from scipy.signal import resample_poly,butter,sosfilt
from motiv import make
A,B,C_,E,G,H=TT(5),TT(7),TT(8),TT(11),TT(12),TT(13)
make('oh_mus.wav',D,4,[(0,'m'),(8,'M'),(3,'M'),(10,'M')],[(0,A-.05,0),(A,C_,1),(C_,TT(10),2),(TT(10),E-.3,3),(E-.1,G,0),(G,H,5),(H,D-1.0,2)],[TT(10)],(D-1.0,0,'m'),seed=31)
from scipy.io import wavfile
sr=44100;n=int(D*sr)
def rd(p): _,a=wavfile.read(p); a=a.astype(float)/32768; o=np.zeros((n,2)); o[:min(n,len(a))]=a[:n]; return o/abs(o).max()
m,x=rd('oh_mus.wav'),rd('oh_sfx.wav'); v,vs=sf.read('/home/claude/tts/voice.wav'); v=resample_poly(v,147,80); v=v[:n]; v=np.pad(v,(0,n-len(v)))
v=sosfilt(butter(2,75,'high',fs=sr,output='sos'),v); v=v+.35*sosfilt(butter(2,180,'low',fs=sr,output='sos'),v)+.25*sosfilt(butter(1,3500,'high',fs=sr,output='sos'),v); v/=abs(v).max(); v=np.tanh(2.0*v)/np.tanh(2.0)
env=np.sqrt(sosfilt(butter(1,4,fs=sr,output='sos'),v**2).clip(0)); duck=1/(1+2.6*env/env.max())
lev=np.sqrt(sosfilt(butter(1,.25,fs=sr,output='sos'),(m**2).mean(1)).clip(1e-9)); g=(lev/lev.max()).clip(.12,1)**-.45
o=m*(g*duck)[:,None]*.62+x*(.42*(.45+.55*duck))[:,None]+v[:,None]*.82; o=np.tanh(o*1.15); o/=abs(o).max()/.94; k=int(.3*sr); o[-k:]*=np.linspace(1,0,k)[:,None]
wavfile.write('oh_mix.wav',sr,(o*32767).astype(np.int16)); print('voice rms',20*np.log10(np.sqrt((v[v!=0]**2).mean())*.82),'music rms under voice',20*np.log10(np.sqrt(((m*(g*duck)[:,None]*.62)**2).mean())))
