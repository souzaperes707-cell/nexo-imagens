import * as T from 'three';import {personagem,PERS} from './pers.mjs';
await document.fonts.load('40px Anton');
const D=await (await fetch('tempo.json')).json(),L=Object.fromEntries(D.L.map(l=>[l.id,l]));
const W=1080,H=1920,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),ez=v=>{v=cl(v);return v*v*(3-2*v)},eo=v=>1-Math.pow(1-cl(v),3),bk=v=>{v=cl(v);return v?1+2.7*(v-1)**3+1.7*(v-1)**2:.001},mix=(a,b,k)=>a+(b-a)*k;
const rnd=i=>{const x=Math.sin(i*127.1+3.7)*43758.5453;return x-Math.floor(x)};
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.NoToneMapping;
const S=new T.Scene();S.background=new T.Color('#070b1c');S.fog=new T.Fog('#0a1230',5,13);const C=new T.PerspectiveCamera(30,W/H,.05,40);
const gr=new T.DataTexture(new Uint8Array([70,140,205,255]),4,1,T.RedFormat);gr.minFilter=gr.magFilter=T.NearestFilter;gr.needsUpdate=true;
const mt=c=>new T.MeshToonMaterial({color:c,gradientMap:gr}),ink=new T.MeshBasicMaterial({color:'#14121f',side:T.BackSide}),gm=(c)=>new T.MeshBasicMaterial({color:c});
function box(w,h,d,c,x,y,z,o={}){const g=new T.Group(),m=new T.Mesh(new T.BoxGeometry(w,h,d),o.luz?gm(c):mt(c));m.castShadow=m.receiveShadow=!o.luz;g.add(m);if(!o.semtraco){const e=o.e||.018;g.add(new T.Mesh(new T.BoxGeometry(w+e,h+e,d+e),ink))}g.position.set(x,y,z);(o.p||S).add(g);g.m=m;return g}
function cil(r,h,c,x,y,z,o={}){const g=new T.Group(),m=new T.Mesh(new T.CylinderGeometry(o.r2??r,r,h,28),o.luz?gm(c):mt(c));m.castShadow=!o.luz;g.add(m);const e=.012;g.add(new T.Mesh(new T.CylinderGeometry((o.r2??r)+e,r+e,h+e,28),ink));g.position.set(x,y,z);(o.p||S).add(g);g.m=m;return g}
function tela(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
const plano=(w,h,t,x,y,z,o={})=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:t,transparent:!!o.tr,side:T.DoubleSide,depthWrite:!o.tr,blending:o.add?T.AdditiveBlending:T.NormalBlending}));m.position.set(x,y,z);(o.p||S).add(m);return m};
// ---- estudio
const piso=new T.Mesh(new T.PlaneGeometry(16,16),mt('#27396e'));piso.rotation.x=-Math.PI/2;piso.receiveShadow=true;S.add(piso);
for(let i=-6;i<7;i++){const a=new T.Mesh(new T.PlaneGeometry(.02,16),gm('#1a2750'));a.rotation.x=-Math.PI/2;a.position.set(i*1.1,.003,0);S.add(a);const b=a.clone();b.rotation.z=Math.PI/2;b.position.set(0,.003,i*1.1);S.add(b)}
box(16,5,.2,'#1b2a5a',0,2.5,-3.4,{semtraco:1});
const cid=tela(1600,900,(x,w,h)=>{const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#101a4a');g.addColorStop(.65,'#3a4596');g.addColorStop(1,'#a5628c');x.fillStyle=g;x.fillRect(0,0,w,h);x.fillStyle='#fff3cf';x.beginPath();x.arc(1240,190,58,0,7);x.fill();
 for(let k=0;k<3;k++)for(let i=0;i<26;i++){const bw=54+rnd(i+k*50)*60,bh=(240+rnd(i*3+k*9)*420)*(1-.2*k),bx=i*64-40+k*20;x.fillStyle=['#3a4488','#27306a','#161d48'][k];x.fillRect(bx,h-bh,bw,bh);if(rnd(i+k*7)>.75){x.fillRect(bx+bw/2-3,h-bh-50,6,50)}for(let r=0;r<bh/30-1;r++)for(let q=0;q<3;q++)if(rnd(i*31+r*7+q+k*99)<.33){x.fillStyle=rnd(r+q+i)>.8?'#8fd0ff':'#ffd98a';x.fillRect(bx+9+q*(bw-16)/3,h-bh+14+r*30,9,14)}}});
box(6.1,3.0,.12,'#0c1230',0,2.15,-3.2);const telao=plano(5.9,2.8,cid,0,2.15,-3.13);
for(const s of[-1,1]){box(.34,3.5,.34,'#2f4486',s*1.55,1.75,-2.5);box(.07,3.1,.02,'#7cc4ff',s*1.55,1.75,-2.31,{luz:1,semtraco:1});box(.5,3.6,.3,'#22336c',s*3.1,1.8,-2.2)}
box(5,.1,.4,'#e0402a',0,.42,-2.4);
const noar=new T.Group();S.add(noar);noar.position.set(.62,2.05,-1.35);const nb=box(.78,.32,.12,'#e0402a',0,0,0,{luz:1,p:noar});for(const s of[-.28,.28])cil(.012,1.8,'#14121f',s,1.06,0,{p:noar});
const nt=plano(.74,.3,tela(740,300,(x)=>{x.font='210px Anton';x.textAlign='center';x.fillStyle='#fff';x.fillText('NO AR',370,232)}),0,0,.07,{tr:1,p:noar});
// treliça e refletores
for(const z of[-1.6,1.4]){for(const y of[3.45,3.7])box(8,.05,.05,'#39406a',0,y,z,{e:.01});for(let i=-8;i<8;i++){const d=box(.03,.36,.03,'#39406a',i*.5+.25,3.57,z,{e:.008});d.rotation.z=i%2?.75:-.75}}
const conT=tela(64,256,(x)=>{const g=x.createLinearGradient(0,0,0,256);g.addColorStop(0,'rgba(170,210,255,.42)');g.addColorStop(1,'rgba(170,210,255,0)');x.fillStyle=g;x.fillRect(0,0,64,256)});const cones=[];
[[-1.9,-1.6],[-.6,-1.6],[.6,-1.6],[1.9,-1.6]].forEach(([x,z],i)=>{const g=new T.Group();g.position.set(x,3.3,z);g.rotation.x=.35;g.rotation.z=x*-.12;S.add(g);cil(.13,.34,'#23273f',0,0,0,{p:g,r2:.09});cil(.115,.02,'#fff4cf',0,-.18,0,{p:g,luz:1});
 const c=new T.Mesh(new T.CylinderGeometry(.11,.75,3,32,1,true),new T.MeshBasicMaterial({map:conT,transparent:true,depthWrite:false,blending:T.AdditiveBlending,side:T.DoubleSide}));c.position.y=-1.68;g.add(c);cones.push(c)});
