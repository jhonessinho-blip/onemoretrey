import spot; spot.load('chain')
from spot import *
RD=0xFFFF8A6A; GRY=0xFF6A7192; NV=0xFF0B0D16
def cue(s,i=0): return [a for a,b,x in spot.CAP if s in x][i]
def rc(x0,y0,x1,y1,r=6): return rbox(x0,y0,x1,y1,r)
def pop_(t,q,d=.28): return back(cl((t-q)/d)) if t>q else 0
def bump(t,q,k=.12): return 1+k*max(0,1-abs(t-q-.1)/.15)
BAL=[1000.]; INT=[]
for _ in range(26): i=BAL[-1]*.02; INT.append(i); BAL.append(max(0,BAL[-1]+i-50))
def R_(b): return 150*(max(0,b)/1000)**.5      # ball radius from the balance (area = debt)
def bill(c,x,y,s=1,rot=0,lab='$20',col=GRN,a=1):
    if s<=.01 or a<=0: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); r=rc(-62,-32,62,32,7)
    c.drawPath(r,gs(col,6,9,.5*a)); c.drawPath(r,F(al(0xFF10532F if col==GRN else 0xFF5A3A12,a))); c.drawPath(r,S(al(col,a),3.5)); txt(c,lab,0,14,38,WH,TB,a=a); c.restore()
def ball(c,x,y,r,t,lab=None,chew=0,open_=0,hurt=0,crack=0,a=1,look=-1):
    """iron ball with a hungry face; (x,y) = centre"""
    if r<3: return
    c.save(); c.translate(x+hurt*9*math.sin(t*70),y); s=r/150; c.scale(s,s)
    if a<1: c.saveLayerAlpha(None,int(255*cl(a)))
    c.drawCircle(0,0,150,gs(RD,10,20,.55)); c.drawCircle(0,0,150,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((-50,-60),230,[0xFF3A4058,0xFF151927,0xFF0A0C14],[0,.55,1]))); c.drawCircle(0,0,150,S(RD,5))
    for sg in(-1,1):   # eyes
        ex=sg*48; bl=.15 if (t*.6)%1<.04 or hurt>.3 else 1
        c.drawOval(skia.Rect(ex-22,-74-22*bl,ex+22,-74+22*bl),F(0xFFFFD9A0)); 
        if bl==1: c.drawCircle(ex+look*8,-70,9,F(0xFF05060A))
        c.drawLine(ex-sg*26,-88,ex+sg*26,-108,S(RD,8))
    o=max(open_,chew*(.5+.5*math.sin(t*22))); h=8+44*o; m=rc(-84,40-h*.35,84,40+h,16); c.drawPath(m,F(0xFF05060A)); c.drawPath(m,S(RD,4))
    c.save(); c.clipPath(m,skia.ClipOp.kIntersect,True)
    for k in range(-3,4):
        X=k*26; c.drawPath(P([(X-13,38-h*.35),(X+13,38-h*.35),(X,38-h*.35+20)],True),F(WH)); c.drawPath(P([(X-13,42+h),(X+13,42+h),(X,42+h-20)],True),F(WH))
    c.restore()
    if crack>0:
        for pts in([(60,-140),(40,-100),(74,-60),(50,-20),(80,10)],[(-130,70),(-95,60),(-100,20),(-70,0)],[(130,60),(100,84),(106,120)]):
            n=max(2,int(len(pts)*cl(crack)+.5)); c.drawPath(P(pts[:n]),gs(GRN,9,7,.9)); c.drawPath(P(pts[:n]),S(0xFFBFFFD8,4))
    if a<1: c.restore()
    c.restore()
    if lab: txt(c,lab,x,y-r-34,max(40,58*min(1,s+.25)),RD,TB,glow=8,a=a)
def chain(c,x0,y0,x1,y1,t,sag=26,a=1,col=0xFF9AA2C0):
    n=max(2,int(math.hypot(x1-x0,y1-y0)/25))
    for i in range(n+1):
        k=i/n; x=lp(x0,x1,k); y=min(FL-7,lp(y0,y1,k)+sag*4*k*(1-k)); w=15 if i%2==0 else 9; h=8 if i%2==0 else 4
        c.drawOval(skia.Rect(x-w,y-h,x+w,y+h),S(al(col,a),4.5))
