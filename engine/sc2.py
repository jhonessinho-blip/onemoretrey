import lib as L
from lib import *
from scenes import rain
GOLD=0xFFFFC823; GRN=0xFF3FCF7A
PAL=[(0xFFE0564A,0xFFA83A38,0xFF3A3F66),(0xFF8B6BE0,0xFF6448B4,0xFFF0F0FF),(0xFFFFC23D,0xFFD0912A,0xFF7A4A2C),(0xFF4E8BE0,0xFF3464B0,0xFFE0564A),(0xFFE884B4,0xFFB95A8C,0xFF3A3F66),(0xFF6BBF59,0xFF468F3C,0xFF7A4A2C),(0xFF7A80A6,0xFF565B80,0xFF2B2D48)]
HR=[('short',0xFF4A2C22),('long',0xFF2A2030),('bun',0xFFB4682E),('short',0xFFE0B050),('long',0xFF8C3A2A),None,('bun',0xFFD8DAE6)]
def person(c,i,x,y,p,**k):
    o=(L.TEAL,L.TEALD,L.ORG); L.TEAL,L.TEALD,L.ORG=PAL[i%7]
    trey(c,x,y,p,hat=False,hair=HR[i%7],logo=False,**k); L.TEAL,L.TEALD,L.ORG=o
