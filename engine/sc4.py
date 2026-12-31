import lib as L
from sc3 import *
RED=0xFFFF6A5A
def pill(c,s,top,t,col,x=800):
    c.save(); c.translate(x-540,0); mhud(c,s,t,col,y=(300 if top else 1132),sz=.92); c.restore()
def neg(v): return ('-' if v<0 else '')+f'${abs(int(v)):,}'
def wrench(c,x,y,a=0,s=1):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s)
    q=skia.Path(); q.moveTo(-9,30); q.lineTo(-9,-30); q.lineTo(-24,-46); q.lineTo(-20,-74); q.lineTo(-8,-54); q.lineTo(8,-54); q.lineTo(20,-74); q.lineTo(24,-46); q.lineTo(9,-30); q.lineTo(9,30); q.close(); fo(c,q,0xFFB4BCD6,6); c.restore()
def jar(c,x,y,fill,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); q=rr(-42,-104,42,0,14); c.drawPath(q,F(0xFFBFE6F2)); c.save(); c.clipPath(q,skia.ClipOp.kIntersect,True)
    h=96*fill
    if fill>0:
        c.drawRect(skia.Rect(-50,-h,50,10),F(0xFF5CC47A)); 
        for i in range(int(fill*7)+1): c.drawLine(-50,-i*15-6,50,-i*15-12,S(0xFF2F8C50,4))
        for i in range(4): c.drawOval(skia.Rect(-38+i*19,-h-7,-18+i*19,-h+7),F(GOLD))
    c.restore(); c.drawPath(q,S(INK,7)); c.drawLine(-26,-84,-26,-30,S(al(WHT,.8),6)); fo(c,rr(-36,-122,36,-102,5),ORG,6); c.restore()
def wheel(c,x,y,r,a):
    c.drawCircle(x,y,r,S(INK,17)); c.drawCircle(x,y,r,S(0xFF4A4F78,5))
    for i in range(6): an=a+i*1.047; c.drawLine(x,y,x+(r-8)*math.cos(an),y+(r-8)*math.sin(an),S(0xFFB4BCD6,3))
    c.drawCircle(x,y,8,F(INK))
def bike(c,x,y,a=0,col=0xFFE0564A,rot_=0,s=1):
    c.save(); c.translate(x,y); c.rotate(rot_); c.scale(s,s); wheel(c,-105,-62,60,a); wheel(c,105,-62,60,a)
    for q,w in((INK,19),(col,9)):
        for A,B in(((-105,-62),(-4,-58)),((-4,-58),(-34,-146)),((-34,-146),(-105,-62)),((-30,-136),(76,-146)),((-4,-58),(76,-140)),((70,-172),(105,-62))): c.drawLine(*A,*B,S(q,w))
    c.drawLine(-60,-160,-14,-160,S(INK,17)); c.drawLine(66,-176,98,-184,S(INK,13)); c.drawCircle(-4,-58,13,F(GOLD)); c.drawCircle(-4,-58,13,S(INK,5)); c.restore()
def rider(c,x,y,t,sp=9,who=None,face=1,**k):
    a=t*sp; p=pose(hy=-178,lean=22,head=-10,fx=30+24*math.cos(a),fy=-44+24*math.sin(a),bx=30-24*math.cos(a),by=-44-24*math.sin(a),hfx=62,hfy=112,hbx=66,hby=108)
    c.save(); c.translate(x,y); c.scale(face,1); bike(c,0,0,t*sp*.9,0xFF4E8BE0 if who is None else 0xFFE884B4)
    if who is None: trey(c,-30,0,p,bg=1,t=t,**k)
    else: person(c,who,-30,0,p,bg=1,t=t,**k)
    c.restore()
def sbox(c,x,y,w,h,col,s='',rt=0):
    c.save(); c.translate(x,y); c.rotate(rt); fo(c,P([(-w/2,-h),(w/2,-h),(w/2,0),(-w/2,0)],True),col); fo(c,P([(-w/2-6,-h),(w/2+6,-h),(w/2+6,-h+18),(-w/2-6,-h+18)],True),mix(col,INK,.25),5)
    if s: text(c,s,0,-h*.22,min(44,h*.5),WHT,ow=0)
    c.restore()
def note(c,x,y,a=0,s=1):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); fo(c,P([(-38,-19),(38,-19),(38,19),(-38,19)],True),0xFF5CC47A,5); c.drawCircle(0,0,10,F(0xFFBFF0C8)); c.restore()
def notif(c,x,y,k):
    if k<.01:return
    c.save(); c.translate(x,y); c.scale(k,k); fo(c,rr(-190,-62,190,62,28),WHT,8); fo(c,rr(-168,-38,-92,38,16),GRN,6); text(c,'$',-130,26,68,WHT,ow=0); text(c,'PAYDAY',-72,-6,36,0xFF7A80A6,ow=0,align=0); text(c,'+$2,000',-72,44,54,0xFF1E9E54,ow=0,align=0); c.restore()
