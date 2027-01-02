// Casa de 5 caixas de aco (conteineres). Lote 10 x 24.
// Caixa 1 (A) x .6..3.04 e caixa 2 (B) x 6.96..9.4, d 5.5..17.7. Vao x 3.04..6.96, d 8..17.7 = sala. Caixas 3 (C, d 5.5..7.94) e 4 (D, d 7.94..10.38) por cima, x 1.97..8.03.
// Caixa 5 (P) x 1.97..8.03, d 19.3..21.74 = piscina. No comeco 3 e 4 ficam empilhadas em cima da 5.
const H3=5.9,A0=.6,A1=3.04,B0=6.96,B1=9.4,D0=5.5,D1=17.7,U0=1.97,U1=8.03,DM=7.94,DB=10.38,P0d=19.3,P1d=21.74,NO=-1;
// ---------- chapa ondulada
const ribs=tex(256,1.1,(g,s)=>{for(let x=0;x<s;x++){const u=(x/s*4)%1,v=u<.38?1:u<.5?.72:u<.88?.8:.97;const k=255*v|0;g.fillStyle=`rgb(${k},${k},${k})`;g.fillRect(x,0,1,s)}});
const ct=c=>std({map:ribs,color:c,roughness:.55,metalness:.15,side:T.DoubleSide});
const PAL={A:['#1fa39a','#137a73'],B:['#f0702c','#b94d17'],C:['#f4b92e','#c48c12'],D:['#3a78c9','#265795'],P:['#e2453c','#a92c25']},MT={},MD={};for(const k in PAL){MT[k]=ct(PAL[k][0]);MD[k]=C(PAL[k][1],{roughness:.5})}
function plate(n,w=1.5,h=1.5,rotY=0){const c=document.createElement('canvas');c.width=c.height=256;const q=c.getContext('2d');q.font='900 230px Mont';q.textAlign='center';q.textBaseline='middle';q.fillStyle='#fff';q.fillText(n,128,140);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;const m=new T.Mesh(new T.PlaneGeometry(w,h),std({map:t,transparent:true,alphaTest:.3}));m.rotation.y=rotY;return m}
// estrutura: 4 postes + travessas + assoalho
function frame(k,x0,x1,y0,y1,d0,d1,floor=M.wood){const m=MD[k],e=.14,o=.03;for(const x of[x0-o,x1+o-e])for(const d of[d0-o,d1+o-e])B(x,x+e,y0,y1,d,d+e,m);
 for(const y of[y0,y1-e])for(const d of[d0-o,d1+o-e])B(x0,x1,y,y+e,d,d+e,m);for(const y of[y0,y1-e])for(const x of[x0-o,x1+o-e])B(x,x+e,y,y+e,d0,d1,m);B(x0,x1,y0+.02,y0+.17,d0,d1,floor)}
const th=.08;
function closed(k,x0,x1,y0,y1,d0,d1,n,doorsFront){const m=MT[k];B(x0,x0+th,y0+.1,y1-.05,d0,d1,m);B(x1-th,x1,y0+.1,y1-.05,d0,d1,m);B(x0,x1,y0+.1,y1-.05,d0,d0+th,m);B(x0,x1,y0+.1,y1-.05,d1-th,d1,m);
 if(doorsFront){const w=x1-x0;for(const u of[.16,.36,.64,.84])cyl(x0+w*u,y0+.2,y1-.15,d0-.06,.03,steel,.03,8);B(x0+w/2-.02,x0+w/2+.02,y0+.15,y1-.1,d0-.02,d0,black);for(const u of[.36,.64])B(x0+w*u-.14,x0+w*u+.14,y0+1,y0+1.07,d0-.11,d0-.05,steel)}
 const p=plate(n,1.5,1.5,0);p.position.set(X(doorsFront?(x0+x1)/2:x0+1.3),y0+(y1-y0)*(doorsFront?.68:.5),Z(d0-(doorsFront?.1:.015)));add(p,false)}
