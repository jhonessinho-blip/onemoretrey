from sc4 import *
PINK=0xFFFF5A7A
def heart(c,x,y,s,col=PINK,br=0,a=1):
    for sg in (-1,1):
        c.save(); c.translate(x+sg*br*16*s,y+br*6*s); c.rotate(sg*br*14); c.scale(s,s)
        q=skia.Path(); q.moveTo(0,-14); q.cubicTo(sg*10,-36,sg*44,-26,sg*38,4); q.cubicTo(sg*32,24,sg*12,32,0,44)
        for z in ((10,30),(-8,16),(8,2)): q.lineTo(z[0]*(1 if br else 0),z[1])
        q.close(); c.drawPath(q,F(al(col,a))); 
        if br or 1: c.drawPath(q,S(al(INK,a),6))
        c.restore()
    if not br: c.save(); c.translate(x,y); c.scale(s,s); c.drawLine(0,-10,0,38,S(al(col,a),9)); c.restore()
def chat(c,x,y,k,lines,s=1):
    """lines: (text, mine)"""
    if k<.02:return
    c.save(); c.translate(x,y); c.scale(k*s,k*s); h=70+len(lines)*78; fo(c,rr(-215,-h/2,215,h/2,26),0xFF23253F,9); fo(c,rr(-197,-h/2+18,197,h/2-18,14),0xFFE9ECFA,4)
    f=skia.Font(TF,38)
    for i,(tx,me) in enumerate(lines):
        w=f.measureText(tx)+44; yy=-h/2+34+i*78; x0=185-w if me else -185; c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0,yy,x0+w,yy+60),22,22),F(0xFF4E8BE0 if me else 0xFFC3C8E6)); c.drawString(tx,x0+22,yy+44,f,F(WHT if me else INK))
    c.restore()
def guitar(c,x,y,a,s=1):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s)
    fo(c,P([(-9,-30),(9,-30),(8,-190),(-8,-190)],True),0xFF7A4A2C,7); fo(c,rr(-17,-228,17,-186,6),0xFF5A3420,6)
    q=skia.Path(); q.moveTo(0,-44); q.cubicTo(44,-52,48,-4,34,4); q.cubicTo(80,20,62,92,0,92); q.cubicTo(-62,92,-80,20,-34,4); q.cubicTo(-48,-4,-44,-52,0,-44); q.close(); fo(c,q,0xFFE8A04A,8); c.drawCircle(0,20,18,F(0xFF5A3420)); c.drawCircle(0,20,18,S(INK,5)); c.drawLine(0,58,0,-186,S(0xFFF6F0DC,4)); fo(c,rr(-18,54,18,66,3),0xFF5A3420,4); c.restore()
def note8(c,x,y,s,col,a=1,rt=0):
    c.save(); c.translate(x,y); c.rotate(rt); c.scale(s,s)
    for w,cc in((13,al(INK,a)),(0,al(col,a))):
        for X in(-14,18):
            c.drawOval(skia.Rect(X-13,10,X+9,28),F(cc) if not w else S(cc,w)); c.drawLine(X+7,18,X+7,-28,S(cc,6+w))
        c.drawLine(-7,-26,25,-28,S(cc,11+w))
    c.restore()
def notes(c,t,x,y,h,rate=3,t0=0,spread=80,bad=False,n=9):
    for i in range(n):
        a=(t-t0)-i/rate; per=n/rate; 
        if a<0: continue
        a%=per; k=a/per; xx=x+spread*math.sin(i*2.1+k*4); note8(c,xx,y-h*k,1.2*back(a/.2),0xFF9AA0C8 if bad else [ORG,GOLD,TEAL,PINK][i%4],1-cl((k-.8)/.2),18*math.sin(t*5+i)+(40*math.sin(t*22+i) if bad else 0))
