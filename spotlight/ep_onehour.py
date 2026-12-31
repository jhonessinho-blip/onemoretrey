import spot; spot.load('onehour')
from spot import *
def pos(i): r,q=divmod(i,8); return 540+(q-3.5)*78,640+r*78
def sA(c,t):   # 24 hours, everyone
    t0=0; k2=T(1); bg(c,t); n=int(cl((t-.3)/1.3)*24+.5); head(c,'EVERY SINGLE DAY',f'{n} HOURS',col=GL2,sc=1+.05*(1-cl((t-1.6)/.2)) if t>1.6 else 1)
    for i in range(n): b=back(cl((t-.3-i*1.3/24)/.2)); x,y=pos(i); tile(c,x,y+5*math.sin(t*2+i*.7),max(.01,b))
    l,r=UP(t); fig(c,540,FL,l,r,t=t)
    a=ss(k2,k2+.5,t)
    for j,X in enumerate((150,260,370,710,820,930)): 
        aa=cl((t-k2-.07*abs(j-2.5))/.25)
        if aa>0: fig(c,X,FL,dark=True,a=aa,s=.86); x0,y0=X,FL-265; [tile(c,x0+(q%6-2.5)*15,y0-(q//6)*15+18,.2,'gold',aa*.8,gl=0) for q in range(24)]
def sB(c,t):   # sleep, work
    bg(c,t); k1,k2=T(2),T(3); n1=int(cl((t-k1-.1)/.6)*8+.01); n2=int(cl((t-k2-.1)/.6)*8+.01)
    left=24-n1-n2; head(c,'SLEEP  ·  WORK' if t>k2 else 'SLEEP',f'{left} LEFT',col=GL2)
    for i in range(24):
        x,y=pos(i); kd='sleep' if i<n1 else 'work' if 8<=i<8+n2 else 'gold'; on=(i<n1 and i==n1-1) or (i==7+n2); tile(c,x,y+5*math.sin(t*2+i*.7),1.0,kd,1 if kd=='gold' else .8)
    fig(c,540,FL,look=0,armR=PT if t<k2 else None,t=t)
    if t<k2: [txt(c,'z',600+30*j+6*math.sin(t*3+j),FL-190-40*((t*.9+j/3)%1)-24*j,30+8*j,0xFF8C9CE0,TX,a=1-((t*.9+j/3)%1)) for j in range(3)]
def sC(c,t):   # scroll
    bg(c,t,cx=540); k=T(4); u=t-k; e=T(5)-k; g=cl((u-.55)/1.35); left=8-int(g*7+.01); head(c,'THE OTHER 8',f'{left} LEFT' if left>1 else '1 LEFT',col=GL2)
    for i in range(16): x,y=pos(i); tile(c,x,y,1,'sleep' if i<8 else 'work',.35*(1-cl(u/1.2))+.0)
    px,py=770,980; phone(c,px,py,back(cl(u/.3)),t)
    fig(c,370,FL,armR=((26,-2),(62,-34)),look=1,t=t)
    for i in range(8):
        x,y=pos(16+i); v=cl((u-.45-i*.19)/.45)
        if i<7:
            if v<1: w=v*v; tile(c,lp(x,px,w),lp(y,py,w)-120*math.sin(math.pi*v),1-.75*w,'gold',1,rot=260*w)
        else: v=ss(1.95,2.45,u); tile(c,lp(x,435,v),lp(y,FL-235,v)-60*math.sin(math.pi*v),1+.25*v)
def sD(c,t):   # one hour -> 365
    bg(c,t,wide=1.05); k,k2=T(5),T(6); u=cl((t-k2)/2.2); n=int(1+364*u**1.5)
    if t<k2: head(c,'EVERY DAY','1 HOUR',col=GL2)
    else: head(c,'IN ONE YEAR',f'{n} HOURS',col=GRN if n==365 else GL2,sc=1+.08*max(0,1-abs(t-k2-2.25)/.12))
    X=lp(540,300,ss(k2-.15,k2+.3,t)); fig(c,X,FL,armR=HOLD,t=t); tile(c,X+66,FL-215+4*math.sin(t*4),1.25)
    m=int(n) if t>k2 else 0; cols=15
    for i in range(m):
        q,r=i%cols,i//cols; x=465+q*28; y=FL-18-r*27; ag=(n-i); c.drawRect(skia.Rect(x-11,y-11,x+11,y+11),F(0xFF5A3E18)); c.drawRect(skia.Rect(x-11,y-11,x+11,y+11),S(GL2 if n<365 and i>m-16 else GLD,2.4))
def sE(c,t):   # 9 weeks
    bg(c,t,wide=1.05); k=T(7); u=t-k; head(c,'365 HOURS  ÷  40-HOUR WEEK','9 WORK WEEKS',col=GRN,sc=back(cl(u/.25))+.001)
    fig(c,300,FL,armR=((28,-30),(60,-80)),t=t)
    for i in range(9):
        b=cl((u-.1-i*.12)/.2)
        if b>0:
            x=540+(i%3)*140; y=FL-60-(i//3)*140-(1-b)*60; r=rbox(x-60,y-55,x+60,y+55,10); c.drawPath(r,gs(GRN,7,10,.5*b)); c.drawPath(r,F(al(0xFF0B2A1A,b))); c.drawPath(r,S(al(GRN,b),3.5)); c.drawLine(x-60,y-25,x+60,y-25,S(al(GRN,b),3)); txt(c,'WEEK',x,y-34,17,GRN,TM,a=b,sp=3); txt(c,str(i+1),x,y+36,54,WH,TX,a=b)
STX=[290,415,540,665,790]; STH=[70,150,235,325,430]
def stair(c,a,lit):
    for i,(x,h) in enumerate(zip(STX,STH)):
        r=skia.Rect(x-61,FL-h,x+61,FL); g=i==4; c.drawRect(r,F(al(0xFF33260F if g else 0xFF0B0D16,a))); c.drawRect(r,S(al(GLD if i<=lit or g else 0xFF454B66,a),3)); txt(c,str(i+1),x,FL-24,34,GLD if i<=lit else 0xFF454B66,TX,a=a)
        if i==lit: c.drawLine(x-61,FL-h,x+61,FL-h,gs(GLD,8,9,.9))
def onstep(t,ts):  # hop between steps
    x,y=160,FL
    for (a,i) in ts:
        nx,ny=STX[i],FL-STH[i]; v=cl((t-a)/.32)
        if v>0: x,y=lp(x,nx,v),lp(y,ny,v)-95*math.sin(math.pi*v)
    return x,y
def sF(c,t):
    bg(c,t,wide=1.15); a1,a2,a3=T(8),T(9),T(10); hops=[(a1+.1,0),(a2+.1,1),(a3-.35,2),(a3-.02,3),(a3+.32,4)]
    lit=max([i for a,i in hops if t>a+.28] or [-1]); stair(c,ss(a1-.2,a1+.15,t),lit); x,y=onstep(t,hops)
    if t<a2: head(c,'YEAR 1','LEARN',col=GL2)
    elif t<a3: head(c,'YEAR 2','GET PAID',col=GRN)
    else: head(c,'YEAR 5','“LUCKY”',col=GL2)
    if t>a3+.55:                               # crowd below calls it luck
        for j,X in enumerate((120,215)): fig(c,X,FL,armR=((24,-34),(62,-78)),dark=True,a=cl((t-a3-.55)/.25),s=.9,t=t)
        for X in(925,1010): fig(c,X,FL,armL=((-24,-34),(-50,-86)),dark=True,a=cl((t-a3-.65)/.25),s=.9,t=t)
        b=back(cl((t-a3-.95)/.2))
        if b>0: c.save(); c.translate(180,FL-275); c.scale(b,b); r=rbox(-105,-38,105,34,18); c.drawPath(r,F(0xFF161A28)); c.drawPath(r,S(0xFF5A6180,3)); txt(c,'just luck...',0,10,34,0xFFB4BACF,TX); c.restore()
    top=t>a3+.62
    if a1+.45<t<a2+.1:                         # book
        v=back(cl((t-a1-.45)/.25)); c.save(); c.translate(x+112,y-150); c.scale(v,v); 
        for sg in(-1,1): q=P([(0,-26),(sg*52,-40),(sg*52,28),(0,42)],True); c.drawPath(q,gs(GLD,6,9,.6)); c.drawPath(q,F(0xFF2A2010)); c.drawPath(q,S(GLD,4)); [c.drawLine(sg*12,-12+z*16,sg*42,-20+z*16,S(GL2,3)) for z in range(3)]
        c.restore()
    if a2+.4<t<a3-.2:
        cash(c,x-125,FL,min(6,(t-a2-.4)*7)); 
        for i in range(7):
            v=((t-a2)*.9+i/7)%1; c.save(); c.translate(lp(x+230,x+40,v),lp(y-420,y-100,v)); c.rotate(40*math.sin(t*4+i)); c.drawRect(skia.Rect(-22,-11,22,11),F(al(0xFF17814A,1-abs(v-.5)))); c.drawRect(skia.Rect(-22,-11,22,11),S(al(GRN,1-abs(v-.5)),2)); c.restore()
    l,r=UP(t) if top else (None,HOLD if t<a2 else ((26,-6),(66,-40))); fig(c,x,y,l,r,sub=False,t=t)
    if top:
        v=back(cl((t-a3-.65)/.25)); c.save(); c.translate(x,y-262); c.scale(v,v); q=P([(-36,18),(-42,-20),(-18,0),(0,-32),(18,0),(42,-20),(36,18)],True); c.drawPath(q,gp(GLD,16,.8)); c.drawPath(q,F(GLD)); c.drawPath(q,S(GL2,2)); c.restore()
def sG(c,t):
    k,k2=T(13),T(14); bg(c,t,wide=lp(1,.7,ss(k,k+.6,t)),power=lp(.55,1.25,ss(k2-.1,k2+.2,t)))
    if t<k2: head(c,'IT WAS NEVER','LUCK'); w=230; v=ss(k+.55,k+.85,t); c.drawLine(540-w*.55,452,540-w*.55+w*1.1*v,452,S(GLD,9)) if v>0 else None
    else: head(c,'1 HOUR  ×  365 DAYS  ×  5 YEARS',f'{int(1825*ss(k2,k2+.8,t)):,} HOURS',col=GRN)
    fig(c,540,FL,armR=HOLD,t=t); a=cl((t-k2)/.2); x,y=606,FL-222+4*math.sin(t*4); c.drawCircle(x,y,150,skia.Paint(Shader=skia.GradientShader.MakeRadial((x,y),150,[al(GLD,.5*(.4+.6*a)),0]))); tile(c,x,y,1.25+.35*back(a) if a>0 else 1.25)
def sH(c,t):
    k=T(15); u=t-k; op=ss(.0,.7,u); w=ss(1.0,1.9,u); wh=ss(1.7,2.45,u); bg(c,t)
    X0,X1,Y0=440,640,560; c.drawRect(skia.Rect(X0,Y0,X1,FL),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,Y0),(0,FL)],[0xFFE9D9B4,0xFF9A7840]))); c.drawRect(skia.Rect(X0,Y0,X1,FL),gs(GLD,14,22,.4+.5*op))
    dx=lp(X1,X0+56,op); c.drawPath(P([(X0,Y0),(dx,Y0+26*op),(dx,FL-14*op),(X0,FL)],True),F(0xFF15171F)); c.drawPath(P([(X0,Y0),(dx,Y0+26*op),(dx,FL-14*op),(X0,FL)],True),S(GLD,3.5)); c.drawRect(skia.Rect(X0,Y0,X1,FL),S(GL2,3.5))
    x=lp(290,545,w); s=lp(1,.86,w); fig(c,x,FL-6*w,armR=PT if w<.8 else None,s=s,t=t,look=.4,a=1-cl((u-1.75)/.35))
    if wh>0: c.drawCircle(545,900,1500*wh**2,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((545,900),1500*wh**2+1,[al(GL2,.6*wh),al(GLD,.45*wh),0],[0,.35,1])))
    head(c,'YOUR HOUR','STARTS TONIGHT',col=mix(GL2,WH,wh))

