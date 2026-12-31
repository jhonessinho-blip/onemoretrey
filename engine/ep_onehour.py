import skia,math,random,json
from lib import cl,ss,lp,back,al,mix,F,S,P
W,H=1080,1920; FL=1208; GLD=0xFFF5C46B; GL2=0xFFFFE3AC; GRN=0xFF22D06A; WH=0xFFF7F5F2; DIM=0xFF262B3E
FD='/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-'
TB=skia.Typeface.MakeFromFile(FD+'Black.ttf'); TM=skia.Typeface.MakeFromFile(FD+'Medium.ttf'); TX=skia.Typeface.MakeFromFile(FD+'Bold.ttf')
TL=json.load(open('tl.json')); CAP=TL['cap']; LN=TL['lines']; DUR=TL['dur']
def T(i): return LN[i][0]
def blur(r): return skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,r)
def gp(col,r,a=1): return skia.Paint(AntiAlias=True,Color=al(col,a),MaskFilter=blur(r))
def gs(col,w,r,a=1): return skia.Paint(AntiAlias=True,Color=al(col,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,MaskFilter=blur(r),StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
def txt(c,s,x,y,sz,col=WH,tf=TX,glow=0,a=1,sp=0,al_=.5,sc=1):
    f=skia.Font(tf,sz); ws=[f.measureText(ch)+sp for ch in s] if sp else None; w=sum(ws)-sp if sp else f.measureText(s)
    c.save(); c.translate(x,y); c.scale(sc,sc); X=-w*al_
    def d(p):
        if not sp: c.drawString(s,X,0,f,p)
        else:
            q=X
            for ch,k in zip(s,ws): c.drawString(ch,q,0,f,p); q+=k
    if glow: d(gp(col,glow*1.6,.55*a)); d(gp(col,glow*.5,.6*a))
    d(F(al(col,a))); c.restore(); return w
def head(c,small,big=None,a=1,col=WH,sc=1):
    txt(c,small,540,392 if big else 402,27,GLD,TM,a=a,sp=6)
    if big: txt(c,big,540,482,92,col,TX,glow=13,a=a,sc=sc)
def rbox(x0,y0,x1,y1,r): return skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(x0,y0,x1,y1),r,r))
def bg(c,t,cx=540,wide=1,power=1):
    c.drawRect(skia.Rect(0,0,W,H),F(0xFF030408))
    c.drawRect(skia.Rect(0,0,W,H),skia.Paint(Shader=skia.GradientShader.MakeRadial((540,1000),1000,[0xFF090B14,0xFF030408])))
    fl=power*(1+.03*math.sin(t*5)+.02*math.sin(t*13))
    for k,a in((1.0,.17),(.62,.17),(.30,.20)):
        q=skia.Path(); q.moveTo(540-24*k,96); q.lineTo(540+24*k,96); q.lineTo(cx+330*wide*k,FL+10); q.lineTo(cx-330*wide*k,FL+10); q.close()
        c.drawPath(q,skia.Paint(AntiAlias=True,MaskFilter=blur(34*k+8),Shader=skia.GradientShader.MakeLinear([(0,90),(0,FL)],[al(0xFFE0A850,0),al(0xFFE0A850,a*fl*1.5),al(0xFFC98A3A,a*fl*.75),al(0xFFB07830,a*fl*.35)],[0,.14,.5,1])))
    c.save(); c.translate(cx,FL+6); c.scale(1,.13); c.drawCircle(0,0,430*wide,skia.Paint(Shader=skia.GradientShader.MakeRadial((0,0),430*wide,[al(0xFFF0B860,.75*fl),al(0xFFC98A3A,.3*fl),0],[0,.45,1]))); c.restore()
    for i in range(29): x=20+i*37; a=.5*max(.12,1-abs(x-540)/560); c.drawLine(x,FL,x+18,FL,S(al(GLD,a),2))
    R=random.Random(5)
    for i in range(34):
        s=R.uniform(10,34); x=R.uniform(240,840)+14*math.sin(t*.8+i); y=(R.uniform(200,FL)-t*s-200)%(FL-200)+200; c.drawCircle(x,y,R.uniform(1.2,2.8),F(al(GL2,(.35+.35*math.sin(t*2+i))*cl((y-200)/200))))
def limbs(c,pts,w,col,out):
    p=P(pts); c.drawPath(p,S(out,w+5)); c.drawPath(p,S(col,w))
