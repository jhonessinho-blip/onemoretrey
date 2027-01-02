// Casa estreita com um buraco no meio (patio de luz). Lote 5 x 20: x 2.5..7.5, d 0..20, entre dois predios.
// Bloco da frente d 2..7.5 (3 andares), patio d 7.5..11.5 (x 2.5..5.4), passagem + escada x 5.4..7.35, bloco de tras d 11.5..17 (2 andares + terraco).
const S3=6.1,H3=8.8,NO=-1;
// ---------- corte: tudo que fica a esquerda e pode sumir (vizinho + paredes da esquerda + casas de fundo)
const leftG=new T.Group(),farL=[];S.add(leftG);for(const o of S.children)if(o.isMesh&&o.position.x<-7.3&&o.position.x>-32&&(o.position.z<-2||o.position.z===0))farL.push(o);
const inL=f=>{const o=cur;cur=leftG;f();cur=o};
// ---------- predios vizinhos
function tower(x0,x1,h,c,c2,fl){B(x0,x1,0,h,1.5,18,C(c));B(x0-.0,x1+.0,h,h+.35,1.4,18.1,C(c2));B(x0+.15,x1-.15,h+.3,h+.37,1.6,17.9,C('#b9b6af'));B(x0,x1,0,.7,1.44,1.5,C(c2));
 for(let f=0;f<fl;f++)for(const u of[.5,2.75]){const y=f*2.95+1;if(f==0&&u<1){B(x0+u,x0+u+1.2,.05,2.3,1.42,1.5,C('#5a4634'));continue}B(x0+u-.1,x0+u+1.5,y-.1,y+1.5,1.42,1.5,white);B(x0+u,x0+u+1.4,y,y+1.4,1.4,1.5,C('#31485c',{roughness:.2}));B(x0+u-.15,x0+u+1.55,y-.2,y-.1,1.3,1.5,C(c2))}
 for(let f=0;f<fl;f++)for(const u of[.6,2.9]){const y=f*2.95+1;B(x0+u,x0+u+1.3,y,y+1.3,18,18.06,C('#31485c',{roughness:.2}))}
 B(x0+1,x0+2.2,h+.35,h+1.2,11,12.2,steel);cyl(x1-1,h+.35,h+1.6,14,.55,C('#2b78c4'),.6)}
inL(()=>tower(-2.4,2.46,9.3,'#c9c3b8','#8d877c',3));tower(7.54,12.4,8.9,'#b7bfc6','#737d86',3);
// ---------- lote vazio
B(2.5,7.5,-.05,.03,0,20,M.dirt,{sh:false});
G(NO,'none',5,9,()=>{for(let i=0;i<26;i++){const x=2.8+rnd()*4.4,d=.8+rnd()*18;for(let k=0;k<4;k++){const m=new T.Mesh(new T.ConeGeometry(.07,.5+rnd()*.5,4),C(['#7d9a3a','#8fa84a','#a9a04a'][k%3]));m.position.set(X(x+rnd()*.3),.25,Z(d+rnd()*.3));m.rotation.z=rnd()*.6-.3;add(m)}}
 cyl(6.5,.03,.5,4,.34,black,.34,14);cyl(3.3,.03,.28,6,.32,black,.32,14);B(5.4,6.6,.03,.3,8,8.7,C('#9a6337'));for(let i=0;i<7;i++)sph(3+rnd()*3.6,.1,9+rnd()*6,.16+rnd()*.14,C('#9d968a'))});AN[AN.length-1].out=at('b1',.4);