// bancada
const ds=new T.Group();S.add(ds);ds.position.set(0,0,.62);function curva(r,ri,h,c,y,z,w){const f=(a,b,q)=>{const p=new T.Shape();p.absarc(0,0,a,Math.PI/2-q/2,Math.PI/2+q/2,false);p.absarc(0,0,b,Math.PI/2+q/2,Math.PI/2-q/2,true);return p};const mk=(p,al,ma,yy)=>{const g=new T.ExtrudeGeometry(p,{depth:al,bevelEnabled:false,curveSegments:60});g.rotateX(Math.PI/2);const m=new T.Mesh(g,ma);m.position.set(0,yy,z);ds.add(m);return m};const m=mk(f(r,ri,w),h,mt(c),y);m.castShadow=m.receiveShadow=true;mk(f(r+.012,ri-.012,w+.016),h+.02,ink,y+.01)}
curva(1.6,1.45,.5,'#cdd8ee',.51,-1.35,1.6);curva(1.67,1.17,.06,'#e0402a',.575,-1.35,1.64);
const lg=plano(1.0,.2,tela(1000,200,(x)=>{x.font='150px Anton';x.textAlign='center';x.fillStyle='#22315c';x.letterSpacing='8px';x.fillText('TV PLANALTO',500,158)}),0,.27,.262,{tr:1,p:ds});
// caneca e microfone
cil(.05,.11,'#f3ead9',.47,.63,.0+.12);cil(.045,.003,'#4a2b1c',.47,.688,.12);cil(.05,.02,'#23273f',-.42,.585,.12);const mic=cil(.008,.24,'#23273f',-.40,.70,.12);mic.rotation.z=-.3;const mb=new T.Mesh(new T.SphereGeometry(.035,20,20),mt('#3a3f5c'));mb.position.set(-.363,.82,.12);S.add(mb);
// camera de estudio com o ponto (tally) e operador
function camera(x,z,ry,on){const g=new T.Group();g.position.set(x,0,z);g.rotation.y=ry;S.add(g);cil(.32,.08,'#1c2036',0,.06,0,{p:g});cil(.05,1.1,'#5a648c',0,.6,0,{p:g});box(.34,.34,.62,'#2b3154',0,1.32,0,{p:g});box(.40,.05,.68,'#e0402a',0,1.52,0,{p:g});const l=cil(.12,.22,'#14172a',0,1.32,-.42,{p:g});l.rotation.x=Math.PI/2;box(.46,.36,.04,'#10131f',0,1.4,.36,{p:g});
 const v=plano(.41,.31,cid,0,1.4,.385,{p:g});box(.09,.05,.04,on?'#ff3a24':'#4a2030',.0,1.60,.36,{p:g,luz:1});const a=cil(.018,.5,'#14172a',.23,1.2,.42,{p:g});a.rotation.x=1.1;g.v=v;return g}
const c1_=0;const c1=camera(.50,2.2,.14,true),c2=camera(-2.1,1.5,-.95,false);
// luzes
S.add(new T.HemisphereLight('#9fb4ff','#2a2450',1.25));const key=new T.SpotLight('#fff0d2',38,12,.6,.6,1.6);key.position.set(-1.6,3.4,2.9);key.target.position.set(0,.8,0);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0006;S.add(key,key.target);const ver=new T.PointLight('#ff3a24',0,9,1.4);ver.position.set(1.5,2.2,.8);S.add(ver);const azu=new T.PointLight('#5a9bff',9,8,1.6);azu.position.set(1.9,1.8,-1.2);S.add(azu);
// ---- bonecos: desenho travado (pers.js) numa placa dentro do cenario, com luz de contorno
const U=1.7/560,VB=[-260,-650,520,690],vs=`varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`;
function boneco(q){const c=document.createElement('canvas');c.width=VB[2]*q;c.height=VB[3]*q;const x=c.getContext('2d'),t=new T.CanvasTexture(c);t.colorSpace=T.NoColorSpace;t.generateMipmaps=true;t.minFilter=T.LinearMipmapLinearFilter;t.anisotropy=8;
 const m=new T.Mesh(new T.PlaneGeometry(VB[2]*U,VB[3]*U),new T.ShaderMaterial({transparent:true,uniforms:{m:{value:t},tom:{value:new T.Color(1,1,1)},cont:{value:new T.Vector3()},lado:{value:1},som:{value:0}},vertexShader:vs,fragmentShader:`varying vec2 u;uniform sampler2D m;uniform vec3 tom,cont;uniform float lado,som;void main(){vec4 c=texture2D(m,u);if(c.a<.02)discard;vec3 k=c.rgb/max(c.a,.001);k=mix(k*tom,vec3(.03,.035,.09),som);float b=c.a-texture2D(m,u+vec2(.010*lado,.004)).a;k+=cont*clamp(b,0.,1.);gl_FragColor=vec4(k,c.a);}`}));
 m.castShadow=true;m.customDepthMaterial=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,map:t,alphaTest:.5});const g=new T.Group();m.position.y=(-VB[1]-VB[3]/2)*U;g.add(m);S.add(g);g.m=m;
 g.des=async(n,o,ex='')=>{const s=`<svg xmlns="http://www.w3.org/2000/svg" width="${c.width}" height="${c.height}" viewBox="${VB.join(' ')}">${n=='helena'?'<rect x="-76" y="-378" width="152" height="60" fill="#3b2118"/>':''}${personagem(n,o)}${ex}</svg>`;const i=new Image();i.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(s);await i.decode();x.clearRect(0,0,c.width,c.height);x.drawImage(i,0,0);t.needsUpdate=true};return g}
