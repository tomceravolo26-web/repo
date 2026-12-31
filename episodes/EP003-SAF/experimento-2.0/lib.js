import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
export { THREE, RoomEnvironment, RoundedBoxGeometry };
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lerp=(a,b,k)=>a+(b-a)*k;
export const E={io:x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,o:x=>1-Math.pow(1-x,3),i:x=>x*x*x,l:x=>x,oq:x=>1-Math.pow(1-x,5),
  back:x=>1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2),s:x=>x*x*(3-2*x)};
export const seg=(t,a,b,e=E.io)=>e(clamp((t-a)/(b-a)));
export const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
export const C={azul:'#1B4FC4',verm:'#D3202B',verde:'#0E6B45',ouro:'#E9B949',giz:'#F2EFE6',viol:'#6A2C91',noite:'#07130E'};
export function cv(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');f(g,w,h);return c}
export function tex(c,srgb=true){const t=new THREE.CanvasTexture(c);if(srgb)t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t}
/* ---------- camisa 3D (malha inflada a partir da silhueta) ---------- */
function silh(g,S,neck){const p=(x,y)=>[S*(.5+x*.47),S*(.5-y*.47)];const M=(x,y)=>g.moveTo(...p(x,y)),L=(x,y)=>g.lineTo(...p(x,y)),Q=(a,b,x,y)=>g.quadraticCurveTo(...p(a,b),...p(x,y));
  g.beginPath();M(-.23,.88);Q(-.45,.83,-.64,.72);Q(-.86,.5,-1.02,.16);Q(-.88,.05,-.7,.0);Q(-.62,.2,-.55,.33);Q(-.53,-.3,-.57,-.9);Q(0,-1.02,.57,-.9);Q(.53,-.3,.55,.33);Q(.62,.2,.7,.0);Q(.88,.05,1.02,.16);Q(.86,.5,.64,.72);Q(.45,.83,.23,.88);
  if(neck>.75){Q(0,neck,-.23,.88)}else{L(0,neck);L(-.23,.88)}g.closePath()}
let SH=null;
function shirtParts(){ if(SH)return SH; const S=1024,N=256;
  const mk=neck=>cv(S,S,g=>{silh(g,S,neck);g.fillStyle='#fff';g.fill()});
  const front=mk(.6),back=mk(.8);
  const small=cv(N,N,g=>{silh(g,N,.8);g.fillStyle='#fff';g.fillRect(0,0,0,0);g.fill()}).getContext('2d').getImageData(0,0,N,N).data;
  // transformada de distância (2 passadas)
  const D=new Float32Array(N*N);for(let i=0;i<N*N;i++)D[i]=small[i*4+3]>127?1e3:0;
  const g=(x,y)=>x<0||y<0||x>=N||y>=N?0:D[y*N+x];
  for(let y=0;y<N;y++)for(let x=0;x<N;x++)D[y*N+x]=Math.min(D[y*N+x],g(x-1,y)+1,g(x,y-1)+1,g(x-1,y-1)+1.414,g(x+1,y-1)+1.414);
  for(let y=N-1;y>=0;y--)for(let x=N-1;x>=0;x--)D[y*N+x]=Math.min(D[y*N+x],g(x+1,y)+1,g(x,y+1)+1,g(x+1,y+1)+1.414,g(x-1,y+1)+1.414);
  for(let q=0;q<3;q++){const Q=D.slice();for(let y=1;y<N-1;y++)for(let x=1;x<N-1;x++){if(D[y*N+x]<=0)continue;let a=0;for(let j=-1;j<2;j++)for(let i=-1;i<2;i++)a+=Q[(y+j)*N+x+i];D[y*N+x]=a/9}}
  const H=(u,v)=>{const x=clamp(u*N-.5,0,N-1.01),y=clamp((1-v)*N-.5,0,N-1.01),i=x|0,j=y|0,a=x-i,b=y-j;
    const d=(D[j*N+i]*(1-a)+D[j*N+i+1]*a)*(1-b)+(D[(j+1)*N+i]*(1-a)+D[(j+1)*N+i+1]*a)*b;const k=clamp(d/(N*.2));return Math.sqrt(1-(1-k)*(1-k))};
  const folds=(x,y)=>.018*Math.sin(x*9+y*5+1.3*Math.sin(y*4))*clamp(1-Math.abs(y+.1))+.014*Math.sin(y*11-x*6+2*Math.sin(x*3))+.02*Math.sin((x*x*7+y*3.2))*.8;
  const geo=sgn=>{const G=new THREE.PlaneGeometry(2.13,2.13,190,190),p=G.attributes.position,uv=G.attributes.uv;
    for(let i=0;i<p.count;i++){const h=H(uv.getX(i),uv.getY(i));p.setZ(i,sgn*(h*.27+h*folds(p.getX(i),p.getY(i))))}
    if(sgn<0){const ix=G.index;for(let i=0;i<ix.count;i+=3){const a=ix.getX(i);ix.setX(i,ix.getX(i+2));ix.setX(i+2,a)}}G.computeVertexNormals();return G};
  const r=rng(5);
  const shade=(m)=>cv(S,S,(g)=>{g.drawImage(m,0,0);g.globalCompositeOperation='source-atop';g.fillStyle='#e9e9e9';g.fillRect(0,0,S,S);
    g.filter='blur(16px)';for(let i=0;i<46;i++){g.strokeStyle=r()>.5?'rgba(255,255,255,.4)':'rgba(60,60,70,.3)';g.lineWidth=8+r()*22;const x=S*(.27+r()*.46),y=S*(.25+r()*.65);g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+(r()-.5)*150,y+(r()-.5)*110,x+(r()-.5)*260,y+90+r()*150);g.stroke()}g.filter='none';
    for(let i=0;i<S;i+=6){g.fillStyle='rgba(0,0,0,.02)';g.fillRect(i,0,2,S);g.fillRect(0,i,S,2)}});
  const trim=cv(S,S,g=>{g.fillStyle='#000';g.fillRect(0,0,S,S);g.save();silh(g,S,.6);g.clip();const p=(x,y)=>[S*(.5+x*.47),S*(.5-y*.47)];
    g.strokeStyle='#f00';g.lineWidth=46;g.lineJoin='round';g.beginPath();g.moveTo(...p(-.25,.9));g.lineTo(...p(0,.59));g.lineTo(...p(.25,.9));g.stroke();
    g.lineWidth=34;for(const s of[-1,1]){g.beginPath();g.moveTo(...p(s*1.0,.2));g.quadraticCurveTo(...p(s*.86,.1),...p(s*.69,.045));g.stroke();g.lineWidth=20;g.beginPath();g.moveTo(...p(s*.53,.3));g.quadraticCurveTo(...p(s*.5,-.3),...p(s*.54,-.95));g.stroke();g.lineWidth=34}
    g.restore();
    const [cx,cy]=p(.27,.34);g.fillStyle='#0f0';const k=46;g.beginPath();g.moveTo(cx-k,cy-k);g.quadraticCurveTo(cx,cy-k*1.35,cx+k,cy-k);g.quadraticCurveTo(cx+k*1.05,cy+k*.6,cx,cy+k*1.35);g.quadraticCurveTo(cx-k*1.05,cy+k*.6,cx-k,cy-k);g.fill();
    g.strokeStyle='#000';g.lineWidth=7;g.beginPath();g.arc(cx,cy-2,20,0,7);g.stroke();for(let i=0;i<5;i++){const a=i*1.2566-1.57;g.beginPath();g.moveTo(cx+Math.cos(a)*8,cy-2+Math.sin(a)*8);g.lineTo(cx+Math.cos(a)*20,cy-2+Math.sin(a)*20);g.stroke()}});
  return SH={gf:geo(1),gb:geo(-1),mf:tex(shade(front)),mb:tex(shade(back)),trim:tex(trim,false)}}
