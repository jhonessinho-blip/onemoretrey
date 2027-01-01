import * as T from 'three';
const EP=new URLSearchParams(location.search).get('ep');const V=await (await fetch(EP+'.json')).json(), SEG=Object.fromEntries(V.segs.map(s=>[s[0],s]));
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
let cur=S;
function add(m,sh=true){m.castShadow=sh;m.receiveShadow=true;cur.add(m);return m}
function uv(g,m,x0=0,y0=0,z0=0,rot){const p=g.attributes.position,n=g.attributes.normal,u=g.attributes.uv;for(let i=0;i<p.count;i++){const x=p.getX(i)+x0,y=p.getY(i)+y0,z=p.getZ(i)+z0,a=Math.abs(n.getX(i)),b=Math.abs(n.getY(i)),c=Math.abs(n.getZ(i));let U,Vv;if(b>a&&b>c){U=x;Vv=-z}else if(a>c){U=z;Vv=y}else{U=x;Vv=y}if(rot)[U,Vv]=[Vv,U];u.setXY(i,U/m,Vv/m)}}
function B(x0,x1,y0,y1,d0,d1,mat,o={}){const g=new T.BoxGeometry(x1-x0,y1-y0,d1-d0),cx=X((x0+x1)/2),cy=(y0+y1)/2,cz=Z((d0+d1)/2);if(mat.map)uv(g,mat.map.userData.m,cx,cy,cz,o.rot);const m=new T.Mesh(g,mat);m.position.set(cx,cy,cz);if(mat.userData.dm)m.customDepthMaterial=mat.userData.dm;return add(m,o.sh!==false&&!mat.transparent)}
function cyl(x,y0,y1,d,r,mat,r2=r,n=16){const m=new T.Mesh(new T.CylinderGeometry(r2,r,y1-y0,n),mat);m.position.set(X(x),(y0+y1)/2,Z(d));return add(m)}
function sph(x,y,d,r,mat,sx=1,sy=1,sz=1,n=18){const m=new T.Mesh(new T.SphereGeometry(r,n,n*.7|0),mat);m.scale.set(sx,sy,sz);m.position.set(X(x),y,Z(d));return add(m)}
// grupos animados
const AN=[];
function G(t,style,x,d,fn,y=0,dur){const g=new T.Group(),h=new T.Group();g.position.set(X(x),y,Z(d));h.position.set(-X(x),-y,-Z(d));g.add(h);cur.add(g);const o=cur;cur=h;fn();cur=o;if(window.CITY)bake(h);AN.push({g,t,style,y,dur:dur||({pop:.38,drop:.55,rise:.5,slide:.6}[style]||.4)});return g}
// junta as malhas de um grupo por material (muito mais rapido em cenas grandes)
function bake(h){h.updateMatrixWorld(true);const inv=h.matrixWorld.clone().invert(),by={},rm=[];h.traverse(o=>{if(!o.isMesh||o.customDepthMaterial||o.isInstancedMesh)return;rm.push(o);const k=o.material.uuid+o.castShadow;(by[k]??={m:o.material,c:o.castShadow,l:[]}).l.push(o)});
 for(const k in by){const P=[],N=[],Uu=[];for(const o of by[k].l){let g=o.geometry.index?o.geometry.toNonIndexed():o.geometry.clone();g.applyMatrix4(inv.clone().multiply(o.matrixWorld));P.push(g.attributes.position.array);N.push(g.attributes.normal.array);Uu.push(g.attributes.uv.array)}
  const cat=a=>{const n=a.reduce((s,x)=>s+x.length,0),f=new Float32Array(n);let i=0;for(const x of a){f.set(x,i);i+=x.length}return f};const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(cat(P),3));g.setAttribute('normal',new T.BufferAttribute(cat(N),3));g.setAttribute('uv',new T.BufferAttribute(cat(Uu),2));by[k].g=g}
 for(const o of rm)o.removeFromParent();for(const k in by){const m=new T.Mesh(by[k].g,by[k].m);m.castShadow=by[k].c;m.receiveShadow=true;h.add(m)}}
