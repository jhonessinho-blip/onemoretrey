import * as T from 'three';
const V=await (await fetch('voz.json')).json(), SEG=Object.fromEntries(V.segs.map(s=>[s[0],s]));
await document.fonts.load('900 40px Mont');await document.fonts.load('800 40px Mont');
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||1080),H=W*16/9;
const at=(id,f=0)=>SEG[id][1]+(SEG[id][2]-SEG[id][1])*f;
window.DUR=V.dur;window.SEG=SEG;
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H);
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.0;
const S=new T.Scene();S.background=new T.Color('#9fd3f2');S.fog=new T.Fog('#b9dff2',70,170);
const cam=new T.PerspectiveCamera(42,9/16,.3,260);
const hemi=new T.HemisphereLight('#dcefff','#8a9a66',1.5);S.add(hemi);
const sun=new T.DirectionalLight('#fff0d6',3.6);sun.castShadow=true;sun.shadow.mapSize.set(4096,4096);
Object.assign(sun.shadow.camera,{left:-24,right:24,top:26,bottom:-26,near:1,far:110});sun.shadow.bias=-.0004;sun.shadow.normalBias=.03;S.add(sun,sun.target);
const fill=new T.DirectionalLight('#dfe9ff',1.15);fill.position.set(14,18,-30);S.add(fill);
const sky=new T.Mesh(new T.SphereGeometry(200,24,16),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:{a:{value:new T.Color()},b:{value:new T.Color()}},vertexShader:'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 p;uniform vec3 a,b;void main(){gl_FragColor=vec4(mix(a,b,smoothstep(-.02,.42,p.y)),1.);\n#include <colorspace_fragment>\n}'}));S.add(sky);
// ---------- util
let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,t)=>a+(b-a)*t,ss=t=>{t=cl(t);return t*t*(3-2*t)};
const back=t=>{t=cl(t);const c=1.9;return 1+(c+1)*(t-1)**3+c*(t-1)**2},outC=t=>1-(1-cl(t))**3;
const bounce=t=>{t=cl(t);const n=7.5625,d=2.75;if(t<1/d)return n*t*t;if(t<2/d)return n*(t-=1.5/d)*t+.75;if(t<2.5/d)return n*(t-=2.25/d)*t+.9375;return n*(t-=2.625/d)*t+.984};
// lote: x 0..10 , y alt, d 0..25 (rua em d=0)
const X=x=>x-5,Z=d=>-d;
function tex(size,m,fn){const c=document.createElement('canvas');c.width=c.height=size;fn(c.getContext('2d'),size);const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;t.userData={m};return t}
const noise=(g,s,n,cols,a,b)=>{for(let i=0;i<n;i++){g.fillStyle=cols[rnd()*cols.length|0];const r=a+rnd()*(b-a),x=rnd()*s,y=rnd()*s;for(const ox of[0,-s,s])for(const oy of[0,-s,s]){if(x+ox+r<0||x+ox-r>s||y+oy+r<0||y+oy-r>s)continue;g.beginPath();g.arc(x+ox,y+oy,r,0,7);g.fill()}}};
const TX={
 grass:tex(1024,7,(g,s)=>{g.fillStyle='#69a83c';g.fillRect(0,0,s,s);noise(g,s,90,['#74b54330','#5f9d3630'],40,110);for(let i=0;i<15000;i++){g.strokeStyle=['#5b9834','#78ba48','#67a63b','#86c455'][rnd()*4|0];g.lineWidth=2;const x=rnd()*s,y=rnd()*s;g.beginPath();g.moveTo(x,y);g.lineTo(x+rnd()*6-3,y-5-rnd()*7);g.stroke()}}),
 dirt:tex(512,6,(g,s)=>{g.fillStyle='#c99a57';g.fillRect(0,0,s,s);noise(g,s,160,['#b9894a50','#d8ad6a50','#c2934f50'],15,60);noise(g,s,900,['#a97a40','#dcb577','#b58548'],1,3)}),
 brick:tex(512,1.2,(g,s)=>{g.fillStyle='#cfc3b2';g.fillRect(0,0,s,s);const r=8,h=s/r;for(let y=0;y<r;y++)for(let x=-1;x<4;x++){g.fillStyle=['#d2703c','#c96636','#da7b45','#c05e31'][rnd()*4|0];g.fillRect(x*s/4+(y%2)*s/8+5,y*h+5,s/4-10,h-10);g.fillStyle='#00000018';for(let k=1;k<4;k++)g.fillRect(x*s/4+(y%2)*s/8+5,y*h+5+k*(h-10)/4,s/4-10,3)}}),
 wood:tex(512,1.6,(g,s)=>{for(let i=0;i<8;i++){g.fillStyle=['#a8703f','#b57c49','#9f6838','#ad7543'][i%4];g.fillRect(0,i*s/8,s,s/8);for(let k=0;k<7;k++){g.fillStyle='#6b3f1c28';g.fillRect(rnd()*s,i*s/8+rnd()*s/8,80+rnd()*200,2)}g.fillStyle='#4b2a12';g.fillRect(0,i*s/8,s,3);g.fillRect((i*197)%s,i*s/8,3,s/8)}}),
 deck:tex(512,1.5,(g,s)=>{for(let i=0;i<10;i++){g.fillStyle=['#8f5a33','#9b643a','#86532e'][i%3];g.fillRect(0,i*s/10,s,s/10);g.fillStyle='#3d2210';g.fillRect(0,i*s/10,s,5)}}),
 tile:tex(512,1.6,(g,s)=>{g.fillStyle='#b9b5ac';g.fillRect(0,0,s,s);for(let i=0;i<2;i++)for(let j=0;j<2;j++){g.fillStyle=['#e9e6df','#e3dfd7','#ece9e3'][(i+j)%3];g.fillRect(i*s/2+3,j*s/2+3,s/2-6,s/2-6)}}),
 wet:tex(256,.8,(g,s)=>{g.fillStyle='#9fb4b8';g.fillRect(0,0,s,s);for(let i=0;i<4;i++)for(let j=0;j<4;j++){g.fillStyle=['#cfe0e2','#c5d8db','#d8e6e7'][(i*3+j)%3];g.fillRect(i*64+2,j*64+2,60,60)}}),
 roof:tex(512,1.6,(g,s)=>{const n=8;for(let y=0;y<n;y++)for(let x=0;x<n;x++){const c=[[196,88,50],[184,78,43],[206,98,58],[190,84,52]][rnd()*4|0];for(let k=0;k<64;k+=4){const f=.55+.5*Math.sin((k+2)/64*Math.PI);g.fillStyle=`rgb(${c.map(v=>v*f|0)})`;g.fillRect(x*64+k,y*64,4,64)}g.fillStyle='#5a1f0c90';g.fillRect(x*64,y*64,64,7)}}),
 roof2:tex(512,2,(g,s)=>{const n=8;for(let y=0;y<n;y++)for(let x=0;x<n;x++){const c=[[130,52,38],[118,46,34],[142,60,44]][rnd()*3|0];for(let k=0;k<64;k+=8){const f=.6+.45*Math.sin((k+4)/64*Math.PI);g.fillStyle=`rgb(${c.map(v=>v*f|0)})`;g.fillRect(x*64+k,y*64,8,64)}g.fillStyle='#3a120890';g.fillRect(x*64,y*64,64,6)}}),
 conc:tex(512,4,(g,s)=>{g.fillStyle='#b9b6af';g.fillRect(0,0,s,s);noise(g,s,200,['#aaa79f40','#c8c5be40'],15,60);noise(g,s,900,['#9f9c95','#cbc8c1'],1,2)}),
 asph:tex(512,5,(g,s)=>{g.fillStyle='#4a4c50';g.fillRect(0,0,s,s);noise(g,s,4000,['#3f4145','#57595d','#505256'],1,2.5)}),
 pave:tex(512,2,(g,s)=>{g.fillStyle='#8d8a82';g.fillRect(0,0,s,s);for(let i=0;i<4;i++)for(let j=0;j<8;j++){g.fillStyle=['#b5b1a7','#aca89e','#bdb9b0'][rnd()*3|0];g.fillRect(i*128+(j%2)*64+3,j*64+3,122,58);g.fillRect(i*128+(j%2)*64-512+3,j*64+3,122,58)}}),
 water:tex(512,3,(g,s)=>{g.fillStyle='#39b3d6';g.fillRect(0,0,s,s);g.lineWidth=5;for(let i=0;i<50;i++){g.strokeStyle=['#7fdcf060','#a8ecf850','#2a9fc460'][i%3];g.beginPath();const x=rnd()*s,y=rnd()*s;g.ellipse(x,y,20+rnd()*45,14+rnd()*30,rnd()*3,0,7);g.stroke()}}),
 solar:tex(256,1,(g,s)=>{g.fillStyle='#dfe5ea';g.fillRect(0,0,s,s);for(let i=0;i<4;i++)for(let j=0;j<6;j++){g.fillStyle=(i+j)%2?'#173f86':'#1b4893';g.fillRect(8+i*60+1,8+j*40+1,57,37)}}),
};
const std=(o)=>new T.MeshStandardMaterial({roughness:.85,...o});
const C=(c,o={})=>{const k=c+JSON.stringify(o);return C.m[k]??=std({color:c,...o})};C.m={};
const M={};for(const k in TX)M[k]=std({map:TX[k]});M.water.roughness=.12;M.water.emissive=new T.Color('#0d6f8f');M.water.emissiveIntensity=.35;M.solar.roughness=.3;
const glass=new T.MeshStandardMaterial({color:'#a9d4e6',transparent:true,opacity:.34,roughness:.08,metalness:.1,depthWrite:false});
const black=C('#22252a'),white=C('#f4f1ea'),steel=C('#b8bec4',{metalness:.3,roughness:.4});
// material de parede que sobe em fiadas e depois recebe pintura
function wallMat(paint,cap='#4a4d52'){const u={bH:{value:0},pH:{value:-9},pc:{value:new T.Color(paint)},cc:{value:new T.Color(cap)},tH:{value:99}};
 const m=std({map:TX.brick,side:T.DoubleSide});
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,u);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying float vy;').replace('#include <begin_vertex>','#include <begin_vertex>\nvy=(modelMatrix*vec4(position,1.)).y;');
 s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vy;uniform float bH,pH,tH;uniform vec3 pc,cc;').replace('#include <map_fragment>','if(vy>bH)discard;\n#include <map_fragment>\nif(vy<pH)diffuseColor.rgb=pc;if(!gl_FrontFacing||vy>tH-.004)diffuseColor.rgb=cc;')};
 const dm=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,side:T.DoubleSide});dm.onBeforeCompile=s=>{s.uniforms.bH=u.bH;s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying float vy;').replace('#include <begin_vertex>','#include <begin_vertex>\nvy=(modelMatrix*vec4(position,1.)).y;');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vy;uniform float bH;').replace('void main() {','void main() {\nif(vy>bH)discard;')};
 m.userData={u,dm};return m}