LBL=lambda c,s,top,col,t,sz=92: lab(c,s,290 if top else (1175 if sz>95 else 1150),col,t,sz)
def seg(c,g,f):   # draw with street coords so that G -> g
    c.save(); c.translate(0,g-G); f(); c.restore()
def lux(c,a=.5): c.drawRect(skia.Rect(-60,-500,1140,1500),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(1080,900)],[al(0xFFB03CF0,.34*a),al(0xFFFF4FA0,.24*a)])))
def d0(c,t):
    def rm(gy,k):
        def f():
            sp=t>2.2; room(c,gy,t,.55,'day',capon=True,clock='9:00')
            if not sp: p=kf(t,[(0,STAND),(.75,STAND),(1.0,pose(hfx=80,hfy=-10,head=8)),(1.6,pose(hfx=80,hfy=-10,head=8)),(1.8,CHEER)]); e='open' if t<.8 else 'wide' if t<1.6 else 'happy'
            elif k: p=kf(t,[(2.2,CHEER),(2.6,pose(hfx=96,hfy=20,lean=10,head=8))]); e='open'
            else: p=kf(t,[(2.2,CHEER),(2.5,pose(hfx=112,hfy=-50,hbx=-90,hby=-50)),(4,pose(hfx=112,hfy=-50,hbx=-90,hby=-50))]); e='happy'
            y=gy+(8 if not k else 70); hop=22*abs(math.sin(t*9)) if 1.6<t<2.3 or(sp and not k) else 0
            if k: 
                j=back((t-2.5)/.25) if t>2.5 else 0
                if j>.01: fo(c,rr(470,gy-40,620,gy+70,6),0xFFA8683A); jar(c,545,gy-40,.0+.2*ss(3.1,3.3,t),j)
            trey(c,390,y-hop,p,eye=e,t=1)
            if .7<t<1.75: h=hand(390,y,p); phone(c,h[0]+6,h[1]-12,12)
            if k and 2.6<t<3.2: v=cl((t-2.75)/.4); note(c,lp(490,545,v),lp(gy-150,gy-120,v)-50*math.sin(math.pi*v),90*v,.8*(1-.4*v))
            if not k and sp:
                for i in range(14): a=(t-2.3)-i*.09; 
                for i in range(16):
                    a=t-2.35-i*.07
                    if 0<a<1.6: note(c,390+(i%5-2)*150*a+60*(i%2)-30,gy-300-520*a+640*a*a,a*300+i*40)
        return f
    frame(c,rm(TG,0),rm(BG,1),'PAYDAY',t+.12)
    for y in(TG-400,BY+BG-370): notif(c,800,y,back((t-.75)/.2)*(1-cl((t-2.0)/.15)) if t>.75 else 0)
    if t<2.15: LBL(c,'SAME GUY.',1,WHT,t+.1,104); LBL(c,'SAME PAYCHECK.',0,WHT,t-.5,100)
    else: LBL(c,'"SPEND IT."',1,0xFFFF9AE0,t-2.35,104); LBL(c,'"SAVE SOME."',0,GOLD,t-2.75,104)
