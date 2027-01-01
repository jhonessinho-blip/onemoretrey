import spot; spot.load('lights')
from spot import *
RD=0xFFFF8A6A; GRY=0xFF6A7192; NV=0xFF0B0D16
def cue(s,i=0):  # start time of the i-th caption chunk containing s
    return [a for a,b,x in spot.CAP if s in x][i]
def at(c,x,y,s,f,rot=0):
    if s<=.01: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); f(); c.restore()
def dr(c,p,col,fill=NV,w=4,gl=.5):
    if gl: c.drawPath(p,gs(col,w+3,9,gl))
    c.drawPath(p,F(fill)); c.drawPath(p,S(col,w))
def rc(x0,y0,x1,y1,r=4): return rbox(x0,y0,x1,y1,r)
# objects: origin = bottom centre
def house(c,x,y,s,t,col=GLD,lit=1,a=1):
    def f():
        dr(c,rc(-200,-150,200,0,2),col); dr(c,P([(-225,-150),(0,-265),(225,-150)],True),col)
        for k in(-150,-95,95,150): dr(c,rc(k-20,-118,k+20,-62,3),col,mix(NV,0xFFFFD98A,.85*lit) if (int(t*.9+k)%5 or lit<1) else 0xFF4A3A1C,3,0)
        for k in(-52,52): dr(c,rc(k-9,-150,k+9,0,1),col,NV,3,0)
        dr(c,rc(-26,-84,26,0,3),col,mix(NV,0xFFFFD98A,.5*lit),3,0); c.drawCircle(0,-198,18,F(mix(NV,0xFFFFD98A,.85*lit))); c.drawCircle(0,-198,18,S(col,3))
    at(c,x,y,s,f)
def wheel(c,x,t,col,r=27,v=0):
    c.drawCircle(x,-r,r,F(0xFF05060A)); c.drawCircle(x,-r,r,S(col,4)); 
    for j in range(3): a=t*v+j*2.094; c.drawLine(x,-r,x+math.cos(a)*(r-7),-r+math.sin(a)*(r-7),S(col,3))
def car(c,x,y,s,t,col=GLD,v=0):
    def f():
        q=skia.Path(); q.moveTo(-170,-26); q.lineTo(-168,-62); q.cubicTo(-120,-78,-90,-76,-70,-80); q.cubicTo(-40,-122,40,-124,78,-82); q.cubicTo(120,-80,165,-66,172,-46); q.lineTo(172,-26); q.close(); dr(c,q,col)
        q=skia.Path(); q.moveTo(-50,-80); q.cubicTo(-28,-108,34,-110,58,-80); q.close(); c.drawPath(q,F(0xFF27304E)); c.drawPath(q,S(col,3)); c.drawLine(4,-103,4,-80,S(col,3)); c.drawLine(-180,-84,-150,-78,S(col,5))
        g=.7+.3*math.sin(t*6); c.drawCircle(160,-50,26,gp(GL2,12,.6*g)); c.drawCircle(160,-50,6,F(GL2)); wheel(c,-105,t,col,27,v); wheel(c,108,t,col,27,v)
    at(c,x,y,s,f)
def truck(c,x,y,s,t,v=0):
    def f():
        k=3*math.sin(t*16) if v else 1.2*math.sin(t*9); c.translate(0,k*.5)
        dr(c,P([(-175,-38),(-175,-100),(-20,-100),(-20,-150),(66,-150),(96,-98),(165,-90),(172,-38)],True),0xFFB9BED2,gl=.2); c.drawPath(P([(-4,-136),(56,-136),(78,-98),(-4,-98)],True),F(0xFF27304E)); c.drawPath(P([(-4,-136),(56,-136),(78,-98),(-4,-98)],True),S(0xFFB9BED2,3))
        for q in((-130,-62),(-98,-54),(110,-60)): c.drawOval(skia.Rect(q[0]-17,q[1]-8,q[0]+17,q[1]+8),F(0xFF7A4A2A))
        wheel(c,-112,t,0xFFB9BED2,29,v); wheel(c,112,t,0xFFB9BED2,29,v)
        for j in range(4): z=(t*.9+j/4)%1; c.drawCircle(-188-55*z,-34-22*z,6+13*z,S(al(0xFF8E93A8,.7*(1-z)),3))
    at(c,x,y,s,f)