PLAY=pose(hfx=74,hfy=74,hbx=104,hby=6,lean=4,head=8)
def strum(c,x,y,t,sp=16,face=1,sit=False,**k):
    p={**PLAY,'hfx':52+6*math.sin(t*sp),'hfy':92+16*math.sin(t*sp)}
    if sit: p.update(hx=-10,hy=-118,fx=92,bx=66)
    h=(x+face*(p['hx']+44),y+p['hy']-32)
    trey(c,x,y,{**p,'nof':1},face=face,t=t,**k); guitar(c,h[0],h[1],62*face,.82)
    u=rot((0,-122),p['lean']); sx,sy=x+face*(p['hx']+u[0]-4),y+p['hy']+u[1]+16; hx,hy=h[0]+face*(4+5*math.sin(t*sp)),h[1]-8+17*math.sin(t*sp)
    limb(c,(sx,sy),(sx-face*18,sy+66),(hx,hy),TEAL,30); c.drawCircle(hx,hy,19,F(WHT)); c.drawCircle(hx,hy,19,S(INK,7))
def dog(c,x,y,t,howl=False,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); col=0xFFC98A4A
    c.drawLine(52,-62,86,-96+10*math.sin(t*14),S(INK,24)); c.drawLine(52,-62,86,-96+10*math.sin(t*14),S(col,12))
    for a in(-34,-14,26,46): c.drawLine(a,-40,a,-6,S(INK,24)); c.drawLine(a,-40,a,-6,S(col,12))
    fo(c,rr(-52,-86,62,-34,26),col); c.save(); c.translate(-54,-92); c.rotate(48 if howl else 0); fo(c,rr(-46,-32,30,26,24),col); fo(c,rr(-72,-10,-34,18,11),0xFFF0D0A0,6); c.drawCircle(-70,-6,8,F(INK)); (c.drawLine(-26,-12,-12,-12,S(INK,6)) if howl else c.drawCircle(-20,-10,6,F(INK))); q=rr(6,-40,30,14,11); fo(c,q,0xFF8C5A34,6); c.restore(); c.restore()
def curt(c,gy): pass
def z0(c,t):
    def rm(gy,k):
        def f():
            room(c,gy,t,lp(.5,.5 if k else .12,ss(2.2,3.0,t)),'dusk',capon=True,clock='7:30'); y=gy+(8 if not k else 60)
            if t<2.2: p=kf(t,[(0,pose(hfx=80,hfy=-10,head=8)),(1.0,pose(hfx=80,hfy=-10,head=8)),(1.5,SLUMP)]); e='open' if t<.7 else 'wide' if t<1.4 else 'sad'
            elif k: p=kf(t,[(2.2,SLUMP),(2.6,pose(hfx=60,hfy=60,head=14,lean=8)),(4,pose(hfx=60,hfy=60,head=14,lean=8))]); e='closed'
            else: p=pose(hfx=82,hfy=-4+7*math.sin(t*26),hbx=74,hby=10+7*math.cos(t*26),head=14,lean=10); e='wide'
            trey(c,390,y,p,eye=e,t=1,tears=(t>1.5)); 
            h=hand(390,y,p)
            if t<1.3 or(not k and t>2.2): phone(c,h[0]+6,h[1]-12,12)
            if t>.65 and t<2.2: heart(c,548,gy-400,1.0*back((t-.65)/.2),br=ss(1.1,1.35,t))
        return f
    frame(c,lambda:cold(c,rm(TG,0),ss(2.2,3,t)*.7),rm(BG,1),'DAY 1',t+.12)
    for y in(TG-330,BY+BG-300): chat(c,800,y,back((t-.3)/.2)*(1-cl((t-2.05)/.15)) if t>.3 else 0,[("WE'RE DONE.",0)],.9)
    if t<2.15: LBL(c,'SAME GUY.',1,WHT,t+.1,104); LBL(c,'SAME BREAKUP.',0,WHT,t-.5,100)
    else:
        LBL(c,'"TEXT HER."',1,0xFFA8B8F0,t-2.35,104); LBL(c,'"LET HER GO."',0,GOLD,t-2.75,100)
        chat(c,800,TG-330,back((t-2.5)/.2) if t>2.5 else 0,[('PLEASE??',1)][:1]+([('HELLO???',1)] if t>3.1 else []),.9)