def rr(x0,y0,x1,y1,r): return skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(x0,y0,x1,y1),r,r))
def burger(c,x,y,s,bite=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    fo(c,rr(-34,8,34,26,8),0xFFE8A04A,5); fo(c,rr(-38,-4,38,10,6),0xFF6B3A24,5); fo(c,rr(-40,-12,40,-3,4),0xFF5CC05A,4)
    q=skia.Path(); q.moveTo(-36,-12); q.cubicTo(-36,-50,36,-50,36,-12); q.close(); fo(c,q,0xFFF0AE55,5)
    for a,b in((-14,-28),(2,-33),(16,-25)): c.drawCircle(a,b,2.6,F(0xFFFFF0CC))
    c.restore()
def awning(c,x0,x1,y,h,n,c1=ORG,c2=WHT):
    w=(x1-x0)/n
    for i in range(n):
        q=skia.Path(); a=x0+i*w; q.moveTo(a,y); q.lineTo(a+w,y); q.lineTo(a+w,y+h); q.quadTo(a+w/2,y+h+w*.55,a,y+h); q.close(); fo(c,q,c1 if i%2==0 else c2,6)
    c.drawLine(x0,y,x1,y,S(INK,10))
def money(s): return f'${int(s):,}'
def mhud(c,v,t,col=None,y=460,sz=1):
    k=back(t/.3)
    if k<=.01:return
    s=v if isinstance(v,str) else money(v); col=col or GRN
    c.save(); c.translate(540,y); c.scale(k*sz,k*sz); f=skia.Font(TF,76); w=f.measureText(s)+70
    r=skia.RRect.MakeRectXY(skia.Rect(-w/2,-54,w/2,54),54,54); c.drawRRect(r,F(al(0xFF10122E,.92))); c.drawRRect(r,S(col,6)); c.drawString(s,-w/2+35,28,f,F(col)); c.restore()
def ttl(c,a,b,t,col=ORG,size=190):
    if t<0:return
    s=back(t/.28)*(1+.35*(1-cl(t/.12))); text(c,[(a,WHT),(b,col)],540,340,size,sc=max(.01,s),rot=-1.5,ow=44)
def pops(c,t,x,y,items,rate=3,spread=90,t0=0,h=330):
    n=int(max(0,t-t0)*rate)+1
    for i in range(max(0,n-6),n):
        a=t-t0-i/rate
        if 0<a<1.2:
            R=random.Random(i); xx=x+R.uniform(-spread,spread); yy=y-h*(1-(1-a/1.2)**2); al_=1-cl((a-.8)/.4); it=items[i%len(items)]
            if it=='heart':
                c.save(); c.translate(xx,yy); s=1.5*back(a/.2); c.scale(s,s); q=skia.Path(); q.moveTo(0,16); q.cubicTo(-34,-8,-14,-30,0,-10); q.cubicTo(14,-30,34,-8,0,16); q.close(); c.drawPath(q,S(al(INK,al_),7)); c.drawPath(q,F(al(0xFFFF5A7A,al_))); c.restore()
            else: text(c,it,xx,yy,62,GRN,ow=18,a=al_,sc=max(.01,back(a/.2)))
def bubble(c,s,x,y,k,size=56,tail=40):
    if k<=0.01:return
    c.save(); c.translate(x,y); c.scale(k,k); f=skia.Font(TF,size); w=f.measureText(s)/2+38
    q=rr(-w,-52,w,46,34); c.drawPath(q,S(INK,14)); tr=P([(tail-20,40),(tail+26,40),(tail+30,92)],True); c.drawPath(tr,S(INK,14)); c.drawPath(q,F(WHT)); c.drawPath(tr,F(WHT)); c.drawString(s,-w+38,20,f,F(INK)); c.restore()
def sky(c,mode,m2,k,x,y,z,t,mp=(790,600,85),sun=False):
    a,b=SKY[mode],SKY[m2 or mode]; cs=[mix(p,q,k) for p,q in zip(a,b)]; dk={'night':1,'eve':.6,'dusk':.2,'storm':0,'dawn':0,'day':0}
    c.save(); cam(c,x,y,z,0,.25); vgrad(c,cs,100,1420); stars(c,lp(dk[mode],dk[m2 or mode],k),t=t)
    if mp and not sun: moon(c,*mp)
    if sun: glow(c,mp[0],mp[1],420,0xFFFFF0B0,.7); c.drawCircle(*mp,F(0xFFFFF1B8))
    c.restore(); c.save(); cam(c,x,y,z,0,.4)
    for cx,cy,s in((180,640,.9),(930,760,1.0),(520,520,.7)): cloud(c,(cx+t*14+200)%1500-200,cy,s,mix(cs[1],0xFFFFFFFF,.25),.55)
    c.restore(); return cs,mix(TINT[mode],TINT[m2 or mode],k)
SKY['day']=(0xFF3E8BE0,0xFF7CC0F2,0xFFD9F0FA); TINT['day']=0xFFFFFFFF
def layer(c,tn): c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(tn,skia.BlendMode.kModulate)))
def street(c,mode,x,y,z,t,m2=None,k=0,lit=.5,shop=True,**kw):
    if mode=='day' or m2=='day': pass
    cs,tn=sky(c,mode,m2,k,x,y,z,t,**kw)
    c.save(); cam(c,x,y,z,0,.6); R=random.Random(9); xx=-700; f=mix(cs[1],INK,.4)
    while xx<2000:
        w=R.uniform(70,130); h=R.uniform(260,520); c.drawRect(skia.Rect(xx,1230-h,xx+w,1500),F(f))
        for wy in range(int(1250-h),1100,40):
            for wx in range(int(xx+14),int(xx+w-14),28):
                if R.random()<.4:c.drawRect(skia.Rect(wx,wy,wx+10,wy+15),F(al(0xFFFFE08A,.6*lit+.1)))
        xx+=w
    c.restore(); c.save(); cam(c,x,y,z)
    R=random.Random(21); xx=-900; cols=[0xFF9A5B4A,0xFF6C6A9A,0xFFB07F5A,0xFF5F7F92,0xFF8A5272]
    i=0; win=[]
    layer(c,tn)
    while xx<2300:
        w=[330,290,360,310][i%4]; h=[470,560,430,520][i%4]; col=cols[i%5]
        fo(c,P([(xx,G-h),(xx+w,G-h),(xx+w,G),(xx,G)],True),col); fo(c,P([(xx-8,G-h-22),(xx+w+8,G-h-22),(xx+w+8,G-h),(xx-8,G-h)],True),mix(col,INK,.35),6)
        for r in range(int((h-230)/120)):
            for q in range(3):
                wx=xx+w*(q+.5)/3-26; wy=G-h+40+r*120; on=R.random()<lit; win.append((wx,wy,on)); fo(c,P([(wx,wy),(wx+52,wy),(wx+52,wy+72),(wx,wy+72)],True),0xFF3A4672,5)
        fo(c,P([(xx+30,G-170),(xx+w-120,G-170),(xx+w-120,G-50),(xx+30,G-50)],True),0xFF3A4672,6); fo(c,P([(xx+w-95,G-180),(xx+w-30,G-180),(xx+w-30,G),(xx+w-95,G)],True),mix(col,INK,.5),6)
        xx+=w; i+=1
    c.drawRect(skia.Rect(-3000,G,4000,G+130),F(0xFF9298B4)); 
    for q in range(-20,30): c.drawLine(q*130,G,q*130-50,G+130,S(0xFF7C829F,5))
    c.drawRect(skia.Rect(-3000,G+130,4000,G+165),F(0xFFC6CADC)); c.drawRect(skia.Rect(-3000,G+165,4000,4000),F(0xFF3A3D58))
    for q in range(-10,16): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(q*260,G+330,q*260+140,G+350),8,8),F(0xFFE8DCA0))
    c.drawLine(-3000,G,4000,G,S(INK,8)); c.drawLine(-3000,G+165,4000,G+165,S(INK,7)); c.restore()
    for wx,wy,on in win:
        if on and lit>.2: c.drawRect(skia.Rect(wx+4,wy+4,wx+48,wy+68),F(0xFFFFD978)); c.drawLine(wx+26,wy,wx+26,wy+72,S(INK,4))
    return tn
def lamp(c,x,on):
    c.drawLine(x,G+20,x,G-560,S(INK,24)); c.drawLine(x,G+20,x,G-560,S(0xFF4A4F78,11)); fo(c,P([(x-34,G-560),(x+34,G-560),(x+22,G-610),(x-22,G-610)],True),0xFFFFE9A8 if on else 0xFF7A80A6,7)
    if on: glow(c,x,G-570,330,0xFFFFD27A,.55)
def stall_back(c,tn):
    layer(c,tn)
    for x in(225,615): c.drawLine(x,G,x,G-520,S(INK,24)); c.drawLine(x,G,x,G-520,S(0xFF8C5A34,11))
    c.restore()
