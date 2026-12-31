from sc2 import *
from scenes import *
TG=850; BY=990; BG=640   # top floor; bottom panel offset; bottom floor (local)
def hand(x,y,p,face=1):
    u=rot((0,-122),p['lean']); return x+face*(p['hx']+u[0]+p['hfx']),y+p['hy']+u[1]+p['hfy']
def fw(c,x,y,t,seed=1,s=1):
    R=random.Random(seed)
    for i in range(7):
        t0=i*.42; a=(t-t0)%2.9
        fx,fy=x+R.uniform(-90,90)*s,y+R.uniform(-80,60)*s; col=R.choice([ORG,TEAL,GOLD,0xFFFF5A7A,0xFF9FE0FF])
        if 0<a<1:
            r=80*s*(1-(1-a)**3)
            for j in range(12):
                an=j*.5236; c.drawLine(fx+math.cos(an)*r*.6,fy+math.sin(an)*r*.6+a*a*22,fx+math.cos(an)*r,fy+math.sin(an)*r+a*a*22,S(al(col,1-a),6*s))
def phone(c,x,y,a=0,s=1):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); fo(c,rr(-16,-32,16,26,6),0xFF23253F,6); c.drawRect(skia.Rect(-10,-25,10,17),F(0xFFA8E4FF)); c.restore()
def books(c,x,y,n,w=130):
    cs=[ORG,TEAL,0xFF8B6BE0,GOLD,0xFFE0564A,0xFF4E8BE0]
    for i in range(n):
        o=(i*37%23)-11; fo(c,rr(x-w/2+o,y-33*(i+1),x+w/2+o,y-33*i,6),cs[i%6],6); c.drawLine(x-w/2+o+16,y-33*i-16,x-w/2+o+42,y-33*i-16,S(WHT,5))