def z1(c,t):
    def top():
        c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xFF6470A8,skia.BlendMode.kModulate))); room(c,TG,t,0,'night',0,capon=False,clock='3:12'); inbed(c,TG,t,'wide',bags=1); c.restore(); glow(c,870,TG-230,330,0xFF8FD4FF,.55)
        L=[('I MISS YOU',1),('U UP?',1),('I MISS YOU!!',1),('SEEN 3:12',0)]; n=1+int(t/.75); chat(c,400,TG-430+(n>3)*10,1,L[:min(n,4)][-3:],.95)
    def bot():
        g=BG; room(c,g,t,.35,'night',capon=True,clock='3:12'); fo(c,rr(150,g-30,360,g+70,8),0xFFA8683A); op=ss(1.2,1.6,t)-ss(2.5,2.75,t); fo(c,rr(172,g-14+26*op,338,g+30+26*op,5),0xFF8C5A34); c.drawCircle(255,g+8+26*op,7,F(GOLD))
        if t<2.4:
            p=kf(t,[(0,SIT),(1.0,SIT),(1.4,{**SIT,'hfx':112,'hfy':40}),(2.4,{**SIT,'hfx':120,'hfy':70})]); trey(c,470,g+84,p,face=-1,eye='sad' if t<1.9 else 'closed',t=t,tears=1,tint=0xFFD8DCF8,blink=False); h=hand(470,g+84,p,-1); v=ss(1.9,2.3,t); phone(c,lp(h[0],262,v),lp(h[1]-10,g+8,v),-20,1-.3*v)
        else: trey(c,470,g+84,kf(t,[(2.4,SIT),(2.9,{**SIT,'head':0,'lean':-4})]),face=-1,eye='closed',t=t,tears=1,tint=0xFFD8DCF8)
        for i in range(5): c.save(); c.translate(600+i*62,g+70+(i%2)*26); c.rotate(i*50); fo(c,P([(-20,-12),(8,-20),(22,2),(6,18),(-16,12)],True),WHT,5); c.restore()
    frame(c,top,bot,'NIGHT 1',t); LBL(c,'14 TEXTS',1,0xFFA8B8F0,t-.3,84); LBL(c,'CRIES TOO',0,GOLD,t-.3,84)