def stall_front(c,tn,sign='BURGERS $5',grill=0,t=0,worn=1):
    layer(c,tn)
    fo(c,P([(205,G-185),(635,G-185),(635,G+6),(205,G+6)],True),0xFFB07A48)
    for y in(-140,-95,-50): c.drawLine(210,G+y,630,G+y,S(0xFF8C5A34,5))
    fo(c,rr(190,G-206,650,G-176,8),0xFFC99A62)
    if worn: fo(c,P([(540,G-120),(610,G-130),(614,G-80),(546,G-74)],True),0xFF9A6A3E,5)
    closed=sign=='CLOSED'; fo(c,rr(236,G-150,526,G-52,10),0xFFD8463C if closed else 0xFFF6F0DC,6); text(c,sign,381,G-80,54 if not closed else 68,WHT if closed else INK,ow=0)
    fo(c,rr(470,G-232,610,G-204,6),0xFF4A4F78,6); burger(c,540,G-240,.75)
    awning(c,190,650,G-570,64,8); c.restore()
    if grill:
        glow(c,540,G-215,120,0xFFFF8A2A,.6*grill)
        for i in range(6):
            k=(t*1.1+i/6)%1; c.drawCircle(540+16*math.sin(k*7+i),G-265-k*220,12+26*k,F(al(0xFFFFFFFF,.4*(1-k)*grill)))
LEAN=pose(lean=24,head=20,hfx=62,hfy=62,hbx=52,hby=66,hy=-160)
def wave(t): return pose(hfx=70+26*math.sin(t*14),hfy=-96,hbx=10,hby=120,lean=2,head=-4)
def ped(c,i,x,t,spd,face,tn,phone=0,y=60,ph=0):
    p=walk(ph+x*face*.021)
    if phone: p.update(hfx=70,hfy=16,head=20)
    person(c,i,x,G+y,p,face=face,s=1.06,tint=tn,t=t+i)
    if phone: 
        c.save(); c.translate(x+face*96,G+y-250); c.rotate(face*12); fo(c,rr(-11,-30,13,14,5),0xFF2B2D48,5); c.drawRect(skia.Rect(-6,-24,8,8),F(0xFF9FE0FF)); c.restore()
def a1(c,t):
    z=1.08+.22*ss(2.4,3.4,t); x=lp(540,430,ss(2.4,3.4,t)); y=lp(1000,1130,ss(2.4,3.4,t)); tn=street(c,'day',x,y,z,t,lit=0,mp=(800,560,75),sun=True)
    lamp(c,930,False); stall_back(c,tn)
    p=kf(t,[(2.5,STAND),(2.9,LEAN)]) if t>2.4 else wave(t); trey(c,390,G,p,eye='happy' if t<1.6 else 'open' if t<2.6 else 'sad',tint=tn,t=t)
    stall_front(c,tn)
    ped(c,0,1180-t*430,t,430,-1,tn,1); ped(c,3,-190+t*400,t,400,1,tn,0,85,1); ped(c,1,1560-t*440,t,440,-1,tn,1,70,2)
    if t>1.0: bubble(c,'NO THANKS',lp(620,330,cl((t-1)/1.0)),G-520,back((t-1.0)/.2)*(1-cl((t-1.9)/.15)),50,0)
    c.restore(); vig(c,.3); ttl(c,'DAY ','1',t+.12); mhud(c,0,t+.1,0xFFFF6A5A if t>2.6 else WHT)
def a2(c,t):
    z=1.1+.2*ss(2.7,3.6,t); x=lp(560,480,ss(2.7,3.6,t)); tn=street(c,'dusk',x,lp(1010,1120,ss(2.7,3.6,t)),z,t+9,lit=.35,mp=None)
    lamp(c,960,True); stall_back(c,tn)
    p=kf(t,[(0,LEAN),(.7,LEAN),(1.0,CHEER),(1.4,CHEER),(1.7,pose(hfx=96,hfy=20,lean=10)),(2.7,pose(hfx=96,hfy=20,lean=10)),(3.2,LEAN)])
    trey(c,390,G,p,eye='sad' if t<.75 else 'happy' if t<2.5 else 'wide' if t<2.9 else 'sad',tint=tn,t=t)
    stall_front(c,tn)
    if t<1.2: xx=lp(1150,770,t/1.2); pp=walk(-xx*.021); f=-1
    elif t<2.5: xx=770; pp=pose(hfx=66,hfy=20,head=16) if t<2.1 else pose(head=-4); f=-1
    else: xx=770+(t-2.5)*330; pp=walk(xx*.021); f=1
    person(c,4,xx,G+10,pp,face=f,tint=tn,t=t)
    bubble(c,'$5?! LOL',700,G-500,back((t-1.75)/.2)*(1-cl((t-2.7)/.15)) if t>1.75 else 0,58,40)
    c.restore(); vig(c,.4); ttl(c,'DAY ','30',t); mhud(c,15,t-.1,0xFFFF6A5A if t>2.7 else WHT)