def d1(c,t):
    def top():
        room(c,TG,t,.6,'day',capon=True,clock='9:05'); k=back((t-.25)/.25) if t>.25 else 0
        if k>.01: c.save(); c.translate(800,TG-330); c.scale(k,k); fo(c,rr(-235,-150,235,130,10),0xFF1C1E34,10); c.drawRect(skia.Rect(-216,-132,216,112),skia.Paint(Shader=skia.GradientShader.MakeLinear([(-216,0),(216,0)],[0xFFB03CF0,0xFFFF4FA0,0xFFFFB24A]))); text(c,'85" TV',0,26,96,WHT,ow=14); c.restore()
        lux(c,.8)
        for i,(x,w,h,col,s,y0) in enumerate(((640,170,90,0xFFE0564A,'SHOES',0),(660,150,80,0xFF8B6BE0,'SHOES',90),(840,190,120,0xFF2B2D48,'WATCH',0),(645,160,84,GOLD,'SHOES',170),(850,160,90,0xFFE884B4,'GOLD',120),(150,170,100,0xFF4E8BE0,'GAMES',0))):
            v=(t-.6-i*.38)/.22
            if v>0: sbox(c,x,TG+40-y0-(1-cl(v)**2)*700,w,h,col,s,3*(-1)**i)
        g_=t>1.5; trey(c,400,TG+14-20*abs(math.sin(t*9)),CHEER if t<1.3 or t>2.4 else pose(hfx=60,hfy=-60,hbx=-40,hby=70,lean=-6,head=-8),eye='happy',hat=t<1.0,glass=g_,chain=t>1.9,t=1)
        if 1.0<t<1.6: v=(t-1.0)/.6; c.save(); c.translate(400-560*v,TG-345-160*math.sin(math.pi*v)); c.rotate(-500*v); cap(c); c.restore()
    def bot():
        g=BG; room(c,g,t,.5,'day',capon=True,clock='9:05'); bike(c,770,g+96,t*2.2 if t>2.2 else 0,0xFF8A6A5A if t<2.2 else 0xFF4E8BE0)
        fo(c,rr(90,g-20,240,g+90,6),0xFFA8683A); jar(c,165,g-20,.22)
        p=pose(hx=-24,hy=-92,lean=34,head=12,fx=44,bx=-44,hfx=108+10*math.sin(t*18),hfy=46+12*math.cos(t*18),hbx=80,hby=70) if t<2.2 else CHEER
        trey(c,520,g+104,p,eye='mad' if t<2.2 else 'happy',t=1); h=hand(520,g+104,p)
        if t<2.2: wrench(c,h[0]+14,h[1]-8,60+40*math.sin(t*18),.9); [c.drawCircle(660+R_*8,g+20-((t*3+R_*.3)%1)*60,4,F(GOLD)) for R_ in range(5)]
        elif t<2.7:
            for j in range(8): an=j*.785; r0=130+300*(t-2.2); c.drawLine(770+math.cos(an)*r0,g+10+math.sin(an)*r0*.7,770+math.cos(an)*(r0+44),g+10+math.sin(an)*(r0+44)*.7,S(al(GOLD,1-(t-2.2)/.5),10))
    frame(c,top,bot,'PAYDAY',9); LBL(c,'NEW STUFF',1,0xFFFF9AE0,t-.2,84); pill(c,neg(lp(2000,12,ss(.6,3.0,t))),1,9,WHT if t<2.6 else RED,860)
    LBL(c,'FIX OLD BIKE',0,GOLD,t-.3,84); pill(c,'SAVED $200',0,t-.1,GRN,830)
def d2(c,t):
    cx=lp(100,1300,t/4)
    def top():
        def f():
            tn=street(c,'dusk',cx,960,1,t+3,lit=.4,mp=None); ox=cx-540
            for q in range(5): lamp(c,-100+q*620,True)
            car(c,ox+540+14*math.sin(t*2),G+225+3*math.sin(t*20),t+cx/60*0,True); 
            for j in range(5): X=ox+180-((t*900+j*110)%300); c.drawLine(X,G+60+j*36,X+90,G+60+j*36,S(al(WHT,.6),7))
            c.restore()
        seg(c,630,f); lux(c,.6)
    def bot():
        def f():
            street(c,'dusk',cx,960,1,t+3,lit=.4,mp=None); ox=cx-540
            for q in range(5): lamp(c,-100+q*620,True)
            wet=t>1.75
            rider(c,ox+520,G+80,t,8 if t<2.1 else 9.5,eye='open' if t<1.75 else 'closed' if t<2.5 else 'mad')
            if .5<t<2.9: car(c,ox+lp(-500,1700,(t-.5)/2.4),G+245,t)
            if 1.6<t<2.6:
                a=t-1.6; R=random.Random(4)
                for i in range(46): vx=R.uniform(-330,330); vy=R.uniform(-1150,-350); px=ox+540+vx*a; py=G+190+vy*a+1500*a*a; c.drawCircle(px,py,R.uniform(7,20)*(1-a*.6),F(al(0xFF6FC4F0,.92)))
            if wet: 
                for i in range(6): k=(t*1.7+i/6)%1; c.drawCircle(ox+430+i*30,G-190+k*190,7,F(al(0xFF6FC4F0,1-k)))
            c.restore()
        seg(c,600,f)
    frame(c,top,bot,'6 MONTHS',t); excuse(c,'$0 DOWN, BABY!',t,640,470,-90); LBL(c,'NEW CAR',1,0xFFFF9AE0,t-.3,84); pill(c,neg(-30000*ss(.3,1.4,t)),1,t-.1,RED,850)
    LBL(c,'OLD BIKE',0,GOLD,t-.3,84); pill(c,'SAVED $1,200',0,t-.1,GRN,820)
