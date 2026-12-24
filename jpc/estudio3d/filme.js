(async()=>{
const {THREE,scene,cam,ren,F,ROSTER,X,BN,V,C,sm,lerp,clamp,GUARD}=E;
let sd=7;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
const W=1080,H=1920,FPS=30;
const D=window.DUR,T=[];let ac=.12;D.forEach((d,i)=>{T.push(ac);ac+=d+[.12,.15,.1,.12,.1,.12,.12,.25,.12,.9][i]});window.TOTAL=ac;window.INI=T;
const im=async n=>{const i=new Image();i.src='../img/'+n+'.jpg';await i.decode();return i};
const I={rua:await im('rua'),ringue:await im('ringue'),presente:await im('presente')};
for(const[n,f]of[['Anton','Anton-Regular.ttf'],['Bangers','Bangers-Regular.ttf'],['Pop','Poppins-Bold.ttf']]){const q=new FontFace(n,'url('+f+')');await q.load();document.fonts.add(q)}
// estudio: some a jaula, ficam lutadores e luzes
scene.background=null;scene.fog=null;
const keep=new Set([F[0].m.g,F[1].m.g]);scene.children.forEach(o=>{if(!o.isLight&&!keep.has(o)&&!o.isPoints)o.visible=false});E.fx&&0;
E.crowd.step=()=>{};
const sh=new THREE.Mesh(new THREE.PlaneGeometry(14,8),new THREE.ShadowMaterial({opacity:.55}));sh.rotation.x=-Math.PI/2;sh.receiveShadow=true;scene.add(sh);
E.rim.color.set('#22d3ee');E.rim.intensity=2.2;E.rim.position.set(4,3,-4);E.rim2.color.set('#a050ff');E.rim2.intensity=1.9;E.rim2.position.set(-5,3,-2);
ren.setPixelRatio(1);ren.setSize(W,H,false);ren.setClearColor(0,0);
const TRAV={...ROSTER[2],n:'TRAVÃO',skin:'#6d86a8',hair:'#20242c',sh:'#20306e',tr:'#22d3ee',h:1.08,gl:'#2a3bd0',pow:5};
const TROV={...ROSTER[0],n:'TROVÃO',sh:'#7a3cff',tr:'#ffe14f',gl:'#ffb020'};
F[0].set(TROV);F[1].set(TRAV);await new Promise(r=>setTimeout(r,400));
// gorro de Natal
{const g=new THREE.Group(),r=new THREE.MeshStandardMaterial({color:C('#c4121f'),roughness:.8}),w=new THREE.MeshStandardMaterial({color:C('#f5f2ea'),roughness:1});
 const c=new THREE.Mesh(new THREE.ConeGeometry(.071,.17,24,14,true),r);{const p=c.geometry.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i)+.085,k=Math.max(0,y-.035);p.setX(i,p.getX(i)+k*k*6.5);p.setZ(i,p.getZ(i)*1.12-k*k*3);p.setY(i,p.getY(i)-k*k*2.4)}c.geometry.computeVertexNormals()}
 c.position.y=.085;const t=new THREE.Mesh(new THREE.TorusGeometry(.07,.017,12,30),w);t.rotation.x=Math.PI/2;t.scale.y=1.12;const b=new THREE.Mesh(new THREE.SphereGeometry(.02,12,10),w);b.position.set(.118,.124,-.055);g.add(c,t,b);g.traverse(o=>o.castShadow=true);
 const hi=X.names.indexOf('Head'),ti=X.names.indexOf('HeadTop_End'),q=new THREE.Quaternion(X.rq[hi*4],X.rq[hi*4+1],X.rq[hi*4+2],X.rq[hi*4+3]).invert();
 const off=V(X.rp[ti*3]-X.rp[hi*3],X.rp[ti*3+1]-X.rp[hi*3+1],X.rp[ti*3+2]-X.rp[hi*3+2]);window.HOFF=[off.x,off.y,off.z];
 off.y-=.07;off.z-=.052;g.quaternion.copy(q).multiply(new THREE.Quaternion().setFromAxisAngle(V(1,0,0),-.3));g.position.copy(off.applyQuaternion(q));g.scale.set(1.08,1.02,1.12);F[0].m.bones[hi].add(g);window.gorro=g}
