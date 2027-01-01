# python3 narrate3d.py NAME [voice] [speed]  : le n_NAME.json -> NAME.wav + NAME.json (tempo real de cada palavra)
import json,re,numpy as np,soundfile as sf,sys
from kokoro_onnx import Kokoro
k=Kokoro('kt.onnx','voices-v1.0.bin');NM=sys.argv[1];VO=sys.argv[2] if len(sys.argv)>2 else 'am_michael';SP=float(sys.argv[3]) if len(sys.argv)>3 else 1.28
S=json.load(open(f'n_{NM}.json'))
sr=24000;t=.15;out=[np.zeros(int(t*sr))];segs=[];words=[]
strip=lambda p:re.sub(r'[ˈˌː\s.,:;!?]','',p)
for ids,tx,p in S:
    parts=tx.split('|');ids=ids.split('|');full=''.join(parts)
    a,_,tm=k.create_timed(full.replace('*',''),voice=VO,speed=SP,lang='en-us',sentence_pause=.12,clause_pause=.04,trim=False)
    T=[(x.phoneme if hasattr(x,'phoneme') else x[0],x.start if hasattr(x,'start') else x[1],x.end if hasattr(x,'end') else x[2]) for x in tm]
    # inicios de palavra reais
    real=[x for x in T if strip(x[0])];st=[];prev=True
    for x in T:
        if not x[0].strip() or x[0] in '.,:;!?':prev=True;continue
        if prev:st.append(x[1]);prev=False
    L=[len(strip(k.tokenizer.phonemize(w.replace('*',''),'en-us'))) for w in full.split()];cum=np.cumsum([0]+L)/sum(L)
    s0=real[0][1];s1=real[-1][2];c=[]
    for q in cum[:-1]:
        g=real[min(len(real)-1,int(round(q*len(real))))][1];c.append(min(st,key=lambda z:abs(z-g)) if min(abs(z-g) for z in st)<.14 else g)
    for i in range(1,len(c)):c[i]=max(c[i],c[i-1]+.05)
    a=np.asarray(a).flatten();i0=max(0,int((s0-.04)*sr));i1=min(len(a),int((s1+.12)*sr));a=a[i0:i1].copy();a[-480:]*=np.linspace(1,0,480);off=t-i0/sr
    ws=full.split();c.append(s1);j=0
    for id,pt in zip(ids,parts):
        n=len(pt.split());segs.append([id,round(c[j]+off,3),round((c[j+n]-(0 if j+n==len(ws) else .04))+off,3)])
        for q in range(j,j+n):words.append([ws[q].replace('*','').strip('.,:'),round(c[q]+off,3),round(c[q+1]+off,3),'*' in ws[q]])
        j+=n
    out+=[a,np.zeros(int(p*sr))];t+=len(a)/sr+int(p*sr)/sr
x=np.concatenate(out);x=x/np.abs(x).max()*.9
sf.write(NM+'.wav',x,sr);json.dump(dict(segs=segs,words=words,dur=len(x)/sr),open(NM+'.json','w'));print('dur',round(len(x)/sr,2));[print(*q) for q in segs]