function animG(t){for(const a of AN){const k=(t-a.t)/a.dur,g=a.g;g.visible=k>0&&!(a.out&&t>a.out+.3);if(!g.visible)continue;let s=1;if(a.out&&t>a.out)s=Math.max(.001,1-ss((t-a.out)/.3));
 if(a.style=='pop')g.scale.setScalar(Math.max(.001,back(k))*s);else if(a.style=='rise')g.scale.set(1,Math.max(.001,back(k)),1);else if(a.style=='drop'){g.position.y=a.y+5*(1-bounce(k));g.scale.setScalar(Math.max(.001,outC(k*3))*s)}else if(a.style=='slide'){g.position.y=a.y+9*(1-outC(k));g.scale.setScalar(s)}else g.scale.setScalar(s)}}
// ---------- mundo
{const m=new T.Mesh(new T.PlaneGeometry(window.CITY?1000:260,window.CITY?1000:260),M.grass.clone());m.material.map=TX.grass;m.rotation.x=-Math.PI/2;const u=m.geometry.attributes.uv;for(let i=0;i<4;i++)u.setXY(i,u.getX(i)*(window.CITY?1000:260)/7,u.getY(i)*(window.CITY?1000:260)/7);m.position.y=-.06;m.receiveShadow=true;S.add(m)}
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
if(!window.CITY){viz(-11,5.5,8.5,10,1,'#e8dcc4');viz(12.6,4.5,8.6,11,1,'#dfe6ea');viz(-22,6,9,10,2,'#e7c9a9');viz(24,5,9,10,2,'#f0ebdf');
viz(-9,36,9,9,2,'#f2efe7',0);viz(2,37,8.5,9,1,'#e6d3b5');viz(13,36,9,9,2,'#dfe8e0');viz(-21,37,9,9,1,'#eadfd0');viz(25,37,9,9,1,'#e8dcc4');
for(const[x,d,s]of[[-3.6,31,1.3],[11,32,1.5],[-12,30,1.2],[22,31,1.4],[-13,3,1.1],[22.8,3.2,1.2],[-25,31,1.4],[32,32,1.3],[-2,-13.6,1.2],[9,-14,1.3],[19,-13.5,1.1],[-14,-14,1.4],[14.5,23,1.2],[-5.5,22,1.3],[17.8,26,1.1],[-10,24,1]])tree(x,d,s,['#5fa23a','#549634','#6bae42'][rnd()*3|0]);}
else{cam.far=1200;S.fog.near=170;S.fog.far=520;sky.scale.setScalar(4);Object.assign(sun.shadow.camera,{left:-80,right:80,top:85,bottom:-85,near:1,far:420});sun.shadow.normalBias=.12;}
// ---------- pessoas e objetos prontos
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
const F=.28,H1=3.0,S2=H1+.2,H2=S2+2.7;// térreo .28-3.0 ; laje 3.0-3.2 ; superior 3.2-5.9
function wx(x0,x1,d,y0,h,ops,m,th=.15){let x=x0;for(const o of ops){if(o[0]>x)B(x,o[0],y0,h,d,d+th,m);if(o[2]>y0)B(o[0],o[1],y0,o[2],d,d+th,m);if(o[3]<h)B(o[0],o[1],o[3],h,d,d+th,m);x=o[1]}if(x<x1)B(x,x1,y0,h,d,d+th,m)}
function wd(d0,d1,x,y0,h,ops,m,th=.15){let x_=d0;for(const o of ops){if(o[0]>x_)B(x,x+th,y0,h,x_,o[0],m);if(o[2]>y0)B(x,x+th,y0,o[2],o[0],o[1],m);if(o[3]<h)B(x,x+th,o[3],h,o[0],o[1],m);x_=o[1]}if(x_<d1)B(x,x+th,y0,h,x_,d1,m)}
function winx(x0,x1,y0,y1,d,n){const f=.06;B(x0,x1,y0,y0+f,d+.02,d+.13,black);B(x0,x1,y1-f,y1,d+.02,d+.13,black);for(let i=0;i<=n;i++){const x=mix(x0+f/2,x1-f/2,i/n);B(x-f/2,x+f/2,y0,y1,d+.02,d+.13,black)}B(x0,x1,y0,y1,d+.06,d+.08,glass)}
function wind(d0,d1,y0,y1,x,n){const f=.06;B(x+.02,x+.13,y0,y0+f,d0,d1,black);B(x+.02,x+.13,y1-f,y1,d0,d1,black);for(let i=0;i<=n;i++){const d=mix(d0+f/2,d1-f/2,i/n);B(x+.02,x+.13,y0,y1,d-f/2,d+f/2,black)}B(x+.06,x+.08,y0,y1,d0,d1,glass)}
const doorM=C('#8a4f2a');
function seat(x0,x1,d0,d1,y,c,side){const m=C(c);B(x0,x1,y,y+.42,d0,d1,m);if(side=='x0')B(x0,x0+.25,y,y+.85,d0,d1,m);if(side=='x1')B(x1-.25,x1,y,y+.85,d0,d1,m);if(side=='d0')B(x0,x1,y,y+.85,d0,d0+.25,m);if(side=='d1')B(x0,x1,y,y+.85,d1-.25,d1,m)}
function plant(x,d,y,s=1){cyl(x,y,y+.4*s,d,.18*s,C('#c96f45'),.23*s);for(let i=0;i<9;i++){const m=new T.Mesh(new T.SphereGeometry(.2*s,8,6),C(i%2?'#4f9a3d':'#3f8432'));m.scale.set(.45,1.9,.16);const a=i*.7;m.position.set(X(x)+Math.cos(a)*.14*s,y+.72*s,Z(d)+Math.sin(a)*.14*s);m.rotation.set(Math.sin(a)*.6,-a,-Math.cos(a)*.6);add(m)}}
const chair=(x,d,r,c='#d98b3a',y=F)=>{const g=new T.Group();g.position.set(X(x),y,Z(d));g.rotation.y=r;cur.add(g);const o=cur;cur=g;const b=(a,b2,c0,d0,e,f,m)=>{const q=new T.Mesh(new T.BoxGeometry(b2-a,d0-c0,f-e),m);q.position.set((a+b2)/2,(c0+d0)/2,(e+f)/2);add(q)};b(-.21,.21,.42,.48,-.21,.21,C(c));b(-.21,.21,.48,.95,-.23,-.18,C(c));for(const[p,q]of[[-.18,-.18],[.18,-.18],[-.18,.18],[.18,.18]])b(p-.02,p+.02,0,.42,q-.02,q+.02,black);cur=o};
const wheels=[];function car(x,d,col){const g=new T.Group();g.position.set(X(x),.07,Z(d));cur.add(g);const o=cur;cur=g;const pm=C(col,{roughness:.3,metalness:.25});const ex=(pts,w,m,x0)=>{const s=new T.Shape(pts.map(p=>new T.Vector2(...p))),e=new T.Mesh(new T.ExtrudeGeometry(s,{depth:w,bevelEnabled:true,bevelSize:.05,bevelThickness:.05,bevelSegments:3}),m);e.rotation.y=-Math.PI/2;e.position.x=w/2;return add(e)};
 ex([[-2,.28],[2,.28],[2.02,.65],[1.9,.82],[.95,.92],[-1.95,.95],[-2.02,.6]],1.6,pm);ex([[-1.75,.95],[.95,.92],[.35,1.4],[-1.35,1.42]],1.38,C('#26343f',{roughness:.15}));ex([[-1.38,1.4],[.35,1.38],[.25,1.46],[-1.28,1.48]],1.34,pm);
 for(const[a,b]of[[-.8,1.25],[.8,1.25],[-.8,-1.25],[.8,-1.25]]){const w=new T.Mesh(new T.CylinderGeometry(.32,.32,.24,20),black);w.rotation.z=Math.PI/2;w.position.set(a,.32,b);add(w);const c=new T.Mesh(new T.CylinderGeometry(.17,.17,.26,12),steel);c.rotation.z=Math.PI/2;c.position.copy(w.position);add(c)}
 for(const a of[-.6,.6]){const e=new T.Mesh(new T.BoxGeometry(.32,.13,.06),C('#fff7d8',{emissive:'#fff2c0',emissiveIntensity:.5}));e.position.set(a,.66,2.05);add(e)}cur=o;return g}