export function makeShirt(a,b=a,sa=C.giz,sb=sa){const P=shirtParts(),U={cA:{value:new THREE.Color(a)},cB:{value:new THREE.Color(b)},sA:{value:new THREE.Color(sa)},sB:{value:new THREE.Color(sb)},wipe:{value:2},glow:{value:0},trimT:{value:P.trim}};
  const mat=(map,isBack)=>{const m=new THREE.MeshPhysicalMaterial({map,alphaTest:.5,alphaToCoverage:true,roughness:.62,sheen:.12,sheenRoughness:.4,sheenColor:new THREE.Color('#ffffff'),bumpMap:map,bumpScale:1.1,side:isBack?THREE.DoubleSide:THREE.FrontSide,envMapIntensity:.55});
    m.onBeforeCompile=s=>{Object.assign(s.uniforms,U);s.fragmentShader='uniform vec3 cA,cB,sA,sB;uniform float wipe,glow;uniform sampler2D trimT;float gW;\n'+s.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
      float ww=vMapUv.y+.025*sin(vMapUv.x*16.+wipe*9.);gW=smoothstep(wipe-.012,wipe+.012,ww);vec3 tr=${isBack?'vec3(0.)':'texture2D(trimT,vMapUv).rgb'};
      vec3 jj=mix(mix(cA,cB,gW),mix(sA,sB,gW),tr.r);jj=mix(jj,vec3(.86,.6,.17),tr.g);diffuseColor.rgb*=jj*jj*.35+jj*.62;`)
      .replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>
      totalEmissiveRadiance+=glow*vec3(1.,.82,.5)*exp(-abs(vMapUv.y+.025*sin(vMapUv.x*16.+wipe*9.)-wipe)*42.);`)};return m};
  const g=new THREE.Group(),f=new THREE.Mesh(P.gf,mat(P.mf,false)),k=new THREE.Mesh(P.gb,mat(P.mb,true));f.castShadow=k.castShadow=true;g.add(f,k);g.U=U;return g}
