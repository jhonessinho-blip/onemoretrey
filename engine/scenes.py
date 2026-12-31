from lib import *
def s1(c,t):
    z=1+.05*ss(0,2,t)+.3*ss(2.4,3.2,t); x=lp(560,440,ss(2.4,3.2,t)); y=lp(1000,1150,ss(2.4,3.2,t))
    tn=world(c,'dusk',x,y,z,0,t,0,moonp=None)
    # rocket
    h=0;a=0;rx=780
    if t>.7:
        u=t-1.0
        h=95*math.sin(cl(u/.8)*math.pi/2) if u<.8 else 95*(1-cl((u-.8)/.3)**2)
        h=max(0,h); a=0 if u<.45 else 88*cl((u-.45)/.7)**2
        rx=780+60*cl((u-.45)/.7)
    fl=cl((t-.7)/.15)*(1-ss(1.6,1.8,t))
    smoke(c,780,G-20,.7,1.7,t,r=34,spread=150,n=16)
    rocket(c,rx+(3*math.sin(t*90) if .6<t<1 else 0),G-30-h-(18 if a>60 else 0),0,a,fl,t,tint=tn)
    smoke(c,870,G-20,2.08,2.2,t,seed=5,r=30,spread=110,n=8,life=.9)
    p=kf(t,[(0,REMOTE),(1.0,REMOTE),(1.3,CHEER),(1.9,CHEER),(2.3,STAND),(2.7,SLUMP),(3.15,SLUMP),(3.45,FIST)])
    e='open' if t<1.05 else 'happy' if t<1.8 else 'wide' if t<2.4 else 'sad' if t<3.2 else 'mad'
    trey(c,440,G-(24*abs(math.sin((t-1.1)*11)) if 1.2<t<1.85 else 0),p,eye=e,tint=tn,t=t,hold='remote' if t<1.1 else None)
    c.restore(); vig(c); title(c,1,t+.12); hud(c,'1 M' if t>1.4 else '0 M',t+.1)
def path2(u):
    # u in 0..1 -> x,y
    pts=[(780,G-30),(780,1000),(800,760),(640,590),(440,700),(540,900),(700,780),(560,570),(270,720),(120,1000),(70,G-20)]
    f=u*(len(pts)-1); i=min(int(f),len(pts)-2); k=f-i; g=lambda j:pts[max(0,min(len(pts)-1,j))]
    r=[]
    for d in(0,1):
        a,b,cc,e=[g(i+j)[d] for j in(-1,0,1,2)]; r.append(.5*(2*b+(cc-a)*k+(2*a-5*b+4*cc-e)*k*k+(3*b-a-3*cc+e)*k**3))
    return r
def s2(c,t):
    B=2.35; sh=shake(t,26*(1-cl((t-B)/.6)) if t>B else 0)
    k=ss(2.55,3.0,t); tn=world(c,'eve',lp(540,420,k)+sh[0],lp(960,1150,k)+sh[1],1+.42*k,0,t+3,11)
    u=cl((t-.55)/(B-.55))
    uu=u**1.15
    if u<1:
        for i in range(26,0,-1):
            v=uu-i*.014
            if v>0:
                q=path2(v); c.drawCircle(q[0],q[1],8+i*1.1,F(al(0xFFE6E8F6,.55*(1-i/27))))
        a=path2(uu); b=path2(min(1,uu+.01)); an=math.degrees(math.atan2(b[0]-a[0],-(b[1]-a[1]))) if 0<u<.99 else 0
        rocket(c,a[0],a[1],1,an,1 if t>.5 else 0,t,tint=tn)
    smoke(c,780,G-20,.45,.9,t,r=46,spread=200,n=16)
    p=kf(t,[(0,REMOTE),(.55,REMOTE),(.8,CHEER),(1.3,CHEER),(1.6,STAND),(1.95,STAND),(2.15,DUCK),(2.6,DUCK),(2.9,STAND)])
    e='open' if t<.7 else 'happy' if t<1.4 else 'wide' if t<2.1 else 'closed' if t<2.95 else 'open'
    face=-1 if 1.9<t<3.0 else 1
    # hat blown
    hat=t<B or t>3.35
    trey(c,470,G,p,face=face,eye=e,tint=tn,t=t+.9 if t>3.0 else 1,hat=hat,soot=1 if t>B+.12 else 0,hold='remote' if t<.6 else None)
    if not hat:
        v=t-B; hh=1240*math.sin(math.pi*cl(v/1.0))*.36; c.save(); c.translate(470+6,G-352-hh); c.rotate(720*cl(v/1.0)); cap(c); c.restore()
    boom(c,110,G-60,t-B,.95,7)
    if t>3.0: smoke(c,540,G-330,3.0,3.15,t,r=17,spread=70,n=5,life=.7,seed=8)
    c.restore(); vig(c); title(c,12,t); alt=int(14*math.sin(min(1,u*1.9)*math.pi/2)) if u<.6 else int(14*(1-cl((u-.6)/.4)))
    hud(c,f'{alt} M',t-.1)
