//@city
// Vila sem carros. Lote 60 x 100: x -25..35, d 0..100. Lojas d 3..13, garagem 15..33, parque no meio, casa dele no fundo.
const X0=-25,X1=35,none=(f)=>G(-1,'none',5,50,f);
const pane=C('#7cc4e0',{roughness:.12}),pane2=C('#5fa9cc',{roughness:.12}),lit=C('#8fd0ea',{roughness:.15,emissive:'#ffb55c',emissiveIntensity:0});
const cream=C('#f3ead9'),wht=C('#f7f4ee'),dark=C('#3b3f46'),wood=C('#a8703f'),teal=C('#2f7f86'),rust=C('#c9502a'),gold=C('#f2b21b');
// janela: eixo 'd' = parede ao longo de x olhando p/ d (s=-1 frente, 1 fundo); 'x' = parede ao longo de d (s=-1 esquerda, 1 direita)
function win(ax,p,a,y,w,h,s,m=lit){const q=(u,v)=>s>0?[p+u,p+v]:[p-v,p-u],[i,j]=q(0,.06),[k,l]=q(.02,.1);if(ax=='d'){B(a-.08,a+w+.08,y-.08,y+h+.08,i,j,dark);B(a,a+w,y,y+h,k,l,m)}else{B(i,j,y-.08,y+h+.08,a-.08,a+w+.08,dark);B(k,l,y,y+h,a,a+w,m)}}
// ---------- cidade em volta
none(()=>{B(38.5,47,-.2,-.045,-90,190,M.asph,{sh:false});B(-37,-28.5,-.2,-.045,-90,190,M.asph,{sh:false});B(36,38.5,-.2,.0,0,100,M.pave,{sh:false});B(-28.5,-26,-.2,.0,0,100,M.pave,{sh:false});B(-90,100,-.2,-.04,103,111,M.asph,{sh:false});B(-90,100,-.2,.005,100.2,103,M.pave,{sh:false});
 for(let i=-20;i<48;i++){const d=i*4;if(d>-11&&d<0||d>101&&d<112)continue;for(const x of[42.7,-32.9])B(x,x+.25,-.04,-.03,d,d+2,white,{sh:false})}for(let i=-22;i<25;i++)if(Math.abs(i*4-43)>5&&Math.abs(i*4+33)>5)B(i*4,i*4+2,-.035,-.025,106.9,107.1,white,{sh:false});
 for(let i=0;i<7;i++)B(.5+i*1.35,1.3+i*1.35,-.045,-.03,-9.8,-2.6,white,{sh:false});
 const cols=['#e8dcc4','#dfe6ea','#e7c9a9','#f0ebdf','#e6d3b5','#dfe8e0','#eadfd0','#d9c3c0'];let k=0;const hs=(x,d,fl)=>viz(x,d,8+rnd()*1.5,9,fl??(rnd()<.35?2:1),cols[k++%8],d<0?1:0);
 for(let x=-82;x<95;x+=12)if(x<-46||x>-36)if(x+10<37||x>48){hs(x,-25);hs(x+1,-45);hs(x,118);hs(x+1,137)}
 for(let d=2;d<98;d+=13.5){hs(-48.5,d);hs(-66,d);hs(50,d);hs(67,d)}});