def d3(c,t):
    def top():
        c.drawRect(skia.Rect(0,0,W,1000),F(0xFF2A0F4A)); 
        for i in range(6):
            a=math.radians(90+48*math.sin(t*2+i*1.1)); X=90+i*180; c.drawPath(P([(X,-20),(X+math.cos(a-.09)*1100,math.sin(a-.09)*1100),(X+math.cos(a+.09)*1100,math.sin(a+.09)*1100)],True),F(al([0xFFFF4FA0,0xFF4FD8FF,GOLD][i%3],.24)))
        fo(c,P([(-10,TG-10),(1090,TG-10),(1090,1000),(-10,1000)],True),0xFF4A1F78)
        for i in range(9): c.drawRect(skia.Rect(i*124,TG,i*124+62,TG+100),F(al([0xFFFF4FA0,0xFF4FD8FF,GOLD][(i+int(t*4))%3],.5)))
        c.drawLine(540,0,540,300,S(INK,6)); c.drawCircle(540,360,60,F(0xFFD5D8EA)); [c.drawLine(540-60+j*20,300+abs(j-3)*8,540-60+j*20,420-abs(j-3)*8,S(0xFF8890B4,4)) for j in range(1,6)]; c.drawCircle(540,360,60,S(INK,7)); glow(c,540,360,260,WHT,.3)
        for i,x,fc in((1,130,1),(3,290,1),(2,790,-1),(5,950,-1)): person(c,i,x,TG+30-30*abs(math.sin(t*6.28+i)),CHEER if (i+int(t*2))%2 else pose(hfx=80,hfy=-40,hbx=-60,hby=-20),face=fc,eye='happy',bg=1,t=1)
        trey(c,540,TG+34-30*abs(math.sin(t*6.28)),pose(hfx=112+10*math.sin(t*12),hfy=-60,hbx=-90,hby=-60),eye='happy',hat=False,glass=1,chain=1,bg=1,t=1)
        for i in range(24): v=230+(i*47%160); yy=(i*173+t*v)%1000-40; note(c,(i*211)%1080+30*math.sin(t*3+i),yy,30*math.sin(t*3+i),.85)
    def bot():
        g=BG; room(c,g,t,.62,'night',tidy=1.3,capon=True,clock='11:40'); c.drawRect(skia.Rect(-60,-400,1140,1200),F(al(0xFF1A1848,.35)))
        fo(c,rr(330,g-128,760,g-104,6),0xFF8C5A34); [(c.drawLine(a,g-104,a,g+70,S(INK,22)),c.drawLine(a,g-104,a,g+70,S(0xFF8C5A34,10))) for a in(350,740)]
        fo(c,P([(420,g-134),(560,g-134),(600,g-250),(470,g-250)],True),0xFF2B2D48); c.drawPath(P([(436,g-144),(550,g-144),(584,g-240),(478,g-240)],True),F(0xFFA8E4FF)); wheel(c,512,g-190,30,t*3); fo(c,rr(380,g-140,560,g-126,4),0xFF7A80A6,5)
        jar(c,690,g-128,.45,.9); p=pose(hx=-10,hy=-112,lean=14,head=6,fx=100,bx=76,hfx=112,hfy=58+8*math.sin(t*22),hbx=104,hby=62-8*math.sin(t*22)); trey(c,230,g+70,p,eye='closed' if 2.0<t<2.35 else 'open',t=t); fo(c,rr(160,g-30,280,g-12,6),0xFF6B4528); [c.drawLine(a,g-12,a,g+70,S(INK,16)) for a in(176,264)]
        glow(c,480,g-190,380,0xFFA8E4FF,.5); wheel(c,880,g+16,60,.3); wrench(c,980,g+40,70)
    frame(c,top,bot,'1 YEAR',t); LBL(c,'VIP TABLE',1,0xFFFF9AE0,t-.3,84); pill(c,neg(lp(-30000,-41000,ss(.3,3,t))),1,t-.1,RED,850); LBL(c,'NEW SKILL',0,GOLD,t-.3,84); pill(c,'SAVED $3,000',0,t-.1,GRN,820)