def watch(c,x,y,s,t,col=GLD):
    def f():
        dr(c,rc(-24,-118,24,118,10),col); [c.drawLine(-24,k,24,k,S(col,2.5)) for k in(-98,-80,80,98)]; c.drawCircle(0,0,60,gp(col,18,.5)); c.drawCircle(0,0,58,F(0xFF15120A)); c.drawCircle(0,0,58,S(col,7)); c.drawLine(62,0,72,0,S(col,8))
        for j in range(12): a=j*.5236; c.drawLine(44*math.cos(a),44*math.sin(a),50*math.cos(a),50*math.sin(a),S(GL2,3))
        for L,sp,w in((26,.5,5),(38,6,3)): a=t*sp-1; c.drawLine(0,0,L*math.cos(a),L*math.sin(a),S(WH,w))
    at(c,x,y,s,f)
def jacket(c,x,y,s,t):
    def f():
        cc=0xFFB9BED2; c.rotate(4*math.sin(t*2.4)); c.drawPath(P([(0,-112),(0,-96),(-52,-74)]),S(GRY,5)); c.drawLine(0,-96,52,-74,S(GRY,5))
        dr(c,P([(-28,-84),(28,-84),(64,-66),(96,40),(66,52),(52,0),(52,96),(-52,96),(-52,0),(-66,52),(-96,40),(-64,-66)],True),cc,gl=.2); c.drawLine(0,-76,0,96,S(cc,3)); c.drawPath(P([(-28,-84),(0,-50),(28,-84)]),S(cc,3))
        r=rc(14,34,44,66,3); c.drawPath(r,F(0xFF7A4A2A)); [c.drawLine(18+i*9,30,18+i*9,38,S(GL2,2.5)) for i in range(3)]; r=rc(-46,-20,-20,8,3); c.drawPath(r,F(0xFF7A4A2A)); [c.drawLine(-50,-14+i*9,-42,-14+i*9,S(GL2,2.5)) for i in range(3)]
    at(c,x,y,s,f)
def tag(c,x,y,s,b,t,big=46):
    if b<=.01:return
    f=skia.Font(TB,big); w=f.measureText(s)/2+30
    def g():
        c.drawLine(0,-70,0,-34,S(RD,4)); r=rbox(-w,-36,w,38,12); c.drawPath(r,gs(RD,8,12,.7)); c.drawPath(r,F(0xFF2A0F0C)); c.drawPath(r,S(RD,4.5)); txt(c,s,0,big*.36+1,big,WH,TB)
    at(c,x,y,b,g,5*math.sin(t*3+x))
def leo(c,x,y,arms=(None,None),s=1.15,t=0,a=1,chain=1,look=0):
    c.drawPath(rbox(x-48*s,y-170*s,x+48*s,y,46*s),gp(0xFF7E8BC0,22,.42*a)); fig(c,x,y,*arms,s=s,dark=True,a=a,t=t,look=look)
    if chain and a>.5: q=skia.Path(); q.moveTo(x-22*s,y-98*s); q.quadTo(x,y-58*s,x+22*s,y-98*s); c.drawPath(q,S(GLD,5)); c.drawCircle(x,y-74*s,8*s,F(GLD))
def sam(c,x,y,arms=(None,None),s=1.15,t=0,**k): fig(c,x,y,*arms,s=s,t=t,**k)
def name(c,s,x,y=FL+122,col=GL2): txt(c,s,x,y,34,col,TX,sp=4)
def ring(c,x,t,a=1): 
    yy=FL-310+10*math.sin(t*7); c.drawPath(P([(x-26,yy-26),(x+26,yy-26),(x,yy+8)],True),gp(GRN,12,.8*a)); c.drawPath(P([(x-26,yy-26),(x+26,yy-26),(x,yy+8)],True),F(al(GRN,a)))
def two(c,t,k=.0):   # both men with their things
    house(c,270,FL-4,.86,t); car(c,250,FL+6,.78,t); truck(c,810,FL+6,.86,t)
def sA(c,t):
    bg(c,t,wide=1.25); pick=t>1.6; head(c,'ONE OF THEM IS','RICH' if not pick else 'PICK ONE',col=GRN if not pick else WH,sc=1+.1*max(0,1-abs(t-1.7)/.15)); two(c,t); leo(c,455,FL,t=t); sam(c,640,FL,t=t); name(c,'LEO',455,col=GLD); name(c,'SAM',640)
    ring(c,455 if int(t*2.6)%2==0 else 640,t)
    for i,x in enumerate((270,820)): txt(c,'?',x,760+(-30 if i==0 else 90)+12*math.sin(t*4+i),90,GL2,TX,glow=12)