none(()=>{for(let i=0;i<46;i++){const s=i%4,x=s==0?-27.3:s==1?37.3:-80+rnd()*170,d=s<2?4+(i>>2)*8.5:s==2?-13.3:113.5+rnd()*2;if(s>1&&(Math.abs(x-43)<7||Math.abs(x+33)<7||Math.abs(x-5)<7))continue;tree(x,d,1.1+rnd()*.6,['#5fa23a','#549634','#6bae42'][i%3])}});
// terreno
none(()=>B(X0,X1,-.05,.03,0,100,M.dirt,{sh:false}));
none(()=>{const w=C('#e4dccb');B(X0-.2,X0,0,2,13,100,w);B(X1,X1+.2,0,2,13,100,w);B(X0,X1,0,2,100,100.2,w)});
// zonas coloridas do plano
const Z0=[['#f2b21b',at('a3',.0),at('b1',.1),X0+1,X1-1,2,13.5],['#e8574a',at('a3',.17),at('b2',.05),X0+1,X1-1,15,33],['#9b6fd6',at('a3',.33),at('c1',.1),X0+1,-11.5,36,97],['#3f9be0',at('a3',.48),at('d1',.1),21,X1-1,36,97],['#5cc24f',at('a3',.72),at('e2',.1),-10,19.5,36,97]];
for(const[c,a,b,x0,x1,d0,d1]of Z0){G(a,'pop',(x0+x1)/2,(d0+d1)/2,()=>B(x0,x1,.04,.16,d0,d1,C(c,{roughness:1}),{sh:false}));AN[AN.length-1].out=b}
// ---------- 6 lojas
const tb=at('b1',.15),SC=[['#2f7f86','CAFE'],['#c9502a','BAKERY'],['#7a5bb0','BOOKS'],['#3f8f5a','MARKET'],['#d9a014','PIZZA'],['#3a6fb0','GYM']];
function sign(txt,col){const c=document.createElement('canvas');c.width=512;c.height=96;const q=c.getContext('2d');q.fillStyle=col;q.fillRect(0,0,512,96);q.fillStyle='#fff';let fz=66;do{q.font='900 '+fz+'px Mont';fz-=3}while(q.measureText(txt).width>460);q.textAlign='center';q.textBaseline='middle';q.fillText(txt,256,52);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return std({map:t})}
G(tb-.1,'rise',5,2,()=>{B(X0,X1,0,.06,-.1,15,M.pave,{sh:false})});
SC.forEach(([c,n],i)=>{const x=i<3?X0+.2+i*7.9:11.4+(i-3)*7.9,w=7.6;G(tb+i*.11,'drop',x+w/2,8,()=>{B(x,x+w,0,4,4,13,i%2?wht:cream);B(x-.05,x+w+.05,4,4.5,3.9,13.1,dark);B(x+.15,x+w-.15,4.02,4.42,4.3,12.8,C('#cfcac0'));win('d',4,x+.5,.35,4.2,2.3,-1);win('d',4,x+5.3,.1,1.6,2.5,-1);B(x+1,x+2.4,4.4,5.1,9,10.2,steel);B(x+5,x+6,4.4,5,7,7.8,steel);
  for(let k=0;k<8;k++){const m=B(x+k*w/8,x+(k+1)*w/8,2.95,3.05,2.5,4,k%2?white:C(c));m.rotation.x=-.32}});
 G(tb+.3+i*.11,'pop',x+w/2,3.9,()=>{const g=new T.PlaneGeometry(w-1.2,.95),m=new T.Mesh(g,sign(n,c));m.position.set(X(x+w/2),3.72,Z(3.85));add(m)},3.7);
 G(tb+.45+i*.11,'pop',x+w/2,1.2,()=>{if(i%3!=2)for(const a of[x+1.6,x+5]){cyl(a,.06,.8,1.6,.04,black);cyl(a,.8,.85,1.6,.5,C('#9a6337'),.5,16);chair(a-.8,1.6,Math.PI/2,c,.06);chair(a+.8,1.6,-Math.PI/2,c,.06);const u=new T.Mesh(new T.ConeGeometry(1.1,.5,10),C(c,{flatShading:true}));u.position.set(X(a),2.5,Z(1.6));add(u);cyl(a,.8,2.3,1.6,.03,white)}else{B(x+2,x+4,.4,.5,1,1.5,wood);B(x+2.2,x+2.3,.06,.4,1,1.5,black);B(x+3.7,x+3.8,.06,.4,1,1.5,black)}})});