def room(c,gy,t,warm,win='dawn',mess=0,tidy=0,clock='6:00',capon=False,ring=False):
    wl=mix(0xFF3A4270,0xFFE8A87C,warm); c.drawRect(skia.Rect(-60,-400,1140,gy),F(wl))
    st=mix(wl,WHT,.07)
    for i in range(0,12,2): c.drawRect(skia.Rect(i*100,-400,i*100+100,gy),F(st))
    c.drawRect(skia.Rect(-60,gy-26,1140,gy),F(mix(wl,INK,.3))); c.drawRect(skia.Rect(-60,gy,1140,gy+900),F(mix(0xFF4A3A54,0xFFA8683A,warm))); c.drawLine(-60,gy,1140,gy,S(INK,8))
    for i in range(-3,14): c.drawLine(i*110,gy+4,i*170-320,gy+500,S(mix(0xFF3A2C44,0xFF8C5430,warm),5))
    # window
    w=skia.Rect(80,gy-560,330,gy-290); sk={'dawn':SKY['dawn'],'day':SKY['day'],'night':SKY['night'],'fw':SKY['night'],'dusk':SKY['dusk']}[win]
    c.save(); c.clipRect(w); c.drawRect(w,skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,gy-560),(0,gy-290)],sk)))
    if win in('night','fw'):
        R=random.Random(2); [c.drawCircle(R.uniform(80,330),R.uniform(gy-560,gy-380),2.5,F(WHT)) for _ in range(14)]
    if win=='night': c.drawCircle(275,gy-505,24,F(0xFFF3F1E2))
    if win in('dawn','day'): c.drawCircle(200,gy-(345 if win=='dawn' else 480),32,F(0xFFFFF1B8))
    for a,h in((80,90),(135,60),(185,110),(245,75),(290,100)): c.drawRect(skia.Rect(a,gy-290-h,a+50,gy-290),F(mix(sk[1],INK,.5))); c.drawRect(skia.Rect(a+16,gy-275-h,a+26,gy-262-h),F(0xFFFFE08A))
    if win=='fw': fw(c,205,gy-450,t)
    c.restore(); wp=skia.Path(); wp.addRect(w); c.drawPath(wp,S(INK,24)); c.drawPath(wp,S(0xFFF3EEF6 if warm>.5 else 0xFF8088A8,11)); c.drawLine(205,gy-560,205,gy-290,S(INK,8))
    if warm>.5: c.drawPath(P([(90,gy-290),(320,gy-290),(560,gy+20),(200,gy+20)],True),F(al(0xFFFFF0C0,.16)))
    # hook
    c.drawLine(455,gy-452,455,gy-420,S(INK,12)); c.drawCircle(455,gy-456,10,F(GOLD)); c.drawCircle(455,gy-456,10,S(INK,5))
    if not capon:
        c.save(); c.translate(462,gy-385); c.rotate(12); c.scale(.8,.8); cap(c); c.restore()
        if mess>2: [c.drawLine(420+i*9,gy-450,410+i*18,gy-390,S(al(0xFFD5D8EA,.5),2.5)) for i in range(6)]
    # shelf
    fo(c,rr(620,gy-400,930,gy-382,5),0xFF8C5A34,6)
    if tidy:
        n=min(9,int(tidy*2.4)); cs=[ORG,TEAL,0xFF8B6BE0,GOLD,0xFFE0564A]
        for i in range(n): h=62+(i*31%28); fo(c,rr(634+i*24,gy-402-h,656+i*24,gy-402,3),cs[i%5],5)
        if tidy>3:
            for i in range(2 if tidy>4 else 1): X=880+i*34; c.drawLine(X,gy-382,X,gy-340,S(ORG,9)); c.drawCircle(X,gy-326,17,F(GOLD)); c.drawCircle(X,gy-326,17,S(INK,6))
    else: fo(c,rr(640,gy-452,662,gy-402,3),0xFF6C6A9A,5); c.drawPath(P([(690,gy-404),(730,gy-440),(748,gy-420),(708,gy-404)],True),F(0xFF565B80))
    if mess>=3:
        for r in(50,95,140): c.drawArc(skia.Rect(1080-r,gy-640-r,1080+r,gy-640+r),90,90,False,S(al(WHT,.45),4))
        for a in(100,125,150,172): c.drawLine(1080,gy-640,1080+160*math.cos(math.radians(a)),gy-640+160*math.sin(math.radians(a)),S(al(WHT,.45),4))
    # nightstand
    fo(c,rr(470,gy-104,560,gy,6),0xFF8C5A34); c.drawLine(476,gy-54,554,gy-54,S(INK,5)); c.drawCircle(515,gy-34,5,F(GOLD))
    j=6*math.sin(t*90) if ring else 0
    c.save(); c.translate(515+j,gy-134); fo(c,rr(-46,-28,46,28,9),0xFF23253F); text(c,clock,0,17,42,0xFFFF6A5A if not ring else GOLD,ow=0); c.restore()
    if ring:
        for q in(-1,1):
            for r in(0,1): c.drawArc(skia.Rect(515-70-r*22,gy-204-r*22,515+70+r*22,gy-64+r*22),-35 if q>0 else 145,70,False,S(GOLD,7))
    # bed
    fo(c,rr(580,gy-60,1050,gy-24,8),0xFF6B4528); [c.drawLine(a,gy-24,a,gy,S(INK,20)) for a in(604,1026)]; fo(c,rr(1030,gy-210,1064,gy-10,10),0xFF6B4528); fo(c,rr(580,gy-104,1034,gy-54,18),0xFFE8EAF8 if warm>.5 else 0xFFA2A9C9)
    fo(c,rr(900,gy-142,1026,gy-96,20),WHT if warm>.5 else 0xFFC3C8E6)
    # plant
    c.save(); c.translate(40,gy); fo(c,P([(-28,-62),(28,-62),(20,0),(-20,0)],True),0xFFB4682E)
    if mess>=2: c.drawPath(P([(0,-62),(6,-120),(34,-130),(44,-92)]),S(0xFF7A6A44,9))
    else:
        for a in(-60,-90,-120,-75,-105)[:3+int(tidy>1)*2]: L_=70+22*tidy; an=math.radians(a); c.drawLine(0,-62,math.cos(an)*L_,-62+math.sin(an)*L_,S(INK,20)); c.drawLine(0,-62,math.cos(an)*L_,-62+math.sin(an)*L_,S(0xFF43B56E,11))
    c.restore()
def mess(c,gy,n):
    L_=[('box',420,gy+34),('can',330,gy+30),('sock',250,gy+52),('box',370,gy+8),('can',560,gy+44),('bag',640,gy+40),('can',180,gy+34),('box',760,gy+42),('sock',860,gy+36),('bag',300,gy+16),('can',930,gy+46)]
    for k,x,y in L_[:n]:
        if k=='box': fo(c,P([(x-62,y-16),(x+58,y-24),(x+66,y),(x-54,y+8)],True),0xFFC99A62,6); c.drawCircle(x,y-9,13,F(0xFFE0564A))
        if k=='can': c.save(); c.translate(x,y); c.rotate(78); fo(c,rr(-13,-26,13,22,5),0xFF6BBF59,5); c.restore()
        if k=='sock': fo(c,P([(x-16,y-26),(x+4,y-26),(x+4,y-8),(x+30,y-6),(x+28,y+8),(x-16,y+8)],True),0xFFC3C8E6,5)
        if k=='bag': fo(c,P([(x-26,y-46),(x+22,y-52),(x+28,y+4),(x-22,y+6)],True),GOLD,6); c.drawCircle(x,y-22,9,F(0xFFE0564A))