function bed(x0,x1,d0,d1,y,c,head){const w=C('#8a5a34');B(x0,x1,y+.05,y+.35,d0,d1,w);B(x0+.05,x1-.05,y+.35,y+.58,d0+.05,d1-.05,white);if(head=='d1'){B(x0-.05,x1+.05,y,y+1.05,d1,d1+.1,w);B(x0,x1,y+.4,y+.63,d0-.02,d1-.75,C(c));const n=x1-x0>1.2?2:1;for(let i=0;i<n;i++)B(x0+.12+i*(x1-x0)/n,x0-.12+(i+1)*(x1-x0)/n,y+.58,y+.72,d1-.55,d1-.15,C('#ffffff'))}else{B(x1,x1+.1,y,y+1.05,d0-.05,d1+.05,w);B(x0-.02,x1-.75,y+.4,y+.63,d0,d1,C(c));const n=d1-d0>1.2?2:1;for(let i=0;i<n;i++)B(x1-.55,x1-.15,y+.58,y+.72,d0+.12+i*(d1-d0)/n,d0-.12+(i+1)*(d1-d0)/n,C('#ffffff'))}}
const cab=C('#2f5d50'),top=C('#efece6',{roughness:.3});
const RN=500,rain=new T.InstancedMesh(new T.BoxGeometry(.018,.6,.018),new T.MeshBasicMaterial({color:'#e6f5ff',transparent:true,opacity:.6}),RN);S.add(rain);const rp=[...Array(RN)].map(()=>[rnd()*16-8,rnd()*14,-rnd()*26-1]);
const exc=new T.Group();S.add(exc);{const o=cur;cur=exc;const Y=C('#f2b21b',{roughness:.5});const b=(x0,x1,y0,y1,z0,z1,m)=>{const e=new T.Mesh(new T.BoxGeometry(x1-x0,y1-y0,z1-z0),m);e.position.set((x0+x1)/2,(y0+y1)/2,(z0+z1)/2);return add(e)};b(-1,-.55,0,.6,-1.3,1.3,black);b(.55,1,0,.6,-1.3,1.3,black);b(-.9,.9,.6,1.3,-1.3,.8,Y);b(-.9,.05,1.3,2.3,-.4,.8,C('#3a5166',{roughness:.2}));b(-.95,.1,2.3,2.42,-.5,.9,Y);b(-.8,.8,1.3,1.7,-1.3,-.6,black);
 const arm=new T.Group();arm.position.set(.45,1.2,.8);exc.add(arm);cur=arm;const e=b(-.15,.15,-.15,.15,0,2.6,Y);const a2=new T.Group();a2.position.set(0,0,2.6);arm.add(a2);cur=a2;b(-.12,.12,-.12,.12,0,1.8,Y);b(-.35,.35,-.55,.1,1.6,2.2,black);exc.userData={arm,a2};cur=o}
