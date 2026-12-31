import skia, math, random
W,H=1080,1920
INK=0xFF141432; ORG=0xFFFF7A1F; ORGD=0xFFD9550C; TEAL=0xFF1FC9B4; TEALD=0xFF109485; WHT=0xFFF6F7FF; SHD=0xFFC3C8E6
G=1400
TF=skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf')
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def ss(a,b,t):
    x=cl((t-a)/(b-a)); return x*x*(3-2*x)
def lp(a,b,k): return a+(b-a)*k
def back(x):
    x=cl(x); return 1+2.7*(x-1)**3+1.7*(x-1)**2
def mix(a,b,k):
    return sum(int(lp((a>>s)&255,(b>>s)&255,k))<<s for s in(0,8,16,24))
def al(c,a): return (c&0xFFFFFF)|(int(cl(a)*255)<<24)
def F(col,**k): return skia.Paint(AntiAlias=True,Color=col,**k)
def S(col,w,**k): return skia.Paint(AntiAlias=True,Color=col,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join,**k)
def P(pts,close=False):
    p=skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
    if close:p.close()
    return p
def fo(c,p,col,w=7,ink=INK):
    c.drawPath(p,F(col)); c.drawPath(p,S(ink,w))
def glow(c,x,y,r,col,a):
    if a<=0:return
    c.drawCircle(x,y,r,skia.Paint(Shader=skia.GradientShader.MakeRadial((x,y),r,[al(col,a),al(col,a*.35),al(col,0)],[0,.4,1])))
def vgrad(c,cols,y0=0,y1=H,rect=None):
    c.drawRect(rect or skia.Rect(-3000,y0-3000,4000,y1+3000),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,y0),(0,y1)],cols)))
def text(c,s,x,y,size,col=WHT,ink=INK,ow=26,align=.5,a=1,sc=1,rot=0):
    f=skia.Font(TF,size); runs=s if isinstance(s,list) else [(s,col)]
    ws=[f.measureText(r[0]) for r in runs]; tot=sum(ws)
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(sc,sc)
    for ps in (0,1):
        q=-tot*align
        for (r,cc),w in zip(runs,ws):
            if ps==0 and ow: c.drawString(r,q,8,f,S(al(ink,a),ow)); c.drawString(r,q,0,f,S(al(ink,a),ow))
            if ps==1: c.drawString(r,q,0,f,F(al(cc,a)))
            q+=w
    c.restore()