let WALK=null;const src0=E.source;
E.setSrc(f=>{if(f.i==0&&WALK!=null){return['w:andar',P=>{const p={...E.IDLE},ph=WALK*Math.PI*2;p.py=p.ty=0;p.hf=.5;
  for(const[k,o]of[['l',0],['r',.5]]){let u=(WALK+o)%1,z,y=.08,pt=0;if(u<.5){z=lerp(.36,-.36,u*2);pt=u>.38?(u-.38)*3:0}else{const v=(u-.5)*2;z=lerp(-.36,.36,sm(v));y=.08+Math.sin(v*Math.PI)*.15;pt=(1-v)*.4}p[k+'fz']=z;p[k+'fy']=y+pt*.12;p[k+'p']=pt;p[k+'fx']=k=='l'?.09:-.09;
   const a=Math.cos(ph+(k=='l'?Math.PI:0));p[k+'hz']=.06+.27*a;p[k+'hy']=.93+.07*Math.max(0,a);p[k+'hx']=(k=='l'?1:-1)*(.27-.03*a);p[k+'e']=.05}
  p.hy=.885+.018*Math.cos(ph*2+Math.PI);p.ty=.13*Math.cos(ph);p.py=-.1*Math.cos(ph);p.tp=.05;p.hp=-.02;E.solverPose(P,p,f.m.S)},.15]}return src0(f)});
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const g=cv.getContext('2d');document.body.appendChild(cv);window.CV=cv;
E.G=Object.assign(E.fresh(),{phase:'fight',mode:'filme',clock:999});F.forEach(f=>{f.reset();f.ctl='x'});
const hp=[100,100],hv=[100,100];
let camX=0,camD=6.6,FEET=1560,zoom=1;
function setcam(x,d,hy=1.1){cam.clearViewOffset();const fov=36;cam.fov=fov;cam.aspect=W/H;cam.updateProjectionMatrix();const s=E.shake;E.shake=Math.max(0,s-.012);
 cam.position.set(x+(Math.random()-.5)*s,hy+(Math.random()-.5)*s,d);cam.rotation.set(0,0,0);cam.updateMatrixWorld();
 // desloca verticalmente: pes em FEET
 const ppm=H/2/Math.tan(fov*Math.PI/360)/d,feet=H/2+hy*ppm;cam.setViewOffset(W,H,0,feet-FEET,W,H);
 E.key.position.set(x+2.2,6,4.5);E.key.target.position.set(x,.6,0);return ppm}