def a3(c,t):
    z=1.0+.3*ss(0,4,t); c.save(); cam(c,lp(540,470,ss(0,4,t)),lp(960,1120,ss(0,4,t)),z)
    fl=1 if not(1.0<t<1.08 or 1.2<t<1.26) else .25
    c.drawRect(skia.Rect(-900,-900,2000,G),F(0xFF343A6A)); c.drawRect(skia.Rect(-900,G,2000,3500),F(0xFF4A3448))
    for i in range(-6,14): c.drawLine(540+(i-4)*150,G,540+(i-4)*420,2900,S(0xFF38283A,6))
    c.drawLine(-900,G,2000,G,S(INK,9)); 
    for q in([(120,560),(170,680),(130,760),(190,860)],[(170,680),(240,720)],[(960,900),(910,990),(950,1070)]): c.drawPath(P(q),S(0xFF20244A,7))
    fo(c,rr(640,640,920,930,6),0xFF10143A,16,0xFF5A4A52); stars_=[(690,700),(850,680),(800,760)]; [c.drawCircle(a,b,4,F(WHT)) for a,b in stars_]
    for a,h in((660,90),(720,140),(790,70),(850,120)): c.drawRect(skia.Rect(a,922-h,a+50,922),F(0xFF262C66)); c.drawRect(skia.Rect(a+14,940-h,a+24,954-h),F(0xFFFFE08A))
    c.drawLine(780,640,780,930,S(0xFF5A4A52,12)); 
    # mattress
    fo(c,rr(560,G-62,1010,G+6,24),0xFF8E94B8); fo(c,rr(900,G-104,1010,G-52,20),0xFFC3C8E6); fo(c,rr(560,G-74,820,G-30,18),0xFF5F7F92)
    # bulb
    c.drawLine(400,-900,400,690,S(INK,7)); c.drawCircle(400,712,24,F(0xFFFFEBA8 if fl==1 else 0xFF8C8468)); c.drawCircle(400,712,24,S(INK,6)); glow(c,400,712,820,0xFFFFD27A,.42*fl)
    # crate + bills
    trey(c,250,G+14,kf(t,[(0,pose(hx=-10,hy=-70,lean=16,head=20,fx=110,bx=84,hfx=96,hfy=6,hbx=90,hby=30)),(2.0,pose(hx=-10,hy=-70,lean=16,head=20,fx=110,bx=84,hfx=96,hfy=6,hbx=90,hby=30)),(2.5,pose(hx=-10,hy=-70,lean=30,head=26,fx=110,bx=84,hfx=70,hfy=-34,hbx=60,hby=-30))]),eye='sad' if t<2.4 else 'closed',t=t,tint=0xFFE4DCF0,tears=t>2.7,blink=False)
    fo(c,rr(200,G-58,290,G+14,6),0xFF8C5A34)
    fo(c,rr(385,G-120,560,G+14,6),0xFFA8683A); c.drawLine(390,G-54,555,G-54,S(0xFF7F4C28,6))
    for i in range(3):
        k=cl((t-.35-i*.4)/.2)
        if k>0: xx=425+i*38; yy=lp(G-420,G-134,k*k); c.drawOval(skia.Rect(xx-17,yy-9,xx+17,yy+9),F(GOLD)); c.drawOval(skia.Rect(xx-17,yy-9,xx+17,yy+9),S(INK,5))
    for i,(bx,by,a) in enumerate(((600,G+70,-12),(690,G+110,9),(500,G+130,4))):
        c.save(); c.translate(bx,by); c.rotate(a); fo(c,P([(-60,-34),(60,-34),(60,34),(-60,34)],True),WHT,5); text(c,['RENT','OVERDUE','FINAL'][i],0,10,30,0xFFE0463C,ow=0); c.restore()
    k=cl((t-1.7)/.18)
    if k>0:
        c.save(); c.translate(500,900); s=lp(2.4,1,k); c.scale(s,s); c.rotate(-7); fo(c,P([(-150,-95),(150,-95),(150,95),(-150,95)],True),WHT,8); text(c,'EVICTION',0,-8,68,0xFFE0463C,ow=0); text(c,'NOTICE',0,66,60,INK,ow=0); c.restore()
    c.restore(); vig(c,.65); ttl(c,'DAY ','60',t); mhud(c,3,t-.1,0xFFFF6A5A)
def umb(c,x,y,col=0xFFE0564A):
    c.drawLine(x,y,x,y-250,S(INK,14)); c.drawLine(x,y,x,y-250,S(0xFFB4BCD6,6)); q=skia.Path(); q.moveTo(x-150,y-230); q.cubicTo(x-120,y-370,x+120,y-370,x+150,y-230); q.quadTo(x+100,y-262,x+50,y-230); q.quadTo(x,y-262,x-50,y-230); q.quadTo(x-100,y-262,x-150,y-230); q.close(); fo(c,q,col)