def arrow(c,x,y,s,col,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.drawPath(P([(0,-10),(10,1),(4,1),(4,10),(-4,10),(-4,1),(-10,1)],True),F(col)); c.restore()
def ik(a,b,l1,l2,sg):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=max(1,math.hypot(dx,dy)); m=(l1+l2)*.995
    if d>m: b=(a[0]+dx/d*m,a[1]+dy/d*m); dx,dy=b[0]-a[0],b[1]-a[1]; d=m
    q=(l1*l1-l2*l2+d*d)/(2*d); h=math.sqrt(max(0,l1*l1-q*q))
    return (a[0]+dx/d*q-dy/d*h*sg,a[1]+dy/d*q+dx/d*h*sg),b
def rot(v,a):
    a=math.radians(a); return v[0]*math.cos(a)-v[1]*math.sin(a),v[0]*math.sin(a)+v[1]*math.cos(a)
BASE=dict(hx=0,hy=-165,lean=3,head=0,fx=30,fy=0,bx=-24,by=0,hfx=14,hfy=128,hbx=-8,hby=128)
def pose(**k): return {**BASE,**k}
STAND=pose()
REMOTE=pose(hfx=92,hfy=42,hbx=84,hby=62,lean=5)
CHEER=pose(hfx=104,hfy=-92,hbx=-66,hby=-112,hy=-172,lean=-5,head=-10)
SLUMP=pose(lean=17,head=24,hfx=30,hfy=128,hbx=14,hby=128,hy=-156)
SIT=pose(hx=-20,hy=-40,lean=22,head=26,fx=125,bx=98,hfx=92,hfy=52,hbx=78,hby=60)
SITCAP=pose(hx=-20,hy=-40,lean=22,head=30,fx=125,bx=98,hfx=100,hfy=30,hbx=92,hby=40)
TAKE=pose(hx=-20,hy=-40,lean=16,head=16,fx=125,bx=98,hfx=70,hfy=-80,hbx=78,hby=60)
REACH=pose(hx=-30,hy=-92,lean=58,head=10,fx=44,bx=-40,hfx=40,hfy=118,hbx=-10,hby=80)
PUTON=pose(hfx=74,hfy=-92,hbx=10,hby=120,lean=0,head=-4)
DUCK=pose(hy=-80,hx=-20,lean=40,head=20,fx=50,bx=-45,hfx=52,hfy=-70,hbx=14,hby=-80)
FIST=pose(hfx=66,hfy=-22,hbx=-8,hby=120,lean=5,head=-5)
def kf(t,ks):
    if t<=ks[0][0]: return ks[0][1]
    for (a,p),(b,q) in zip(ks,ks[1:]):
        if t<b:
            k=ss(a,b,t); return {n:lp(p[n],q[n],k) for n in p}
    return ks[-1][1]
def walk(ph,run=0):
    s,co=math.sin(ph),math.cos(ph); A=46+22*run
    return pose(lean=7+10*run,hy=-160+6*abs(co),fx=A*s,fy=-max(0,co)*(26+16*run),bx=-A*s,by=-max(0,-co)*(26+16*run),hfx=-55*s+10+30*run,hfy=108-30*run,hbx=55*s+10+20*run,hby=108-30*run)
def limb(c,a,m,b,col,w):
    p=P([a,m,b]); c.drawPath(p,S(INK,w+14)); c.drawPath(p,S(col,w))
def cap(c):
    # origin = head centre, r=60
    bill=skia.Path(); bill.moveTo(30,-22); bill.cubicTo(66,-30,104,-22,112,-6); bill.cubicTo(96,0,60,-6,30,-4); bill.close()
    d=skia.Path(); d.moveTo(-66,-6); d.cubicTo(-70,-92,60,-100,64,-10); d.cubicTo(30,-22,-30,-20,-66,-6); d.close()
    c.drawCircle(-4,-78,8,F(ORGD)); c.drawCircle(-4,-78,8,S(INK,6))
    c.drawPath(d,F(ORG)); c.save(); c.clipPath(d,skia.ClipOp.kIntersect,True)
    c.drawCircle(-78,-20,52,F(ORGD)); c.drawPath(P([(-10,-90),(-18,-10)]),S(ORGD,5)); c.restore(); c.drawPath(d,S(INK,7))
    arrow(c,28,-46,1.5,WHT,8)
    fo(c,bill,ORGD)
def trey(c,x,y,p,face=1,s=1,eye='open',hat=True,soot=0,tint=None,t=0,hold=None,bg=None,tears=0,blink=True,glass=0,chain=0,hair=None,logo=True,buff=0,bib=None,bags=0):
    c.save(); c.translate(x,y); 
    glow_y=2; c.drawOval(skia.Rect(-80*s,-12*s,90*s,16*s),F(al(0xFF000018,.35))) if bg is None else None
    c.scale(face*s,s)
    if tint: c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(tint,skia.BlendMode.kModulate)))
    hip=(p['hx'],p['hy']); u=rot((0,-122),p['lean']); sh=(hip[0]+u[0],hip[1]+u[1])
    def leg(fx,fy,col,dx):
        a=(hip[0]+dx,hip[1]); k,f=ik(a,(fx,fy-20),82,82,-1); limb(c,a,k,f,col,28)
        c.save(); c.translate(*f); q=skia.Path(); q.moveTo(-20,20); q.lineTo(-20,2); q.cubicTo(-10,-8,14,-6,22,4); q.cubicTo(40,6,44,14,42,20); q.close(); fo(c,q,ORG); c.drawLine(-18,18,40,18,S(WHT,5)); c.restore()
    def arm(hx,hy,col,dx):
        a=(sh[0]+dx,sh[1]+16); e,h=ik(a,(sh[0]+hx,sh[1]+hy),70,70,1)
        limb(c,a,e,h,col,30+12*buff); c.drawCircle(*h,19,F(WHT)); c.drawCircle(*h,19,S(INK,7)); return h
    hb=arm(p['hbx'],p['hby'],TEALD,6)
    leg(p['bx'],p['by'],SHD,-8); leg(p['fx'],p['fy'],WHT,8)
    # torso
    c.save(); c.translate(*hip); c.rotate(p['lean']); c.scale(1+.2*buff,1)
    q=skia.Path(); q.moveTo(-42,14); q.cubicTo(-46,-50,-42,-100,-24,-130); q.lineTo(26,-130); q.cubicTo(46,-100,48,-50,44,14); q.close()
    c.drawPath(q,F(TEAL)); c.save(); c.clipPath(q,skia.ClipOp.kIntersect,True); c.drawOval(skia.Rect(-90,-140,-16,30),F(TEALD)); c.drawRect(skia.Rect(-60,-4,60,30),F(TEALD)); c.restore(); c.drawPath(q,S(INK,7))
    if bib: fo(c,P([(-14,-96),(42,-96),(42,-44),(-14,-44)],True),WHT,5); text(c,bib,14,-56,34,INK,ow=0)
    elif logo: arrow(c,20,-70,1.9,WHT)
    if chain:
        for q_ in (INK,0xFFFFC823):
            m=skia.Path(); m.moveTo(-14,-126); m.quadTo(18,-60,36,-122); c.drawPath(m,S(q_,15 if q_==INK else 8))
        c.drawCircle(18,-88,13,F(0xFFFFC823)); c.drawCircle(18,-88,13,S(INK,5))
    c.restore()
    # hood
    c.save(); c.translate(*sh); c.rotate(p['lean']); fo(c,skia.Path().addOval(skia.Rect(-48,-26,34,18)),TEALD); c.restore()
    early=p.get('nof') or (p['hfy']<-55 and not hold and eye!='mad')
    if early and not p.get('nof'): arm(p['hfx'],p['hfy'],TEAL,-4)
    ha=p['lean']*.6+p['head']; o=rot((8,-60),ha); hc=(sh[0]+o[0],sh[1]+o[1])
    c.save(); c.translate(*hc); c.rotate(ha)
    hd=skia.Path().addCircle(0,0,60); c.drawPath(hd,F(WHT)); c.save(); c.clipPath(hd,skia.ClipOp.kIntersect,True)
    e=skia.Path().addCircle(0,0,90); e.addCircle(16,-12,66); e.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(e,F(SHD))
    if soot>0:
        for a,b,r in((10,-5,46),(-25,20,34),(35,25,26)): c.drawCircle(a,b,r,F(al(0xFF2A2A38,.85*soot)))
    c.restore(); c.drawPath(hd,S(INK,7))
    ec=INK if soot<.5 else WHT
    if eye=='open' and blink and (t%2.3)<.12: eye='closed'
    for ex in(16,42):
        if eye=='open': c.drawOval(skia.Rect(ex-7,-1,ex+7,24),F(ec))
        elif eye=='wide': c.drawOval(skia.Rect(ex-9,-5,ex+9,27),F(ec)); c.drawCircle(ex+3,4,4,F(WHT if ec==INK else INK))
        elif eye=='closed': c.drawLine(ex-8,13,ex+8,13,S(ec,6))
        elif eye=='sad': c.drawOval(skia.Rect(ex-7,6,ex+7,24),F(ec)); c.drawLine(ex-11,(4 if ex<30 else -5),ex+10,(-4 if ex<30 else 5),S(ec,5))
        elif eye=='mad': c.drawOval(skia.Rect(ex-7,2,ex+7,24),F(ec)); c.drawLine(ex-11,(-6 if ex<30 else 5),ex+10,(3 if ex<30 else -5),S(ec,6))
        elif eye=='happy': c.drawPath(P([(ex-9,16),(ex,5),(ex+9,16)]),S(ec,6))
    if bags:
        for ex in(16,42): c.drawArc(skia.Rect(ex-11,14,ex+11,36),20,140,False,S(0xFF9AA0C8,5))
    if eye=='happy':
        m=skia.Path(); m.moveTo(18,30); m.quadTo(30,46,42,30); c.drawPath(m,S(ec,6))
    if tears:
        for i in range(3):
            k=(t*1.1+i/3)%1; c.drawCircle(46+6*i%9,26+k*95,7*(1-k*.3),F(al(0xFF7FD8FF,1-k*k))); 
    if glass:
        c.drawLine(-50,4,60,4,S(INK,8))
        for gx in(2,34): fo(c,skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(gx,-2,gx+29,24),9,9)),0xFF20223C,5); c.drawLine(gx+8,5,gx+15,14,S(0xFF8FA4E8,4))
    if hair:
        st,hc_=hair; q=skia.Path()
        if st=='bun': c.drawCircle(-46,-52,26,F(hc_)); c.drawCircle(-46,-52,26,S(INK,7))
        if st=='long': fo(c,skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(-74,-30,-24,86),24,24)),hc_)
        q.moveTo(-62,14); q.cubicTo(-84,-84,50,-100,62,-22); q.cubicTo(20,-26,-20,-34,-34,0); q.close(); fo(c,q,hc_)
    if hat: cap(c)
    c.restore()
    if hold=='cap':
        k,h=ik((sh[0],sh[1]+16),(sh[0]+p['hfx'],sh[1]+p['hfy']),70,70,1); c.save(); c.translate(h[0]+10,h[1]+38); c.rotate(-8); cap(c); c.restore()
    h=None if early else arm(p['hfx'],p['hfy'],TEAL,-4)
    if hold=='remote':
        c.save(); c.translate(h[0]+8,h[1]-10); c.rotate(12); fo(c,skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(-14,-24,20,14),6,6)),0xFF4A4F78,6); c.drawCircle(3,-10,6,F(0xFFFF3B3B)); c.drawLine(12,-24,18,-54,S(INK,5)); c.restore(); 
    if hold=='hammer':
        c.save(); c.translate(*h); c.rotate(p.get('ham',40)); c.drawLine(0,10,0,-70,S(INK,20)); c.drawLine(0,10,0,-70,S(0xFFA8683A,9)); fo(c,P([(-26,-92),(30,-92),(30,-62),(-26,-62)],True),0xFF9BA3C4); c.restore()
    if tint:c.restore()
    c.restore()