def inbed(c,gy,t,eye='closed',ph=True,hat=False,bags=0,scroll=True,sc=1):
    c.save(); c.translate(618,gy-122); c.rotate(90)
    p=pose(lean=0,head=6 if ph else 0,hfx=88,hfy=-50+(5*math.sin(t*7) if scroll else 0),hbx=80,hby=-30) if ph else pose(lean=0,hfx=30,hfy=110,hbx=20,hby=110)
    trey(c,0,0,p,face=-1,eye=eye,hat=hat,bg=1,t=t,bags=bags,blink=False); hx,hy=hand(0,0,p,-1)
    if ph: phone(c,hx-10,hy-16,-90+20)
    c.restore()
    q=skia.Path(); q.moveTo(584,gy-60); q.lineTo(584,gy-150); q.cubicTo(600,gy-196,640,gy-186,680,gy-176); q.cubicTo(760,gy-186+4*math.sin(t*2),810,gy-184,846,gy-160); q.lineTo(852,gy-60); q.close(); fo(c,q,0xFF5B6AA8 if not sc>1 else TEAL)
    c.drawPath(P([(620,gy-130),(700,gy-120),(790,gy-128)]),S(al(INK,.35),6))
SITB=pose(hx=-10,hy=-118,lean=14,head=16,fx=92,bx=66,hfx=74,hfy=28,hbx=60,hby=46)
def zzz(c,x,y,t):
    for i in range(3):
        k=(t*.5+i/3)%1; text(c,'Z',x+60*k+16*math.sin(k*6),y-150*k,40+34*k,WHT,ow=14,a=1-k)
def lab(c,s,y,col,t,sz=92):
    k=back(t/.25)
    if k>0.01: 
        c.save(); c.translate(56,y); c.rotate(-2); text(c,s,0,0,sz,col,ow=26,align=0,sc=max(.01,k)); c.restore()
def frame(c,top,bot,date,td,pill=1,crack=0,shy=0):
    c.save(); c.clipRect(skia.Rect(0,0,W,945)); top(); vigp(c,0,945,.5); c.restore()
    c.save(); c.clipRect(skia.Rect(0,975,W,H)); c.translate(0,BY); bot(); vigp(c,0,945,.22); c.restore()
    c.save(); c.translate(0,shy); c.drawRect(skia.Rect(-10,938,1090,986),F(INK)); c.drawRect(skia.Rect(-10,950,1090,974),F(WHT)); c.restore()
    if date and pill>0:
        s=max(.01,back(td/.25)*pill); c.save(); c.translate(540,962); c.scale(s,s); f=skia.Font(TF,120); w=f.measureText(date)/2+54; q=rr(-w,-84,w,84,40); c.drawPath(q,F(ORG)); c.drawPath(q,S(INK,14)); c.drawString(date,-w+54,44,f,S(INK,16)); c.drawString(date,-w+54,44,f,F(WHT)); c.restore()
def vigp(c,y0,h,a): c.drawRect(skia.Rect(0,y0,W,y0+h),skia.Paint(Shader=skia.GradientShader.MakeRadial((540,y0+h/2),820,[0,0,al(0xFF05061A,a)],[0,.5,1])))
def cold(c,f,k=1):
    c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(mix(WHT,0xFF9CA8D4,k),skia.BlendMode.kModulate))); f(); c.restore()
def b0(c,t):
    r=1.0<t<2.35
    def rm(gy,warm,k):
        def f():
            up=k and t>2.2
            room(c,gy,t,warm,'dawn',ring=r and (not up),capon=k and t>3.2)
            if k and t>2.2:
                if t<2.9:
                    p=kf(t,[(2.2,{**SITB,'hy':-118}),(2.9,SITB)]); trey(c,650,gy,p,face=-1,eye='wide' if t<2.6 else 'open',hat=False,bg=1,t=1)
                else:
                    p=kf(t,[(2.9,SITB),(3.1,STAND),(3.25,PUTON),(3.5,FIST)]); trey(c,lp(650,470,ss(2.9,3.15,t)),gy+10,p,face=1,eye='open' if t<3.25 else 'mad',hat=t>3.2,t=1)
            else:
                inbed(c,gy,t,'closed' if t<1.1 else 'wide' if (t<2.2) else 'closed',ph=False)
                if t<1.0 or t>2.6: zzz(c,960,gy-230,t)
                if not k and 2.0<t<2.7:
                    a=math.sin(math.pi*cl((t-2.0)/.6)); limb(c,(850,gy-150),(760,gy-150-60*a),(lp(800,540,a),gy-160-20*a),TEAL,30); c.drawCircle(lp(800,540,a),gy-160-20*a,19,F(WHT)); c.drawCircle(lp(800,540,a),gy-160-20*a,19,S(INK,7))
        return f
    d=ss(2.2,2.9,t)
    frame(c,lambda:cold(c,rm(TG,.0+.55*(1-d),0),d),rm(BG,.55+.45*d,1),'JAN 1',t+.12)
    if t<2.0: lab(c,'SAME GUY.',290,WHT,t+.1,104); lab(c,'SAME ALARM.',1190,WHT,t-.55,104)
    else: lab(c,'"TOMORROW."',290,0xFFA8B8F0,t-2.35,104); lab(c,'"TODAY."',1190,GOLD,t-2.75,104)