def s3(c,t):
    B=1.15; sh=shake(t,40*(1-cl((t-B)/.7)) if t>B else 3*cl((t-.5)/.5)); k=ss(1.9,2.4,t)
    tn=world(c,'night',lp(560,420,k)+sh[0],lp(960,1160,k)+sh[1],1+.4*k,0,t+8,46)
    if t<B: rocket(c,780+3*math.sin(t*90)*cl((t-.4)/.4),G-26,2,0,.16*cl((t-.5)/.3),t,tint=tn)
    smoke(c,780,G-20,.45,1.1,t,r=44,spread=190,n=14)
    f=cl((t-B)/.4); 
    FLY=pose(hx=-20,hy=-120,lean=-50,head=-20,fx=90,fy=-60,bx=60,by=-30,hfx=60,hfy=-90,hbx=-20,hby=-110)
    p=kf(t,[(0,REMOTE),(B,REMOTE),(B+.12,FLY),(B+.4,SIT),(3,SIT)])
    if t>B+.4: p={**p,'head':8,'lean':0}
    x=lp(450,340,1-(1-f)**2); trey(c,x,G-130*math.sin(math.pi*f),p,eye='open' if t<.9 else 'wide' if t<2.35 else 'closed',tint=tn,t=1,soot=1 if t>B+.1 else 0,hold='remote' if t<B else None)
    boom(c,780,G-170,t-B,1.5,12)
    # nose cone bonk
    v=t-2.0
    if v>0:
        T=.36
        if v<T: y=lp(300,G-255,(v/T)**2); xx=x+30; an=180*(1-v/T)
        else:
            q=v-T; xx=x+30+190*q; y=min(G-10,G-255-300*q+1500*q*q); an=q*300 if y<G-12 else 100
        c.save(); c.translate(xx,y); c.rotate(an); n=skia.Path(); n.moveTo(-40,0); n.cubicTo(-34,-50,-12,-76,0,-84); n.cubicTo(12,-76,34,-50,40,0); n.close(); fo(c,n,0xFFE0564A); c.restore()
        if T<v<T+.3:
            for j in range(5): an=-2.6+j*.52; r0=60+300*(v-T); c.drawLine(x+30+math.cos(an)*r0,G-250+math.sin(an)*r0,x+30+math.cos(an)*(r0+34),G-250+math.sin(an)*(r0+34),S(0xFFFFE08A,9))
    c.restore(); vig(c)
    if B<=t<B+.12: c.drawRect(skia.Rect(0,0,W,H),F(al(0xFFFFFFFF,.8*(1-(t-B)/.12))))
    title(c,47,t); hud(c,'0 M',t-.1,0xFFFF6A5A if t>B else WHT)
def wreck(c,tn,t,sm=1):
    c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(tn,skia.BlendMode.kModulate)))
    for x,y,a,q,col in((720,G-34,-24,(-46,-60,46,50),0xFFA2A9C9),(830,G-30,35,(-40,-40,50,46),0xFFB4BCD6),(900,G-14,80,(-20,-40,20,30),0xFF4E7BD0),(655,G-10,-70,(-18,-34,18,30),0xFF4E7BD0)):
        c.save(); c.translate(x,y); c.rotate(a); fo(c,P([(q[0],q[1]+16),(q[0]+30,q[1]),(q[2],q[1]+20),(q[2]-6,q[3]),(q[0]+8,q[3]-8)],True),col); c.restore()
    c.save(); c.translate(775,G-70); c.rotate(-38); n=skia.Path(); n.moveTo(-42,0); n.cubicTo(-34,-50,-12,-76,0,-84); n.cubicTo(12,-76,34,-50,42,0); n.close(); fo(c,n,0xFFE0564A); c.restore(); c.restore()
    for i in range(7):
        k=((t*.35+i/7)%1); c.drawCircle(780+30*math.sin(k*5+i),G-90-k*420,24+50*k,F(al(0xFF6A7090,.4*(1-k)*sm)))