function sgn(txt,col,w=1024,h=420){const c=document.createElement('canvas');c.width=w;c.height=h;const q=c.getContext('2d');q.fillStyle='#f4f1ea';q.fillRect(0,0,w,h);q.fillStyle=col;q.fillRect(0,0,w,40);q.fillRect(0,h-40,w,40);let fz=230;do{q.font='900 '+fz+'px Mont';fz-=4}while(q.measureText(txt).width>w*.86);q.textAlign='center';q.textBaseline='middle';q.fillText(txt,w/2,h/2+14);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return std({map:t})}
const sg=G(NO,'none',4.1,1.2,()=>{B(3,3.1,0,2.5,1.2,1.3,C('#8a5a34'));B(5.1,5.2,0,2.5,1.2,1.3,C('#8a5a34'));B(2.85,5.35,1.45,2.5,1.16,1.24,white);const m=new T.Mesh(new T.PlaneGeometry(2.46,1),sgn('FOR SALE','#d8392f'));m.position.set(X(4.1),1.975,Z(1.15));add(m)});AN[AN.length-1].out=at('b1',.2);
// contorno e medida
const tl=at('a2',0);for(const[a,b,c,d]of[[2.5,7.5,0,.14],[2.5,7.5,19.86,20],[2.5,2.64,0,20],[7.36,7.5,0,20]]){G(tl,'rise',5,10,()=>B(a,b,.03,.12,c,d,C('#fff',{emissive:'#ffffff',emissiveIntensity:.3}),{sh:false}));AN[AN.length-1].out=at('c3',.3)}
const tm=at('a2',.12);G(tm,'pop',5,-1,()=>{const y=C('#ffd21f',{emissive:'#ffb800',emissiveIntensity:.4});B(2.7,7.3,.05,.15,-1.15,-.95,y,{sh:false});for(const[x,s]of[[2.6,1],[7.4,-1]]){const m=new T.Mesh(new T.ConeGeometry(.32,.6,4),y);m.rotation.z=s*Math.PI/2;m.position.set(X(x+s*.15),.12,Z(-1.05));add(m)}});AN[AN.length-1].out=at('b1',0);
// ---------- a armadilha: 4 comodos em fila
const RM=[[2,5.6,1],[5.7,9.4,0],[9.5,13.2,0],[13.3,17,1]],tb=at('b2',.02);
RM.forEach(([a,b,ok],i)=>{G(tb+i*.3,'drop',5,(a+b)/2,()=>{const w=C('#f3eee3');B(2.5,7.5,.03,.2,a,b,M.wood);for(const x of[2.5,7.35])B(x,x+.15,.2,2.3,a,b,w);
   if(i==0){wx(2.65,7.35,a,.2,2.3,[[3,5,.9,2],[5.8,6.7,.2,2.1]],w)}else B(2.65,5.6,.2,2.3,a,a+.12,w),B(6.5,7.35,.2,2.3,a,a+.12,w);if(i==3)wx(2.65,7.35,b-.15,.2,2.3,[[3.2,6.6,.7,2]],w);
   if(i==0)seat(2.8,3.7,3.2,5.2,.2,'#e0733a','x0');if(i==1)bed(3,4.6,6.4,8.6,.2,'#7a5bb0','d1');if(i==2)bed(3,4.6,10.2,12.4,.2,'#3a6fb0','d1');if(i==3){B(3.4,5.4,.85,.92,14.5,15.6,C('#9a6337'));cyl(4.4,.2,.85,15,.08,black)}});AN[AN.length-1].out=i==1||i==2?at('c2',-.1)+(i-1)*.08:at('c3',0);});
