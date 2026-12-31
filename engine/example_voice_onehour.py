import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin'); V='am_michael'
# (spoken sentence, caption chunks: *gold* #green#, pause after)
L=[("You get twenty-four hours.",["You get","*twenty-four* hours."],.18),("So does everyone else.",["So does *everyone* else."],.35),
("Eight go to sleep.",["*Eight* go to sleep."],.15),("Eight go to work.",["*Eight* go to work."],.3),
("And most people scroll the rest away.",["And most people","*scroll* the rest away."],.5),
("But one hour a day,",["But *one hour* a day"],.12),("is three hundred and sixty-five hours a year.",["is *three hundred*","*and sixty-five*","hours a year."],.3),
("That's nine full weeks of work.",["That's *nine* full","weeks of work."],.45),
("In year one, you learn the skill.",["In *year one*","you learn the skill."],.25),("In year two, someone pays you for it.",["In *year two*","someone #pays# you for it."],.25),
("By year five, they call you lucky.",["By *year five*","they call you *lucky.*"],.55),
("But it was never luck.",["But it was *never* luck."],.2),("It was one hour.",["It was *one hour.*"],.55),
("Your hour starts tonight.",["Your hour","starts *tonight.*"],1.3)]
sr=24000; out=[np.zeros(int(.25*sr))]; t=.25; cap=[]; lines=[]
for s,ch,p in L:
    a,_=k.create(s,voice=V,speed=.98,lang='en-us'); e=np.abs(a); th=.012; i=np.argmax(e>th); j=len(a)-np.argmax(e[::-1]>th); a=a[max(0,i-400):j+900]
    d=len(a)/sr; w=[len(k.tokenizer.phonemize(c.replace('*','').replace('#',''),'en-us'))+(1.5 if c.startswith('In *') or c.startswith('By *') else 0) for c in ch]; u=t; W=sum(w)
    for n,(c,x) in enumerate(zip(ch,w)): cap.append((u,u+d*x/W+(p*.8 if n==len(ch)-1 else 0),c)); u+=d*x/W
    lines.append((t,t+d,s)); out+=[a,np.zeros(int(p*sr))]; t+=d+p
y=np.concatenate(out); sf.write('voice.wav',y,sr); json.dump(dict(cap=cap,lines=lines,dur=len(y)/sr),open('tl.json','w'),indent=0)
for l in lines: print(round(l[0],2),round(l[1],2),l[2])
print(len(y)/sr)
