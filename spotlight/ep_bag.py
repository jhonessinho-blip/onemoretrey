import spot; spot.load('bag')
from spot import *
ST=0xFF8C93AE
RG=[(-20,FL),(150,1130),(300,1040),(430,1000),(560,880),(690,800),(800,665),(850,640)]
def ridge(u):
    f=cl(u)*(len(RG)-1); i=min(int(f),len(RG)-2); k=f-i; return lp(RG[i][0],RG[i+1][0],k),lp(RG[i][1],RG[i+1][1],k)
def mount(c,a=1,glowtop=0):
    q=P(RG+[(905,700),(980,840),(1100,960),(1100,FL),(-20,FL)],True); c.drawPath(q,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,640),(0,FL)],[al(0xFF1C2033,a),al(0xFF07080F,a)]))); c.drawPath(P(RG+[(905,700),(980,840),(1100,960)]),S(al(GLD,.85*a),3.5))
    for A in([(850,640),(800,790),(860,900),(790,1060),(850,FL)],[(560,880),(600,990),(540,1110),(590,FL)],[(300,1040),(330,1120),(290,FL)]): c.drawPath(P(A),S(al(0xFF3A4058,.8*a),2.5))
    c.drawLine(850,640,850,560,S(GL2,5)); w=8*math.sin(glowtop*5); q=P([(852,560),(918,574+w),(852,596)],True); c.drawPath(q,gs(GLD,6,10,.8)); c.drawPath(q,F(GLD))
def stone(c,x,y,s,lab=None,a=1,hot=False,rot=0):
    c.save(); c.translate(x,y); c.scale(s,s); c.save(); c.rotate(rot); q=P([(-46,20),(-52,-10),(-26,-38),(14,-42),(48,-18),(50,16),(22,36),(-22,38)],True); 
    if hot: c.drawPath(q,gs(GLD,8,14,.7*a))
    c.drawPath(q,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,-42),(0,38)],[al(0xFF555C78,a),al(0xFF20243A,a)]))); c.drawPath(q,S(al(GLD if hot else ST,a),4)); c.drawPath(P([(-26,-38),(-8,-8),(48,-18)]),S(al(ST,.5*a),2.5)); c.drawPath(P([(-8,-8),(-14,38)]),S(al(ST,.5*a),2.5)); c.restore()
    if lab: txt(c,lab,0,-62,36,GL2 if hot else 0xFFC9CEE0,TX,glow=6 if hot else 0,a=a)
    c.restore()
def bag(c,x,y,s,n=0,op=0):
    c.save(); c.translate(x,y); c.scale(s,s); w=30+7*n; h=66+12*n; q=skia.Path(); q.moveTo(-w*.45,-h); q.cubicTo(-w*1.25,-h*.7,-w*1.3,0,-w*.7,0); q.lineTo(w*.7,0); q.cubicTo(w*1.3,0,w*1.25,-h*.7,w*.45,-h); q.close(); c.drawPath(q,F(0xFF4A3418)); c.drawPath(q,S(GLD,4))
    if op: c.drawOval(skia.Rect(-w*.6,-h-9,w*.6,-h+9),F(0xFF0A0704)); c.drawOval(skia.Rect(-w*.6,-h-9,w*.6,-h+9),S(GLD,4))
    else: c.drawLine(-w*.5,-h,w*.5,-h,S(GL2,8)); c.drawLine(-7,-h,-14,-h-18,S(GLD,6)); c.drawLine(7,-h,14,-h-18,S(GLD,6))
    c.restore()
def climber(c,u,t,n,sp=6,s=.8,up=False):
    x,y=ridge(u); b=3*abs(math.sin(t*sp)); lean=6+5*n
    c.save(); c.translate(x,y-b); c.rotate(lean if not up else 0)
    if n is not None and n>=0 and not up: bag(c,-44*s-3*n,-34*s+6*n,s*.95,n)
    k=math.sin(t*sp); l,r=UP(t) if up else (((-12,22),(-26,48)),((22,-4+6*k),(58,-20+10*k))); fig(c,0,0,l,r,s=s,sub=False,t=t); c.restore(); return x,y
def c0(c,t):
    bg(c,t,1150,.5,1); mount(c,1,t); k=T(1); u=lp(.0,.12,cl(t/T(2)))
    if t<k: head(c,'ONE GOAL','THE TOP',col=GL2)
    else: head(c,'ONE PROBLEM','THE BAG',col=WH)
    x,y=ridge(u+.05); n=0 if t>k-.1 else -1
    if n<0: fig(c,x,y-3*abs(math.sin(t*6)),armR=PT,s=.8,sub=False,t=t)
    else: climber(c,u+.05,t,0); v=(t-k)%.8/.8; c.drawCircle(x-40,y-60,50+70*v,S(al(GLD,1-v),3))
def stones(c,t):
    ks=[T(2),T(3),T(4)]; i=2 if t>=ks[2]-.1 else 1 if t>=ks[1]-.1 else 0; k=ks[i]; e=T(i+3); lab=('“YOU\'RE NOT SMART”','“BE REALISTIC”','“IT\'S TOO LATE”')[i]; src=('FROM A TEACHER','FROM A FRIEND','FROM HIMSELF')[i]
    drop=e-.75; v=cl((t-drop)/.4); n=i+(1 if v>=1 else 0); bg(c,t,540,.8,.9); head(c,f'STONE {i+1}',src,col=GL2 if i==2 else WH)
    X=430+(6*math.sin(t*60)*(1-cl((t-drop-.4)/.25)) if v>=1 else 0); c.save(); c.translate(X,FL); c.rotate(3+4*n); bag(c,-58-5*n,-26+4*n,1.35,n); fig(c,0,0,armL=((-12,20),(-30,40)),armR=HOLD if (i==2 and v<1) else None,s=1.25,look=.5 if v<1 else -.3,t=t); c.restore()
    if i<2: fig(c,850,FL,armL=((-26,-6),(-66,-26)) if v<=0 else None,s=1.2,dark=True,a=cl((t-k)/.3),t=t)
    b=back(cl((t-k-.5)/.3))
    if v<1 and b>0:
        x0,y0=(690,850) if i<2 else (480,850); stone(c,lp(x0,X-75,v),lp(y0,FL-150,v*v)-90*math.sin(math.pi*v),1.5*b*(1-.45*v),lab if v<=0 else None,hot=i==2,rot=180*v)
