"""Final mix for the narrated style: mix(name, dur, out) uses NAME.wav (voice), NAME_mus.wav, NAME_sfx.wav. Voice stays clearly above the music."""
import numpy as np,soundfile as sf; from scipy.io import wavfile; from scipy.signal import resample_poly,butter,sosfilt
def mix(name,dur,out,music=.62,sfx=.42):
    sr=44100;n=int(dur*sr); B=lambda o,f,k: butter(o,f,k,fs=sr,output='sos')
    def rd(p): _,a=wavfile.read(p); a=a.astype(float)/32768; o=np.zeros((n,2)); o[:min(n,len(a))]=a[:n]; return o/abs(o).max()
    m,x=rd(name+'_mus.wav'),rd(name+'_sfx.wav'); v,_=sf.read(name+'.wav'); v=resample_poly(v,147,80)[:n]; v=np.pad(v,(0,n-len(v)))
    v=sosfilt(B(2,75,'high'),v); v=v+.35*sosfilt(B(2,180,'low'),v)+.25*sosfilt(B(1,3500,'high'),v); v/=abs(v).max(); v=np.tanh(2*v)/np.tanh(2.0)
    env=np.sqrt(sosfilt(B(1,4,'low'),v**2).clip(0)); duck=1/(1+2.6*env/env.max()); lev=np.sqrt(sosfilt(B(1,.25,'low'),(m**2).mean(1)).clip(1e-9)); g=(lev/lev.max()).clip(.12,1)**-.45
    o=m*(g*duck)[:,None]*music+x*(sfx*(.45+.55*duck))[:,None]+v[:,None]*.82; o=np.tanh(o*1.15); o/=abs(o).max()/.94; k=int(.3*sr); o[-k:]*=np.linspace(1,0,k)[:,None]; wavfile.write(out,sr,(o*32767).astype(np.int16))
def start(name):
    """call BEFORE importing synth: sets DUR and returns (dur, T) with T(i) = start of line i"""
    import json,math,os; d=json.load(open(name+'.json')); D=math.ceil(d['dur']*30)/30; os.environ['DUR']=str(D); return D,(lambda i:d['lines'][i][0])