// ---------- estacionamento 40 vagas com teto solar
const tp=at('b2',0);
G(tp-.05,'rise',5,24,()=>{B(X0,X1,.0,.07,15,33,M.asph,{sh:false});B(1,9.5,.0,.075,-.1,15,M.asph,{sh:false});for(const[a,b]of[[X0,0],[10,X1]])for(let i=0;i<=10;i++){const x=a+i*(b-a)/10;for(const d of[15.4,27.6])B(x-.06,x+.06,.07,.085,d,d+5,white,{sh:false})}});
const cc=['#d8392f','#f4f5f6','#2f6fb5','#3b3f46','#f2b21b','#9aa3ab','#2f8f6a','#e07a2f'],slot=[];for(const[a,b]of[[X0,0],[10,X1]])for(let i=0;i<10;i++)for(const d of[18,30.1])slot.push([a+(i+.5)*(b-a)/10,d]);
const base=cc.map(c=>{const g=new T.Group(),o=cur;cur=g;const e=car(5,0,c);cur=o;e.position.set(0,0,0);bake(g);return g});
const cars=slot.map(([x,d],i)=>{const m=base[(i*5+(i>>3))%8].clone();m.position.set(X(x),.07,Z(d));m.rotation.y=d<24?0:Math.PI;m.userData.t=tp+.45+((i*7)%40)*.028;S.add(m);return m});
for(const[a,b]of[[X0+.4,-.2],[10.2,X1-.4]])for(const d of[15.6,27.8])G(at('b2',.52)+(d>20?.15:0)+(a>0?.08:0),'slide',(a+b)/2,d+2.3,()=>{for(let i=0;i<=5;i++){const x=mix(a+.1,b-.1,i/5);B(x-.09,x+.09,.07,2.7,d+2.2,d+2.4,white)}B(a,b,2.7,2.85,d,d+4.6,white);const n=10;for(let i=0;i<n;i++)for(let k=0;k<2;k++){const x=a+(i+.06)*(b-a)/n;const g=new T.BoxGeometry((b-a)/n*.9,.08,2.1);const m=new T.Mesh(g,M.solar);m.position.set(X(x+(b-a)/n*.45),2.93,Z(d+1.25+k*2.15));add(m)}});
const tga=at('b3',.05);G(tga,'drop',5,34.5,()=>{for(const x of[.2,9.8]){B(x-.35,x+.35,0,4.6,34,34.9,rust)}B(-.3,10.3,4.1,4.9,33.95,34.95,rust);for(let i=0;i<7;i++)cyl(1.4+i*1.2,0,1,34.4,.14,gold,.14,10)});G(tga+.25,'pop',5,33.8,()=>{const m=new T.Mesh(new T.PlaneGeometry(7,1),sign('NO CARS INSIDE','#c9502a'));m.position.set(X(5),4.5,Z(33.9));add(m)},4.5);
const tgr=at('b3',.3);
// ---------- 10 casas geminadas x -24.8..-12 d 36..96
const tc=at('c1',.05),HC=['#e9b44c','#7fb7a6','#e08b6d','#f1e6d0','#8fb1d6'];
for(let i=0;i<10;i++){const d=36+i*6;G(tc+i*.1,'drop',-16,d+3,()=>{const c=C(HC[i%5]);B(-20.5,-12.6,.05,5.8,d,d+5.95,c);B(-12.7,-12.45,.05,6,d-.06,d+.1,wht);B(-20.6,-12.5,5.75,5.95,d-.02,d+6,wht);
  win('x',-12.6,d+.6,.15,1.1,2.2,1,C(['#c9502a','#2f5d50','#3a6fb0'][i%3]));win('x',-12.6,d+2.5,.9,2.5,1.4,1);win('x',-12.6,d+.8,3.7,1.5,1.3,1);win('x',-12.6,d+3.4,3.7,1.5,1.3,1);win('x',-20.5,d+1,.2,3.6,2.2,-1);win('x',-20.5,d+.8,3.7,1.5,1.3,-1);win('x',-20.5,d+3.4,3.7,1.5,1.3,-1);B(-12.5,-11.4,2.55,2.68,d+.3,d+2.1,wht)});
 G(tc+.3+i*.1,'slide',-16.5,d+3,()=>{const rh=1.7,y=5.95,cx=-16.55,hf=4.1,an=Math.atan2(rh,hf),L=Math.hypot(rh,hf)+.35;for(const s of[-1,1]){const g=new T.BoxGeometry(L,.16,6);uv(g,2);const m=new T.Mesh(g,M.roof);m.position.set(X(cx+s*Math.cos(an)*(L/2)),y+rh-Math.sin(an)*L/2+.05,Z(d+3));m.rotation.z=-s*an;add(m)}
   const sh=new T.Shape([new T.Vector2(-hf,0),new T.Vector2(hf,0),new T.Vector2(0,rh)]);for(const q of i==0?[d]:i==9?[d+5.85]:[]){const m=new T.Mesh(new T.ExtrudeGeometry(sh,{depth:.1,bevelEnabled:false}),wht);m.position.set(X(cx),y,Z(q+.1));add(m)}for(let k=0;k<3;k++){const m=new T.Mesh(new T.BoxGeometry(1.7,.06,1.05),M.solar);m.position.set(X(cx+2),y+rh-Math.sin(an)*2/Math.cos(an)+.25,Z(d+1.7+k*1.2));m.rotation.z=-an;add(m)}});
 G(at('c2',.15)+i*.05,'rise',-22.8,d+3,()=>{B(-24.9,-20.5,.03,.07,d,d+6,M.grass,{sh:false});B(-22.3,-20.5,.06,.13,d+.8,d+4.8,M.deck,{sh:false});B(-24.9,-20.5,0,1.4,d-.05,d+.07,wood);if(i%3==0){B(-24.3,-23,.06,.45,d+1.5,d+4,wht);B(-24.15,-23.15,.4,.47,d+1.65,d+3.85,M.water)}else if(i%3==1)tree(-23.6,d+3.8,.75);else for(let k=0;k<3;k++)B(-24.4+k*.7,-23.9+k*.7,.05,.35,d+1.5,d+4.5,C(['#4f9a3d','#62ad45','#e8453c'][k]))})}