const PP=[];const pp=(t,...a)=>{const p=person(...a);p.t=t;p.s=p.g.scale.x;PP.push(p);return p};
function camAt(t){let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const a=K[Math.max(0,i-1)],b=K[i],c=K[i+1],d=K[Math.min(K.length-1,i+2)],u=cl((t-b[0])/(c[0]-b[0])),h=c[0]-b[0];const o=[];for(let j=1;j<8;j++){const lim=(p,q,r,h1,h2)=>{const s1=(q-p)/Math.max(h1,.01),s2=(r-q)/Math.max(h2,.01);return s1*s2<=0?0:2*s1*s2/(s1+s2)};const m1=i==0?0:lim(a[j],b[j],c[j],b[0]-a[0],h),m2=i+2>=K.length?0:lim(b[j],c[j],d[j],h,d[0]-c[0]);const u2=u*u,u3=u2*u;o.push((2*u3-3*u2+1)*b[j]+(u3-2*u2+u)*h*m1+(-2*u3+3*u2)*c[j]+(u3-u2)*h*m2)}return o}
const O=document.getElementById('o');O.width=W;O.height=H;const g=O.getContext('2d'),U=W/1080;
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
const day=new T.Color('#9fd3f2'),eve=new T.Color('#e89a6a'),sd=new T.Color('#fff0d6'),se=new T.Color('#ff9a5a'),hd=new T.Color('#dcefff'),he=new T.Color('#7d86c4');
function steps(k,n){return Math.floor(cl(k)*n)/n}
exc.visible=false;rain.visible=false;
// ---------- blocos de alto nivel
const WL=[];
// parede que sobe em fiadas: b=[t0,t1] tijolo, p=[t0,t1] pintura, y0..y1 altura
function wall(paint,y0,y1,b,p){const m=wallMat(paint);m.userData.u.tH.value=y1;WL.push({u:m.userData.u,y0,y1,b,p});return m}
function animWalls(t){for(const w of WL){w.u.bH.value=t<w.b[0]?-5:w.y0+(w.y1-w.y0)*steps((t-w.b[0])/(w.b[1]-w.b[0]),16)+.001;w.u.pH.value=!w.p||t<w.p[0]?-9:mix(w.y0,w.y1+.1,ss((t-w.p[0])/(w.p[1]-w.p[0])))}}
// telhado de duas aguas, cumeeira ao longo de x; t=tempo inicial
function tileRoof(t,x0,x1,d0,d1,y,rh,wm,N=8){const rm=(d0+d1)/2,hf=(d1-d0)/2,an=Math.atan2(rh,hf+.15),RL=Math.hypot(rh,hf+.15)+.7,cx=(x0+x1)/2;
 for(const x of[x0,x1-.15])G(t-.2,'rise',x,rm,()=>{const sh=new T.Shape([new T.Vector2(-d1,0),new T.Vector2(-d0,0),new T.Vector2(-rm,rh)]),m=new T.Mesh(new T.ExtrudeGeometry(sh,{depth:.15,bevelEnabled:false}),wm);m.rotation.y=-Math.PI/2;m.position.set(X(x+.15),y,0);add(m)},y);
 for(const s of[-1,1])for(let i=0;i<N;i++){const l=RL/N,r=RL-(i+.5)*l,d=rm+s*Math.cos(an)*r,yy=y+.13+rh-Math.sin(an)*r;G(t+i*.075,'drop',cx,d,()=>{const g=new T.BoxGeometry(x1-x0+1,.11,l+.12);uv(g,1.6,0,0,(i+.5)*l);const m=new T.Mesh(g,M.roof);m.position.set(X(cx),yy,Z(d));m.rotation.x=s>0?-an-.03:an+.03;add(m)})}
 G(t+N*.08+.05,'drop',cx,rm,()=>{const m=cyl(cx,0,x1-x0+1,rm,.17,C('#b9512c'));m.rotation.z=Math.PI/2;m.position.y=y+rh+.16});
 return{an,rm,y:y+rh}}
