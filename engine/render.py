"""python3 render.py MODULE preview out.jpg 1:0.5 2:3.0 ...   -> contact sheet (scene:time)
   python3 render.py MODULE scenes 1 3 5                      -> renders scene files MODULE_N.mp4
   python3 render.py MODULE join audio.wav out.mp4            -> joins all scenes with the audio"""
import sys,os,subprocess,importlib,skia
M=importlib.import_module(sys.argv[1]); SC=M.SC; W,H=1080,1920; mode=sys.argv[2]; name=sys.argv[1]
if mode=='preview':
    shots=[(int(a.split(':')[0]),float(a.split(':')[1])) for a in sys.argv[4:]]; cols=6; rows=-(-len(shots)//cols)
    s=skia.Surface(W,H); sh=skia.Surface(cols*360,rows*640)
    for i,(k,t) in enumerate(shots):
        c=s.getCanvas(); c.clear(0xFF000000); c.save(); SC[k-1][0](c,t); c.restoreToCount(1)
        sh.getCanvas().drawImageRect(s.makeImageSnapshot(),skia.Rect.MakeXYWH(i%cols*360,i//cols*640,360,640),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    sh.makeImageSnapshot().save(sys.argv[3],skia.kJPEG,88)
elif mode=='scenes':
    for k in map(int,sys.argv[3:]):
        fn,d=SC[k-1]; s=skia.Surface.MakeRaster(skia.ImageInfo.Make(W,H,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType)); tmp=f'tmp_{name}_{k}.mp4'
        q=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgba -s {W}x{H} -r 30 -i - -vf format=yuv420p -c:v libx264 -crf 18 -preset veryfast -threads 1 -colorspace bt709 {tmp}'.split(),stdin=subprocess.PIPE); c=s.getCanvas()
        for i in range(int(d*30)): c.clear(0xFF000000); c.save(); fn(c,i/30); c.restoreToCount(1); q.stdin.write(s.makeImageSnapshot().tobytes())
        q.stdin.close()
        if q.wait()==0: os.rename(tmp,f'{name}_{k}.mp4')
else:
    open('list.txt','w').write(''.join(f'file {name}_{k}.mp4\n' for k in range(1,len(SC)+1)))
    subprocess.check_call('ffmpeg -y -v error -f concat -i list.txt -c copy joined.mp4'.split())
    subprocess.check_call(['ffmpeg','-y','-v','error','-i','joined.mp4','-i',sys.argv[3],'-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5','-ar','44100','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[4]])