def excuse(c,s,t,x=640,y=300,tail=170):
    bubble(c,s,x,y,back((t-.5)/.22) if t>.5 else 0,58,tail)
def pushup(c,x,gy,k,eye,hat=True,buff=0,t=1,tears=0,flat=0):
    a=lp(5,25,k); th=math.radians(a); sh=287; h=sh*math.sin(th)+14
    v=rot((26 if not flat else 90,h),-(90-a)); 
    p=pose(lean=0,head=-24,fx=0,bx=-6,hfx=v[0],hfy=v[1]-16,hbx=v[0]*.96+4,hby=v[1]-16)
    c.save(); c.translate(x,gy-22); c.rotate(90-a); trey(c,0,0,p,eye=eye,hat=hat,bg=1,t=t,buff=buff,blink=False); c.restore()
def sweat(c,x,y,t,n=4):
    for i in range(n):
        k=(t*1.6+i/n)%1; c.drawCircle(x+(-1)**i*(40+60*k),y-40*k+90*k*k,8*(1-k*.4),F(al(0xFF7FD8FF,1-k)))
def b1(c,t):
    def top(): cold(c,lambda:(room(c,TG,t,0,'day',1,clock='11:42'),inbed(c,TG,t,'open'),mess(c,TG,2))); glow(c,860,TG-240,170,0xFF9FE0FF,.35)
    def bot():
        room(c,BG,t,1,'dawn',tidy=0,capon=True,clock='6:05')
        if t<1.9: k=ss(.2,.4,t)-.0; k=1-.9*ss(.4,.95,t)+.0; k=k if t<1.0 else .1+.9*ss(1.0,1.8,t)
        else: k=1-cl((t-2.1)/.14) if t>2.1 else 1
        sh=5*math.sin(t*60) if 1.1<t<2.1 else 0
        pushup(c,120+sh,BG+90,k,'mad' if t<2.1 else 'closed'); 
        if .5<t<2.2: sweat(c,440,BG-60,t)
        if t>2.2: smoke(c,300,BG+100,2.2,2.3,t,r=26,spread=190,n=12,life=.9)
    frame(c,top,bot,'JAN 1',9); excuse(c,"I'LL START TOMORROW",t)
    lab(c,'1 PUSH-UP',1190,GOLD,t-1.85)
def park(c,t,off,gy,mode='dawn'):
    cs=SKY[mode]; c.drawRect(skia.Rect(0,-10,W,gy+20),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,gy)],cs)))
    c.drawCircle(820,250,64,F(0xFFFFF1B8)); glow(c,820,250,300,0xFFFFF0B0,.6)
    for i in range(4): cloud(c,(i*380-off*.08)%1500-200,140+(i%2)*90,.7,mix(cs[1],WHT,.5),.6)
    R=random.Random(5)
    for i in range(16):
        w=R.uniform(80,130); h=R.uniform(90,240); X=(i*110-off*.2)%1760-200; c.drawRect(skia.Rect(X,gy-60-h,X+w,gy),F(mix(cs[1],INK,.35)))
    for i in range(6):
        X=(i*300-off*.6)%1800-250; c.drawLine(X,gy,X,gy-150,S(INK,30)); c.drawLine(X,gy,X,gy-150,S(0xFF8C5A34,17)); L_=[(X-50,gy-190,58,0xFF3DAA70),(X+46,gy-196,60,0xFF3DAA70),(X,gy-250,70,0xFF48BC7E)]; puffs(c,L_)
    c.drawRect(skia.Rect(0,gy-30,W,gy+900),F(0xFF3FA872)); c.drawLine(0,gy-30,W,gy-30,S(INK,7)); c.drawRect(skia.Rect(0,gy+4,W,gy+130),F(0xFFD9A066)); c.drawLine(0,gy+4,W,gy+4,S(INK,6)); c.drawLine(0,gy+130,W,gy+130,S(INK,6))
    for i in range(9): X=(i*170-off)%1530-200; c.drawLine(X,gy+66,X+70,gy+66,S(0xFFF0C890,9))
def granny(c,x,y,t,sp=9):
    p=walk(t*sp); p.update(hfx=70,hfy=50); person(c,6,x,y,p,eye='happy',t=t); hx,hy=hand(x,y,p); c.drawLine(hx,hy,hx+16+10*math.sin(t*sp),y,S(INK,17)); c.drawLine(hx,hy,hx+16+10*math.sin(t*sp),y,S(0xFFA8683A,8))