def heavy(c,t):
    k,k2=T(5),T(6); bg(c,t,1150,.5,.55); mount(c,1,t); u=lp(.17,.33,(t-k+.2)/(T(7)-k)); sp=3.2
    if t<k2: head(c,'EVERY STEP','HEAVIER',col=WH); climber(c,u,t,3,sp)
    else:
        head(c,'“IT\'S THE','MOUNTAIN”',col=WH); x,y=ridge(u); c.save(); c.translate(x,y); c.rotate(12); bag(c,-58,-14,.8,3); fig(c,0,0,armR=((26,-20),(56,-62)),armL=((-12,22),(-26,48)),s=.8,sub=False,t=t); c.restore()
    x,y=ridge(u); [c.drawCircle(x+26+34*((t*1.3+i/3)%1),y-150+60*((t*1.3+i/3)%1),4,F(al(0xFF9FD0FF,1-((t*1.3+i/3)%1)))) for i in range(3)]
def night(c,t):
    k,k1,k2,k3,k4=T(7),T(8),T(9),T(10),T(11); bg(c,t,540,.8,lp(.55,1.25,ss(k3,k3+.5,t))); moonp(c,835,640,40)
    p1=k1+.35; p2=k1+(T(9)-k1)*.62; go=k3+.25; n=3-(t>p1)-(t>p2)-(t>k2)
    if t<k1: head(c,'ONE NIGHT','HE OPENED IT',col=GL2)
    elif t<k2: head(c,'STILL IN THE BAG',f'{n} STONE'+('S' if n!=1 else ''),col=WH)
    elif t<k3: head(c,'THE HARDEST ONE','HIS OWN VOICE',col=GL2)
    else: head(c,'HE LET IT','GO',col=GRN)
    bag(c,330,FL+4,1.5,max(0,n),op=t>k+.8)
    for a,x,l in((p1,740,'“NOT SMART”'),(p2,900,'“BE REALISTIC”')):
        v=cl((t-a+.35)/.5)
        if v>0: stone(c,lp(330,x,v),lp(FL-160,FL-30,v)-190*math.sin(math.pi*v),1.0,None,rot=200*v,a=1 if t<k3 else 1-.6*cl((t-k3)/.5)); 
        if v>=1 and t<k2: txt(c,l,x+(0 if x<800 else 10),FL-90-(0 if x<800 else 48),28,0xFFC9CEE0,TX)
    if k2-.1<t<go: b=back(cl((t-k2+.1)/.3)); r=((24,-24),(34,-88)); fig(c,530,FL,((-24,-24),(-34,-88)),r,s=1.25,t=t); stone(c,530+3*math.sin(t*40)*(t<k3),FL-320,1.55*b+.001,'“IT\'S TOO LATE”',hot=True)
    elif t>=go:
        v=t-go; fig(c,530,FL,*UP(t),s=1.25,t=t); 
        for j in range(16): R=random.Random(j); an=R.uniform(0,6.28); sp=R.uniform(140,460); c.drawCircle(530+math.cos(an)*sp*v,FL-320+math.sin(an)*sp*v+260*v*v,R.uniform(5,13)*(1-cl(v/1.3)),F(al(GLD if j%2 else ST,1-cl(v/1.3))))
        c.drawCircle(530,FL-320,300,skia.Paint(Shader=skia.GradientShader.MakeRadial((530,FL-320),300,[al(GL2,.8*(1-cl(v/.6))),0])))
    else: fig(c,530,FL,armL=((-26,4),(-70,10)) if t>k+.5 else None,s=1.25,look=-.6,t=t)
def top(c,t):
    k,k2,k3=T(11),T(12),T(13); bg(c,t,1150,.55,1.2); mount(c,1,t); u=lp(.33,1.0,ss(k,k2+1.2,t))
    if t<k2: head(c,'THE MOUNTAIN','SAME SIZE',col=WH)
    else: head(c,'THE BAG','EMPTY',col=GRN)
    if u<.995: climber(c,u,t,-1,11)
    else: x,y=ridge(1); fig(c,x-2,y,*UP(t),s=.8,sub=False,t=t)
def ask(c,t):
    k=T(13); u=t-k; bg(c,t,540,.75,1.15); head(c,"WHAT'S IN",'YOUR BAG?',col=GL2,sc=1+.012*math.sin(t*4)); bag(c,540,FL+4,3.0*back(cl((u+.2)/.35)),2,op=1)
    for i,l in enumerate(('“not smart”','“too old”','“what will they say”','“too late”')):
        v=cl((u-.35-i*.28)/.5)
        if v>0: x=(270,800,300,790)[i]; y=(860,800,690,620)[i]; txt(c,l,lp(540,x,v),lp(FL-270,y,v)+7*math.sin(t*2+i),38,0xFFC9CEE0,TX,a=v*.9)
draw,SC=film([(0,c0),(T(2)-.2,stones),(T(5)-.2,heavy),(T(7)-.3,night),(T(11)-.25,top),(T(13)-.25,ask)])
