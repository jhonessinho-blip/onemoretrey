import spot; spot.load('well')
from spot import *
GY=700; PX=18; BLU=0xFF5CC8FF
def earth(c,holes,t,water=0,reveal=0,a=1):
    """holes: (x,width,depth_ft,lit)"""
    c.drawRect(skia.Rect(0,GY,W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,GY),(0,GY+640)],[0xFF17120E,0xFF040406])))
    R=random.Random(3)
    for i in range(70): x,y=R.uniform(0,W),R.uniform(GY+20,GY+600); c.drawCircle(x,y,R.uniform(2,6),F(al(0xFF6A5236,.35*(1-(y-GY)/700))))
    for k in(130,290,430): q=skia.Path(); q.moveTo(0,GY+k); [q.lineTo(x,GY+k+9*math.sin(x*.012+k)) for x in range(0,1100,40)]; c.drawPath(q,S(al(0xFF6A5236,.28),2.5))
    if reveal>0:
        y=GY+30*PX; c.drawRect(skia.Rect(0,y,W,y+70),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,y),(0,y+70)],[al(BLU,.45*reveal),al(BLU,0)]))); c.drawLine(0,y,W,y,S(al(BLU,.9*reveal),3))
    for x,w,d,lit in holes:
        if d<=0: continue
        y1=GY+d*PX; r=skia.Rect(x-w/2,GY-2,x+w/2,y1); c.drawRect(r,F(0xFF020204))
        if lit: c.drawRect(r,skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,GY),(0,max(y1,GY+60))],[al(0xFFE0A850,.42),al(0xFFE0A850,.10)])))
        if water>0 and d>=30: h=water*PX; c.drawRect(skia.Rect(x-w/2,y1-h,x+w/2,y1),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,y1-h),(0,y1)],[al(BLU,.85),al(0xFF1E6FB0,.8)])))
        p=P([(x-w/2,GY),(x-w/2,y1),(x+w/2,y1),(x+w/2,GY)]); (c.drawPath(p,gs(GLD,6,9,.5)) if lit else None); c.drawPath(p,S(GLD if lit else 0xFF5A4A34,3.5))
    c.drawLine(0,GY,W,GY,S(al(GLD,.75),3))
def sky(c,t,cx=540,wide=.7,power=1):
    c.save(); c.translate(0,GY-FL); c.clipRect(skia.Rect(0,FL-GY,W,FL+60)); bg(c,t,cx,wide,power); c.restore(); c.drawRect(skia.Rect(0,0,W,120),F(0xFF030408))
def shovel(c,x,y,a,s=1):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); c.drawLine(0,-70,0,30,S(GL2,7)); c.drawLine(-14,-70,14,-70,S(GL2,7)); q=skia.Path(); q.moveTo(-18,28); q.lineTo(18,28); q.lineTo(15,58); q.lineTo(0,74); q.lineTo(-15,58); q.close(); c.drawPath(q,F(0xFFD5D2DC)); c.restore()
def digger(c,x,y,t,s=.72,on=True,dark=False,dirt=True):
    k=math.sin(t*11) if on else 0; fig(c,x,y,armL=((10,14),(52,22+10*k)),armR=((14,10),(26,38+10*k)),s=s,sub=False,dark=dark,t=t,cap=not dark); shovel(c,x+44*s,y-44*s+10*k*s,24+8*k,s*.95)
    if on and dirt:
        for i in range(7): v=((t*1.8+i/7)%1); xx=x+50*s-(120+18*i)*v*s; yy=y-10-(330*v-420*v*v)*s; c.drawCircle(xx,yy,5*(1-v*.5),F(al(0xFF9A7848,1-v)))
def depth(c,x,d,a=1):
    y1=GY+d*PX; c.drawLine(x,GY,x,y1,S(al(GL2,.7*a),2.5)); [c.drawLine(x-9,y,x+9,y,S(al(GL2,.7*a),2.5)) for y in(GY,y1)]; txt(c,f'{int(d)} FT',x+20,(GY+y1)/2+12,36,GL2,TX,a=a,al_=0)