def b2(c,t):
    def top():
        def f():
            room(c,TG,t,0,'day',1,clock='1:30'); p={**SITB,'hfy':20+6*math.sin(t*8)}; trey(c,690,TG+6,p,face=-1,eye='open',hat=False,bg=1,t=t); h=hand(690,TG+6,p,-1); phone(c,h[0]-6,h[1]-14,-14); mess(c,TG,4)
        cold(c,f)
    def bot():
        park(c,t,t*330,BG+20); granny(c,-120+t*330,BG+60,t)
        p=walk(t*8.5); p.update(lean=20,head=16,hfx=p['hfx']*.6,hfy=100); trey(c,540,BG+110,p,eye='closed' if t<1.7 else 'wide' if t<2.6 else 'mad',t=1); sweat(c,570,BG-250,t,5)
        if .3<t<4: 
            for i in range(3): k=(t*1.3+i/3)%1; c.drawCircle(660+80*k,BG-190-20*k,8+18*k,F(al(WHT,.6*(1-k))))
        bubble(c,'ON YOUR LEFT!',-60+t*330,BG-440,back((t-1.4)/.2)*(1-cl((t-2.9)/.15)) if t>1.4 else 0,50,10)
    frame(c,top,bot,'FEB',t); excuse(c,"I'LL START MONDAY",t,600,330,90); lab(c,'1 SLOW MILE',1130,GOLD,t-.3,84)
def b3(c,t):
    def top():
        c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xFF6470A8,skia.BlendMode.kModulate))); room(c,TG,t,0,'night',2,clock='3:07'); inbed(c,TG,t,'wide',bags=1); mess(c,TG,6); c.restore(); glow(c,870,TG-230,330,0xFF8FD4FF,.6)
    def bot():
        g=BG; room(c,g,t,.62,'night',tidy=1.6,capon=True,clock='9:30'); 
        c.drawRect(skia.Rect(-60,-400,1140,1200),F(al(0xFF1A1848,.35)))
        n=1+int(t*1.7); 
        fo(c,rr(330,g-128,640,g-104,6),0xFF8C5A34); [c.drawLine(a,g-104,a,g+70,S(INK,22)) or c.drawLine(a,g-104,a,g+70,S(0xFF8C5A34,10)) for a in(350,620)]
        books(c,565,g-128,min(n,6),96); 
        p=pose(hx=-10,hy=-112,lean=10,head=18,fx=100,bx=76,hfx=92,hfy=34,hbx=86,hby=46); trey(c,220,g+70,p,eye='open',t=t); fo(c,rr(150,g-30,270,g-12,6),0xFF6B4528); [c.drawLine(a,g-12,a,g+70,S(INK,16)) for a in(166,254)]
        h=hand(220,g+70,p); fl=(t*1.7)%1; c.save(); c.translate(h[0]+22,h[1]-16); c.rotate(-8); fo(c,P([(0,14),(-58,-2),(-58,-52),(0,-36),(58,-52),(58,-2)],True),ORG,7); fo(c,P([(0,4),(-50,-10),(-50,-56),(0,-42),(50,-56),(50,-10)],True),WHT,5); c.drawLine(0,-42,0,4,S(INK,5)); a=math.pi*fl; c.drawPath(P([(0,-42),(50*math.cos(a),-52-26*math.sin(a)),(50*math.cos(a),-10-26*math.sin(a)),(0,4)],True),F(0xFFE4E6F4)); c.restore()
        c.drawLine(480,g-128,480,g-240,S(INK,14)); c.drawLine(480,g-240,430,g-270,S(INK,14)); fo(c,P([(390,g-240),(440,g-300),(478,g-262)],True),TEAL); glow(c,410,g-170,420,0xFFFFD27A,.65)
    frame(c,top,bot,'APR',t); excuse(c,"NEXT MONTH...",t,700,330,150); lab(c,'1 PAGE' if t<1.3 else '1 BOOK' if t<2.5 else '6 BOOKS',1180,GOLD,t-.3 if t<1.3 else t-1.3 if t<2.5 else t-2.5)
def plate(c,x,y,r=74):
    c.drawCircle(x,y,r,F(0xFF2B2D48)); c.drawCircle(x,y,r,S(INK,8)); c.drawCircle(x,y,r*.62,F(ORG)); c.drawCircle(x,y,r*.62,S(INK,6)); c.drawCircle(x,y,r*.2,F(0xFFD5D8EA)); c.drawCircle(x,y,r*.2,S(INK,5))
