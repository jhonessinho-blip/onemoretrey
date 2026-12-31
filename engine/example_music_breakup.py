from motiv import *
def extra(s,ch):
    for i in range(20):                      # guitar sings during the first show
        b,cn=ch[(i//8)%4]; ex=cn+(cn[0]+12,); s.n('gtr',ex[(0,2,3,2,1,3,2,1)[i%8]]+12,20+i*.25,.6,112)
    for i in range(12):
        b,cn=ch[i//4%4]; ex=cn+(cn[0]+12,); s.n('gtr',ex[(0,1,2,3)[i%4]]+12,33+i*.25,.6,112)
make('mz.wav',37,7,[(0,'m'),(3,'M'),(10,'M'),(8,'M')],[(0,8,0),(8,16,1),(16,20,2),(20,28,3),(28,30.4,6),(30.4,31.4,4),(31.4,32.9,5),(33,36,3)],[20,31.4,33],(36,3,'M'),seed=23,extra=extra)
mix('mz.wav','z_sfx.wav','joined.mp4','one-more-trey-same-breakup.mp4',37,.55)