def z2(c,t):
    def top():
        def f(): room(c,TG,t,0,'day',1,capon=False,clock='1:40'); inbed(c,TG,t,'open',bags=1); mess(c,TG,4)
        cold(c,f)
        k=back((t-.5)/.22) if t>.5 else 0
        if k>.01:
            c.save(); c.translate(410,TG-360); c.scale(k,k); fo(c,rr(-190,-180,190,180,26),0xFF23253F,9); c.drawRect(skia.Rect(-172,-162,172,162),F(0xFFE9ECFA)); c.drawCircle(0,-70,62,F(0xFFE884B4)); c.drawCircle(0,-70,62,S(INK,6)); heart(c,0,-78,.9); text(c,'HER PROFILE',0,38,54,INK,ow=0); text(c,f'VISITS: {int(lp(31,47,cl((t-.6)/2.6)))}',0,118,66,0xFFE0463C,ow=0); c.restore()
    def bot():
        g=BG; c.drawRect(skia.Rect(0,-20,W,g+20),F(0xFFF0C27A)); [c.drawRect(skia.Rect(i*90,-20,i*90+4,g+20),F(0xFFE0AE62)) for i in range(13)]; [c.drawRect(skia.Rect(0,i*90,W,i*90+4),F(0xFFE0AE62)) for i in range(8)]; c.drawRect(skia.Rect(0,g+20,W,1100),F(0xFF9A5B4A)); c.drawLine(0,g+20,W,g+20,S(INK,8))
        fo(c,rr(560,g-430,1040,g-300,8),0xFF2F8C8A); c.drawLine(800,g-430,800,g-300,S(INK,6)); fo(c,rr(470,g-170,1060,g+70,8),0xFF2F8C8A); fo(c,rr(450,g-190,1080,g-160,6),0xFFF6F0DC); fo(c,rr(540,g-130,760,g+50,8),0xFF4A4F78); c.drawCircle(650,g-108,8,F(ORG))
        bad=t>1.7; fo(c,rr(560,g-220,740,g-192,10),0xFF2B2D48); c.drawLine(560,g-206,470,g-216,S(INK,20)); c.drawLine(560,g-206,470,g-216,S(0xFF4A4F78,9))
        if not bad: c.drawOval(skia.Rect(600,g-238,700,g-214),F(WHT)); c.drawOval(skia.Rect(600,g-238,700,g-214),S(INK,5)); c.drawCircle(650,g-230,13,F(GOLD))
        elif t<3.0: c.save(); c.translate(650,g-214); c.rotate(180); flame(c,190,260*ss(1.7,1.9,t),t); c.restore(); glow(c,650,g-300,420,0xFFFF8A2A,.6)
        else: c.drawOval(skia.Rect(596,g-242,704,g-212),F(0xFF2A2A38))
        if t<1.7: p=pose(hfx=112,hfy=66+8*math.sin(t*14),hbx=-10,hby=110,lean=8,head=10); e='open'; s_=0
        elif t<3.0: p=pose(hfx=60,hfy=-95,hbx=-80,hby=-80,lean=-14,hy=-150); e='wide'; s_=0
        else: p=pose(hfx=112,hfy=-10,hbx=90,hby=10,lean=6); e='happy'; s_=1
        trey(c,360,g+80,p,eye=e,soot=s_,t=1)
        if t>3.0: burger_=0; h=hand(360,g+80,p); c.drawOval(skia.Rect(h[0]-40,h[1]-22,h[0]+66,h[1]+8),F(WHT)); c.drawOval(skia.Rect(h[0]-40,h[1]-22,h[0]+66,h[1]+8),S(INK,6)); c.drawCircle(h[0]+13,h[1]-18,18,F(0xFF2A2A38))
        for i in range(8):
            if t>2: k=(t*.6+i/8)%1; c.drawCircle(650+60*math.sin(i*3+k*3),g-250-k*330,20+50*k,F(al(0xFF55576E,.45*(1-k))))
    frame(c,top,bot,'WEEK 2',t); LBL(c,'CHECKS HER PAGE',1,0xFFA8B8F0,t-.2,76); LBL(c,'LEARNS TO COOK',0,GOLD,t-.3,80); bubble(c,'STILL EATING IT.',740,1300,back((t-3.1)/.2) if t>3.1 else 0,56,-150)
def z3(c,t):
    def top():
        def f():
            room(c,TG,t,0,'day',2,capon=False,clock='4:20'); trey(c,690,TG+6,{**SITB,'hfy':20+6*math.sin(t*8)},face=-1,eye='open',bg=1,t=1,bags=1,hat=False); h=hand(690,TG+6,SITB,-1); phone(c,h[0]-6,h[1]-14,-14); mess(c,TG,8)
        cold(c,f); bubble(c,'KNOCK KNOCK! YOU OK?',330,430,back((t-.6)/.2) if t>.6 else 0,50,-170); bubble(c,'BUSY.',800,470,back((t-1.7)/.2) if t>1.7 else 0,56,-20)
    def bot():
        g=BG; park(c,t,0,g+20,'day'); H=1.9
        def ball(x,y): c.save(); c.translate(x,y); c.rotate(t*500); c.drawCircle(0,0,34,F(ORG)); c.drawCircle(0,0,34,S(INK,7)); c.drawLine(-34,0,34,0,S(INK,5)); c.drawLine(0,-34,0,34,S(INK,5)); c.restore()
        person(c,3,170,g+100,CHEER if t>H+.1 else pose(hfx=112,hfy=-20) if .5<t%1.0<.8 else STAND,eye='happy',t=t); person(c,1,900,g+100,CHEER if t>H+.1 else STAND,face=-1,eye='happy',t=t+1); person(c,5,760,g+76,STAND if t<H else CHEER,face=-1,eye='happy',t=t)
        p=STAND if t<H else kf(t,[(H,STAND),(H+.12,pose(lean=-34,head=-20,hfx=70,hfy=-60,hbx=-70,hby=-50,hy=-140)),(H+.5,pose(lean=-34,head=-20,hfx=70,hfy=-60,hbx=-70,hby=-50,hy=-140)),(H+.9,CHEER)])
        trey(c,500,g+106,p,face=-1,eye='open' if t<H-.4 else 'wide' if t<H else 'closed' if t<H+.7 else 'happy',t=1)
        if t<1.0: v=t; ball(lp(230,840,v),g-150-190*math.sin(math.pi*v))
        elif t<H: v=(t-1.0)/(H-1.0); ball(lp(840,560,v),lp(g-150,g-250,v)-240*math.sin(math.pi*v))
        else: v=t-H; ball(540+260*v,min(g+70,g-280-300*v+900*v*v)); 
        if H<t<H+.3: [c.drawLine(545+math.cos(j*.785)*(50+300*(t-H)),g-260+math.sin(j*.785)*(50+300*(t-H)),545+math.cos(j*.785)*(90+300*(t-H)),g-260+math.sin(j*.785)*(90+300*(t-H)),S(GOLD,10)) for j in range(8)]
        if t>H+.7: bubble(c,'HAHAHA!',760,g-370,back((t-H-.7)/.2),58,60)
    frame(c,top,bot,'MONTH 2',t); LBL(c,'GHOSTS FRIENDS',1,0xFFA8B8F0,t-.2,78); LBL(c,'CALLS FRIENDS',0,GOLD,t-.3,80)