HX=[110+i*95.5 for i in range(10)]
def a0(c,t):
    sky(c,t,wide=1.0); earth(c,[],t); head(c,'LOOKING FOR','WATER',col=BLU); k=back(cl((t-.2)/.3)); fig(c,300,GY,s=.95*k+.001,sub=False,dark=True,t=t); fig(c,780,GY,s=.95*back(cl((t-.45)/.3))+.001,sub=False,t=t)
    if t>1.2: a=.5+.5*math.sin(t*5); y=GY+30*PX; [c.drawLine(x,y,x+22,y,S(al(BLU,.5*a),3)) for x in range(20,1080,44)]; txt(c,'?',540,y-24,70,BLU,TX,glow=10,a=a)
def first(c,t):
    k1,k2,k3,k4=T(1),T(2),T(3),T(4)
    if t<k2+.55: n=0; d=3*ss(k1+.1,k1+1.5,t); cur=(HX[0],d); mv=None
    st=[(k2+.75,1),(k3+.05,2),(k3+.75,3),(k3+1.3,4),(k3+1.65,5),(k3+1.95,6),(k4,7),(k4+.2,8),(k4+.4,9)]
    done=[(HX[0],3 if t>k1+1.5 else 3*ss(k1+.1,k1+1.5,t))]; i=0
    for a,j in st:
        if t>a: i=j; done.append((HX[j],3*cl((t-a)/.35)))
    x=HX[i]; X=lp(HX[max(0,i-1)],x,cl((t-(st[i-1][0]-.12))/.2)) if i else x
    sky(c,t,X,.45,.8); earth(c,[(q,72,dd,False) for q,dd in done],t)
    if t<k2: head(c,'HOLE 1','3 FEET' if t>k1+.9 else 'DIGGING',col=WH)
    elif t<k4: head(c,f'HOLE {i+1}','NOTHING' if (t*2)%1<.6 or i<2 else 'NEXT',col=WH)
    else: head(c,'THREE FEET EACH',f'{min(10,i+1)} HOLES',col=WH)
    dd=done[-1][1] if i else done[0][1]; rest=(k1+1.6<t<k2+.7); 
    if rest: fig(c,HX[0]+(0 if t<k2+.2 else 60*ss(k2+.2,k2+.7,t)),GY+(dd*PX if t<k2 else dd*PX*(1-ss(k2,k2+.25,t))),armL=((-22,2),(-46,-22)),armR=((22,2),(46,-22)),s=.72,sub=False,dark=True,t=t)
    elif t>k4+1.0: fig(c,HX[9],GY+3*PX,s=.72,sub=False,dark=True,t=t)
    else: digger(c,X,GY+dd*PX,t,dark=True)