const W1=wallMat('#f1ece2'),W2=wallMat('#f1ece2'),W2b=wallMat('#b5623d');
W1.userData.u.tH.value=3.0;W2.userData.u.tH.value=W2b.userData.u.tH.value=5.9;let cur=S;
function add(m,sh=true){m.castShadow=sh;m.receiveShadow=true;cur.add(m);return m}
function uv(g,m,x0=0,y0=0,z0=0,rot){const p=g.attributes.position,n=g.attributes.normal,u=g.attributes.uv;for(let i=0;i<p.count;i++){const x=p.getX(i)+x0,y=p.getY(i)+y0,z=p.getZ(i)+z0,a=Math.abs(n.getX(i)),b=Math.abs(n.getY(i)),c=Math.abs(n.getZ(i));let U,Vv;if(b>a&&b>c){U=x;Vv=-z}else if(a>c){U=z;Vv=y}else{U=x;Vv=y}if(rot)[U,Vv]=[Vv,U];u.setXY(i,U/m,Vv/m)}}
function B(x0,x1,y0,y1,d0,d1,mat,o={}){const g=new T.BoxGeometry(x1-x0,y1-y0,d1-d0),cx=X((x0+x1)/2),cy=(y0+y1)/2,cz=Z((d0+d1)/2);if(mat.map)uv(g,mat.map.userData.m,cx,cy,cz,o.rot);const m=new T.Mesh(g,mat);m.position.set(cx,cy,cz);if(mat.userData.dm)m.customDepthMaterial=mat.userData.dm;return add(m,o.sh!==false&&!mat.transparent)}
function cyl(x,y0,y1,d,r,mat,r2=r,n=16){const m=new T.Mesh(new T.CylinderGeometry(r2,r,y1-y0,n),mat);m.position.set(X(x),(y0+y1)/2,Z(d));return add(m)}
function sph(x,y,d,r,mat,sx=1,sy=1,sz=1,n=18){const m=new T.Mesh(new T.SphereGeometry(r,n,n*.7|0),mat);m.scale.set(sx,sy,sz);m.position.set(X(x),y,Z(d));return add(m)}
// grupos animados
const AN=[];
function G(t,style,x,d,fn,y=0,dur){const g=new T.Group(),h=new T.Group();g.position.set(X(x),y,Z(d));h.position.set(-X(x),-y,-Z(d));g.add(h);cur.add(g);const o=cur;cur=h;fn();cur=o;AN.push({g,t,style,y,dur:dur||({pop:.38,drop:.55,rise:.5,slide:.6}[style]||.4)});return g}
function animG(t){for(const a of AN){const k=(t-a.t)/a.dur,g=a.g;g.visible=k>0&&!(a.out&&t>a.out+.3);if(!g.visible)continue;let s=1;if(a.out&&t>a.out)s=Math.max(.001,1-ss((t-a.out)/.3));
 if(a.style=='pop')g.scale.setScalar(Math.max(.001,back(k))*s);else if(a.style=='rise')g.scale.set(1,Math.max(.001,back(k)),1);else if(a.style=='drop'){g.position.y=a.y+5*(1-bounce(k));g.scale.setScalar(Math.max(.001,outC(k*3))*s)}else if(a.style=='slide'){g.position.y=a.y+9*(1-outC(k));g.scale.setScalar(s)}else g.scale.setScalar(s)}}
// ---------- mundo
{const m=new T.Mesh(new T.PlaneGeometry(260,260),M.grass.clone());m.material.map=TX.grass;m.rotation.x=-Math.PI/2;const u=m.geometry.attributes.uv;for(let i=0;i<4;i++)u.setXY(i,u.getX(i)*260/7,u.getY(i)*260/7);m.position.y=-.06;m.receiveShadow=true;S.add(m)}
B(-90,100,-.2,0,-2.2,-.1,M.pave,{sh:false});B(-90,100,-.2,-.05,-10.2,-2.2,M.asph,{sh:false});B(-90,100,-.2,0,-12.4,-10.2,M.pave,{sh:false});
for(let i=-14;i<18;i++)B(i*4,i*4+2,-.05,-.035,-6.3,-6.1,white,{sh:false});
function tree(x,d,s=1,c='#5fa23a'){cyl(x,0,1.9*s,d,.17*s,C('#6d4426'),.12*s,8);for(const[a,b,e,r]of[[0,2.6,0,1.05],[.65,2.2,.3,.75],[-.6,2.3,-.25,.8],[.1,3.2,-.15,.75],[-.1,2.2,.65,.7]]){const g=new T.IcosahedronGeometry(r*s,2),p=g.attributes.position;const m=new T.Mesh(g,C(c,{flatShading:true}));m.position.set(X(x+a*s),b*s,Z(d+e*s));m.rotation.set(rnd()*3,rnd()*3,0);add(m)}}
function gable(x0,x1,d0,d1,y,h,mat,wm,ov=.5){const sl=Math.atan2(h,(d1-d0)/2),L=Math.hypot(h,(d1-d0)/2)+ov;for(const s of[0,1]){const g=new T.BoxGeometry(x1-x0+ov*2,.14,L);uv(g,mat.map.userData.m);const m=new T.Mesh(g,mat),dm=(d0+d1)/2,r=(L/2);m.position.set(X((x0+x1)/2),y+h-Math.sin(sl)*r+.1,Z(dm+(s?1:-1)*Math.cos(sl)*r));m.rotation.x=s?-sl:sl;add(m)}
 for(const x of[x0,x1-.15]){const sh=new T.Shape([new T.Vector2(-d1,0),new T.Vector2(-d0,0),new T.Vector2(-(d0+d1)/2,h)]),g=new T.ExtrudeGeometry(sh,{depth:.15,bevelEnabled:false});const m=new T.Mesh(g,wm);m.rotation.y=-Math.PI/2;m.position.set(X(x+.15),y,0);add(m)}}
function viz(x,d,w,l,fl,col,flip){const h=fl*2.8;const a=d,b=d+l;B(x,x+w,0,h,a,b,C(col));B(x-.05,x+w+.05,0,.5,a-.05,b+.05,C('#8e867a'));gable(x,x+w,a,b,h,1.7,M.roof2,C(col));
 const fd=flip?b:a,o=flip?1:-1;const win=(wx,wy)=>{B(wx-.1,wx+1.3,wy-.1,wy+1.2,Math.min(fd,fd+o*.07),Math.max(fd,fd+o*.07),white);B(wx,wx+.57,wy,wy+1.1,Math.min(fd,fd+o*.1),Math.max(fd,fd+o*.1),C('#31485c',{roughness:.2}));B(wx+.63,wx+1.2,wy,wy+1.1,Math.min(fd,fd+o*.1),Math.max(fd,fd+o*.1),C('#31485c',{roughness:.2}))};
 win(x+.8,1);if(fl>1){win(x+.8,3.8);win(x+w-2.2,3.8)}B(x+w/2-.45,x+w/2+.45,0,2.1,Math.min(fd,fd+o*.08),Math.max(fd,fd+o*.08),C('#7b4526'));B(x+w-2.5,x+w-.3,0,2.2,Math.min(fd,fd+o*.06),Math.max(fd,fd+o*.06),C('#c9cdd0'));
 for(let k=0;k<3;k++)for(const sx of[x,x+w]){const s=sx==x?-1:1;B(Math.min(sx,sx+s*.08),Math.max(sx,sx+s*.08),1,2.1,a+1.5+k*3,a+2.7+k*3,C('#31485c',{roughness:.2}))}
 cyl(x+w*.3,h+.9,h+1.9,d+l*.3,.5,C('#2b78c4'),.6)}
