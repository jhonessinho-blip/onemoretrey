"""Narrated spotlight style: drawing helpers. FL = floor y. Usage: import spot; spot.load(name); from spot import *"""
import skia,math,random,json
from lib import cl,ss,lp,back,al,mix,F,S,P
W,H=1080,1920; FL=1208; GLD=0xFFF5C46B; GL2=0xFFFFE3AC; GRN=0xFF22D06A; WH=0xFFF7F5F2; DIM=0xFF262B3E
FD='/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-'
TB=skia.Typeface.MakeFromFile(FD+'Black.ttf'); TM=skia.Typeface.MakeFromFile(FD+'Medium.ttf'); TX=skia.Typeface.MakeFromFile(FD+'Bold.ttf')
CAP=[];LN=[];DUR=0
def load(name):
    global CAP,LN,DUR
    d=json.load(open(name+'.json')); CAP,LN,DUR=d['cap'],d['lines'],d['dur']
def T(i): return LN[i][0]   # start time of narration line i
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
def cash(c,x,y,n):
    for i in range(int(n)):
        yy=y-26*(i+1); c.drawRect(skia.Rect(x-42,yy,x+42,yy+23),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,yy),(0,yy+23)],[0xFF17814A,0xFF0D5630]))); c.drawRect(skia.Rect(x-42,yy,x+42,yy+23),S(0xFF0A3A20,2)); c.drawRect(skia.Rect(x-10,yy,x+10,yy+23),F(0xFFE8C98C)); txt(c,'$',x,yy+18,18,0xFF0D5630,TB)
def phone(c,x,y,s,t,g=1):
    c.save(); c.translate(x,y); c.scale(s,s); r=rbox(-92,-170,92,170,26); c.drawPath(r,gs(0xFF8FA8FF,10,18,.55*g)); c.drawPath(r,F(0xFF07080E)); c.drawPath(r,S(WH,4)); c.save(); c.clipRect(skia.Rect(-78,-148,78,148))
    o=(t*420)%150
    for i in range(-1,4):
        yy=-150+i*150+150-o; c.drawPath(rbox(-68,yy,68,yy+132,10),F(0xFF1B2140)); c.drawPath(P([(-14,yy+44),(20,yy+64),(-14,yy+84)],True),F(0xFF8FA8FF)); c.drawRect(skia.Rect(-58,yy+108,20,yy+116),F(0xFF39426E))
    c.restore(); c.restore()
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

def film(seq,parts=4):
    """seq=[(start,scene(c,t))...] with absolute times -> (draw, SC) ; SC works with render.py"""
    D=math.ceil(DUR*30)/30
    def draw(c,t):
        i=max(j for j,(a,_) in enumerate(seq) if t>=a or j==0); a,fn=seq[i]; fn(c,t); k=1-cl((t-a)/.16)
        if i and k>0: c.drawRect(skia.Rect(0,0,W,1330),F(al(0xFF030408,k*.8)))
        if t<DUR-.9: caption(c,t)
        if t>DUR-.35: c.drawRect(skia.Rect(0,0,W,H),F(al(0xFF030408,cl((t-DUR+.35)/.3))))
    f=round(D*30/parts); mk=lambda j:(lambda c,t:draw(c,t+j*f/30))
    return draw,[(mk(j),(f if j<parts-1 else round(D*30)-f*(parts-1))/30) for j in range(parts)]
def arc(k): return math.sin(math.pi*cl(k))
def crown(c,x,y,v=1):
    c.save(); c.translate(x,y); c.scale(v,v); q=P([(-36,18),(-42,-20),(-18,0),(0,-32),(18,0),(42,-20),(36,18)],True); c.drawPath(q,gp(GLD,16,.8)); c.drawPath(q,F(GLD)); c.drawPath(q,S(GL2,2)); c.restore()
def say(c,s,x,y,b=1,col=0xFFB4BACF):
    if b<=0.01:return
    f=skia.Font(TX,34); w=f.measureText(s)/2+30; c.save(); c.translate(x,y); c.scale(b,b); r=rbox(-w,-38,w,34,18); c.drawPath(r,F(0xFF161A28)); c.drawPath(r,S(0xFF5A6180,3)); txt(c,s,0,10,34,col,TX); c.restore()
def moonp(c,x,y,r,a=1): c.drawCircle(x,y,r*3,skia.Paint(Shader=skia.GradientShader.MakeRadial((x,y),r*3,[al(0xFFBFD0FF,.28*a),0]))); c.drawCircle(x,y,r,F(al(0xFFF3EEDC,a)))