DK=[]
def second(c,t):
    k=[T(i) for i in range(5,11)]; keys=[(k[0]+.6,0),(k[1]+.2,3),(k[2]-.15,3),(k[2]+.35,10),(k[3]-.15,10),(k[3]+.45,20),(k[4]-.15,20),(k[4]+.5,29),(k[4]+3,29),(k[5]-.15,29),(k[5]+.55,30)]
    d=0
    for (a,x),(b,y) in zip(keys,keys[1:]):
        if t>=a: d=lp(x,y,cl((t-a)/(b-a)))
    hit=k[5]+.6; h=t-hit; stop=k[4]+.9<t<k[5]-.1; sky(c,t,540,.5,1); earth(c,[(540,120,d,True)],t,water=min(9,max(0,h)*5.5),reveal=cl(h/.3)*.8)
    if t<k[1]: head(c,'THE SECOND MAN','ONE SPOT',col=GL2)
    elif h<0: head(c,'NOTHING YET' if not stop else 'ALMOST QUIT',f'{int(d)} FEET',col=WH if not stop else 0xFFFFB9A0)
    else: head(c,'30 FEET','WATER',col=BLU,sc=back(cl(h/.25))+.001)
    if d>=3 and h<0: depth(c,640,d)
    y=GY+d*PX-(min(9,max(0,h)*5.5)*PX*.8 if h>0 else 0)
    if h>0: fig(c,540,y+20,*UP(t),s=.72,sub=False,t=t)
    elif stop: fig(c,540,y,armL=((-10,-20),(14,-52)),armR=((10,-20),(-14,-52)),s=.72,sub=False,look=-.4,t=t)
    else: digger(c,540,y,t,on=t>k[0]+.5)
    if k[3]+.3<t<k[4]+.4:
        for j,X in enumerate((170,270,820,920)): b=cl((t-k[3]-.3-.08*j)/.2); fig(c,X,GY-abs(math.sin(t*10+j))*8,armR=((24,8),(58,30)) if j<2 else None,armL=((-24,8),(-58,30)) if j>1 else None,s=.8,sub=False,dark=True,a=b,t=t)
        say(c,'HA HA!',220,GY-215,back(cl((t-k[3]-.8)/.2))); say(c,'GIVE UP!',870,GY-215,back(cl((t-k[3]-1.05)/.2)))
    if h>0:
        for i in range(26):
            v=(h*1.1+i/26)%1; R=random.Random(i); vx=R.uniform(-150,150); c.drawCircle(540+vx*v,y-60-(520*v-620*v*v),6*(1-v*.5),F(al(BLU,1-v)))
        c.drawCircle(540,y,260,skia.Paint(Shader=skia.GradientShader.MakeRadial((540,y),260,[al(BLU,.35),0])))
def comp(c,t):
    k,k2=T(11),T(12); sky(c,t,800 if t>k2+1.3 else 540,.5 if t>k2+1.3 else 1.0); v=ss(k+.1,k+1.2,t); hs=[(60+i*50,36,3*v,False) for i in range(10)]; earth(c,hs+[(800,110,30*v,True)],t,water=9*ss(k2+1.2,k2+1.9,t),reveal=.5*ss(k2+1.2,k2+1.9,t))
    if t<k2: head(c,'SAME WORK',f'{int(30*v)} FEET  =  {int(30*v)} FEET',col=GL2)
    elif t<k2+1.35: head(c,'10  ×  3 FEET','10 HOLES',col=WH)
    else: head(c,'1  ×  30 FEET','A WELL',col=BLU)
    fig(c,285,GY,s=.85,sub=False,dark=True,look=.6,t=t); w=t>k2+1.35; fig(c,920,GY,*(UP(t) if w else (None,None)),s=.85,sub=False,t=t)
    if v>=1: txt(c,'3 FT',285,GY+110,36,0xFF9A8A70,TX); txt(c,'30 FT',905,GY+300,36,GL2,TX)
def end(c,t):
    k,k2=T(13),T(14); z=ss(k2,k2+1.0,t); cxs=[(180,72,3),(360,72,3),(720,72,3),(900,72,3)]
    sky(c,t,540,.5,lp(.6,1.2,z)); d=lp(3,30,ss(k2+.5,k2+2.2,t)); earth(c,[(x,w,dd,False) for x,w,dd in cxs]+[(540,120,d,True)],t,water=9*ss(k2+2.2,k2+2.8,t),reveal=.7*ss(k2+2.2,k2+2.8,t))
    if t<k2: head(c,"YOU DON'T NEED A",'NEW DREAM',col=WH); vv=ss(k+.9,k+1.2,t); c.drawLine(300,452,300+480*vv,452,S(GLD,9)) if vv>0 else None
    else: head(c,'STAY','GO DEEPER',col=GL2)
    y=GY+d*PX
    if d<30: digger(c,540,y,t,on=t>k2+.4)
    else: h=9*ss(k2+2.2,k2+2.8,t); fig(c,540,y-h*PX*.8+20,*UP(t),s=.72,sub=False,t=t)
draw,SC=film([(0,a0),(T(1)-.15,first),(T(5)-.2,second),(T(11)-.2,comp),(T(13)-.25,end)])