const roofOf=(k,x0,x1,y1,d0,d1)=>B(x0,x1,y1-.06,y1+.02,d0,d1,MT[k]);
// visibilidade manual: [grupo,[t0,t1],...]
const VIS=[],vis=(fn,x,d,...iv)=>{const g=G(NO,'none',x,d,fn);VIS.push([g,iv]);return g};
const INF=1e9,tSwap=at('c1',1)+.06;
// ---------- lote
lot(10,24,at('a1',.45),at('a1',.95),at('c2',0));B(0,10,-.05,.03,0,24,M.dirt,{sh:false});
const tg=at('c2',-.1);
// sapatas
for(const x of[.9,2.7,7.3,9.1])for(const d of[5.9,9.7,13.5,17.3])G(tSwap-.75+(d-5.9)*.02,'rise',x,d,()=>B(x-.25,x+.25,.02,.1,d-.25,d+.25,M.conc));
// ---------- CAIXAS 1 e 2
const mvA=[],mvB=[],Y0=.1,tLid=at('b1',.75),tRoof=at('f1',-.22);
const inA=g=>(mvA.push(g),g),inB=g=>(mvB.push(g),g),cA=1.82,cB=8.18,cD=11.6;
const tA=-.22,tB=.28;
inA(G(tA,'slide',cA,cD,()=>frame('A',A0,A1,Y0,H1,D0,D1)));inB(G(tB,'slide',cB,cD,()=>frame('B',B0,B1,Y0,H1,D0,D1)));
const clA=inA(G(tA,'slide',cA,cD,()=>closed('A',A0,A1,Y0,H1,D0,D1,'1',1))),clB=inB(G(tB,'slide',cB,cD,()=>closed('B',B0,B1,Y0,H1,D0,D1,'2',1)));
const rfA=inA(G(tA,'slide',cA,cD,()=>roofOf('A',A0,A1,H1,D0,D1))),rfB=inB(G(tB,'slide',cB,cD,()=>roofOf('B',B0,B1,H1,D0,D1)));
// cabos do guindaste
const cable=(t,x,xa,xb,y,da,db)=>{const g=G(t,'slide',x,(da+db)/2,()=>{for(const a of[xa,xb])for(const d of[da,db]){const p=new T.Vector3(X(a),y,Z(d)),q=new T.Vector3(X(x),y+4.5,Z((da+db)/2)),m=new T.Mesh(new T.CylinderGeometry(.03,.03,p.distanceTo(q),6),black);m.position.copy(p).lerp(q,.5);m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),q.clone().sub(p).normalize());add(m)}cyl(x,y+4.5,y+30,(da+db)/2,.05,black);B(x-.3,x+.3,y+4.2,y+4.8,(da+db)/2-.3,(da+db)/2+.3,C('#f2b21b'))});AN[AN.length-1].out=t+.75;return g};
inA(cable(tA,cA,A0,A1,H1,D0,D1));inB(cable(tB,cB,B0,B1,H1,D0,D1));
// versao cortada: portas para o vao, janelas para fora
const LH=2.45,opA=[[8.4,9.2,F,LH],[10.1,10.8,F,LH],[12.2,13,F,LH],[16,16.7,F,LH]],opB=[[8.5,9.3,F,LH],[14.3,17.3,F,2.65]],wnA=[[6.3,8,1,2.3],[10.2,10.9,1.6,2.3],[12.8,14.8,1,2.3]],wnB=[[6.2,7.8,1,2.3],[12,15.4,1.3,2.3]];
const ctA=inA(vis(()=>{wd(D0,D1,A1-th,Y0+.1,H1,opA,MT.A,th);wd(D0,D1,A0,Y0+.1,H1,wnA,MT.A,th);wx(A0,A1,D0,Y0+.1,H1,[[1,2.64,.9,2.4]],MT.A,th);wx(A0,A1,D1-th,Y0+.1,H1,[],MT.A,th);winx(1,2.64,.9,2.4,D0-.05,2);for(const o of wnA)wind(o[0],o[1],o[2],o[3],A0-.05,o[1]-o[0]>1?2:1)},cA,cD,[tSwap,INF]));
const ctB=inB(vis(()=>{wd(D0,D1,B0,Y0+.1,H1,opB,MT.B,th);wd(D0,D1,B1-th,Y0+.1,H1,wnB,MT.B,th);wx(B0,B1,D0,Y0+.1,H1,[[7.3,9.06,F+.1,2.5]],MT.B,th);wx(B0,B1,D1-th,Y0+.1,H1,[],MT.B,th);winx(7.3,9.06,F+.1,2.5,D0-.05,2);for(const o of wnB)wind(o[0],o[1],o[2],o[3],B1-th-.02,3)},cB,cD,[tSwap,INF]));
// cama que cabe, sofa que nao cabe
const tb=at('b2',.02);
inA(G(tb,'drop',1.8,8,()=>{bed(.85,2.5,7,9.05,F,'#7a5bb0','d1')},F));AN[AN.length-1].out=at('d1',-.15);
inB(G(at('b2',.42),'drop',8.2,9,()=>{seat(7.1,9.3,8.4,9.3,F,'#e0733a','d1');seat(7.1,8,7.0,8.4,F,'#e0733a','x0');B(8.3,9.2,F+.3,F+.38,7.2,8,C('#9a6337'));B(7.2,9.3,F,F+.45,6.0,6.35,C('#9a6337'));B(7.4,9.1,F+.5,F+1.4,6.1,6.16,black)},F));AN[AN.length-1].out=at('c1',0);
// fita de medida 2,4
const ym=C('#ffd21f',{emissive:'#ffb800',emissiveIntensity:.4});inA(G(at('b1',.55),'pop',cA,4.9,()=>{B(A0+.35,A1-.35,.08,.2,4.75,4.95,ym,{sh:false});for(const[x,s]of[[A0+.25,1],[A1-.25,-1]]){const m=new T.Mesh(new T.ConeGeometry(.3,.5,4),ym);m.rotation.z=s*Math.PI/2;m.position.set(X(x),.16,Z(4.85));add(m)}}));AN[AN.length-1].out=at('c1',0);
// ---------- VAO
G(tg,'slide',5,12.8,()=>{B(A1,B0,.05,F,8,D1,M.conc);B(A1,B0,F,F+.02,8,D1-.02,M.tile,{sh:false})});
G(tg+.1,'slide',5,6.7,()=>B(A1,B0,.05,F-.06,D0,8,M.deck));
const wg=at('c2',.62);G(wg,'pop',5,8,()=>{winx(A1,4.4,F,2.92,8,2);winx(5.5,B0,F,2.92,8,2);B(4.4,5.5,2.5,2.92,8.02,8.13,black);B(4.45,5.45,F,2.5,8.03,8.1,C('#8a4f2a'));B(5.28,5.34,1.1,1.6,7.95,8.03,steel)},F);G(wg+.12,'pop',5,D1,()=>{winx(A1,B0,F,2.92,D1-.16,4)},F);
const tf=at('c3',.05);
G(tf,'pop',4.5,10,()=>B(3.3,5.8,F+.02,F+.05,8.9,11.8,C('#e7d3a6'),{sh:false}),F);G(tf+.05,'drop',4.6,11.8,()=>{seat(3.4,5.8,11.3,12.25,F,'#e0733a','d1')},F);G(tf+.15,'pop',4.5,10.3,()=>{B(4,5.2,F+.32,F+.4,9.9,10.6,C('#9a6337'));for(const[a,b]of[[4.1,10],[5.1,10],[4.1,10.5],[5.1,10.5]])cyl(a,F,F+.32,b,.03,black)},F);G(tf+.25,'pop',4.5,8.5,()=>{B(3.5,4.35,F,F+.42,8.3,8.65,C('#9a6337'));B(3.35,4.35,F+.55,F+1.25,8.32,8.38,black)},F);
G(tf+.3,'drop',4.7,15.4,()=>{B(4.15,5.25,F+.7,F+.77,14.2,16.6,C('#9a6337'));for(const[a,b]of[[4.25,14.3],[5.15,14.3],[4.25,16.5],[5.15,16.5]])cyl(a,F,F+.7,b,.04,black);cyl(4.7,F+.77,F+.88,15.4,.22,C('#f2b21b'),.26);sph(4.64,F+.96,15.4,.09,C('#d8392f'));sph(4.78,F+.96,15.45,.09,C('#5fa23a'))},F);[14.7,15.4,16.1].forEach((d,i)=>{G(tf+.4+i*.05,'pop',3.8,d,()=>chair(3.8,d,Math.PI/2,'#2f7f86'),F);G(tf+.42+i*.05,'pop',5.6,d,()=>chair(5.6,d,-Math.PI/2,'#2f7f86'),F)});G(tf+.5,'pop',3.4,13,()=>plant(3.45,13.4,F,1.3),F);
// escada no vao, encostada na caixa 2
const ts=at('f2',-.55);for(let i=0;i<15;i++)G(ts+i*.03,'drop',6.5,14-i*.24,()=>{const d=14-i*.24,y=F+(i+1)*(S2-F)/15;B(6.08,6.93,y-.08,y,d-.27,d,C('#b27a46'))});
// ---------- QUARTOS (caixa 1): quarto d 5.5-9.5, banho 9.6-11.5, quarto 11.6-15.4, lavanderia
const WI=C('#f6f2ea'),pa=at('d1',.02),DX=A1-th;
[9.5,11.5,15.4].forEach((d,i)=>G(pa+i*.06,'rise',cA,d,()=>B(A0+th,DX,F,H1-.1,d,d+.1,WI),F));
G(pa+.15,'rise',cA,10.5,()=>B(A0+th,DX,F-.01,F+.02,9.6,11.5,M.wet,{sh:false}),F);
const qa=at('d1',.3);G(qa,'drop',1.5,7,()=>{bed(.75,2.35,5.75,7.75,F,'#7a5bb0','d1')},F);G(qa+.1,'pop',1,8.9,()=>{B(.7,1.25,F,F+2,8.3,9.45,C('#9a6337'))},F);
G(at('d1',.42),'drop',1.5,13.8,()=>bed(.75,2.35,13.2,15.3,F,'#3a8fd0','d1'),F);G(at('d1',.5),'pop',1,12,()=>{B(.7,1.25,F,F+2,11.65,12.6,C('#9a6337'))},F);
G(at('d1',.62),'drop',1.4,10.6,()=>{B(.7,1.5,F,F+.55,9.65,11.45,white);B(.8,1.4,F+.5,F+.56,9.8,11.3,M.water);cyl(2.1,F,F+.42,11.1,.2,white,.22);B(1.9,2.3,F+.3,F+.8,11.28,11.48,white);B(1.75,2.5,F,F+.8,9.62,10.0,white)},F);
G(at('d1',.7),'pop',1.4,16.7,()=>{B(.7,1.4,F,F+.9,16.2,16.9,white);cyl(.98,F+.3,F+.6,16.2,.01,black);B(.7,1.4,F,F+.9,16.95,17.55,steel)},F);
// ---------- caixa 2: escritorio d 5.5-10.4, cozinha 10.5-17.7
const BX=B0+th,pb=at('d2',.02);G(pb,'rise',cB,10.4,()=>B(BX,B1-th,F,H1-.1,10.4,10.5,WI),F);
G(at('d2',.16),'drop',8.6,7,()=>{B(8.5,9.28,F+.7,F+.77,6.1,8.2,C('#9a6337'));for(const d of[6.2,8.1])B(8.55,9.2,F,F+.7,d-.03,d+.03,black);B(9.05,9.1,F+.9,F+1.4,6.7,7.6,black);B(8.7,8.9,F+.77,F+.8,6.85,7.45,steel)},F);G(at('d2',.24),'pop',8,7.15,()=>chair(8.05,7.15,Math.PI/2,'#3a78c9'),F);G(at('d2',.28),'pop',9,9.6,()=>{B(8.85,9.28,F,F+2,8.9,10.3,C('#9a6337'));for(let i=0;i<4;i++)for(let j=0;j<5;j++)B(8.78,8.86,F+.2+i*.46,F+.52+i*.46,9+j*.25,9.17+j*.25,C(['#e2453c','#f4b92e','#3a78c9','#4f9a3d','#f4f1ea'][(i*2+j)%5]))},F);
G(at('d2',.5),'drop',9,14,()=>{B(8.68,9.3,F,F+.88,11.4,17.4,cab);B(8.64,9.3,F+.88,F+.94,11.4,17.4,top);B(8.78,9.2,F+.94,F+.96,12.4,13.1,black);B(8.8,9.2,F+.9,F+.95,14.4,15.1,steel);B(8.6,9.3,F,F+1.95,10.55,11.35,steel)},F);
G(at('d2',.62),'drop',7.6,15.8,()=>{B(7.25,7.85,F,F+.9,14.7,16.9,cab);B(7.05,7.9,F+.9,F+.97,14.6,17,top);B(7.3,7.5,F+.97,F+1.1,15.5,15.9,C('#f2b21b'))},F);
// ---------- molduras de aco nas aberturas
const tfm=at('e2',.05),FR=C('#ffd21f',{emissive:'#ffb800',emissiveIntensity:.55});let fi=0;const fr=(x,o,g)=>g(G(tfm+(fi++)*.13,'pop',x,(o[0]+o[1])/2,()=>{const e=.13;for(const d of[o[0]-e,o[1]])B(x-.1,x+.1,o[2]-.04,o[3]+e,d,d+e,FR);B(x-.1,x+.1,o[3],o[3]+e,o[0]-e,o[1]+e,FR)},1.3));
opA.forEach(o=>fr(A1-th/2,o,inA));opB.forEach(o=>fr(B0+th/2,o,inB));
// pe de gente nenhuma: teto do vao
const trf=at('f1',-.2);G(trf,'slide',5,13,()=>{const w=C('#efece6');B(A1,5.95,H1-.05,S2-.03,8,D1,w);B(5.95,B0,H1-.05,S2-.03,8,DB,w);B(5.95,B0,H1-.05,S2-.03,14.15,D1,w);B(A1,B0,H1-.15,H1+.1,D1-.02,D1+.25,black);for(const d of[14.6,16.2])B(3.6,5.4,S2-.03,S2+.06,d,d+1,C('#31485c',{roughness:.15}))});
// ---------- CAIXAS 3 e 4 (voam da pilha) e 5
const cU=5,cC=6.72,cDd=9.16,UY0=3.02,frC=[],frD=[];
const tOp=at('f2',.0),tUR=at('g3',.02);
frC.push(vis(()=>frame('C',U0,U1,UY0,H3,D0,DM),cU,cC,[NO,INF]),vis(()=>closed('C',U0,U1,UY0,H3,D0,DM,'3'),cU,cC,[NO,tOp]));const rC=vis(()=>roofOf('C',U0,U1,H3,D0,DM),cU,cC,[NO,INF]);frC.push(rC);
frD.push(vis(()=>frame('D',U0,U1,UY0,H3,DM,DB),cU,cDd,[NO,INF]),vis(()=>closed('D',U0,U1,UY0,H3,DM,DB,'4'),cU,cDd,[NO,tOp]));const rD=vis(()=>roofOf('D',U0,U1,H3,DM,DB),cU,cDd,[NO,INF]);frD.push(rD);
const UH=5.55;vis(()=>{wx(U0,U1,D0,UY0+.1,H3,[[2.5,5.2,S2+.1,UH],[6,7.6,S2+1.1,UH]],MT.C,th);wd(D0,DM,U0,UY0+.1,H3,[],MT.C,th);wd(D0,DM,U1-th,UY0+.1,H3,[],MT.C,th);wd(DM,DB,U0,UY0+.1,H3,[],MT.D,th);wd(DM,DB,U1-th,UY0+.1,H3,[],MT.D,th);wx(U0,U1,DB-th,UY0+.1,H3,[[3.95,5.45,S2,UH],[6.1,6.95,S2,UH]],MT.D,th);
 winx(2.5,5.2,S2+.1,UH,D0-.05,3);winx(6,7.6,S2+1.1,UH,D0-.05,2);winx(3.95,5.45,S2,UH,DB-.1,2);B(U0,U1,S2-.02,S2,D0,DB,M.wood,{sh:false})},cU,cC,[tOp,INF]);