def a4(c,t):
    warm=ss(5.8,6.8,t); z=1.14+.1*ss(0,1.5,t)-.16*ss(2.0,3.0,t)+.24*ss(4.8,6.2,t)
    x=lp(540,500,ss(0,1.5,t))-80*ss(2,3,t)+140*ss(4.3,5.2,t); y=1040+60*ss(4.8,6.2,t)
    tn=street(c,'storm',x,y,z,t+20,'eve',warm,lit=.3,mp=None); tn=mix(tn,0xFFFFE4C8,warm*.7)
    lamp(c,960,True); stall_back(c,tn)
    COOK=pose(hfx=96+10*math.sin(t*22),hfy=48+8*math.cos(t*22),hbx=76,hby=60,lean=12,head=10)
    f=1;tr=0
    if t<1.5: px=390;p=LEAN;e='sad'
    elif t<1.95: px=390;p=kf(t,[(1.5,LEAN),(1.7,pose(lean=26,hfx=40,hfy=110,hbx=20,hby=110)),(1.95,SLUMP)]);e='closed'
    elif t<3.55: px=390-(t-1.95)*195; p={**walk((t-1.95)*7),'lean':14,'head':20}; p['hfx']*=.4;p['hbx']*=.4;f=-1;e='sad'
    elif t<4.05: px=78;p=STAND;f=-1 if t<3.75 else 1;e='sad' if t<3.75 else 'wide'
    elif t<4.6: px=lp(78,390,(t-4.05)/.55);p=walk((t-4.05)*21,1);e='wide'
    elif t<5.6: px=390;p=COOK;e='mad'
    else: px=390;p=kf(t,[(5.6,COOK),(5.8,pose(hfx=132,hfy=26,lean=14)),(6.2,pose(hfx=132,hfy=26,lean=14)),(6.7,STAND),(6.95,CHEER)]);e='open' if t<6.55 else 'happy'
    sign='BURGERS $5' if t<1.7 or t>4.6 else 'CLOSED'
    if t<2.6 or t>4.45: trey(c,px,G,p,face=f,eye=e,tint=tn,t=t,blink=False); stall_front(c,tn,sign,grill=cl((t-4.7)/.2)*(1-cl((t-5.9)/.3)),t=t)
    else: stall_front(c,tn,sign); trey(c,px,G,p,face=f,eye=e,tint=tn,t=t,blink=False)
    if t>2.3:
        k=cl((t-2.3)/1.1); xx=lp(1250,790,k); pp=walk(-xx*.021) if k<1 else pose()
        if t>6.0: pp=kf(t,[(6.0,pose(hfx=104,hfy=30)),(6.25,pose(hfx=84,hfy=-22,head=-4))]) if t<6.6 else kf(t,[(6.6,pose(hfx=84,hfy=-22)),(6.8,pose(hfx=96,hfy=-10,head=-12))])
        hb=(xx+40,G-270); pp['hbx']=-34;pp['hby']=30
        umb(c,xx+34,G-250); person(c,6,xx,G+8,pp,face=-1,eye='open' if t<6.3 else 'closed' if t<6.65 else 'happy',tint=tn,t=t)
        if t>6.0:
            sh=(xx-6,G-279); burger(c,xx-pp['hfx']-14,G-262+pp['hfy']-14,.8)
        bubble(c,'1 BURGER, PLEASE?',600,G-690,back((t-3.3)/.2)*(1-cl((t-4.7)/.15)) if t>3.3 else 0,60,150)
        bubble(c,'BEST BURGER EVER!',670,G-690,back((t-6.65)/.2) if t>6.65 else 0,60,80)
    if 5.65<t<6.0: burger(c,lp(540,690,(t-5.65)/.35),G-225,.8)
    if t>6.7: pops(c,t,470,G-430,['heart','+$5'],3,70,6.7,150)
    c.restore(); rain(c,t,1-ss(5.8,6.8,t)); vig(c,.65-.3*warm)
    o=1-ss(2.7,3.0,t)
    if o>0: c.saveLayerAlpha(None,int(255*o)); ttl(c,'DAY ','89',t,0xFFFF6A5A); mhud(c,2,t-.1,0xFFFF6A5A); c.restore()
def roll(a,b,k): return a*(b/a)**k
def a5(c,t):
    seq=['day','dusk','night','day','dusk','night','day']; fr=t*1.45; i=int(fr); k=ss(.5,1,fr-i); z=1.12-.24*ss(0,3.6,t)
    tn=street(c,seq[i],lp(560,700,ss(0,3.6,t)),lp(1040,960,ss(0,3.6,t)),z,t*20,seq[i+1],k,lit=.4,mp=None)
    lamp(c,1330,seq[i]!='day'); stall_back(c,tn)
    trey(c,390,G,pose(hfx=100+16*math.sin(t*25),hfy=30+14*math.cos(t*25),hbx=80+10*math.sin(t*25+2),hby=50,lean=9),eye='happy' if (t%1)<.5 else 'open',tint=tn,t=1); stall_front(c,tn,grill=1,t=t)
    n=1+t*2.1
    for j in range(8,-1,-1):
        a=cl((n-j)/.6)
        if a>0:
            xx=lp(1700,760,1)+j*118; xx=lp(xx+500,xx,1-(1-a)**2); person(c,(j*3+int(t*2.9))%7 if j<1 else (j*3)%7,xx,G+(18 if j%2 else 6)-14*abs(math.sin(t*9+j)),pose(hfx=60,hfy=30) if j%3==0 else pose(),face=-1,eye='happy' if j%2 else 'open',tint=tn,t=t+j)
    pops(c,t,600,G-600,['+$5','heart','+$10','+$5'],7,170,0,260); c.restore(); vig(c,.35)
    ttl(c,'DAY ',str(int(lp(90,180,ss(.3,3.8,t)))),t+.0); mhud(c,roll(7,9800,ss(0,3.9,t)),t-.05,sz=1.1)