/* ---------- torcida instanciada ---------- */
export function makeCrowd(rows,cols,{dx=.52,dz=.62,dy=.36,seed=3}={}){const n=rows*cols,r=rng(seed),g=new THREE.Group();
  const U={cA:{value:new THREE.Color(C.azul)},cB:{value:new THREE.Color(C.verm)},rad:{value:-1},rnd:{value:-1},time:{value:0},amp:{value:.06},arm:{value:.35}};
  const body=new THREE.CapsuleGeometry(.17,.3,3,8),head=new THREE.SphereGeometry(.115,10,8),card=new THREE.BoxGeometry(.4,.3,.02);
  const patch=(m,kind)=>{m.onBeforeCompile=s=>{Object.assign(s.uniforms,U);s.vertexShader='attribute vec2 aS;uniform float rad,rnd,time,amp,arm;varying float vM,vU;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
     vec3 ip=instanceMatrix[3].xyz;float ph=aS.x*6.283;transformed.y+=amp*abs(sin(time*5.+ph));
     ${kind==='card'?'float up=step(1.-arm,aS.y);transformed*=max(up,.0001);transformed.y+=up*.05*sin(time*7.+ph);':''}
     float dd=length(vec2(ip.x,(ip.y-2.5)*1.2));vM=max(1.-smoothstep(rad-.5,rad+.3,dd),1.-smoothstep(rnd-.02,rnd+.02,aS.x));vU=aS.y;`);
     s.fragmentShader='uniform vec3 cA,cB;varying float vM,vU;\n'+s.fragmentShader.replace('#include <color_fragment>',kind==='head'?'#include <color_fragment>':`#include <color_fragment>
     vec3 jc=mix(cA,cB,vM);jc=mix(jc,vec3(.9),${kind==='card'?'0.':'step(.86,fract(vU*7.))*.75'});diffuseColor.rgb=jc*(.75+.35*fract(vU*13.));`)};return m};
  const mats=[patch(new THREE.MeshStandardMaterial({roughness:.85}),'body'),patch(new THREE.MeshStandardMaterial({roughness:.7}),'head'),patch(new THREE.MeshStandardMaterial({roughness:.6}),'card')];
  const aS=new Float32Array(n*2);for(let i=0;i<n*2;i++)aS[i]=r();
  const ms=[body,head,card].map((G,k)=>{G.setAttribute('aS',new THREE.InstancedBufferAttribute(aS,2));const m=new THREE.InstancedMesh(G,mats[k],n);m.frustumCulled=false;return m});
  const M=new THREE.Matrix4(),q=new THREE.Quaternion(),e=new THREE.Euler(),sk=['#f1c9a5','#c98d62','#8d5a3b','#5e3a26','#e0ac82'].map(c=>new THREE.Color(c));
  let i=0;for(let a=0;a<rows;a++)for(let b=0;b<cols;b++){const x=(b-(cols-1)/2)*dx+(r()-.5)*.14+(a%2)*dx/2,y=a*dy+(r()-.5)*.06,z=-a*dz;e.set(0,(r()-.5)*.6,(r()-.5)*.12);q.setFromEuler(e);const s=.92+r()*.2,sv=new THREE.Vector3(s,s,s);
    ms[0].setMatrixAt(i,M.compose(new THREE.Vector3(x,y,z),q,sv));ms[1].setMatrixAt(i,M.compose(new THREE.Vector3(x,y+.43,z+.02),q,sv));ms[1].setColorAt(i,sk[r()*5|0]);ms[2].setMatrixAt(i,M.compose(new THREE.Vector3(x,y+.72,z+.1),q,sv));i++}
  ms.forEach(m=>g.add(m));
  const steps=new THREE.InstancedMesh(new THREE.BoxGeometry(cols*dx+2,dy,dz),new THREE.MeshStandardMaterial({color:'#1b2a22',roughness:.95}),rows);for(let a=0;a<rows;a++)steps.setMatrixAt(a,M.makeTranslation(0,a*dy-.55,-a*dz));g.add(steps);g.U=U;return g}
/* ---------- objetos ---------- */
export const shieldShape=(k=1)=>{const s=new THREE.Shape();s.moveTo(-.8*k,.8*k);s.quadraticCurveTo(0,1.05*k,.8*k,.8*k);s.quadraticCurveTo(.88*k,-.35*k,0,-1.1*k);s.quadraticCurveTo(-.88*k,-.35*k,-.8*k,.8*k);return s};
export function makeShield(A,B){const g=new THREE.Group(),ex=(s,d,b=.03)=>new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelSize:b,bevelThickness:b,bevelSegments:4,curveSegments:32});
  const gold=new THREE.MeshStandardMaterial({color:'#d9a63c',metalness:.95,roughness:.28});const rim=new THREE.Mesh(ex(shieldShape(1),.12),gold);rim.position.z=-.06;g.add(rim);
  const face=(c,z,ry,em)=>{const h=new THREE.Group();h.rotation.y=ry;const m=new THREE.Mesh(ex(shieldShape(.86),.05,.02),new THREE.MeshPhysicalMaterial({color:new THREE.Color(c).multiplyScalar(.6),roughness:.45,clearcoat:.35,clearcoatRoughness:.3}));m.position.z=z;h.add(m);em.position.z=z+.08;h.add(em);g.add(h)};
  const w=new THREE.MeshStandardMaterial({color:'#f5f2ea',roughness:.4});
  const e1=new THREE.Group();{const s=new THREE.Shape();for(let i=0;i<10;i++){const a=i*Math.PI/5+Math.PI/2,r=i%2?.2:.46;s[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}e1.add(new THREE.Mesh(ex(s,.05,.015),w))}
  const e2=new THREE.Group();{for(const y of[.26,-.02,-.3]){for(const q of[-1,1]){const b=new THREE.Mesh(new RoundedBoxGeometry(.5,.14,.09,3,.03),w);b.position.set(q*.19,y,0);b.rotation.z=q*.55;e2.add(b)}}}
  face(A,.05,0,e1);face(B,.05,Math.PI,e2);g.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true});return g}
export function plate(txt,{w=3,h=.62,bg='#10261c',fg=C.giz,sub='',font='800 118px Mont',pw=1200}={}){const ph=Math.round(pw*h/w);return tex(cv(pw,ph,(g)=>{g.fillStyle=bg;g.fillRect(0,0,pw,ph);g.strokeStyle='rgba(255,255,255,.25)';g.lineWidth=5;g.strokeRect(16,16,pw-32,ph-32);g.fillStyle=fg;g.textAlign='center';g.textBaseline='middle';g.font=font;let k=1;const m=g.measureText(txt).width;if(m>pw-110){k=(pw-110)/m}g.save();g.translate(pw/2,ph/2+6);g.scale(k,k);g.fillText(txt,0,0);g.restore()}))}
export function flipBox(t1,t2,w=3,h=.62,d=.16){const side=new THREE.MeshStandardMaterial({color:'#caa04a',metalness:.9,roughness:.35}),m=t=>new THREE.MeshStandardMaterial({map:t,color:'#a8a8a8',roughness:.75,envMapIntensity:.3});t2.center.set(.5,.5);t2.rotation=Math.PI;
  const x=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),[side,side,side,side,m(t1),m(t2)]);x.castShadow=true;return x}
export function makeStadium(seat='#2a5bd0'){const g=new THREE.Group(),std=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.7,...o});
  const L=(pts,c,o)=>{const m=new THREE.Mesh(new THREE.LatheGeometry(pts.map(p=>new THREE.Vector2(...p)),72),std(c,{side:THREE.DoubleSide,...o}));m.castShadow=m.receiveShadow=true;g.add(m);return m};
  g.seat=L([[1.02,.06],[1.2,.16],[1.2,.2],[1.62,.52]],seat);L([[1.62,.52],[1.74,.55],[1.76,0]],'#d8d4c6');const roof=L([[1.3,.7],[1.8,.78],[1.8,.74],[1.3,.67]],'#f2efe6',{roughness:.4});
  for(let i=0;i<26;i++){const a=i/26*6.283,m=new THREE.Mesh(new THREE.BoxGeometry(.05,.78,.05),std('#b9b4a4'));m.position.set(Math.cos(a)*1.76,.39,Math.sin(a)*1.76);g.add(m)}
  const base=new THREE.Mesh(new THREE.CylinderGeometry(1.95,2.02,.08,72),std('#20382c'));base.position.y=-.03;base.receiveShadow=true;g.add(base);
  const pt=tex(cv(512,512,q=>{for(let i=0;i<10;i++){q.fillStyle=i%2?'#2f8f4e':'#277a42';q.fillRect(0,i*51.2,512,52)}q.strokeStyle='#fff';q.lineWidth=7;q.strokeRect(70,40,372,432);q.beginPath();q.moveTo(70,256);q.lineTo(442,256);q.stroke();q.beginPath();q.arc(256,256,56,0,7);q.stroke();q.strokeRect(160,40,192,78);q.strokeRect(160,394,192,78)}));
  const pitch=new THREE.Mesh(new THREE.CircleGeometry(1.08,60),new THREE.MeshStandardMaterial({map:pt,roughness:.9}));pitch.rotation.x=-Math.PI/2;pitch.position.y=.06;pitch.receiveShadow=true;g.add(pitch);
  for(const[x,z]of[[1,1],[-1,1],[1,-1],[-1,-1]]){const p=new THREE.Mesh(new THREE.CylinderGeometry(.025,.035,1.35),std('#cfcabb'));p.position.set(x*1.38,.67,z*1.38);const l=new THREE.Mesh(new THREE.BoxGeometry(.3,.2,.06),new THREE.MeshStandardMaterial({color:'#fff',emissive:'#fff3cf',emissiveIntensity:2.4}));l.position.set(x*1.38,1.38,z*1.38);l.lookAt(0,0,0);g.add(p,l)}
  g.scale.set(1,1,1.22);return g}
export function makeLock(){const g=new THREE.Group(),gold=new THREE.MeshStandardMaterial({color:'#e3ad3a',metalness:.95,roughness:.25}),st=new THREE.MeshStandardMaterial({color:'#e8e6df',metalness:.9,roughness:.2});
  const b=new THREE.Mesh(new RoundedBoxGeometry(.9,.72,.3,4,.09),gold);const sh=new THREE.Group();const t=new THREE.Mesh(new THREE.TorusGeometry(.28,.07,12,30,Math.PI),st);t.position.y=.28;sh.add(t);for(const s of[-1,1]){const c=new THREE.Mesh(new THREE.CylinderGeometry(.07,.07,.34,14),st);c.position.set(s*.28,.13,0);sh.add(c)}sh.position.y=.34;
  const k=new THREE.Mesh(new THREE.CylinderGeometry(.09,.09,.02,20),new THREE.MeshStandardMaterial({color:'#2a1d05'}));k.rotation.x=Math.PI/2;k.position.set(0,.03,.155);const k2=new THREE.Mesh(new THREE.BoxGeometry(.07,.2,.02),k.material);k2.position.set(0,-.1,.155);g.add(b,sh,k,k2);g.sh=sh;g.traverse(o=>{if(o.isMesh)o.castShadow=true});return g}
export function makeCard(){const f=tex(cv(900,1260,(g,w,h)=>{const G=g.createLinearGradient(0,0,w,h);G.addColorStop(0,'#fbf7ea');G.addColorStop(1,'#e6dfc8');g.fillStyle=G;g.fillRect(0,0,w,h);g.strokeStyle='#c8952a';g.lineWidth=16;g.strokeRect(44,44,w-88,h-88);g.lineWidth=4;g.strokeRect(70,70,w-140,h-140);
    g.fillStyle='#0c4a30';g.textAlign='center';g.font='700 56px DM';g.fillText('AÇÃO ORDINÁRIA',w/2,190);g.font='900 150px Mont';g.fillText('CLASSE',w/2,350);g.fillStyle='#c8952a';g.font='900 560px Mont';g.fillText('A',w/2,850);g.fillStyle='#0c4a30';g.font='700 58px DM';g.fillText('SÓ O CLUBE PODE TER',w/2,990);g.font='600 44px DM';g.fillStyle='#6b6450';g.fillText('Lei 14.193/2021 · art. 2º',w/2,1100)}));
  const gold=new THREE.MeshStandardMaterial({color:'#e0aa3a',metalness:.95,roughness:.25});const bk=tex(cv(900,1260,(g,w,h)=>{g.fillStyle='#0e5236';g.fillRect(0,0,w,h);g.strokeStyle='#d9a63c';g.lineWidth=16;g.strokeRect(44,44,w-88,h-88);g.lineWidth=3;g.globalAlpha=.5;for(let i=-20;i<30;i++){g.beginPath();g.moveTo(i*60,80);g.lineTo(i*60+1100,h-80);g.stroke();g.beginPath();g.moveTo(i*60+1100,80);g.lineTo(i*60,h-80);g.stroke()}}));
  const m=t=>new THREE.MeshStandardMaterial({map:t,color:'#a2a2a2',roughness:.6,envMapIntensity:.3});const x=new THREE.Mesh(new THREE.BoxGeometry(1.5,2.1,.06),[gold,gold,gold,gold,m(f),m(bk)]);x.castShadow=true;return x}
