import spot; spot.load('bucket')
from spot import *
RD=0xFFFF8A6A; CX=640; BT,BB=850,1175; TW,BW=190,140
HOL=[(-1,.30),(1,.52),(-1,.74)]
def side(sg,f): return CX+sg*lp(BW,TW,f),lp(BB,BT,f)
def bill(c,x,y,rot,s=1,a=1,col=GRN):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.drawRect(skia.Rect(-26,-13,26,13),F(al(0xFF17814A if col==GRN else 0xFF6A2A20,a))); c.drawRect(skia.Rect(-26,-13,26,13),S(al(col,a),2.5)); c.drawCircle(0,0,6,S(al(col,a),2)); c.restore()
def pour(c,t,rate,a=1):
    n=int(rate); 
    for i in range(n): v=(t*1.5+i/n)%1; bill(c,CX+(i*53%90-45),lp(560,BT+120,v*v),(i*70+t*150)%360,.9,a*min(1,v*6))
    c.drawPath(P([(CX-70,540),(CX+70,540),(CX+52,578),(CX-52,578)],True),F(0xFF14161F)); c.drawPath(P([(CX-70,540),(CX+70,540),(CX+52,578),(CX-52,578)],True),S(GLD,3.5))
def bucket(c,t,lev,leak=1,plug=0,hl=-1,xray=0):
    q=P([(CX-TW,BT),(CX+TW,BT),(CX+BW,BB),(CX-BW,BB)],True); c.drawPath(q,F(0xFF0B0D15))
    if lev>0:
        c.save(); c.clipPath(q,skia.ClipOp.kIntersect,True); y=lp(BB,BT,lev); c.drawRect(skia.Rect(CX-TW,y,CX+TW,BB),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,y),(0,BB)],[0xFF1FA85A,0xFF0D5630]))); R=random.Random(2)
        for i in range(60): yy=BB-R.uniform(0,BB-BT)
        for r in range(int((BB-y)/24)+1):
            for k in range(8): bill(c,CX-168+k*48+(r%2)*22,BB-12-r*24,R.uniform(-9,9),.85,.9)
        c.restore(); c.drawLine(*side(-1,lev),*side(1,lev),gs(GRN,5,9,.8))
    c.drawPath(q,gs(GLD,8,12,.35)); c.drawPath(q,S(GLD,5)); c.drawLine(CX-TW-12,BT,CX+TW+12,BT,S(GL2,9)); 
    for i,(sg,f) in enumerate(HOL):
        x,y=side(sg,f); pl=plug>i
        if pl: b=back(cl((plug-i)*2.5)); r=rbox(x-30*b,y-26*b,x+30*b,y+26*b,8); c.drawPath(r,gs(GRN,6,9,.6)); c.drawPath(r,F(0xFF0F4A2A)); c.drawPath(r,S(GRN,4)); c.drawPath(P([(x-12*b,y),(x-3*b,y+10*b),(x+13*b,y-11*b)]),S(WH,5))
        else:
            c.drawOval(skia.Rect(x-15,y-20,x+15,y+20),F(0xFF000000)); c.drawOval(skia.Rect(x-15,y-20,x+15,y+20),S(RD,4)); 
            if hl==i: c.drawOval(skia.Rect(x-24,y-30,x+24,y+30),gs(RD,7,9,.9))
            if leak>0:
                for j in range(6): v=(t*1.25+j/6+i*.3)%1; bill(c,x+sg*(24+150*v),min(FL+4,y+30*v+520*v*v*.9),(j*60+t*200)%360,.72,leak*min(1,(1-v)*3),RD)
def man(c,t,*a,x=250,**k): fig(c,x,FL,*a,s=1.2,t=t,**k)
def earn(c,t):
    k1,k2,k3=T(1),T(2),T(3); amt=3000 if t<k1+1.5 else 4000 if t<k3+.35 else 5000; br=(2.6<t<k1) or (k2<t<k3) or t>k3+1.35
    bg(c,t,CX,1,.9); a0=[a for a in(0,k1+1.5,k3+.35) if t>=a][-1]; head(c,'BROKE' if br else 'EVERY MONTH',f'${amt:,}',col=RD if br else GRN,sc=1+.12*max(0,1-(t-a0)/.2))
    pour(c,t,7 if amt==3000 else 11 if amt==4000 else 15); bucket(c,t,.07+.02*math.sin(t*3),leak=1)
    man(c,t,*(((-20,26),(-40,8)),((20,26),(40,8))) if br else UP(t) if t-a0<1 else (None,PT),look=0 if br else .5)
    if t>k3+1.35 or(k2<t<k3): txt(c,'$0',250,FL-240,60,RD,TX,glow=8)
def think(c,t):
    k,k2=T(4),T(5); bg(c,t,CX,.8,lp(1,.6,ss(k2,k2+.5,t)))
    if t<k2: head(c,'“I JUST NEED','MORE MONEY”',col=WH); pour(c,t,15); bucket(c,t,.07); man(c,t,None,((26,-24),(40,-84)),look=.5)
    else: head(c,'ONE NIGHT','HE LOOKED DOWN',col=GL2); moonp(c,190,650,38); pour(c,t,5,.6); bucket(c,t,.06,hl=int(t*3)%3); man(c,t,None,((26,8),(66,22)),x=lp(250,330,ss(k2,k2+1,t)),look=.9)