def truck(c,x,t,op=1,tn=None,ry=0):
    c.save(); c.translate(x,G+10+ry); 
    if tn: layer(c,tn)
    fo(c,rr(-330,-430,250,-60,22),TEAL,8); fo(c,P([(-330,-140),(250,-140),(250,-60),(-330,-60)],True),0xFF109485,6)
    q=skia.Path(); q.moveTo(250,-330); q.lineTo(335,-330); q.cubicTo(370,-300,390,-240,396,-190); q.lineTo(430,-170); q.lineTo(430,-60); q.lineTo(250,-60); q.close(); fo(c,q,ORG,8); fo(c,P([(272,-306),(328,-306),(362,-200),(272,-200)],True),0xFF9FE0FF,6); c.drawCircle(420,-120,13,F(0xFFFFF0A0)); c.drawCircle(420,-120,13,S(INK,5))
    fo(c,P([(-250,-370),(160,-370),(160,-190),(-250,-190)],True),0xFF3A3050,7)
    if tn:c.restore()
    c.save(); c.clipRect(skia.Rect(-247,-420,157,-190)); trey(c,-60,40,pose(hfx=96+10*math.sin(t*20),hfy=20,hbx=70,hby=40,lean=6),eye='happy',bg=1,t=t,s=1); c.restore()
    if tn:layer(c,tn)
    fo(c,rr(-270,-200,180,-176,6),0xFFE8EAF8,6); awning(c,-270,180,-410,46,8); text(c,"TREY'S BURGERS",-45,-88,56,WHT,ow=0)
    c.save(); c.translate(-45,-470); burger(c,0,0,1.6); c.restore()
    for w in(-210,300): c.drawCircle(w,-34,56,F(0xFF22243C)); c.drawCircle(w,-34,56,S(INK,8)); c.drawCircle(w,-34,24,F(0xFFB4BCD6)); a=x/56; [c.drawLine(w,-34,w+20*math.cos(a+j*2.09),-34+20*math.sin(a+j*2.09),S(INK,5)) for j in range(3)]
    if tn:c.restore()
    c.restore()
def confetti(c,t,seed=3,n=70,cols=(ORG,TEAL,GOLD,0xFFFF5A7A,WHT)):
    R=random.Random(seed)
    for i in range(n):
        x=R.uniform(0,1080)+30*math.sin(t*3+i); v=R.uniform(300,620); y=-R.uniform(50,900)+t*v; a=R.uniform(6,14)
        if -40<y<1950: c.save(); c.translate(x,y); c.rotate(t*R.uniform(-300,300)); c.scale(1,abs(math.sin(t*6+i))+.2); c.drawRect(skia.Rect(-a,-a*.6,a,a*.6),F(R.choice(cols))); c.restore()
def a6(c,t):
    tn=street(c,'day',lp(600,560,ss(0,4,t)),lp(1000,1040,ss(0,4,t)),lp(.9,1.02,ss(0,4,t)),t+4,lit=0,mp=(850,600,75),sun=True)
    k=1-(1-cl(t/.9))**3; x=lp(-700,370,k); br=5*math.sin(t*30)*(1-cl(t/1.2)); lamp(c,1300,False)
    truck(c,x,t,ry=br)
    for j in range(5):
        a=cl((t-.7-j*.2)/.5)
        if a>0:
            xx=lp(1500,830+(j)*105,1-(1-a)**2); xx=xx if j else lp(1400,700,1-(1-a)**2)+130; person(c,j+1,xx,G+(40 if j%2 else 22)-14*abs(math.sin(t*9+j)),pose(hfx=80,hfy=-40) if j%2==0 and a==1 else pose(),face=-1,eye='happy',t=t+j)
    if t>.9: pops(c,t,380,G-560,['+$50','heart','+$80','heart'],6,200,.9,220)
    c.restore(); vig(c,.28); ttl(c,'1 ','YEAR',t); mhud(c,roll(9800,86000,ss(.3,3.6,t)),t-.05,sz=1.15)