def sB(c,t):
    bg(c,t,wide=1.15); head(c,'LEO','LOOKS RICH',col=GL2); pop_=lambda q:back(cl((t-q)/.28))
    house(c,400,FL-4,1.28*pop_(cue('big house')-.05),t); q=cue('fast car')-.05; v=ss(q,q+.55,t); car(c,lp(1300,770,v),FL+8,1.02,t,v=-14 if v<1 else 0) if t>q else None
    watch(c,845,810,1.12*pop_(cue('gold watch')),t); leo(c,520,FL,(None,((26,-34),(56,-86))) if t<q else UP(t),t=t)
def sC(c,t):
    k=T(2); bg(c,t,wide=.95,power=.8); head(c,'SAM','LOOKS BROKE',col=0xFFB9BED2); q=cue('old truck')-.25; v=ss(k-.2,q+.5,t); truck(c,lp(-200,330,v),FL+8,1.25,t,v=9 if v<1 else 0)
    jacket(c,820,790,1.3*back(cl((t-cue('old jacket'))/.28)),t); sam(c,640,FL,(None,((24,-34),(52,-82+10*math.sin(t*9)))),t=t,look=.4)
def sD(c,t):
    k=T(3); bg(c,t,wide=1.25); head(c,'BE HONEST','YOU PICKED LEO',col=GL2); two(c,t); leo(c,455,FL,UP(t),t=t); sam(c,640,FL,t=t,look=-.8); name(c,'LEO',455,col=GLD); name(c,'SAM',640); ring(c,455,t)
    c.save(); c.translate(455,FL-62); c.scale(1,1); z=ss(k+.1,k+.5,t); a=skia.Path(); a.addArc(skia.Rect(-105,-130,105,110),-90,359.9*z); c.drawPath(a,gs(GRN,10,10,.8)); c.drawPath(a,S(GRN,7)); c.restore()
def sE(c,t):
    k=T(4); q=cue('lights')+.05; on=t>q; u=cl((t-q)/.5); bg(c,t,wide=1.1 if on else .5,power=1.5 if on else .35); head(c,'NOW TURN ON','THE LIGHTS',col=GL2 if on else GRY)
    c.save(); c.translate(600,850); r=rbox(-120,-180,120,180,24); c.drawPath(r,gs(GL2 if on else GRY,10,18,.8 if on else .3)); c.drawPath(r,F(0xFF141722)); c.drawPath(r,S(GL2 if on else GRY,5)); r=rbox(-52,-105,52,105,14); c.drawPath(r,F(0xFF05060A)); c.drawPath(r,S(GRY,3)); y=-50 if on else 50; r=rbox(-44,y-48,44,y+48,10); c.drawPath(r,F(GL2 if on else 0xFF3A4058)); txt(c,'ON',0,-126,28,GL2 if on else GRY,TX); txt(c,'OFF',0,156,28,GRY if on else WH,TX); c.restore()
    z=ss(k-.1,q,t); hy=lp(60,-30,1) if on else lp(110,25,z); sam(c,410,FL,(None,((40,-60),(116,-170-30*(1 if on else 0)-20*z))),s=1.3,t=t,look=.7)
    if on:
        for j in range(12): an=j*.5236+t*.3; c.drawLine(600+210*math.cos(an),850+235*math.sin(an),600+(250+40*u)*math.cos(an),850+(275+40*u)*math.sin(an),S(al(GL2,.8),6))
        c.drawRect(skia.Rect(0,0,W,1330),F(al(0xFFFFF0CC,.85*(1-cl((t-q)/.35)))))
def sF(c,t):
    bg(c,t,wide=1.15); qs=[cue("bank's"),cue('loan'),cue('card')]; n=sum(t>q for q in qs); i=0 if t<cue('The car is')-.05 else 1 if t<cue('The watch is')-.05 else 2
    head(c,'DOES HE OWN' if n<3 else 'LEO OWNS',('THE HOUSE?','THE CAR?','THE WATCH?')[i] if n<3 else 'NONE OF IT',col=RD if t>qs[i] else GL2)
    cs=[RD if t>q else GLD for q in qs]; pu=lambda j:1+.035*math.sin(t*9)*(i==j)
    house(c,400,FL-4,1.28*pu(0),t,cs[0],lit=1 if t<qs[0] else .15); car(c,770,FL+8,1.02*pu(1),t,cs[1]); watch(c,845,790,1.12*pu(2),t,cs[2]); leo(c,560,FL,(((-24,-30),(-10,-62)),((24,-30),(10,-62))) if n else (None,None),t=t,look=(-.9,.9,.9)[i])
    for (x,y,s),q in zip(((320,935,"BANK'S"),(790,1135,'LOAN'),(845,965,'ON A CARD')),qs): tag(c,x,y,s,back(cl((t-q)/.25)),t,46 if len(s)<8 else 40)
