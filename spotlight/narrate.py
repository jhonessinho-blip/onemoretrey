"""narrate(name, lines): lines=[(spoken, [caption chunks, *gold* #green#], pause_after)] -> NAME.wav + NAME.json. Voice am_michael."""
import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
def narrate(name,L,speed=.95,tail=1.4,lead=.25,voice='am_michael'):
    k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin'); sr=24000; out=[np.zeros(int(lead*sr))]; t=lead; cap=[]; ln=[]
    for n,(s,ch,p) in enumerate(L):
        if n==len(L)-1: p=tail
        a,_=k.create(s,voice=voice,speed=speed,lang='en-us'); e=np.abs(a); i=np.argmax(e>.012); j=len(a)-np.argmax(e[::-1]>.012); a=a[max(0,i-400):j+900]; d=len(a)/sr
        w=[len(k.tokenizer.phonemize(c.replace('*','').replace('#',''),'en-us')) for c in ch]; u=t; W=sum(w)
        for m,(c,x) in enumerate(zip(ch,w)): cap.append((u,u+d*x/W+(min(p,.7)*.8 if m==len(ch)-1 else 0),c)); u+=d*x/W
        ln.append((t,t+d,s)); out+=[a,np.zeros(int(p*sr))]; t+=d+p
    y=np.concatenate(out); sf.write(name+'.wav',y,sr); json.dump(dict(cap=cap,lines=ln,dur=len(y)/sr),open(name+'.json','w'))
    for q,l in enumerate(ln): print(q,round(l[0],2),round(l[1],2),l[2])
    print('DURATION',round(len(y)/sr,2),'(must be >= 35)')