def b4(c,t):
    def top(): cold(c,lambda:(room(c,TG,t,0,'day',3,clock='2:15'),inbed(c,TG,t,'open',bags=1),mess(c,TG,9)))
    def bot():
        g=BG; c.drawRect(skia.Rect(0,-20,W,g+30),F(0xFF2E7F86)); c.drawRect(skia.Rect(0,g+20,W,1200),F(0xFF3A3D58)); c.drawLine(0,g+20,W,g+20,S(INK,8))
        for i in range(12): c.drawLine(i*140-100,g+20,i*200-420,g+420,S(0xFF32344C,6))
        fo(c,rr(60,g-430,480,g-150,8),0xFF8FD0D8,10); [c.drawLine(120+i*150,g-170,220+i*150,g-410,S(al(WHT,.35),18)) for i in range(2)]
        text(c,'ONE MORE REP',790,g-330,72,WHT,ow=18)
        for y in(-190,-90):
            fo(c,rr(640,g+y,1030,g+y+14,4),0xFF7A80A6,6)
            for i in range(4): X=690+i*96; c.drawLine(X-24,g+y-20,X+24,g+y-20,S(INK,14)); [fo(c,rr(X+q-9,g+y-38,X+q+9,g+y-2,4),[ORG,GOLD,TEAL,0xFFE0564A][i],5) for q in(-24,24)]
        c.drawLine(650,g-240,650,g+20,S(INK,14)); c.drawLine(1022,g-240,1022,g+20,S(INK,14))
        A=pose(hx=-34,hy=-96,lean=48,head=-10,fx=40,bx=-36,hfx=36,hfy=128,hbx=28,hby=128); B=pose(hfx=62,hfy=26,hbx=56,hby=30,lean=-4); Cc=pose(hfx=34,hfy=-133,hbx=24,hby=-133,lean=-2,hy=-164)
        p=kf(t,[(0,A),(.4,A),(.9,B),(1.3,B),(2.3,pose(hfx=60,hfy=-60,hbx=50,hby=-60,lean=-8)),(2.55,pose(hfx=60,hfy=-60,hbx=50,hby=-60,lean=-8)),(2.85,Cc)]); sh=4*math.sin(t*70) if 1.3<t<2.7 else 0
        x=420+sh; y=g+110; e='mad' if t<2.9 else 'happy'; trey(c,x,y,p,eye=e,buff=.55,t=1); h=hand(x,y,p); h=(h[0],min(h[1],y-74)); plate(c,h[0],h[1]); limb(c,h,h,h,WHT,2)
        if 1.2<t<2.9: sweat(c,x+40,y-370,t,5)
        if t>2.85:
            for j in range(8): an=j*.785; r0=110+260*(t-2.85); a_=1-cl((t-2.85)/.5); c.drawLine(h[0]+math.cos(an)*r0,h[1]+math.sin(an)*r0,h[0]+math.cos(an)*(r0+44),h[1]+math.sin(an)*(r0+44),S(al(GOLD,a_),11))
    frame(c,top,bot,'JUL',t); excuse(c,"AFTER SUMMER...",t,700,330,150); lab(c,'1 MORE REP' if t<2.85 else 'STRONGER',1130,GOLD,t-.3 if t<2.85 else t-2.85,84)
def b5(c,t):
    X=2.3
    def fin(c,g,t,x0):
        for q in(x0-150,x0+150): c.drawLine(q,g+90,q,g-420,S(INK,26)); c.drawLine(q,g+90,q,g-420,S(WHT,13))
        fo(c,rr(x0-190,g-500,x0+190,g-390,10),ORG,9); text(c,'FINISH',x0,g-414,84,WHT,ow=14)
    def top():
        def f():
            room(c,TG,t,0,'dusk',3,clock='5:50'); p={**SITB,'head':22}; trey(c,700,TG+6,p,face=-1,eye='open' if t<1 else 'wide' if t<3.2 else 'sad',hat=False,bg=1,t=1,bags=1); h=hand(700,TG+6,p,-1); phone(c,h[0]-6,h[1]-14,-14); mess(c,TG,10)
        cold(c,f)
        k=back((t-2.7)/.25) if t>2.7 else 0
        if k>0.01:
            c.save(); c.translate(270,560); c.rotate(-5); c.scale(k,k); fo(c,rr(-150,-215,150,215,30),0xFF23253F,10); s=skia.Rect(-132,-190,132,190); c.save(); c.clipRect(s); c.drawRect(s,F(0xFFFFC27A)); c.translate(-20,150); c.scale(.62,.62); trey(c,20,0,CHEER,eye='happy',buff=.8,bib='100',bg=1,t=1); c.restore(); pops(c,t+1,60,40,['heart'],4,60,0,150); c.restore()
            for i in range(3): k2=.25*(i+1); c.drawCircle(lp(420,590,k2),lp(640,660,k2),16-3*i,F(WHT)); c.drawCircle(lp(420,590,k2),lp(640,660,k2),16-3*i,S(INK,5))
    def bot():
        g=BG; cr=ss(X-.5,X+.4,t); off=t*760 if t<X else X*760+(1-math.exp(-3*(t-X)))*250
        park(c,t,off,g+20,'day'); xf=1750*(1-0)+640-off
        fx=640+(X*760+120)-off; fin(c,g,t,fx)
        for j in range(8):
            xx=fx-560+j*155
            if -100<xx<1180 and abs(xx-fx)>60 or 1: person(c,[6,1,3,4,2,5,0,1][j],xx,g+26-16*abs(math.sin(t*9+j)),CHEER if (j+int(t*2))%3 else pose(hfx=80,hfy=-60),face=-1 if j>3 else 1,eye='happy',t=t+j,s=.86)
        c.drawLine(fx-700,g+40,fx+800,g+40,S(INK,16)); c.drawLine(fx-700,g+40,fx+800,g+40,S(TEAL,8))
        if t<X: c.drawLine(fx,g-120,fx,g-120,S(INK,1)); c.drawRect(skia.Rect(fx-7,g-160,fx+7,g+130),F(0xFFE0463C))
        if t<X+.15: p=walk(t*15,1)
        else: p=kf(t,[(X+.15,walk((X+.15)*15,1)),(X+.45,CHEER)])
        yy=g+128-(26*abs(math.sin((t-X)*7)) if t>X+.4 else 0); trey(c,540,yy,p,eye='mad' if t<X else 'happy',buff=.8,bib='100',t=1)
        if t<X: [c.drawLine(300-j*40-((t*900+j*90)%160),g-200+j*70,410-j*40-((t*900+j*90)%160),g-200+j*70,S(al(WHT,.7),8)) for j in range(4)]
        if t>X: c.save(); c.translate(0,-350); confetti(c,(t-X)*1.5+1.0,5,80); c.restore()
    frame(c,top,bot,'OCT',t); lab(c,'1ST RACE' if t<X else 'FINISHED!',1120,GOLD,t-.3 if t<X else t-X,84)