def bundle(c,x,y,s=1,a=1,col=GRN):
    def f():
        r=rc(-62,-50,62,0,6); dr(c,r,col,0xFF10532F if col==GRN else 0xFF3A1712,3.5,.35*a); [c.drawRect(skia.Rect(z-5,-50,z+5,0),F(0xFFE8C98C)) for z in(-45,45)]; txt(c,'$1K',0,-14,31,WH,TB)
    at(c,x,y,s,f)
def sG(c,t):
    k=T(6); q=cue('and keeps'); n=int(cl((t-k-.35)/.9)*10+.01); g=[cl((t-q+.25-j*.085)/.35) for j in range(10)]; left=10-sum(v>=.6 for v in g)
    bg(c,t,wide=1.1); head(c,'LEO MAKES EVERY MONTH' if t<q else 'LEO KEEPS',f'${n*1000:,}' if t<q-.25 else f'${left*1000:,}',col=GRN if left>0 and t>=0 else RD)
    for x,y,s in((790,700,"BANK'S"),(840,870,'LOAN'),(800,1040,'CARD')): tag(c,x,y,s,1,t,42)
    for j in range(n):
        x,y=340+(j%2)*135,FL-4-(j//2)*56; v=g[9-j]; X,Y=((790,700),(840,870),(800,1040))[j%3]
        if v<1: bundle(c,lp(x,X,v),lp(y,Y+20,v)-90*arc(v),1-.6*v)
    leo(c,185,FL,(None,PT) if t<q else (None,((24,24),(52,2))),t=t,look=.5)
def sH(c,t):
    k=T(7); q=cue('keeps one'); n=int(cl((t-k-.35)/.5)*5+.01); g=[cl((t-q+.1-j*.1)/.4) for j in range(4)]; bg(c,t,wide=1.1); head(c,'SAM MAKES EVERY MONTH' if t<q else 'SAM KEEPS',f'${n*1000:,}' if t<q else '$1,000',col=GRN,sc=1+.1*max(0,1-abs(t-q-.1)/.15))
    c.drawPath(rc(745,760,925,1010,16),F(NV)); c.drawPath(rc(745,760,925,1010,16),S(GRY,4)); txt(c,'LIVING',835,850,32,0xFFB9BED2,TX); txt(c,'COSTS',835,890,32,0xFFB9BED2,TX); txt(c,'$4,000',835,955,42,WH,TX,a=cl((t-q-.2)/.2))
    for j in range(n):
        x,y=470,FL-4-j*58
        if j==0: z=ss(q,q+.3,t); c.drawCircle(x,y-25,150,skia.Paint(Shader=skia.GradientShader.MakeRadial((x,y-25),150,[al(GRN,.5*z),0]))); bundle(c,x,y,1+.35*z+.04*math.sin(t*6)*z)
        else:
            v=g[4-j]
            if v<1: bundle(c,lp(x,835,v),lp(y,960,v)-60*arc(v),1-.7*v)
    sam(c,270,FL,(None,PT),t=t,look=.5)
def sI(c,t):
    k=T(8); q=cue('stop.'); off=t>q; bg(c,t,wide=1.25,power=1 if not off else .45+.2*(math.sin(t*40)>0)*(t<q+.4)); head(c,'ONE MORNING','PAYDAY' if not off else 'NO PAYCHECK',col=GRN if not off else RD)
    for x,w in((330,0),(750,1)):
        y=760+8*math.sin(t*3+w); z=cl((t-q)/.7)
        for sg in(-1,1):
            c.save(); c.translate(x+sg*60*z,y+240*z*z); c.rotate(sg*28*z); c.clipRect(skia.Rect(-150 if sg<0 else 0,-90,0 if sg<0 else 150,90)); r=rc(-130,-65,130,65,8); cc=GRN if not off else RD; c.drawPath(r,gs(cc,6,9,.5)); c.drawPath(r,F(0xFF0F2A1C if not off else 0xFF2A0F0C)); c.drawPath(r,S(cc,4)); txt(c,'PAYCHECK',0,-14,34,WH,TX); txt(c,('$10,000','$5,000')[w],0,38,42,cc,TB)
            if off: c.drawLine(0,-65,0,65,S(cc,4))
            c.restore()
    A=(((-20,-34),(-10,-78)),((20,-34),(10,-78))) if off else (((-24,-30),(-44,-70)),((24,-30),(44,-70)))
    leo(c,330,FL,A,t=t); sam(c,750,FL,A if off else A,t=t); name(c,'LEO',330,col=GLD); name(c,'SAM',750)
def sJ(c,t):
    k=T(9); u=t-k; z=cue('zero* months'); bg(c,t,wide=1.1,power=.7); head(c,'LEO CAN LAST','0 MONTHS' if t>z else '...',col=RD,sc=back(cl((t-z)/.25))+.001 if t>z else 1)
    v=cl((u-.1)/1.5)**2; house(c,400,FL-4,1.28,t,GRY,lit=0); tag(c,400,1010,'FOR SALE',back(cl((u-.35)/.25)),t,42); X=lp(770,1400,v); car(c,X,FL+8-10*v,1.02,t,RD,v=8); c.drawLine(X+172,FL-70,X+330,FL-160,S(GRY,6)); w=cl((u-.3)/.9); watch(c,845+40*w,lp(790,640,w),1.12*(1-w),t,RD) if w<1 else None
    leo(c,620,FL,(((-20,26),(-34,40)),((26,-20),(70,-50))) if u<1.3 else (((-20,-34),(-8,-80)),((20,-34),(8,-80))),t=t,look=.8 if u<1.3 else 0,chain=0)
def brick(c,x,y,i,a=1,w=150,h=62,col=GRN,lab='MONTH'):
    r=rc(x-w/2+3,y-h+3,x+w/2-3,y-1,7); c.drawPath(r,gs(col,5,8,.35*a)); c.drawPath(r,F(al(0xFF0B2A1A,a))); c.drawPath(r,S(al(col,a),3.5)); txt(c,f'{lab} {i}',x,y-h/2+10,24,WH,TX,a=a)
def sK(c,t):
    q,q2=cue('five years'),cue('sixty thousand'); k=T(10); m=cl((t-k-.75)/(q2+.1-k-.75)); n=int(60*m+.01); bg(c,t,wide=1.2); head(c,f'$1,000 A MONTH  ·  MONTH {n}' if n<60 else '60 MONTHS  ×  $1,000',f'${n*1000:,}',col=GRN,sc=1+.12*max(0,1-abs(t-q2-.15)/.15))
    for y in range(5):
        x=360+y*135; f=min(12,max(0,n-12*y)); 
        for j in range(f):
            yy=FL-4-j*41; r=rc(x-54,yy-36,x+54,yy,5); g=(y*12+j==n-1); c.drawPath(r,gs(GRN,6,8,.9 if g else .25)); c.drawPath(r,F(0xFF10532F)); c.drawPath(r,S(GRN,2.5)); c.drawRect(skia.Rect(x-11,yy-36,x+11,yy),F(0xFFE8C98C))
        txt(c,f'YEAR {y+1}',x,FL+50,26,GL2 if n>12*y else GRY,TX)
    sam(c,185,FL,(None,((28,-26),(60,-70+12*math.sin(t*12)))) if n<60 else UP(t),t=t,look=.5)
def wall(c,t,n,cx=540,y0=FL,a=1,jig=0,first=1):
    for i in range(n):
        x=cx+(i%3-1)*150; y=y0-(i//3)*62; brick(c,x+jig*math.sin(t*9+i),y,i+1,a)
def paper(c,x,y,s,ok,z,t):
    def f():
        col=GRN if ok else RD; r=rc(-70,-88,70,88,8); cc=col if z>0 else GL2; c.drawPath(r,gs(cc,7,9,.5)); c.drawPath(r,F(0xFF141722)); c.drawPath(r,S(cc,4)); txt(c,'JOB',0,-42,36,WH,TX); [c.drawLine(-42,-18+j*16,42-14*j,-18+j*16,S(GRY,4)) for j in range(2)]
        if z>0:
            if ok: c.drawPath(P([(-26,46),(-6,66),(32,22)]),S(GRN,11))
            else: c.drawLine(-22,24,22,66,S(RD,10)); c.drawLine(22,24,-22,66,S(RD,10))
    at(c,x,y,s,f,3*math.sin(t*3+x))
def sL(c,t):
    k=T(11); n=int(cl((t-k+.05)/.75)*15+.01); bg(c,t,wide=1.1); head(c,'$60,000  ÷  $4,000 A MONTH',f'{n} MONTHS',col=GRN,sc=1+.1*max(0,1-abs(t-k-.75)/.15)); wall(c,t,n); y=FL-((n+2)//3)*62; q=cue('right job'); sam(c,540,y,UP(t) if t>q+.15 else (None,None),s=.95,t=t,look=0,sub=False)
    for i,(x,yy) in enumerate(((190,760),(890,760),(540+195,620))):
        b=back(cl((t-k-.8-i*.28)/.25)); zz=cl((t-k-1.05-i*.3)/.1); paper(c,x if i<2 else 890,yy if i<2 else 985,.85*b if i<2 else .95*b,i==2,zz,t)
def sM(c,t):
    k=T(12); q=cue('how long',0); v=ss(k+.5,q-.1,t)
    if t<q-.08:
        bg(c,t,wide=1.1,power=.8); head(c,'RICH IS NOT','WHAT THEY SEE',col=WH); c.save(); c.saveLayerAlpha(None,int(255*(1-.88*v))); house(c,400,FL-4,1.28,t); car(c,770,FL+8,1.02,t); watch(c,845,800,1.12,t); c.restore(); c.restore(); leo(c,560,FL,t=t)
        R=random.Random(3)
        for i in range(46):
            x,y=R.uniform(160,960),R.uniform(720,FL-20); z=cl(v*1.5-R.random()*.5); c.drawCircle(x+60*z,y-130*z,4*arc(z)+.1,F(al(GL2,arc(z))))
    else:
        bg(c,t,wide=1.1,power=1.2); head(c,'RICH IS','HOW LONG YOU STAND',col=GRN,sc=.86); wall(c,t,15,jig=.8); yy=FL-5*62; sam(c,540,yy,(((-24,22),(-26,-2)),((24,22),(26,-2))),s=1.0,t=t,sub=False)
        for i in range(16):
            z=(t*1.7+i*.137)%1; y=620+i*37; x=lp(-200,1200,z); L=90+40*(i%3)
            c.drawLine(x,y,x+L,y-6,S(al(0xFF9FB4E8,.55*arc(z)),4))
def sN(c,t):
    k=T(13); q=cue('how long',1); u=cl((t-k-.5)/(DUR-k-1.1)); n=15-int(u*11); f=(u*11)%1; bg(c,t,wide=1,power=1.1)
    if t<q-.05: head(c,'IF IT ALL','STOPPED TODAY',col=RD)
    else: head(c,'HOW LONG COULD','YOU STAND?',col=GL2,sc=1+.014*math.sin(t*5))
    rows=-(-n//3)
    for i in range(n): x=540+(i%3-1)*150; brick(c,x,FL-(i//3)*62,'?' ,1,col=GLD if i>=3 else RD)
    if f>0 and u<1: i=n-1+1; x=540+(i%3-1)*150; z=f; brick(c,x+(i%3-1)*90*z,FL-(i//3)*62+260*z*z,'?',1-z,col=RD) if i<15 else None
    # the man stands on the row below the one that is breaking
    p=15-u*11; yr=max(0,(n-1)//3+1)*62; full=n%3 in(0,2); yy=FL-(n//3+(1 if n%3==2 else 0))*62
    sam(c,540,yy,(((-34,-14+6*math.sin(t*11)),(-76,-30+12*math.sin(t*11))),((34,-14-6*math.sin(t*11)),(76,-30-12*math.sin(t*11)))),s=1.05,t=t,sub=False)
    for i,(x,y) in enumerate(((200,1000),(880,930),(190,760),(890,720))): txt(c,'?',x,y+10*math.sin(t*3+i),84,GL2,TX,glow=10,a=.45+.4*math.sin(t*3.5+i*1.7))
draw,SC=film([(0,sA),(T(1)-.12,sB),(T(2)-.15,sC),(T(3)-.12,sD),(T(4)-.15,sE),(T(5)-.15,sF),(T(6)-.15,sG),(T(7)-.15,sH),(T(8)-.2,sI),(T(9)-.2,sJ),(T(10)-.2,sK),(T(11)-.12,sL),(T(12)-.25,sM),(T(13)-.2,sN)])
