import spot; spot.load('penny')
from spot import *
COP=0xFFE0904A; CO2=0xFFFFC890
def coin(c,x,y,r,rot=0,gl=1,lab='1¢'):
    c.save(); c.translate(x,y); c.scale(max(.06,abs(math.cos(rot))),1)
    if gl: c.drawCircle(0,0,r*1.05,gp(COP,r*.5,.6*gl))
    c.drawCircle(0,0,r,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((-r*.3,-r*.35),r*1.5,[CO2,COP,0xFF8A4A1E]))); c.drawCircle(0,0,r,S(CO2,max(2,r*.05))); c.drawCircle(0,0,r*.8,S(0xFF8A4A1E,max(1.5,r*.035)))
    if r>14: txt(c,lab,0,r*.33,r*.95,0xFF5A2C0E,TB)
    c.restore()
def val(d): return 2**(d-1)/100
def money(v): return f'${v:,.2f}' if v<1000 else f'${v:,.0f}'
BX=lambda i:148+(i-1)*27
def bh(d): return max(3,val(d)/5368709.12*590)
def chart(c,t,day,mil=1,ghost=0):
    n=int(day)
    if mil>0:
        y=FL-1e6/5368709.12*590
        for x in range(120,970,34): c.drawLine(x,y,x+18,y,S(al(GRN,.8*mil),3))
        txt(c,'$1 MILLION',150,y-14,30,GRN,TX,a=mil,al_=0)
    for i in range(1,31):
        x=BX(i); c.drawLine(x-9,FL+9,x+9,FL+9,S(al(GLD if i<=day else 0xFF343A55,.9),3))
        if i<=day:
            k=1 if i<n else back(cl((day-n)*3+.35)); h=bh(i)*min(1.05,k); r=skia.Rect(x-10,FL-h,x+10,FL); g=val(i)>=1e6; col=GRN if g else COP
            if h>8: c.drawRect(r,gs(col,5,9,.6))
            c.drawRect(r,F(0xFF0F4A2A if g else 0xFF5A3214)); c.drawRect(r,S(col,3))