def a7(c,t):
    tn=street(c,'night',540,1000,1.0+.06*t/4,t+30,lit=.6,mp=(880,560,70)); on=t>.75 and not(.85<t<.92 or 1.0<t<1.05)
    fo(c,P([(60,G-640),(1020,G-640),(1020,G),(60,G)],True),0xFF2C2F56,9); fo(c,rr(40,G-672,1040,G-630,10),ORG,8)
    lt=0xFFFFD58A if on else 0xFF3A4672
    for a,b in((100,400),(680,980)):
        fo(c,P([(a,G-330),(b,G-330),(b,G-50),(a,G-50)],True),lt,8)
        if on:
            for q in(a+80,b-80): c.drawLine(q,G-330,q,G-270,S(INK,5)); c.drawCircle(q,G-262,16,F(0xFFFFF6D0))
            c.save(); c.clipRect(skia.Rect(a+4,G-326,b-4,G-54)); 
            for j in range(2): person(c,j+(3 if a>500 else 0),a+95+j*120,G+70,pose(hfx=70,hfy=20),face=1 if j==0 else -1,s=.82,eye='happy',bg=1,t=t+j)
            c.restore(); c.drawLine(a,G-100,b,G-100,S(INK,8))
    fo(c,P([(440,G-340),(640,G-340),(640,G),(440,G)],True),0xFF9FD8F0 if on else 0xFF3A4672,8); c.drawLine(540,G-340,540,G,S(INK,7)); awning(c,70,1010,G-400,54,14)
    if on: glow(c,540,G-520,560,0xFFFF9A3A,.5)
    f=skia.Font(TF,150); s="TREY'S"; w=f.measureText(s); c.drawString(s,540-w/2+50,G-455,f,S(INK,22)); c.drawString(s,540-w/2+50,G-455,f,F(0xFFFFB24A if on else 0xFF6A5A66)); burger(c,540-w/2-40,G-500,1.9)
    cut=1.5
    # crowd, ribbon
    for j,xx in enumerate((110,215,870,975)): person(c,j+2 if j<3 else 0,xx,G+50-(16*abs(math.sin(t*9+j)) if t>cut else 0),CHEER if t>cut else pose(),face=1 if j<2 else -1,eye='happy',t=t+j)
    p=kf(t,[(0,pose(hfx=92,hfy=40,hbx=80,hby=50)),(cut-.15,pose(hfx=92,hfy=40,hbx=80,hby=50)),(cut+.25,CHEER)]); trey(c,470,G+50-(24*abs(math.sin((t-cut)*8)) if t>cut else 0),p,eye='open' if t<cut else 'happy',t=t,chain=0)
    k=cl((t-cut)/.4); 
    for sg in(-1,1):
        x0=540+sg*250; q=skia.Path(); q.moveTo(x0,G-110); ex=lp(565,x0-sg*20,k); q.quadTo((x0+ex)/2,G-80+60*k,ex,lp(G-105,G+40,k)); c.drawPath(q,S(INK,30)); c.drawPath(q,S(0xFFE0463C,17)); c.drawLine(x0,G+50,x0,G-125,S(INK,20)); c.drawLine(x0,G+50,x0,G-125,S(GOLD,9))
    if t>cut: pops(c,t,540,G-600,['+$500','heart','+$900','heart'],6,300,cut,150)
    c.restore(); vig(c,.35)
    if t>cut: confetti(c,(t-cut)*1.4+.9)
    ttl(c,'3 ','YEARS',t); mhud(c,roll(86000,940000,ss(.4,3.6,t)),t-.05,sz=1.2)
def car(c,x,y,t,driver=True):
    c.save(); c.translate(x,y)
    c.drawOval(skia.Rect(-330,-12,330,22),F(al(0xFF000018,.35)))
    cab=skia.Path(); cab.moveTo(-190,-128); cab.cubicTo(-110,-212,-20,-222,40,-214); cab.cubicTo(100,-204,140,-160,180,-124); cab.close(); fo(c,cab,0xFF2B2D48,8)
    w=skia.Path(); w.moveTo(-120,-132); w.cubicTo(-70,-190,-20,-202,30,-198); w.cubicTo(80,-190,110,-160,138,-130); w.close(); c.drawPath(w,F(0xFF9FE0FF))
    if driver: c.save(); c.clipPath(w,skia.ClipOp.kIntersect,True); trey(c,-14,146,pose(lean=0),s=.8,hat=False,eye='open',glass=1,bg=1,t=1); c.restore()
    c.drawPath(w,S(INK,7)); c.drawLine(-5,-200,-10,-130,S(INK,8))
    b=skia.Path(); b.moveTo(-318,-120); b.cubicTo(-250,-140,-180,-134,-120,-130); b.lineTo(150,-130); b.cubicTo(240,-122,310,-100,330,-62); b.lineTo(326,-28); b.lineTo(-316,-28); b.cubicTo(-330,-60,-330,-90,-318,-120); b.close(); c.drawPath(b,F(ORG))
    c.save(); c.clipPath(b,skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect(-400,-60,400,0),F(ORGD)); c.drawLine(-300,-100,240,-96,S(0xFFFFB070,8)); c.restore(); c.drawPath(b,S(INK,9))
    fo(c,P([(-330,-160),(-240,-160),(-250,-144),(-330,-144)],True),0xFF2B2D48,6); c.drawLine(-280,-146,-275,-128,S(INK,8)); fo(c,P([(276,-98),(322,-72),(280,-74)],True),0xFFFFF6C8,5); arrow(c,-60,-84,2.4,WHT); c.drawLine(110,-126,118,-34,S(ORGD,5)); c.drawLine(40,-106,74,-106,S(INK,6))
    for q in(-205,215):
        c.drawCircle(q,-40,54,F(0xFF1C1E34)); c.drawCircle(q,-40,54,S(INK,8)); c.drawCircle(q,-40,32,F(0xFFE8EAF8)); a=x/54
        for j in range(5): c.drawLine(q,-40,q+29*math.cos(a+j*1.257),-40+29*math.sin(a+j*1.257),S(0xFF6A70A0,8))
        c.drawCircle(q,-40,8,F(GOLD))
    c.restore()
def palm(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); q=skia.Path(); q.moveTo(0,0); q.quadTo(-10,-230,34,-430); c.drawPath(q,S(INK,38)); c.drawPath(q,S(0xFFA8683A,24)); c.translate(34,-430); c.rotate(3*math.sin(t*1.5))
    for a in(-160,-120,-60,-20,20,-200):
        an=math.radians(a); X,Y=190*math.cos(an),130*math.sin(an); p=skia.Path(); p.moveTo(0,0); p.quadTo(X*.5,Y-50,X,Y+60); p.quadTo(X*.45,Y*.5+14,0,0); fo(c,p,0xFF2FA870,7)
    c.restore()