// paineis na agua da frente do telhado devolvido por tileRoof
function solar(t,roof,x0,cols,rows){for(let i=0;i<cols*rows;i++){const r=1.3+(i/cols|0)*1.75,x=x0+(i%cols)*1.15+.55,d=roof.rm-Math.cos(roof.an)*r,y=roof.y+.28-Math.sin(roof.an)*r;G(t+i*.05,'drop',x,d,()=>{const m=new T.Mesh(new T.BoxGeometry(1.07,.06,1.65),M.solar);m.position.set(X(x),y,Z(d));m.rotation.x=roof.an;add(m)})}}
// guarda-corpo de vidro
function rail(x0,x1,d0,d1,y,sides){const r=black;const lx=(d)=>{B(x0,x1,y+1,y+1.06,d-.03,d+.03,r);B(x0,x1,y+.06,y+1,d-.01,d+.01,glass);const n=Math.max(1,Math.round((x1-x0)/1.2));for(let i=0;i<=n;i++){const x=mix(x0+.03,x1-.03,i/n);B(x-.025,x+.025,y,y+1,d-.025,d+.025,r)}},ld=x=>{B(x-.03,x+.03,y+1,y+1.06,d0,d1,r);B(x-.01,x+.01,y+.06,y+1,d0,d1,glass);const n=Math.max(1,Math.round((d1-d0)/1.2));for(let i=0;i<=n;i++){const d=mix(d0+.03,d1-.03,i/n);B(x-.025,x+.025,y,y+1,d-.025,d+.025,r)}};if(sides.includes('f'))lx(d0);if(sides.includes('b'))lx(d1);if(sides.includes('l'))ld(x0);if(sides.includes('r'))ld(x1)}
// linhas do lote W x D se desenhando entre t0 e t1 (somem em tOut)
const edges=[];let edgeT=[0,1,1e9];
function lot(w,d,t0,t1,tOut=1e9){const l=C('#ffffff',{emissive:'#ffffff',emissiveIntensity:.25}),a=(w0,w1,d0,d1,ax)=>edges.push([B(w0,w1,0,.1,d0,d1,l,{sh:false}),ax]);a(0,w,0,.12,'x');a(w-.12,w,0,d,'z');a(0,w,d-.12,d,'x');a(0,.12,0,d,'z');edgeT=[t0,t1,tOut]}
function animLot(t){const k=ss((t-edgeT[0])/(edgeT[1]-edgeT[0]));edges.forEach(([m,ax],i)=>{const q=cl(k*4-[0,1,2,3][i]);m.visible=q>0&&t<edgeT[2];m.scale[ax]=Math.max(.001,q)})}
function rainFx(t,a,b){const v=ss((t-a)/.3)*(1-ss((t-b)/.5));rain.visible=v>.01;if(!rain.visible)return;const m=new T.Matrix4();rp.forEach((p,i)=>{m.makeTranslation(p[0],((p[1]-t*17)%14+14)%14,p[2]);rain.setMatrixAt(i,m)});rain.instanceMatrix.needsUpdate=true;rain.material.opacity=.6*v}
// luzes quentes que acendem no entardecer: [[x,y,d],...]
const PL=[];function lamps(l){for(const p of l){const q=new T.PointLight('#ffc27a',0,9,1.6);q.position.set(X(p[0]),p[1],Z(p[2]));S.add(q);PL.push(q)}}
const LAPSE=[];// [t0,t1,voltas] : sol gira rapido = passagem de tempo
function light(t,n=0){let k=1,ang=0;for(const[a,b,v]of LAPSE)if(t>a&&t<b){const u=(t-a)/(b-a);ang=u*v*Math.PI*2;k=.5+.5*Math.cos(ang)}
 const a=t/V.dur;sun.position.set(mix(-13,-20,n)+a*3,mix(30,11,n),mix(4,2,n));if(ang){const r=Math.hypot(sun.position.x,sun.position.y),q=Math.atan2(sun.position.y,sun.position.x);const e=((ang/(Math.PI*2))%1);const h=e<.5?q-e*2*(q-.25):Math.PI-.25-(e-.5)*2*(Math.PI-.25-q);sun.position.x=Math.cos(h)*r;sun.position.y=Math.max(5,Math.sin(h)*r)}
 sun.target.position.set(0,0,-11);if(window.CITY){sun.target.position.set(0,0,-50);sun.position.multiplyScalar(5);sun.position.z-=50}sun.intensity=mix(3.6,2.1,n)*mix(.2,1,k);sun.color.copy(sd).lerp(se,n);hemi.intensity=mix(1.5,1.2,n)*mix(.5,1,k);hemi.color.copy(hd).lerp(he,Math.max(n,1-k));fill.intensity=1.15*mix(.3,1,k);S.background.copy(day).lerp(eve,n);S.fog.color.copy(S.background);sky.material.uniforms.a.value.set('#d4ecf8').lerp(new T.Color('#ffb07a'),n);sky.material.uniforms.b.value.set('#6db6ea').lerp(new T.Color('#5a5aa8'),n);
 const pl=ss((n-.35)/.5);PL.forEach(l=>l.intensity=pl*48)}
// pose padrao de pessoa: 'up' bracos pro alto, 'wave' acena, 'idle', 'point', 'laugh', 'walk'
function pose(p,t,k){const w=Math.sin(t*9);p.la.rotation.set(0,0,-.15);p.ra.rotation.set(0,0,.15);p.ll.rotation.x=p.rl.rotation.x=0;p.h.rotation.set(0,0,Math.sin(t*3)*.05);
 if(k=='up'){p.la.rotation.z=-2.3+w*.15;p.ra.rotation.z=2.3-w*.15}if(k=='wave')p.ra.rotation.z=2.5+w*.3;if(k=='point')p.ra.rotation.set(-1.4,0,.2);if(k=='laugh'){p.ra.rotation.set(-1.7,0,.1);p.la.rotation.set(-.5,0,.4);p.h.rotation.x=-.25+w*.12}if(k=='walk'){p.ll.rotation.x=Math.sin(t*14)*.6;p.rl.rotation.x=-Math.sin(t*14)*.6;p.la.rotation.x=-Math.sin(t*14)*.4;p.ra.rotation.x=Math.sin(t*14)*.4}}
const P0=(p,x,d,r=0,y=0)=>{p.g.position.set(X(x),y,Z(d));p.g.rotation.y=r};