def flame(c,w,L,t,seed=0):
    f=1+.12*math.sin(t*61)+.08*math.sin(t*97)
    for k,col in((1,0xFFFF5A1F),(.68,0xFFFFB52E),(.36,0xFFFFF6CF)):
        q=skia.Path(); ww=w*.42*k; q.moveTo(-ww,-4); q.cubicTo(-ww*1.5,L*.35*k,-ww*.4,L*.7*k,0,L*f*k); q.cubicTo(ww*.4,L*.7*k,ww*1.5,L*.35*k,ww,-4); q.close(); c.drawPath(q,F(col))
def rocket(c,x,y,kind,ang=0,fl=0,t=0,build=1,rider=False,tint=None):
    w,h,b1,b2,nose,fin=[(56,130,0xFFC99A62,0xFFA67642,0xFFD9B27C,0xFF8C6238),(78,210,0xFFB4BCD6,0xFF8890B4,0xFFE0564A,0xFF6C74A0),(104,300,0xFFD8DDF0,0xFFA2A9C9,0xFFE0564A,0xFF4E7BD0),(190,600,0xFFF3F4FF,0xFFBFC6E4,ORG,TEAL)][kind]
    c.save(); c.translate(x,y); c.rotate(ang)
    if fl>0: 
        glow(c,0,h*.15,w*4,0xFFFF9A3A,.5*fl); flame(c,w,h*.8*fl,t)
    if tint: c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(tint,skia.BlendMode.kModulate)))
    if build<1: c.clipRect(skia.Rect(-500,-h*1.1*build,500,60))
    for sg in(-1,1): fo(c,P([(sg*w*.42,-h*.34),(sg*w*.95,-h*.08),(sg*w*.95,h*.05),(sg*w*.4,-h*.04)],True),fin)
    fo(c,P([(-w*.3,-6),(w*.3,-6),(w*.38,14),(-w*.38,14)],True),0xFF4A4F78)
    b=skia.Path(); b.moveTo(-w*.42,-4); b.cubicTo(-w*.6,-h*.4,-w*.5,-h*.7,-w*.36,-h*.76); b.lineTo(w*.36,-h*.76); b.cubicTo(w*.5,-h*.7,w*.6,-h*.4,w*.42,-4); b.close()
    c.drawPath(b,F(b1)); c.save(); c.clipPath(b,skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect(-w,-h,-w*.2,0),F(b2))
    if kind==0:
        c.drawLine(-60,-40,60,-52,S(0xFFE9E3D0,12)); c.drawLine(-60,-85,60,-76,S(0xFFE9E3D0,12))
    if kind==1:
        c.drawRect(skia.Rect(0,-90,40,-50),F(0xFFC99A62)); c.drawLine(-60,-120,60,-120,S(0xFF6C74A0,7))
    if kind==2:
        c.drawRect(skia.Rect(-60,-70,60,-50),F(0xFF4E7BD0)); c.drawRect(skia.Rect(8,-120,50,-85),F(0xFFC99A62))
    if kind==3:
        c.drawRect(skia.Rect(-w,-96,w,-56),F(ORG)); c.drawRect(skia.Rect(-w,-48,w,-38),F(TEAL)); arrow(c,8,-190,6,ORG)
    c.restore(); c.drawPath(b,S(INK,7 if kind<3 else 9))
    n=skia.Path(); n.moveTo(-w*.36,-h*.76); n.cubicTo(-w*.3,-h*.92,-w*.1,-h,0,-h*1.03); n.cubicTo(w*.1,-h,w*.3,-h*.92,w*.36,-h*.76); n.close(); fo(c,n,nose,7 if kind<3 else 9)
    if kind>0:
        r=w*(.2 if kind<3 else .29); cy=-h*.57; c.drawCircle(0,cy,r,F(0xFF2B3B78 if not rider else 0xFF7FD8FF))
        if rider:
            q=skia.Path().addCircle(0,cy,r); c.save(); c.clipPath(q,skia.ClipOp.kIntersect,True); trey(c,-8,cy+263,pose(lean=0),s=.82,eye=rider,bg=1,t=t); c.restore()
        c.drawCircle(0,cy,r,S(INK,18 if kind==3 else 12)); c.drawCircle(0,cy,r,S(0xFFFFC23D if kind==3 else 0xFF8890B4,8 if kind==3 else 5))
    if tint:c.restore()
    c.restore()
