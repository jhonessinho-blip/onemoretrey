// Casa que cresce em etapas. Lote 10 x 20. Casa x 2..8: estudio d 4..9, fase 2 d 9..16, fase 3 por cima da fase 2.
lot(10,20,at('a1',.1),at('a2',.2),at('g1',.3));
B(0,10,-.05,.03,0,20,M.dirt,{sh:false});
// fundacao para a casa inteira, desde o primeiro dia
const tf=at('a2',-.15),fx=[2.15,5,7.85],fd=[4.2,8.9,12.5,15.8];let q=0;
for(const d of fd)for(const x of fx)G(tf+(q++)*.04,'drop',x,d,()=>{B(x-.4,x+.4,.03,.22,d-.4,d+.4,M.conc);if(d>9)for(const[a,b]of[[-.07,-.07],[.07,-.07],[-.07,.07],[.07,.07]])cyl(x+a,.2,.9,d+b,.016,C('#7c4a30'),.016,5)});
for(const d of fd)G(tf+.25,'rise',5,d,()=>B(2,8,.03,.2,d-.12,d+.12,M.conc));for(const x of fx)G(tf+.35,'rise',x,10,()=>B(x-.12,x+.12,.03,.2,4.2,15.8,M.conc));
// FASE 1 estudio 6 x 5
const s0=at('a2',.35),s1=at('b1',.45),pz=[at('g1',.28),at('g1',.75)];
G(s0-.1,'slide',5,6.5,()=>{B(1.9,8.1,.1,F,3.9,9.1,M.conc);B(2,8,F,F+.02,4,9,M.wood,{sh:false});B(5.7,8,F+.02,F+.03,6.9,9,M.wet,{sh:false})});
const A=wall('#f3eee3',F,H1,[s0,s1],pz);
wx(2,8,4,F,H1,[[2.6,5,.95,2.4],[6,6.95,F,2.4]],A);wx(2,8,8.85,F,H1,[],A);wd(4.15,8.85,2,F,H1,[[5.4,7,1,2.4]],A);wd(4.15,8.85,7.85,F,H1,[[7.5,8.2,1.7,2.3]],A);
wd(6.9,8.85,5.6,F,H1,[[7.1,7.8,F,2.35]],A,.1);wx(5.7,7.85,6.8,F,H1,[],A,.1);
G(s1,'pop',3.8,4,()=>winx(2.6,5,.95,2.4,4,3),.95);G(s1+.06,'pop',6.5,4,()=>{B(6,6.95,F,2.4,4.04,4.1,C('#c9502a'));B(6.75,6.82,1.1,1.5,3.98,4.04,steel)},F);G(s1+.12,'pop',2,6.2,()=>wind(5.4,7,1,2.4,2,2),1);G(s1+.16,'pop',7.85,7.8,()=>wind(7.5,8.2,1.7,2.3,7.85,1),1.7);
const fb=at('b2',0);
G(fb,'drop',3,7.6,()=>bed(2.4,4,6.6,8.7,F,'#2f7f86','d1'),F);G(fb+.1,'pop',4.5,8.5,()=>{B(4.3,4.8,F,F+.5,8.3,8.8,C('#8a5a34'));cyl(4.55,F+.5,F+.8,8.55,.1,C('#f2b21b'),.16)},F);
G(at('b2',.3),'drop',7.5,5.5,()=>{B(7.2,7.83,F,F+.88,4.3,6.7,C('#2f5d50'));B(7.15,7.83,F+.88,F+.94,4.3,6.75,C('#efece6'));B(7.3,7.75,F+.94,F+.96,5.4,6,black);B(7.3,7.75,F+.9,F+.95,4.5,4.95,steel)},F);
G(at('b2',.45),'drop',4.9,5.3,()=>{B(4.4,5.4,F+.7,F+.76,4.8,5.6,C('#9a6337'));B(4.86,4.94,F,F+.7,5.16,5.24,black)},F);G(at('b2',.5),'pop',4.1,5.2,()=>chair(4.1,5.2,Math.PI/2),F);G(at('b2',.55),'pop',5.7,5.2,()=>chair(5.7,5.2,-Math.PI/2),F);
G(at('b2',.68),'drop',7,7.9,()=>{cyl(6.3,F,F+.4,8.4,.2,white,.22);B(6.1,6.5,F+.3,F+.8,8.6,8.82,white);B(6.9,7.8,F+.03,F+.08,7.9,8.8,white);B(6.88,6.91,F+.05,F+1.9,7.9,8.8,glass)},F);
// laje do estudio (vira terraco) com esperas
const tl=at('b3',.05);G(tl,'slide',5,6.5,()=>B(1.9,8.1,H1,S2,3.9,9,M.conc));
// pote de economias na frente
const JX=9,JD=2.6,tj=at('b3',.75);
G(tj,'pop',JX,JD,()=>{cyl(JX,.05,.15,JD,.62,C('#8a5a34'),.62,26);const j=cyl(JX,.15,1.85,JD,.55,glass,.55,26);j.castShadow=false;cyl(JX,1.85,1.97,JD,.58,C('#c9502a'),.58,26)});
const gold=C('#ffc928',{metalness:.35,roughness:.3,emissive:'#a86a00',emissiveIntensity:.35}),coins=[];{let n=0;for(let l=0;l<15;l++)for(let k=0;k<5;k++){const a=k*1.2566+l*.55;const m=new T.Mesh(new T.CylinderGeometry(.17,.17,.07,18),gold);m.castShadow=true;S.add(m);coins.push({m,x:X(JX)+Math.cos(a)*.3,z:Z(JD)+Math.sin(a)*.3,y:.19+l*.1,t:at('c1',.05)+n*(n<45?.07:0)+(n>=45?at('f2',.3)-at('c1',.05)+(n-45)*.05:0),n});n++}}
LAPSE.push([at('c1',.3),at('c1',1)+.35,2],[at('e2',1)-.1,at('f1',.22),1],[at('f2',1)-.1,at('g1',.25),1]);
// FASE 2 d 9..16
const t2=at('d1',.05);
G(t2-.1,'slide',5,12.5,()=>{B(1.9,8.1,.1,F,9,16.1,M.conc);B(2,8,F,F+.02,9,16,M.tile,{sh:false});B(2,5.2,F+.02,F+.03,12.4,16,M.wood,{sh:false})});
const A2=wall('#f3eee3',F,H1,[t2,at('d1',.55)],pz);
wd(9,16,2,F,H1,[[9.5,10.4,F,2.4],[13.2,15,1,2.4]],A2);wd(9,15.85,7.85,F,H1,[],A2);wx(2,8,15.85,F,H1,[[5.5,7.6,F,2.45]],A2);wx(2.15,5.2,12.3,F,H1,[],A2,.1);wd(12.4,15.85,5.15,F,H1,[[12.6,13.4,F,2.35]],A2,.1);
const w2=at('d1',.58);G(w2,'pop',2,10,()=>{B(2.02,2.08,F,2.4,9.5,10.4,C('#8a4f2a'))},F);G(w2+.05,'pop',2,14,()=>wind(13.2,15,1,2.4,2,2),1);G(w2+.1,'pop',6.5,15.85,()=>winx(5.5,7.6,F,2.45,15.85,2),F);
G(w2-.1,'pop',4.2,10.8,()=>B(3,5.8,F+.02,F+.05,9.9,11.9,C('#d9c7a4'),{sh:false}),F);G(w2,'drop',4.3,11.7,()=>{seat(3.1,5.3,11.35,12.2,F,'#e0733a','d1')},F);G(w2+.1,'pop',4.2,10.6,()=>{B(3.7,4.7,F+.3,F+.37,10.3,10.9,C('#9a6337'));for(const[a,b]of[[3.8,10.4],[4.6,10.4],[3.8,10.8],[4.6,10.8]])cyl(a,F,F+.3,b,.03,black)},F);G(w2+.2,'pop',4.2,9.3,()=>{B(3.4,5.2,F,F+.4,9.1,9.45,C('#9a6337'));B(3.6,5,F+.48,F+1.3,9.15,9.2,black)},F);G(w2+.25,'pop',6.3,9.6,()=>plant(6.3,9.6,F,1.2),F);
G(at('d2',.05),'drop',3.7,14.6,()=>{bed(2.9,4.6,13.6,15.75,F+.02,'#3a6fb0','d1');B(2.3,2.75,F,F+.5,15.3,15.75,C('#8a5a34'))},F);
const st=at('d3',.0);for(let i=0;i<15;i++)G(st+i*.055,'drop',7.4,15.4-i*.25,()=>{const d=15.55-i*.25,y=F+(i+1)*(S2-F)/15;B(7,7.84,y-.07,y,d-.27,d,C('#b27a46'))});
// laje 2 com vao da escada e esperas
const te=at('e1',-.1);
G(te,'slide',5,12.5,()=>{B(1.9,6.95,H1,S2,9,16.1,M.conc);B(6.95,8.1,H1,S2,9,11.9,M.conc);B(6.95,8.1,H1,S2,15.6,16.1,M.conc)});
const bars=[];for(const d of[9.15,12.5,15.8])for(const x of fx){if(d==12.5&&x==7.85)continue;const g=G(te+.45+(q++%9)*.04,'rise',x,d,()=>{for(const[a,b]of[[-.08,-.08],[.08,-.08],[-.08,.08],[.08,.08]])cyl(x+a,S2,S2+1.15,d+b,.03,C('#b3532a'),.03,6)},S2);AN[AN.length-1].out=at('f1',.6)}
// fantasma do 2o andar
const ghost=new T.Group();S.add(ghost);{const gm=new T.MeshBasicMaterial({color:'#39a8ff',transparent:true,opacity:.28,depthWrite:false}),m=new T.Mesh(new T.BoxGeometry(6,2.7,7),gm);m.position.set(X(5),S2+1.35,Z(12.5));const e=new T.LineSegments(new T.EdgesGeometry(m.geometry),new T.LineBasicMaterial({color:'#e8f6ff'}));e.position.copy(m.position);ghost.add(m,e);ghost.userData.m=gm}
// FASE 3
const t3=at('f1',.3),A3=wall('#f3eee3',S2,H2,[t3,at('f1',.9)],pz),A3b=wall('#2f6f73',S2,H2,[t3,at('f1',.9)],pz);
G(t3-.2,'rise',5,12.5,()=>{B(2,6.95,S2,S2+.02,9,16,M.wood,{sh:false});B(6.95,8,S2,S2+.02,9,11.9,M.wood,{sh:false});B(5.3,6.9,S2+.02,S2+.03,13.6,16,M.wet,{sh:false})},S2);
wx(2,5.2,9,S2,H2,[[2.7,4.5,4.1,5.4]],A3);wx(5.2,8,9,S2,H2,[[5.7,7.5,S2,5.5]],A3b);wx(2,8,15.85,S2,H2,[[2.6,4.2,4.2,5.4],[5.7,6.4,4.8,5.4]],A3);wd(9.15,15.85,2,S2,H2,[[10,11.4,4.2,5.4],[13.4,14.8,4.2,5.4]],A3);wd(9.15,15.85,7.85,S2,H2,[],A3);
wd(9.15,15.85,5.1,S2,H2,[[11.2,11.95,S2,5.3],[12.7,13.4,S2,5.3]],A3,.1);wx(2.15,5.1,12.3,S2,H2,[],A3,.1);wx(5.2,6.9,13.5,S2,H2,[[5.5,6.2,S2,5.3]],A3,.1);wd(13.5,15.85,6.9,S2,H2,[],A3,.1);
const w3=at('f1',.9);G(w3,'pop',3.6,9,()=>winx(2.7,4.5,4.1,5.4,9,2),4.1);G(w3+.05,'pop',6.6,9,()=>winx(5.7,7.5,S2,5.5,9,2),S2);G(w3+.1,'pop',2,10.7,()=>wind(10,11.4,4.2,5.4,2,2),4.2);G(w3+.14,'pop',2,14,()=>wind(13.4,14.8,4.2,5.4,2,2),4.2);G(w3+.18,'pop',3.4,15.85,()=>winx(2.6,4.2,4.2,5.4,15.85,2),4.2);
const fq=at('f2',0);G(fq,'drop',3.6,10.8,()=>{bed(2.7,4.3,10,12.15,S2+.02,'#e8663c','d1')},S2);G(fq+.12,'drop',3.6,14.5,()=>{bed(2.4,3.3,13.6,15.7,S2+.02,'#f2b21b','d1');bed(3.9,4.8,13.6,15.7,S2+.02,'#57b894','d1')},S2);G(fq+.2,'drop',6,14.8,()=>{B(5.4,6.8,S2,S2+.55,15,15.8,white);cyl(6.5,S2,S2+.4,14.2,.2,white,.22)},S2);G(fq+.25,'pop',6.5,10.6,()=>{B(5.9,7.3,S2+.02,S2+.05,9.9,11.3,C('#8fc7c1'),{sh:false})},S2);
const tt=at('f2',.5);G(tt-.1,'rise',5,6.5,()=>B(1.9,8.1,S2,S2+.03,3.9,9,M.deck,{sh:false}),S2);G(tt,'pop',5,4,()=>rail(1.95,8.05,3.95,8.95,S2,'flr'),S2);G(tt+.2,'drop',4,6.3,()=>{cyl(4,S2,S2+.7,6.3,.05,black);cyl(4,S2+.7,S2+.76,6.3,.6,C('#9a6337'),.6,24);const u=new T.Mesh(new T.ConeGeometry(1.4,.5,10),C('#f2603c',{flatShading:true}));u.position.set(X(4),S2+2.3,Z(6.3));add(u);cyl(4,S2+.7,S2+2.2,6.3,.035,white)},S2);G(tt+.32,'pop',3,6.3,()=>chair(3,6.3,Math.PI/2,'#2f7f86',S2),S2);G(tt+.38,'pop',5,6.3,()=>chair(5,6.3,-Math.PI/2,'#2f7f86',S2),S2);G(tt+.45,'pop',7.3,8.3,()=>plant(7.3,8.3,S2,1.3),S2);G(tt+.5,'pop',7.4,4.7,()=>plant(7.4,4.7,S2,1.1),S2);
// FASE 4
const tg=at('g1',.24);G(tg-.25,'slide',5,12.5,()=>B(2,8,H2,H2+.08,9,16,white));const rf=tileRoof(tg,2,8,9,16,H2+.08,1.45,C('#f3eee3'),7);solar(at('g1',.66),rf,2.7,4,1);
const ty=at('g1',.8);G(ty,'none',5,10,()=>{B(0,10,-.02,.05,0,20,M.grass,{sh:false})});G(ty,'rise',6.5,2,()=>B(6,7,0,.08,-.12,4,M.conc,{sh:false}));G(ty+.05,'rise',1,7,()=>B(1,1.9,0,.08,-.12,10.5,M.conc,{sh:false}));
G(ty+.1,'pop',1,2,()=>tree(.6,2.6,.7));G(ty+.18,'pop',4.6,3.5,()=>{for(let i=0;i<7;i++)sph(2.5+i*.45,.25,3.55,.24,C(['#4f9a3d','#e8453c','#62ad45','#f2b21b'][i%4]))});G(ty+.25,'pop',2,18,()=>tree(2,18.2,1.1));G(ty+.3,'rise',5,10,()=>{const w=C('#efe9dc');B(-.05,.1,0,1.1,0,20,w);B(9.9,10.05,0,1.1,0,20,w);B(0,10,0,1.1,19.9,20.05,w)});
// gente
const trey=person(5,2.2,{helmet:1,shirt:'#e9eef2',pants:'#33547e',s:1.15});
const n1=pp(at('e1',.02),-.9,8.2,{shirt:'#7a5bb0',skin:'#e6b18c',hair:'#6b3a1d',r:1.2}),n2=pp(at('e1',.1),-1,9.6,{shirt:'#3f8f5a',skin:'#8d5a3a',hair:'#1c1310',r:1.3});
const tn=pp(at('g2',.35),6.4,2.6,{shirt:'#f2b21b',skin:'#c98a5e',hair:'#2a1a12',long:1,r:0});
const sc=G(at('g2',.5),'pop',6.85,2.5,()=>{B(6.85,7.25,.1,.75,2.4,2.65,C('#c9502a'));B(7,7.1,.75,.95,2.5,2.55,black)});
lamps([[4,2.3,6.5],[4.5,2.3,10.8],[3.5,5.2,10.8],[3.5,5.2,14],[6.3,5.2,10.5]]);
// camera
const K=[[0,6.6,3.2,-3.6,5,1.5,3,42],[at('a1',.6),7.6,6,-6.5,5,.5,6,42],[at('a2',.3),11,20,-10,5,0,9.5,42],[at('a2',.95),9.5,16,-8,5,.4,8.5,42],
[at('b1',.5),4,12.5,-4.5,5,.5,6.6,42],[at('b2',.3),4.4,14,1,4.8,.4,6.6,42],[at('b2',1),5.8,13,1.8,5.6,.4,6.9,42],[at('b3',.35),12,10,-8,5,1.4,6.3,42],[at('b3',.95),11.8,7,-6.4,6,1.4,5,42],
[at('c1',.2),11.2,4.2,-3.2,8.4,1.1,3,42],[at('c1',.95),10,3.9,-3.4,8.2,1.2,3,42],
[at('d1',.3),-1,17,5,5,.6,12,42],[at('d1',.95),1.2,13.5,7.5,4.6,.5,11.9,42],[at('d2',.6),2.6,11,9.8,4.1,.5,14,42],[at('d3',.5),2.3,10,10,6.3,1.6,13.3,42],
[at('e1',.25),-9.5,11.5,-3.5,3.6,2.6,9.5,42],[at('e1',.95),-7.5,9.8,-1.5,3.6,2.8,9.5,42],[at('e2',.4),-4,13,-7,5,2.6,10,42],[at('e2',1),1,14,-8.5,5,2.6,10,42],
[at('f1',.45),13,16,-6,5,3.4,11,42],[at('f1',1),8,18,-1.5,5,3.4,11.5,42],[at('f2',.25),4.4,15.5,6.2,4.2,3.4,12.4,42],[at('f2',.45),4.2,15,5,4.3,3.3,11.2,42],[at('f2',.95),1,10.5,-3.5,4.8,3.4,7,42],
[at('g1',.35),15,14,-8,5,3.6,9.5,42],[at('g1',.95),8,13,-11,5,3.2,8.5,42],[at('g2',.4),8.6,3.6,-4.6,6.2,1.3,3.4,42],[at('g2',1),8.9,3.4,-4.2,6.4,1.3,3.2,42],
[at('h1',.25),14,13,-12,5,2.6,8.5,42],[at('h1',.95),9,16,-15,5,2.4,8.5,42],[at('h2',-.05),8,15.5,-15,5,2.4,8.5,42],[at('h2',-.049),-3.5,9.5,-13,5,2.6,7,42],[at('h3',.5),4,7,-15,5,2.9,6,42],[V.dur,6,6.2,-15.6,5,3,6,42]];
const LB=[['a',at('b2',.05),at('b2',1)+.1,'BED',3.2,1.5,7.6,'#2f7f86'],['a',at('b2',.35),at('b2',1)+.1,'KITCHEN',7.4,1.9,5.4,'#2f5d50'],['a',at('b2',.72),at('b2',1)+.1,'BATHROOM',6.7,2.1,8.2,'#3a8fd0'],
['a',at('c1',.25),at('c1',1)+.1,'SAVINGS',JX,2.6,JD,'#d9a014'],['a',at('d1',.7),at('d1',1)+.2,'LIVING ROOM',4.2,1.7,11,'#e0733a'],['a',at('d2',.1),at('d3',.3),'BEDROOM',3.7,1.7,14.5,'#3a6fb0'],['a',at('d3',.45),at('d3',1)+.15,'TO NOWHERE',7.3,3.9,12.3,'#c9502a'],
['a',at('e1',.35),at('e1',1)+.1,'STARTER BARS',5,5,12.5,'#b3532a'],['a',at('f2',.05),at('f2',.48),'BEDROOM 2',3.6,4.5,11,'#e8663c'],['a',at('f2',.14),at('f2',.48),'BEDROOM 3',3.6,4.5,14.3,'#d9a014'],['a',at('f2',.62),at('f2',1)+.1,'TERRACE',4.4,5.3,5.6,'#2f7f86'],['a',at('g2',.5),at('g2',1)+.2,'RENTED',6.5,3,4,'#3f9a4a']];
const BIG=[[at('a2',.2),at('a2',1)+.1,'1 ROOM'],[at('b1',.02),at('b1',.42),'YEAR 1'],[at('b1',.46),at('b1',1)+.1,'30 m²'],[at('d1',.02),at('d1',.6),'YEAR 3'],[at('e2',.45),at('e2',1)+.1,'2 FLOORS'],[at('f1',.02),at('f1',.6),'YEAR 6'],[at('g1',.02),at('g1',.6),'YEAR 8'],[at('h1',.62),at('h1',1)+.15,'1 ROOM AT A TIME']];
const SOUNDS=[['whoosh',at('a1',.5)],['whoosh',at('c1',.1)],['lapse',at('c1',.3)],['whoosh',at('d1',.1)],['whoosh',at('e1',.1)],['lapse',at('e2',1)-.1],['lapse',at('f2',1)-.1],['whoosh',at('g2',.1)],['whoosh',at('h1',.1)],['whoosh',at('h2',0)],['shine',at('e2',.5)],...coins.filter((c,i)=>i%2==0).map(c=>['coin',c.t+.35])];
const evening=t=>t<at('h2',-.05)?0:mix(.55,1,ss((t-at('h2'))/2));
function update(t){
 for(const c of coins){const k=(t-c.t)/.38;c.m.visible=k>0;c.m.position.set(c.x,c.y+1.9*(1-cl(k))**1+(k<1?.2*(1-k):0),c.z);c.m.rotation.set(k<1?k*6:0,0,k<1?.6*(1-k):0)}
 const gk=ss((t-at('e2',.4))/.3)*(1-ss((t-at('f1',.3))/.3));ghost.visible=gk>.01;ghost.userData.m.opacity=.45*gk*(.8+.2*Math.sin(t*9));
 if(t<at('a2',.1)){P0(trey,5,2.2,.1);pose(trey,t,'idle');trey.h.rotation.x=.2;trey.h.rotation.y=Math.sin(t*5)*.35;trey.la.rotation.z=-.7;trey.ra.rotation.z=.7}
 else if(t<at('a2',.9)){const w=cl((t-at('a2',.1))/1);P0(trey,mix(5,8.9,w),mix(2.2,2.8,w),w<1?1.5:-.6);pose(trey,t,w<1?'walk':'point')}
 else if(t<at('b3',.6)){P0(trey,8.9,2.8,-.5);pose(trey,t,'wave')}
 else if(t<at('d1',0)){P0(trey,7.7,2.1,.75);pose(trey,t,'point');trey.ra.rotation.x=-1.9+Math.sin(t*10)*.35}
 else if(t<at('e1',0)){P0(trey,7.7,2.1,.4);pose(trey,t,'wave')}
 else if(t<at('f1',0)){P0(trey,5,7.6,-.9,S2);pose(trey,t,t<at('e2',.3)?'idle':'up')}
 else if(t<at('h1',0)){P0(trey,8.2,2.2,t>at('g2')?-1.4:0);pose(trey,t,'wave')}
 else{P0(trey,5,1.4,.1);pose(trey,t,t<at('h3',0)?'wave':'point')}
 const h=t>at('e1')&&t<at('e2',.35);pose(n1,t,h?'laugh':'idle');pose(n2,t+.3,h?'laugh':'idle');if(t>at('f1',.2)){n1.g.visible=n2.g.visible=false}
 pose(tn,t,'wave');
}