def d4(c,t):
    def top():
        def f():
            room(c,TG,t,.25,'dusk',1,capon=True,clock='8:00',ring=(t%1)<.55)
            fo(c,rr(600,TG-460,1010,TG-220,10),0xFF1C1E34,9); sbox(c,150,TG+30,160,90,0xFFE0564A,'SHOES')
            trey(c,430,TG+20,kf(t,[(0,STAND),(.6,STAND),(1.1,DUCK)]) if t<2.4 else DUCK,eye='wide' if t<2.2 else 'closed',hat=False,glass=0,chain=1,t=1); lux(c,.3)
            R=random.Random(3)
            for i in range(44):
                v=(t-.15-i*.075)/.45
                if v>0:
                    x=R.uniform(60,1040); y=lp(-60,TG+45-R.uniform(0,130)*math.exp(-((x-430)/260)**2),cl(v)**1.6); c.save(); c.translate(x,y); c.rotate(R.uniform(-25,25)+(1-cl(v))*200); fo(c,P([(-46,-28),(46,-28),(46,28),(-46,28)],True),WHT,5); c.drawPath(P([(-44,-26),(0,6),(44,-26)]),S(0xFFE0463C if i%3 else INK,4)); c.restore()
        cold(c,f,.3+.4*ss(0,3,t))
    def bot():
        def f():
            tn=street(c,'day',540,960,1,t,lit=0,mp=(800,1010,50),sun=True)
            fo(c,rr(70,G-330,330,G-210,10),0xFFB07A48); [c.drawLine(a,G-210,a,G+30,S(INK,20)) for a in(110,290)]; text(c,'BIKE FIX',200,G-272,58,WHT,ow=0); text(c,'$10',200,G-222,50,GOLD,ow=8)
            if t<2.1:
                bike(c,600,G+90,t*8,0xFFE884B4); trey(c,370,G+96,pose(hx=-24,hy=-92,lean=34,head=12,fx=44,bx=-44,hfx=108+10*math.sin(t*18),hfy=46+12*math.cos(t*18),hbx=80,hby=70),eye='mad',tint=tn,t=1); wrench(c,505,G-55,60+40*math.sin(t*18),.9); person(c,6,880,G+90,pose(hfx=60,hfy=60),face=-1,eye='open',t=t)
            else:
                v=t-2.1; trey(c,370,G+96-26*abs(math.sin(v*8)),CHEER,eye='happy',tint=tn,t=1); x=600+max(0,v-.3)*150+900*max(0,v-.3)**2
                rider(c,x,G+90,t,18,who=6,eye='happy')
                if v>.4: [c.drawLine(x-260-j*30,G-120+j*60,x-150-j*30,G-120+j*60,S(al(WHT,.85),8)) for j in range(4)]; smoke(c,620,G+88,2.45,2.7,t,r=30,spread=110,n=9,life=.9)
                pops(c,t,400,G-330,['+$10','heart'],3,50,2.1,120)
            c.restore()
        seg(c,630,f)
        bubble(c,'WOOOO!',860,275,back((t-2.45)/.2) if t>2.45 else 0,64,40)
    frame(c,top,bot,'2 YEARS',t); LBL(c,'BILLS',1,0xFFFFB0A8,t-.3,84); pill(c,neg(lp(-41000,-48000,ss(.3,3,t))),1,t-.1,RED,850); LBL(c,'1ST CLIENT',0,GOLD,t-.3,84); pill(c,'SAVED $8,000',0,t-.1,GRN,820)
def tow(c,x,y,t):
    c.save(); c.translate(x,y); fo(c,rr(-40,-90,330,-34,8),0xFF7A80A6); q=skia.Path(); q.moveTo(140,-60); q.lineTo(140,-230); q.lineTo(250,-230); q.lineTo(310,-140); q.lineTo(345,-130); q.lineTo(345,-40); q.lineTo(140,-40); q.close(); fo(c,q,GOLD,8); fo(c,P([(165,-210),(240,-210),(282,-142),(165,-142)],True),0xFF9FE0FF,6); text(c,'TOW',230,-66,62,INK,ow=0)
    fo(c,rr(170,-256,220,-232,6),0xFFFF3B3B if (t*5)%1<.5 else 0xFFFFB24A,5); glow(c,195,-244,150,0xFFFF6A3A,.6 if (t*5)%1<.5 else .2)
    c.drawLine(100,-70,-50,-230,S(INK,26)); c.drawLine(100,-70,-50,-230,S(0xFFB4BCD6,13)); c.drawLine(-50,-230,-60,-130,S(INK,6))
    for w in(20,260): c.drawCircle(w,-34,46,F(0xFF22243C)); c.drawCircle(w,-34,46,S(INK,8)); c.drawCircle(w,-34,19,F(0xFFD5D8EA)); an=x/46; c.drawLine(w,-34,w+16*math.cos(an),-34+16*math.sin(an),S(INK,6))
    c.restore()
def staff(c,i,x,y,p,**k):
    o=(L.TEAL,L.TEALD); L.TEAL,L.TEALD=PAL[i][:2]; trey(c,x,y,p,**k); L.TEAL,L.TEALD=o
