"""Channel sound: motivational instrumental, no vocals, real samples, synced to the story.
make(out, dur, key, prog, sections, hits, end, seed): sections=[(t0,t1,level)]
 0 lonely piano | 1 piano arpeggio+soft strings | 2 +ostinato, taiko, horns | 3 full drums+lead melody | 4 riser (build to next hit) | 5 big held chord | 6 solo guitar
mix(music_wav, sfx_wav, video, out_mp4, dur): balances music with sound effects and adds them to the video."""
import random,subprocess,numpy as np
import score
from score import Score,hit,roll
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
Q=dict(m=(0,3,7),M=(0,4,7))
def chord(root,q):
    r=root%12; b=36+r if r>=4 else 48+r; b=b if b<49 else b-12
    ns=sorted(((r+x)%12)+(60 if ((r+x)%12)<5 else 48) for x in Q[q]); return b,tuple(ns)
def make(out,dur,key,prog,sections,hits,end,seed=1,step=2.0,extra=None):
    R=random.Random(seed); s=Score(); ch=[chord(key+d,q) for d,q in prog]
    for i,c in enumerate(ch): score.C[i]=c
    pat=R.choice([(0,1,2,3,2,1,2,3),(0,2,1,2,3,2,1,2),(0,1,3,1,2,1,3,2),(0,2,3,2,1,2,3,1)])
    mot=[R.choice([((0,1.45,2),(1.5,.45,1)),((0,.95,1),(1,.95,2)),((0,.7,2),(.75,.7,3),(1.5,.45,2)),((0,1.9,3),),((0,.95,3),(1,.45,2),(1.5,.45,1))]) for _ in range(4)]
    for a,b,lv in sections:
        t=a; i=0
        while t<b-.05:
            L=min(step if not(lv==3 and b-a<=3.1) else 1.0,b-t); k=i%len(ch); ba,cn=ch[k]; ex=cn+(cn[0]+12,)
            if lv==0:
                s.n('piano',[ba,ba+12] if ba<41 else ba,t,L,54); [s.n('piano',ex[(3-j+i)%4]+12,t+j*.5,1.5,58) for j in range(int(L*2))]; s.n('pad',cn,t,L,46)
            if lv==6:
                [s.n('gtr',(ba+12 if ba<41 else ba) if j%4==0 else ex[pat[j%8]],t+j*.25,.9,104 if j%4==0 else 86) for j in range(int(L*4+.01))]
            if lv in(1,2,3):
                v={1:70,2:82,3:95}[lv]; [s.n('piano',ex[pat[j%8]]+12,t+j*.25,.6,v+(10 if j%4==0 else 0)) for j in range(int(L*4+.01))]; s.n('piano',[ba,ba+12],t,L,v)
                s.n('strings',list(cn)+[cn[0]+12],t,L+.05,{1:56,2:80,3:100}[lv]); s.n('basses',ba if ba<44 else ba-12,t,L,{1:56,2:80,3:100}[lv])
            if lv==1: s.n('cello',cn[0],t,L,62)
            if lv>=2 and lv<4:
                [s.n('spic',[ex[(0,0,2,0,1,0,2,1)[j%8]],ex[(0,0,2,0,1,0,2,1)[j%8]]+12],t+j*.125,.1,(60 if lv==2 else 80)+(18 if j%4==0 else 0)) for j in range(int(L*8+.01))]
                score.beat(s,t,L,lv-1); s.n('horn',[cn[0],cn[2]],t,L*.97,62 if lv==2 else 78)
            if lv==3:
                [s.n('bass',ba if ba<44 else ba-12,t+q*.5,.4,98) for q in range(int(L*2+.01))]
                for o,d,x in mot[k]:
                    if o<L: m=ex[x]+12; d=min(d,L-o); s.n('lead',[m,m+12],t+o,d,106); s.n('horn',m-12,t+o,d,98); s.n('brass',m-12,t+o,d,78)
            if lv==4:
                s.n('strings',list(cn)+[cn[0]+12],t,b-t,84); s.cc('strings',11,t,b,48,127); n=int((b-t)*4); [s.n('piano',ex[j%4]+12*(1+j//4%3),t+j*.25,1,60+3*j) for j in range(n)]; roll(s,max(t,b-1.1),b-.05); break
            if lv==5:
                s.n('strings',list(cn)+[x+12 for x in cn],t,b-t,106); s.n('horn',[cn[0]-12,cn[0]],t,b-t,92); s.n('basses',ba if ba<44 else ba-12,t,b-t,110); [s.n('piano',ex[j%4]+12+12*(j//4),t+j*.125,1.2,92) for j in range(6)]; [s.n('bell',ex[j%4]+24,t+j*.125,1,84) for j in range(6)]; break
            t+=L; i+=1
    if extra: extra(s,ch)
    for h in hits: hit(s,h,118)
    ba,cn=chord(key+end[1],end[2]); L=dur-end[0]-.05; hit(s,end[0]); s.n('strings',list(cn)+[x+12 for x in cn],end[0],L,116); s.n('brass',cn,end[0],L,96); s.n('basses',ba if ba<44 else ba-12,end[0],L,116); s.n('piano',[ba-12,ba]+list(cn)+[x+12 for x in cn],end[0],L,110)
    s.render(out)
def mix(music,sfx,video,out,dur,sfx_gain=.5):
    sr,m=wavfile.read(music); _,x=wavfile.read(sfx); n=int(dur*sr)
    def f(a): a=a.astype(float)/32768; o=np.zeros((n,2)); o[:min(n,len(a))]=a[:n]; return o
    m,x=f(m),f(x); m/=abs(m).max(); x/=abs(x).max()
    lev=np.sqrt(sosfilt(butter(1,.25,fs=sr,output='sos'),(m**2).mean(1)).clip(1e-9)); g=(lev/lev.max()).clip(.12,1)**-.35   # lift quiet parts gently
    env=np.sqrt(sosfilt(butter(1,6,fs=sr,output='sos'),(x**2).mean(1)).clip(0)); duck=1/(1+1.2*env/env.max())
    o=np.tanh((m*(g*duck)[:,None]*1.1+x*sfx_gain)*1.3); o/=abs(o).max()/.94; k=int(.35*sr); o[-k:]*=np.linspace(1,0,k)[:,None]
    wavfile.write('mix.wav',sr,(o*32767).astype(np.int16))
    subprocess.check_call(['ffmpeg','-y','-v','error','-i',video,'-i','mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5','-ar','44100','-c:a','aac','-b:a','192k','-movflags','+faststart',out])