def rain(c,t,a):
    if a<=0:return
    R=random.Random(1)
    for i in range(170):
        x=R.uniform(-100,1300); v=R.uniform(1900,2700); y=(R.uniform(0,2200)+t*v)%2200-150; L=R.uniform(40,80); c.drawLine(x-(y*.12),y,x-(y*.12)-L*.12,y+L,S(al(0xFFB4CCFF,.35*a),R.uniform(2,4)))
def s4(c,t):
    # storm -> clears at 5
    cr=ss(4.7,5.7,t); k1=ss(0,1.2,t); 
    z=1.12+.33*k1-.33*ss(3.0,3.9,t)+.22*ss(6.0,7.0,t); x=lp(560,500,k1)-60*ss(3,3.9,t)+70*ss(6,7,t); y=lp(1000,1180,k1)-130*ss(3,3.9,t)+100*ss(6,7,t)
    tn=world(c,'storm',x,y,z,0,t+12,99,'night',cr,moonp=(700,620,105,cr) if cr>0 else None,shedlit=False)
    wreck(c,tn,t,1-.6*cr)
    capx=560
    onground=2.75<t<6.62
    if cr>0:
        a=cr*(1-ss(7.1,7.8,t)*.5); q=P([(660,560),(790,560),(capx+190,G+20),(capx-150,G+20)],True)
        c.drawPath(q,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,600),(0,G+20)],[al(0xFFE6ECFF,.05*a),al(0xFFE6ECFF,.36*a)]),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,18)))
        c.drawOval(skia.Rect(capx-160,G-6,capx+190,G+40),F(al(0xFFE6ECFF,.3*a)))
    if onground:
        v=cl((t-2.75)/.3); c.save(); c.translate(capx,lp(G-90,G+4,v*v)); cap(c); c.restore()
        if cr>.5:
            for i in range(6):
                k=(t*.6+i/6)%1; c.drawCircle(capx-90+i*42,G-20-k*190,5,F(al(0xFFFFF2C0,(1-k)*cr)))
    # Trey
    hold=None;hat=True;tears=0;face=1;px=440
    if t<3.0:
        p=kf(t,[(0,SLUMP),(.35,SLUMP),(.95,SIT),(1.3,SIT),(1.6,TAKE),(2.0,SITCAP),(2.55,SITCAP),(2.75,{**SITCAP,'hfx':100,'hfy':60}),(3.0,SIT)]); hat=t<1.62; hold='cap' if 1.62<=t<2.75 else None; e='sad' if t<1.0 or 1.7<t<2.7 else 'closed'; tears=t>.9
    elif t<3.45: p=kf(t,[(3.0,SIT),(3.4,SLUMP)]); hat=False; e='sad'; face=1 if t<3.3 else -1
    elif t<5.0:
        v=t-3.45; px=440-v*235; p=walk(v*7.5); p={**p,'lean':14,'head':20}; hat=False; e='sad'; face=-1
        p['hfx']*=.4;p['hbx']*=.4
    elif t<5.95:
        px=440-1.55*235; hat=False; p=kf(t,[(5.0,SLUMP),(5.3,STAND)]); face=-1 if t<5.45 else 1; e='sad' if t<5.45 else 'wide'
    elif t<6.45:
        v=(t-5.95)/.5; px=lp(440-1.55*235,capx-95,v); p=walk(v*11,1); hat=False; e='wide'
    else:
        px=capx-95; p=kf(t,[(6.45,REACH),(6.62,REACH),(6.95,PUTON),(7.15,PUTON),(7.45,FIST)]); hat=t>6.95; hold='cap' if 6.62<t<=6.95 else None; e='open' if t<6.95 else 'closed' if t<7.12 else 'mad'
        if hat: glow(c,px,G-260,360*(1+.3*(1-cl((t-6.95)/.3))),0xFFFF9A3A,.55*(1-cl((t-6.95)/.8)))
    trey(c,px,G,p,face=face,eye=e,hat=hat,hold=hold,tears=tears,tint=tn,t=t,blink=False)
    c.restore(); rain(c,t,1-ss(4.5,5.2,t)); vig(c,.65*(1-cr)+.45*cr)
    if 2.3<t<2.42 : c.drawRect(skia.Rect(0,0,W,H),F(al(0xFFD5E2FF,.35*(1-(t-2.3)/.12))))
    o=1-ss(2.6,2.9,t)
    if o>0:
        c.saveLayerAlpha(None,int(255*o)); title(c,99,t,0xFFFF6A5A); hud(c,'0 M',t-.1,0xFFFF6A5A); c.restore()