def puffs(c,L,ink=INK,a=1):
    # L: (x,y,r,col)
    if not L:return
    if a<1: c.saveLayerAlpha(None,int(255*cl(a)))
    for x,y,r,_ in L:
        if r>1:c.drawCircle(x,y,r+6,F(ink))
    for x,y,r,col in L:
        if r>1:c.drawCircle(x,y,r,F(col))
    for x,y,r,col in L:
        if r>8:c.drawCircle(x-r*.2,y-r*.25,r*.6,F(mix(col,0xFFFFFFFF,.22)))
    if a<1:c.restore()
def boom(c,x,y,t,s=1,seed=1):
    if t<0 or t>2.2:return
    R=random.Random(seed); L=[]
    e=1-(1-cl(t/.55))**3
    glow(c,x,y,900*s,0xFFFFA640,.8*(1-cl(t/.7)))
    for i in range(20):
        an=R.uniform(0,6.28); d=R.uniform(30,190)*s*e; r=R.uniform(45,85)*s*back(t/.25)*(1-cl((t-.5)/1.6))
        col=mix(R.choice([0xFFFFD84A,0xFFFF8A2A,0xFFFF5A1F]),R.choice([0xFF5A5C78,0xFF77799A]),cl((t-.12)/.45))
        L.append((x+math.cos(an)*d,y+math.sin(an)*d*.8-t*110*s,r,col))
    puffs(c,L)
    for i in range(14):
        vx=R.uniform(-620,620)*s; vy=R.uniform(-1250,-400)*s; px=x+vx*t; py=y+vy*t+1500*t*t*.75
        if py<G+10:
            c.save(); c.translate(px,py); c.rotate(t*R.uniform(-700,700)); q=R.uniform(10,24)*s; fo(c,P([(-q,-q*.6),(q,-q*.4),(q*.6,q*.7),(-q*.8,q*.5)],True),R.choice([0xFFB4BCD6,0xFFE0564A,0xFFC99A62]),5); c.restore()
    if t<.1: c.drawCircle(x,y,330*s,F(al(0xFFFFFFFF,1-t/.1)))