def man(c,x,t,arms=(None,None),s=1.2,cuff=1,**k):
    fig(c,x,FL,*arms,s=s,t=t,sub=False,**k)
    if cuff: r=rc(x-46*s,FL-26*s,x+46*s,FL-8*s,6); c.drawPath(r,F(0xFF2A3048)); c.drawPath(r,S(0xFF9AA2C0,4))
PULL=lambda t:(((-30,8),(-62,-4+3*math.sin(t*8))),((-26,16),(-58,16+3*math.sin(t*8))))
SAD=(((-20,-34),(-8,-80)),((20,-34),(8,-80)))
def phone1(c,x,y,s,t,dead=0,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); r=rc(-92,-170,92,170,26); col=GRY if dead else GL2
    c.drawPath(r,gs(col,10,18,.3 if dead else .8)); c.drawPath(r,F(0xFF07080E)); c.drawPath(r,S(col,6)); c.drawPath(rc(-26,-156,26,-144,6),F(col))
    if not dead:
        c.drawPath(rc(-76,-130,76,146,14),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,-130),(0,146)],[0xFF3A4FA0,0xFF8A5AB0])))
        for j in range(9): c.drawPath(rc(-62+(j%3)*44,-70+(j//3)*52,-26+(j%3)*44,-34+(j//3)*52,9),F(al(WH,.55+.4*math.sin(t*4+j))))
    else:
        for p in([(-80,-60),(-30,-30),(10,-70),(60,-20),(92,-40)],[(-30,-30),(-44,40),(-10,90),(-30,166)],[(60,-20),(40,50),(80,110)],[(-44,40),(-90,60)],[(10,-70),(0,-166)]): c.drawPath(P(p),S(GRY,4))
        for sg in(-1,1): X=sg*34; c.drawLine(X-12,2,X+12,26,S(RD,6)); c.drawLine(X+12,2,X-12,26,S(RD,6))
    c.restore()
def card(c,x,y,s,rot=0,col=GLD):
    if s<=.01: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); r=rc(-130,-80,130,80,16); c.drawPath(r,gs(col,8,14,.6)); c.drawPath(r,F(0xFF1A1E30)); c.drawPath(r,S(col,5)); c.drawPath(rc(-104,-34,-58,2,6),F(GL2)); txt(c,'CREDIT',62,-34,30,WH,TX)
    for j in range(4): [c.drawCircle(-98+j*56+q*10,36,3.5,F(WH)) for q in range(4)]
    c.restore()
def feed(c,t,k0,per,n,x0,y0,x1,y1,lab='$20',col=GRN,d=.5):
    """n bills flying one after another; returns how many were eaten"""
    e=0
    for j in range(n):
        v=(t-k0-j*per)/d
        if 0<v<1: bill(c,lp(x0,x1,v),lp(y0,y1,v)-120*arc(v),lp(.9,.35,v**3),v*200*(1 if j%2 else -1),lab,col)
        if v>=1: e+=1
    return e
BX,BY=770,FL-150
def note(c,a=1): txt(c,'Example: 2% interest a month, no new spending',540,1292,27,0xFF9AA2C0,TM,a=a)
def sA(c,t):
    q=cue('still owes')-.08; on=t>q; k=ss(.25,1.95,t); paid=int(k*50)*20
    bg(c,t,wide=1.25,power=1 if not on else .75); head(c,'HE PAID BACK' if not on else 'HE STILL OWES',f'${paid:,}' if not on else '$1,000',col=GRN if not on else RD,sc=bump(t,2.0) if not on else bump(t,q,.2))
    x=330 if not on else 330-10*math.sin((t-q)*6)
    chain(c,x+50,FL-20,BX-140,BY+90,t); ball(c,BX,BY,150,t,'$1,000' if on else None,chew=1-on,open_=.5+.3*math.sin(t*5) if on else 0)
    man(c,x,t,(None,((30,-24),(70,-50+12*math.sin(t*20)))) if not on else SAD,look=.5 if not on else 0)
    if not on: feed(c,t,-.35,.16,13,x+90,FL-150,BX-40,BY+40)
def sB(c,t):
    k=T(1); q=cue('new phone')-.1; q2=cue('credit card')-.1; bg(c,t,wide=1); head(c,'IT STARTED WITH','A NEW PHONE' if t<q2 else 'ON CREDIT',col=GL2,sc=bump(t,q2))
    b=pop_(t,k-.1,.4); y=830+12*math.sin(t*3)
    for j in range(14):
        an=j*.4488+t*.4; c.drawLine(620+215*math.cos(an),y+255*math.sin(an),620+(255+18*math.sin(t*6+j))*math.cos(an),y+(300+18*math.sin(t*6+j))*math.sin(an),S(al(GL2,.7*cl(b)),5))
    phone1(c,620,y,1.15*b+.001,t); pr=pop_(t,q+.25); 
    if pr: c.save(); c.translate(880,690); c.rotate(8*math.sin(t*3)); c.scale(pr,pr); r=rc(-95,-42,95,42,12); c.drawPath(r,F(0xFF0F2A1C)); c.drawPath(r,S(GRN,4)); txt(c,'$1,000',0,18,50,WH,TB); c.restore()
    man(c,330,t,(None,((34,-40),(92,-96))) if t<q2 else (None,((34,-26),(74,-70))),cuff=0,look=.7)
    if t>q2: v=ss(q2,q2+.3,t); card(c,lp(330,470,v),lp(1060,1000,v)+6*math.sin(t*9),.85*v,lp(-40,-10,v))
def sC(c,t):
    k=T(2); q=cue('twenty dollars')-.08; e=cue('Easy')-.05; bg(c,t,wide=1.15); head(c,'THE PAYMENT: ONLY','$20 A MONTH',col=GRN,sc=bump(t,q))
    c.save(); c.translate(700,800); z=pop_(t,k-.1); c.scale(z+.001,z+.001); r=rc(-170,-150,170,150,18); c.drawPath(r,gs(GLD,8,14,.5)); c.drawPath(r,F(NV)); c.drawPath(r,S(GLD,5)); c.save(); c.clipPath(r,skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect(-170,-150,170,-88),F(0xFF6B4A1C)); c.restore(); txt(c,'EVERY MONTH',0,-106,34,WH,TX,sp=2)
    for j in range(20):
        x,y=-128+(j%5)*64,-52+(j//5)*50; on=j==7; c.drawCircle(x,y,7,F(al(GRY,.5+.4*math.sin(t*5-j*.5))) if not on else F(GRN))
        if on and t>q: c.drawCircle(x,y,24+3*math.sin(t*8),S(GRN,5))
    c.restore()
    man(c,330,t,(None,((30,-30),(56,-84))) if t<e else UP(t),cuff=0,look=.6); 
    if t<e: bill(c,478,985+6*math.sin(t*6),pop_(t,q),-6+4*math.sin(t*5))
    else: v=cl((t-e)/.45); bill(c,lp(478,700,v),lp(985,800,v)-90*arc(v),lp(1,.75,v),v*360)
def sD(c,t):
    k=T(3); q=cue('two percent')-.08; q2=cue('twenty dollars.*')-.08; bg(c,t,540,1.15,.85); head(c,'THE CARD CHARGES' if t<q2 else 'INTEREST EVERY MONTH',('2% A MONTH' if t>q else 'INTEREST') if t<q2 else '$20',col=RD,sc=bump(t,q if t<q2 else q2,.16))
    d=cl((t-k+.1)/.4); by=lp(300,BY,d*d); hit=max(0,1-abs(t-k-.34)/.2); ball(c,BX,by,150,t,'DEBT $1,000' if d>=1 else None,open_=.35+.3*math.sin(t*4) if t<q2 else .8)
    if d>=1:
        chain(c,330+50,FL-20,BX-140,BY+90,t)
        for j in range(8): z=cl((t-k-.3)/.6); c.drawCircle(BX+(j-3.5)*60*(1+z),FL-20*arc(z)-4,10*(1-z)+.1,S(al(GL2,1-z),3))
    man(c,330,t,(((-26,-34),(-36,-96)),((26,-34),(36,-96))) if t<k+1 else ((None),((26,-20),(50,-50))),cuff=d>=1,look=.6)
    b=pop_(t,q)
    if b and t<q2+.0:
        c.save(); c.translate(400,760); c.scale(b,b); c.rotate(4*math.sin(t*3)); c.drawCircle(0,0,105,gs(RD,8,14,.6)); c.drawCircle(0,0,105,F(0xFF2A0F0C)); c.drawCircle(0,0,105,S(RD,5)); txt(c,'2%',0,32,92,WH,TB); c.restore()
    if t>q: note(c,cl((t-q)/.3))
    if t>=q2:
        z=pop_(t,q2); txt(c,'$1,000 × 2% = $20',400,720,48,WH,TX,a=cl(z)); bill(c,400,810+8*math.sin(t*5),1.25*z,0,'$20',RD)
def dbar(c,x,t,f,lab,col=RD):
    y0,y1=1110,700; c.drawPath(rc(x-34,y1,x+34,y0,10),F(NV)); yy=lp(y0,y1,f); c.drawPath(rc(x-34,yy,x+34,y0,10),F(al(col,.55))); c.drawPath(rc(x-34,y1,x+34,y0,10),S(GRY,4)); c.drawLine(x-50,yy,x+50,yy,gs(col,8,7,.9)); c.drawLine(x-50,yy,x+50,yy,S(WH,4)); txt(c,lab,x,yy-22,34,WH,TX)
def sE(c,t):
    k=T(4); q=cue('never moved')-.1; n=1+int(cl((t-k)/(T(5)-k))*6); bg(c,t,wide=1.25,power=.85); head(c,f'AFTER PAYMENT {n}','STILL $1,000',col=RD,sc=bump(t,q,.15))
    chain(c,300+50,FL-20,BX-140,BY+90,t); ball(c,BX,BY,150,t,'$1,000',chew=1); feed(c,t,k-.3,.42,9,380,FL-150,BX-20,BY+45); man(c,300,t,(None,((30,-24),(74,-44+16*math.sin(t*15)))),look=.5)
    z=1 if t<q else 1+.05*math.sin(t*16); c.save(); c.translate(BX,BY-205); c.scale(z,z); c.restore()
def sF(c,t):
    k=T(5); n=int(cl((t-k+.1)/1.25)*50+.01); q=cue('gone')-.08; bg(c,t,wide=1.25,power=.85); head(c,f'{n} MONTHS  ×  $20',f'${n*20:,}' if t<q else 'GONE',col=GL2 if t<q else RD,sc=bump(t,q,.2))
    for j in range(50):
        x,y=540+(j%10-4.5)*74,600+(j//10)*70; on=j<n; r=rc(x-31,y-28,x+31,y+28,7); g=cl((t-q-.012*(j%10)*3)/.35); 
        if on: c.drawPath(r,F(al(mix(0xFF10532F,0xFF2A0F0C,g),1))); c.drawPath(r,S(mix(GRN,RD,g),3)); txt(c,'$20' if g<.5 else '×',x,y+(9 if g<.5 else 11),25 if g<.5 else 36,WH,TX)
        else: c.drawPath(r,S(0xFF2A3048,3))
    u=(t-k)*26; x=330+u; chain(c,x-46,FL-20,x-180+105-46,FL-60,t,sag=10) ; ball(c,x-190,FL-88,88,t,chew=.5,look=1); man(c,x,t,PULL(t),s=1.0,look=.4+.2*math.sin(t*8)); txt(c,'STILL $1,000',830,1160,40,RD,TX,a=cl((t-k-.3)/.2))
def sG(c,t):
    k=T(6); q=cue('*dead')-.1; q2=cue('The *debt* was')-.1; bg(c,t,wide=1.2,power=.75); head(c,'THE PHONE' if t<q2 else 'THE DEBT',('1% BATTERY' if t<q else 'DEAD') if t<q2 else 'STILL HUNGRY',col=GRY if t<q2 else RD,sc=bump(t,q if t<q2 else q2,.16))
    f=cl((t-q)/.35); fl=(1-.0) ; phone1(c,250,lp(860,FL-96,f*f),.85,t,dead=1 if t>q or int(t*9)%3==0 else 0,rot=lp(4*math.sin(t*20),90,f*f) if t>q else 4*math.sin(t*20))
    for j in range(5):
        if t>q+.35: z=(t*.6+j/5)%1; c.drawCircle(250+30*math.sin(j*2+t),FL-170-190*z,10+22*z,S(al(0xFF8E93A8,.7*(1-z)),3))
    s=1 if t<q2 else 1+.10*pop_(t,q2)+.02*math.sin(t*10); chain(c,490+46,FL-20,BX+30-140*s,BY+90,t,sag=10); ball(c,BX+30,FL-150*s,150*s,t,'$1,000',open_=0 if t<q2 else .6+.4*math.sin(t*8)); man(c,490,t,SAD if t>q else (((-28,-16),(-62,-20)),None),s=1.1,look=-.6 if t<q2 else .6)
def coin(c,x,y,s=1,sq=1,a=1):
    c.save(); c.translate(x,y); c.scale(s*max(.12,abs(sq)),s); c.drawCircle(0,0,40,gs(GLD,8,12,.7*a)); c.drawCircle(0,0,40,F(al(0xFF8A6220,a))); c.drawCircle(0,0,40,S(al(GL2,a),5)); txt(c,'$1',0,15,42,WH,TB,a=a); c.restore()
def sH(c,t):
    k=T(7); q=cue('one dollar')-.1; bg(c,t,540,1.15,1.15); a=t>q; n=int(cl((t-q-.35)/(T(8)-q-.75))*30+.01) if a else 0
    head(c,'THEN HE DID' if not a else f'DAY {max(1,n)}','ONE SMALL THING' if not a else '+$1 A DAY' if n<30 else '+$30 A MONTH',col=GRN if a else GL2,sc=bump(t,q,.18) if n<30 else .9)
    chain(c,300+50,FL-20,860-100,FL-60,t,sag=14); ball(c,860,FL-105,105,t,look=-1,open_=.1)
    if not a: z=pop_(t,cue('small thing')-.15); coin(c,400,980+8*math.sin(t*5),1.35*z+.001,math.cos(t*5))
    else:
        for j in range(30):
            x,y=540+(j%10-4.5)*80,640+(j//10)*92; 
            if j<n: coin(c,x,y,.82*min(1,1),1)
            else: c.drawCircle(x,y,32,S(0xFF3A4058,3))
        if n<30: v=((t-q)*9)%1; coin(c,lp(400,540+(n%10-4.5)*80,v),lp(1000,640+(n//10)*92,v),.8,math.cos(t*14))
    man(c,300,t,(None,((30,-30),(74,-78))) if n<30 else UP(t),look=.5)
def sI(c,t):
    k=T(8); q=cue('other thirty')-.1; h=cue('*hits*'); bg(c,t,540,1.25,1.05); hit=t>h; e=cl((t-h)/.4); hu=max(0,1-(t-h)/.5) if hit else 0
    head(c,'$20 FEEDS THE INTEREST' if t<q else '$30 HITS THE DEBT','$1,000' if not hit else f'${1000-30*e:,.0f}',col=RD if not hit else GRN,sc=bump(t,h,.2))
    r=lp(150,140,e); chain(c,300+50,FL-20,BX-r+12,FL-60,t); ball(c,BX,FL-r,r,t,None,chew=1 if k+.3<t<q else 0,open_=.7 if t<k+.3 else .2,hurt=hu,crack=e*.45)
    v=cl((t-k-.05)/.45); 
    if t<q:
        if v<1: bill(c,lp(380,BX-20,v),lp(1020,FL-100,v)-120*arc(v),lp(1.15,.4,v**3),v*200)
        txt(c,'INTEREST  $20',BX,800+6*math.sin(t*5),40,RD,TX,a=cl((v-.9)*10))
    else:
        w=cl((t-h+.22)/.24); z=pop_(t,q)
        if w<1: bill(c,lp(480,BX-130,w*w),lp(965+6*math.sin(t*8),FL-170,w),1.35*z,lp(-8,8,w),'$30')
        elif e<1:
            for j in range(14): an=j*.449+.2; d=60+260*e; c.drawLine(BX-120+d*.7*math.cos(an),FL-170+d*.7*math.sin(an)*.8,BX-120+d*math.cos(an),min(FL,FL-170+d*math.sin(an)*.8),S(al(GRN,1-e),6))
        if hit: txt(c,'−$30',BX,870-70*ss(h,h+.5,t),76,GRN,TB,glow=10,a=min(1,e*4))
    man(c,300,t,(None,((32,-22),(72,-50))) if t<q else (None,((34,-36),(84,-60))) if t<h-.2 else (None,((40,-10),(92,-14))) if t<h+.4 else UP(t),look=.5)
def sJ(c,t):
    k=T(9); q=cue('smaller')-.1; q2=cue('#bigger')-.1; bg(c,t,540,1.25,1.1); K=[k+.1,q,q2]
    # three columns: interest bar shrinks, hit bar grows (month 1, 2, 12)
    ms=(1,2,12); n=sum(t>x for x in (k-.1,q,q2)); m=ms[max(0,n-1)]; head(c,f'MONTH {m}: INTEREST ${INT[m-1]:.2f}',f'HIT ${50-INT[m-1]:.2f}',col=GRN,sc=bump(t,K[max(0,n-1)],.1))
    for i,mm in enumerate(ms):
        x=250+i*290-0; g=pop_(t,(k-.1,q,q2)[i],.35); I=INT[mm-1]
        if g<=0: 
            c.drawPath(rc(x-95,620,x+95,1000,12),S(0xFF20253A,3)); txt(c,'?',x,830,70,0xFF2F3650,TX); continue
        H_=380*g; y0=1000; yi=H_*I/50; r1=rc(x-95,y0-yi+2,x+95,y0,8); r2=rc(x-95,y0-H_,x+95,y0-yi-4,8)
        c.drawPath(r2,gs(GRN,7,11,.7 if i==n-1 else .2)); c.drawPath(r2,F(0xFF10532F)); c.drawPath(r2,S(GRN,4)); c.drawPath(r1,F(0xFF3A1712)); c.drawPath(r1,S(RD,4))
        if g>.9: txt(c,f'${50-I:.2f}',x,y0-yi-(H_-yi)/2+2,42,WH,TB); txt(c,'HITS DEBT',x,y0-yi-(H_-yi)/2+36,22,0xFFBFFFD8,TX); txt(c,f'${I:.2f}',x,y0-yi/2+6,36,WH,TB); txt(c,'INTEREST',x,y0-yi/2+32,20,0xFFFFC9B8,TX)
        txt(c,f'MONTH {mm}',x,1042,28,GL2,TX)
    b=BAL[m]; r=R_(b)*.62; X=830; chain(c,300+30,FL-16,X-r+8,FL-r*.5,t,sag=8); ball(c,X,FL-r,r,t,None,hurt=max(0,1-(t-K[n-1])/.4) if n else 0,crack=.35+.2*n); man(c,290,t,(None,((34,-20),(74,-30+16*math.sin(t*14)))),s=.62,look=.5)
def sK(c,t):
    k=T(10); q=cue('#Twenty-six#')-.1; br=cue('broke the chain')+.05
    try: _sK(c,t,k,q,br)
    finally: note(c)
def _sK(c,t,k,q,br):
    if t<q:
        bg(c,t,wide=1.25,power=.6); head(c,'50 MONTHS AT $20','$1,000 LEFT',col=RD); u=t-k; x=440; chain(c,x+46,FL-20,BX-140,BY+90,t); ball(c,BX,BY,150,t,None,open_=.3+.3*math.sin(t*6))
        for j in range(5): z=(t*1.6+j/5)%1; X=lp(330,90,z); c.drawLine(X,FL+26,X+46,FL+26,S(al(GRY,arc(z)),6))
        man(c,x,t,(((-26,10),(-58,-6)),((-10,16),(30,10))),look=-.7)
    else:
        v=cl((t-q-.1)/(br-q-.25)); m=26*v; i=min(25,int(m)); b=lp(BAL[i],BAL[i+1],m-i) if v<1 else 0; done=t>br; z=cl((t-br)/.5); bg(c,t,wide=1.15+.15*done,power=1.1+.5*done*(1-z*.5)); head(c,f'MONTH {min(26,int(m)+(v<1))} AT $50',f'${b:,.0f} LEFT' if not done else 'PAID OFF',col=GRN,sc=bump(t,br,.25))
        x=420; r=max(34,R_(b)); X=720
        if not done: chain(c,x+50,FL-20,X-r+6,FL-r*.5,t,sag=12); ball(c,X,FL-r,r,t,None,hurt=.5,crack=.5+.6*v); feed(c,t,q,.14,12,x+70,FL-140,X-r*.5,FL-r*1.2,'$50')
        else:
            R=random.Random(4)
            for j in range(26):
                an=R.uniform(-3.1,.05); d=R.uniform(120,470)*ss(0,1,z); px,py=600+d*math.cos(an),FL-40+d*math.sin(an)*1.1+150*z*z; c.save(); c.translate(px,min(FL-8,py)); c.rotate(z*400+j*40); c.drawOval(skia.Rect(-15,-8,15,8),S(al(GL2 if j%2 else 0xFF9AA2C0,1-.75*z),5)); c.restore()
            if z<1: c.drawCircle(640,FL-60,60+420*z,S(al(GRN,1-z),10*(1-z)+1))
        man(c,x,t,(None,((34,-22),(78,-34+14*math.sin(t*18)))) if not done else UP(t),cuff=not done,look=.5*(not done))
def sL(c,t):
    k=T(11); q=cue('*Extra*')-.1; v=ss(q-.05,q+.35,t); bg(c,t,lp(280,760,v),.75,lp(.75,1.2,v)); head(c,'INTEREST' if t<q else 'EXTRA','KEEPS YOU PAYING' if t<q else 'SETS YOU FREE',col=RD if t<q else GRN,sc=.9*bump(t,q,.1))
    c.save(); c.saveLayerAlpha(None,int(255*lp(1,.35,v))); fig(c,160,FL,None,((30,-24),(66,-40+12*math.sin(t*16))),s=1.05,dark=True,sub=False,t=t); chain(c,200,FL-20,300,FL-50,t,sag=6); ball(c,385,FL-95,95,t,chew=1); feed(c,t,k-.5,.4,14,230,FL-130,370,FL-75,d=.45); c.restore(); c.restore()
    if v>0:
        R=random.Random(8)
        for i in range(12): z=(t*.45+R.random())%1; bill(c,560+i*38,lp(FL-60,600,z),.5,25*math.sin(t*2+i),'$50',GRN,a=v*arc(z)*.8)
    g=lp(.25,1,v); c.save(); c.saveLayerAlpha(None,int(255*g)); j=abs(math.sin((t-q)*5))*34*v; fig(c,770,FL-j,*(UP(t) if v>.3 else (None,None)),s=1.25,t=t,sub=False)
    for i,(x,dy) in enumerate(((640,0),(668,-3),(900,0),(930,-4),(955,0))): c.drawOval(skia.Rect(x-14,FL-14+dy,x+14,FL+2+dy),S(0xFF9AA2C0,4.5))
    c.restore(); c.restore()
def sM(c,t):
    k=T(12); q=cue('break first')-.05; bg(c,t,540,1.25,1.05); head(c,'WHICH DEBT WOULD YOU','BREAK FIRST?',col=GL2,sc=1+.014*math.sin(t*5)); s=int((t-k)*2.6)%3
    for i,(x,n,r) in enumerate(((210,'CARD',105),(870,'LOAN',120),(540,'PHONE',80))):
        sel=i==s; y=(FL-r) if i<2 else 760+10*math.sin(t*3)
        if i==2: chain(c,540,y+r+10,540,FL-225,t,sag=0) if 0 else [c.drawOval(skia.Rect(540-(6 if j%2 else 9),y+r+4+j*22,540+(6 if j%2 else 9),y+r+30+j*22),S(0xFF9AA2C0,4.5)) for j in range(9)]
        else: chain(c,540+(-50 if i==0 else 50),FL-20,x+(r-8)*(1 if i==0 else -1),y+r*.5,t,sag=8)
        if sel: c.drawCircle(x,y,r+20,gs(GRN,9,10,.9)); c.drawCircle(x,y,r+20,S(GRN,6))
        ball(c,x,y,r,t+i,None,open_=.4+.4*math.sin(t*6+i),hurt=.35*sel,look=(1,-1,0)[i],crack=.6*sel); txt(c,n,x,y-r-38,42,GRN if sel else WH,TX,glow=8 if sel else 0)
    man(c,540,t,(((-30,-20),(-70,-36)),((30,-20),(70,-36))) ,s=1.1,look=(-1,1,0)[s])
draw,SC=film([(0,sA),(T(1)-.15,sB),(T(2)-.12,sC),(T(3)-.15,sD),(T(4)-.12,sE),(T(5)-.15,sF),(T(6)-.12,sG),(T(7)-.25,sH),(T(8)-.15,sI),(T(9)-.12,sJ),(T(10)-.15,sK),(T(11)-.2,sL),(T(12)-.2,sM)])