def z4(c,t):
    def top():
        def f(): room(c,TG,t,0,'dusk',3,capon=False,clock='6:10'); trey(c,700,TG+6,{**SITB,'head':22},face=-1,eye='open' if t<1 else 'wide' if t<2.2 else 'sad',hat=False,bg=1,t=t,bags=1,tears=t>2.2); h=hand(700,TG+6,SITB,-1); phone(c,h[0]-6,h[1]-14,-14); mess(c,TG,10)
        cold(c,f); k=back((t-.7)/.25) if t>.7 else 0
        if k>.01:
            c.save(); c.translate(270,560); c.rotate(-5); c.scale(k,k); fo(c,rr(-165,-200,165,200,28),0xFF23253F,10); s=skia.Rect(-147,-176,147,176); c.clipRect(s); c.drawRect(s,F(0xFFFFC27A)); c.translate(0,190); c.scale(.62,.62); person(c,4,-80,0,STAND,eye='happy',bg=1,t=1); person(c,6,100,0,STAND,face=-1,eye='happy',bg=1,t=1); heart(c,10,-460,1.5); c.restore()
    def bot():
        g=BG; room(c,g,t,.8,'dusk',tidy=1.8,capon=True,clock='6:10'); strum(c,430,g+90,t,20,eye='mad'); notes(c,t,560,g-90,330,4,0,120,True); dog(c,880,g+90,t,True,1.15)
        for i in range(3): k=(t*1.3+i/3)%1; c.drawArc(skia.Rect(760-60*k-20,g-190-60*k,800+20*k,g-110+20*k),180,90,False,S(al(INK,1-k),7))
        bubble(c,'STOP IT!!',170,g-350,back((t-1.6)/.2) if t>1.6 else 0,58,-60); bubble(c,'AWOOOO!',850,g-200,back((t-.9)/.2) if t>.9 else 0,54,-30)
    frame(c,top,bot,'MONTH 5',t); LBL(c,'SEES THE PHOTO',1,0xFFA8B8F0,t-.2,78); LBL(c,'NEW HOBBY (BAD)',0,GOLD,t-.3,78)