def smoke(c,x,y,t0,t1,t,seed=2,spread=260,r=60,life=1.6,n=26,col=0xFFD5D8EA,vy=-40):
    R=random.Random(seed); L=[]
    for i in range(n):
        b=lp(t0,t1,i/n); d=R.choice([-1,1])*R.uniform(.3,1); rr=R.uniform(.6,1)*r; a=t-b
        if 0<a<life:
            k=a/life; e=1-(1-k)**2; L.append((x+d*spread*e,y-rr*.5+vy*a+R.uniform(-20,10),rr*back(a/.25)*(1-k**2),col))
    puffs(c,L)
SKY=dict(dusk=(0xFF3A2C78,0xFFB4527E,0xFFFFA45C),night=(0xFF101648,0xFF24307E,0xFF4A58B4),storm=(0xFF12162C,0xFF222A4A,0xFF3A4568),dawn=(0xFF3C5FC4,0xFFF08A8A,0xFFFFD27A),eve=(0xFF1B1D5C,0xFF4B3A8E,0xFF9A5AA0))
TINT=dict(dusk=0xFFFFE4DC,night=0xFFC4CCF6,storm=0xFF9CA8CC,dawn=0xFFFFF4E4,eve=0xFFD8CEF4)
def stars(c,a,seed=3,n=130,t=0,h=1300):
    R=random.Random(seed)
    for i in range(n):
        x,y,r=R.uniform(-150,1230),R.uniform(-100,h),R.uniform(1.2,3.8); c.drawCircle(x,y,r,F(al(0xFFFFFFFF,a*(.55+.45*math.sin(t*3+i)))))