def b6(c,t):
    def top():
        def f():
            room(c,TG,t,0,'fw',4,clock='11:59'); p={**SITB,'hfx':40,'hfy':90,'hbx':34,'hby':90,'head':24,'lean':20}; trey(c,700,TG+6,p,face=-1,eye='sad',hat=False,bg=1,t=t,bags=1); mess(c,TG,11)
        cold(c,f); glow(c,205,TG-430,260,[ORG,TEAL,0xFFFF5A7A][int(t*2.4)%3],.3)
    def bot():
        g=BG; room(c,g,t,.85,'fw',tidy=4.6,capon=True,clock='11:59'); glow(c,205,g-430,300,[GOLD,TEAL,0xFFFF5A7A][int(t*2.4)%3],.4)
        for i in range(12): xx=20+i*95; yy=70+34*math.sin(i*1.05+.6)**2; c.drawCircle(xx,yy,12,F([ORG,GOLD,TEAL,0xFFFF5A7A][(i+int(t*4))%4])); c.drawCircle(xx,yy,12,S(INK,5))
        for i,x,f in((3,170,1),(1,300,1),(4,780,-1),(6,920,-1)): person(c,i,x,g+100-20*abs(math.sin(t*8+i)),CHEER,face=f,eye='happy',t=t+i)
        trey(c,520,g+112-26*abs(math.sin(t*8)),CHEER,eye='happy',buff=.9,t=1)
    frame(c,top,bot,'DEC 31',t); excuse(c,"NEXT YEAR...",t,690,330,60)
    lab(c,'1 YEAR LATER',290,0,-1)
