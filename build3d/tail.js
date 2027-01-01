// fim comum: o episodio define K (camera), LB (etiquetas), BIG (titulos), update(t) e evening(t)
window.EVENTS=()=>({an:AN.map(a=>[a.t,a.style]).filter(a=>a[0]>=0),walls:WL.map(w=>w.b),paint:WL.filter(w=>w.p).map(w=>w.p[0]),lb:LB.map(l=>l[1]),big:BIG.map(b=>b[0]),extra:typeof SOUNDS=='undefined'?[]:SOUNDS});
// PREVIEW=[t0,t1,tCena] (opcional): entre t0 e t1 mostra a cena como estara em tCena (gancho com a obra pronta)
window.draw=tr=>{let t=tr;if(typeof PREVIEW!='undefined'&&tr>=PREVIEW[0]&&tr<PREVIEW[1])t=PREVIEW[2]+(tr-PREVIEW[0]);animG(t);animWalls(t);animLot(t);for(const p of PP){const k=(t-p.t)/.35;p.g.visible=k>0;p.g.scale.setScalar(Math.max(.001,back(k))*p.s)}
 TX.water.offset.set(Math.sin(t*.7)*.06,t*.045);light(t,evening(t));update(t);
 const c=camAt(tr);cam.position.set(X(c[0]),c[1],Z(c[2]));cam.fov=c[6];cam.updateProjectionMatrix();cam.lookAt(X(c[3]),c[4],Z(c[5]));cam.updateMatrixWorld();R.render(S,cam);overlay(tr)};
window.DUR=V.dur;window.SEG=SEG;window.ready=1;