const shadeM=new T.MeshBasicMaterial({color:'#0b0f1c',transparent:true,opacity:0,depthWrite:false}),glowM=new T.MeshBasicMaterial({color:'#ffe27a',transparent:true,opacity:0,depthWrite:false});
const veil=RM.map(([a,b,ok])=>{const m=new T.Mesh(new T.BoxGeometry(5.02,2.2,b-a),ok?glowM:shadeM);m.position.set(X(5),1.32,Z((a+b)/2));m.renderOrder=3;S.add(m);return m});
// buraco: moldura amarela que cai
const th=at('c2',.35);for(const[a,b,c,d]of[[2.5,5.4,7.5,7.7],[2.5,5.4,11.3,11.5],[2.5,2.7,7.5,11.5],[5.2,5.4,7.5,11.5]]){G(th,'pop',3.95,9.5,()=>B(a,b,.03,.34,c,d,C('#ffd21f',{emissive:'#ffb800',emissiveIntensity:.5})));AN[AN.length-1].out=at('c3',.95)}
// ---------- fundacao e patio
const t0=at('c3',0);
G(t0,'slide',5,4.5,()=>B(2.5,7.5,.02,.1,0,6.9,M.pave));G(t0+.02,'slide',5,7.2,()=>B(5.4,7.5,.05,F,6.9,11.5,M.conc));G(t0+.32,'slide',5,14,()=>{B(2.5,7.5,.05,F,11.5,17,M.conc);B(2.6,7.4,F,F+.02,11.5,16.9,M.tile,{sh:false})});
const tp=at('c3',.36);G(tp,'rise',4,9.5,()=>{B(2.5,5.4,.02,.14,6.9,11.5,M.grass,{sh:false});for(let i=0;i<4;i++)B(4.55,5.2,.14,.19,7.6+i*1,8.35+i*1,M.conc)});
G(tp+.15,'pop',3.75,9.6,()=>tree(3.7,9.6,.92,'#6bae42'));G(tp+.3,'pop',3,8,()=>{for(let i=0;i<6;i++)sph(2.85,.38,7.5+i*.72,.24,C(['#4f9a3d','#e8453c','#62ad45','#f2b21b'][i%4]));B(2.9,3.3,.14,.5,10.4,11.3,C('#9a6337'))});
G(tp+.5,'rise',5,18.5,()=>{B(2.5,7.5,.02,.1,17,20,M.grass,{sh:false});B(2.5,7.5,.1,.16,17,18.1,M.deck,{sh:false});B(2.5,7.5,0,1.9,19.88,20,C('#efe9dc'));B(7.38,7.5,0,1.9,18,20,C('#efe9dc'));for(let i=0;i<7;i++)sph(3+i*.66,.35,19.5,.27,C(['#4f9a3d','#f2b21b','#62ad45','#e8453c'][i%4]))});inL(()=>G(tp+.5,'rise',2.5,19,()=>B(2.5,2.62,0,1.9,18,20,C('#efe9dc'))));
// ---------- fabrica de andares
const W0='#f5f1e8',YE='#f0ad2c';
function shell(t,y0,h,dEnd,pt){const m=wall(W0,y0,h,[t,t+.9],[pt,pt+.6]);return m}
const stairs=(t,y0,y1)=>{for(let i=0;i<15;i++)G(t+i*.03,'drop',6.9,7.9+i*.245,()=>{const d=7.75+i*.245,y=y0+(i+1)*(y1-y0)/16;B(6.42,7.34,y-.08,y,d,d+.27,C('#b27a46'))})};
// TERREO
const t1=at('d1',-.1),p1=at('d2',.1),A1=shell(t1,F,H1,17,p1),A1b=wall(YE,F,H1,[t1,t1+.9],[p1,p1+.6]);
wd(2,16.85,7.35,F-.2,H1,[],A1);inL(()=>{wd(2,7.5,2.5,F-.2,H1,[],A1);wd(11.5,16.85,2.5,F-.2,H1,[],A1)});
wx(5.4,7.35,6.9,F,H1,[[5.6,6.5,F,2.4]],A1b);wx(2.5,7.5,16.85,F,H1,[[3.1,6.8,F,2.5]],A1);wx(2.65,7.35,11.5,F,H1,[[2.9,5.3,F,2.6],[5.55,6.4,F,2.5]],A1);
const w1=at('d1',.55);G(w1,'pop',6,6.9,()=>{B(5.63,6.47,F,2.38,6.95,7.01,C('#2f7f86'));B(6.3,6.36,1.1,1.5,6.88,6.95,steel)},F);G(w1+.05,'pop',5,16.9,()=>winx(3.1,6.8,F,2.5,16.85,3),F);G(w1+.1,'pop',4,11.5,()=>winx(2.9,5.3,F,2.6,11.5,3),F);G(w1+.15,'pop',5.4,9.5,()=>wind(6.95,11.5,F,2.95,5.3,5),F);
G(at('d1',.5),'drop',4.1,4.4,()=>{const c=car(4,4.4,'#d8392f');c.rotation.y=0});
stairs(at('d1',.7),F,S2);
const k1=at('d2',.15);
G(k1,'drop',7,14.2,()=>{B(6.72,7.33,F,F+.88,12.6,16.4,cab);B(6.68,7.33,F+.88,F+.94,12.6,16.4,top);B(6.8,7.25,F+.94,F+.96,13.2,13.9,black);B(6.85,7.25,F+.9,F+.95,14.8,15.4,steel);B(6.68,7.33,F,F+1.9,11.85,12.55,steel)},F);
G(k1+.15,'drop',4.4,14.4,()=>{B(3.9,4.9,F+.7,F+.77,13.3,15.5,C('#9a6337'));for(const[a,b]of[[4,13.4],[4.8,13.4],[4,15.4],[4.8,15.4]])cyl(a,F,F+.7,b,.04,black)},F);[[3.55,13.8,1],[3.55,14.9,1],[5.25,13.8,-1],[5.25,14.9,-1]].forEach(([x,d,s],i)=>G(k1+.25+i*.06,'pop',x,d,()=>chair(x,d,s*Math.PI/2,'#2f7f86'),F));G(k1+.5,'pop',3,16.3,()=>plant(3,16.3,F,1.2),F);G(k1+.5,'pop',4.4,14.4,()=>{cyl(4.4,F+.77,F+.87,14.4,.2,C('#f2b21b'),.24);sph(4.35,F+.95,14.4,.08,C('#d8392f'));sph(4.47,F+.95,14.45,.08,C('#5fa23a'))},F);
// 2o ANDAR
const t2=at('e1',-.14),p2=at('e1',.62),A2=shell(t2+.25,S2,H2,17,p2),A2b=wall(YE,S2,H2,[t2+.25,t2+1.15],[p2,p2+.6]);
const slab=(t,y0,y1,back)=>{G(t,'slide',5,4.5,()=>B(2.5,7.5,y0,y1,1.3,7.5,M.conc));G(t+.05,'slide',5.9,9.5,()=>{B(5.3,6.4,y0,y1,7.5,11.5,M.conc);B(6.4,7.5,y0,y1,7.5,7.72,M.conc);B(7.35,7.5,y0,y1,7.7,11.5,M.conc)});G(t+.1,'slide',5,14.2,()=>B(2.5,7.5,y0,y1,11.5,17,M.conc))};
slab(t2,H1,S2);G(t2+.5,'rise',5,9,()=>{B(2.65,7.35,S2,S2+.02,2.1,7.5,M.wood,{sh:false});B(2.65,7.35,S2,S2+.02,13.5,16.85,M.wood,{sh:false});B(5.4,7.35,S2,S2+.02,11.5,13.5,M.wood,{sh:false});B(2.65,5.3,S2,S2+.025,11.6,13.5,M.wet,{sh:false})},S2);
wd(2,16.85,7.35,S2,H2,[],A2);inL(()=>{wd(2,7.5,2.5,S2,H2,[],A2);wd(11.5,16.85,2.5,S2,H2,[],A2)});
wx(2.5,7.5,2,S2,H2,[[3,7,S2,5.5]],A2b);wx(2.65,5.4,7.35,S2,H2,[[2.9,5.1,S2+.5,5.5]],A2);wx(2.65,5.4,11.5,S2,H2,[[3.3,4.7,S2+1.1,5.4]],A2);wx(2.65,7.35,13.5,S2,H2,[[5.7,6.55,S2,5.35]],A2,.1);wd(11.65,13.5,5.3,S2,H2,[[12.1,12.9,S2,5.35]],A2,.1);wx(2.5,7.5,16.85,S2,H2,[[3.2,6.8,S2+.7,5.5]],A2);
const w2=at('e1',.55);G(w2,'pop',5,2,()=>winx(3,7,S2,5.5,2,4),S2);G(w2+.05,'pop',4,7.35,()=>winx(2.9,5.1,S2+.5,5.5,7.35,2),S2);G(w2+.1,'pop',4,11.5,()=>winx(3.3,4.7,S2+1.1,5.4,11.5,2),S2);G(w2+.15,'pop',5,16.9,()=>winx(3.2,6.8,S2+.7,5.5,16.85,3),S2);G(w2+.2,'pop',5.3,9.5,()=>wind(7.5,11.5,S2,5.85,5.3,5),S2);G(w2+.25,'pop',5,1.5,()=>rail(2.56,7.44,1.36,2,S2,'flr'),S2);
const q2=at('e1',.62);G(q2,'drop',3.2,4.8,()=>seat(2.75,3.7,3.3,5.9,S2,'#2f7f86','x0'),S2);G(q2+.1,'pop',4.9,4.6,()=>{B(4,5.9,S2+.02,S2+.05,3.5,5.8,C('#d9c7a4'),{sh:false});B(4.5,5.4,S2+.32,S2+.38,4.1,5.1,C('#9a6337'));for(const[a,b]of[[4.6,4.2],[5.3,4.2],[4.6,5],[5.3,5]])cyl(a,S2,S2+.32,b,.03,black)},S2);G(q2+.2,'pop',7.1,4.6,()=>{B(6.85,7.33,S2,S2+.45,3.6,5.6,C('#9a6337'));B(7.2,7.3,S2+.6,S2+1.4,3.8,5.4,black)},S2);G(q2+.28,'pop',6.9,2.7,()=>plant(6.9,2.8,S2,1.1),S2);
stairs(at('e1',.75),S2,S3);
const b2=at('e2',.0);G(b2,'drop',3.5,12.6,()=>{B(2.68,3.5,S2,S2+.55,11.75,13.4,white);B(2.78,3.4,S2+.5,S2+.56,11.9,13.25,M.water);cyl(4.4,S2,S2+.42,13.1,.2,white,.22);B(4.2,4.6,S2+.3,S2+.8,13.3,13.48,white);B(4.3,5,S2,S2+.8,11.68,12,white)},S2);
G(at('e2',.4),'drop',4,15.4,()=>{bed(3.1,4.9,14.3,16.6,S2+.02,'#e8663c','d1');B(5.1,5.5,S2,S2+.5,16.2,16.7,C('#8a5a34'));B(6.8,7.33,S2,S2+2,14,16,C('#9a6337'))},S2);
// 3o ANDAR (so o bloco da frente + chegada da escada)
const t3=at('f1',-.14),p3=at('f1',.55),A3=shell(t3+.22,S3,H3,17,p3),A3b=wall(YE,S3,H3,[t3+.22,t3+1.1],[p3,p3+.6]);
slab(t3,H2,S3);G(t3+.45,'rise',5,9,()=>{B(2.65,7.35,S3,S3+.02,2.1,5.45,M.wood,{sh:false});B(5.4,7.35,S3,S3+.02,5.4,7.5,M.wood,{sh:false});B(2.65,5.3,S3,S3+.025,5.5,7.4,M.wet,{sh:false})},S3);
wd(2,12.5,7.35,S3,H3,[],A3);inL(()=>wd(2,7.5,2.5,S3,H3,[],A3));
wx(2.5,7.5,2,S3,H3,[[3,7,S3+.02,8.4]],A3b);wx(2.65,7.35,5.4,S3,H3,[[5.75,6.6,S3,8.2]],A3,.1);wd(5.5,7.35,5.3,S3,H3,[[6.1,6.9,S3,8.2]],A3,.1);wx(2.65,5.4,7.35,S3,H3,[[3.3,4.7,S3+1.1,8.3]],A3);wx(5.3,7.35,12.35,S3,H3,[[5.5,6.35,S3,8.3]],A3);
const w3=at('f1',.5);G(w3,'pop',5,2,()=>winx(3,7,S3+.02,8.4,2,4),S3);G(w3+.05,'pop',4,7.35,()=>winx(3.3,4.7,S3+1.1,8.3,7.35,2),S3);G(w3+.1,'pop',5.3,10,()=>wind(7.5,12.35,S3,8.75,5.3,6),S3);G(w3+.15,'pop',6,12.4,()=>{B(5.53,6.32,S3,8.28,12.4,12.46,C('#2f7f86'));B(6.1,6.16,S3+.9,S3+1.3,12.46,12.52,steel)},S3);G(w3+.2,'pop',5,1.5,()=>rail(2.56,7.44,1.36,2,S3,'flr'),S3);
const q3=at('f1',.3);G(q3,'drop',4.2,3.6,()=>{bed(2.75,4.9,2.9,4.9,S3+.02,'#2f7f86','x1');},S3);G(q3+.08,'pop',7,3.6,()=>{B(6.8,7.33,S3,S3+2.1,3.3,5.2,C('#9a6337'))},S3);G(q3+.15,'pop',6.1,2.9,()=>plant(6.9,2.6,S3,1.1),S3);
G(at('f1',.6),'drop',3.8,6.4,()=>{B(2.68,3.5,S3,S3+.55,5.6,7.25,white);B(2.78,3.4,S3+.5,S3+.56,5.75,7.1,M.water);cyl(4.4,S3,S3+.42,5.95,.2,white,.22);B(4.2,4.6,S3+.3,S3+.8,5.52,5.7,white);B(4.1,4.9,S3,S3+.8,7.02,7.33,white)},S3);
// cobertura
const tr=at('f1',1)+.02;G(tr,'slide',5,4.7,()=>{B(2.45,7.55,H3,H3+.2,1.2,7.55,white)});G(tr+.1,'slide',6.4,10,()=>B(5.2,7.55,H3,H3+.2,7.5,12.6,white));
for(let i=0;i<6;i++)G(tr+.4+i*.05,'drop',3.5+(i%3)*1.5,3.4+(i/3|0)*2.2,()=>{const m=new T.Mesh(new T.BoxGeometry(1.35,.07,1.95),M.solar);m.position.set(X(3.5+(i%3)*1.5),H3+.48,Z(3.2+(i/3|0)*2.3));m.rotation.x=.16;add(m);B(3+(i%3)*1.5,4+(i%3)*1.5,H3+.2,H3+.42,3.1+(i/3|0)*2.3,3.3+(i/3|0)*2.3,steel)},H3);
// TERRACO em cima do bloco de tras
const tt=at('h2',.15);
G(tt-.2,'rise',5,14.5,()=>{B(2.6,7.4,S3,S3+.03,12.5,16.95,M.deck,{sh:false});B(2.6,5.3,S3,S3+.03,11.55,12.5,M.deck,{sh:false})},S3);
G(at('h1',.1),'rise',5,14.5,()=>{B(7.35,7.5,S3,S3+1.05,12.5,17,white)},S3);inL(()=>G(at('h1',.1),'rise',2.5,14.5,()=>B(2.5,2.62,S3,S3+1.05,11.5,17,white),S3));G(at('h1',.1),'rise',5,16.9,()=>rail(2.6,7.4,11.56,16.95,S3,'b'),S3);G(at('h1',.1),'rise',4,11.5,()=>rail(2.6,5.25,11.56,16.95,S3,'f'),S3);
G(tt,'drop',4,14.6,()=>{cyl(4,S3,S3+.72,14.5,.06,black);cyl(4,S3+.72,S3+.78,14.5,.72,C('#9a6337'),.72,26);cyl(4,S3+.78,S3+.9,14.5,.2,C('#f2b21b'),.24)},S3);[[3.05,14.5,1],[4.95,14.5,-1],[4,15.5,2],[4,13.5,0]].forEach(([x,d,r],i)=>G(tt+.1+i*.06,'pop',x,d,()=>chair(x,d,r==2?Math.PI-.0:r*Math.PI/2,'#2f7f86',S3),S3));
G(tt+.25,'drop',6.9,15.8,()=>{B(6.5,7.3,S3,S3+.85,14.9,16.3,C('#c9502a'));B(6.45,7.33,S3+.85,S3+.92,14.85,16.35,top);B(6.6,7.2,S3+.92,S3+1.02,15.2,16,black);for(let i=0;i<5;i++)B(6.62,7.18,S3+1.02,S3+1.05,15.25+i*.16,15.3+i*.16,steel)},S3);
G(tt+.3,'pop',2.95,12,()=>plant(2.95,12.1,S3,1.5),S3);G(tt+.35,'pop',2.95,16.5,()=>plant(2.95,16.5,S3,1.4),S3);G(tt+.4,'pop',7.05,13,()=>plant(7.05,13,S3,1.3),S3);
const bulb=C('#ffe3a0',{emissive:'#ffc25a',emissiveIntensity:1.6});for(let k=0;k<2;k++)G(tt+.45+k*.1,'pop',5,14.5,()=>{const P=k?[[2.7,16.7],[7.3,12.6]]:[[2.7,11.8],[7.3,16.7]];for(const[x,d]of P)if(!(k==1&&x>7))cyl(x,S3,S3+2.5,d,.035,black);const wp=u=>new T.Vector3(X(mix(P[0][0],P[1][0],u)),S3+2.5-Math.sin(u*Math.PI)*.45,Z(mix(P[0][1],P[1][1],u)));add(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3([0,.25,.5,.75,1].map(wp)),24,.018,5),black));for(let i=0;i<=12;i++){const u=i/12;sph(mix(P[0][0],P[1][0],u),S3+2.45-Math.sin(u*Math.PI)*.45,mix(P[0][1],P[1][1],u),.07,bulb,1,1,1,8)}},S3);
// gente
const trey=person(5,2.2,{helmet:1,shirt:'#e9eef2',pants:'#33547e',s:1.1});
const f1=pp(tt+.5,3.2,15.9,{shirt:'#7a5bb0',skin:'#8d5a3a',hair:'#1c1310',long:1,r:2.2},S3),f2=pp(tt+.6,5.6,13.6,{shirt:'#3f8f5a',skin:'#e6b18c',hair:'#6b3a1d',r:-1.2},S3),f3=pp(tt+.7,5.9,15.6,{shirt:'#e8453c',skin:'#c98a5e',hair:'#2a1a12',r:1.2},S3);
const pas=[pp(at('a1',0)-1,0,-.9,{shirt:'#3aa6d0',skin:'#8d5a3a',hair:'#1c1310'}),pp(at('a1',0)-1,0,-1.5,{shirt:'#e8453c',skin:'#e6b18c',hair:'#6b3a1d',long:1})];
// setas de luz e de ar
const mkA=(n,c,pts)=>{const cv=new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(X(p[0]),p[1],Z(p[2])))),m=new T.MeshBasicMaterial({color:c}),l=[];for(let i=0;i<n;i++){const q=new T.Group(),a=new T.Mesh(new T.ConeGeometry(.24,.5,12),m),b=new T.Mesh(new T.CylinderGeometry(.09,.09,.45,8),m);a.position.y=.25;b.position.y=-.2;q.add(a,b);S.add(q);l.push({q,cv,o:i/n})}return l};
const SUNA=[...mkA(5,'#ffd21f',[[3.9,13,9.9],[3.9,9.5,9.2],[3.9,7.8,8],[3.9,7.5,6.2]]),...mkA(6,'#ffd21f',[[3.9,13,9.6],[3.9,7.5,9.3],[3.9,4.9,8],[3.9,4.4,5]]),...mkA(7,'#ffd21f',[[3.9,13,9.9],[3.9,6,9.9],[3.9,2.2,10.8],[3.9,1.6,13.6]])];
const AIRA=[...mkA(6,'#ff6a3c',[[3.6,1.9,14.5],[3.6,2.4,11.5],[3.6,6,10],[3.6,13.5,9.8]]),...mkA(5,'#ff6a3c',[[3.6,4.9,4.6],[3.6,5,7.3],[3.6,7.5,9],[3.6,13.5,9.2]])];
const UPV=new T.Vector3(0,1,0);function flow(l,t,on,sp){for(const a of l){const u=(a.o+t*sp)%1;a.q.visible=on>.02;if(!a.q.visible)continue;a.q.position.copy(a.cv.getPointAt(u));a.q.quaternion.setFromUnitVectors(UPV,a.cv.getTangentAt(u));a.q.scale.setScalar(Math.max(.01,on*Math.min(1,u*7,(1-u)*7)))}}
const beamM=new T.MeshBasicMaterial({color:'#ffdf5a',transparent:true,opacity:0,depthWrite:false,side:T.DoubleSide});const beam=new T.Mesh(new T.BoxGeometry(2.7,12,3.6),beamM);beam.position.set(X(3.95),6.1,Z(9.5));beam.renderOrder=4;S.add(beam);
lamps([[4.4,2.5,14.3],[5,5.3,4.5],[5,8.2,3.8],[4.6,8.3,14.5],[4,2.2,9]]);
const tc=at('g1',.12),tA=at('i1',0)-.12,tback=at('i1',1)+.1;
const K=[[0,5.6,2.6,-11.5,4.9,3.0,4,42],[at('a1',1),5.2,3,-9.4,4.9,2.9,5,42],[at('a2',.25),5,15,-13,5,1.5,4,42],[at('a2',1),5,20,-12.5,5,0,5.5,42],
[at('b1',.6),5,24,-4,5,0,8.6,42],[at('b2',.9),5,24.5,-2,5,0,9.3,42],[at('b3',1),5,21,0,5,0,9.6,42],[at('c1',.9),5.4,20,-1,5,0,9.5,42],[at('c2',.9),5,18,1,4.6,0,9.5,42],[at('c3',.5),4.6,16,1.5,5,0,9.8,42],[at('c3',1),5.6,19,-3.5,5,0,9.2,42],
[at('d1',.55),6.6,13,-7,5,.8,5.5,42],[at('d1',1),5.6,12.5,-2.5,5,.6,7,42],[at('d2',.45),4.6,14,7.5,5,.4,13.1,42],[at('d2',1),5,12.5,8.2,5,.4,13.4,42],
[at('e1',.25),6.2,19,-9,5,3,7,42],[at('e1',.7),5.2,16,-1.8,5,3.2,5.2,42],[at('e1',1),5,15,-.6,5,3.2,5.2,42],[at('e2',.35),4.6,15.5,8,5,3.2,13.6,42],[at('e2',1),5,14.5,9,5,3.2,14,42],
[at('f1',.2),6,22,-7,5,6,5.5,42],[at('f1',.6),5.2,18,-1.5,5,6.1,4.6,42],[at('f1',1),4.8,18.6,1.6,5,6.1,5.5,42],
[at('g1',.05),-9,19,-9,5,5,8,42],[at('g1',.8),-19,12,1,5,4.4,9,42],[at('g2',.3),-21,8.5,7,5,5,9.4,42],[at('g2',1),-19,7.4,9.5,5,4.6,9.4,42],[at('g3',.6),-20,7.6,11,5,5.6,9.5,42],[at('g3',1),-20,8.4,12.5,5,5.6,9.8,42],
[at('h1',.5),-7.5,15.5,25,5,6,13,42],[at('h1',1),-4.5,14.5,27,4.9,6.2,13.5,42],[at('h2',.6),0,12,26,4.8,6.6,14,42],[tA-.001,2.6,10.6,24,4.8,6.8,14,42],
[tA,-19,19,-4,5,4.3,9.2,42],[tback-.001,-21,14,4,5,4.3,9.6,42],[tback,6,6,-17,5,4.5,5,42],[at('i2',1),5,4,-16.5,5,4.6,5,42],[V.dur,5,3,-15,5,4.5,5,42]];
const LB=[['a',at('b3',.3),at('b3',1)+.3,'NO WINDOW',5,1.6,7.4,'#d8392f'],['a',at('b3',.5),at('b3',1)+.3,'NO WINDOW',5,1.6,11.4,'#d8392f'],
['a',at('c3',.12),at('c3',1),'FRONT BLOCK',5,.6,4,'#d9a014'],['a',at('c3',.3),at('c3',1),'BACK BLOCK',5,.6,14.6,'#3a6fb0'],['a',at('c3',.55),at('c3',1),'GARDEN',3.9,3.2,9.5,'#4f9a3d'],
['a',at('d1',.7),at('d2',.05),'PARKING',4.1,2,4.2,'#d8392f'],['a',at('d2',.35),at('d2',1)+.15,'KITCHEN',5.4,1.6,14,'#2f5d50'],
['a',at('e1',.72),at('e1',1)+.05,'LIVING ROOM',4.6,4.6,4.5,'#2f7f86'],['a',at('e2',.12),at('e2',1)+.12,'BATHROOM',3.8,4.6,12.3,'#3a8fd0'],['a',at('e2',.5),at('e2',1)+.12,'BEDROOM',4.2,4.3,15.4,'#e8663c'],
['a',at('f1',.45),at('f1',1)+.25,'BEDROOM',4.6,7.3,3.4,'#2f7f86'],['a',at('f1',.75),at('f1',1)+.25,'BATHROOM',3.8,7.4,6.5,'#3a8fd0'],
['a',at('g2',.55),at('g2',1)+.15,'FLOOR 3',5,7.4,4.6,'#d9a014'],['a',at('g2',.65),at('g2',1)+.15,'FLOOR 2',5,4.5,4.6,'#d9a014'],['a',at('g2',.75),at('g2',1)+.15,'FLOOR 1',5,1.6,14.3,'#d9a014'],['a',at('g3',.5),at('g3',1)+.15,'WARM AIR OUT',3.9,11.6,9.6,'#ff6a3c'],
['a',at('h2',.6),tA-.05,'ROOF TERRACE',5,9.4,14.5,'#c9502a'],['a',at('i1',.05),at('i1',1),'BEDROOM',5,7.6,4,'#2f7f86'],['a',at('i1',.12),at('i1',1),'BEDROOM',5,4.6,15.4,'#e8663c'],['a',at('i1',.55),at('i1',1),'PARKING',4.2,1.2,3.6,'#d8392f'],['a',at('i1',.66),at('i1',1),'GARDEN',3.9,2.8,9.5,'#4f9a3d'],['a',at('i1',.84),at('i1',1),'TERRACE',4.6,7.9,14.5,'#c9502a']];
const BIG=[[-.3,at('a1',1)+.12,'WHO BUYS THIS?'],[at('a2',.06),at('a2',.55),'5 METERS WIDE'],[at('b1',.45),at('b1',1)+.15,'THE TRAP'],[at('c2',.35),at('c2',1)+.12,'A HOLE'],[at('d1',.05),at('d1',.6),'FLOOR 1'],[at('e1',.02),at('e1',.55),'FLOOR 2'],[at('f1',.02),at('f1',.4),'FLOOR 3'],[at('i1',.05),at('i1',1),'2 BEDS, 2 BATHS'],[at('i2',.1),V.dur,'TAKE IT OR PASS?']];
const SOUNDS=[['whoosh',at('a2',.05)],['whoosh',at('b1',.2)],['whoosh',at('c2',0)],['shine',at('c3',.45)],['whoosh',at('g1',.15)],['shine',at('g2',.1)],['whoosh',at('g3',.3)],['whoosh',at('h1',.1)],['shine',at('h2',.3)],['whoosh',tback]];
const evening=t=>t<at('i1',1)+.1?mix(0,.72,ss((t-at('h1',.3))/2.2)):.62;
function update(t){
 // sol sempre no eixo do lote, para entrar entre os predios
 if(t<at('g1',.5)){sun.position.set(-7,31,mix(6,10,t/at('g1',.5)))}else if(t<at('h1',.3)){const u=ss((t-at('g1',.5))/1.7);const a=mix(-.55,.42,u);sun.position.set(-3,Math.cos(a)*32,-11-Math.sin(a)*32)}else if(t<tback){const e=ss((t-at('h1',.3))/2);sun.position.set(mix(-3,-18,e),mix(29,15,e),mix(-24,-34,e))}else sun.position.set(-7,17,14);
 const cut=ss((t-tc)/.5)*(t<tback?1:0);leftG.scale.y=Math.max(.001,1-cut);leftG.visible=cut<.99;for(const o of farL)o.visible=cut<.5;
 {const k=ss((t-at('b3',0))/.4)*(1-ss((t-at('c2',-.1))/.3));shadeM.opacity=.72*k;glowM.opacity=.3*ss((t-at('b3',.1))/.4)*(1-ss((t-at('c2',-.1))/.3));veil.forEach((m,i)=>m.visible=(i==1||i==2?shadeM:glowM).opacity>.01)}
 const so=ss((t-at('g2',.05))/.4)*(1-ss((t-at('g3',0))/.4));flow(SUNA,t,so,.42);beamM.opacity=.34*so;beam.visible=so>.02;flow(AIRA,t,ss((t-at('g3',.25))/.4)*(1-ss((t-at('h1',.05))/.3)),.42);
 pas.forEach((p,i)=>{P0(p,(i?11.5:-1)+(i?-1:1)*t*1.5,-1.1-i*.6,i?-Math.PI/2:Math.PI/2);pose(p,t+i,'walk');p.g.visible=t<at('b1',0)});
 if(t<at('b1',.3)){P0(trey,6.4,.3,.1);pose(trey,t,'idle');trey.h.rotation.y=Math.sin(t*4)*.5;trey.ra.rotation.set(-2.6,0,-.35)}
 else if(t<at('c3',0)){P0(trey,5,-.8,Math.PI);pose(trey,t,'point')}
 else if(t<at('d1',0)){P0(trey,6.4,1,Math.PI*.9);pose(trey,t,'up')}
 else if(t<at('d2',.0)){P0(trey,6.5,2.6,0,.1);pose(trey,t,'wave')}
 else if(t<at('e1',0)){P0(trey,5.8,12.9,2.4,F);pose(trey,t,'point')}
 else if(t<at('e2',0)){P0(trey,6.2,3.2,.2,S2);pose(trey,t,'wave')}
 else if(t<at('f1',0)){P0(trey,6.1,14.6,2.6,S2);pose(trey,t,'wave')}
 else if(t<at('g1',.1)){P0(trey,5.7,4.6,.2,S3);pose(trey,t,'up')}
 else if(t<at('h1',0)){P0(trey,4.6,8.5,-Math.PI/2,.16);pose(trey,t,'up')}
 else if(t<tback){P0(trey,4.1,12.7,Math.PI,S3);pose(trey,t,'up')}
 else{P0(trey,6.3,.2,.1);pose(trey,t,t<at('i2',0)?'wave':'point')}
 pose(f1,t,'up');pose(f2,t+.4,'wave');pose(f3,t,'idle');
}