def who(c,day,t,l=None,r=None,s=.62,**k): i=max(1,int(day)); x=BX(i); y=FL-bh(i); fig(c,x,y,l,r,s=s,sub=False,t=t,**k); return x,y
def pick(c,t):
    k,k2=T(1),T(2); bg(c,t,wide=1.15); a=back(cl((t-.2)/.35)); b=back(cl((t-k-.15)/.3))
    if t<k: head(c,'OPTION 1','$1,000,000',col=GRN,sc=a+.001)
    elif t<k2: d=cl((t-k-1.3)/1.7); head(c,'OPTION 2 · DOUBLES EVERY DAY','1 PENNY' if d<=0 else f'30 DAYS',col=CO2)
    else: head(c,'MOST PEOPLE TAKE','THE MILLION',col=GRN)
    for j,(x,n) in enumerate(((165,7),(255,11),(345,9))): cash(c,x,FL,n*cl((t-.15-.08*j)/.6)); 
    c.drawOval(skia.Rect(110,FL-14,400,FL+14),gp(GRN,24,.35))
    if b>0:
        p=skia.Rect(735,FL-150,865,FL); c.drawRect(p,F(0xFF14161F)); c.drawRect(p,S(GLD,3)); y=FL-215+6*math.sin(t*3); 
        dn=max(0,min(4,int((t-k-1.0)/.42)+1)) if t>k+1.0 else 0
        for j in range(2**dn-1,-1,-1): coin(c,800+(j%4-1.5*(dn>1)-(.5 if dn==1 else 0))*(46 if dn else 0),y-(j//4)*46,(52 if dn==0 else 34)*b,rot=.25*math.sin(t*2+j),gl=.6)
    if t<k2: fig(c,560,FL,armL=((-26,-6),(-70,-20)) if t<k else None,armR=PT if t>k else None,look=-.6 if t<k else .6,t=t)
    else:
        u=t-k2; fig(c,lp(560,655,ss(0,.4,u)),FL,armR=PT,look=.6,t=t)
        for j in range(5): x=lp(1130+j*95,425+j*27-(j%2)*14,ss(0,1.2,u-.06*j)); fig(c,x,FL-6*abs(math.sin(t*9+j)),armL=((-26,-10),(-64,-26)),dark=True,s=.88,a=cl(u*4),t=t)
def grow(c,t):
    ks=[(T(3)-.1,1),(T(3)+.75,5),(T(4)-.05,5.99),(T(4)+.7,10),(T(5)-.05,10.99),(T(5)+.8,20),(T(6),20.99)]; day=1
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t>=a: day=lp(x,y,cl((t-a)/(b-a)))
    quit_=t>T(6)-.05; day=min(day,20.99); bg(c,t,wide=1.15,power=lp(1,.5,ss(T(6),T(6)+.6,t)) if quit_ else 1); n=int(day); chart(c,t,day,mil=ss(T(4),T(4)+.6,t))
    if not quit_: head(c,f'DAY {n}',money(val(n)),col=CO2)
    else: head(c,'DAY 20','ALMOST EVERYONE QUITS',col=WH,sc=.82)
    if quit_:
        u=t-T(6); who(c,20,t,((-10,-20),(14,-52)),((10,-20),(-14,-52)),look=-.4,s=.8)
        for j in range(4): x=BX(20)+70+j*62+60*u*(1+.2*j); fig(c,x,FL-5*abs(math.sin(t*9+j)),dark=True,s=.72,sub=False,a=cl(u*3)*(1-cl((x-960)/110)),look=.6,t=t)
        coin(c,BX(20)-95,FL-40,34,rot=.2*math.sin(t*2),gl=.35)
    else:
        x,y=who(c,day,t,None,HOLD,s=.8); coin(c,x+52,y-178+4*math.sin(t*4),30,rot=t*2.2)
def boom_(c,t):
    k,k2=T(7),T(8); day=lp(20.99,27.6,ss(k+.1,k+1.75,t)); 
    if t>k+1.75: day=28+.9*cl((t-k-1.75)/.4)
    if t>k2+.3: day=29+.9*cl((t-k2-.3)/.4)
    if t>k2+1.2: day=30+.99*cl((t-k2-1.2)/.5)
    n=min(30,int(day)); bg(c,t,wide=1.2,power=1.15); chart(c,t,day); hit=t-(k2+1.2)
    head(c,f'DAY {n}',money(val(n)),col=GRN if n>=28 else CO2,sc=1+.10*max(0,1-abs(hit)/.15) if hit>-.15 else 1)
    kk=back(cl((day-int(day))*3+.35)); i=n; x=BX(i); y=FL-bh(i)*min(1.05,kk); up=n>=28; l,r=UP(t) if up else (None,PT); 
    fig(c,x,y,l,r,s=.8 if n<30 else .7,sub=False,t=t)
    if hit>0:
        R=random.Random(3)
        for j in range(30):
            v=(hit*.42+j/30)%1; xx=R.uniform(90,990); yy=lp(520,FL,v); 
            if hit*.42>j/30*.6: c.save(); c.translate(xx,yy); c.rotate(60*math.sin(t*3+j)); a=min(1,(1-v)*3)*.85; c.drawRect(skia.Rect(-24,-12,24,12),F(al(0xFF17814A,a))); c.drawRect(skia.Rect(-24,-12,24,12),S(al(GRN,a),2)); c.restore()
def real(c,t):
    k,k2,k3=T(9),T(10),T(11); bg(c,t,wide=.9)
    if t<k2:
        head(c,'REAL MONEY',"DOESN'T DOUBLE DAILY",col=WH,sc=.84); coin(c,540,800,120,rot=t*1.1); fig(c,330,FL,armR=((26,-20),(60,-62)),t=t)
        v=ss(k+.7,k+1.0,t); c.drawLine(420,920,420+240*v,920-240*v,S(0xFFFF8A6A,14)) if v>0 else None
    elif t<k3:
        wd=[('SKILLS',k2+.15),('SAVINGS',k2+.85),('BUSINESS',k2+1.45)]; head(c,'THE SAME','CURVE',col=GL2)
        for j,(w,a) in enumerate(wd):
            v=ss(a,a+.7,t); b=back(cl((t-a)/.25))
            if b>0:
                x=215+j*325; y=1010; r=rbox(x-140,y-190,x+140,y+90,16); c.drawPath(r,F(0xFF0A0C14)); c.drawPath(r,S(GLD,3)); txt(c,w,x,y+66,38,GL2,TX); q=skia.Path(); q.moveTo(x-110,y+10); [q.lineTo(x-110+220*z/40*v,y+10-165*((z/40*v)**5)) for z in range(41)]; c.drawPath(q,gs(GRN,8,10,.6)); c.drawPath(q,S(GRN,6))
    else:
        v=.80*ss(k3,k3+1.05,t)+.20*ss(k3+1.2,k3+1.65,t); go=t>k3+1.2; head(c,'FIRST' if not go else 'THEN','SLOWLY' if not go else 'ALL AT ONCE',col=WH if not go else GRN); f_=lambda z:(130+820*z,FL-20-560*z**9); q=skia.Path(); q.moveTo(*f_(0)); [q.lineTo(*f_(v*z/80)) for z in range(1,81)]; c.drawPath(q,gs(GRN if go else GLD,12,16,.6)); c.drawPath(q,S(GRN if go else GLD,8)); x,y=f_(v); l,r=UP(t) if go else (None,PT); fig(c,x,y,l,r,s=.75,sub=False,t=t)
def end(c,t):
    k=T(12); u=t-k; bg(c,t,wide=1.0,power=1.1); head(c,"DON'T QUIT ON",'DAY 20',col=GL2,sc=1+.012*math.sin(t*4))
    for i in range(1,31):
        q,r=(i-1)%10,(i-1)//10; x,y=540+(q-4.5)*84,680+r*92; on=i<=20+max(0,int((u-1.35)/.11)); on=i<=min(30,20+max(0,int((u-1.35)/.11))); b=rbox(x-34,y-34,x+34,y+34,9); g=i>20 and on; col=GRN if g else GLD if on else 0xFF343A55
        if i==20 or g: c.drawPath(b,gs(col,7,10,.7))
        c.drawPath(b,F(0xFF0F4A2A if g else 0xFF3A2A12 if on else 0xFF090B13)); c.drawPath(b,S(col,3.5)); txt(c,str(i),x,y+13,36,col if not on else WH,TX)
    l,r=UP(t) if u>2.2 else (None,HOLD); fig(c,540,FL,l,r,t=t); coin(c,606 if u<=2.2 else 540,FL-226 if u<=2.2 else FL-262,36,rot=t*2)
draw,SC=film([(0,pick),(T(3)-.2,grow),(T(7)-.2,boom_),(T(9)-.25,real),(T(12)-.25,end)])
