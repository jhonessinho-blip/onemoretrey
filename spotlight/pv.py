import sys,skia,importlib; M=importlib.import_module(sys.argv.pop(1))
s=skia.Surface(1080,1920); ts=[float(x) for x in sys.argv[2:]]; C=6; R=-(-len(ts)//C); sh=skia.Surface(C*360,R*640)
for i,t in enumerate(ts):
    c=s.getCanvas(); c.clear(0xFF000000); c.save(); M.draw(c,t); c.restoreToCount(1); sh.getCanvas().drawImageRect(s.makeImageSnapshot(),skia.Rect.MakeXYWH(i%C*360,i//C*640,360,640),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
sh.makeImageSnapshot().save(sys.argv[1],skia.kJPEG,90)