def s5(c,t):
    # timelapse build; 6 hammer hits, one each .5s
    d=(t*1.0)%3; seq=['night','dawn','eve','night','dawn']; f=t/3*3.6; i=int(f); k=ss(.3,.9,f-i)
    a=(f%1.8)/1.8*math.pi; mp=(540-560*math.cos(a),1150-640*math.sin(a),95)
    hit=(t%.5); sh=shake(t,9*(1-cl(hit/.12)) if hit<.12 else 0)
    z=1.32-.32*ss(0,3,t)
    tn=world(c,seq[i],lp(650,560,ss(0,3,t))+sh[0],lp(1130,960,ss(0,3,t))+sh[1],z,0,t*30,99,seq[min(i+1,4)],k,moonp=mp)
    b=.18+.82*min(1,(int(t/.5)+back(hit/.2))/5.6); 
    for sg in(-1,1):
        X=780+sg*165; c.drawLine(X,G-20,X,G-20-660*min(1,b+.1),S(INK,20)); c.drawLine(X,G-20,X,G-20-660*min(1,b+.1),S(0xFFA8683A,9))
    for yy in range(1,6):
        if yy/5<b+.1: c.drawLine(615,G-20-yy*125,945,G-20-yy*125,S(INK,16)); c.drawLine(615,G-20-yy*125,945,G-20-yy*125,S(0xFFA8683A,7))
    rocket(c,780,G-34,3,build=min(1,b),tint=tn)
    w=cl(hit/.09) if hit<.09 else 1-ss(.12,.4,hit)
    p=pose(lean=lp(-6,16,w),hfx=lp(10,98,w),hfy=lp(-110,24,w),hbx=80,hby=60,fx=48,bx=-36,hy=-156); p['ham']=lp(-40,70,w)
    trey(c,500,G,p,eye='mad',tint=tn,hold='hammer',t=1)
    if hit<.25:
        R=random.Random(int(t/.5)); x0,y0=672,G-200
        glow(c,x0,y0,170,0xFFFFC23D,.9*(1-hit/.25))
        for j in range(12): an=R.uniform(2,5.2); v=R.uniform(300,900); xx=x0+math.cos(an)*v*hit; yy=y0+math.sin(an)*v*hit+900*hit*hit; c.drawLine(xx,yy,xx-math.cos(an)*24,yy-math.sin(an)*24,S(0xFFFFE08A,6))
    c.restore(); vig(c)
    text(c,'ONE MORE TRY',540,340,150,ow=40,sc=max(.01,back((t-.5)/.25)) if t>.5 else .01)
L0=2.0
def alt(t): 
    u=max(0,t-L0); return 90*u*u+260*u**4.2   # px