def z5(c,t):
    def top():
        def f(): room(c,TG,t,0,'night',4,capon=False,clock='9:00'); inbed(c,TG,t,'open',bags=1); mess(c,TG,11)
        cold(c,f); L='HEY...' if (t%1.6)<.9 else ''; s='HEY...'; u=t%1.8; n=int(min(6,u/.12)) if u<1.0 else int(max(0,6-(u-1.0)/.1)); chat(c,400,TG-400,1,[(s[:n]+'|',1)],1.0)
    def bot():
        g=BG; c.drawRect(skia.Rect(0,-20,W,1100),F(0xFF3A1838)); [c.drawRect(skia.Rect(i*120,-20,i*120+60,g),F(0xFF7A2440)) for i in range(9)]; fo(c,P([(-10,g-10),(1090,g-10),(1090,g+110),(-10,g+110)],True),0xFFA8683A)
        c.drawPath(P([(540,-60),(760,g+60),(320,g+60)],True),F(al(0xFFFFF0B0,.32))); c.drawOval(skia.Rect(310,g+30,770,g+90),F(al(0xFFFFF0B0,.45)))
        c.drawLine(640,g+60,640,g-190,S(INK,15)); c.drawLine(640,g-190,610,g-212,S(INK,15)); c.drawCircle(604,g-218,18,F(0xFF4A4F78)); c.drawCircle(604,g-218,18,S(INK,6))
        strum(c,500,g+60,t,13,eye='closed' if t<1.2 else 'happy',buff=.2); notes(c,t,560,g-120,360,3,0,230)
        dog(c,850,g+66,t,False,1.0)
        for j in range(8): x=70+j*136; y=g+430-26*abs(math.sin(t*8+j)); person(c,(j*3+1)%7,x,y,CHEER if (j+int(t*2))%2 or t>3 else pose(hfx=60,hfy=-60),face=1 if j<4 else -1,eye='happy',bg=1,t=t+j)
        if t>3.0: c.save(); c.translate(0,-320); confetti(c,(t-3.0)*1.5+1.0,5,70); c.restore()
    frame(c,top,bot,'MONTH 8',t); LBL(c,'STILL TYPING',1,0xFFA8B8F0,t-.2,84); LBL(c,'1ST SHOW',0,GOLD,t-.3,84)
def z6(c,t):
    def top():
        def f(): room(c,TG,t,0,'dusk',4,capon=False,clock='7:30'); trey(c,700,TG+6,SAD,face=-1,eye='sad',hat=False,bg=1,t=1,bags=1); mess(c,TG,11)
        cold(c,f); chat(c,330,TG-330,back((t-.3)/.2) if t>.3 else 0,[('PLEASE??',1),('SEEN 1 YEAR AGO',0)],.95)
    def bot():
        g=BG; park(c,t,0,g+20,'dusk'); 
        fo(c,P([(120,g+120),(960,g+120),(1040,g+200),(40,g+200)],True),0xFFE0564A,7)
        for i,x,f in((3,170,1),(1,320,1),(4,800,-1),(5,950,-1)): person(c,i,x,g+140,{**SIT,'hfx':80,'hfy':-60+30*math.sin(t*9+i),'head':0,'lean':4},face=f,eye='happy',bg=1,t=t+i)
        strum(c,540,g+130,t,13,eye='happy'); notes(c,t,600,g-60,380,3,0,200); dog(c,690,g+190,t,False,.8)
    frame(c,top,bot,'1 YEAR',t); LBL(c,'HAPPY AGAIN',0,GOLD,t-.2,84)