def moon(c,x,y,r,a=1):
    glow(c,x,y,r*3.2,0xFFDDE6FF,.4*a); c.drawCircle(x,y,r,F(al(0xFFF3F1E2,a)))
    for dx,dy,q in((-.35,-.2,.2),(.3,.25,.26),(.15,-.45,.13),(-.2,.5,.12)): c.drawCircle(x+dx*r,y+dy*r,q*r,F(al(0xFFD9D6C6,a)))
def cloud(c,x,y,s,col,a=1):
    c.saveLayerAlpha(None,int(255*a))
    for dx,dy,r in((-110,10,52),(-50,-25,70),(30,-40,84),(100,0,60)): c.drawCircle(x+dx*s,y+dy*s,r*s,F(col))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x-160*s,y,x+160*s,y+62*s),31*s,31*s),F(col)); c.restore()
def cam(c,x,y,z,r=0,px=1):
    c.translate(540,960); c.scale(1+(z-1)*px,1+(z-1)*px); c.rotate(r*px); c.translate(-540-(x-540)*px,-960-(y-960)*px)
def tally(c,x,y,n):
    fo(c,P([(x-8,y),(x+8,y),(x+8,G),(x-8,G)],True),0xFF6B4528,6)
    fo(c,skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect(x-105,y-130,x+105,y+30),10,10)),0xFFB07A48)
    text(c,'FAILS',x,y-88,34,0xFF3A2416,ow=0); text(c,str(n),x,y+12,86,WHT,ow=10)