def s6(c,t):
    u=max(0,t-L0); h=alt(t); sp=ss(2.7,4.0,t); sd=ss(3.2,4.6,t)
    sk=[mix(a,b,sd) for a,b in zip(SKY['dawn'],(0xFF060822,0xFF0B1038,0xFF1A2468))]
    sh=shake(t,lp(4,12,cl(u/1))*(1-.5*ss(4.5,5.5,t)) if t>1.6 else 0)
    ry=G-34-h; off=max(0,h-120)  # camera rises
    camy=960-off
    if off<2600:
        tn=world(c,'dawn',lp(640,780,ss(1.6,2.6,t))+sh[0],camy+sh[1],1.0,0,t,99,moonp=None)
        # crowdless pad smoke
        smoke(c,780,G-10,1.7,3.6,t,r=130,spread=560,n=50,life=1.9,seed=11)
        c.restore()
    if sd>0:
        c.save(); c.saveLayerAlpha(None,int(255*sd)); vgrad(c,sk,0,H); stars(c,1,t=t,h=2000,n=200); 
        mk=ss(4.2,6.0,t); moon(c,540+120*(1-mk),lp(-300,560,mk),lp(120,560,mk**2)); c.restore(); c.restore()
    # clouds/lines streaming
    if t>2.4:
        R=random.Random(6)
        for i in range(16):
            cy=G-900-i*430-R.uniform(0,300); yy=cy+off*.9; q=1-sd
            if -300<yy<2200 and q>0: cloud(c,R.uniform(0,1080),yy,R.uniform(1.1,1.9),0xFFFFF1E6,.85*q)
        for i in range(26):
            v=R.uniform(2600,4200); yy=(R.uniform(0,2300)+t*v)%2300-200; c.drawLine(R.uniform(0,1080),yy,0+0,0,F(0)); X=R.uniform(0,1080); c.drawLine(X,yy,X,yy+170,S(al(0xFFFFFFFF,.35*sp),4))
    # rocket in screen space
    sx=780-lp(640,780,ss(1.6,2.6,t))+540-sh[0]; sy=ry+off-sh[1]*.4
    s=lp(1,.62,ss(4.3,6,t)); c.save(); c.translate(sx,sy); c.scale(s,s); c.translate(-sx,-sy)
    if u>.5:
        for i in range(12):
            k=(t*2.4+i/12)%1; c.drawCircle(sx+30*math.sin(i*9+k*4),sy+420+k*700,30+70*k,F(al(0xFFF6E6DE,.5*(1-k)*(1-.7*sd))))
    rocket(c,sx+(4*math.sin(t*95) if t>1.6 else 0),sy,3,0,cl((t-1.65)/.35)*min(1,.12+h/420),t,rider='mad' if t<L0+.2 else 'wide' if t<3.7 else 'happy')
    c.restore()
    # record lines broken
    for rt,lab in((2.25,'BEST: 1 M'),(2.62,'BEST: 14 M')):
        v=t-rt
        if 0<v<.6:
            yy=760+v*900; a=1-cl((v-.35)/.25)
            for j in range(14): c.drawLine(j*84,yy,j*84+48,yy,S(al(0xFFFFFFFF,a),9))
            text(c,lab,40,yy-24,66,ow=20,align=0,a=a)
    vig(c,.4)
    if t<L0:
        title(c,100,t); n=int((t-.5)/.5) if t>=.5 else -1
        if 0<=n<3:
            v=(t-.5)%.5; text(c,str(3-n),300,900,340,ORG,ow=50,sc=max(.01,back(v/.2)),a=1-cl((v-.38)/.12))
    else:
        c.saveLayerAlpha(None,int(255*(1-ss(2.3,2.6,t)))); title(c,100,9); c.restore()
        m=u/3.7; km=384400*m**6; 
        lab=f'{int(1000*km)} M' if km<1 else f'{int(km):,} KM'
        text(c,lab,540,330,lp(130,170,ss(3,4.5,t)),ow=40,a=ss(2.45,2.6,t),col=mix(WHT,0xFFFFC23D,ss(4,5.5,t)))
    if L0<=t<L0+.15: c.drawRect(skia.Rect(0,0,W,H),F(al(0xFFFFE6B0,.7*(1-(t-L0)/.15))))
    if t>5.7: c.drawRect(skia.Rect(0,0,W,H),F(al(0xFFFFFFFF,cl((t-5.7)/.27))))
