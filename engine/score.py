"""Motivational instrumental (real samples, FluidR3 GM soundfont, MIT licence). Score(dur) -> add notes in seconds -> render(path)."""
import mido,subprocess,random
R=random.Random(7)
class Score:
    P=dict(piano=(0,0,100),strings=(1,48,96),spic=(2,48,88),horn=(3,60,100),brass=(4,61,84),basses=(5,43,110),taiko=(6,116,118),bell=(7,9,64),timp=(8,47,112),drums=(9,None,104),lead=(10,49,104),bass=(11,38,84),pad=(12,89,70),cello=(13,42,100),gtr=(14,24,122))
    def __init__(s): s.ev=[]
    def n(s,ins,m,t,d,v=90,h=.006):
        ch=s.P[ins][0]; t=max(0,t+R.uniform(-h,h)); v=int(max(1,min(127,v+R.uniform(-5,5))))
        for x in (m if isinstance(m,(list,tuple)) else [m]): s.ev+=[(t,1,ch,x,v),(t+d,0,ch,x,0)]
    def cc(s,ins,c,t0,t1,a,b):
        k=max(1,int((t1-t0)*20))
        for i in range(k+1): s.ev.append((t0+(t1-t0)*i/k,2,s.P[ins][0],c,int(a+(b-a)*i/k)))
    def render(s,path,sf='/usr/share/sounds/sf2/FluidR3_GM.sf2'):
        f=mido.MidiFile(ticks_per_beat=480); tr=mido.MidiTrack(); f.tracks.append(tr)
        for ch,pr,vol in s.P.values():
            if pr is not None: tr.append(mido.Message('program_change',channel=ch,program=pr))
            tr.append(mido.Message('control_change',channel=ch,control=7,value=vol)); tr.append(mido.Message('control_change',channel=ch,control=91,value=30 if ch in(9,11) else 78))
        for ch,p in((2,44),(3,40),(4,84),(7,92),(10,54),(13,80)): tr.append(mido.Message('control_change',channel=ch,control=10,value=p))
        T=0
        for t,k,ch,a,b in sorted(s.ev,key=lambda e:(e[0],e[1])):
            x=int(t*960); d=x-T; T=x
            tr.append(mido.Message('note_on',channel=ch,note=a,velocity=b,time=d) if k==1 else mido.Message('note_off',channel=ch,note=a,time=d) if k==0 else mido.Message('control_change',channel=ch,control=a,value=b,time=d))
        f.save('score.mid'); subprocess.check_call(['fluidsynth','-ni','-q','-g','0.55','-r','44100','-R','1','-C','0','-F',path,sf,'score.mid'])
C=dict(Am=(45,(57,60,64)),F=(41,(57,60,65)),C=(48,(55,60,64)),G=(43,(55,59,62)))
def arp(s,ch,t,L,v,up=12):
    b,c=C[ch]; k=[c[0],c[1],c[2],c[1]+12,c[2],c[1],c[2],c[0]+12]
    for i in range(int(L*4)): s.n('piano',k[i%8]+up,t+i*.25,.6,v+(10 if i%4==0 else 0))
    s.n('piano',[b-12,b],t,L,v+6)
def ost(s,ch,t,L,v):
    b,c=C[ch]; k=[c[0],c[0],c[2],c[0],c[1],c[0],c[2],c[1]]
    for i in range(int(L*8)): s.n('spic',[k[i%8],k[i%8]+12],t+i*.125,.10,v+(18 if i%4==0 else 0))
def pads(s,ch,t,L,v,hi=0): b,c=C[ch]; s.n('strings',[x+hi for x in c]+[c[0]+12+hi],t,L+.05,v,0); s.n('basses',b-12,t,L,v)
def beat(s,t,L,lv):
    for i in range(int(L*2)):
        x=t+i*.5
        if lv==1:
            if i%4==0: s.n('taiko',45,x,.5,82)
            if i%4==3: s.n('taiko',52,x+.25,.4,56)
        else:
            s.n('drums',36,x,.2,112 if i%2==0 else 84)
            if i%2==1: s.n('drums',[38,40],x,.2,104)
            for q in(0,.125,.25,.375): s.n('drums',42,x+q,.05,62 if q in(0,.25) else 40)
            if i%2==0: s.n('taiko',43,x,.5,104)
            if i%4==3: s.n('taiko',[48],x+.25,.3,88); s.n('taiko',50,x+.375,.3,92)
def hit(s,t,v=120): s.n('drums',[49,57],t,2,v-14); s.n('drums',36,t,.3,v); s.n('timp',[45,33],t,1.5,v); s.n('taiko',[41,45],t,1,v)
def roll(s,t0,t1):
    n=int((t1-t0)*14)
    for i in range(n): s.n('timp',43,t0+i/14,.1,30+85*i/n)
    for i in range(n): s.n('drums',38,t0+i/14,.05,14+70*(i/n)**2)