def fig(c,x,y,armL=None,armR=None,s=1,dark=False,a=1,sub=True,cap=True,look=0,t=0):
    """peg figure standing on y. arms: list of 2 offsets (elbow, hand) from shoulder"""
    c.save(); c.translate(x,y); c.scale(s,s)
    if a<1: c.saveLayerAlpha(None,int(255*cl(a)))
    out=0xFF3A4058 if dark else GLD; col=0xFF1C2133 if dark else WH
    if not dark:
        c.drawPath(rbox(-42,-104,42,20,42),gp(GLD,20,.35))
        if sub: 
            for r in(66,54): c.drawOval(skia.Rect(-r,-r*.13,r,r*.13),S(al(GLD,.55),2))
    b=rbox(-40,-102,40,70 if sub else 0,38)
    if not sub:
        b=skia.Path(); b.moveTo(-40,0); b.lineTo(-40,-60); b.cubicTo(-40,-116,40,-116,40,-60); b.lineTo(40,0); b.close()
    bot=70 if sub else 0
    c.drawPath(b,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,-102),(0,bot)],[col,mix(col,0xFFB9B4C8,.35),al(mix(col,0xFF9A95AC,.5),.06 if sub else 1)],[0,.55,1]) if not dark else skia.GradientShader.MakeLinear([(0,-102),(0,bot)],[0xFF2A3048,0xFF12151F])))
    if not dark or not sub:
        c.save(); c.clipRect(skia.Rect(-90,-200,90,2)); c.drawPath(b,S(out,3)); c.restore()
    for arm,sg in((armL,-1),(armR,1)):
        if arm is None: arm=((sg*15,34),(sg*4,74))
        sx,sy=sg*33,-78; limbs(c,[(sx,sy),(sx+arm[0][0],sy+arm[0][1]),(sx+arm[1][0],sy+arm[1][1])],19,col,out)
    c.save(); c.translate(look*4,-138); c.rotate(look*8)
    if not dark: c.drawCircle(0,0,29,gp(GLD,14,.4))
    c.drawCircle(0,0,27,F(col)); c.drawCircle(0,0,27,S(out,3))
    if cap and not dark:
        q=skia.Path(); q.moveTo(-28,-4); q.cubicTo(-30,-40,28,-42,28,-6); q.close(); c.drawPath(q,F(GLD)); q=skia.Path(); q.moveTo(8,-12); q.lineTo(50,-10); q.quadTo(50,-3,40,-3); q.lineTo(8,-3); q.close(); c.drawPath(q,F(0xFFD99A3A))
    c.restore()
    if a<1: c.restore()
    c.restore()
UP=lambda t:(((-26,-34),(-36-3*math.sin(t*6),-96)),((26,-34),(36+3*math.sin(t*6),-96)))
PT=((30,-6),(78,-18)); HOLD=((24,-20),(30,-84))
def tile(c,x,y,s,kind='gold',a=1,lab=None,rot=0,gl=1):
    if a<=0:return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); r=rbox(-30,-30,30,30,8)
    st,fi={'gold':(GLD,0xFF6B4A1C),'sleep':(0xFF5B6CB0,0xFF141A36),'work':(0xFF8E93A8,0xFF20232F),'grn':(GRN,0xFF0F4A2A)}[kind]
    if gl and kind in('gold','grn'): c.drawPath(r,gs(st,7,9,.6*a))
    c.drawPath(r,F(al(fi,a))); c.drawPath(r,S(al(st,a),3.5))
    if kind=='sleep': c.drawCircle(0,0,13,F(al(st,a))); c.drawCircle(7,-5,12,F(al(fi,a)))
    elif kind=='work': c.drawPath(rbox(-15,-8,15,13,3),S(al(st,a),3.5)); c.drawPath(P([(-6,-8),(-6,-14),(6,-14),(6,-8)]),S(al(st,a),3.5))
    else: c.drawCircle(0,0,15,S(al(st if kind=='grn' else GL2,a),3.5)); c.drawLine(0,0,0,-10,S(al(GL2,a),3.5)); c.drawLine(0,0,7,4,S(al(GL2,a),3.5))
    c.restore()
def pos(i): r,q=divmod(i,8); return 540+(q-3.5)*78,640+r*78
def cash(c,x,y,n):
    for i in range(int(n)):
        yy=y-26*(i+1); c.drawRect(skia.Rect(x-42,yy,x+42,yy+23),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,yy),(0,yy+23)],[0xFF17814A,0xFF0D5630]))); c.drawRect(skia.Rect(x-42,yy,x+42,yy+23),S(0xFF0A3A20,2)); c.drawRect(skia.Rect(x-10,yy,x+10,yy+23),F(0xFFE8C98C)); txt(c,'$',x,yy+18,18,0xFF0D5630,TB)