def b7(c,t):
    g=BY+BG; PX=268; HX=364; C=3.3
    warm=cl((t-C)/.9); wv=1-(1-warm)**2
    kn=0
    for a in(.75,1.15): kn+=14*math.exp(-14*(t-a))*math.cos(50*(t-a)) if t>a else 0
    # top Trey state
    late=t>4.7
    def topchar():
        if t<1.0: p={**SITB,'hfx':40,'hfy':90,'hbx':34,'hby':90,'head':24,'lean':20}; trey(c,700,TG+6,p,face=-1,eye='sad',hat=False,bg=1,t=1,bags=1)
        elif t<1.7: trey(c,700,TG+6,{**SITB,'head':30,'lean':18},face=-1,eye='wide',hat=False,bg=1,t=1,bags=1)
        elif t<2.4: v=(t-1.7)/.7; trey(c,lp(660,465,v),TG+8,{**walk(v*9),'head':20},face=-1,eye='wide',hat=False,t=1,bags=1)
        elif t<4.0:
            LOOK=pose(lean=16,head=26); RC=pose(hx=-26,hy=-84,lean=44,head=14,fx=40,bx=-46,hfx=52,hfy=lp(100,112,1),hbx=-8,hby=90)
            p=kf(t,[(2.4,LOOK),(2.85,LOOK),(3.25,RC),(3.65,RC),(3.95,STAND)]); trey(c,470,TG+8,p,face=-1,eye='wide' if t<C else 'open',hat=False,t=1,bags=t<C)
        elif t<4.7: p=kf(t,[(4.0,STAND),(4.2,PUTON),(4.4,PUTON),(4.65,CHEER)]); trey(c,470,TG+8,p,face=-1,eye='open' if t<4.35 else 'happy',hat=t>4.2,t=1)
        else:
            q=(t-4.7); k=.1+.9*abs(math.sin(q*2.2+1.0)); pushup(c,120+3*math.sin(t*60),TG+66,k,'mad')
            if t>5: sweat(c,440,TG-110,t)
    def top():
        cold(c,lambda:(room(c,TG,t,0,'fw',4,clock='11:59'),mess(c,TG,11)),1)
        if warm>0:
            q=skia.Path().addCircle(HX,TG,1300*wv); c.save(); c.clipPath(q,skia.ClipOp.kIntersect,True); room(c,TG,t,1,'dawn',0,0.0,clock='6:00',capon=t>3.95,ring=4.7<t<5.3); mess(c,TG,int(lp(11,0,ss(4.0,5.0,t)))); c.restore()
            if warm<1: c.drawCircle(HX,TG,1300*wv,S(al(0xFFFFF0B0,1-warm),30))
        topchar()
        if 3.95<t<4.2:
            v=(t-3.95)/.25; c.save(); c.translate(lp(462,462,v),lp(TG-385,TG-345,v)-60*math.sin(math.pi*v)); c.rotate(360*v); cap(c); c.restore()
    pile=9
    def bchar(cc):
        fy=g+100; topy=fy-33*pile
        if t<1.4: 
            j=0
            for a in(.75,1.15): j+=130*max(0,1-((t-a)/.17)**2)
            p=pose(head=-26) if t<.5 or t>1.3 else pose(hfx=40,hfy=-132,head=-20,hbx=-10,hby=120); trey(c,PX,fy-j,p,eye='open',buff=.9,t=1)
        elif t<2.1: v=(t-1.4)/.55; v=cl(v); trey(c,PX+0*v,lp(fy,topy,v)-150*math.sin(math.pi*v),pose(head=-20,hfx=60,hfy=-60,hbx=-50,hby=-30),eye='mad',buff=.9,t=1)
        elif t<4.6:
            p=kf(t,[(2.05,pose(head=-20)),(2.25,pose(head=-26,lean=0,hbx=-30,hby=112)),(3.75,pose(head=-26,lean=0,hbx=-30,hby=112)),(4.0,CHEER)])
            k=back((t-2.1)/.2)*(1-ss(3.7,3.92,t)) if t>2.1 else 0; q=6*math.sin((t-C)*30)*(1-cl((t-C)/.5)) if t>C else 0
            if k>.02: p={**p,'nof':1}
            trey(c,PX,topy,p,eye='mad' if t<2.5 else 'open' if t<C else 'happy',buff=.9,t=1)
            if k>.02:
                sx,sy=PX+6,topy-268; ex,ey=lp(sx+30,PX+96,k),lp(sy+60,1092,k); hx,hy=lp(sx+40,HX,k),lp(sy+90,818,k)+q
                limb(c,(sx,sy),(ex,ey),(hx,hy),TEAL,40); c.drawCircle(hx,hy-6,23,F(WHT)); c.drawCircle(hx,hy-6,23,S(INK,7))
        else: trey(c,PX,topy-(18*abs(math.sin(t*7))),CHEER,eye='happy',buff=.9,t=1)
    def bot():
        c.save(); room(c,BG,t,lp(.85,1,warm),'fw' if t<4.0 else 'dawn',tidy=4.6,capon=True,clock='11:59' if t<4 else '6:00'); 
        if t>1.4: books(c,PX+4,BG+100+lp(420,0,back((t-1.4)/.35)),pile,170)
        c.restore()
    td=t-4.75
    frame(c,top,bot,'DEC 31' if t<1 else None,9,1-cl((t-.2)/.2),shy=kn)
    if t>2.2:
        hx=HX; c.drawPath(P([(hx-60,930),(hx-34,948),(hx-46,960),(hx-20,992),(hx+22,990),(hx+44,966),(hx+34,950),(hx+62,930)],True),F(INK))
        for i in range(8):
            v=t-2.2
            if v<.8: c.save(); c.translate(hx+(i-3.5)*70*v*3,930-420*v+1500*v*v+i%3*10); c.rotate(400*v*(i-3)); fo(c,P([(-14,-9),(12,-11),(9,11),(-11,8)],True),WHT,5); c.restore()
    c.save(); 
    if t<2.2: c.clipRect(skia.Rect(0,986,W,H))
    bchar(c); c.restore()
    if t>C:
        a=1-cl((t-C)/.5); glow(c,HX,840,520*(1.2-a*.3),0xFFFFE9A8,a)
        for j in range(12): an=j*.5236; r0=60+420*(t-C); c.drawLine(HX+math.cos(an)*r0,830+math.sin(an)*r0,HX+math.cos(an)*(r0+60),830+math.sin(an)*(r0+60),S(al(GOLD,a),12))
    if t>4.7: c.save(); confetti(c,(t-4.7)*1.2+.9,9,60); c.restore()
    if 4.8<t<6.2: text(c,"IT'S NEVER TOO LATE",600,330,112,ow=38,sc=max(.01,back((t-4.8)/.22)),rot=-1.5)
    if t>=6.2: 
        s=max(.01,back((t-6.2)/.25))*(1+.015*math.sin(t*4)); text(c,[('START ',WHT),('TODAY',ORG)],540,350,190,ow=50,sc=s,rot=-2)
SC=[(b0,4),(b1,4),(b2,4),(b3,4),(b4,4),(b5,5),(b6,3),(b7,9)]