def a8(c,t):
    z=1.0+.1*ss(1.8,3.2,t); x=lp(540,560,ss(1.8,3.2,t)); y=lp(1000,1060,ss(1.8,3.2,t)); cs,tn=sky(c,'dusk',None,0,x,y,z,t,mp=(200,860,100),sun=True)
    c.save(); cam(c,x,y,z,0,.8)
    # mansion modern
    lit=0xFFFFDF96
    fo(c,P([(120,1010),(1010,1010),(1010,1400),(120,1400)],True),0xFFF3EEF6,9); fo(c,P([(360,780),(1080,780),(1080,1010),(360,1010)],True),0xFFFFFFFF,9); fo(c,P([(330,748),(1120,748),(1120,784),(330,784)],True),0xFF4B4F86,8); fo(c,P([(80,980),(1120,980),(1120,1014),(80,1014)],True),0xFF4B4F86,8)
    for a,b,q,r in((400,820,620,980),(660,820,840,980),(880,820,1050,980),(160,1050,420,1390),(760,1050,980,1390)):
        fo(c,P([(a,b),(q,b),(q,r),(a,r)],True),lit,8); c.drawLine((a+q)/2,b,(a+q)/2,r,S(INK,6))
    fo(c,P([(480,1080),(700,1080),(700,1400),(480,1400)],True),0xFF8C5A34,8); c.drawLine(590,1080,590,1400,S(INK,6)); [c.drawCircle(a,1250,8,F(GOLD)) for a in(575,605)]
    for a in(460,720): fo(c,P([(a-14,1014),(a+14,1014),(a+14,1400),(a-14,1400)],True),WHT,7)
    glow(c,590,1180,600,0xFFFFD27A,.3); c.restore()
    c.save(); cam(c,x,y,z)
    c.drawRect(skia.Rect(-900,G-20,2200,4000),F(0xFF2F9A6E)); c.drawLine(-900,G-20,2200,G-20,S(INK,8)); fo(c,P([(-900,G+50),(2200,G+50),(2200,G+250),(-900,G+250)],True),0xFFD8D2E4,7)
    pool=skia.Path().addOval(skia.Rect(60,G+300,820,G+470)); fo(c,pool,0xFF3CC4F0,16,0xFFF3EEF6); c.drawPath(pool,S(INK,4)); [c.drawLine(180+i*130+14*math.sin(t*2+i),G+360+(i%2)*40,250+i*130+14*math.sin(t*2+i),G+360+(i%2)*40,S(0xFFBDF0FF,7)) for i in range(4)]
    palm(c,20,G+10,1.15,t); palm(c,1040,G+20,1.0,t+1)
    # old stall kept as a memory
    c.save(); c.translate(745,G+36); c.scale(.46,.46); c.translate(-205,-G); stall_back(c,0xFFFFFFFF); stall_front(c,0xFFFFFFFF); c.restore()
    glow(c,840,G-60,200,0xFFFFE9A8,.35)
    k=1-(1-cl(t/1.3))**3; cx=lp(-800,330,k); car(c,cx,G+165,t,t<1.75)
    if t>=1.75:
        v=cl((t-1.75)/.45); px=lp(cx-10,690,v); py=lp(G+120,G+215,v)-190*math.sin(math.pi*v)
        p=kf(t,[(1.75,CHEER),(2.2,STAND),(2.5,pose(hfx=60,hfy=-60,hbx=-40,hby=70,lean=-6,head=-8)),(3.2,pose(hfx=60,hfy=-60,hbx=-40,hby=70,lean=-6,head=-8)),(3.5,CHEER)]); trey(c,px,py-(22*abs(math.sin((t-3.5)*5)) if t>3.5 else 0),p,eye='happy' if t>3.4 else 'open',glass=1,chain=1,t=t)
    c.restore()
    if t>2.1:
        R=random.Random(8); q=t-2.1
        for i in range(46):
            v=R.uniform(260,470); yy=(-R.uniform(60,1500)+q*v); 
            if yy>0: yy=yy%2000
            xx=R.uniform(-20,1100)+40*math.sin(t*2+i)
            c.save(); c.translate(xx,yy); c.rotate(30*math.sin(t*2.4+i)); c.scale(1,.45+.55*abs(math.sin(t*3+i))); fo(c,P([(-38,-19),(38,-19),(38,19),(-38,19)],True),0xFF5CC47A,5); c.drawCircle(0,0,10,F(0xFFBFF0C8)); c.restore()
    vig(c,.35)
    if t<3.5: ttl(c,'5 ','YEARS',t); mhud(c,roll(940000,5000000,ss(.2,2.4,t)),t-.05,GOLD if t>2.4 else GRN,sz=1.3)
    elif t<5.2: text(c,'HE ALMOST QUIT',540,340,140,ow=42,sc=max(.01,back((t-3.5)/.22))); text(c,'ON DAY 89.',540,510,150,0xFFFF6A5A,ow=42,sc=max(.01,back((t-3.9)/.22)) if t>3.9 else .01)
    else:
        s=max(.01,back((t-5.2)/.25))*(1+.015*math.sin(t*4)); text(c,"DON'T",540,340,230,ow=50,sc=s,rot=-2); text(c,"GIVE UP",540,570,230,ORG,ow=50,sc=s,rot=-2)
SC=[(a1,4),(a2,4),(a3,4),(a4,8),(a5,4),(a6,4),(a7,4),(a8,8)]