def phone(c,x,y,s,t,g=1):
    c.save(); c.translate(x,y); c.scale(s,s); r=rbox(-92,-170,92,170,26); c.drawPath(r,gs(0xFF8FA8FF,10,18,.55*g)); c.drawPath(r,F(0xFF07080E)); c.drawPath(r,S(WH,4)); c.save(); c.clipRect(skia.Rect(-78,-148,78,148))
    o=(t*420)%150
    for i in range(-1,4):
        yy=-150+i*150+150-o; c.drawPath(rbox(-68,yy,68,yy+132,10),F(0xFF1B2140)); c.drawPath(P([(-14,yy+44),(20,yy+64),(-14,yy+84)],True),F(0xFF8FA8FF)); c.drawRect(skia.Rect(-58,yy+108,20,yy+116),F(0xFF39426E))
    c.restore(); c.restore()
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
    k,k2=T(11),T(12); bg(c,t,wide=lp(1,.7,ss(k,k+.6,t)),power=lp(.55,1.25,ss(k2-.1,k2+.2,t)))
    if t<k2: head(c,'IT WAS NEVER','LUCK'); w=230; v=ss(k+.55,k+.85,t); c.drawLine(540-w*.55,452,540-w*.55+w*1.1*v,452,S(GLD,9)) if v>0 else None
    else: head(c,'1 HOUR  ×  365 DAYS  ×  5 YEARS',f'{int(1825*ss(k2,k2+.8,t)):,} HOURS',col=GRN)
    fig(c,540,FL,armR=HOLD,t=t); a=cl((t-k2)/.2); x,y=606,FL-222+4*math.sin(t*4); c.drawCircle(x,y,150,skia.Paint(Shader=skia.GradientShader.MakeRadial((x,y),150,[al(GLD,.5*(.4+.6*a)),0]))); tile(c,x,y,1.25+.35*back(a) if a>0 else 1.25)
def sH(c,t):
    k=T(13); u=t-k; op=ss(.0,.7,u); w=ss(1.0,1.9,u); wh=ss(1.7,2.45,u); bg(c,t)
    X0,X1,Y0=440,640,560; c.drawRect(skia.Rect(X0,Y0,X1,FL),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,Y0),(0,FL)],[0xFFE9D9B4,0xFF9A7840]))); c.drawRect(skia.Rect(X0,Y0,X1,FL),gs(GLD,14,22,.4+.5*op))
    dx=lp(X1,X0+56,op); c.drawPath(P([(X0,Y0),(dx,Y0+26*op),(dx,FL-14*op),(X0,FL)],True),F(0xFF15171F)); c.drawPath(P([(X0,Y0),(dx,Y0+26*op),(dx,FL-14*op),(X0,FL)],True),S(GLD,3.5)); c.drawRect(skia.Rect(X0,Y0,X1,FL),S(GL2,3.5))
    x=lp(290,545,w); s=lp(1,.86,w); fig(c,x,FL-6*w,armR=PT if w<.8 else None,s=s,t=t,look=.4,a=1-cl((u-1.75)/.35))
    if wh>0: c.drawCircle(545,900,1500*wh**2,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((545,900),1500*wh**2+1,[al(GL2,.6*wh),al(GLD,.45*wh),0],[0,.35,1])))
    head(c,'YOUR HOUR','STARTS TONIGHT',col=mix(GL2,WH,wh))
SEQ=[(0,sA),(T(2)-.12,sB),(T(4)-.12,sC),(T(5)-.1,sD),(T(7)-.1,sE),(T(8)-.18,sF),(T(11)-.2,sG),(T(13)-.25,sH)]
def caption(c,t):
    for a,b,s in CAP:
        if a<=t<b+.12:
            f=skia.Font(TB,70); runs=[]; col=WH; cur=''
            for ch in s:
                if ch in '*#':
                    if cur: runs.append((cur,col))
                    cur=''; k=GLD if ch=='*' else GRN; col=WH if col!=WH else k
                else: cur+=ch
            if cur: runs.append((cur,col))
            w=sum(f.measureText(r) for r,_ in runs); x=-w/2; v=cl((t-a)/.12); c.save(); c.translate(540,1450); z=lp(.88,1,back(v)); c.scale(z,z)
            for r,co in runs:
                if co!=WH: c.drawString(r,x,0,f,gp(co,13,.85)); c.drawString(r,x,0,f,gp(co,5,.7))
                c.drawString(r,x,0,f,F(al(co if co==WH else mix(co,0xFFFFFFFF,.18),v))); x+=f.measureText(r)
            c.restore(); break
def draw(c,t):
    i=max(j for j,(a,_) in enumerate(SEQ) if t>=a); a,fn=SEQ[i]; fn(c,t); k=1-cl((t-a)/.16)
    if i and k>0: c.drawRect(skia.Rect(0,0,W,1330),F(al(0xFF030408,k*.8)))
    if t<DUR-1.2: caption(c,t)
    if t>DUR-.35: c.drawRect(skia.Rect(0,0,W,H),F(al(0xFF030408,cl((t-DUR+.35)/.3))))
N=4; D=math.ceil(DUR*30)/30
def part(j): 
    f=round(D*30/N); return lambda c,t: draw(c,t+j*f/30)
_f=round(D*30/N); SC=[(part(j),(_f if j<N-1 else round(D*30)-_f*(N-1))/30) for j in range(N)]
if __name__=='__main__': print(D,[round(a,2) for a,_ in SEQ])