viz(-11,5.5,8.5,10,1,'#e8dcc4');viz(12.6,4.5,8.6,11,1,'#dfe6ea');viz(-22,6,9,10,2,'#e7c9a9');viz(24,5,9,10,2,'#f0ebdf');
viz(-9,36,9,9,2,'#f2efe7',0);viz(2,37,8.5,9,1,'#e6d3b5');viz(13,36,9,9,2,'#dfe8e0');viz(-21,37,9,9,1,'#eadfd0');viz(25,37,9,9,1,'#e8dcc4');
for(const[x,d,s]of[[-3.6,31,1.3],[11,32,1.5],[-12,30,1.2],[22,31,1.4],[-13,3,1.1],[22.8,3.2,1.2],[-25,31,1.4],[32,32,1.3],[-2,-13.6,1.2],[9,-14,1.3],[19,-13.5,1.1],[-14,-14,1.4],[14.5,23,1.2],[-5.5,22,1.3],[17.8,26,1.1],[-10,24,1]])tree(x,d,s,['#5fa23a','#549634','#6bae42'][rnd()*3|0]);
// ---------- lote
const dirt=B(0,10,-.05,.03,0,25,M.dirt,{sh:false});
const ln=C('#ffffff',{emissive:'#ffffff',emissiveIntensity:.25});const edges=[];
for(const[a,b,c,d,ax]of[[0,10,0,.12,'x'],[9.88,10,0,25,'z'],[0,10,24.88,25,'x'],[0,.12,0,25,'z']])edges.push([B(a,b,0,.1,c,d,ln,{sh:false}),ax]);
// pessoa
function person(x,d,o={},y=0){const g=new T.Group();g.position.set(X(x),y,Z(d));cur.add(g);const old=cur;const k=o.s||1;g.scale.setScalar(k);g.rotation.y=o.r||0;cur=g;const sk=C(o.skin||'#d99a6c'),sh=C(o.shirt||'#ffffff'),pt=C(o.pants||'#2f4a78');const P={g};
 const cap=(x,y,z,r,l,m,p=g)=>{const e=new T.Mesh(new T.CapsuleGeometry(r,l,5,12),m);e.position.set(x,y,z);e.castShadow=true;p.add(e);return e};
 const piv=(x,y)=>{const q=new T.Group();q.position.set(x,y,0);g.add(q);return q};
 P.ll=piv(-.11,.78);P.rl=piv(.11,.78);for(const l of[P.ll,P.rl]){cap(0,-.3,0,.095,.42,pt,l);const f=new T.Mesh(new T.BoxGeometry(.17,.1,.28),C(o.shoe||'#3a2a20'));f.position.set(0,-.73,.05);f.castShadow=true;l.add(f)}
 cap(0,1.08,0,.21,.34,sh);P.la=piv(-.28,1.32);P.ra=piv(.28,1.32);for(const a of[P.la,P.ra]){cap(0,-.1,0,.075,.14,sh,a);cap(0,-.34,0,.06,.24,sk,a);const h=new T.Mesh(new T.SphereGeometry(.085,10,8),sk);h.position.y=-.54;h.castShadow=true;a.add(h)}
 const hd=new T.Group();hd.position.y=1.72;g.add(hd);P.h=hd;const s=(r,x,y,z,m,a=1,b=1,c=1)=>{const e=new T.Mesh(new T.SphereGeometry(r,18,14),m);e.position.set(x,y,z);e.scale.set(a,b,c);e.castShadow=true;hd.add(e);return e};
 s(.25,0,0,0,sk,1,1.02,.95);s(.038,-.09,.02,.225,black,1,1.3,.5);s(.038,.09,.02,.225,black,1,1.3,.5);s(.03,0,-.03,.245,sk);s(.07,0,-.11,.2,C('#8c3b2c'),1,.3,.4);
 if(o.helmet){const y=C('#ffb100',{roughness:.4});const e=new T.Mesh(new T.SphereGeometry(.3,22,12,0,7,0,1.62),y);e.position.y=.1;e.castShadow=true;hd.add(e);const r=new T.Mesh(new T.CylinderGeometry(.36,.36,.03,24),y);r.position.set(0,.11,.04);hd.add(r);const c=new T.Mesh(new T.BoxGeometry(.07,.06,.5),y);c.position.y=.39;hd.add(c);
  const v=C('#ff6a1f');cap(0,1.08,0,.225,.3,v);for(const yy of[.98,1.16]){const b=new T.Mesh(new T.CylinderGeometry(.232,.232,.05,20),C('#f3f59a',{emissive:'#c8cc50',emissiveIntensity:.3}));b.position.y=yy;g.add(b)}}
 else{s(.262,0,.07,-.035,C(o.hair||'#3a2417'),1,.95,.95);if(o.long)s(.2,0,-.12,-.14,C(o.hair),1.1,1.5,.6)}
 cur=old;return P}
// ---------- fundação
const tb=at('b1',.35),tb2=at('b2');
const DG=[];// valas
const fx=[1.7,5.75,9.8],fd=[5.2,10.5,15.8];
{const t0=tb;let i=0;for(const d of fd)for(const x of fx){const tt=t0+i*.06;G(tt,'rise',x,d,()=>{B(x-.55,x+.55,.03,.05,d-.55,d+.55,C('#7a5128'),{sh:false})}).userData.col=1;G(tb2+i*.05,'drop',x,d,()=>{B(x-.42,x+.42,.03,.24,d-.42,d+.42,M.conc)}).userData.col=1;G(tb2+.45+i*.05,'rise',x,d,()=>{B(x-.11,x+.11,.2,1.2,d-.11,d+.11,M.conc);for(const[a,b]of[[-.07,-.07],[.07,-.07],[-.07,.07],[.07,.07]])cyl(x+a,1.2,1.7,d+b,.014,C('#7c4a30'),.014,5)}).userData.col=1;i++}
 AN.filter(a=>a.g.userData.col).forEach(a=>a.out=at('c1',.35));
 i=0;for(const d of fd)G(t0+.5+i++*.08,'rise',5.75,d,()=>B(1.5,10,.03,.22,d-.15,d+.15,M.conc));for(const x of fx)G(t0+.6+i++*.06,'rise',x,10.5,()=>B(x-.15,x+.15,.03,.22,5,16,M.conc));}
G(at('b2',.68),'slide',5.75,10.5,()=>{B(1.4,10,.1,.28,4.9,16.1,M.conc)});
// escavadeira
const exc=new T.Group();S.add(exc);{const o=cur;cur=exc;const Y=C('#f2b21b',{roughness:.5});const b=(x0,x1,y0,y1,z0,z1,m)=>{const e=new T.Mesh(new T.BoxGeometry(x1-x0,y1-y0,z1-z0),m);e.position.set((x0+x1)/2,(y0+y1)/2,(z0+z1)/2);return add(e)};b(-1,-.55,0,.6,-1.3,1.3,black);b(.55,1,0,.6,-1.3,1.3,black);b(-.9,.9,.6,1.3,-1.3,.8,Y);b(-.9,.05,1.3,2.3,-.4,.8,C('#3a5166',{roughness:.2}));b(-.95,.1,2.3,2.42,-.5,.9,Y);b(-.8,.8,1.3,1.7,-1.3,-.6,black);
 const arm=new T.Group();arm.position.set(.45,1.2,.8);exc.add(arm);cur=arm;const e=b(-.15,.15,-.15,.15,0,2.6,Y);const a2=new T.Group();a2.position.set(0,0,2.6);arm.add(a2);cur=a2;b(-.12,.12,-.12,.12,0,1.8,Y);b(-.35,.35,-.55,.1,1.6,2.2,black);exc.userData={arm,a2};cur=o}