const bg=(i,z,px,py,cx=.5,cy=.55)=>{const s=Math.max(W/i.width,H/i.height)*z,w=i.width*s,h=i.height*s;let x=W*cx-w*px,y=H*cy-h*py;x=clamp(x,W-w,0);y=clamp(y,H-h,0);g.drawImage(i,x,y,w,h)};
const txt=(s,x,y,sz,o={})=>{g.save();g.translate(x,y);if(o.r)g.rotate(o.r);if(o.s)g.scale(o.s,o.s);g.globalAlpha=o.a??1;g.font=`${sz}px ${o.f||'Anton'}`;g.textAlign=o.al||'center';g.textBaseline='middle';g.lineJoin='round';if(o.st!==0){g.strokeStyle=o.sc||'#07040f';g.lineWidth=o.st||sz*.2;g.strokeText(s,0,0)}g.fillStyle=o.c||'#fff';g.fillText(s,0,0);g.restore()};
const pop=u=>u<0?0:u<.12?lerp(1.9,.94,u/.12):u<.2?lerp(.94,1,(u-.12)/.08):1;
// legendas palavra a palavra
const CAP=window.FALAS,KEY=/PC|punhos|vitrine|Zero|porrada|peça|Travão|quinze|travou|Toma|Trovão|pente|Natal|dual|channel|liso|Direto|Chute|gancho|Acabou|dezesseis|cinco/i;
const words=CAP.map((s,i)=>{const w=s.split(' '),L=w.map(x=>x.length+(/[.,!?:]$/.test(x)?5:1.5)),S=L.reduce((a,b)=>a+b);let t=T[i];return w.map((x,j)=>{const o={x,t};t+=L[j]/S*D[i];o.e=t;return o})});
const lines=words.map(ws=>{const o=[];let c=[];ws.forEach(w=>{c.push(w);if(c.map(q=>q.x).join(' ').length>15||/[.!?:]$/.test(w.x)){o.push(c);c=[]}});if(c.length)o.push(c);return o}).flat();
function caption(t,y){const l=lines.find((l,i)=>t>=l[0].t-.03&&t<(lines[i+1]?Math.min(lines[i+1][0].t-.03,l[l.length-1].e+.3):1e9));if(!l)return;let sz=92;g.font=sz+'px Anton';let ws=l.map(w=>g.measureText(w.x.toUpperCase()).width),sp=22,tot=ws.reduce((a,b)=>a+b)+sp*(l.length-1);if(tot>930){const k=930/tot;sz*=k;ws=ws.map(v=>v*k);sp*=k;tot=930}let x=W/2-tot/2;l.forEach((w,i)=>{const on=t>=w.t;txt(w.x.toUpperCase(),x+ws[i]/2,y,sz,{c:on?(KEY.test(w.x)?'#ffe14f':'#fff'):'rgba(255,255,255,.45)',s:on&&t<w.t+.1?1.12:1,st:sz*.22});x+=ws[i]+sp})}
const bar=(x,y,w,h,v,l,dir)=>{g.save();g.transform(1,0,dir*-.25,1,0,0);x+=dir*.25*y;g.fillStyle='#07040fdd';g.fillRect(x-6,y-6,w+12,h+12);g.fillStyle='#fff';const f=(q,c)=>{g.fillStyle=c;const ww=w*q/100;g.fillRect(dir>0?x+w-ww:x,y,ww,h)};f(l,'#ff4fd8');f(v,v<35?'#ff3b3b':v<60?'#ffb020':'#ffe14f');g.fillStyle='#ffffff44';g.fillRect(x,y,w,h*.35);g.restore()};
function hud(t,fps){hv[0]+=(hp[0]-hv[0])*.07;hv[1]+=(hp[1]-hv[1])*.07;bar(70,276,400,38,hp[0],hv[0],1);bar(610,276,400,38,hp[1],hv[1],-1);
 txt('TROVÃO',74,348,46,{al:'left',c:'#ffe14f'});txt('TRAVÃO',1006,348,46,{al:'right',c:'#8fb4ff'});txt('VS',540,296,58,{f:'Bangers',c:'#ff4fd8'});
 txt(fps[0],540,372,38,{f:'Pop',c:fps[1]})}