const tp=at('f2',.18);G(tp,'rise',5.6,7.9,()=>{wd(D0+th,DB-th,5.6,S2,H3-.1,[[8.5,9.35,S2,UH]],WI,.1);wx(5.7,U1-th,7.9,S2,H3-.1,[[6.1,6.9,S2,UH]],WI,.1);B(5.7,U1-th,S2,S2+.02,D0+.1,7.9,M.wet,{sh:false})},S2);
G(at('f2',.42),'drop',3.1,9.1,()=>{bed(2.15,3.85,8,10.15,S2,'#e8663c','d1')},S2);G(at('f2',.5),'pop',2.4,6.4,()=>{B(2.1,2.6,S2,S2+2,5.9,7.6,C('#9a6337'))},S2);G(at('f2',.55),'pop',4.3,6.6,()=>{seat(4.1,5,6.4,7.3,S2,'#2f7f86','d1');B(3.4,5.3,S2+.0,S2+.03,5.9,7.8,C('#e7d3a6'),{sh:false})},S2);
G(at('f2',.72),'drop',7.4,6.6,()=>{B(7.15,7.93,S2,S2+.55,5.65,7.5,white);B(7.25,7.83,S2+.5,S2+.56,5.8,7.35,M.water);cyl(6.1,S2,S2+.42,5.95,.2,white,.22);B(5.9,6.3,S2+.3,S2+.8,5.62,5.78,white);B(5.72,6.05,S2,S2+.8,6.7,7.6,white)},S2);
// caixa de vidro da escada + sacadinha
const th2=at('f2',.1);G(th2,'pop',6.45,12.2,()=>{const r=black,x0=5.92,x1=6.99,d0=DB,d1=14.2,y1=5.5;B(x0,x1,y1,y1+.1,d0,d1+.1,white);for(const x of[x0,x1-.07])for(const d of[d0,12.3,d1-.07])B(x,x+.07,S2,y1,d,d+.07,r);B(x0+.02,x0+.04,S2,y1,d0,d1,glass);B(x1-.04,x1-.02,S2,y1,d0,d1,glass);B(x0,x1,S2,y1,d1-.03,d1,glass)},S2);
G(at('f2',.3),'rise',4.5,11.5,()=>{B(3.1,5.85,S2-.03,S2+.03,DB,13.4,M.deck,{sh:false});rail(3.1,5.85,DB,13.4,S2,'bl')},S2);
// ---------- forno, espuma e paineis
const hot=new T.MeshBasicMaterial({color:'#ff3b12',transparent:true,opacity:0,depthWrite:false});const hots=[[A0-.03,A1+.03,Y0,H1+.06,D0-.05,D1+.05],[B0-.03,B1+.03,Y0,H1+.06,D0-.05,D1+.05],[U0-.03,U1+.03,UY0,H3+.05,D0-.06,DB+.05]].map(([a,b,c,d,e,f])=>{const m=new T.Mesh(new T.BoxGeometry(b-a,d-c,f-e),hot);m.position.set(X((a+b)/2),(c+d)/2,Z((e+f)/2));m.renderOrder=3;S.add(m);return m});
const FM=C('#ffe14d',{roughness:1,emissive:'#caa400',emissiveIntensity:.25}),tfo=at('g2',.22),FB=[[U0+th,U0+th+.2,D0+.1,DB-.1],[U1-th-.2,U1-th,D0+.1,DB-.1],[U0+.1,2.45,D0+th,D0+th+.2],[5.25,5.95,D0+th,D0+th+.2],[7.65,U1-.1,D0+th,D0+th+.2],[U0+.1,3.9,DB-th-.2,DB-th],[5.5,6.05,DB-th-.2,DB-th],[7,U1-.1,DB-th-.2,DB-th]];
FB.forEach(([a,b,c,d],i)=>G(tfo+i*.07,'rise',(a+b)/2,(c+d)/2,()=>B(a,b,S2,H3-.1,c,d,FM),S2));
const tso=at('g3',.32),pan=(x,y,d,w,l,t)=>G(t,'drop',x,d,()=>{const m=new T.Mesh(new T.BoxGeometry(w,.07,l),M.solar);m.position.set(X(x),y+.42,Z(d));m.rotation.x=.1;add(m);for(const s of[-1,1])for(const e of[-1,1])cyl(x+s*w*.38,y,y+.42+e*-.06,d+e*l*.35,.03,steel,.03,6)},y);
let pi=0;for(let j=0;j<2;j++)for(let i=0;i<4;i++)pan(2.75+i*1.5,H3+.02,6.75+j*2.35,1.4,2.1,tso+(pi++)*.045);for(const x of[cA,cB])for(let j=0;j<3;j++)pan(x,H1+.02,11.7+j*2.25,2.1,2.05,tso+(pi++)*.045);
// ---------- CAIXA 5: piscina
const PC=1.45,tcut=at('h2',.12),twa=at('h2',.55);
vis(()=>{frame('P',U0,U1,.03,2.93,P0d,P1d)},cU,20.5,[NO,tcut]);const clP=vis(()=>closed('P',U0,U1,.03,2.93,P0d,P1d,'5'),cU,20.5,[NO,tcut]);vis(()=>roofOf('P',U0,U1,2.93,P0d,P1d),cU,20.5,[NO,tcut]);
{const p=plate('5',1.5,1.5,Math.PI);p.position.set(X(6.5),1.55,Z(P1d+.06));clP.children[0].add(p)}
const topP=vis(()=>{const m=MT.P;B(U0,U0+th,PC,2.93,P0d,P1d,m);B(U1-th,U1,PC,2.93,P0d,P1d,m);B(U0,U1,PC,2.93,P0d,P0d+th,m);B(U0,U1,PC,2.93,P1d-th,P1d,m);B(U0,U1,2.87,2.95,P0d,P1d,m)},cU,20.5,[tcut,tcut+1.1]);
vis(()=>{const m=MT.P,e=.14,o=.03;wx(U0,U1,P0d,.05,PC,[],m,th);wx(U0,U1,P1d-th,.05,PC,[[2.9,5.3,.35,1.2]],m,th);wd(P0d,P1d,U0,.05,PC,[],m,th);wd(P0d,P1d,U1-th,.05,PC,[],m,th);for(const x of[U0-o,U1+o-e])for(const d of[P0d-o,P1d+o-e])B(x,x+e,.03,PC+.03,d,d+e,MD.P);
 for(const[a,b,c,d]of[[U0-.08,U1+.08,P0d-.08,P0d+.2],[U0-.08,U1+.08,P1d-.2,P1d+.08],[U0-.08,U0+.2,P0d,P1d],[U1-.2,U1+.08,P0d,P1d]])B(a,b,PC,PC+.08,c,d,M.deck);B(U0+th,U1-th,.05,.12,P0d+th,P1d-th,M.wet);B(2.9,5.3,.35,1.2,P1d-.03,P1d-.01,glass)},cU,20.5,[tcut,INF]);