// ---------- piso e paredes
const F=.28,H1=3.0,S2=H1+.2,H2=S2+2.7;// térreo .28-3.0 ; laje 3.0-3.2 ; superior 3.2-5.9
function wx(x0,x1,d,y0,h,ops,m,th=.15){let x=x0;for(const o of ops){if(o[0]>x)B(x,o[0],y0,h,d,d+th,m);if(o[2]>y0)B(o[0],o[1],y0,o[2],d,d+th,m);if(o[3]<h)B(o[0],o[1],o[3],h,d,d+th,m);x=o[1]}if(x<x1)B(x,x1,y0,h,d,d+th,m)}
function wd(d0,d1,x,y0,h,ops,m,th=.15){let x_=d0;for(const o of ops){if(o[0]>x_)B(x,x+th,y0,h,x_,o[0],m);if(o[2]>y0)B(x,x+th,y0,o[2],o[0],o[1],m);if(o[3]<h)B(x,x+th,o[3],h,o[0],o[1],m);x_=o[1]}if(x_<d1)B(x,x+th,y0,h,x_,d1,m)}
function winx(x0,x1,y0,y1,d,n){const f=.06;B(x0,x1,y0,y0+f,d+.02,d+.13,black);B(x0,x1,y1-f,y1,d+.02,d+.13,black);for(let i=0;i<=n;i++){const x=mix(x0+f/2,x1-f/2,i/n);B(x-f/2,x+f/2,y0,y1,d+.02,d+.13,black)}B(x0,x1,y0,y1,d+.06,d+.08,glass)}
function wind(d0,d1,y0,y1,x,n){const f=.06;B(x+.02,x+.13,y0,y0+f,d0,d1,black);B(x+.02,x+.13,y1-f,y1,d0,d1,black);for(let i=0;i<=n;i++){const d=mix(d0+f/2,d1-f/2,i/n);B(x+.02,x+.13,y0,y1,d-f/2,d+f/2,black)}B(x+.06,x+.08,y0,y1,d0,d1,glass)}
const doorM=C('#8a4f2a');
G(at('c1',.02),'rise',5.75,10.5,()=>{B(1.5,10,F,F+.02,5,9.9,M.wood,{sh:false});B(1.5,10,F,F+.02,9.9,16,M.tile,{sh:false})});
// térreo
wx(1.5,10,5,F,H1,[[2.2,5.6,.9,2.5],[7.4,8.5,F,2.45]],W1);wx(1.5,10,15.85,F,H1,[[2.3,4.5,1.35,2.4],[5.8,9.5,F,2.5]],W1);
wd(5.15,15.85,1.5,F,H1,[[6.2,8.6,1,2.4],[12.2,14.4,1.35,2.4]],W1);wd(5.15,15.85,9.85,F,H1,[],W1);
wd(9.8,10.95,5.8,F,H1,[[10.1,10.8,F,2.35]],W1,.1);wx(5.9,9.85,10.95,F,H1,[],W1,.1);wd(9.85,10.95,7.3,F,2.0,[],W1,.08);
const tp=at('c2',.3);
G(tp,'pop',3.9,5,()=>winx(2.2,5.6,.9,2.5,5,4),.9);G(tp+.1,'pop',7.95,5,()=>{B(7.4,8.5,F,2.45,5.04,5.1,doorM);B(8.25,8.32,1.1,1.6,5-.02,5.04,steel)},F);
G(tp+.15,'pop',1.5,7.4,()=>wind(6.2,8.6,1,2.4,1.5,3),1);G(tp+.2,'pop',1.5,13.3,()=>wind(12.2,14.4,1.35,2.4,1.5,3),1);G(tp+.25,'pop',3.4,15.85,()=>winx(2.3,4.5,1.35,2.4,15.85,2),1);G(tp+.3,'pop',7.65,15.85,()=>winx(5.8,9.5,F,2.5,15.85,4),F);
// escada
const stT=at('c2',.05);for(let i=0;i<15;i++)G(stT+i*.05,'drop',9.3-i*.235,10.4,()=>{const x=9.35-i*.235,y=F+(i+1)*(S2-F)/15;B(x-.27,x,y-.07,y,9.92,10.93,C('#b27a46'))});
// móveis térreo
const sofa='#2f7f86',ds=at('d1'),dk=at('d2'),dj=at('d3');
function seat(x0,x1,d0,d1,y,c,side){const m=C(c);B(x0,x1,y,y+.42,d0,d1,m);if(side=='x0')B(x0,x0+.25,y,y+.85,d0,d1,m);if(side=='x1')B(x1-.25,x1,y,y+.85,d0,d1,m);if(side=='d0')B(x0,x1,y,y+.85,d0,d0+.25,m);if(side=='d1')B(x0,x1,y,y+.85,d1-.25,d1,m)}
G(ds,'pop',3.9,7.4,()=>B(2.5,5.3,F,F+.04,6.1,8.7,C('#d9c7a4'),{sh:false}),F);
G(ds+.12,'drop',3.9,9,()=>{seat(2.6,5.2,8.6,9.5,F,sofa,'d1');B(2.6,2.85,F,F+.62,8.6,9.5,C(sofa));B(4.95,5.2,F,F+.62,8.6,9.5,C(sofa));B(3,3.45,F+.42,F+.75,9,9.25,C('#f2b21b'));B(4.4,4.85,F+.42,F+.75,9,9.25,C('#e8663c'))},F);
G(ds+.3,'drop',5.4,7.4,()=>seat(5,5.8,6.9,7.8,F,'#e0a33a','x1'),F);G(ds+.42,'pop',3.9,7.4,()=>{B(3.3,4.5,F+.3,F+.38,7.1,7.8,C('#9a6337'));for(const[a,b]of[[3.4,7.2],[4.4,7.2],[3.4,7.7],[4.4,7.7]])cyl(a,F,F+.3,b,.03,black);B(3.7,4,F+.38,F+.42,7.3,7.55,C('#e8663c'))},F);
G(ds+.55,'pop',3.9,5.5,()=>{B(2.7,5.1,F,F+.45,5.2,5.6,C('#9a6337'));B(3.1,4.7,F+.5,F+1.35,5.3,5.36,black)},F);
function plant(x,d,y,s=1){cyl(x,y,y+.4*s,d,.18*s,C('#c96f45'),.23*s);for(let i=0;i<9;i++){const m=new T.Mesh(new T.SphereGeometry(.2*s,8,6),C(i%2?'#4f9a3d':'#3f8432'));m.scale.set(.45,1.9,.16);const a=i*.7;m.position.set(X(x)+Math.cos(a)*.14*s,y+.72*s,Z(d)+Math.sin(a)*.14*s);m.rotation.set(Math.sin(a)*.6,-a,-Math.cos(a)*.6);add(m)}}
G(ds+.6,'pop',2,9.4,()=>plant(2,9.4,F,1.2),F);G(ds+.7,'pop',9.3,5.6,()=>plant(9.3,5.6,F,1.1),F);
const cab=C('#2f5d50'),top=C('#efece6',{roughness:.3});
G(dk,'drop',3,15.5,()=>{B(1.65,5.3,F,F+.88,15.2,15.85,cab);B(1.65,5.3,F+.88,F+.94,15.15,15.85,top);for(let i=1;i<6;i++)B(1.65+i*.6,1.67+i*.6,F+.05,F+.85,15.18,15.2,black);B(3.1,3.8,F+.93,F+.96,15.3,15.7,steel)},F);
G(dk+.14,'drop',2,13.2,()=>{B(1.65,2.3,F,F+.88,12.2,15.2,cab);B(1.65,2.35,F+.88,F+.94,12.2,15.2,top);B(1.75,2.25,F+.94,F+.96,13,13.7,black)},F);
G(dk+.28,'drop',2,11.5,()=>{B(1.65,2.4,F,F+1.9,11.1,12.1,steel);B(2.4,2.43,F+.1,F+1.85,11.58,11.62,black)},F);
G(dk+.42,'drop',4,13.1,()=>{B(3.5,4.5,F,F+.88,11.9,14.2,C('#a8703f'));B(3.4,4.75,F+.88,F+.95,11.8,14.3,top);B(3.8,4.1,F+.95,F+1.1,12.8,13.2,C('#f2b21b'))},F);
for(let i=0;i<3;i++)G(dk+.6+i*.09,'pop',5.05,12.3+i*.75,()=>{cyl(5.05,F,F+.62,12.3+i*.75,.03,black);cyl(5.05,F+.6,F+.68,12.3+i*.75,.19,C('#e0a33a'))},F);
const chair=(x,d,r,c='#d98b3a',y=F)=>{const g=new T.Group();g.position.set(X(x),y,Z(d));g.rotation.y=r;cur.add(g);const o=cur;cur=g;const b=(a,b2,c0,d0,e,f,m)=>{const q=new T.Mesh(new T.BoxGeometry(b2-a,d0-c0,f-e),m);q.position.set((a+b2)/2,(c0+d0)/2,(e+f)/2);add(q)};b(-.21,.21,.42,.48,-.21,.21,C(c));b(-.21,.21,.48,.95,-.23,-.18,C(c));for(const[p,q]of[[-.18,-.18],[.18,-.18],[-.18,.18],[.18,.18]])b(p-.02,p+.02,0,.42,q-.02,q+.02,black);cur=o};
G(dj,'drop',7.7,13.4,()=>{B(6.6,8.8,F+.72,F+.79,12.9,13.9,C('#9a6337'));for(const[a,b]of[[6.75,13.05],[8.65,13.05],[6.75,13.75],[8.65,13.75]])B(a-.04,a+.04,F,F+.72,b-.04,b+.04,black);cyl(7.7,F+.79,F+.9,13.4,.2,C('#4f9a3d'),.26)},F);
for(let i=0;i<6;i++)G(dj+.08+i*.06,'pop',7+(i%3)*.7,i<3?12.6:14.2,()=>chair(7+(i%3)*.7,i<3?12.55:14.25,i<3?Math.PI:0),F);
const dl=at('d4');G(dl,'pop',6.5,10.4,()=>{B(5.95,7.25,F+.02,F+.03,9.95,10.9,M.wet,{sh:false});cyl(6.9,F,F+.4,10.4,.2,white,.22);B(7.02,7.22,F+.3,F+.8,10.2,10.6,white);B(6.1,6.5,F+.7,F+.82,10.65,10.9,white)},F);
// garagem/calçada frente
const dc=at('d5',.2);G(dc-.2,'rise',4,2.4,()=>{B(1.6,6.7,0,.07,-.12,4.9,M.pave,{sh:false});B(7.3,8.6,0,.09,-.12,4.9,M.conc,{sh:false})});
const wheels=[];function car(x,d,col){const g=new T.Group();g.position.set(X(x),.07,Z(d));cur.add(g);const o=cur;cur=g;const pm=C(col,{roughness:.3,metalness:.25});const ex=(pts,w,m,x0)=>{const s=new T.Shape(pts.map(p=>new T.Vector2(...p))),e=new T.Mesh(new T.ExtrudeGeometry(s,{depth:w,bevelEnabled:true,bevelSize:.05,bevelThickness:.05,bevelSegments:3}),m);e.rotation.y=-Math.PI/2;e.position.x=w/2;return add(e)};
 ex([[-2,.28],[2,.28],[2.02,.65],[1.9,.82],[.95,.92],[-1.95,.95],[-2.02,.6]],1.6,pm);ex([[-1.75,.95],[.95,.92],[.35,1.4],[-1.35,1.42]],1.38,C('#26343f',{roughness:.15}));ex([[-1.38,1.4],[.35,1.38],[.25,1.46],[-1.28,1.48]],1.34,pm);
 for(const[a,b]of[[-.8,1.25],[.8,1.25],[-.8,-1.25],[.8,-1.25]]){const w=new T.Mesh(new T.CylinderGeometry(.32,.32,.24,20),black);w.rotation.z=Math.PI/2;w.position.set(a,.32,b);add(w);const c=new T.Mesh(new T.CylinderGeometry(.17,.17,.26,12),steel);c.rotation.z=Math.PI/2;c.position.copy(w.position);add(c)}
 for(const a of[-.6,.6]){const e=new T.Mesh(new T.BoxGeometry(.32,.13,.06),C('#fff7d8',{emissive:'#fff2c0',emissiveIntensity:.5}));e.position.set(a,.66,2.05);add(e)}cur=o;return g}
