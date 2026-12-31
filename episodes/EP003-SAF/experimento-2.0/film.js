import {THREE,RoomEnvironment,RoundedBoxGeometry,clamp,lerp,E,seg,rng,C,cv,tex,makeShirt,makeCrowd,makeShield,plate,flipBox,makeStadium,makeLock,makeCard} from './lib.js';
const words=await (await fetch('words.json?'+Math.random())).json(); // [{w,s,e}], + dur
await Promise.all(['900 100px Mont','800 60px Mont','700 40px DM','600 40px DM','700 60px Bit'].map(f=>document.fonts.load(f)));
const nz=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]/g,'');
const W=(q,n=0,k='s')=>{const a=words.words.filter(x=>nz(x.w)===nz(q));if(!a[n])throw Error('palavra? '+q+' '+n);return a[n][k]};
const DUR=words.dur;window.DUR=DUR;
const R=new THREE.WebGLRenderer({canvas:document.getElementById('gl'),antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(1080,1920,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.12;
const env=new THREE.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture;
const cam=new THREE.PerspectiveCamera(34,1080/1920,.1,120);
const ov=document.getElementById('ov'),svgE=document.getElementById('ch');
const V=(x,y,z)=>new THREE.Vector3(x,y,z);
function world(bg='#07130E',fog=[14,40],key={}){const s=new THREE.Scene();s.background=new THREE.Color(bg);s.fog=new THREE.Fog(bg,...fog);s.environment=env;s.environmentIntensity=key.env??.32;
  const k=new THREE.SpotLight(key.c||'#fff1d6',key.i||260,0,key.a||.5,.6,1.6);k.position.set(...(key.p||[4,8,9]));k.target.position.set(...(key.t||[0,1,0]));k.castShadow=true;k.shadow.mapSize.set(2048,2048);k.shadow.bias=-.0006;k.shadow.normalBias=.03;k.shadow.radius=5;s.add(k,k.target);
  const r=new THREE.DirectionalLight(key.rc||'#7fe0b4',key.ri??1.6);r.position.set(-6,5,-6);s.add(r);const r2=new THREE.DirectionalLight('#f0be4b',key.r2??.9);r2.position.set(7,3,-5);s.add(r2);s.key=k;return s}
const look=(p,t,f=34,roll=0)=>{cam.fov=f;cam.position.copy(p);cam.up.set(Math.sin(roll),Math.cos(roll),0);cam.lookAt(t);cam.updateProjectionMatrix();cam.updateMatrixWorld()};
const proj=v=>{const q=v.clone().project(cam);return[(q.x+1)*540,(1-q.y)*960]};
/* sobreposições */
const O=(html,y,cls='h',t0=0,t1=1e9,o={})=>{const d=document.createElement('div');d.className='o '+cls;d.innerHTML=html;d.style.top=y+'px';ov.append(d);const f=t=>{const a=o.cut?(t>=t0?1:0):seg(t,t0,t0+(o.d||.28),E.o),b=1-seg(t,t1-.16,t1,E.l),v=a*b;d.style.opacity=v;d.style.visibility=v>.001?'visible':'hidden';
  const s=o.punch?1+.16*Math.exp(-(t-t0)*13)*(t>=t0?1:0):1;d.style.transform=`translateY(${(1-a)*(o.dy??34)}px) scale(${s})`;o.f&&o.f(d,t)};anim.push(f);return d};
const anim=[];
const lab=(html,fn,t0,t1,o={})=>{const d=document.createElement('div');d.className='lab';d.innerHTML=html;if(o.css)d.style.cssText+=o.css;ov.append(d);anim.push(t=>{const v=seg(t,t0,t0+.2,E.o)*(1-seg(t,t1-.12,t1,E.l));d.style.visibility=v>.001?'visible':'hidden';d.style.opacity=v;if(v>.001){const[x,y]=fn();d.style.left=x+'px';d.style.top=(y+(1-v)*14)+'px'}});return d};
const chalk=(d,t0,dt,t1,o={})=>{const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('d',d);p.setAttribute('fill','none');p.setAttribute('stroke',o.c||'#F2EFE6');p.setAttribute('stroke-width',o.w||9);p.setAttribute('stroke-linecap','round');p.setAttribute('stroke-linejoin','round');p.setAttribute('filter','url(#rough)');svgE.append(p);const L=p.getTotalLength();p.style.strokeDasharray=L;anim.push(t=>{const v=seg(t,t0,t0+dt,E.io);p.style.visibility=t>=t0&&t<t1?'visible':'hidden';p.style.strokeDashoffset=L*(1-v)});return p};
svgE.innerHTML='<defs><filter id="rough" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence baseFrequency=".7" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="6"/></filter></defs>';
/* tempos-chave */
const P=words.paras; // início de cada parágrafo
const t={verm:W('vermelho'),cardiff:W('Cardiff'),mais:W('Mais'),doze:W('doze'),torcida:W('torcida'),ate:W('até'),voltar:W('voltar'),aus:P[2],nome:W('nome'),escudo:W('escudo'),cores:W('cores'),ingl:W('Inglaterra')-.55,wimb:W('Wimbledon'),mudou:W('mudou'),cid1:W('cidade'),agora:P[3],fazer:W('fazer'),brasil:P[4],empresa:W('empresa'),acoes:W('ações'),umInv:W('investidor'),nov:W('noventa'),manda:W('manda'),contrata:W('contrata'),vende:W('vende'),troca:W('troca'),so:P[5],acao:W('ação'),pedac:W('pedacinho'),nao:W('não'),nome2:W('nome',1),esc2:W('escudo',1),cor2:W('cores',1),cid2:W('cidade',1),entao:P[6],comprar:W('comprar',1),camisa:W('camisa'),se:W('Só',2),deixar:W('deixar')};
t.comprou=W('comprou');t.mesmo=W('mesmo');window.TK=t;const cut=.06;
const T1=t.cardiff-.42,T2=t.torcida-.18,T3=t.aus-cut,T4=t.ingl,T5=t.agora-cut,T6=t.brasil-cut,T7=t.so-cut,T8=t.nao-.75,T9=t.entao-cut;
window.CUTS=[T1,T2,T3,T4,T5,T6,T7,T8,T9];
/* ===== mundo A: arquibancada + camisa (gancho, protesto e final) ===== */
const A=world('#081510',[13,34],{p:[3.5,9,10],t:[0,2.2,0],i:190,a:.62,env:.28});const crowd=makeCrowd(20,30);crowd.position.set(0,-1.2,-4.2);A.add(crowd);const sA=makeShirt(C.azul,C.verm);sA.position.set(0,2.35,0);sA.scale.setScalar(1.5);A.add(sA);
const flood=new THREE.PointLight('#ffffff',34,30,1.6);flood.position.set(0,7,2);A.add(flood);
{const lm=new THREE.MeshStandardMaterial({color:'#fff',emissive:'#fff4d8',emissiveIntensity:3}),fm=new THREE.MeshStandardMaterial({color:'#20362b'});for(const X of[-2.9,2.9]){const p=new THREE.Mesh(new THREE.BoxGeometry(2.5,1.15,.2),fm);p.position.set(X,10.6,-12);p.material.fog=false;A.add(p);for(let i=0;i<6;i++)for(let j=0;j<3;j++){const b=new THREE.Mesh(new THREE.SphereGeometry(.14,10,8),lm);b.material.fog=false;b.position.set(X-1+i*.4,10.25+j*.35,-11.85);A.add(b)}const q=new THREE.Mesh(new THREE.BoxGeometry(.18,6,.18),fm);q.position.set(X,7.5,-12.2);A.add(q)}}
// cartazes do protesto
const signs=new THREE.Group();{const r=rng(9),tx=['AZUL','NOSSO AZUL','VOLTA, AZUL','AZUL SEMPRE'].map(s=>plate(s,{w:1.5,h:.62,bg:'#f3efe4',fg:'#1B4FC4',pw:700,font:'900 110px Mont'}));
 [[-1.7,1.05,-3.6],[1.35,1.75,-4.6],[-.35,2.75,-6.2],[-2.0,3.5,-7.6],[1.9,3.75,-8.0],[.35,.55,-3.1]].forEach((p,i)=>{const g=new THREE.Group();const b=new THREE.Mesh(new THREE.BoxGeometry(1.5,.62,.03),new THREE.MeshStandardMaterial({map:tx[i%4],roughness:.9}));const c=new THREE.Mesh(new THREE.CylinderGeometry(.025,.025,1.1),new THREE.MeshStandardMaterial({color:'#a58657'}));c.position.set(0,-.82,-.03);g.add(b,c);g.position.set(...p);g.position.y+=.55;g.b=g.position.y;g.ph=r()*6;signs.add(g)})}A.add(signs);
/* ===== mundo B: rouparia ===== */
const B=world('#0a1a13',[9,24],{p:[-2,6,7],t:[0,1.4,0],i:125,a:.75,env:.3});{const wd=new THREE.MeshStandardMaterial({color:'#173a2a',roughness:.75});for(let i=-9;i<44;i++){const m=new THREE.Mesh(new RoundedBoxGeometry(.5,6,.12,2,.03),wd);m.position.set(i*.53,1.8,-1.5);m.receiveShadow=true;B.add(m)}
 const rail=new THREE.Mesh(new THREE.CylinderGeometry(.045,.045,34,14),new THREE.MeshStandardMaterial({color:'#d9b25a',metalness:.95,roughness:.25}));rail.rotation.z=Math.PI/2;rail.position.set(9,3.32,0);rail.castShadow=true;B.add(rail);
 const fl=new THREE.Mesh(new THREE.PlaneGeometry(44,8),new THREE.MeshStandardMaterial({color:'#12241b',roughness:.35,metalness:.2}));fl.rotation.x=-Math.PI/2;fl.position.set(9,-.75,1);fl.receiveShadow=true;B.add(fl)}
const NS=9,GAP=1.62,sB=[];for(let i=0;i<NS;i++){const red=i===NS-1,s=makeShirt(red?C.verm:C.azul);const g=new THREE.Group();s.position.y=-1.18;s.scale.setScalar(1.08);const h=new THREE.Mesh(new THREE.TorusGeometry(.1,.018,8,24,4.2),new THREE.MeshStandardMaterial({color:'#e8e6df',metalness:.9,roughness:.2}));h.position.y=.02;h.rotation.z=-.5;g.add(s,h);g.position.set(i*GAP+(red?.75:0),3.3,0);g.rotation.y=.42;B.add(g);g.s=s;sB.push(g)}
/* ===== mundo D: Salzburg ===== */
const D=world('#0b1712',[10,26],{p:[3,7,8],t:[0,1.4,0],i:170,a:.5,env:.36});{const w=new THREE.Mesh(new THREE.PlaneGeometry(30,20),new THREE.MeshStandardMaterial({color:'#143526',roughness:.9}));w.position.z=-2;w.receiveShadow=true;D.add(w)}
const flp=flipBox(plate('AUSTRIA SALZBURG',{bg:'#4a1c69'}),plate('RED BULL SALZBURG',{bg:'#a5161f'}),2.9,.6);flp.position.set(0,3.3,0);D.add(flp);
const shd=makeShield(C.viol,C.verm);shd.position.set(-.86,1.98,0);shd.scale.setScalar(.78);D.add(shd);const sD=makeShirt(C.viol,C.verm,'#f4f1ea');sD.position.set(.88,1.93,.1);sD.scale.setScalar(.84);D.add(sD);
/* ===== mundo F: mapa ===== */
const F=world('#0a1a13',[14,34],{p:[4,9,5],t:[0,0,0],i:260,a:.6,env:.4});{const m=tex(cv(1400,1800,(g,w,h)=>{g.fillStyle='#143a29';g.fillRect(0,0,w,h);g.strokeStyle='rgba(242,239,230,.1)';g.lineWidth=2;for(let i=0;i<w;i+=70){g.beginPath();g.moveTo(i,0);g.lineTo(i,h);g.stroke()}for(let i=0;i<h;i+=70){g.beginPath();g.moveTo(0,i);g.lineTo(w,i);g.stroke()}
  const r=rng(12);for(let c=0;c<26;c++){g.strokeStyle='rgba(242,239,230,.09)';g.lineWidth=3;const cx=r()*w,cy=r()*h;for(let q=1;q<4;q++){g.beginPath();for(let a=0;a<=6.3;a+=.2)g.lineTo(cx+Math.cos(a)*q*42*(1+.25*Math.sin(a*3+c)),cy+Math.sin(a)*q*34*(1+.2*Math.cos(a*2+c)));g.stroke()}}
  g.strokeStyle='rgba(240,190,75,.35)';g.lineWidth=7;g.beginPath();g.moveTo(910,1170);g.bezierCurveTo(800,960,640,800,490,520);g.stroke()}));
 const b=new THREE.Mesh(new RoundedBoxGeometry(7,.16,9,3,.06),[0,1,2,3,4,5].map(i=>new THREE.MeshStandardMaterial(i===2?{map:m,roughness:.85}:{color:'#8b6a35',roughness:.6})));b.position.y=-.1;b.receiveShadow=true;F.add(b);const tb=new THREE.Mesh(new THREE.PlaneGeometry(40,40),new THREE.MeshStandardMaterial({color:'#0c1f16',roughness:.8}));tb.rotation.x=-Math.PI/2;tb.position.y=-.2;tb.receiveShadow=true;F.add(tb)}
const pA=V(1.05,0,1.35),pB=V(-1.05,0,-1.9);const pin=(p,c)=>{const g=new THREE.Group();const r=new THREE.Mesh(new THREE.TorusGeometry(.95,.045,10,60),new THREE.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:.5,metalness:.6,roughness:.3}));r.rotation.x=Math.PI/2;r.position.y=.03;g.add(r);g.position.copy(p);F.add(g);return g};pin(pA,'#e9b949');pin(pB,'#e9b949');
const stF=makeStadium();stF.scale.multiplyScalar(.47);F.add(stF);
const dots=[];for(let i=1;i<22;i++){const k=i/22,m=new THREE.Mesh(new THREE.SphereGeometry(.045,10,8),new THREE.MeshStandardMaterial({color:'#F6C453',emissive:'#F6C453',emissiveIntensity:.8}));m.position.lerpVectors(pA,pB,k);m.position.y=.08+Math.sin(k*Math.PI)*1.25;m.k=k;F.add(m);dots.push(m)}
/* ===== mundo G: "o seu time" ===== */
const G=world('#06110c',[7,18],{p:[2.5,7,6],t:[0,1.6,0],i:190,a:.3,env:.2,ri:3,r2:2});const sG=makeShirt(C.verde,C.verde,C.ouro);sG.position.set(0,1.75,0);sG.scale.setScalar(1.45);G.add(sG);{const f=new THREE.Mesh(new THREE.CircleGeometry(9,60),new THREE.MeshStandardMaterial({color:'#10271c',roughness:.4,metalness:.3}));f.rotation.x=-Math.PI/2;f.position.y=-.2;f.receiveShadow=true;G.add(f)}
/* ===== mundo H: 100 blocos ===== */
const H=world('#0a1a13',[12,30],{p:[4,8,9],t:[0,1.6,0],i:420,a:.55,env:.5});{const f=new THREE.Mesh(new THREE.PlaneGeometry(40,40),new THREE.MeshStandardMaterial({color:'#113022',roughness:.55,metalness:.15}));f.rotation.x=-Math.PI/2;f.receiveShadow=true;H.add(f)}
const stH=makeStadium('#1c8a5a');stH.scale.multiplyScalar(.92);H.add(stH);
const bl=[],bg=new RoundedBoxGeometry(.46,.275,.3,3,.035),gz=new THREE.Color('#fffdf4'),au=new THREE.Color('#e6ab2f'),rb=rng(21);
for(let y=0;y<10;y++)for(let x=0;x<10;x++){const m=new THREE.Mesh(bg,new THREE.MeshPhysicalMaterial({color:gz,roughness:.38,clearcoat:.6}));m.castShadow=m.receiveShadow=true;m.x0=(x-4.5)*.49;m.y0=.16+y*.3;m.gx=x;m.gy=y;m.r=[rb(),rb(),rb()];H.add(m);bl.push(m)}
const card=makeCard();H.add(card);
const PIX=[[t.contrata,t.vende,['..........','....##....','....##....','....##....','.########.','.########.','....##....','....##....','....##....']],
 [t.vende,t.troca,['..........','..........','..........','.########.','.########.','..........','..........','..........','..........']],
 [t.troca,T7,['......#...','.#######..','......#...','..........','...#......','..#######.','...#......','..........','..........']]].map(([a,b,p])=>[a,b,p]);
/* ===== mundo I: os quatro vetos ===== */
const I=world('#0a1a13',[12,30],{p:[3,7,9],t:[0,1.6,0],i:300,a:.6,env:.45});{const w=new THREE.Mesh(new THREE.PlaneGeometry(30,20),new THREE.MeshStandardMaterial({color:'#12301f',roughness:.9}));w.position.z=-1.2;w.receiveShadow=true;I.add(w)}
const card2=makeCard();card2.scale.setScalar(.62);I.add(card2);
const cell=[[-1.22,2.6],[1.22,2.6],[-1.22,.86],[1.22,.86]],tiles=[],locks=[];
{const mk=[()=>{const m=new THREE.Mesh(new RoundedBoxGeometry(1.2,.42,.12,3,.03),[0,1,2,3,4,5].map(i=>i===4?new THREE.MeshPhysicalMaterial({map:plate('SEU CLUBE',{w:1.2,h:.42,bg:'#0E6B45',pw:700,font:'900 96px Mont'}),roughness:.4}):new THREE.MeshStandardMaterial({color:'#caa04a',metalness:.9,roughness:.3})));return m},()=>{const s=makeShield(C.verde,C.verde);s.scale.setScalar(.56);return s},()=>{const s=makeShirt(C.verde,C.verde,C.ouro);s.scale.setScalar(.6);return s},()=>{const s=makeStadium('#1c8a5a');s.scale.multiplyScalar(.36);s.rotation.x=.55;s.position.y=-.1;const g=new THREE.Group();g.add(s);return g}];
 cell.forEach(([x,y],i)=>{const g=new THREE.Group();const b=new THREE.Mesh(new RoundedBoxGeometry(2.3,1.6,.1,4,.09),new THREE.MeshPhysicalMaterial({color:'#1b4a35',roughness:.5,clearcoat:.4}));b.position.z=-.35;b.receiveShadow=true;b.castShadow=true;const o=mk[i]();o.position.x-=.42;o.position.z+=.05;g.add(b,o);g.o=o;g.b=b;g.position.set(x,y,0);I.add(g);tiles.push(g);const l=makeLock();l.scale.setScalar(.56);l.position.set(x+.72,y-.28,.3);I.add(l);locks.push(l)})}
const tag=new THREE.Group();{const b=new THREE.Mesh(new RoundedBoxGeometry(1.75,.56,.07,3,.03),[0,1,2,3,4,5].map(i=>new THREE.MeshStandardMaterial(i===4?{map:plate('VENDIDO',{w:1.75,h:.56,bg:'#e9b01f',fg:'#0b1f16',pw:900,font:'900 170px Mont'}),roughness:.5,color:'#d8d8d8'}:{color:'#b9851c',metalness:.6,roughness:.4})));b.castShadow=true;tag.add(b)}A.add(tag);
const setTag=(x,q,o=1e9)=>{const d=seg(x,q-.14,q,E.i),u=1-seg(x,o,o+.16,E.i);tag.visible=x>q-.14&&u>.01;tag.position.set(sA.position.x-.12,sA.position.y-.02,lerp(3.6,.92,d));tag.rotation.set(0,sA.rotation.y,lerp(.5,.13,d));tag.scale.setScalar(Math.max(.001,u*.92))};
/* cadeado do final */
const lockA=makeLock();A.add(lockA);
/* ===== textos ===== */
O('Ele comprou<br>o time.',318,'h',-1,t.verm-.62,{cut:true});
O('E trocou<br><span class="g">a cor.</span>',318,'h',t.verm-.55,T1,{punch:true,d:.12});
O('<i></i>Cardiff · País de Gales<i></i>',330,'k',t.cardiff-.1,T2);
O('+100 anos',392,'h',t.mais,t.doze-.95);
O('<span class="g">2012</span>',382,'h',t.doze-.9,T2,{punch:true,d:.1}).style.fontSize='150px';
{const d=O('',300,'h',T2+.1,T3,{f:(d,x)=>{const k=seg(x,t.torcida+.3,t.ate-.1,E.s);const m=Math.min(31,Math.round(k*31));const yy=2012+Math.floor((5+m)/12);d.textContent=yy;d.style.color=x>t.ate?'#8fb4ff':'#F2EFE6'}});d.style.fontSize='150px'}
O('2 anos e meio de protesto',462,'k',t.torcida+.35,t.ate-.02);
O('<i></i>Áustria · 2005<i></i>',306,'k',T3+.38,T4);
O('<i></i>Inglaterra · 2003<i></i>',306,'k',T4+.05,T5);
O('E o <span class="g">seu</span><br>time?',330,'h',T5+.12,T6,{punch:true});
O('O futebol vira<br><span class="g">uma empresa</span>',318,'h',T6+.25,t.umInv-.35);
{const d=O('',306,'h',t.nov-.25,T7,{punch:true,d:.12,f:(d,x)=>{d.innerHTML='<span class="g">'+(x<t.nov+.02?'90%':'90%')+'</span>'}});d.style.fontSize='190px'}
O('do investidor',500,'k',t.nov+.15,t.manda-.1);O('quem manda é ele',500,'k',t.manda-.05,T7);
O('Vale com<br>qualquer fatia',312,'h',W('mesmo')-.05,T8);O('A carta<br><span class="g">do clube</span>',312,'h',T7+.15,W('mesmo')-.12);
O('SAF: Sociedade Anônima do Futebol',546,'k',t.brasil+.5,t.umInv-.3).style.cssText+='font-size:32px;letter-spacing:.5px;text-transform:none';
O('Dá pra comprar<br>o <span class="g">time.</span>',318,'h',T9+.1,t.camisa-.2);O('A camisa?',330,'h',t.camisa-.12,t.se-.08,{punch:true,d:.12});
O('Só se o clube<br><span class="g">deixar.</span>',318,'h',t.se-.05,DUR-.42,{punch:true,d:.12});
O('O clube pode<br>dizer <span class="g">não.</span>',306,'h',T8+.2,T9);O('Lei 14.193/2021 · art. 2º, § 4º',524,'k',t.nao+.2,T9).style.cssText+='font-size:28px;letter-spacing:.5px;text-transform:none';
// giz
['Nome','Escudo','Cores','Cidade'].forEach((n,i)=>lab(n,()=>proj(V(cell[i][0]+.72,cell[i][1]+.5,.1)),[t.nome2,t.esc2,t.cor2,t.cid2][i]-.12,T9,{css:'font:800 36px Mont'}));
lab('Londres',()=>proj(V(pA.x-1.75,0,pA.z+.35)),T4+.15,T5,{css:'font:800 42px Mont'});lab('Milton Keynes',()=>proj(V(pB.x+2.05,0,pB.z-.55)),t.mudou-.1,T5,{css:'font:800 42px Mont;color:#F6C453'});
lab('≈ 95 km',()=>proj(V(-1.35,.2,.35)),t.mudou+.35,T5,{css:'font:900 58px Mont'});
lab('clube: 10%',()=>proj(V(0,.17,.4)),t.nov+.7,T7-.05,{css:'font:800 34px Mont;color:#0c4a30;text-shadow:none;background:#F2EFE6;padding:9px 20px;border-radius:8px'});
/* legenda */
const caps=words.caps,capE=document.getElementById('cap');let cur=-1;
/* ===== quadro ===== */
const sh=(x,t0,a=.09,f=38,d=9)=>x<t0?0:a*Math.exp(-(x-t0)*d)*Math.sin((x-t0)*f);
window.seek=x=>{let S;const wob=(k=1)=>V(Math.sin(x*.9)*.035*k,Math.sin(x*1.23+1)*.03*k,0);
 const cr=crowd.U;cr.time.value=x;
 if(x<T1){S=A;signs.visible=false;lockA.visible=false;const v=t.verm;const k=seg(x,v-.12,v+.62,E.io);sA.U.cA.value.set(C.azul);sA.U.cB.value.set(C.verm);sA.U.wipe.value=lerp(1.12,-.12,k);sA.U.glow.value=k>0&&k<1?2.2:0;cr.cA.value.set(C.azul);cr.cB.value.set(C.verm);cr.rnd.value=-1;cr.rad.value=lerp(-1,13,seg(x,v+.02,v+1.15,E.oq));cr.amp.value=lerp(.05,.12,k);
  sA.visible=true;sA.position.set(0,2.3,0);sA.rotation.set(0,Math.sin(x*1.1)*.16-.05+seg(x,v-.35,v+.25,E.io)*0,Math.sin(x*.8)*.02);
  setTag(x,t.comprou,v-.3);const p=seg(x,0,v,E.s),q=seg(x,v-.15,v+.3,E.o);look(V(lerp(-.9,.35,p),lerp(1.5,2.1,p),lerp(9.6,8.5,p)-q*.55+sh(x,v,.16)+sh(x,t.comprou,.12)-4.6*(1-seg(x,-.1,1.0,E.o))).add(wob()),V(.38*(1-seg(x,-.1,1.0,E.o)),2.5+.45*(1-seg(x,-.1,1.0,E.o))+sh(x,v,.05,44),0),36,sh(x,v,.012,30))}
 else if(x<T2){S=B;const end=(NS-1)*GAP+.75;const tr=W('trocados'),k=seg(x,T1,t.doze+.05,E.l);const cxx=x<tr?lerp(.2,end-3.6,seg(x,T1,tr,E.l)):lerp(end-3.6,end,seg(x,tr,t.doze+.08,E.io));sB.forEach((g,i)=>{const d=Math.abs(g.position.x-cxx);g.rotation.y=.62-.5*Math.exp(-d*d*.6);g.rotation.z=.02*Math.sin(x*1.6+i)+.03*Math.sin(x*2.2-i*.8)*Math.min(1,k*6*(1-k)+.2)});
  sB[NS-1].s.scale.setScalar(1.08+.12*seg(x,t.doze-.15,t.doze+.35,E.back));B.key.position.set(cxx-2,6,7);B.key.target.position.set(cxx,1.9,0);const q=seg(x,t.doze-.2,t.doze+.5,E.o);look(V(cxx+lerp(1.6,.25,q),2.35,lerp(7.4,6.2,q)+sh(x,t.doze,.1)).add(wob()),V(cxx,2.5,0),35)}
 else if(x<T3){S=A;tag.visible=false;const v=t.voltar-.12;signs.visible=true;lockA.visible=false;cr.cA.value.set(C.verm);cr.cB.value.set(C.azul);cr.rad.value=-1;cr.rnd.value=lerp(-.02,1.05,seg(x,t.torcida+.4,t.voltar+.2,E.s));cr.amp.value=.17;cr.arm.value=.5;
  sA.visible=x>t.ate-.15;const a=seg(x,t.ate-.15,t.ate+.35,E.back);sA.position.set(0,lerp(-.6,2.05,a),1.2);sA.rotation.set(0,lerp(-1.2,.08,seg(x,t.ate-.15,t.ate+.5,E.o)),0);sA.U.cA.value.set(C.verm);sA.U.cB.value.set(C.azul);const k=seg(x,v-.3,v+.35,E.io);sA.U.wipe.value=lerp(1.12,-.12,k);sA.U.glow.value=k>0&&k<1?2.2:0;
  signs.children.forEach(g=>{g.position.y=g.b+.1*Math.abs(Math.sin(x*4.4+g.ph));g.rotation.z=.09*Math.sin(x*3.3+g.ph)});const p=seg(x,T2,T3,E.s);look(V(lerp(1.5,-.4,p),lerp(1.2,2.1,p),lerp(5.6,8.4,p)).add(wob(2)),V(lerp(.25,0,p),lerp(2.3,2.45,p),lerp(-3,0,p)),36)}
 else if(x<T4){S=D;const f=(q,d=.5)=>seg(x,q-.12,q+d-.12,E.back);flp.rotation.x=-Math.PI*f(t.nome);shd.rotation.y=Math.PI*f(t.escudo)+.12*Math.sin(x*1.3);sD.U.wipe.value=lerp(1.12,-.12,seg(x,t.cores-.15,t.cores+.4,E.io));sD.U.glow.value=x>t.cores-.15&&x<t.cores+.4?1.8:0;sD.rotation.y=.1*Math.sin(x*1.4+1);
  const ent=i=>seg(x,T3+i*.08,T3+.4+i*.08,E.o);flp.position.y=3.3+(1-ent(0))*1.5;shd.scale.setScalar(.8*ent(1));sD.position.y=1.93-(1-ent(2))*1.2;const p=seg(x,T3,T4,E.l);look(V(lerp(.9,-.7,p),1.85,lerp(11.4,10.5,p)+sh(x,t.nome,.06)+sh(x,t.escudo,.06)+sh(x,t.cores,.06)).add(wob()),V(0,1.72,0),32)}
 else if(x<T5){S=F;const k=seg(x,t.mudou-.15,t.cid1+.35,E.io);stF.position.lerpVectors(pA,pB,k);stF.position.y=.02+Math.sin(k*Math.PI)*1.25;stF.rotation.y=.35+k*1.2;stF.rotation.z=Math.sin(k*Math.PI)*.16;dots.forEach(m=>m.visible=m.k<k-.05);const p=seg(x,T4,T5,E.s);look(V(lerp(1.9,-1.0,p),lerp(8.6,9.8,p),lerp(10.8,9.9,p)+sh(x,t.cid1+.35,.08)),V(lerp(.3,-.05,p),0,lerp(1.5,1.0,p)),36)}
 else if(x<T6){S=G;const f=t.fazer;const cyc=[C.verm,C.viol,'#d86a12','#e8e6df','#14171a',C.azul];let c=C.verde,s2=C.ouro;if(x>f&&x<f+.72){const i=Math.floor((x-f)/.12);c=cyc[i%6];s2=C.giz}sG.U.cA.value.set(c);sG.U.sA.value.set(s2);sG.U.sB.value.set(s2);sG.U.cB.value.set(c);const p=seg(x,T5,T6,E.s);sG.rotation.y=lerp(-.55,.4,p);look(V(0,lerp(2.0,1.8,p),lerp(8.7,6.9,p)).add(wob()),V(0,2.42,0),36)}
 else if(x<T8){S=H;const b0=t.empresa-.75;const sink=seg(x,b0,b0+.5,E.i);stH.visible=sink<1;stH.position.y=-sink*2.2;stH.rotation.y=x*.25;
  const inv=x>=t.nov-.35;bl.forEach((m,i)=>{const d=b0+.1+(m.gy*.045+m.r[0]*.18),k=seg(x,d,d+.55,E.back),z=E.o(clamp((x-d)/.5));m.visible=x>d;m.position.set(lerp((m.r[1]-.5)*3.2,m.x0,z),lerp(.1,m.y0,k)+Math.sin(z*Math.PI)*.7*m.r[2],lerp((m.r[2]-.5)*3.2,0,z));m.rotation.set((1-z)*4*m.r[0],(1-z)*5*m.r[1],0);
    const club=m.gy===0;const w=t.nov-.3+((m.gy)*.05+m.gx*.028);const g=club?0:seg(x,w,w+.18,E.l);m.material.color.lerpColors(gz,au,g);m.material.metalness=.75*g;m.material.roughness=lerp(.38,.27,g);
    if(!club&&g>0&&g<1)m.position.z+=.35*Math.sin(g*Math.PI);
    // separa a fileira do clube
    const sp=seg(x,t.nov+.35,t.nov+.95,E.io);if(!club)m.position.y+=.3*sp;
    if(!club&&x>=t.contrata-.15&&x<T7-.1){let e=0;PIX.forEach(([q0,q1,pat])=>{if(pat[9-m.gy][m.gx]==='#')e=Math.max(e,seg(x,q0-.1+m.r[0]*.08,q0+.12+m.r[0]*.08,E.back)*(1-seg(x,q1-.16,q1-.04,E.io)))});m.position.z+=.42*e;const o=seg(x,t.contrata-.15,t.contrata)*(1-seg(x,T7-.35,T7-.1));m.material.color.copy(au).multiplyScalar(lerp(1,.34,o*(1-clamp(e))));m.material.color.lerp(new THREE.Color('#fff1c4'),clamp(e)*.75)}
    if(x>=T7-.3){const u=seg(x,T7-.1,T7+.6,E.io);if(club){const c=(m.gx-4.5);m.position.y+=u*0;}else{m.position.y+=u*3.2;m.position.z-=u*4.5;m.visible=u<.98}}
    if(club&&x>T7+.25){const u=seg(x,T7+.25+m.gx*.02,T7+.8+m.gx*.02,E.io);m.position.x=lerp(m.position.x,0,u);m.position.y+=Math.sin(u*Math.PI)*.8+u*1.7;m.rotation.y=u*6.28;m.scale.setScalar(1-u*.96);m.visible=u<.99}else m.scale.setScalar(1);
    if(!club&&x>t.mesmo-.3){const k=seg(x,t.mesmo-.3+m.gx*.015+m.gy*.03,t.mesmo+.35+m.gx*.015+m.gy*.03,E.o);m.visible=true;const s=2.0;m.scale.setScalar(s);m.position.set(m.x0*s,(m.y0-.3)*s-7*(1-k)-.1,-4.2);m.rotation.set(0,0,0);m.material.color.copy(au).multiplyScalar(.12);m.material.metalness=.75;m.material.roughness=.5}});
  const ck=seg(x,T7+.62,T7+1.25,E.back);card.visible=ck>0&&x>T7;card.scale.setScalar(Math.max(.001,.86*ck));card.position.set(0,2.0,.3);card.rotation.y=lerp(-6.4,0,seg(x,T7+.62,T7+1.7,E.o))+.16*Math.sin((x-T7)*1.5);card.rotation.x=.05*Math.sin(x*1.1);
  if(x<T7){const p=seg(x,T6,t.empresa,E.s),q=seg(x,t.umInv-.2,t.nov+.5,E.io),z=seg(x,t.manda,T7,E.s);look(V(lerp(lerp(4.2,-3.4,p),2.4,q)-z*3.6,lerp(lerp(7.2,3.2,p),2.6,q),lerp(lerp(11.4,16.6,p),17.4,q)-z*.5+sh(x,t.nov,.2)).add(wob()),V(0,lerp(.2,1.02,p)+q*.05,0),35)}
  else{const p=seg(x,T7,T8,E.s);look(V(lerp(.8,-.35,p),2.1,lerp(9.2,8.3,p)+3.4*seg(x,t.mesmo-.3,t.mesmo+.7,E.io)).add(wob()),V(0,lerp(1.62,1.72,p)-.22*seg(x,t.mesmo-.3,t.mesmo+.7,E.io),0),35)}}
 else if(x<T9){S=I;const e=seg(x,T8,T8+.5,E.back);card2.position.set(0,3.95,lerp(2.2,.2,seg(x,T8,T8+.45,E.o)));card2.visible=x<T8+.5;card2.scale.setScalar(1.3);card2.position.y=lerp(2.1,7.5,seg(x,T8,T8+.5,E.i));card2.rotation.y=.12*Math.sin(x*1.6);
  [t.nome2,t.esc2,t.cor2,t.cid2].forEach((q,i)=>{const g=tiles[i],a=seg(x,T8+.15+i*.07,T8+.6+i*.07,E.back);g.scale.setScalar(Math.max(.001,a));g.o.rotation.y=.35*Math.sin(x*1.2+i);const l=locks[i],d=seg(x,q-.2,q+.02,E.i);l.visible=x>q-.2;l.position.z=lerp(2.6,.2,d);l.rotation.z=lerp(.5,0,d);l.sh.position.y=.34+.2*(1-seg(x,q+.0,q+.1,E.i));const on=seg(x,q,q+.15,E.o);g.b.material.color.set('#1b4a35').lerp(new THREE.Color('#1f6344'),on);g.b.material.emissive=new THREE.Color('#e9b949');g.b.material.emissiveIntensity=.35*Math.exp(-(x-q)*7)*(x>q?1:0);g.position.z=x>q?-.12*Math.exp(-(x-q)*10):0});
  const p=seg(x,T8,T9,E.s),shk=[t.nome2,t.esc2,t.cor2,t.cid2].reduce((a,q)=>a+sh(x,q,.05,44,12),0);look(V(lerp(1.6,-1.4,p),2.0+shk,lerp(17.8,17.0,p)).add(wob()),V(0,1.24,0),34)}
 else{S=A;signs.visible=false;const loop=seg(x,DUR-.42,DUR-.06,E.io);cr.arm.value=.35;cr.amp.value=.1;cr.rnd.value=-1;cr.cA.value.set(C.verde).lerp(new THREE.Color(C.ouro),.0);cr.cB.value.set(C.azul);cr.rad.value=lerp(-1,13,loop);sA.visible=true;sA.U.cA.value.set(C.verde);sA.U.sA.value.set(C.ouro);sA.U.sB.value.set(C.giz);sA.U.cB.value.set(C.azul);sA.U.wipe.value=lerp(1.12,-.12,loop);sA.U.glow.value=loop>0&&loop<1?2:0;
  sA.position.set(0,2.3,0);setTag(x,t.comprar,t.camisa-.15);const p=seg(x,T9,DUR-.4,E.s);sA.rotation.set(0,lerp(.35,-.05,p),0);const d=seg(x,t.deixar-.22,t.deixar,E.i);lockA.visible=x>t.deixar-.22&&loop<.6;lockA.scale.setScalar(.85*(1-seg(loop,.1,.6)));lockA.position.set(0,2.32,lerp(4,.72,d));lockA.sh.position.y=.34+.2*(1-seg(x,t.deixar,t.deixar+.1));
  look(V(lerp(lerp(1.4,.2,p),-.9,loop),lerp(2.1,1.5,loop),lerp(lerp(9.8,8.2,p),9.6,loop)+sh(x,t.deixar,.1)).add(wob()),V(0,2.5,0),36)}
 if(x<T9){sA.U.sA.value.set(C.giz);sA.U.sB.value.set(C.giz)}
 R.render(S,cam);anim.forEach(f=>f(x));
 const c=caps.findIndex(c=>x>=c.s-.04&&x<c.e);if(c!==cur){cur=c;capE.innerHTML=c<0?'':caps[c].w.map(w=>`<b>${w.w}</b>`).join('')}if(c>=0)[...capE.children].forEach((b,i)=>b.className=(x>=caps[c].w[i].s-.03&&x<(caps[c].w[i+1]?.s??1e9)-.03)?'on':'');
 const fl=[t.verm+.02].reduce((a,q)=>a+(x>=q?.16*Math.exp(-(x-q)*14):0),0);document.getElementById('fl').style.opacity=Math.min(.4,fl);
 document.getElementById('bk').style.opacity=window.CUTS.slice(0).reduce((a,q)=>Math.max(a,.0),0);return x};
window.READY=true;