def holes(c,t):
    ks=[T(6),T(7),T(8)]; i=2 if t>=ks[2]-.1 else 1 if t>=ks[1]-.1 else 0; u=t-ks[i]; bg(c,t,CX,.8,.75); head(c,f'HOLE {i+1}',('TO IMPRESS','TIRED SHOPPING','FORGOTTEN')[i],col=RD); pour(c,t,8,.7); bucket(c,t,.06,hl=i); x,y=side(*HOL[i]); X,Y=(240,740) if i!=1 else (930,690); b=back(cl((u-.1)/.3))
    man(c,t,None,((26,-8),(68,-14)) if i!=1 else ((26,-20),(58,-60)),x=215,look=.6)
    if b>0:
        c.drawLine(X+(110 if i!=1 else -10),Y+(40 if i!=1 else 95),x-(30 if i!=1 else -26),y-(10 if i!=1 else 26),S(al(RD,.7*cl(b)),3)); c.save(); c.translate(X,Y); c.scale(b*1.12,b*1.12); r=rbox(-118,-95,118,95,18); c.drawPath(r,F(0xFF120B0C)); c.drawPath(r,S(RD,3.5))
        if i==0:
            q=skia.Path(); q.moveTo(-85,22); q.lineTo(-80,-4); q.lineTo(-42,-10); q.lineTo(-18,-38); q.lineTo(30,-38); q.lineTo(54,-8); q.lineTo(86,0); q.lineTo(86,22); q.close(); c.drawPath(q,S(WH,4.5)); [ (c.drawCircle(z,24,16,F(0xFF120B0C)),c.drawCircle(z,24,16,S(WH,4.5))) for z in(-46,50)]
        elif i==1:
            c.drawPath(rbox(-46,-22,46,58,8),S(WH,4.5)); a=skia.Path(); a.addArc(skia.Rect(-24,-52,24,8),180,180); c.drawPath(a,S(WH,4.5)); txt(c,'SALE',0,32,30,WH,TX)
        else:
            for z in range(4): on=(t*4+z)%4<2; c.drawPath(rbox(-88+z*46,-28,-52+z*46,8,7),S(WH if on else 0xFF7A6A6C,4)); txt(c,'$',-70+z*46,1,26,WH if on else 0xFF7A6A6C,TX)
            txt(c,'EVERY MONTH',0,52,24,RD,TM,sp=2)
        c.restore()
def close_(c,t):
    k,k2,k3=T(9),T(10),T(11); a=k+2.15; pl=0
    for j in range(3): pl+=cl((t-a-j*.42)/.4)
    y1=ss(k3+.1,k3+1.5,t); y5=ss(k3+1.9,k3+3.2,t); lev=.07+.05*ss(k2,k2+.8,t)+.18*y1+.62*y5; bg(c,t,CX,1,lp(.75,1.25,ss(k2,k3+3,t)))
    if t<k2: head(c,'NO RAISE' if t<a-.2 else 'HE CLOSED','SAME PAY' if t<a-.2 else 'THE HOLES',col=WH if t<a-.2 else GRN)
    elif t<k3: head(c,'STAYED THIS MONTH','$500',col=GRN,sc=back(cl((t-k2)/.25))+.001)
    elif t<k3+1.8: head(c,'YEAR 1',f'${int(6000*y1):,}',col=GRN)
    else: head(c,'YEAR 5',f'${int(lp(6000,30000,y5)):,}',col=GRN)
    pour(c,t,9); bucket(c,t,lev,leak=1 if pl<=0 else 0 if pl>=3 else .6,plug=pl)
    if t>k3+3.0: man(c,t,*UP(t))
    else: j=min(2,int(pl)); man(c,t,None,((26,4),(70,10+14*math.sin(t*14))) if 0<pl<3 else PT,x=330 if t<k2 else 250,look=.6)
def lesson(c,t):
    k,k2=T(12),T(13)
    if t<k2: bg(c,t,CX,.9,.8); head(c,'NOBODY GETS RICH','FILLING HOLES',col=WH); pour(c,t,17); bucket(c,t,.06,hl=int(t*4)%3); fig(c,230,FL,((-24,-34),(-34,-92)),((24,-34),(34,-92)),dark=True,s=1.2,t=t)
    else: bg(c,t,540,.9,1.1); head(c,'WHERE IS YOURS','LEAKING?',col=GL2,sc=1+.012*math.sin(t*4)); c.save(); c.translate(540-CX,0); bucket(c,t,.35-.2*cl((t-k2)/3),hl=int(t*3)%3); [txt(c,'?',*p,64,RD,TX,glow=9,a=.5+.5*math.sin(t*4+i)) for i,p in enumerate(((CX-280,1010),(CX+290,960),(CX-270,860)))]; c.restore()
draw,SC=film([(0,earn),(T(4)-.2,think),(T(6)-.2,holes),(T(9)-.2,close_),(T(12)-.25,lesson)])