const car1=car(3,2.5,'#d8392f'),car2=car(5.3,2.5,'#f4f5f6');
// ---------- laje 2 e superior
const te=at('e1',.05);
const L2=G(te,'slide',5.75,10.5,()=>{B(1.4,10,H1,S2,4.9,9.9,M.conc);B(1.4,5.8,H1,S2,9.9,10.95,M.conc);B(9.4,10,H1,S2,9.9,10.95,M.conc);B(1.4,10,H1,S2,10.95,16.1,M.conc);B(1.4,6.9,H1,S2,3.7,4.9,M.conc)},0);
G(te+.7,'rise',5.75,10,()=>{B(1.5,6.8,S2,S2+.02,5,9,M.wood,{sh:false});B(6.8,10,S2,S2+.02,5,9,M.wet,{sh:false});B(1.5,3.5,S2,S2+.02,9,11,M.wet,{sh:false});B(3.5,10,S2,S2+.02,9,9.9,M.wood,{sh:false});B(3.5,5.8,S2,S2+.02,9.9,11,M.wood,{sh:false});B(1.5,10,S2,S2+.02,11,16,M.wood,{sh:false})},S2);
const y2=S2;
wx(1.5,6.85,5,y2,H2,[[2.4,5.8,y2,5.5]],W2);wx(6.85,10,5,y2,H2,[[7.9,9.1,4.6,5.4]],W2b);wx(1.5,10,15.85,y2,H2,[[2.3,4.2,4.2,5.4],[6.2,8.8,4.2,5.4]],W2);
wd(5.15,15.85,1.5,y2,H2,[[6.4,7.8,4.2,5.4],[9.7,10.4,4.7,5.3],[12.6,14.2,4.2,5.4]],W2);wd(5.15,15.85,9.85,y2,H2,[],W2);
wd(5.15,9,6.8,y2,H2,[[7.6,8.4,y2,5.3]],W2,.1);wx(1.65,9.85,9,y2,H2,[[4.4,5.2,y2,5.3]],W2,.1);wd(9.1,11,3.5,y2,H2,[[9.3,10.05,y2,5.3]],W2,.1);wx(1.65,9.85,10.95,y2,H2,[[3.9,4.7,y2,5.3],[5.2,5.9,y2,5.3]],W2,.1);wd(11.05,15.85,5,y2,H2,[],W2,.1);
const tw=at('e2',.1);G(tw,'pop',4.1,5,()=>winx(2.4,5.8,y2,5.5,5,4),y2);G(tw+.06,'pop',8.5,5,()=>winx(7.9,9.1,4.6,5.4,5,2),4.6);G(tw+.12,'pop',3.2,15.85,()=>winx(2.3,4.2,4.2,5.4,15.85,2),4.2);G(tw+.18,'pop',7.5,15.85,()=>winx(6.2,8.8,4.2,5.4,15.85,3),4.2);G(tw+.1,'pop',1.5,7.1,()=>wind(6.4,7.8,4.2,5.4,1.5,2),4.2);G(tw+.14,'pop',1.5,10,()=>wind(9.7,10.4,4.7,5.3,1.5,1),4.7);G(tw+.2,'pop',1.5,13.4,()=>wind(12.6,14.2,4.2,5.4,1.5,2),4.2);
function bed(x0,x1,d0,d1,y,c,head){const w=C('#8a5a34');B(x0,x1,y+.05,y+.35,d0,d1,w);B(x0+.05,x1-.05,y+.35,y+.58,d0+.05,d1-.05,white);if(head=='d1'){B(x0-.05,x1+.05,y,y+1.05,d1,d1+.1,w);B(x0,x1,y+.4,y+.63,d0-.02,d1-.75,C(c));const n=x1-x0>1.2?2:1;for(let i=0;i<n;i++)B(x0+.12+i*(x1-x0)/n,x0-.12+(i+1)*(x1-x0)/n,y+.58,y+.72,d1-.55,d1-.15,C('#ffffff'))}else{B(x1,x1+.1,y,y+1.05,d0-.05,d1+.05,w);B(x0-.02,x1-.75,y+.4,y+.63,d0,d1,C(c));const n=d1-d0>1.2?2:1;for(let i=0;i<n;i++)B(x1-.55,x1-.15,y+.58,y+.72,d0+.12+i*(d1-d0)/n,d0-.12+(i+1)*(d1-d0)/n,C('#ffffff'))}}
const tq=at('e2',.4);
G(tq,'drop',4.1,7.9,()=>{bed(3.2,5,6.7,8.8,y2+.02,'#2f7f86','d1');B(2.6,3,y2,y2+.5,8.4,8.85,C('#8a5a34'));B(5.2,5.6,y2,y2+.5,8.4,8.85,C('#8a5a34'))},y2);G(tq+.1,'pop',4.1,6.8,()=>B(2.7,5.5,y2+.02,y2+.05,6,7.9,C('#d9c7a4'),{sh:false}),y2);G(tq+.2,'drop',6.5,6.3,()=>B(6.2,6.78,y2,y2+2.1,5.3,7.4,C('#a8703f')),y2);
G(tq+.25,'drop',3.2,14.6,()=>{bed(2.6,4,13.6,15.7,y2+.02,'#e8663c','d1');B(4.3,4.95,y2,y2+2.1,11.3,13,C('#a8703f'))},y2);G(tq+.32,'drop',2,12.2,()=>{B(1.7,2.3,y2+.7,y2+.76,11.4,12.9,C('#a8703f'));B(1.7,2.3,y2,y2+.7,11.4,11.46,C('#a8703f'));B(1.7,2.3,y2,y2+.7,12.84,12.9,C('#a8703f'));B(1.72,1.77,y2+.85,y2+1.25,11.8,12.5,black)},y2);
G(tq+.4,'drop',6,14.6,()=>{bed(5.6,6.6,13.6,15.7,y2+.02,'#f2b21b','d1');bed(8.2,9.2,13.6,15.7,y2+.02,'#5a8fd0','d1');B(7.1,7.7,y2,y2+.5,15.2,15.7,C('#a8703f'))},y2);G(tq+.5,'pop',7.4,13,()=>{cyl(7.4,y2+.02,y2+.05,12.8,.9,C('#8fc7c1'),.9,28);sph(7.1,y2+.22,12.7,.17,C('#e8453c'));B(7.6,7.9,y2+.05,y2+.35,12.9,13.2,C('#5a8fd0'))},y2);
const tb3=at('e3',.55);G(tb3,'drop',8.6,7,()=>{B(7.2,9.7,y2,y2+.6,7.8,8.9,white);B(7.35,9.55,y2+.5,y2+.61,7.92,8.78,M.water);B(7.1,8.4,y2+.4,y2+.85,5.25,5.75,C('#a8703f'));B(7.1,8.4,y2+.85,y2+.92,5.2,5.78,top);cyl(9.2,y2,y2+.4,6.2,.2,white,.22);B(9.4,9.8,y2+.3,y2+.8,6,6.4,white)},y2);
const tv=at('e3',.3);G(tv,'pop',4.1,4.4,()=>{const r=C('#22252a');B(1.42,6.88,y2+1,y2+1.06,3.72,3.78,r);for(let i=0;i<=5;i++)B(1.42+i*1.08,1.47+i*1.08,y2,y2+1,3.72,3.78,r);B(1.42,6.88,y2+.06,y2+1,3.74,3.76,glass);B(1.42,1.45,y2+.06,y2+1,3.75,5,glass);B(1.4,1.46,y2+1,y2+1.06,3.72,5,r);B(6.84,6.9,y2+1,y2+1.06,3.72,5,r);B(6.85,6.88,y2+.06,y2+1,3.75,5,glass);B(1.4,6.9,y2,y2+.02,3.7,5,M.deck,{sh:false})},y2);G(tv+.3,'pop',2.1,4.3,()=>plant(2.1,4.3,y2,1),y2);G(tv+.35,'pop',5.8,4.4,()=>chair(5.8,4.4,-.5,'#e8663c',y2),y2);
G(tv+.1,'rise',1.6,3.9,()=>{for(const x of[1.6,6.7])B(x-.1,x+.1,0,H1,3.75,3.95,black)});
const tb4=at('e4',.5);G(tb4,'drop',2.5,10,()=>{B(1.7,3.4,y2,y2+.06,10.1,10.9,white);B(1.7,3.4,y2+.06,y2+1.9,10.08,10.11,glass);cyl(2.1,y2,y2+.4,9.55,.2,white,.22);B(1.66,1.9,y2+.3,y2+.8,9.35,9.75,white);B(2.6,3.4,y2+.7,y2+.85,9.12,9.5,top)},y2);
// guarda-corpo escada
G(at('e2',.2),'rise',7.6,9.9,()=>{B(5.9,9.8,y2+.9,y2+.95,9.86,9.91,black);for(let i=0;i<8;i++)B(5.9+i*.55,5.93+i*.55,y2,y2+.9,9.87,9.9,black)},y2);
// ---------- telhado
const tr=at('f1');const rh=1.75,rd0=4.3,rd1=16.7,rm=10.5,ang=Math.atan2(rh,5.5+.15),RL=Math.hypot(rh,5.65)+.75,N=9;
G(tr-.35,'slide',5.75,10.5,()=>B(1.5,10,H2,H2+.08,5,16,white),0);
{const o=cur;for(const x of[1.5,9.85])G(tr-.2,'rise',x,10.5,()=>{const sh=new T.Shape([new T.Vector2(-16,0),new T.Vector2(-5,0),new T.Vector2(-10.5,rh)]),m=new T.Mesh(new T.ExtrudeGeometry(sh,{depth:.15,bevelEnabled:false}),C('#f1ece2'));m.rotation.y=-Math.PI/2;m.position.set(X(x+.15),H2+.08,0);add(m)},H2);
 for(const s of[-1,1])for(let i=0;i<N;i++){const l=RL/N,r=RL-(i+.5)*l,d=rm+s*Math.cos(ang)*r,y=H2+.18+rh-Math.sin(ang)*r+(i%2)*.0+.03;G(tr-.05+i*.075,'drop',5.75,d,()=>{const g=new T.BoxGeometry(9.5,.11,l+.12);uv(g,1.6,0,0,(i+.5)*l*1);const m=new T.Mesh(g,M.roof);m.position.set(X(5.75),y,Z(d));m.rotation.x=s>0?-ang-.03:ang+.03;add(m)},0)}
 G(tr+.75,'drop',5.75,rm,()=>{const m=cyl(5.75,0,9.5,rm,.17,C('#b9512c'));m.rotation.z=Math.PI/2;m.position.y=H2+rh+.24},0)}