const flashes=[],hits=[];window.EV=[];
const imp0=(tt,s,x,y,c)=>{hits.push({t:tt,s,x,y,c});window.EV.push(tt)};
// neve de confete / particulas
const P=[...Array(90)].map(()=>({x:Math.random()*W,y:Math.random()*H,v:60+Math.random()*160,s:3+Math.random()*7,p:Math.random()*6}));
const snow=(t,a,cols)=>{g.save();g.globalAlpha=a;P.forEach((p,i)=>{g.fillStyle=cols[i%cols.length];const y=(p.y+t*p.v)%H,x=p.x+Math.sin(t*1.5+p.p)*30;g.fillRect(x,y,p.s,p.s*(cols.length>1?1.7:1))});g.restore()};
const fight0=()=>{F[0].x=-.95;F[0].z=0;F[1].place(.95,0,F[0]);F[0].place(-.95,0,F[1]);F.forEach(f=>{f.st='free';f.act=null})};
const done=new Set,once=(k,c,f)=>{if(c&&!done.has(k)){done.add(k);f()}};
let gdt=0,freeze=null;
const paint3d=(al=1)=>{ren.render(scene,cam);const c=ren.domElement;g.save();g.translate(0,2*FEET);g.scale(1,-1);g.globalAlpha=.2*al;g.filter='blur(7px)';g.drawImage(c,0,0);g.restore();g.globalAlpha=al;g.drawImage(c,0,0);g.globalAlpha=1};
const vig=()=>{const v=g.createRadialGradient(540,980,560,540,980,1250);v.addColorStop(0,'#0000');v.addColorStop(1,'#000b');g.fillStyle=v;g.fillRect(0,0,W,H);const q=g.createLinearGradient(0,200,0,760);q.addColorStop(0,'#07040f99');q.addColorStop(.6,'#07040f40');q.addColorStop(1,'#07040f00');g.fillStyle=q;g.fillRect(0,0,W,760)};
const ram=(x,y,w,r,a)=>{g.save();g.globalCompositeOperation='screen';g.globalAlpha=a;g.translate(x,y);g.rotate(r);g.drawImage(I.presente,215,430,480,265,-w/2,-w*.276,w,w*.552);g.restore()};
const ic=[(q)=>{q.fillRect(-34,-14,68,24);for(let i=0;i<6;i++)q.fillRect(-30+i*11,13,6,7)},q=>{q.strokeRect(-24,-24,48,48);q.fillRect(-12,-12,24,24);for(let i=-1;i<2;i++){q.fillRect(i*15-2,-34,5,9);q.fillRect(i*15-2,25,5,9);q.fillRect(-34,i*15-2,9,5);q.fillRect(25,i*15-2,9,5)}},q=>{q.strokeRect(-30,-32,60,64);q.fillRect(-18,-20,20,20);q.fillRect(8,-22,5,40);q.fillRect(17,-22,5,40);q.fillRect(-20,10,24,8)},q=>{q.strokeRect(-36,-20,72,38);for(const x of[-17,17]){q.beginPath();q.arc(x,-1,12,0,7);q.stroke()}},q=>{q.strokeRect(-32,-22,64,44);q.fillRect(-20,-10,30,6);q.fillRect(-20,2,40,6)},q=>{q.strokeRect(-28,-26,56,52);q.beginPath();q.arc(0,0,17,0,7);q.stroke();q.fillRect(-3,-12,6,24)}],inm=['MEMÓRIA','PROCESSADOR','PLACA-MÃE','PLACA DE VÍDEO','SSD','FONTE'];
window.quadro=function(n){
 sd=n*7919+11;const t=n/FPS,dt=1/FPS;let s=0;while(s<9&&t>=T[s+1]-.06)s++;const u=t-T[s];
 g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.filter='none';
 const a=F[0],b=F[1];
 if(s==0){ // andando na rua
  b.m.g.visible=false;gorro.visible=true;WALK=(t*1.02)%1;a.x=lerp(-3.4,.1,clamp(t/(T[1]+.1),0,1));a.z=0;a.yaw=Math.PI/2-.35;a.act=null;E.time=t;E.pose(a,dt);
  const k=t/T[1];setcam(a.x*.82-.0,lerp(5.0,5.6,k));bg(I.rua,1.28,lerp(.18,.56,k),.55,.5,.55);paint3d();vig();snow(t*.5,.5,['#fff']);
 }else if(s==1){ // parado na vitrine
  once('p',1,()=>{a.x=-.42;a.z=0;a.act=null});WALK=null;E.G.phase='intro';a.yaw=lerp(Math.PI/2-.35,Math.PI*.86,sm(clamp(u/.5,0,1)));E.time=t;E.pose(a,dt);const k=sm(clamp(u/D[1],0,1));setcam(.12,lerp(5.6,5.0,k));bg(I.rua,lerp(1.28,1.62,k),lerp(.56,.62,k),lerp(.55,.46,k),.62,lerp(.55,.5,k));
  // brilho da vitrine pulsando
  paint3d();vig();snow(t*.5,.5,['#fff']);
  const z=words[1].find(w=>/Zero/.test(w.x)).t;if(t>z)txt('SALDO: R$ 0,00',540,1370,110,{f:'Bangers',c:'#ff3b3b',r:-.06,s:pop(t-z)});
 }else if(s==9){}
 if(s>=2&&s<=7){
  b.m.g.visible=true;E.G.phase='fight';WALK=null;gorro.visible=s<3;
  once('arena',1,()=>{fight0();a.plant();b.plant()});
  // coreografia
  const at=(k,tt,f)=>once(k,t>=tt,f),A=(k,tt,f,l,d)=>at(k,tt,()=>{f.act=null;f.dg=null;E.strike(f,l,d);});
  const t5=T[4],t6=T[5],t7=T[6],t8=T[7];
  let g2=dt;
  A('j0',t5+.08,a,'hL','tap');
  const fz=t>t5+.32&&t<t5+1.5;if(fz)g2=0;
  A('s1',t5+1.52,b,'hR','tap');A('s2',t5+2.02,b,'hL','side');A('s3',t5+2.56,b,'hR','up');
  at('i1',t5+1.76,()=>{hp[0]=66;imp0(t,'TOMA!',330,820,'#8fb4ff')});at('i2',t5+2.28,()=>{hp[0]=38;imp0(t,'TOMA!',420,980,'#8fb4ff')});at('i3',t5+2.82,()=>{hp[0]=6;imp0(t,'TOMA!',340,760,'#ff4fd8')});
  at('ko1',t5+2.9,()=>{a.act=null;a.st='ko';a.px=-1.2;E.shake=.12});
  at('up',t7+.02,()=>{a.st='free';a.act={k:'getup',t:0,d:.95,sp:1};a.plant()});
  at('pw',t7+1.7,()=>{hp[0]=100;E.shake=.08;window.EV.push(['pw',t]);b.act=null});
  A('d1',t8+.93,a,'hR','tap');at('e1',t8+1.14,()=>{hp[1]=62;imp0(t,'POW!',700,760,'#ffe14f')});
  A('d2',t8+1.42,a,'lR','up');at('e2',t8+1.8,()=>{hp[1]=26;imp0(t,'CRÁÁÁ!',720,800,'#22d3ee')});
  A('d3',t8+2.5,a,'hL','side');at('e3',t8+2.74,()=>{hp[1]=0;imp0(t,'',700,800,'#fff');b.act=null;b.st='ko';b.px=2.4;E.shake=.2});
  if(t>t8+2.74&&t<t8+3.5)g2*=.38;
  at('win',t8+3.45,()=>{a.st='win';a.act=null});
  F.forEach(f=>{for(const k in f.hp)f.hp[k]=100;f.sta=100;f.stun=0});
  E.slow=1;const sub=2;if(s>=4||s<4){for(let i=0;i<sub;i++){if(E.stop>0){E.stop-=dt/sub;E.step(g2/sub*.12)}else E.step(g2/sub)}}
  E.fx.step?.(g2);
  // camera
  let mx=(a.x+b.x)/2,d=5.35,zz=1.06;
  if(s==2){mx=lerp(-.9,-.72,u/2);d=lerp(4.3,3.8,u/2.6);zz=1.4}
  else if(s==3){const k=sm(clamp((u-.75)/.35,0,1));mx=lerp(-.72,.82,k);d=u<2.6?3.9:lerp(3.9,5.35,sm(clamp((u-2.6)/.6,0,1)));if(u>2.6)mx=lerp(.82,0,sm(clamp((u-2.6)/.6,0,1)));zz=lerp(1.4,1.06,clamp((u-2.6)/.6,0,1))}
  else if(s==5){const k=sm(clamp((u-.4)/.8,0,1));mx=lerp(mx,a.x-.1,k*.75);d=lerp(5.35,4.9,k);zz=lerp(1.06,1.2,k)}
  else if(s==6){const k=sm(clamp(u/.9,0,1));mx=lerp(lerp(mx,a.x-.1,.75),a.x+.1,k);d=lerp(4.9,5.0,k);zz=1.2;if(u>2.7){const q=sm(clamp((u-2.7)/.5,0,1));mx=lerp(mx,(a.x+b.x)/2,q);d=lerp(d,5.35,q);zz=lerp(1.2,1.06,q)}}
  else if(s==7&&t>t8+3.4){const q=sm(clamp((t-t8-3.4)/.4,0,1));mx=lerp(mx,a.x+.25,q);d=lerp(5.35,6.0,q);zz=lerp(1.06,1.2,q)}
  camX+=(mx-camX)*(s==2&&u<.1?1:.35);camD+=(d-camD)*(s==2&&u<.1?1:.35);zoom+=(zz-zoom)*.35;FEET+=((s==2||s==3&&u<2.6?1900:1640)-FEET)*(s==2&&u<.1?1:.3);
  const bx=.5+clamp(camX*.09,-.14,.14);
  if(t<t5+1.5&&fz&&!freeze&&0);
  setcam(camX,camD);bg(I.ringue,zoom,bx,.56,.5,.56);
  if(s==6&&u>1.5||s==7){ // aura do dual channel
   const k=s==6?clamp((u-1.5)/.3,0,1):clamp(1-(t-t8-3.3)/.4,0,1),ppm=H/2/Math.tan(18*Math.PI/180)/camD,ax=540+(a.x-camX)*ppm;const q=g.createRadialGradient(ax,1120,40,ax,1120,560);q.addColorStop(0,`rgba(160,80,255,${.75*k})`);q.addColorStop(.5,`rgba(34,211,238,${.3*k})`);q.addColorStop(1,'#0000');g.globalCompositeOperation='screen';g.fillStyle=q;g.fillRect(0,300,W,1500);g.globalCompositeOperation='source-over'}
  paint3d();vig();
  if(fz){ // travou
   const q=(n*7)%5;const c=document.createElement('canvas');c.width=W;c.height=H;c.getContext('2d').drawImage(cv,0,0);for(let i=0;i<9;i++){const y=(i*263+((n/3|0)*97))%H,h=30+(i*53)%90;g.drawImage(c,0,y,W,h,((i*37+(n/3|0)*61)%130)-65,y,W,h)}
   g.globalCompositeOperation='screen';g.globalAlpha=.35;g.drawImage(c,14,0);g.globalCompositeOperation='source-over';g.globalAlpha=1;g.fillStyle='#07040f55';g.fillRect(0,0,W,H);
   for(let i=0;i<10;i++){const r=i*Math.PI/5+Math.floor(t*10)*Math.PI/5;g.fillStyle=`rgba(255,255,255,${.12+i*.085})`;g.beginPath();g.arc(540+Math.cos(r)*105,1010+Math.sin(r)*105,19,0,7);g.fill()}txt('CARREGANDO...',540,1210,64,{f:'Pop'})}
  hits.forEach(h=>{const q=t-h.t;if(q<.09){g.fillStyle=`rgba(255,255,255,${.55-q*5})`;g.fillRect(0,0,W,H)}if(q>=0&&q<.5&&h.s)txt(h.s,h.x,h.y-q*60,170,{f:'Bangers',c:h.c,r:-.12,s:pop(q)*1,a:q>.35?1-(q-.35)/.15:1})});
  if(s>=3&&!(s==3&&u<2.6))hud(t,t<t7+1.7?['FPS: TRAVANDO','#ff5b5b']:['FPS: LISINHO','#5bffa0']);
  if(s==2){txt('DO ZERO AO',540,1300,96,{f:'Anton',s:pop(u-.1)});txt('PC GAMER',540,1445,140,{c:'#ffe14f',s:pop(u-.25)});if(u>.45){g.fillStyle='#ff4fd8';g.fillRect(320,1530,440,66);txt('EPISÓDIO 1: A RUA',540,1563,42,{f:'Pop',st:0})}}
  if(s==3&&u>.95&&u<2.75){const k=sm(clamp((u-.95)/.2,0,1));g.save();g.translate((1-k)*900,0);g.fillStyle='#2a3bd0ee';g.beginPath();g.moveTo(150,1330);g.lineTo(1080,1290);g.lineTo(1080,1510);g.lineTo(90,1550);g.fill();txt('TRAVÃO',620,1385,150,{f:'Bangers',r:-.04});txt('Golpe especial: congelar a tela',615,1490,42,{f:'Pop',r:-.04,st:8,c:'#ffe14f'});g.restore()}
  if(s==3&&u>3.25)txt('LUTEM!',540,1010,230,{f:'Bangers',c:'#ffe14f',s:pop(u-3.25),r:-.05});
  if(s==5&&u>1.0){const k=pop(u-1.0);ram(540,1290,430*Math.min(1.2,k),-.0,1);txt('1 PENTE SÓ',540,1440,104,{c:'#ff5b5b',s:k})}
  if(s==6){const q=u-1.35;if(q>0&&q<.42){const e=sm(clamp(q/.4,0,1));ram(lerp(-100,430,e),lerp(700,1100,e),420,lerp(-1.5,0,e),1);ram(lerp(1180,500,e),lerp(700,1150,e),420,lerp(1.5,0,e),1)}if(u>1.7&&u<1.85){g.fillStyle=`rgba(200,160,255,${.9-(u-1.7)*6})`;g.fillRect(0,0,W,H)}if(u>1.85)txt('DUAL CHANNEL!',540,1420,150,{f:'Bangers',c:'#22d3ee',s:pop(u-1.85),r:-.05})}
  if(s==7&&t>t8+2.8)txt('K.O.',540,1330,320,{f:'Bangers',c:'#ff3b3b',s:pop(t-t8-2.8),r:-.06,st:46});
 }
 if(s==8){const k=u/3.5;bg(I.presente,1.02+.16*sm(clamp(k,0,1)),.5,.42,.5,.42);snow(t,.9,['#ffe14f','#ff4fd8','#22d3ee','#fff']);const q=g.createLinearGradient(0,200,0,560);q.addColorStop(0,'#07040fcc');q.addColorStop(1,'#07040f00');g.fillStyle=q;g.fillRect(0,0,W,560);if(u<.12){g.fillStyle=`rgba(255,240,200,${1-u*8})`;g.fillRect(0,0,W,H)}
  txt('ITEM RARO!',540,1335,120,{f:'Bangers',c:'#ffe14f',s:pop(u-.2),r:-.04});if(u>1.4)txt('16 GB (2 x 8 GB)',540,1480,84,{s:pop(u-1.4),c:'#22d3ee'})}
 if(s==9){once('fim',1,()=>{a.st='win';a.act=null;a.sT=0;a.x=0;a.z=0;a.yaw=.25});b.m.g.visible=false;gorro.visible=true;E.time=t;a.yaw=.25;FEET=1700;E.pose(a,dt);setcam(0,5.6);bg(I.ringue,1.15,.52,.55,.5,.55);paint3d();vig();snow(t,.8,['#ffe14f','#ff4fd8','#22d3ee','#fff']);
  // mochila de pecas
  g.fillStyle='#07040fe6';g.beginPath();g.roundRect(70,1190,940,330,34);g.fill();g.strokeStyle='#8b5cff';g.lineWidth=5;g.stroke();
  for(let i=0;i<6;i++){const x=70+94+i*150.5,on=i==0&&u>.25;g.save();g.translate(x,1315);const sc=i==0&&u>.25?pop(u-.25):1;g.scale(sc,sc);g.fillStyle=on?'#3c1c8c':'#191326';g.beginPath();g.roundRect(-62,-62,124,124,18);g.fill();g.lineWidth=on?6:3;g.strokeStyle=on?'#ffe14f':'#4a3f66';g.stroke();g.fillStyle=g.strokeStyle=on?'#ffe14f':'#6b5f8c';g.lineWidth=5;ic[i](g);g.restore();const w=inm[i].split(' ');txt(on?'OK':'?',x,1402,34,{f:'Pop',st:0,c:on?'#5bffa0':'#8a7fb0'})}
  txt('PEÇAS DO PC: 1 DE 6',540,1470,56,{c:'#fff',st:0});
  if(u>1.1)txt('QUAL VEM AGORA?',540,1120,120,{f:'Bangers',c:'#ffe14f',s:pop(u-1.1),r:-.03});
 }
 caption(t,s==9?510:s>=3&&!(s==3&&u<2.6)&&s!=8?500:440);
 txt('@harmony_computer',540,1880,34,{f:'Pop',a:.75,st:8});
};
window.PRONTO=1})().catch(e=>{window.ERRO=e.stack});