def sN(c,t):   # the nights nobody saw
    k,k2=T(11),T(12); bg(c,t,wide=.8,power=lp(.45,1.0,ss(k2,k2+.6,t))); u=(t-k)/(T(13)-k); moonp(c,lp(230,850,u),730-130*math.sin(math.pi*u),36)
    head(c,'WHAT NOBODY SAW',f'NIGHT {int(lp(1,412,cl((t-k)/(k2-k-.1))))}' if t<k2 else 'STILL HERE',col=WH if t<k2 else GL2)
    x0,y0=640,820
    for i in range(35):
        q,r=i%7,i//7; x,y=x0+q*46-60,y0+r*46; b=rbox(x-19,y-19,x+19,y+19,6); on=(t-k2-.05)*26>i; c.drawPath(b,S(GLD if on else 0xFF343A55,2.5))
        if on: c.drawPath(P([(x-9,y),(x-2,y+8),(x+10,y-9)]),S(GL2,4))
    up=ss(k2,k2+.5,t); fig(c,330,FL,armL=((-10,-20),(14,-52)) if t<k2 else None,armR=((10,-20),(-14,-52)) if t<k2 else HOLD,look=-.6*(1-up),t=t)
    if t>k2: tile(c,396,FL-222+4*math.sin(t*4),1.25)
SEQ=[(0,sA),(T(2)-.12,sB),(T(4)-.12,sC),(T(5)-.1,sD),(T(7)-.1,sE),(T(8)-.18,sF),(T(11)-.2,sN),(T(13)-.2,sG),(T(15)-.25,sH)]
draw,SC=film(SEQ)