const tsol=at('f1',.5);for(let i=0;i<8;i++){const s=-1,r=1.6+(i/4|0)*1.75,x=2.9+(i%4)*1.15+1.1,d=rm+s*Math.cos(ang)*r,y=H2+rh+.36-Math.sin(ang)*r;G(tsol+i*.045,'drop',x,d,()=>{const m=new T.Mesh(new T.BoxGeometry(1.07,.06,1.65),M.solar);m.position.set(X(x),y,Z(d));m.rotation.x=ang;add(m)},0)}
// calha e barril (fundos esquerda)
const tch=at('f2');G(tch-.1,'pop',5.75,16.8,()=>{B(1,10.5,H2-.17,H2-.02,16.72,16.9,C('#dfe3e6'));B(1.05,1.17,1.5,H2-.1,16.72,16.84,C('#dfe3e6'))},H2);
G(tch+.15,'drop',1.1,16.8,()=>{cyl(.95,0,1.5,16.9,.5,C('#2b78c4'),.55,22);cyl(.95,1.5,1.58,16.9,.57,C('#1f5f9f'),.57,22)});
// chuva
const RN=500,rain=new T.InstancedMesh(new T.BoxGeometry(.018,.6,.018),new T.MeshBasicMaterial({color:'#e6f5ff',transparent:true,opacity:.6}),RN);S.add(rain);const rp=[...Array(RN)].map(()=>[rnd()*16-8,rnd()*14,-rnd()*26-1]);
const arr=[];{const sh=new T.Shape([[-.13,-.3],[.13,-.3],[.13,.05],[.28,.05],[0,.35],[-.28,.05],[-.13,.05]].map(p=>new T.Vector2(...p)));for(let i=0;i<11;i++){const m=new T.Mesh(new T.ExtrudeGeometry(sh,{depth:.2,bevelEnabled:false}),new T.MeshStandardMaterial({color:i<7?'#2f9bff':'#57d0a0',emissive:i<7?'#1673d6':'#2a9a6c',emissiveIntensity:.5}));m.castShadow=true;S.add(m);arr.push(m)}}
const apath=new T.CatmullRomCurve3([[6.5,7.1,13.2],[4,6.5,15.6],[1.5,6.1,17],[.8,5,17.3],[.8,2.3,17.4],[1,1.1,18],[2.4,.7,19.4],[4.5,.7,20.3],[7,.7,20.4]].map(p=>new T.Vector3(X(p[0]),p[1],Z(p[2]))));
// ---------- fundos
const tg=at('f2',.15);
const yard=G(at('c2',.9),'none',5,20,()=>{B(0,1.5,-.02,.045,4.9,16,M.conc,{sh:false});B(0,10,-.02,.05,16.1,25,M.grass,{sh:false});B(0,1.6,-.02,.05,-.12,4.9,M.grass,{sh:false});B(8.6,10,-.02,.05,-.12,4.9,M.grass,{sh:false});B(6.7,7.3,-.02,.05,-.12,4.9,M.grass,{sh:false})});
const wl=C('#efe9dc'),cp=C('#8f8a80');G(at('d5',.05),'rise',5,12,()=>{B(-.05,.1,0,1.3,0,25,wl);B(-.1,.15,1.3,1.38,0,25,cp);B(9.9,10.05,0,1.3,16,25,wl);B(9.85,10.1,1.3,1.38,16,25,cp);B(9.9,10.05,0,1.3,0,5,wl);B(9.85,10.1,1.3,1.38,0,5,cp);B(0,10,0,1.3,24.9,25.05,wl);B(0,10,1.3,1.38,24.85,25.1,cp)});
const tch2=at('g1',.5),tcq=at('g2'),tpi=at('g3',.05);
G(tch2,'rise',5.9,18.2,()=>B(1.8,10,.0,.14,16.1,20.2,M.deck,{sh:false}));
G(tch2+.2,'rise',7,18,()=>{for(const[x,d]of[[4.4,19.9],[9.7,19.9]])B(x-.09,x+.09,.1,2.75,d-.09,d+.09,C('#7a4a28'))});
G(tch2+.35,'slide',7,18,()=>{for(let i=0;i<14;i++)B(4.1+i*.43,4.2+i*.43,2.85,3,16,20.3,C('#8a5630'));B(4.1,10,2.72,2.87,19.82,19.98,C('#7a4a28'));B(4,10,3,3.03,16,20.35,glass)});
G(tcq,'drop',9.3,18,()=>{B(8.9,9.85,.14,1.05,16.5,19.4,M.brick);B(8.85,9.88,1.05,1.12,16.5,19.4,top);B(9,9.85,1.12,2.2,17.3,18.5,M.brick);B(8.98,9.1,1.2,1.75,17.45,18.35,C('#ff7a1a',{emissive:'#ff5a00',emissiveIntensity:1.6}));B(9.2,9.75,2.2,3.7,17.6,18.2,M.brick);for(let i=0;i<4;i++)cyl(8.95,1.35,1.4,17.6+i*.2,.06,C('#7a2f1c'))});
G(tcq+.35,'drop',6.5,18.2,()=>{B(5.3,7.7,.86,.93,17.7,18.7,C('#9a6337'));for(const[a,b]of[[5.45,17.85],[7.55,17.85],[5.45,18.55],[7.55,18.55]])B(a-.04,a+.04,.14,.86,b-.04,b+.04,black);for(let i=0;i<4;i++)cyl(5.7+i*.55,.93,.96,18.2+(i%2?.25:-.25),.13,white);cyl(6.5,.93,1.05,18.2,.18,C('#e8453c'),.2)});for(let i=0;i<6;i++)G(tcq+.5+i*.06,'pop',5.8+(i%3)*.7,i<3?17.4:19,()=>chair(5.8+(i%3)*.7,i<3?17.35:19.05,i<3?Math.PI:0,'#e0a33a',.14));
G(tpi,'rise',5,22.6,()=>{const e=C('#eee9df');B(1.6,8.4,.0,.24,20.7,21,e);B(1.6,8.4,.0,.24,24,24.3,e);B(1.6,2,.0,.24,21,24,e);B(8,8.4,.0,.24,21,24,e);B(2,8,.0,.07,21,24,C('#2f9fc4'),{sh:false})});
const wat=G(tpi+.25,'none',5,22.5,()=>B(2,8,.16,.215,21,24,M.water,{sh:false}));
const tpe=tpi+.45;
G(tpe,'drop',9.1,22.5,()=>{for(const d of[21.4,23]){B(8.7,9.4,.25,.35,d-.9,d+.5,white);const m=B(8.7,9.4,.3,.4,d+.4,d+1.1,white);m.rotation.x=.6;m.position.y=.55;}cyl(9.05,0,2.3,22.35,.035,white);const u=new T.Mesh(new T.ConeGeometry(1.15,.5,10),C('#f2603c',{flatShading:true}));u.position.set(X(9.05),2.4,Z(22.35));add(u)});
G(tch2+.3,'pop',.85,21,()=>tree(.95,21.5,.95));G(tch+.6,'pop',.8,23.8,()=>{for(let i=0;i<5;i++)sph(.5+i*.02,.3,18.5+i*.0+i*.5,.28,C(i%2?'#4f9a3d':'#62ad45'))});
G(at('d5',.1),'pop',9.3,2.5,()=>{tree(9.3,2.8,.8);for(let i=0;i<6;i++)sph(8.95+(i%2)*.4,.22,.5+i*.25,.2,C(['#e8453c','#4f9a3d','#f2b21b'][i%3]))});
// pessoas
const eng=person(5,2.2,{helmet:1,shirt:'#e9eef2',pants:'#33547e',s:1.15});
const PP=[];const pp=(t,...a)=>{const p=person(...a);p.t=t;p.s=p.g.scale.x;PP.push(p);return p};
const q1=pp(tcq+.3,8.45,17.9,{shirt:'#ffffff',skin:'#8d5a3a',hair:'#1c1310',r:Math.PI/2},.14),q2=pp(tcq+.7,4.7,18.5,{shirt:'#e8453c',skin:'#e6b18c',hair:'#6b3a1d',long:1,r:Math.PI/2},.14);
const q3=pp(tpi+.7,4,22.2,{shirt:'#f2b21b',skin:'#8d5a3a',hair:'#1c1310',s:.72},-.25),q4=pp(tpi+.85,6,22.8,{shirt:'#3aa6d0',skin:'#e6b18c',hair:'#6b3a1d',s:.72},-.25),q5=pp(tpi+1,7.9,20.5,{shirt:'#57b894',skin:'#c98a5e',hair:'#2a1a12',s:.75},.14);
// luzes noturnas
const PL=[[4,2.4,7.5],[7.5,2.3,13.4],[4,5.2,7],[7,2.5,18],[5,1,22.5],[7.5,5.2,13.5]].map((p,i)=>{const l=new T.PointLight(i==4?'#55d8ff':'#ffc27a',0,i==4?8:9,1.6);l.position.set(X(p[0]),p[1],Z(p[2]));S.add(l);return l});
// ---------- câmera  [t, px,py,pd, lx,ly,ld, fov]
const K=[[0,6.3,3.4,-3.6,5,1.6,3,42],[at('a1',.55),8,7,-7,5,.5,7,42],[at('a2',.3),11,26,-15,5,0,11.5,42],[at('a3',.2),8,27,-14,5,0,11.5,42],[at('a4',.25),5.6,5,-3.6,5,1.4,2.3,42],[at('a4',.95),5.8,4.8,-3.2,5,1.3,2.4,42],
[at('b1',.4),-4,14,-5,5.6,0,10,42],[at('b2',.9),0,15,-5.5,5.7,0,10.2,42],[at('c1',.5),12,11.5,-5.5,5.7,1,9.8,42],[at('c2',.5),14,10,-4.5,5.7,1.2,9.8,42],
[at('d1',.3),2.8,12.2,.3,4,.6,8.3,42],[at('d1',.95),3.3,11,1,4.1,.6,8.2,42],[at('d2',.45),7.3,9.3,5.5,3.5,.5,13.2,42],[at('d2',.95),7.6,9,6,3.7,.5,13.2,42],[at('d3',.5),6,11,7.6,7.4,.5,13.3,42],[at('d3',.98),5.6,10.8,8,7.4,.5,13.3,42],[at('d4',.4),4.1,6.6,6,6.7,.6,10.4,40],[at('d4',.95),4.4,6.2,6.2,6.7,.6,10.4,40],[at('d5',.35),9.5,7.4,-8.5,4.4,.6,3.2,42],[at('d5',1),10.5,7.8,-9,4.4,.8,3.4,42],
[at('e1',.6),14,15,-7,5.7,2.5,9.8,42],[at('e2',.5),9,19,-4.5,5.7,3,10.5,42],[at('e2',1),7,19,-4,5.7,3,10.5,42],[at('e3',.3),2,10.5,-4.5,4.8,3.6,6.2,42],[at('e3',.95),5,15,-3.4,5.9,3.2,6.9,42],[at('e4',.35),5,15,5,5.4,3.2,12.8,42],[at('e4',.95),4.2,14.6,5.4,5,3.2,12.6,42],
[at('f1',.15),16,15,-8,5.7,4.5,9.5,42],[at('f1',.95),11,15.5,-7,5.7,5,9.5,42],[at('f2',.3),-6.5,13,30,4,3,15.8,42],[at('f2',.95),-4.5,11,31,3.7,2.1,17,42],
[at('g1',.9),-2.5,10,33,5.8,1,19.5,42],[at('g2',.3),2.2,5.4,26.5,7.2,1.1,18.3,42],[at('g2',.95),3,4.9,25.6,7.4,1.1,18.3,42],[at('g3',.45),9.5,7.2,31,5,.4,21.8,42],[at('g3',1),8,7.6,32,5,.6,21.5,42],
[at('h1',.3),1,31,31,5,0,14.5,42],[at('h2',-.05),3.4,36,24,5,0,12.9,42],[at('h2',-.049),-5,12.5,-12,5,2.4,8.5,42],[at('h2',.7),-1.5,9.8,-14,5.1,2.7,7.5,42],[at('h3',.5),6.5,7.4,-16,5.3,2.9,6.5,42],[V.dur,8.5,6.6,-16.4,5.3,3,6.5,42]];
function camAt(t){let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const a=K[Math.max(0,i-1)],b=K[i],c=K[i+1],d=K[Math.min(K.length-1,i+2)],u=cl((t-b[0])/(c[0]-b[0])),h=c[0]-b[0];const o=[];for(let j=1;j<8;j++){const lim=(p,q,r,h1,h2)=>{const s1=(q-p)/Math.max(h1,.01),s2=(r-q)/Math.max(h2,.01);return s1*s2<=0?0:2*s1*s2/(s1+s2)};const m1=i==0?0:lim(a[j],b[j],c[j],b[0]-a[0],h),m2=i+2>=K.length?0:lim(b[j],c[j],d[j],h,d[0]-c[0]);const u2=u*u,u3=u2*u;o.push((2*u3-3*u2+1)*b[j]+(u3-2*u2+u)*h*m1+(-2*u3+3*u2)*c[j]+(u3-u2)*h*m2)}return o}
// ---------- overlay
const O=document.getElementById('o');O.width=W;O.height=H;const g=O.getContext('2d'),U=W/1080;
const LB=[['a',at('d1',.35),at('d1',1)+.1,'LIVING ROOM',3.9,1.9,7.4,'#2f7f86'],['a',at('d2',.2),at('d2',1)+.05,'KITCHEN',3.6,2,13.6,'#2f5d50'],['a',at('d3',.3),at('d3',1)+.1,'DINING',7.7,1.9,13.4,'#d98b3a'],['a',at('d4',.1),at('d4',1)+.05,'HALF BATH',6.6,2.2,10.4,'#3a8fd0'],['a',at('d5',.45),at('d5',1)+.25,'2 CARS',4.2,2.3,2.4,'#d8392f'],
['a',at('e2',.45),at('e2',1)+.1,'1',4.1,4.9,7.6,0],['a',at('e2',.58),at('e2',1)+.1,'2',3.2,4.9,14.3,0],['a',at('e2',.71),at('e2',1)+.1,'3',7.4,4.9,14.3,0],['a',at('e3',.08),at('e3',1)+.1,'MASTER',4.1,4.7,8,'#2f7f86'],['a',at('e3',.48),at('e3',1)+.1,'BALCONY',4.1,4.4,3.9,'#4f9a3d'],['a',at('e3',.78),at('e3',1)+.1,'BATHROOM',8.3,4.6,7.6,'#3a8fd0'],['a',at('e4',.45),at('e4',1)+.1,'BATHROOM',2.5,4.8,10,'#3a8fd0'],['a',at('e4',.08),at('e4',1)+.1,'BEDROOM 2',3.3,4.5,13.8,'#e8663c'],['a',at('e4',.2),at('e4',1)+.1,'BEDROOM 3',7.5,4.5,13.8,'#d9a014'],
['a',at('f1',.72),at('f1',1)+.15,'SOLAR PANELS',5.7,8.3,8,'#d9a014'],['a',at('f2',.06),at('f2',1)+.1,'RAINWATER',1.2,4.6,17,'#2f86e0'],['a',at('g2',.1),at('g2',1)+.05,'BARBECUE',8.6,3.1,18.3,'#c9502a']];
const BIG=[[at('a1',.15),at('a1',1)+.1,'10 x 25 m'],[at('a2',.05),at('a2',1)+.1,'250 m²'],[at('b1',.45),at('b1',1)+.35,'FOUNDATION'],[at('e2',.3),at('e2',1)+.1,'3 BEDROOMS'],[at('g3',.4),at('g3',1)+.25,'6 x 3 m'],[at('h1',.35),at('h1',1)+.1,'10 x 25 m']];
function otx(s,x,y,sz,fill,sw,wt=900){g.font=`${wt} ${sz}px Mont`;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.strokeStyle='#111';g.lineWidth=sw;g.strokeText(s,x,y);g.fillStyle=fill;g.fillText(s,x,y)}
const vv=new T.Vector3();
function overlay(t){g.drawImage(R.domElement,0,0,W,H);
 const vg=g.createRadialGradient(W/2,H/2,H*.38,W/2,H/2,H*.68);vg.addColorStop(0,'#0000');vg.addColorStop(1,'#0004');g.fillStyle=vg;g.fillRect(0,0,W,H);
 for(const[,a,b,s,x,y,d,c]of LB){if(t<a||t>b)continue;const k=back((t-a)/.25)*(1-ss((t-b+.12)/.12));if(k<=.02)continue;vv.set(X(x),y,Z(d)).project(cam);let sx=(vv.x+1)/2*W,sy=(1-vv.y)/2*H;
  if(!c){g.save();g.translate(sx,sy);g.scale(k,k);otx(s,0,0,130*U,'#ffd21f',30*U);g.restore();continue}
  g.font=`800 ${44*U}px Mont`;const w=g.measureText(s).width+104*U,h=78*U;sx=cl(sx,w/2+30*U,W-w/2-30*U);sy=cl(sy,300*U,1180*U);g.save();g.translate(sx,sy);g.scale(k,k);g.shadowColor='#0006';g.shadowBlur=14*U;g.shadowOffsetY=6*U;g.fillStyle='#fff';g.strokeStyle=c;g.lineWidth=7*U;g.beginPath();g.roundRect(-w/2,-h/2,w,h,h/2);g.fill();g.shadowColor='#0000';g.stroke();g.fillStyle=c;g.beginPath();g.arc(-w/2+38*U,0,13*U,0,7);g.fill();g.fillStyle='#17191c';g.textAlign='left';g.textBaseline='middle';g.fillText(s,-w/2+66*U,3*U);g.restore()}
 for(const[a,b,s]of BIG){if(t<a||t>b)continue;const k=back((t-a)/.28)*(1-ss((t-b+.14)/.14));if(k<=.02)continue;g.save();g.translate(W/2,340*U);g.rotate(-.05);g.scale(k,k);let z=185*U;g.font=`900 ${z}px Mont`;const mw=g.measureText(s).width;if(mw>900*U)z*=900*U/mw;otx(s,0,10*U,z,'#111',44*U);otx(s,0,0,z,'#ffd21f',34*U);g.restore()}
 const ws=V.words;let i=-1;for(let j=0;j<ws.length;j++)if(t>=ws[j][1]-.03)i=j;if(i>=0){const w=ws[i],n=ws[i+1];if(t<Math.min(n?n[1]-.03:1e9,w[2]+.35)){const k=.82+.18*back((t-w[1]+.03)/.13);g.save();g.translate(W/2,1325*U);g.scale(k,k);const s=w[0][0].toUpperCase()+w[0].slice(1);otx(s,0,0,86*U,w[3]?'#ffd21f':'#ffffff',22*U);g.restore()}}
}
// ---------- estado por tempo
const day=new T.Color('#9fd3f2'),eve=new T.Color('#e89a6a'),sd=new T.Color('#fff0d6'),se=new T.Color('#ff9a5a'),hd=new T.Color('#dcefff'),he=new T.Color('#7d86c4');
function steps(k,n){return Math.floor(cl(k)*n)/n}
window.draw=t=>{
 animG(t);
 // solo
 const e1=at('a1',.3),e2=at('a2',.25);const k=ss((t-e1)/(e2-e1));edges.forEach(([m,ax],i)=>{const q=cl(k*4-[0,1,2,3][i]);m.visible=q>0&&t<at('d5',.2);if(ax=='x')m.scale.x=Math.max(.001,q);else m.scale.z=Math.max(.001,q)});
 dirt.visible=true;{const kk=outC((t-at('a1',.5))/1.2);dirt.scale.z=mix(.36,1,kk);dirt.position.z=-12.5*dirt.scale.z}
 // paredes
 const c0=at('c1',.12),c1=at('c2',0);W1.userData.u.bH.value=t<c0?-5:F+(H1-F)*steps((t-c0)/(c1-c0-.1),18)+.001;const p0=at('c2',.02);W1.userData.u.pH.value=t<p0?-9:mix(F,H1+.1,ss((t-p0)/.9));
 const f0=at('e1',.5),f1=at('e2',.15);for(const m of[W2,W2b]){m.userData.u.bH.value=t<f0?-5:S2+(H2-S2)*steps((t-f0)/(f1-f0),16)+.001;m.userData.u.pH.value=t<f1-.3?-9:mix(S2,H2+.1,ss((t-f1+.3)/.7))}
 // engenheiro
 {const g=eng.g,a4=at('a4');let x=5,d=2.2,y=0,r=.1,vis=1;const wv=Math.sin(t*9);eng.la.rotation.set(0,0,-.15);eng.ra.rotation.set(0,0,.15);eng.h.rotation.set(0,0,Math.sin(t*3)*.05);
  if(t<at('a3')){eng.la.rotation.z=-2.3+wv*.15;eng.ra.rotation.z=2.3-wv*.15;y=Math.abs(Math.sin(t*6))*.08}
  else if(t<at('b1')){eng.ra.rotation.set(-1.4,0,.2);eng.la.rotation.z=-.9;eng.h.rotation.x=Math.sin(t*12)*.14*(t>a4?1:0);r=.15}
  else if(t<at('d5',.2)){const w=cl((t-at('b1'))/1.1);x=mix(5,.75,ss(w));d=mix(2.2,3.2,w);r=w<1?-1.7:.5;if(w<1){eng.ll.rotation.x=Math.sin(t*14)*.6;eng.rl.rotation.x=-Math.sin(t*14)*.6}else{eng.ll.rotation.x=eng.rl.rotation.x=0;eng.ra.rotation.set(-2.2+wv*.15,0,.3)}}
  else if(t<at('h1')){x=.8;d=3;r=.4;eng.ra.rotation.set(0,0,2.4+wv*.25)}
  else{x=7.95;d=.6;r=.25;eng.ra.rotation.set(0,0,2.5+wv*.3);if(t>at('h3',.2)){eng.ra.rotation.set(-1.3,0,.25);eng.la.rotation.z=-.8}}
  if(t<at('b1',.02))eng.ll.rotation.x=eng.rl.rotation.x=0;g.position.set(X(x),y+.04,Z(d));g.rotation.y=r}
 // escavadeira
 {const a=at('a4',.9),b=at('b2',.55),c=at('b2',1);exc.visible=t>a&&t<c+.2;const inn=ss((t-a)/.8),out=ss((t-b)/(c-b+.2));exc.position.set(X(mix(13.5,11.7,inn)+out*9-.0),0,Z(mix(-6,7.5,inn)-out*0));exc.rotation.y=-Math.PI/2+mix(1.2,0,inn);const q=Math.sin((t-a)*6);exc.userData.arm.rotation.x=-.55+q*.28;exc.userData.a2.rotation.x=1.35-q*.45;exc.scale.setScalar(t>c?Math.max(.001,1-(t-c)/.2):1)}
 // carros
 const cz=(t0)=>mix(-9,2.5,outC((t-t0)/.9));car1.visible=t>dc-.1;car2.visible=t>dc+.15;car1.position.z=Z(cz(dc-.1));car2.position.z=Z(cz(dc+.15));
 // água, chuva
 TX.water.offset.set(Math.sin(t*.7)*.06,t*.045);wat.visible=t>tpi+.25;const wk=ss((t-tpi-.25)/.5);wat.position.y=mix(-.13,0,wk);
 const rv=ss((t-tch)/.3)*(1-ss((t-at('g1',.1))/.5));rain.visible=rv>.01;if(rain.visible){const m=new T.Matrix4();rp.forEach((p,i)=>{m.makeTranslation(p[0],((p[1]-t*17)%14+14)%14,p[2]);rain.setMatrixAt(i,m)});rain.instanceMatrix.needsUpdate=true;rain.material.opacity=.6*rv}
 arr.forEach((m,i)=>{const s=ss((t-tch-.35-i*.07)/.25)*(1-ss((t-at('g1',.2))/.25));m.visible=s>.01;if(!m.visible)return;const u=((i+.3)/11+(t*.16)%(1/11))%1;const p=apath.getPointAt(u),q=apath.getTangentAt(u);m.position.copy(p);m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),q);const e=Math.min(1,u*8,(1-u)*8);m.scale.setScalar(Math.max(.001,s*1.45*e))});
 // gente
 for(const p of PP){const k=(t-p.t)/.35;p.g.visible=k>0;p.g.scale.setScalar(Math.max(.001,back(k))*p.s)}
 q1.ra.rotation.set(-1.3+Math.sin(t*7)*.25,0,0);q2.ra.rotation.set(-1.9+Math.sin(t*2)*.2,0,0);for(const[p,f]of[[q3,0],[q4,1.5]]){p.g.position.y=-.35+Math.abs(Math.sin(t*3.2+f))*.28;p.la.rotation.z=-2.2+Math.sin(t*9+f)*.5;p.ra.rotation.z=2.2-Math.sin(t*9+f)*.5;p.g.rotation.y=Math.PI+Math.sin(t+f)*.7}
 {const z=(t-q5.t-.5)/.9,j=cl(z);q5.g.position.set(X(7),.14+Math.sin(j*Math.PI)*1.3-(j>=1?.45:0)+(z>1?Math.abs(Math.sin(t*3))*.15:0),Z(mix(20.4,22.1,j)));q5.la.rotation.z=-2.6;q5.ra.rotation.z=2.6;q5.g.rotation.y=Math.PI}
 // luz : amanhece -> entardecer no fim
 const n=t<at('h2',-.05)?0:mix(.55,1,ss((t-at('h2'))/(at('h3',.5)-at('h2'))));const a=mix(0,1,t/V.dur);
 sun.position.set(mix(-13,-20,n)+a*3,mix(30,11,n),mix(4,2,n));sun.target.position.set(0,0,-11);sun.intensity=mix(3.6,2.1,n);sun.color.copy(sd).lerp(se,n);hemi.intensity=mix(1.5,1.2,n);hemi.color.copy(hd).lerp(he,n);S.background.copy(day).lerp(eve,n);S.fog.color.copy(S.background);sky.material.uniforms.a.value.set('#d4ecf8').lerp(new T.Color('#ffb07a'),n);sky.material.uniforms.b.value.set('#6db6ea').lerp(new T.Color('#5a5aa8'),n);R.toneMappingExposure=1.0;
 const pl=ss((n-.35)/.5);PL.forEach((l,i)=>{l.intensity=pl*(i==4?22:48)});
 const c=camAt(t);cam.position.set(X(c[0]),c[1],Z(c[2]));cam.fov=c[6];cam.updateProjectionMatrix();cam.lookAt(X(c[3]),c[4],Z(c[5]));cam.updateMatrixWorld();
 R.render(S,cam);overlay(t)};
window.ready=1;