def d5(c,t):
    def top():
        def f():
            def g():
                cx=540+lp(0,520,ss(1.2,4.6,t)); street(c,'night',cx,960,1,t,lit=.4,mp=None); ox=cx-540; lamp(c,900,True)
                X=420+max(0,t-1.2)**1.7*170
                c.save(); c.translate(X-20,G+225); c.rotate(-9*ss(.3,1.0,t)); car(c,0,0,t,False); c.restore(); tow(c,X+390,G+232,t)
                if t<1.3: trey(c,130,G+90,pose(hfx=112,hfy=-40,hbx=-60,hby=-90),eye='wide',hat=False,chain=1,t=1)
                elif t<3.7: q=t-1.3; trey(c,130+q*250,G+100,{**walk(q*15,1),'hfx':118,'hfy':-10,'nof':0},eye='wide',hat=False,chain=1,t=1)
                else: x=130+2.4*250; p=kf(t,[(3.7,walk(36,1)),(4.0,pose(hx=-20,hy=-60,lean=30,head=24,fx=60,bx=-70,hfx=60,hfy=100,hbx=50,hby=100))]); trey(c,x,G+100,p,eye='sad',hat=False,chain=1,t=1)
                c.restore()
            seg(c,620,g)
        cold(c,f,.35)
    def bot():
        def f():
            street(c,'day',540,960,1,t,lit=0,mp=None); y=G
            fo(c,P([(40,y-470),(1040,y-470),(1040,y),(40,y)],True),0xFF2F7F86,9); awning(c,50,1030,y-330,48,14); text(c,"TREY'S BIKES",540,y-346,86,WHT,ow=18)
            for a,b in((80,420),(660,1000)): fo(c,P([(a,y-250),(b,y-250),(b,y-20),(a,y-20)],True),0xFFFFE2A0,8); bike(c,(a+b)/2,y-34,0,[ORG,0xFF8B6BE0][a>500],s=1.0)
            fo(c,P([(450,y-250),(630,y-250),(630,y),(450,y)],True),0xFF9FD8F0,8)
            k=t*1.6
            for j,(i,sp,off) in enumerate(((0,230,-200),(4,260,-900))): xx=off+t*sp*1.6; rider(c,xx,y+130,t+j,9,who=i,eye='happy')
            staff(c,1,250,y+62,CHEER if int(t*2)%2 else STAND,eye='happy',t=t); staff(c,2,840,y+62,CHEER if int(t*2+1)%2 else STAND,face=-1,eye='happy',t=t+1)
            person(c,6,680,y+70,pose(hfx=70,hfy=-40),face=-1,eye='happy',t=t)
            trey(c,520,y+76-20*abs(math.sin(t*7)),CHEER,eye='happy',t=1); c.restore()
        seg(c,640,f)
    frame(c,top,bot,'4 YEARS',t); tx=130+(0 if t<1.3 else min(t-1.3,2.4)*250)-lp(0,520,ss(1.2,4.6,t)); bubble(c,'MY CAR!!',tx+270,390 if t<3.8 else 440,back((t-.4)/.2) if t>.4 else 0,60,-150); LBL(c,'REPO MAN',1,0xFFFFB0A8,t-.3,84); pill(c,neg(-52000),1,t-.1,RED,850); LBL(c,'HIS OWN SHOP',0,GOLD,t-.3,80); pill(c,money(roll(8000,95000,ss(.3,4,t))),0,t-.1,GRN,850)
def darkroom(c,t,cand=True):
    c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xFF5A64A0,skia.BlendMode.kModulate))); room(c,TG,t,0,'night',3,capon=True,clock=''); sbox(c,160,TG+36,160,90,0xFFE0564A,'SHOES'); c.restore()
    if cand: fl=.9+.1*math.sin(t*19); fo(c,rr(500,TG-150,530,TG-104,4),0xFFF6F0DC,5); c.drawOval(skia.Rect(505,TG-186,525,TG-150),F(0xFFFFB24A)); glow(c,515,TG-170,420*fl,0xFFFFB24A,.45)