// ---------- 2 predios, 5 andares, 4 aptos por andar
const td=at('d1',.05),FH=3;
[[38,'#2f7f86'],[68,'#c9502a']].forEach(([d,col],b)=>{const ac=C(col);for(let f=0;f<5;f++)G(td+b*.15+f*.17,'drop',28,d+12,()=>{const y=.1+f*FH;B(23,33,y,y+FH-.12,d,d+24,f%2?wht:cream);B(22.9,33.1,y+FH-.14,y+FH,d-.1,d+24.1,wht);B(22.9,23.05,y,y+FH,d+11.2,d+12.8,ac);win('x',23,d+11.5,y+.5,1,1.8,-1);
   for(let a=0;a<4;a++){const q=d+.5+a*5.7+(a>1?1.2:0)-(a>1?.2:0);win('x',23,q+.6,y+.15,2.6,2.2,-1);win('x',23,q+3.9,y+.9,1,1.3,-1);win('x',33,q+.8,y+.9,1.4,1.3,1);win('x',33,q+3.4,y+.9,1.4,1.3,1)}for(const s of[-1,1])for(const x of[25,29.5])win('d',s<0?d:d+24,x,y+.9,1.5,1.3,s)});
 for(let f=1;f<5;f++)G(at('d2',.25)+b*.1+f*.09,'pop',22.3,d+12,()=>{const y=.1+f*FH;for(let a=0;a<4;a++){const q=d+.5+a*5.7+(a>1?1:0);B(21.5,23,y-.06,y+.06,q+.3,q+3.6,ac);B(21.48,21.53,y+.06,y+1,q+.3,q+3.6,glass);B(21.46,21.55,y+1,y+1.06,q+.3,q+3.6,black);for(const z of[q+.3,q+3.55])B(21.5,23,y+1,y+1.05,z,z+.05,black);if((a+f)%2)sph(22.1,y+.4,q+3,.28,C('#4f9a3d'));else B(21.9,22.5,y+.06,y+.5,q+1,q+1.6,gold)}},.1+f*FH);
 G(at('d2',.25)+b*.1,'pop',22.3,d+12,()=>{for(let a=0;a<4;a++){const q=d+.5+a*5.7+(a>1?1:0);B(20.6,23,.05,.14,q+.3,q+3.6,M.deck,{sh:false});B(20.6,20.9,.1,.7,q+.3,q+3.6,C('#4f9a3d'))}});
 G(td+b*.15+.95,'slide',28,d+12,()=>{const y=.1+5*FH;B(22.8,33.2,y,y+.7,d-.2,d+24.2,ac);B(23.1,32.9,y+.68,y+.74,d+.1,d+23.9,C('#cfcac0'));B(26.5,30,y+.7,y+2.9,d+10.5,d+13.5,wht);for(let i=0;i<14;i++){const m=new T.Mesh(new T.BoxGeometry(1.5,.08,3.2),M.solar);const k=i%7;m.position.set(X(24.4+k*1.15*1.1),y+1.1,Z(d+(i<7?4:19.5)));m.rotation.x=.25;add(m)}})});