const wat=G(twa,'rise',5,20.5,()=>{const m=C('#3fc1e6',{roughness:.1,emissive:'#0d7f9f',emissiveIntensity:.45});B(U0+th,U1-th,.12,1.27,P0d+th,P1d-.06,m,{sh:false});B(U0+th,U1-th,1.27,1.3,P0d+th,P1d-th,M.water,{sh:false})},.12);
// jardim
const tj=at('h2',.3);G(tj,'rise',5,18.5,()=>{B(0,10,.0,.06,17.8,24,M.grass,{sh:false});B(2,8,.05,F-.03,17.7,19.25,M.deck);for(let i=0;i<3;i++)B(6.6,7.8,F-.03,F+.25+i*.3,18.5+i*.26,19.25,M.deck);});
G(tj+.05,'rise',5,2.7,()=>{B(0,6,.0,.06,0,5.4,M.grass,{sh:false});B(6.1,9.6,.0,.08,0,5.4,M.pave,{sh:false});B(4.3,5.6,.0,.1,0,5.4,M.conc,{sh:false});B(0,.6,0,.06,5.4,17.8,M.grass,{sh:false});B(9.4,10,0,.06,5.4,17.8,M.grass,{sh:false})});
G(tj+.2,'pop',8,2.6,()=>{const c=car(7.9,2.7,'#f4f1ea');c.rotation.y=0});G(tj+.25,'pop',2,3,()=>tree(1.9,2.7,.85,'#6bae42'));G(tj+.3,'pop',3.3,4.9,()=>{for(let i=0;i<5;i++)sph(.9+i*.5,.3,4.95,.27,C(['#4f9a3d','#e8453c','#62ad45','#f2b21b'][i%4]))});
G(tj+.35,'pop',1,20,()=>{tree(9.2,22.3,.65,'#6bae42');for(let i=0;i<9;i++)sph(.5+i*1.12,.28,23.6,.3,C(['#4f9a3d','#62ad45','#f2b21b'][i%3]))});
G(tj+.45,'pop',3.4,18.4,()=>{for(const x of[2.5,3.7]){B(x,x+.75,F+.2,F+.3,17.95,19.1,white);B(x,x+.75,F+.3,F+.38,18,19.05,C('#f4b92e'))}},F);
// gente
const trey=person(5,2,{helmet:1,shirt:'#e9eef2',pants:'#33547e',s:1.1});
const s1=pp(twa+.5,3.6,20.4,{shirt:'#f4b92e',skin:'#8d5a3a',hair:'#1c1310',long:1},.05),s2=pp(twa+.65,5.2,20.7,{shirt:'#3a78c9',skin:'#e6b18c',hair:'#6b3a1d'},.0);
lamps([[5,2.5,10.5],[5,2.5,15.5],[8.2,2.4,14],[1.8,2.4,7],[8.2,2.4,7.5],[3.7,5.3,8],[6.5,5,12],[5,2.2,18.4]]);
const e1=at('e1',0),tcam=at('h1',0);
const K=[[0,13,9.5,-13,4.9,3.6,10,42],[at('a1',1),14.5,11,-12,5,3.4,11,42],[at('a2',.95),9,13,-14.5,5,3.2,11.5,42],
[at('b1',.5),7,11,-8.5,5,.8,7.4,42],[at('b1',1),5,15.5,-4,5,.5,8.6,42],[at('b2',1),5,14.5,-2.4,5,.4,8.3,42],
[at('c1',.9),5,23,-5,5,0,10.2,42],[at('c2',.5),6.5,21,-6,5,.2,10.4,42],[at('c2',1),5,20,-3.5,5,.2,11,42],[at('c3',.55),4.6,17.5,1.5,5,.3,12.2,42],[at('c3',1),5,17,2.5,5,.3,12.4,42],
[at('d1',.35),5.2,14,1.5,2.2,.3,8.8,42],[at('d1',1),4.6,13.5,5.5,2,.3,11.9,42],[at('d2',.25),6,12.5,0,8,.4,7.9,42],[at('d2',.45),5.6,12.5,2.5,8,.4,9.4,42],[at('d2',1),3.6,12.5,8,7.3,.4,14.6,42],
[at('e1',.5),9.5,11,6,3.2,1,12,42],[at('e1',1),9.5,9.5,7,3,1.2,12,42],[at('e2',.45),9.2,9,7.4,3,1.2,11.6,42],[at('e2',1),5,17,1,5,.6,12,42],
[at('f1',.15),15,15,-11,5,3.6,12,42],[at('f1',.95),14,14,-11,5,3.6,10.5,42],[at('f2',.3),8,18,-4,5,3.4,8.2,42],[at('f2',1),5.4,16.5,-1,5,3.3,8,42],
[at('g1',.4),14,11,-11,5,3,9,42],[at('g1',1),12.5,10.5,-12,5,3,9,42],[at('g2',.35),5.6,16,-1.5,5,3.5,8,42],[at('g2',.8),5,15.6,-.9,5,3.5,8,42],[at('g3',.45),13,17,-9,5,3.4,11,42],[at('g3',1),14.5,16,-8.5,5,3.2,12,42],
[tcam-.05,14.5,16,-8.5,5,3.2,12,42],[tcam-.04,10.5,11,41,5,1.6,20,42],[at('h1',1),9,11,40.5,5,1.6,20,42],[at('h2',.4),6.5,11,40,5,1.9,20,42],[at('h2',1)+.3,3,10.5,37,5,1.2,19.8,42],
[at('i1',0),-2.5,14,37,5,2,17,42],[at('i1',1)+.1,-9,20,35,5,2,14.2,42],[at('i2',0)-.05,-9.3,20,34.8,5,2,14.2,42],[at('i2',0)-.04,2.6,6,-15,5,2.9,8,42],[V.dur,5.8,5,-16,5,3,8,42]];
const LB=[['a',at('a2',.62),at('a2',1)+.15,'SECRET',5,1.6,19.2,'#e2453c'],['a',at('b2',.1),at('c1',0),'FITS',3.8,3.4,10.4,'#3f9a4a'],['a',at('b2',.55),at('c1',0),'TOO TIGHT',6.3,3.4,10.8,'#d8392f'],
['a',at('c3',.3),at('c3',1)+.15,'LIVING ROOM',4.6,1.9,11,'#e0733a'],
['a',at('d1',.34),at('d1',1)+.1,'BEDROOM',1.7,1.7,6.9,'#7a5bb0'],['a',at('d1',.44),at('d1',1)+.1,'BEDROOM',1.7,1.7,14,'#3a8fd0'],['a',at('d1',.72),at('d1',1)+.1,'BATHROOM',1.7,1.7,10.5,'#1fa39a'],
['a',at('d2',.2),at('d2',.55),'OFFICE',8.3,1.8,7.4,'#3a78c9'],['a',at('d2',.56),at('d2',1)+.15,'KITCHEN',8.2,1.8,14.5,'#2f5d50'],['a',at('e2',.5),at('e2',1)+.15,'STEEL FRAMES',3,3.2,11,'#d9a014'],
['a',at('f2',.45),at('f2',1)+.12,'BEDROOM',3.6,4.9,8.6,'#e8663c'],['a',at('f2',.78),at('f2',1)+.12,'BATHROOM',6.9,4.9,6.5,'#3a8fd0'],['a',at('g2',.4),at('g2',.95),'FOAM',5,6.2,10.3,'#d9a014'],['a',at('g3',.6),at('g3',1)+.15,'SHADE',5,7,8,'#1b4893'],
['a',at('i1',.05),at('i1',1)+.26,'2 BEDS + BATH',1.8,3.6,11,'#137a73'],['a',at('i1',.2),at('i1',1)+.26,'BED + BATH',5,6.8,8,'#c48c12'],['a',at('i1',.55),at('i1',1)+.26,'OFFICE',8.2,3.6,7.5,'#b94d17'],['a',at('i1',.8),at('i1',1)+.26,'POOL',5,1.6,20.5,'#e2453c']];
const BIG=[[-.3,at('a1',1)+.1,'5 STEEL BOXES'],[at('b1',.5),at('b1',1)+.2,'2.4 METERS'],[at('c2',.15),at('c2',.95),'THE GAP'],[at('c3',.5),at('c3',1)+.15,'NEVER BOUGHT'],[at('e1',.35),at('e1',1),'WEAKER'],[at('f1',.42),at('f1',1)+.1,'BOX 3 + BOX 4'],[at('g1',.4),at('g1',1)+.1,'AN OVEN'],[at('h1',.1),at('h1',1)+.1,'BOX 5?'],[at('h2',.55),at('h2',1)+.45,'A POOL!'],[at('i2',.1),V.dur,'WOULD YOU?']];
const SOUNDS=[['whoosh',at('b1',.75)],['whoosh',at('c1',.35)],['whoosh',at('f1',.1)],['whoosh',at('f1',.45)],['whoosh',at('g1',.2)],['shine',at('g3',.4)],['shine',at('c3',.45)],['whoosh',tcut+.1],['splash',twa+.1],['splash',twa+.55],['shine',twa+.3],['whoosh',at('i1',0)],['whoosh',at('i2',0)]];
const evening=t=>mix(0,.72,ss((t-at('h1',0))/3));
const sparks=[];for(let i=0;i<40;i++){const m=new T.Mesh(new T.SphereGeometry(.06,6,5),new T.MeshBasicMaterial({color:i%2?'#fff3b0':'#ffb020'}));S.add(m);sparks.push([m,rnd(),rnd()*2-1,rnd()*2,rnd()*2-1])}
function update(t){
 for(const[g,iv]of VIS)g.visible=iv.some(([a,b])=>t>=a&&t<b);
 clA.visible=clA.visible&&t<tSwap;clB.visible=clB.visible&&t<tSwap;
 // 1 e 2 juntas, depois se afastam
 const ap=ss((t-at('c1',.25))/1.05),off=1.94*(1-ap);for(const g of mvA)g.position.x=X(g.userData.x??=g.position.x+5)+off;for(const g of mvB)g.position.x=X(g.userData.x??=g.position.x+5)-off;
 // tampas sobem para ver dentro, voltam antes das caixas 3 e 4
 const lid=ss((t-tLid)/.55)*(1-ss((t-tRoof)/.5));for(const g of[rfA,rfB])if(t>1.2){g.position.y=lid*11;g.visible=lid<.97}
 // 3 e 4 voam da pilha
 const fly=(l,a,dd,dy)=>{const u=cl((t-a)/1.25),k=ss(u),up=Math.sin(Math.PI*k)*4.2;for(const g of l){g.position.z=Z(g.userData.d??=-g.position.z)+(-dd)*(1-k);g.position.y=dy*(1-k)+up}};
 fly(frC,at('f1',.0),P0d-D0,2.83+.01);fly(frD,at('f1',.38),P0d-DM,-.07);
 {const q=Math.max(ss((t-tOp)/.5)*(1-ss((t-at('g1',-.1))/.45)),ss((t-at('g2',-.05))/.45)*(1-ss((t-tUR)/.45)));if(t>tOp)for(const g of[rC,rD]){g.position.y=q*13;g.visible=q<.97}}
 // tampa da piscina voa
 {const k=cl((t-tcut)/1.1);topP.position.y=9*k*k;topP.rotation.z=.25*k}
 sparks.forEach(([m,a,b,c,d],i)=>{const u=(t-tcut-a*.25)/.6;m.visible=u>0&&u<1;if(m.visible){const x=U0+(i/40)*6.06;m.position.set(X(x)+b*u,PC+c*u*1.4-3*u*u,Z(i%2?P1d:P0d)+(i%2?-1:1)*-Math.abs(d)*u*(i%2?-1:1)*-1)}});
 const h=ss((t-at('g1',.25))/.8)*(1-ss((t-at('g2',-.05))/.25));hot.opacity=.5*h*(.85+.15*Math.sin(t*9));hots.forEach(m=>m.visible=h>.01);
 if(t<at('a2',.2)){P0(trey,5.6,1.4,.15);pose(trey,t,'up')}
 else if(t<at('b1',.1)){P0(trey,5.6,1.4,.15);pose(trey,t,'point')}
 else if(t<at('c1',0)){P0(trey,7.1,3.2,2.6);pose(trey,t,'point')}
 else if(t<at('c2',.2)){P0(trey,5,6.5,0,.03);pose(trey,t,'up')}
 else if(t<at('d1',0)){P0(trey,5.6,13.4,0,F);pose(trey,t,'wave')}
 else if(t<at('e1',0)){P0(trey,5.2,13.3,t<at('d2')?-1.3:1.3,F);pose(trey,t,'point')}
 else if(t<tRoof){P0(trey,4.2,12.9,-1.3,F);pose(trey,t,'point')}
 else if(t<tOp+.2){P0(trey,5,2.5,Math.PI*.95);pose(trey,t,'up')}
 else if(t<at('g1',0)){P0(trey,4.9,9.4,.1,S2);pose(trey,t,'wave')}
 else if(t<at('g2',0)){P0(trey,5,2.6,.2);pose(trey,t,'idle');trey.la.rotation.z=-2.2;trey.ra.rotation.z=2.2+Math.sin(t*12)*.3}
 else if(t<tUR){P0(trey,4.7,8.6,.1,S2);pose(trey,t,'up')}
 else if(t<tcam-.04){P0(trey,5,2.6,.2);pose(trey,t,'up')}
 else if(t<at('i2',0)-.04){P0(trey,5.9,18.6,Math.PI,F);pose(trey,t,t<tcut?'point':'up')}
 else{P0(trey,5,1.9,.15);pose(trey,t,t<at('i3',0)?'wave':'point')}
 pose(s1,t,'up');pose(s2,t+.4,'wave');s1.g.rotation.y=s2.g.rotation.y=Math.PI;
}