SAD={**SITB,'hfx':40,'hfy':90,'hbx':34,'hby':90,'head':24,'lean':20}
def d6(c,t):
    def top(): darkroom(c,t); trey(c,700,TG+6,SAD,face=-1,eye='sad',hat=False,chain=0,bg=1,t=1,bags=1,tint=0xFFC8B8C8)
    def bot():
        g=BG; c.drawRect(skia.Rect(0,-20,W,g+40),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,g)],SKY['dawn']))); glow(c,160,g-60,420,0xFFFFF0B0,.7); c.drawCircle(160,g-60,80,F(0xFFFFF1B8)); cloud(c,180+t*14,180,.8,0xFFFFE6DC,.7); cloud(c,900+t*10,130,.7,0xFFFFE6DC,.7)
        fo(c,P([(-20,g),(1100,g),(1100,1200),(-20,1200)],True),0xFF3FA872); fo(c,P([(650,g+4),(790,g+4),(900,1000),(560,1000)],True),0xFFD9C2A0,6)
        fo(c,P([(430,g-270),(1000,g-270),(1000,g+6),(430,g+6)],True),0xFFFFF3E2,9); fo(c,P([(380,g-262),(715,g-480),(1050,g-262)],True),ORGD,9); fo(c,P([(870,g-470),(930,g-470),(930,g-330),(870,g-370)],True),0xFF9A5B4A,7)
        fo(c,P([(660,g-190),(780,g-190),(780,g+6),(660,g+6)],True),TEAL,8); c.drawCircle(758,g-90,8,F(GOLD))
        for a in(480,840): fo(c,P([(a,g-190),(a+120,g-190),(a+120,g-80),(a,g-80)],True),0xFFFFDF96,8); c.drawLine(a+60,g-190,a+60,g-80,S(INK,6))
        c.drawLine(330,g+60,330,g-150,S(INK,18)); fo(c,rr(230,g-190,430,g-90,8),0xFFE0463C); text(c,'SOLD',330,g-116,76,WHT,ow=0)
        bike(c,930,g+120,0,0xFF4E8BE0); p=pose(hfx=104,hfy=-92,hbx=-66,hby=-112); y=g+130-30*abs(math.sin(t*7)); trey(c,560,y,p,eye='happy',t=1); h=hand(560,y,p); c.drawCircle(h[0]+8,h[1]-30,15,S(INK,16)); c.drawCircle(h[0]+8,h[1]-30,15,S(GOLD,8)); c.drawLine(h[0]+8,h[1]-46,h[0]+8,h[1]-92,S(INK,17)); c.drawLine(h[0]+8,h[1]-46,h[0]+8,h[1]-92,S(GOLD,9)); c.drawLine(h[0]+8,h[1]-86,h[0]+24,h[1]-86,S(GOLD,8))
    frame(c,top,bot,'5 YEARS',t); excuse(c,'BUT I LOOKED RICH...',t+.1,720,440,40); pill(c,neg(-52000),1,t-.1,RED,300); LBL(c,'HIS OWN HOUSE',0,GOLD,t-.2,80)