// ---------- parque
const te=at('e2',.1),CX=4,CD=62;
G(te,'rise',5,66,()=>{B(-12.4,21.4,.0,.06,35,99.9,M.grass,{sh:false});B(21.4,X1,.0,.06,33,99.9,M.grass,{sh:false});B(X0,-12.4,.0,.055,33,36,M.grass,{sh:false})});
const path=(x0,x1,d0,d1)=>B(x0,x1,.05,.085,d0,d1,M.pave,{sh:false});
G(te+.2,'rise',5,60,()=>{path(-12.4,-9.8,35,97);path(18.3,20.6,35,97);path(3.5,6.5,33,45);path(-9.8,18.3,45,47.2);path(-9.8,18.3,77,79.2);path(3.5,6.5,79,84)});
const tl=at('e3',.02),el=(rx,rd,y,h,mat,x=CX,d=CD)=>{const g=new T.CylinderGeometry(1,1,h,56);g.scale(rx,1,rd);if(mat.map)uv(g,mat.map.userData.m,x,0,-d);const m=new T.Mesh(g,mat);m.position.set(X(x),y,Z(d));m.castShadow=false;add(m,false)};
G(tl,'pop',CX,CD,()=>{el(12.6,13.2,.07,.1,C('#d9c7a4'));el(11.6,12.2,.1,.12,C('#1d86ab'))});
const lake=G(tl+.15,'pop',CX,CD,()=>{el(11.6,12.2,.12,.14,M.water)});
G(tl+.35,'drop',CX,CD,()=>{B(CX-.9,CX+.9,.5,.62,CD-14,CD-3,M.deck);for(let i=0;i<6;i++)for(const s of[-.85,.85])B(CX+s-.05,CX+s+.05,0,1.5,CD-14+i*2.15,CD-13.9+i*2.15,wood);for(const s of[-.85,.85])B(CX+s-.05,CX+s+.05,1.4,1.5,CD-14,CD-3,wood);cyl(CX,.45,.62,CD-1,2.6,M.deck,2.6,8);const r=new T.Mesh(new T.ConeGeometry(3.2,1.5,8),C('#b9512c',{flatShading:true}));r.position.set(X(CX),4,Z(CD-1));add(r);for(let i=0;i<8;i++){const a=i*Math.PI/4+.39;cyl(CX+Math.cos(a)*2.3,.6,3.3,CD-1+Math.sin(a)*2.3,.08,white,.08,6)}});
// parquinho
const tpl=at('e3',.35);G(tpl,'pop',-4,40.5,()=>{el(5.2,4,.07,.08,C('#f0a35a'),-4,40);B(-6.5,-5,1.5,1.65,39,40.5,gold);for(const[x,d]of[[-6.4,39.1],[-5.1,39.1],[-6.4,40.4],[-5.1,40.4]])cyl(x,0,3,d,.07,teal,.07,8);const r=new T.Mesh(new T.ConeGeometry(1.3,.9,4),rust);r.position.set(X(-5.75),3.4,Z(39.75));r.rotation.y=.785;add(r);const s=B(-5,-2.4,.85,.95,39.3,40.2,C('#e8453c'));s.rotation.z=-.5;s.position.y=.85;for(const x of[-2.5,1]){const a=cyl(x,0,2.6,41.5,.07,C('#3a6fb0'),.07,8)}B(-2.6,1.1,2.5,2.62,41.44,41.56,C('#3a6fb0'));for(const x of[-1.7,0]){B(x-.25,x+.25,.6,.66,41.3,41.7,black);B(x-.24,x-.2,.6,2.5,41.48,41.52,steel);B(x+.2,x+.24,.6,2.5,41.48,41.52,steel)}});
// piscina
const tpo=at('e3',.62);G(tpo,'rise',13,40,()=>{B(7.6,18,.05,.16,36,44.4,M.deck,{sh:false});B(8.6,17,.1,.3,37,42,wht);B(8.9,16.7,.3,.315,37.3,41.7,M.water,{sh:false});for(let i=0;i<5;i++){const x=8.6+i*1.9;B(x,x+.7,.35,.45,42.5,43.9,wht);if(i%2==0){cyl(x+1.1,.1,2.2,43.2,.035,white);const u=new T.Mesh(new T.ConeGeometry(1,.45,10),C(['#f2603c','#f2b21b','#2f7f86'][i/2],{flatShading:true}));u.position.set(X(x+1.1),2.3,Z(43.2));add(u)}}});
const TS=[[-8,50],[-8.3,56],[-8.5,68],[-7,74.5],[17,50],[17.2,57],[17,66],[16.5,74],[-3,48.8],[10,48.9],[13,76],[-4,76],[2,35.5],[8,35.3],[-11.3,35],[21.5,35],[-8,82],[-9,90],[17,83],[18,92],[14,96],[-6,96],[32,65],[25,65],[28,97],[-10.9,98.5],[24,35.2],[31,35.5]];
for(let s=0;s<4;s++)G(te+.35+s*.1,'pop',5,40+s*15,()=>TS.forEach(([x,d],i)=>{if(i%4==s)tree(x,d,1.05+(i%3)*.25,['#5fa23a','#549634','#6bae42'][i%3])}));
// ---------- casa dele x -2..12 d 84..94
const tg=at('g1',.05);
G(tg,'drop',5,89,()=>{B(-3,13,.05,.35,82.5,95,M.conc);B(-2,12,.35,3.5,85,94,wht);B(-2,12,3.5,3.7,83.2,94.2,dark);win('d',85,-1.2,.5,5,2.6,-1);win('d',85,6.4,.5,4.8,2.6,-1);B(4.3,5.9,.4,2.9,84.9,85.02,C('#c9502a'));win('x',-2,87,1.2,2.5,1.4,-1);win('x',12,87,1.2,2.5,1.4,1)});
G(tg+.3,'drop',5,89,()=>{B(0,12,3.7,6.7,86.5,94,teal);win('d',86.5,.8,3.9,4.6,2.4,-1);win('d',86.5,6.6,3.9,4.6,2.4,-1);win('x',12,88,4.6,2.5,1.4,1);win('x',0,88,4.6,2.5,1.4,-1)},3.7);
G(tg+.6,'pop',5,84,()=>rail(-1.9,11.9,83.3,86.4,3.7,'flr'),3.7);tileRoof(tg+.65,0,12,86.5,94,6.7,1.8,teal,6);
G(tg+.9,'pop',5,83,()=>{chair(2,84.6,Math.PI,'#f2b21b',3.7);chair(3.4,84.6,Math.PI,'#f2b21b',3.7);plant(9,84.3,3.7,1.3);for(let i=0;i<9;i++)sph(-2.6+i*.75+(i>4?6.2:0),.5,82.1,.42,C(['#4f9a3d','#e8453c','#62ad45','#f2b21b'][i%4]))});
// gente
const trey=person(5,2.2,{helmet:1,shirt:'#e9eef2',pants:'#33547e',s:1.15});
const WK=[];const SH=['#e8453c','#f2b21b','#3aa6d0','#57b894','#7a5bb0','#ffffff'],SK=['#d99a6c','#8d5a3a','#e6b18c','#c98a5e'];for(let i=0;i<26;i++){const late=i>=8,p=pp(late?at('e3',.2)+i*.04:tb+.8+i*.05,0,0,{shirt:SH[i%6],skin:SK[i%4],hair:['#3a2417','#1c1310','#6b3a1d'][i%3],long:i%2,s:i%5==4?.72:1,r:0});WK.push({p,late,i})}
const fam=[pp(tpo+.5,11,39,{shirt:'#f2b21b',skin:'#8d5a3a',hair:'#1c1310',s:.75},-.4),pp(tpo+.6,14.5,40,{shirt:'#e8453c',skin:'#e6b18c',hair:'#6b3a1d',s:.75},-.4)];
// agua da chuva: telhados -> lago
const drops=[];{const src=[[-14,7,45],[-14,7,62],[-14,7,80],[24,15.5,50],[24,15.5,80]];src.forEach(([x,y,d],k)=>{const c=new T.QuadraticBezierCurve3(new T.Vector3(X(x),y,Z(d)),new T.Vector3(X((x+CX)/2),y+5,Z((d+CD)/2)),new T.Vector3(X(CX+(x<0?-7:7)),.3,Z(CD+(d-CD)*.3)));for(let i=0;i<9;i++){const m=new T.Mesh(new T.SphereGeometry(.42,12,8),C('#2f9bff',{emissive:'#1673d6',emissiveIntensity:.6}));S.add(m);drops.push({m,c,o:i/9})}})}
rain.scale.set(4.2,3.2,3.6);rain.position.z=-5;
lamps([[5,3,80],[4,2.5,60],[5,5.5,84],[12,2,40],[-10.5,2.5,55],[19,2.5,70]]);for(const l of PL){l.distance=26}
const PREVIEW=[0,at('a1',1)+.12,at('h1',.3)];
const K=[[0,-22,62,-52,5,0,46,42],[at('a1',1)+.11,-12,70,-50,5,0,47,42],[at('a1',1)+.12,2,96,-50,5,0,41,42],[at('a2',1),5,98,-50,5,0,41,42],[at('a3',.95),11,99,-50,5,0,41,42],
[at('b1',.3),-38,13,-15,-6,1.5,5,42],[at('b1',.95),-31,11,-13,4,1.5,5.5,42],[at('b2',.4),-16,38,-9,0,0,23,42],[at('b2',.95),12,33,-8,8,0,24.5,42],[at('b3',.5),5.5,7,16,5,3,34,42],[at('b3',1),5.5,7.5,18,5,2.6,35,42],
[at('c1',.5),10,20,30,-14,2,60,42],[at('c1',1),8,18,42,-15,2,66,42],[at('c2',.5),-33,27,50,-20,1,61,42],[at('c2',1),-33,25,56,-20,1,67,42],
[at('d1',.4),-14,24,32,26,6,58,42],[at('d1',1),-10,24,40,26,6.5,62,42],[at('d2',.5),-1,17,42,24,7,58,42],[at('d2',1),2,15,48,24,7,60,42],
[at('e1',.5),6,52,8,5,0,60,42],[at('e2',.8),5,46,18,5,0,62,42],[at('e3',.3),-3,20,30,4,0,58,42],[at('e3',.55),-10,14,23,-3.6,0,40.5,42],[at('e3',.98),25,14,28,13,0,40.5,42],
[at('f1',.3),-26,40,24,5,0,60,42],[at('f1',.95),-14,38,22,5,0,62,42],[at('g1',.35),14,17,108,5,0,66,42],[at('g1',1)+.15,7,14.5,106,5,0,64,42],[at('g1',1)+.151,-7,8.5,60,5,4,87,42],[at('g2',1)+.25,-3,7.5,64,5,4,87,42],
[at('h1',.2),-26,62,-48,5,0,42,42],[at('h1',1),-8,76,-55,5,0,42,42],[at('h2',1),-2,77,-55,5,0,42,42],[at('h3',.95),6,75,-53,5,0,42,42],[V.dur,8,74,-52,5,0,42,42]];
const a5=at('h1',1)+.15,LB=[['a',at('a3',.02),at('b1',0),'SHOPS',5,1,8,'#d9a014'],['a',at('a3',.19),at('b1',0),'PARKING',5,1,24,'#e8574a'],['a',at('a3',.35),at('b1',0),'HOUSES',-17,1,66,'#9b6fd6'],['a',at('a3',.5),at('b1',0),'APARTMENTS',27,1,58,'#3f9be0'],['a',at('a3',.78),at('b1',0),'???',4,1,80,'#4fae43'],
['a',at('b2',.7),at('b2',1)+.15,'SOLAR ROOFS',2,3.5,30,'#d9a014'],['a',at('c2',.3),at('c2',1)+.15,'BACKYARDS',-22.5,2,61,'#4f9a3d'],['a',at('d2',.55),at('d2',1)+.15,'BALCONIES',21.5,10,56,'#2f7f86'],
['a',at('e3',.08),at('e3',.34),'LAKE',CX+3,2,CD+4,'#2f86e0'],['a',at('e3',.38),at('e3',.62),'PLAYGROUND',-4,4.4,40.5,'#c9502a'],['a',at('e3',.68),at('e3',1)+.15,'POOL',13,2.8,40,'#2f86e0'],['a',at('f1',.35),at('f1',1)+.1,'RAINWATER',CX,3,CD,'#2f86e0'],['a',at('g2',.0),at('g2',1)+.3,'HIS HOUSE',5,9.6,88,'#c9502a'],
['a',at('h1',.05),a5,'10 HOUSES',-17,8,66,'#9b6fd6'],['a',at('h1',.28),a5,'40 APARTMENTS',27,17,70,'#3f9be0'],['a',at('h1',.52),a5,'6 SHOPS',5,5,8,'#d9a014'],['a',at('h1',.72),a5,'0 CARS INSIDE',5,2,50,'#4fae43'],
['a',at('h3',.06),V.dur,'TOWNHOUSE',-17,8,66,'#9b6fd6'],['a',at('h3',.36),V.dur,'APARTMENT',27,17,46,'#3f9be0'],['a',at('h3',.7),V.dur,'HIS HOUSE',5,9,88,'#c9502a']];
const BIG=[[at('a2',.05),at('a2',1)+.1,'60 x 100 m'],[at('b1',.3),at('b1',1)+.1,'6 SHOPS'],[at('b2',.35),at('b2',.68),'40 SPOTS'],[at('b3',.5),at('b3',1)+.15,'0 CARS'],[at('c1',.3),at('c1',1),'10 HOUSES'],[at('d1',.55),at('d1',1),'5 FLOORS'],[at('d2',.15),at('d2',.55),'40 APARTMENTS'],[at('e2',.6),at('e2',1)+.1,'A PARK']];
const SOUNDS=[['whoosh',at('a1',1)+.2],['whoosh',at('b1',.1)],['whoosh',at('c1',.1)],['whoosh',at('d1',.1)],['whoosh',at('e1',.1)],['splash',tl+.3],['splash',tpo+.6],['rain',at('f1',.02)],['whoosh',at('g1',.1)],['shine',at('g2',.1)],['whoosh',at('h1',.05)]];
const evening=t=>mix(0,.66,ss((t-at('h2',0))/2));
function update(t){
 for(const m of cars){const k=(t-m.userData.t)/.35;m.visible=k>0;m.scale.setScalar(Math.max(.001,back(k)))}
 lit.emissiveIntensity=.95*ss((evening(t)-.3)/.5);
 rainFx(t,at('f1',.02),at('f1',.92));{const on=ss((t-at('f1',.18))/.3)*(1-ss((t-at('f1',1))/.3));for(const q of drops){const u=(q.o+t*.45)%1;q.m.visible=on>.02;q.m.position.copy(q.c.getPointAt(u));q.m.scale.setScalar(Math.max(.01,on*Math.min(1,u*6,(1-u)*6)))}}
 for(const{p,late,i}of WK){const sp=.9+(i%3)*.25,L=late?(i%3==0?[[-11,38],[-11,95]]:i%3==1?[[19.4,38],[19.4,95]]:[[-9,46.1],[18,46.1]]):[[X0+2+i,(i%2)?2.6:.6],[X1-2,(i%2)?2.6:.6]];const len=Math.hypot(L[1][0]-L[0][0],L[1][1]-L[0][1]);let u=((t*sp*1.3+i*9.7)/len)%2,b=u>1;if(b)u=2-u;const x=mix(L[0][0],L[1][0],u),d=mix(L[0][1],L[1][1],u),ry=Math.atan2((L[1][0]-L[0][0])*(b?-1:1),-(L[1][1]-L[0][1])*(b?-1:1));P0(p,x,d,ry,.06);pose(p,t*.75+i,'walk')}
 fam.forEach((p,i)=>{p.g.position.y=-.45+Math.abs(Math.sin(t*3+i))*.2;pose(p,t+i,'up');p.g.rotation.y=i?-.5:.6});
 if(t<at('b1',0)){P0(trey,5,1,0);pose(trey,t,'wave')}else if(t<at('b3',0)){P0(trey,-.6,1,.2);pose(trey,t,'wave')}else if(t<at('e1',0)){P0(trey,8,33,0);pose(trey,t,'point')}else if(t<at('g1',0)){P0(trey,CX-.1,49,.1,.62);pose(trey,t,'up')}else{P0(trey,5,84.2,0,3.7);pose(trey,t,'up')}
}