def z7(c,t):
    C=3.4; warm=cl((t-C)/1.0); wv=1-(1-warm)**2
    def base(): 
        room(c,TG,t,0,'dusk',4,capon=False,clock='7:31'); mess(c,TG,11)
    def top():
        cold(c,base)
        if warm>0:
            q=skia.Path().addCircle(500,TG+60,1500*wv); c.save(); c.clipPath(q,skia.ClipOp.kIntersect,True); room(c,TG,t,1,'dawn',0,0,capon=t>4.5,clock='7:32'); mess(c,TG,int(lp(11,0,ss(4.6,5.4,t)))); c.restore()
        if t<1.6: trey(c,700,TG+6,{**SAD,'head':24 if t<1.0 else 8},face=-1,eye='sad' if t<1.0 else 'wide',hat=False,bg=1,t=1,bags=1)
        elif t<C: 
            p=pose(hx=-10,hy=-118,lean=12,head=16,fx=92,bx=66,hfx=78,hfy=10); trey(c,700,TG+6,p,face=-1,eye='open' if t<2.7 else 'closed',hat=False,bg=1,t=1,bags=1); h=hand(700,TG+6,p,-1); phone(c,h[0]-6,h[1]-14,-14)
        elif t<4.5: v=cl((t-C)/.8); trey(c,lp(690,500,v),TG+8,walk(v*9) if v<1 else STAND,face=-1,eye='open',hat=False,t=1)
        elif t<5.1: trey(c,500,TG+8,kf(t,[(4.5,PUTON),(4.8,PUTON),(5.1,CHEER)]),eye='open' if t<4.8 else 'happy',t=1)
        else: a=math.sin((t-5.1)*7.85); trey(c,500+14*a,TG+8-26*abs(a),pose(hfx=100,hfy=-90+50*a,hbx=-66,hby=-60-50*a,lean=8*a,head=-6*a),eye='happy',t=1,face=1 if int((t-5.1)/1.6)%2==0 else -1)
        if t>4.8: trey_=0
    def bot():
        g=BG; room(c,g,t,1,'dusk' if t<C else 'dawn',tidy=4.6,capon=True,clock='7:31'); strum(c,430,g+90-(16*abs(math.sin(t*7.85)) if t>C else 0),t,13,eye='closed' if t<C else 'happy'); dog(c,860,g+96,t,False,1.05)
    frame(c,top,bot,None,9)
    # notes cross the ceiling
    for i in range(16):
        a=t-.2-i*.3
        if a>0:
            per=3.2; k=a/per
            if k<1: xx=540+(150+20*(i%3))*math.sin(i*1.9+k*3); note8(c,xx,lp(BY+BG-120,330,k),1.45*back(a/.2),[ORG,GOLD,TEAL,PINK][i%4],1-cl((k-.82)/.18),18*math.sin(t*4+i))
    if 1.9<t<C+.35:
        k=back((t-1.9)/.22)*(1-cl((t-C-.1)/.2)); c.save(); c.translate(330,TG-330); c.scale(max(k,.001),max(k,.001)); fo(c,rr(-215,-120,215,120,26),WHT,9); text(c,'DELETE CHAT?',0,-28,70,INK,ow=0); on=t>2.9; fo(c,rr(-185,10,-12,88,18),0xFFE0463C if not on else 0xFF9A2A24,6); text(c,'YES',-98,72,58,WHT,ow=0); fo(c,rr(12,10,185,88,18),0xFFC3C8E6,6); text(c,'NO',98,72,58,INK,ow=0)
        v=cl((t-2.4)/.45); px,py=lp(180,-80,v),lp(190,78,v)+(8 if on and t<3.05 else 0); c.drawCircle(px,py,19,F(WHT)); c.drawCircle(px,py,19,S(INK,7)); c.restore()
    if t>C: heart(c,330,TG-330-260*cl((t-C)/.9),1.8*back((t-C)/.2),br=0,a=1-cl((t-C-.5)/.4)) if t<C+.95 else None
    if C<t<C+.5: a=1-(t-C)/.5; [c.drawLine(330+math.cos(j*.52)*(60+420*(t-C)),520+math.sin(j*.52)*(60+420*(t-C)),330+math.cos(j*.52)*(120+420*(t-C)),520+math.sin(j*.52)*(120+420*(t-C)),S(al(GOLD,a),12)) for j in range(12)]
    if t>5.0: confetti(c,(t-5.0)*1.2+.9,9,55)
    if 4.6<t<6.2: text(c,'LET IT HURT.',540,340,180,ow=44,sc=max(.01,back((t-4.6)/.22)),rot=-2)
    if t>=6.2: s=max(.01,back((t-6.2)/.25))*(1+.012*math.sin(t*4)); text(c,[('THEN LET ',WHT),('IT GO.',ORG)],540,345,172,ow=46,sc=s,rot=-2)
SC=[(z0,4),(z1,4),(z2,4),(z3,4),(z4,4),(z5,5),(z6,3),(z7,9)]