def d7(c,t):
    HX=360; C=3.5; warm=cl((t-C)/.9); wv=1-(1-warm)**2; op=ss(1.25,1.5,t)
    kn=0
    for a in(.7,1.0): kn+=13*math.exp(-14*(t-a))*math.cos(50*(t-a)) if t>a else 0
    coin=5.0
    def top():
        darkroom(c,t)
        if op>0: c.drawPath(P([(HX-90,TG+90),(HX+90,TG+90),(HX+300,-100),(HX-300,-100)],True),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,TG),(0,200)],[al(0xFFFFE0A0,.5*op*(1-warm)),0])))
        if warm>0:
            q=skia.Path().addCircle(HX+90,TG-80,1400*wv); c.save(); c.clipPath(q,skia.ClipOp.kIntersect,True); room(c,TG,t,1,'dawn',0,0,capon=True,clock='6:00'); jar(c,845,TG-400,.0 if t<coin+.25 else .16,.75) if 0 else None; c.restore()
        if t>4.45: k=back((t-4.45)/.25); fo(c,rr(740,TG-30,890,TG+60,6),0xFFA8683A); jar(c,815,TG-30,0 if t<coin+.3 else .14,max(.01,k))
        if t<1.2: trey(c,700,TG+6,{**SAD,'head':24} if t<.75 else {**SAD,'head':10},face=-1,eye='sad' if t<.75 else 'wide',hat=False,bg=1,t=1,bags=1,tint=0xFFC8B8C8)
        elif t<2.3: trey(c,700,TG+6,{**SAD,'head':8,'lean':4},face=-1,eye='wide',hat=False,bg=1,t=1,bags=1)
        elif t<2.8: v=(t-2.3)/.5; trey(c,lp(690,590,v),TG+10,walk(v*7),face=-1,eye='wide',hat=False,t=1,bags=1)
        elif t<4.1: p=kf(t,[(2.8,STAND),(3.1,STAND),(3.45,pose(hfx=104,hfy=14,lean=8))]); trey(c,590,TG+10,p,face=-1,eye='wide' if t<C else 'happy',hat=t>3.85,t=1,bags=t<C); h=hand(590,TG+10,p,-1); (wrench(c,h[0]-4,h[1]-20,10) if t>C else None)
        else:
            p=kf(t,[(4.1,pose(hfx=60,hfy=-22)),(4.7,pose(hfx=60,hfy=-22)),(4.95,pose(hfx=128,hfy=-24,lean=12,head=8)),(5.35,pose(hfx=128,hfy=-24,lean=12,head=8)),(5.6,CHEER)]); trey(c,640,TG+14-(20*abs(math.sin(t*7)) if t>5.7 else 0),p,eye='open' if t<5.4 else 'happy',t=1)
        if coin<t<coin+.3: v=(t-coin)/.3; c.drawCircle(815,lp(TG-250,TG-60,v*v),15,F(GOLD)); c.drawCircle(815,lp(TG-250,TG-60,v*v),15,S(INK,5))
    def bot():
        room(c,BG,t,1,'dawn',tidy=4.6,capon=True,clock='6:00')
    frame(c,top,bot,None,9,shy=kn)
    if op>0: c.drawRect(skia.Rect(HX-92*op,936,HX+92*op,988),F(0xFFFFE0A0)); c.drawLine(HX-92*op,934,HX-92*op,990,S(INK,9)); c.drawLine(HX+92*op,934,HX+92*op,990,S(INK,9)); c.save(); c.translate(HX-92,936); c.rotate(-112*op); c.drawRect(skia.Rect(0,-13,184,13),F(WHT)); c.drawRect(skia.Rect(0,-13,184,13),S(INK,9)); c.restore()
    # ladder
    ly=lp(2100,850,back((t-.95)/.4)) if t>.95 else 2100
    if t>.95:
        for X in(HX-58,HX+58): c.drawLine(X,ly,X,1740,S(INK,24)); c.drawLine(X,ly,X,1740,S(0xFFA8683A,12))
        yy=1700
        while yy>ly+20: c.drawLine(HX-52,yy,HX+52,yy,S(INK,20)); c.drawLine(HX-52,yy,HX+52,yy,S(0xFFC99A62,10)); yy-=74
    c.save()
    if op<=0: c.clipRect(skia.Rect(0,986,W,H))
    if t<1.35:
        j=sum(110*max(0,1-((t-a)/.15)**2) for a in(.7,1.0)); trey(c,HX-10,1735-j,pose(head=-24,hfx=40,hfy=-132) if t<1.1 else STAND,eye='open',t=1)
    elif t<2.25:
        v=(t-1.35)/.9; w=t*16; trey(c,HX-6,lp(1735,1075,v),pose(fx=16,bx=-8,fy=-30-26*math.sin(w),by=-30+26*math.sin(w),hfx=52,hfy=-60+40*math.sin(w),hbx=40,hby=-60-40*math.sin(w),hy=-160,head=-14),eye='mad',bg=1,t=1)
    else:
        G1=pose(hfx=116,hfy=24,lean=8,hbx=20,hby=100); p=kf(t,[(2.25,pose(hbx=20,hby=100)),(2.5,G1),(3.55,G1),(3.8,CHEER)]); trey(c,HX-6,1075,p,eye='open' if t<C else 'happy',bg=1,t=1); h=hand(HX-6,1075,p); (wrench(c,h[0]+6,h[1]-20,10) if 2.4<t<=C else None)
    c.restore()
    if t>C:
        a=1-cl((t-C)/.5); glow(c,470,800,600,0xFFFFE9A8,a)
        for j in range(12): an=j*.5236; r0=60+420*(t-C); c.drawLine(475+math.cos(an)*r0,790+math.sin(an)*r0,475+math.cos(an)*(r0+60),790+math.sin(an)*(r0+60),S(al(GOLD,a),12))
    bubble(c,'NEED A JOB?',262,600,back((t-2.45)/.2)*(1-cl((t-3.9)/.15)) if t>2.45 else 0,72,70)
    if t>5.3: pops(c,t,815,TG-170,['+$10'],1,1,5.3,110); confetti(c,(t-5.3)*1.2+.9,9,60)
    if 4.6<t<6.2: text(c,"DON'T FAKE IT.",540,340,165,ow=44,sc=max(.01,back((t-4.6)/.22)),rot=-2)
    if t>=6.2: s=max(.01,back((t-6.2)/.25))*(1+.015*math.sin(t*4)); text(c,'BUILD IT.',540,360,250,ORG,ow=54,sc=s,rot=-2)
SC=[(d0,4),(d1,4),(d2,4),(d3,4),(d4,4),(d5,5),(d6,3),(d7,9)]