def world(c,mode,x,y,z,r,t,tal,mode2=None,k=0,moonp=(790,560,95),cloudy=0,shedlit=True,starsa=None):
    a,b=SKY[mode],SKY[mode2 or mode]; cs=[mix(p,q,k) for p,q in zip(a,b)]
    dark={'night':1,'eve':.6,'dusk':.25,'storm':0,'dawn':.1}; sa=lp(dark[mode],dark[mode2 or mode],k)
    c.save(); cam(c,x,y,z,r,.25); vgrad(c,cs,100,1420); stars(c,sa,t=t); 
    if moonp: moon(c,*moonp)
    c.restore()
    c.save(); cam(c,x,y,z,r,.4)
    for i,(cx,cy,s) in enumerate(((180,600,.9),(930,760,1.1),(520,470,.7))): cloud(c,(cx+t*14+200)%1500-200,cy,s,mix(cs[1],0xFFFFFFFF,.22),.55)
    c.restore()
    c.save(); cam(c,x,y,z,r,.6)
    f=mix(cs[1],INK,.45); R=random.Random(9); xx=-300
    while xx<1400:
        w=R.uniform(60,120); h=R.uniform(90,300); c.drawRect(skia.Rect(xx,1230-h,xx+w,1500),F(f))
        for wy in range(int(1245-h),1200,34):
            for wx in range(int(xx+12),int(xx+w-14),24):
                if R.random()<.4:c.drawRect(skia.Rect(wx,wy,wx+9,wy+13),F(al(0xFFFFE08A,.75)))
        xx+=w+R.uniform(-5,20)
    q=skia.Path(); q.moveTo(-600,1300); q.cubicTo(0,1130,400,1280,700,1210); q.cubicTo(1000,1140,1300,1260,1700,1180); q.lineTo(1700,2300); q.lineTo(-600,2300); q.close(); c.drawPath(q,F(mix(mix(cs[1],0xFF1D5A54,.55),INK,.35))); c.restore()
    c.save(); cam(c,x,y,z,r)
    tn=mix(TINT[mode],TINT[mode2 or mode],k)
    c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(tn,skia.BlendMode.kModulate)))
    for fx in range(-500,1700,90):
        fo(c,P([(fx,1300),(fx+14,1286),(fx+28,1300),(fx+28,G+6),(fx,G+6)],True),0xFF6A5A86,5)
    fo(c,P([(-600,1322),(1700,1322),(1700,1340),(-600,1340)],True),0xFF6A5A86,5)
    # shed
    fo(c,P([(-190,1060),(190,1060),(190,G),(-190,G)],True),0xFF9A5B4A)
    for sx in range(-150,190,46): c.drawLine(sx,1064,sx,G,S(0xFF7F4638,5))
    fo(c,P([(-240,1070),(-190,960),(200,960),(238,1070)],True),0xFF4B4F86)
    c.restore()
    fo(c,P([(30,1140),(140,1140),(140,1240),(30,1240)],True),0xFFFFD978 if shedlit else 0xFF2B3357); c.drawLine(85,1140,85,1240,S(INK,6)); c.drawLine(30,1190,140,1190,S(INK,6))
    if shedlit: glow(c,85,1190,260,0xFFFFD27A,.4)
    c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(tn,skia.BlendMode.kModulate)))
    c.drawRect(skia.Rect(-1500,G,2600,3400),F(0xFF2F8C6A)); c.drawRect(skia.Rect(-1500,G+60,2600,3400),F(0xFF26755C)); c.drawRect(skia.Rect(-1500,G+190,2600,3400),F(0xFF1E5F50))
    R=random.Random(4)
    for i in range(70):
        gx,gy=R.uniform(-500,1600),R.uniform(G+20,G+480); c.drawPath(P([(gx-8,gy-14),(gx,gy),(gx+3,gy-20),(gx+5,gy),(gx+14,gy-12)]),S(0xFF48AE80,5))
    c.drawLine(-1500,G,2600,G,S(INK,8))
    if tal is not None: tally(c,275,1225,tal)
    fo(c,P([(640,G+4),(662,G-20),(898,G-20),(920,G+4)],True),0xFF7A80A6); 
    for i in range(6): c.drawPath(P([(668+i*40,G-4),(684+i*40,G-14)]),S(0xFFFFC23D,7))
    c.restore()
    return tn   # caller restores
def vig(c,a=.5):
    c.drawRect(skia.Rect(0,0,W,H),skia.Paint(Shader=skia.GradientShader.MakeRadial((540,960),1180,[0,0,al(0xFF05061A,a)],[0,.5,1])))
def title(c,n,t,col=ORG):
    if t<0:return
    s=back(t/.28)*(1+.35*(1-cl(t/.12))); text(c,[('TRY ',WHT),('#'+str(n),col)],540,340,190,sc=max(.01,s),rot=-3*(1-cl(t/.3))-1.5,ow=44)
def hud(c,s,t,col=WHT,pulse=0):
    k=back(t/.3); 
    if k<=0.01:return
    c.save(); c.translate(540,440); c.scale(k*(1+.08*pulse),k*(1+.08*pulse)); f=skia.Font(TF,60); w=f.measureText(s)+86
    r=skia.RRect.MakeRectXY(skia.Rect(-w/2-24,-46,w/2+24,46),46,46); c.drawRRect(r,F(al(0xFF10122E,.88))); c.drawRRect(r,S(col,5)); arrow(c,-w/2+18,0,2.1,ORG); c.drawString(s,-w/2+58,22,f,F(col)); c.restore()
def shake(t,a):
    return a*math.sin(t*83),a*math.cos(t*71)