def s7(c,t):
    k=ss(0,5.5,t); z=1.18-.14*ss(0,3,t)
    c.save(); cam(c,540,1000,z,0,.3); vgrad(c,(0xFF05071E,0xFF0C1242,0xFF27307A),0,1500); stars(c,1,t=t,n=230)
    ex,ey,er=770,790,170; glow(c,ex,ey,480,0xFF5AB4FF,.5); e=skia.Path().addCircle(ex,ey,er); c.drawPath(e,F(0xFF2F8FE8)); c.save(); c.clipPath(e,skia.ClipOp.kIntersect,True)
    for dx,dy,w,h in((-120,-60,150,90),(-30,10,90,130),(80,-90,140,80),(90,60,110,60)):
        xx=dx+t*7; c.drawOval(skia.Rect(ex+xx-w/2,ey+dy-h/2,ex+xx+w/2,ey+dy+h/2),F(0xFF43C586))
    for dx,dy,w in((-60,-100,160),(40,30,190),(-90,100,140)): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(ex+dx-w/2+t*12,ey+dy,ex+dx+w/2+t*12,ey+dy+20),10,10),F(al(0xFFFFFFFF,.8)))
    sd=skia.Path().addCircle(ex,ey,er+40); sd.addCircle(ex-40,ey-30,er+8); sd.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(sd,F(al(0xFF081040,.5))); c.restore(); c.restore()
    c.save(); cam(c,540,1000,z)
    q=skia.Path(); q.moveTo(-300,1470); q.quadTo(540,1330,1400,1470); q.lineTo(1400,2400); q.lineTo(-300,2400); q.close(); fo(c,q,0xFFB9BDD6,9)
    q2=skia.Path(); q2.moveTo(-300,1590); q2.quadTo(540,1470,1400,1600); q2.lineTo(1400,2400); q2.lineTo(-300,2400); q2.close(); c.drawPath(q2,F(0xFF9BA0C0))
    for x,y,w in((130,1530,150),(860,1500,120),(560,1640,210),(980,1680,170),(260,1730,130)):
        c.drawOval(skia.Rect(x-w/2,y-w*.16,x+w/2,y+w*.16),F(0xFF777DA2)); c.drawOval(skia.Rect(x-w/2+6,y-w*.08,x+w/2-6,y+w*.17),F(0xFF8A90B4))
    rocket(c,230,1408,3)
    pl=.95  # flag plant
    hop=lambda a,b:90*math.sin(math.pi*cl((t-a)/(b-a)))
    fy=1404; x=lp(400,560,ss(.05,.75,t)); y=1402-hop(.05,.75)-(70*abs(math.sin((t-2.2)*2.6)) if t>2.2 else 0)
    drop=0 if t>=pl else -90*(1-cl((t-.75)/.2)**2)
    HOLD=pose(hfx=92,hfy=-50,hbx=70,hby=-20,lean=4); PLANT=pose(hfx=96,hfy=30,hbx=88,hby=50,lean=16,hy=-148,fx=44,bx=-36)
    p=kf(t,[(0,HOLD),(.75,HOLD),(pl,PLANT),(1.5,PLANT),(1.9,CHEER)])
    gx=x+100 if t<.75 else 660; gy=(y if t<.75 else 1402)+drop+(0 if t<.75 else 14)
    c.drawLine(gx,gy,gx,gy-430,S(INK,20)); c.drawLine(gx,gy,gx,gy-430,S(0xFFE8EAF8,9))
    top=[];bot=[]
    for i in range(13):
        w=i/12; wv=14*math.sin(w*5-t*5)*w; top.append((gx+6+w*230,gy-425+wv)); bot.append((gx+6+w*230,gy-275+wv))
    fo(c,P(top+bot[::-1],True),ORG,8); arrow(c,gx+122,gy-350+14*math.sin(2.5-t*5)*.5,5,WHT)
    smoke(c,660,1412,pl,pl+.1,t,r=26,spread=120,n=9,life=1.1,seed=4,col=0xFFD5D8EA)
    trey(c,x,y,p,eye='mad' if t<1.0 else 'open' if t<1.7 else 'happy',t=t,bg=1)
    c.restore(); vig(c,.45)
    if 1.0<t<2.75:
        o=1-cl((t-2.6)/.15); text(c,'99 FAILS.',540,330,150,ow=42,sc=max(.01,back((t-1.0)/.22)),a=o)
        if t>1.75: text(c,'1 WIN.',540,510,150,ORG,ow=42,sc=max(.01,back((t-1.75)/.22)),a=o)
    if t>2.8:
        s=max(.01,back((t-2.8)/.25))*(1+.015*math.sin(t*4)); text(c,"DON'T",540,340,230,ow=50,sc=s,rot=-2); text(c,"GIVE UP",540,570,230,ORG,ow=50,sc=s,rot=-2)
    if t<.35: c.drawRect(skia.Rect(0,0,W,H),F(al(0xFFFFFFFF,1-t/.35)))
SC=[(s1,4),(s2,4),(s3,3),(s4,8),(s5,3),(s6,6),(s7,6)]