const hel=boneco(2.6),op1=boneco(1),op2=boneco(1);
const fone=`<path d="M-104 -450 q0 -128 104 -128 q104 0 104 128" fill="none" stroke="#000" stroke-width="20"/><rect x="-124" y="-486" width="36" height="66" rx="14"/><rect x="88" y="-486" width="36" height="66" rx="14"/>`;
await op1.des('aposentado',{armR:'frente'},fone);await op2.des('aposentado',{},fone);op1.position.set(.86,0,2.62);op2.position.set(-2.45,0,1.75);op1.m.material.uniforms.som.value=op2.m.material.uniforms.som.value=1;op1.scale.setScalar(.98);op2.scale.setScalar(1.05);
{const q=new T.Mesh(new T.PlaneGeometry(.235,.312),new T.MeshBasicMaterial({map:hel.m.material.uniforms.m.value,transparent:true}));q.position.set(0,1.402,.392);c1.add(q)}
// papeis do roteiro
const pt=[0,1,2,3,4,5].map(k=>tela(300,400,(x)=>{x.fillStyle='#fbf7ec';x.fillRect(0,0,300,400);x.strokeStyle='#23202b';x.lineWidth=12;x.strokeRect(4,4,292,392);x.fillStyle='#e0402a';x.fillRect(30,34,130,24);x.fillStyle='#7d8398';for(let i=0;i<9;i++)x.fillRect(30,84+i*32,i%4==3?130:236,11)}));
const pap=pt.map(t=>plano(.21,.28,t,0,-5,0));
// poeira na luz
const pg=new T.BufferGeometry(),pn=170,pv=new Float32Array(pn*3);pg.setAttribute('position',new T.BufferAttribute(pv,3));const pd=tela(32,32,x=>{const g=x.createRadialGradient(16,16,0,16,16,16);g.addColorStop(0,'#fff');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,32,32)});S.add(new T.Points(pg,new T.PointsMaterial({size:.025,map:pd,transparent:true,opacity:.5,depthWrite:false,blending:T.AdditiveBlending,color:'#cfe2ff'})));
// ======== PARTE COMPLETA: telao, banco (lembranca), van
Object.assign(PERS,{crianca:{...PERS.filho,roupa:'#e0a13c'},menina:{...PERS.helena,roupa:'#d9695f',roupa2:'#d9695f',calca:'#7b4a5a',sapato:'#3a2a22'},maeH:{...PERS.helena,cabelo:'#46291d',roupa:'#5f7f6a',roupa2:'#5f7f6a',calca:'#4a4456'},moca:{...PERS.mae,estilo:'helena',cabelo:'#2b1d16',pele:'#8d5a3c',roupa:'#3f6b8a'},senhor:{...PERS.aposentado,roupa:'#5b4b7a'},caixa:{...PERS.pai,roupa:'#e8e4d8',roupa2:'#e8e4d8'}});
const G1=new T.Group();S.children.slice().forEach(c=>{if(!c.isLight&&c!==key.target)G1.add(c)});S.add(G1);
const imgS=async(svg,vb,w,h)=>{const i=new Image();i.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="${vb}">${svg}</svg>`);await i.decode();return i};
const gente=[];for(const[n,o]of[['aposentado',{ex:'triste',tilt:4}],['marta',{ex:'triste'}],['moca',{ex:'preocupado',tilt:-4}],['pai',{ex:'triste'}],['senhor',{ex:'preocupado'}],['mae',{ex:'triste',tilt:3}]])gente.push(await imgS(personagem(n,o),'-150 -600 300 620',300,620));
const colo=(ma,fi)=>personagem(ma,{ex:'triste',tilt:-4})+`<g transform="translate(16,-92) scale(.58)">${personagem(fi,{ex:'triste',tilt:6}).replace(/<ellipse[^>]*fill="#000"[^>]*>/,'')}</g><path d="M84 -262 q22 62 -46 62 L-26 -196" stroke="#23202b" stroke-width="34" fill="none" stroke-linecap="round"/><path d="M84 -262 q22 62 -46 62 L-26 -196" stroke="${PERS[ma].roupa}" stroke-width="22" fill="none" stroke-linecap="round"/><circle cx="-30" cy="-196" r="17" fill="${PERS[ma].pele}" stroke="#23202b" stroke-width="5"/>`;
const imMae=await imgS(colo('mae','crianca'),'-170 -600 340 440',1020,1320);
const tl=document.createElement('canvas');tl.width=1475;tl.height=700;const tx=tl.getContext('2d'),tlT=new T.CanvasTexture(tl);tlT.colorSpace=T.SRGBColorSpace;const telao2=plano(5.9,2.8,tlT,0,2.15,-3.12,{p:G1});
function desTelao(t,modo){const x=tx;x.setTransform(1,0,0,1,0,0);const g=x.createLinearGradient(0,0,0,700);g.addColorStop(0,modo?'#8a6a78':'#7f8fb0');g.addColorStop(1,modo?'#4a3a55':'#46557c');x.fillStyle=g;x.fillRect(0,0,1475,700);
 x.fillStyle='#39466c';x.fillRect(0,60,1475,420);x.fillStyle='#c9d3e6';x.fillRect(0,60,1475,16);for(let i=-1;i<6;i++){const px=i*300-(modo?120:t*46%300);x.fillStyle='#26304f';x.fillRect(px+40,130,220,350);x.fillStyle='#5b6f9f';x.fillRect(px+54,144,192,322);x.fillStyle='#8fa3cc';x.beginPath();x.moveTo(px+70,460);x.lineTo(px+170,150);x.lineTo(px+210,150);x.lineTo(px+110,460);x.fill()}
 x.fillStyle='#e0402a';x.fillRect(520,20,440,96);x.font='74px Anton';x.textAlign='center';x.fillStyle='#fff';x.fillText('BANCO FECHADO',740,96);
 if(!modo)for(let i=0;i<9;i++){const px=(i*205-t*74+3000)%1845-230;x.drawImage(gente[i%6],px,150+6*Math.sin(t*3+i),250,517)}
 else{x.fillStyle='rgba(20,16,40,.45)';x.fillRect(0,0,1475,700);x.drawImage(imMae,462,-6,551,713)}
 x.fillStyle='rgba(0,0,0,.10)';for(let y=0;y<700;y+=6)x.fillRect(0,y,1475,2);x.fillStyle='rgba(12,16,40,.85)';x.fillRect(0,630,1475,70);x.font='46px Anton';x.textAlign='left';x.fillStyle='#ffd23f';x.fillText('CONFISCO 2.0 · UM ANO DEPOIS',40,684);tlT.needsUpdate=true}
// teleprompter
const tp=document.createElement('canvas');tp.width=1200;tp.height=760;const px_=tp.getContext('2d'),tpT=new T.CanvasTexture(tp);tpT.colorSpace=T.SRGBColorSpace;const GP=new T.Group();G1.add(GP);box(1.26,.82,.08,'#23273f',0,0,-.05,{p:GP});box(1.02,.03,.03,'#8b95bd',0,-.46,0,{p:GP});plano(1.2,.76,tpT,0,0,0,{p:GP});
function desTp(ins,t){const x=px_;x.fillStyle='#07080f';x.fillRect(0,0,1200,760);x.textAlign='center';x.fillStyle='#fff';x.font='104px Anton';x.fillText('…MEDIDAS NECESSÁRIAS',600,190);x.fillText('PARA ESTABILIZAR',600,ins>0?540:400);x.fillText('O SISTEMA…',600,ins>0?680:540);
 if(ins>0){x.save();x.beginPath();x.rect(0,230,1200*ins,190);x.clip();x.fillStyle='#ffd23f';x.fillRect(90,262,1020,138);x.fillStyle='#14121f';x.font='108px Anton';x.fillText('SEGUNDO FONTES OFICIAIS',600,372);x.restore()}else if(t%.7<.4){x.fillStyle='#ffd23f';x.fillRect(596,226,9,80)}
 x.fillStyle='#e0402a';x.beginPath();x.moveTo(26,150);x.lineTo(76,178);x.lineTo(26,206);x.fill();tpT.needsUpdate=true}
// banco da lembranca
const GB=new T.Group();S.add(GB);GB.position.x=40;{const q={p:GB};const p=new T.Mesh(new T.PlaneGeometry(9,9),mt('#b98d63'));p.rotation.x=-Math.PI/2;p.receiveShadow=true;GB.add(p);for(let i=-4;i<5;i++)for(let k=-4;k<4;k++)if((i+k)%2==0){const a=new T.Mesh(new T.PlaneGeometry(.6,.6),mt('#8f6246'));a.rotation.x=-Math.PI/2;a.position.set(i*.6,.002,k*.6);a.receiveShadow=true;GB.add(a)}
 box(9,4,.1,'#d9b98a',0,2,-2.2,{p:GB,semtraco:1});box(9,1.05,.06,'#8a5a3c',0,.52,-2.12,q);box(9,.06,.1,'#6b412b',0,1.08,-2.1,q);
 box(3.4,1.05,.6,'#7b4a30',.1,.52,-1.25,q);box(3.6,.07,.74,'#a4663a',.1,1.08,-1.25,q);for(let i=0;i<4;i++)box(.68,.7,.03,'#925a3a',-1.15+i*.83,.5,-.94,q);
 for(const x of[-1.5,.1,1.7])box(.08,1.35,.08,'#c9a15a',x,1.78,-1.2,q);box(3.4,.12,.12,'#c9a15a',.1,2.46,-1.2,q);for(let i=0;i<7;i++)if(i!=2&&i!=3)cil(.012,1.25,'#c9a15a',-1.3+i*.44,1.78,-1.2,q);
 plano(1.5,.36,tela(1250,300,x=>{x.fillStyle='#5a2f22';x.fillRect(0,0,1250,300);x.strokeStyle='#e8c888';x.lineWidth=14;x.strokeRect(16,16,1218,268);x.font='190px Anton';x.textAlign='center';x.fillStyle='#f3dfb4';x.fillText('CAIXA 2',625,225)}),.1,2.78,-1.15,q);
 plano(.52,.6,tela(520,600,x=>{x.fillStyle='#fbf3df';x.fillRect(0,0,520,600);x.fillStyle='#b5432e';x.fillRect(0,0,520,150);x.fillStyle='#fff';x.font='92px Anton';x.textAlign='center';x.fillText('SEGUNDA',260,112);x.fillStyle='#4a3428';x.font='330px Anton';x.fillText('7',260,500);x.strokeStyle='#4a3428';x.lineWidth=12;x.strokeRect(6,6,508,588)}),-1.95,1.95,-2.1,q);
 const rl=cil(.27,.06,'#f3ead9',2.05,2.65,-2.08,q);rl.rotation.x=Math.PI/2;const a1=box(.02,.17,.02,'#23202b',2.05,2.72,-2.02,{p:GB,semtraco:1}),a2=box(.12,.02,.02,'#23202b',2.10,2.65,-2.02,{p:GB,semtraco:1});
 cil(.16,.3,'#a5522f',1.75,.15,-.6,{p:GB,r2:.2});for(let i=0;i<7;i++){const f=new T.Mesh(new T.ConeGeometry(.07,.62,6),mt(i%2?'#4f7a4a':'#6a9a58'));f.position.set(1.75+Math.sin(i*.9)*.13,.6,-.6+Math.cos(i*.9)*.12);f.rotation.set(Math.cos(i*.9)*.4,0,-Math.sin(i*.9)*.4);f.castShadow=true;GB.add(f)}
 for(const x of[-1.45,-.75]){cil(.12,.04,'#c9a15a',x,.02,.1,q);cil(.02,.8,'#c9a15a',x,.42,.1,q)}const co=box(.7,.04,.04,'#b5432e',-1.1,.76,.1,q);
 const fx=new T.Mesh(new T.PlaneGeometry(1.5,4.6),new T.MeshBasicMaterial({map:conT,transparent:true,blending:T.AdditiveBlending,depthWrite:false,color:'#ffd08a',side:T.DoubleSide}));fx.position.set(-1.3,1.9,-.6);fx.rotation.z=-.62;GB.add(fx)}
const mam=boneco(1.6),men=boneco(1.6),cxa=boneco(1);GB.add(mam,men,cxa);mam.position.set(.32,0,-.2);men.position.set(-.38,0,.05);men.scale.setScalar(.66);cxa.position.set(.1,.1,-1.75);await cxa.des('caixa',{ex:'neutro'});
// rua e van
const GV=new T.Group();S.add(GV);GV.position.x=80;{const q={p:GV};const p=new T.Mesh(new T.PlaneGeometry(24,16),mt('#2c3358'));p.rotation.x=-Math.PI/2;p.receiveShadow=true;GV.add(p);
 box(24,.14,2.3,'#7b84a8',0,.07,-2.6,q);box(24,.16,.12,'#a5aecb',0,.08,-1.42,q);for(let i=-6;i<7;i++){const a=new T.Mesh(new T.PlaneGeometry(.9,.09),gm('#c9cbe0'));a.rotation.x=-Math.PI/2;a.position.set(i*1.8,.004,1.5);GV.add(a);const b=new T.Mesh(new T.PlaneGeometry(.02,2.2),gm('#565f86'));b.rotation.x=-Math.PI/2;b.position.set(i*1.1,.145,-2.6);GV.add(b)}
 const vid=tela(1400,1800,(x,w,h)=>{x.fillStyle='#1c2750';x.fillRect(0,0,w,h);for(let r=0;r<12;r++)for(let c=0;c<9;c++){const v=rnd(r*9+c);x.fillStyle=v>.72?'#ffd98a':v>.6?'#8fb6ff':'#2f3f78';x.fillRect(c*155+12,r*150+10,133,130);if(v>.72&&rnd(r+c*5)>.5){x.fillStyle='#3a2a3a';x.beginPath();x.arc(c*155+80,r*150+86,20,0,7);x.fill();x.fillRect(c*155+56,r*150+104,48,36)}else if(v<=.6){x.fillStyle='rgba(255,255,255,.07)';x.beginPath();x.moveTo(c*155+20,r*150+136);x.lineTo(c*155+90,r*150+12);x.lineTo(c*155+130,r*150+12);x.lineTo(c*155+60,r*150+136);x.fill()}}});
 box(6.2,8,1,'#26336a',.4,4,-4.45,q);plano(5.9,6.2,vid,.4,4.9,-3.93,q);box(6.4,.2,1.3,'#e0402a',.4,1.75,-4.0,q);plano(2.4,.466,tela(1700,330,x=>{x.font='270px Anton';x.textAlign='center';x.letterSpacing='14px';x.strokeStyle='#14121f';x.lineWidth=26;x.strokeText('TV PLANALTO',850,272);x.fillStyle='#fff';x.fillText('TV PLANALTO',850,272)}),.05,2.12,-3.86,{p:GV,tr:1});
 box(2.1,1.5,.1,'#ffe3a0',.4,.88,-3.92,{p:GV,luz:1});for(const x of[-.3,.4,1.1])box(.05,1.5,.06,'#26304f',x,.88,-3.86,{p:GV,semtraco:1});
 for(const[x,h,c]of[[-5.4,5.4,'#1f2a58'],[-3.9,3.6,'#33407a'],[5,6.4,'#1f2a58'],[7,4,'#33407a']]){box(1.9,h,1,c,x,h/2,-4.7,q);for(let r=0;r<h/.5-1;r++)for(let k=0;k<3;k++)if(rnd(r*3+k+x)>.62)box(.28,.26,.02,'#ffd98a',x-.55+k*.55,.6+r*.5,-4.18,{p:GV,luz:1,semtraco:1})}
 cil(.05,3.3,'#3a4470',-1.75,1.65,-1.75,q);box(.8,.06,.1,'#3a4470',-1.4,3.3,-1.75,q);box(.34,.07,.16,'#ffe6a8',-1.1,3.26,-1.75,{p:GV,luz:1});const cn=new T.Mesh(new T.CylinderGeometry(.12,1.25,3.2,30,1,true),new T.MeshBasicMaterial({map:conT,transparent:true,blending:T.AdditiveBlending,depthWrite:false,color:'#ffd79a',side:T.DoubleSide}));cn.position.set(-1.1,1.65,-1.75);GV.add(cn);
 cil(.17,.5,'#4c6b58',2.55,.4,-1.9,{p:GV,r2:.2});cil(.05,.5,'#5b3a34',3.3,.4,-2.1,q);for(const[a,b,c]of[[3.3,1.05,.5],[3.05,.85,.35],[3.55,.88,.36]]){const m=new T.Mesh(new T.IcosahedronGeometry(c,2),mt('#3f6b5a'));m.position.set(a,b,-2.1);m.castShadow=true;GV.add(m)}}
const van=new T.Group();GV.add(van);van.position.set(.1,0,-.75);{const ps=[[-1.3,.26],[-1.34,1.2],[-1.25,1.42],[.5,1.42],[.98,.93],[1.32,.80],[1.36,.26]],fm=(k=0)=>{const p=new T.Shape();ps.forEach(([x,y],i)=>{const cx=0,cy=.8;const X=x+Math.sign(x-cx)*k,Y=y+Math.sign(y-cy)*k;i?p.lineTo(X,Y):p.moveTo(X,Y)});p.closePath();return p};
 const g=new T.ExtrudeGeometry(fm(),{depth:1,bevelEnabled:false});g.translate(0,0,-.5);const m=new T.Mesh(g,mt('#2a2f45'));m.castShadow=true;van.add(m);const e=new T.ExtrudeGeometry(fm(.014),{depth:1.028,bevelEnabled:false});e.translate(0,0,-.514);van.add(new T.Mesh(e,ink));
 const vd=(pts,c,z)=>{const p=new T.Shape();pts.forEach(([x,y],i)=>i?p.lineTo(x,y):p.moveTo(x,y));const m=new T.Mesh(new T.ShapeGeometry(p),gm(c));m.position.z=z;van.add(m);return m};vd([[-.02,.92],[-.02,1.36],[.49,1.36],[.92,.92]],'#14121f',.517);vd([[.02,.955],[.02,1.325],[.47,1.325],[.84,.955]],'#0a0d1c',.519);vd([[.12,.955],[.36,1.325],[.44,1.325],[.2,.955]],'#26345f',.521);
 vd([[-1.3,.62],[-1.3,.66],[1.33,.66],[1.33,.62]],'#171a2b',.517);vd([[-.1,.3],[-.1,1.38],[-.08,1.38],[-.08,.3]],'#171a2b',.517);vd([[-.3,.78],[-.3,.82],[-.16,.82],[-.16,.78]],'#5a6489',.517);
 const pb=new T.Mesh(new T.PlaneGeometry(.92,.64),gm('#0d1226'));pb.position.set(.755,1.18,0);pb.rotation.set(0,Math.PI/2,0);pb.rotation.order='ZYX';pb.rotation.z=.775;van.add(pb);
 for(const z of[-.36,.36])box(.03,.12,.2,'#8d94ad',1.365,.62,z,{p:van});box(.06,.1,1.0,'#171a2b',1.37,.33,0,{p:van});
 for(const x of[-.82,.86])for(const z of[-.46,.46]){const w=cil(.25,.16,'#14121f',x,.25,z,{p:van});w.rotation.x=Math.PI/2;const c=cil(.12,.18,'#7a83a5',x,.25,z,{p:van});c.rotation.x=Math.PI/2}
 van.rotation.y=-.42}
// ---- direcao
const P2=L.p2.t-.18,A2=L.hb2.t,A3=L.hb3.t,AN=L.n1.t,w=L.n1.w,JOGA=L.hb3.w[7][1]-.05,CORTE=w[6][1]-.12,REW=AN-.45;
const blk=t=>{const p=(t+1.9)%2.9;return p<.12};
const boca=(t)=>{for(const k of['hb1','hb2','hb3']){const i=Math.floor((t-L[k].t)*30);if(i>=0&&i<D.M[k].length)return D.M[k][i]>.22?D.M[k][i]:0}return 0};
const out=document.getElementById('o'),X=out.getContext('2d'),B=document.createElement('canvas');B.width=270;B.height=480;const bx=B.getContext('2d');
function txt(s,x,y,z,f,st=0,al='center'){X.font=z+'px Anton';X.textAlign=al;X.lineJoin='round';if(st){X.strokeStyle='#0b0a12';X.lineWidth=st;X.strokeText(s,x,y)}X.fillStyle=f;X.fillText(s,x,y)}
function em(x,y,s,f,r=0){X.save();X.translate(x,y);X.rotate(r);X.scale(s,s);f();X.restore()}
function legenda(t){for(const l of D.L){if(t<l.w[0][1]-.05||t>l.w.at(-1)[2]+.3)continue;let k=0;l.w.forEach((q,i)=>{if(q[1]<=t+.04)k=i});let gs=[],c=[];l.w.forEach((q,i)=>{c.push(i);if(c.length==3||/[.?!…]$/.test(q[0])){gs.push(c);c=[]}});if(c.length)gs.push(c);const g=gs.find(q=>q.includes(k));if(t>l.w[g.at(-1)][2]+.45)return;const ws=g.map(i=>l.w[i][0].toUpperCase()),gr=l.id=='hb2',z=gr?178:ws.join(' ').length>18?84:104;
 em(540,gr?1500:1540,.86+.14*bk((t-l.w[g[0]][1])/.16),()=>{X.font=z+'px Anton';const sp=X.measureText(' ').width+4,wd=ws.map(q=>X.measureText(q).width),tt=wd.reduce((a,b)=>a+b)+sp*(ws.length-1);let x=-tt/2;ws.forEach((q,i)=>{txt(q,x,0,z,g[i]==k?(gr?'#ff4a30':'#ffd23f'):'#fff',26,'left');x+=wd[i]+sp})});return}}
window.frame=async(f)=>{const t0=f/30;if(t0>=P2)return frame2(t0);G1.visible=true;GB.visible=GV.visible=false;let t=t0;const rew=t0>=REW&&t0<REW+.95,real=t0>=CORTE;
 if(rew)t=mix(REW,A2+.6,ez((t0-REW)/.95));else if(t0>=REW+.95&&!real)t=A2+.6; // volta a fita
 let o={ex:'firme',armL:'frente',armR:'frente',blink:blk(t),t,talk:0,tilt:1.5*Math.sin(t*2)},papel=true,cam,al,fov=30,verm=0,frio=0,shk=0;
 if(t0<REW)o.talk=boca(t);
 if(real){const u=t0-CORTE,q=u/(P2-CORTE);frio=1;o={ex:u>2.2?'preocupado':'neutro',armL:'frente',armR:'frente',blink:(u>1.0&&u<1.12)||(u>3.0&&u<3.14),t:t0,tilt:-3*ez((u-1.9)/.8),talk:0};
  cam=[mix(-.55,-.28,ez(q)),mix(1.72,1.42,ez(q)),mix(5.6,4.2,ez(q))];al=[mix(.12,.0,ez(q)),mix(1.18,1.12,ez(q)),0];fov=mix(36,31,ez(q))}
 else if(t<A2){const q=ez(t/A2);cam=[mix(.42,.10,q),mix(1.22,1.30,q),mix(3.35,2.65,q)];al=[0,mix(1.18,1.27,q),0];o.ex=t<.9?'neutro':'firme';verm=.25*q}
 else if(t<A3){const u=t-A2;const p=eo(u/.13);cam=[-.06,1.33,mix(2.5,1.42,p)+.05*u];al=[0,1.355,0];verm=1;shk=u<.5?(1-u/.5)*.022:0;o.blink=false}
 else{const u=t-A3,q=ez(u/3.2);cam=[mix(-1.35,-.85,q),mix(.86,1.02,q),mix(2.75,3.25,q)];al=[0,1.16,0];fov=34;verm=.75;const j=ez((t-JOGA+.18)/.3)*(1-.75*ez((t-JOGA-.55)/.7));if(t>JOGA-.18){papel=t<JOGA;o.armL=o.armR='baixo';o.aL=138*j;o.aR=-138*j;o.tilt=0}}
 const vj=t-JOGA;
 C.fov=fov;C.position.set(cam[0]+Math.sin(t0*97)*shk+.006*Math.sin(t0*1.7),cam[1]+Math.cos(t0*83)*shk+.005*Math.sin(t0*2.3),cam[2]);C.lookAt(...al);C.updateProjectionMatrix();
 let ex='';if(papel){const m=5.5*Math.sin(t*2.1)*.3;o.aL=14+m;o.aR=-14-m;const sh=(x,g)=>`<g transform="rotate(${g} -4 -250)"><rect x="${x-39}" y="-306" width="78" height="104" rx="3" fill="#fbf7ec" stroke="#23202b" stroke-width="5"/>`;ex=sh(3,4)+'</g>'+sh(-3,-3)+`<rect x="-34" y="-296" width="32" height="7" fill="#e0402a"/>${[0,1,2,3,4,5,6].map(i=>`<rect x="-34" y="${-280+i*10}" width="${i%3==2?36:60}" height="3.5" fill="#7d8398"/>`).join('')}</g>`+[1,-1].map(q=>`<g transform="rotate(${q>0?o.aR:o.aL} ${66*q} -322)"><circle cx="0" cy="-212" r="17" fill="#e8b58f" stroke="#23202b" stroke-width="5"/></g>`).join('')}
 await hel.des('helena',o,ex);hel.rotation.y=Math.atan2(cam[0],cam[2])*.75;op1.rotation.y=op2.rotation.y=0;op1.visible=c1.visible=real;op2.position.x=-2.45;
 pap.forEach((p,i)=>{if(papel){p.position.y=-5}else{const u=Math.max(0,vj),a=rnd(i+3)*1.6-.8;p.position.set(a*u*1.15,.95+(3.1+rnd(i))*u-2.9*u*u*.8,.2+(rnd(i+9)*.9)*u);if(p.position.y<.66)p.position.y=.66;p.rotation.set(u*(4+rnd(i)*5),u*(3+rnd(i+5)*4),u*3*(rnd(i+2)-.5))}});
noar.visible=!(t0<A2-.05);
 const K=v=>new T.Color(v);ver.intensity=26*verm;key.intensity=real?24:mix(38,17,verm);key.color.set(real?'#cfe0ff':'#fff0d2');azu.intensity=real?14:9;cones.forEach((c,i)=>{c.material.color.set(verm>.5?'#ff7a5c':'#ffffff');c.material.opacity=.75+.12*Math.sin(t0*2+i)});
 const um=hel.m.material.uniforms;lg.visible=false;telao.visible=true;telao2.visible=false;GP.visible=false;hel.visible=true;op2.visible=real;um.tom.value.copy(real?K('#d5e2ff').convertLinearToSRGB():K('#fff8ee').convertLinearToSRGB().lerp(K('#ffc4b4').convertLinearToSRGB(),verm));um.cont.value.set(...(real?[.10,.30,.60]:[mix(.15,.95,verm),mix(.35,.16,verm),mix(.6,.08,verm)]));um.lado.value=1;
 nb.m.material.color.set(real?'#e0402a':(t0*2.2%1<.62||t<A2?'#ff4a30':'#8a2418'));telao.material.color.set(verm>.5?'#ff9a8a':real?'#b9cdf5':'#ffffff');
 for(let i=0;i<pn;i++){pv[i*3]=(rnd(i)-.5)*5+Math.sin(t0*.3+i)*.1;pv[i*3+1]=(rnd(i+200)*3.2+t0*.06*(1+rnd(i)))%3.2;pv[i*3+2]=(rnd(i+400)-.6)*4}pg.attributes.position.needsUpdate=true;
 R.render(S,C);
 X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.globalCompositeOperation='source-over';X.filter=rew||(!real&&t0>=REW)?'saturate(.25) contrast(1.15)':'none';X.drawImage(R.domElement,0,0);X.filter='none';
 bx.filter='brightness(.52) contrast(3) blur(6px)';bx.globalCompositeOperation='source-over';bx.drawImage(R.domElement,0,0,270,480);X.globalCompositeOperation='lighter';X.globalAlpha=.32;X.drawImage(B,0,0,W,H);X.globalAlpha=1;X.globalCompositeOperation='source-over';
 const v=X.createRadialGradient(540,860,620,540,960,1250);v.addColorStop(0,'rgba(5,3,15,0)');v.addColorStop(1,verm>.5&&!real?'rgba(40,2,6,.8)':'rgba(5,3,15,.72)');X.fillStyle=v;X.fillRect(0,0,W,H);
 if(!real&&t0>=REW){for(let i=0;i<9;i++){const y=(rnd(i+Math.floor(t0*24)*5))*H,h=8+rnd(i*3+f)*50,dx=(rnd(i+f)-.5)*(rew?170:40);X.drawImage(out,0,y,W,h,dx,y,W,h)}X.fillStyle='rgba(255,255,255,.05)';for(let y=0;y<H;y+=6)X.fillRect(0,y,W,2);if(rew||t0*3%1<.7){txt(rew?'◀◀':'❚❚',150,350,90,'#fff',16)}}
 const fl=(a,d,c)=>{if(t0>=a&&t0<a+d){X.globalAlpha=.75*(1-(t0-a)/d);X.fillStyle=c;X.fillRect(0,0,W,H);X.globalAlpha=1}};fl(A2,.16,'#ff5a3c');fl(CORTE,.12,'#0b0a12');
 if(t0<A2-.05){const s=bk((t0+.3)/.3);em(540,330,s,()=>{X.fillStyle='#e0402a';X.fillRect(-270,-215,540,72);txt('TV PLANALTO · AO VIVO',0,-160,48,'#fff');txt('E SE ELA FALASSE',0,0,96,'#fff',24);txt('A VERDADE AO VIVO?',0,122,122,'#ffd23f',28)})}
 else txt('NEXO · PARTE 3',1030,190,40,'#fff',11,'right');
 legenda(t0);
 return out.toDataURL('image/jpeg',.94)};

const P3=L.p3.t,w3=L.p3.w,P4=L.p4.t,HH=L.h.t,P4B=L.p4b.t,P5=L.p5.t,VN=L.van.t,TRAVA=w3[4][1],OLHAR=w3[12][1]-.1,LEMB=w3[17][1]-.12,PAL=L.p4.w[6][1]-.1,FIM=D.tot-2.95,CTA=P5-.78;
const bl=(t,...a)=>a.some(x=>t>x&&t<x+.13);
async function frame2(t){let o={ex:'neutro',armL:'frente',armR:'frente',t,talk:0,tilt:1.2*Math.sin(t*1.5),blink:bl(t,P2+1.2,P2+4.4,OLHAR+.5,PAL-1.2,P5+1.6,P5+3.5)},cam,al,fov=30,set=G1,tom='#d5e2ff',ct=[.10,.30,.60],cn=1,sep=0,vig='rgba(5,3,15,.72)',trem=0,modo=t>=TRAVA,no=true,ins=0,semcone=t>=TRAVA&&t<OLHAR,showP=false,lum=24,ops=false;
 if(t<TRAVA){const q=(t-P2)/(TRAVA-P2),a=t<P2+3.1;if(a){const k=ez((t-P2)/3.1);cam=[mix(1.5,1.05,k),1.35,mix(2.5,2.35,k)];al=[.02,1.22,0]}else{const k=ez((t-P2-3.1)/(TRAVA-P2-3.1));cam=[mix(-.35,-.10,k),mix(.92,1.0,k),mix(3.7,3.3,k)];al=[mix(.12,.04,k),mix(1.42,1.62,k),-.6];fov=36}}
 else if(t<OLHAR){const u=t-TRAVA,k=ez(u/3);cam=[mix(-.1,.0,k),mix(1.35,1.98,k),mix(1.6,.95,k)];al=[0,mix(1.75,2.20,k),-3.1];fov=34;trem=u<.4?(1-u/.4)*.03:0}
 else if(t<LEMB){const k=ez((t-OLHAR)/(LEMB-OLHAR));o.ex='triste';o.tilt=-3;cam=[mix(.35,.18,k),1.33,mix(2.35,1.75,k)];al=[.0,1.30,0]}
 else if(t<P4-.2){const k=ez((t-LEMB)/(P4-.2-LEMB));set=GB;sep=1;cam=[40+mix(-.75,-.35,k),mix(1.25,1.02,k),mix(4.2,3.5,k)];al=[40+mix(.06,.02,k),mix(1.2,.98,k),-.3];fov=33;vig='rgba(50,22,4,.62)'}
 else if(t<PAL){const k=ez((t-P4)/(PAL-P4));o.ex='preocupado';cam=[mix(-.3,-.12,k),1.31,mix(2.15,1.85,k)];al=[0,1.31,0]}
 else if(t<P4B-.1){const k=ez((t-PAL)/(HH-PAL)),k2=ez((t-HH)/2.6);showP=true;ins=ez((t-HH-.15)/1.3);cam=[mix(.22,.0,k),mix(1.02,1.12,k),mix(3.7,3.35,k)-.22*k2];al=[0,mix(1.42,1.47,k),0];fov=34;o.ex=t>HH-.6?'firme':'preocupado';o.tilt=0;const i=Math.floor((t-HH)*30);o.talk=i>=0&&i<D.M.h.length&&D.M.h[i]>.22?D.M.h[i]:0;tom=t>HH?'#fff0dc':'#d5e2ff';ct=t>HH?[.95,.62,.15]:ct}
 else if(t<CTA){const k=ez((t-P4B)/(CTA-P4B));cam=[mix(-.65,-.5,k),1.6,mix(5.5,5.1,k)];al=[.14,1.2,0];fov=35;ops=true}
 else if(t<VN-.25){const u=t-CTA,k=ez((t-P5-1.9)/2.6);no=t<P5-.2;cn=no?1:.25;lum=no?24:9;if(t<P5+1.9){cam=[mix(-.9,-.7,ez(u/2.6)),1.3,mix(4.4,4.0,ez(u/2.6))];al=[.05,1.25,0];fov=34;if(no)o.ex='neutro'}else{cam=[mix(.12,.03,k),1.33,mix(2.3,1.75,k)];al=[0,1.31,0];o.ex='triste';o.tilt=-2.5;if(!no){tom='#a9bdec'}}if(!no)tom='#a9bdec'}
 else{const k=ez((t-VN)/(D.tot-VN-1));set=GV;cam=[80+mix(3.4,1.75,k),mix(1.75,1.25,k),mix(6.6,2.55,k)];al=[80+mix(.1,.35,k),mix(1.9,1.10,k),mix(-1.6,-.55,k)];fov=mix(40,34,k)}
 G1.visible=set===G1;GB.visible=set===GB;GV.visible=set===GV;
 C.fov=fov;C.position.set(cam[0]+Math.sin(t*97)*trem+.006*Math.sin(t*1.7),cam[1]+Math.cos(t*83)*trem+.005*Math.sin(t*2.3),cam[2]);C.lookAt(...al);C.updateProjectionMatrix();
 const K=v=>new T.Color(v).convertLinearToSRGB(),ox=set===GB?40:set===GV?80:0;key.position.x=(set===GV?-2.4:-1.6)+ox;key.target.position.x=ox;key.position.z=set===GV?3.2:2.9;key.position.y=set===GV?5:3.4;S.fog.far=set===GV?20:13;azu.position.x=1.9+ox;ver.intensity=0;
 if(set===G1){desTelao(modo?TRAVA:t,modo);telao.visible=false;telao2.visible=true;telao2.material.color.set(no?'#ffffff':'#46548a');
  const m=1.65*Math.sin(t*2.1);if(o.armL=='frente'){o.aL=14+m;o.aR=-14-m}
  const sh=(x,g)=>`<g transform="rotate(${g} -4 -250)"><rect x="${x-39}" y="-306" width="78" height="104" rx="3" fill="#fbf7ec" stroke="#23202b" stroke-width="5"/>`,ex=sh(3,4)+'</g>'+sh(-3,-3)+`<rect x="-34" y="-296" width="32" height="7" fill="#e0402a"/>${[0,1,2,3,4,5,6].map(i=>`<rect x="-34" y="${-280+i*10}" width="${i%3==2?36:60}" height="3.5" fill="#7d8398"/>`).join('')}</g>`+[1,-1].map(q=>`<g transform="rotate(${q>0?o.aR:o.aL} ${66*q} -322)"><circle cx="0" cy="-212" r="17" fill="#e8b58f" stroke="#23202b" stroke-width="5"/></g>`).join('');
  await hel.des('helena',o,ex);hel.rotation.y=Math.atan2(cam[0],cam[2])*.75;hel.visible=!(t>=TRAVA&&t<OLHAR);pap.forEach(p=>p.position.y=-5);c1.visible=op1.visible=op2.visible=ops;if(ops){op1.position.set(1.02,0,2.55);op2.position.set(-.98,0,2.3)}
  GP.visible=showP;if(showP){desTp(ins,t);GP.scale.setScalar(.74);GP.position.set(0,1.93,.55);GP.rotation.x=.10}
  noar.visible=!showP&&!(t>=TRAVA&&t<OLHAR);nb.m.material.color.set(no?'#e0402a':'#4a2430');key.intensity=lum;key.color.set('#cfe0ff');azu.intensity=no?14:7;cones.forEach((c,i)=>{c.material.color.set('#ffffff');c.material.opacity=semcone?0:(.75+.12*Math.sin(t*2+i))*cn});
  const um=hel.m.material.uniforms;um.tom.value.copy(K(tom));um.cont.value.set(...ct);lg.visible=t>P5-.7&&t<P5+1.9}
 else if(set===GB){key.intensity=40;key.color.set('#ffd9a0');azu.intensity=0;const u=t-LEMB;await mam.des('maeH',{ex:'triste',tilt:3,t,blink:bl(t,LEMB+1.5)});await men.des('menina',{ex:u>1.3?'triste':'preocupado',tilt:-5*ez(u/.8),t,blink:bl(t,LEMB+1.0)});for(const b of[mam,men,cxa]){b.m.material.uniforms.tom.value.copy(K('#ffe6c4'));b.m.material.uniforms.cont.value.set(.55,.34,.08);b.m.material.uniforms.lado.value=-1;b.rotation.y=Math.atan2(cam[0]-40,cam[2])*.6}}
 else{key.intensity=55;key.color.set('#aebfff');azu.intensity=6;van.position.y=0}
 const pc=set===G1?0:ox;for(let i=0;i<pn;i++){pv[i*3]=pc+(rnd(i)-.5)*5+Math.sin(t*.3+i)*.1;pv[i*3+1]=(rnd(i+200)*3.2+t*.06*(1+rnd(i)))%3.2;pv[i*3+2]=(rnd(i+400)-.6)*4}pg.attributes.position.needsUpdate=true;
 R.render(S,C);X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.globalCompositeOperation='source-over';X.filter=sep?'sepia(.38) saturate(1.05)':'none';X.drawImage(R.domElement,0,0);X.filter='none';
 bx.filter='brightness(.52) contrast(3) blur(6px)';bx.globalCompositeOperation='source-over';bx.drawImage(R.domElement,0,0,270,480);X.globalCompositeOperation='lighter';X.globalAlpha=.32;X.drawImage(B,0,0,W,H);X.globalAlpha=1;X.globalCompositeOperation='source-over';
 const v=X.createRadialGradient(540,860,620,540,960,1250);v.addColorStop(0,'rgba(5,3,15,0)');v.addColorStop(1,vig);X.fillStyle=v;X.fillRect(0,0,W,H);
 if(t>=TRAVA&&t<TRAVA+.35)for(let i=0;i<8;i++){const y=rnd(i+Math.floor(t*30)*5)*H,h=10+rnd(i*3+Math.floor(t*30))*60,dx=(rnd(i+Math.floor(t*30)*2)-.5)*150;X.drawImage(out,0,y,W,h,dx,y,W,h)}
 const fl=(a,d,c)=>{if(t>=a&&t<a+d){X.globalAlpha=.8*(1-(t-a)/d);X.fillStyle=c;X.fillRect(0,0,W,H);X.globalAlpha=1}};fl(TRAVA,.12,'#fff');fl(LEMB,.45,'#ffe2b0');fl(P4-.2,.35,'#ffe2b0');fl(VN-.25,.35,'#05030f');fl(P4B-.1,.12,'#05030f');
 const tag=(s,a,b)=>{if(t<a||t>b)return;const p=eo((t-a)/.3);X.font='46px Anton';const w=X.measureText(s).width+70;X.save();X.translate(-w+(w+0)*p,230);X.fillStyle='#e0402a';X.beginPath();X.moveTo(0,0);X.lineTo(w,0);X.lineTo(w-22,74);X.lineTo(0,74);X.fill();txt(s,30,54,46,'#fff',0,'left');X.restore()};
 tag('TV PLANALTO · AO VIVO',P2,TRAVA);tag('HELENA · 8 ANOS',LEMB+.1,P4-.25);tag('RUA AO LADO DA TV',VN-.1,FIM);
 if(t>P2+.1&&t<P2+2.2)em(540,470,bk((t-P2-.1)/.25),()=>txt('8 ANOS NO AR',0,0,150,'#fff',30));
 if(t>CTA&&t<P5+.25)em(400,520,bk((t-CTA)/.2),()=>{X.fillStyle='#fff';X.strokeStyle='#23202b';X.lineWidth=12;X.lineJoin='round';X.beginPath();X.roundRect(-250,-130,500,190,40);X.moveTo(-120,60);X.lineTo(-190,130);X.lineTo(-40,60);X.fill();X.stroke();X.fillRect(-116,40,74,22);txt('CORTOU!',0,22,140,'#23202b')});
 if(!showP)txt('NEXO · PARTE 3',1030,190,40,'#fff',11,'right');if(t<FIM)legenda(t);
 const u=t-FIM;if(u>0){X.globalAlpha=.68*ez(u/.35);X.fillStyle='#05030f';X.fillRect(0,0,W,H);X.globalAlpha=1;em(540,690,bk(u/.3),()=>{txt('SERÁ QUE',0,0,130,'#fff',28);txt('ALGUÉM PERCEBEU?',0,160,140,'#ffd23f',30)});if(u>.7)em(540,1010,bk((u-.7)/.25),()=>{txt('CONTINUA…',0,0,84,'#fff',20);X.fillStyle='#e0402a';X.strokeStyle='#fff';X.lineWidth=9;X.beginPath();X.roundRect(-370,60,740,140,70);X.fill();X.stroke();txt('SIGA PARA A PARTE 4',0,156,76,'#fff')})}
 return out.toDataURL('image/jpeg',.94)}
window.PRONTO=1;
