// FABRICA DE HISTORINHAS V1: le o roteiro com direcao (parte.json) e o tempo das falas (tempo.json) e desenha cada quadro.
import * as B from './base.js';import * as N from './cenarios.js';
const {T,S,C,R,W,H,cl,ez,eo,bk,mix,rnd,boneco,U,G1,GB,GV,GP,hel,mam,men,cxa,op1,op2,c1,key,ver,azu,noar,nb,cones,telao,telao2,desTelao,lg,pap,pg,pv,pn}=B,{SETS}=N;
const J=async f=>(await fetch(f)).json(),D=await J('tempo.json'),P=await J('parte.json');for(const s of Object.values(SETS))if(s.g.parent!==S)S.add(s.g);
[hel,mam,men,cxa,op1,op2].forEach(b=>b.visible=false);pap.forEach(p=>p.position.y=-5);GP.visible=false;
// elenco sob demanda
const EL={};const ator=(n,i=0)=>{const k=n+i;if(!EL[k]){const b=boneco(n==P.foco?2.6:2);S.add(b);EL[k]=b}return EL[k]};
const NOME={h:'helena',r:'rafael',c:'claudio',d:'davi'};
const PLANOS=[];D.L.forEach((l,i)=>{const d=P.linhas[i].dir,fim=i+1<D.L.length?D.L[i+1].t0:D.fim;let a=l.t0;d.forEach((p,k)=>{const b=k==d.length-1?fim:l.t0+(fim-l.t0)*p.ate;PLANOS.push({...p,i,a,b,q:P.linhas[i].q});a=b})});
const planoEm=t=>PLANOS.find(p=>t<p.b)||PLANOS.at(-1);
const out=document.getElementById('o'),X=out.getContext('2d'),Bc=document.createElement('canvas');Bc.width=270;Bc.height=480;const bx=Bc.getContext('2d');
function txt(s,x,y,z,f,st=0,al='center'){X.font=z+'px Anton';X.textAlign=al;X.lineJoin='round';if(st){X.strokeStyle='#0b0a12';X.lineWidth=st;X.strokeText(s,x,y)}X.fillStyle=f;X.fillText(s,x,y)}
function em(x,y,s,f){X.save();X.translate(x,y);X.scale(s,s);f();X.restore()}
const cabe=(s,z,m=980)=>{X.font=z+'px Anton';const w=X.measureText(s).width;return w>m?Math.floor(z*m/w):z};
const quebra=(s,z,m)=>{X.font=z+'px Anton';const o=[];let l='';for(const p of s.split(' ')){if(l&&X.measureText(l+' '+p).width>m){o.push(l);l=p}else l=l?l+' '+p:p}o.push(l);return o};
let ultLeg=null;function legenda(t){ultLeg=null;for(const l of D.L){if(!l.w.length||t<l.w[0][1]-.05||t>l.w.at(-1)[2]+.3)continue;let k=0;l.w.forEach((q,i)=>{if(q[1]<=t+.04)k=i});let gs=[],c=[];l.w.forEach((q,i)=>{c.push(i);if(c.length==3||/[.?!…]$/.test(q[0])){gs.push(c);c=[]}});if(c.length)gs.push(c);const g=gs.find(q=>q.includes(k));if(t>l.w[g.at(-1)][2]+.45)return;const ws=g.map(i=>l.w[i][0].toUpperCase()),per=l.q!='n',z=cabe(ws.join('  '),104,960),y=1540;
 em(540,y,.86+.14*bk((t-l.w[g[0]][1])/.16),()=>{X.font=z+'px Anton';const sp=X.measureText(' ').width+4,wd=ws.map(q=>X.measureText(q).width),tt=wd.reduce((a,b)=>a+b)+sp*(ws.length-1);ultLeg=[540-tt/2,y-z,540+tt/2,y+16];let x=-tt/2;if(per){const n=NOME[l.q].toUpperCase().replace('CLAUDIO','CLÁUDIO');X.font='44px Anton';const nw=X.measureText(n).width+44;X.fillStyle='#e0402a';X.fillRect(-nw/2,-z-74,nw,62);txt(n,0,-z-26,44,'#fff')}ws.forEach((q,i)=>{txt(q,x,0,z,g[i]==k?'#ffd23f':'#fff',26,'left');x+=wd[i]+sp})});return}}
const OBJ={copo:`<rect x="-30" y="-262" width="60" height="62" rx="9" fill="#f3ead9" stroke="#23202b" stroke-width="5"/><rect x="-25" y="-257" width="50" height="11" rx="5" fill="#4a2b1c"/>`,celular:`<rect x="-27" y="-300" width="54" height="98" rx="9" fill="#15161c" stroke="#23202b" stroke-width="5"/><rect x="-21" y="-292" width="42" height="82" rx="4" fill="#a9d8ff"/>`,algodao:`<ellipse cx="0" cy="-226" rx="30" ry="22" fill="#fff" stroke="#23202b" stroke-width="5"/>`};
let CX={};
function camera(p,s,k){let c,a,f=30;const al=p.alvo&&s.pos[p.alvo]?s.pos[p.alvo]:(p.quem&&p.quem[0]?s.pos[p.quem[0][1]]:[0,0]),e=al[2]||1,by=al[3]||0,x=al[0],z=al[1],y=1.33*e+by,m=p.mov||'entra',en=m=='entra'?mix(1,.86,k):m=='sai'?mix(.88,1.02,k):1,lado=(p.lado||0)+(m=='lado'?mix(-.35,.35,k):0);
 if(p.cam=='close'){c=[x+lado*.6+.12*(1-k),y,z+2.2*en];a=[x,y,z]}
 else if(p.cam=='olhos'){c=[x,y+.03,z+1.5*en];a=[x,y+.03,z]}
 else if(p.cam=='medio'){c=[x+lado,y-.05,z+3.1*en];a=[x,y-.17,z]}
 else if(p.cam=='baixo'){c=[x+lado-.5,y-.55,z+2.7*en];a=[x,y-.12,z];f=33}
 else if(p.cam=='dois'){const q=s.pos[p.quem[1][1]],mx=(x+q[0])/2;c=[mx+lado,1.36,Math.max(z,q[1])+4.7*en];a=[mx,1.14,(z+q[1])/2];f=33}
 else if(p.cam=='ponto'){const q=s.pontos[p.ponto],r=p.ate2?s.pontos[p.ate2]:null;c=[...q[0]];a=[...q[1]];f=q[2];if(r){c=c.map((v,i)=>mix(v,r[0][i],k));a=a.map((v,i)=>mix(v,r[1][i],k));f=mix(f,r[2],k)}else{c=c.map((v,i)=>mix(a[i],v,m=='sai'?mix(.85,1.1,k):mix(1.08,.88,k)))}}
 else{const q=s.aberto;c=[...q[0]];a=[...q[1]];f=q[2];c=c.map((v,i)=>mix(a[i],v,m=='sai'?mix(.8,1,k):mix(1.02,.8,k)));c[0]+=lado}
 return [c,a,f]}
window.frame=async(f,so)=>{const t=f/30,p=planoEm(t),s=SETS[p.set],k=ez((t-p.a)/(p.b-p.a)),fx=p.fx||[],tem=n=>fx.includes(n),u=t-p.a;
 for(const[n,q]of Object.entries(SETS))q.g.visible=n==p.set;for(const b of Object.values(EL))b.visible=false;[op1,op2,hel].forEach(b=>b.visible=false);
 const[c,a,fov]=camera(p,s,k),tr=tem('treme')&&u<.5?(1-u/.5)*.022:0;C.fov=fov;C.position.set(s.x+c[0]+Math.sin(t*97)*tr+.006*Math.sin(t*1.7),c[1]+Math.cos(t*83)*tr+.005*Math.sin(t*2.3),c[2]);C.lookAt(s.x+a[0],a[1],a[2]);C.updateProjectionMatrix();
 const Lz={...s.luz,...(tem('susto')?{key:15,cor:'#ff9a80',tom:'#ffc4b4',cont:[.95,.16,.08]}:tem('azul')?{key:16,cor:'#8fb8ff',azu:16,tom:'#cdd3f2',cont:[.25,.6,1]}:tem('escuro')?{key:10,cor:'#cfb0a0',azu:2,tom:'#a58f98',cont:[.35,.22,.2]}:{})},Kc=v=>new T.Color(v).convertLinearToSRGB();
 key.intensity=Lz.key;key.color.set(Lz.cor);key.position.set(s.x-1.6,p.set=='rua_tv'?5:3.4,p.set=='rua_tv'?3.2:3.0);key.target.position.set(s.x,.8,0);azu.intensity=Lz.azu;azu.position.x=s.x+1.9;ver.intensity=tem('susto')?20:0;ver.position.x=s.x+1.5;S.fog.far=p.set=='rua_tv'?20:p.set=='mensagens'?40:13;
 // elenco da cena
 CX={};const cont={};for(const q of p.quem||[]){const[n,on,ex,o={}]=q,b=ator(n,cont[n]=(cont[n]??-1)+1),ps=s.pos[on],i=P.linhas[p.i],fala=D.L[p.i],bo=D.M[p.i]||[],ix=Math.floor((t-fala.t)*30),fl=NOME[p.q]==n&&ix>=0&&ix<bo.length&&bo[ix]>.22?bo[ix]:0,h=n.charCodeAt(1)*.37,bl=((t+h)%3.1)<.12;
  const E={ex:(o.vira&&(t-p.a)/(p.b-p.a)>.55)?o.vira:ex,blink:bl,t:t+h,talk:fl,tilt:(o.tilt||0)+1.3*Math.sin(t*1.5+h),armL:'baixo',armR:'baixo'};let extra='';
  if(o.obj){E.armL=E.armR='frente';const m=1.4*Math.sin(t*2.1+h)+(o.aperta?1.5*Math.sin(t*31)*.5:0);E.aL=14+m;E.aR=-14-m;extra=OBJ[o.obj]+[1,-1].map(w=>`<g transform="rotate(${w>0?E.aR:E.aL} ${66*w} -322)"><circle cx="0" cy="-212" r="17" fill="${B.PERS[n].pele}" stroke="#23202b" stroke-width="5"/></g>`).join('')}
  if(o.aL!=null)E.aL=o.aL+3*Math.sin(t*2);if(o.aR!=null)E.aR=o.aR-3*Math.sin(t*2);
  await b.des(n,E,extra);b.visible=true;const e=(ps[2]||1),dx=o.entra?mix(o.entra,0,eo(u/1.1)):o.sai?o.sai*ez((u-.15)/1.2):0;b.position.set(s.x+ps[0]+dx,(ps[3]||0)+(dx?Math.abs(Math.sin(u*9))*.03*(o.sai?1:1-eo(u/1.1)):0),ps[1]);b.scale.setScalar(e);b.rotation.y=Math.atan2(c[0]-ps[0],c[2]-ps[1])*.75;
  const m=b.m.material.uniforms;m.tom.value.copy(Kc(Lz.tom));m.cont.value.set(...Lz.cont);m.lado.value=o.lado||1;CX[n+cont[n]]={b,e,ps,foco:q===p.quem[0]&&!(o.entra&&u<1.3)&&!o.sai}}
 // vida de cada cenario
 if(p.set=='camarim'){const ap=tem('apaga')?Math.floor(u/((p.b-p.a)*.8)*13):0;N.lampadas.forEach((l,i)=>{const on=!tem('escuro')&&i>=ap;l.material.color.set(on?'#fff0c0':'#5a4a4a');l.scale.setScalar(on?1+.04*Math.sin(t*3+i):.92)});const vb=tem('vibra')&&(t*1.05%1)<.55;N.telaCel(tem('vibra'),t);N.celular.position.set(-.17+(vb?.004*Math.sin(t*170):0)+(tem('vibra')?.02*k:0),.655,.60+(vb?.003*Math.cos(t*150):0));N.celular.rotation.y=.12+(vb?.03*Math.sin(t*140):0)+(tem('vibra')?.12*k:0);if(tem('apaga'))key.intensity=mix(30,8,cl(ap/13));if(tem('vibra')){azu.position.set(s.x-.17,1.0,.9);azu.intensity=vb?3.2:1.6}else azu.position.set(s.x+1.9,1.8,-1.2)}else azu.position.set(s.x+1.9,1.8,-1.2);
 if(p.set=='mensagens'){const g=tem('grande'),ej=tem('emoji');N.baloes.forEach((m,i)=>{const w=((i/6+u*.10)%1);m.visible=!g&&!ej;m.position.set((i%2?1:-1)*(.62+.12*Math.sin(i)),-.4+w*3.9,-.35-.25*(i%3));m.rotation.z=.04*Math.sin(i*3+t)});N.grande.visible=g||ej;N.grande.scale.setScalar((g?bk(u/.3):1)*.49);N.grande.position.set(0,g?1.62:1.78,-.6);N.emoji.visible=ej;N.emoji.scale.setScalar(bk((u-.7)/.25));N.emoji.position.set(.0,1.08+.02*Math.sin(t*4),-.45)}
 if(p.set=='cafe'){N.GL.visible=p.cam!='ponto'&&p.alvo!='balcao';{const bo=D.M[p.i]||[],ix=Math.floor((t-D.L[p.i].t)*30);N.telaTV(tem('chiado')||(tem('rosto')&&u<.5)?'chiado':tem('rosto')?'claudio':'jornal',t,p.q=='c'&&ix>=0&&ix<bo.length?bo[ix]:0)}N.janela(tem('van')?k:null);if(tem('chiado')||tem('rosto')){azu.position.set(s.x+.9,2.3,-.6);azu.intensity=16+6*Math.sin(t*40)}N.vapor.forEach((m,i)=>{const w=(t*.33+i/8)%1,x=i%2?.36:-.36;m.position.set(x*.78+.03*Math.sin(t*2+i),.72+w*.5,.62);m.scale.setScalar(.6+w*1.5);m.material.opacity=(1-w)*.75;m.visible=!!tem('vapor')})}
 if(p.set=='estudio'){telao.visible=false;telao2.visible=true;desTelao(t,false);c1.visible=false;lg.visible=false}
 for(let i=0;i<pn;i++){pv[i*3]=s.x+(rnd(i)-.5)*5+Math.sin(t*.3+i)*.1;pv[i*3+1]=(rnd(i+200)*3.2+t*.06*(1+rnd(i)))%3.2;pv[i*3+2]=(rnd(i+400)-.6)*4}pg.attributes.position.needsUpdate=true;
 R.render(S,C);X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.globalCompositeOperation='source-over';X.filter=s.sepia?'sepia(.38) saturate(1.05)':'none';X.drawImage(R.domElement,0,0);X.filter='none';
 bx.filter='brightness(.52) contrast(3) blur(6px)';bx.globalCompositeOperation='source-over';bx.drawImage(R.domElement,0,0,270,480);X.globalCompositeOperation='lighter';X.globalAlpha=.32;X.drawImage(Bc,0,0,W,H);X.globalAlpha=1;X.globalCompositeOperation='source-over';
 const v=X.createRadialGradient(540,860,620,540,960,1250);v.addColorStop(0,'rgba(5,3,15,0)');v.addColorStop(1,tem('susto')?'rgba(40,2,6,.8)':s.vig);X.fillStyle=v;X.fillRect(0,0,W,H);
 if(tem('chiado')&&u<.4)for(let i=0;i<8;i++){const y=rnd(i+(t*30|0)*5)*H,h=10+rnd(i*3+(t*30|0))*60;X.drawImage(out,0,y,W,h,(rnd(i+(t*30|0)*2)-.5)*150,y,W,h)}
 if(p.set=='sinal'){X.fillStyle='rgba(110,180,255,.10)';X.fillRect(0,0,W,H);X.fillStyle='rgba(0,5,30,.20)';for(let y=(t*90)%8;y<H;y+=8)X.fillRect(0,y,W,3);const z=t*24|0,n=u<.45?16:rnd(z)>.72?7:2;for(let i=0;i<n;i++){const y=rnd(i+z*5)*(H-60),h=8+rnd(i*3+z)*46;X.drawImage(out,0,y,W,h,(rnd(i+z*2)-.5)*(u<.45?240:80),y,W,h)}if(u<.45){X.globalAlpha=.5*(1-u/.45);X.fillStyle='#dff0ff';X.fillRect(0,0,W,H);X.globalAlpha=1}}
 if(p.conta){const[a,b]=p.conta,v=Math.min(b,a+Math.floor((t-p.a)/(p.b-p.a)*(b-a+1)));txt(String(v),900,420,190,'#fff',26);txt('SEGUNDOS',900,480,46,'#ffd23f',12)}
 if(p.corte&&u<.3){X.globalAlpha=.85*(1-u/.3);X.fillStyle=p.corte;X.fillRect(0,0,W,H);X.globalAlpha=1}
 const G=P.gancho_tela,tg=D.gancho;
 if(t<tg){const sc=bk((t+.3)/.3);em(540,300,sc,()=>{let y=0;G.forEach((l,i)=>{const z=cabe(l,i==G.length-1?128:96,980);txt(l,0,y,z,i==G.length-1?'#ffd23f':'#fff',26);y+=i==G.length-1?0:z*1.22+18})})}
 else{txt('NEXO · PARTE '+P.n,1030,190,40,'#fff',11,'right');if(p.tag){const e=eo(u/.3);X.font='46px Anton';const w=X.measureText(p.tag).width+70;X.save();X.translate(-w+w*e,230);X.fillStyle='#e0402a';X.beginPath();X.moveTo(0,0);X.lineTo(w,0);X.lineTo(w-22,74);X.lineTo(0,74);X.fill();txt(p.tag,30,54,46,'#fff',0,'left');X.restore()}}
 if(p.texto&&u>.15)em(540,p.texto_y||470,bk((u-.15)/.25),()=>{const z=cabe(p.texto,150);txt(p.texto,0,0,z,'#fff',30)});
 if(t<D.fim)legenda(t);const q=t-D.fim;
 if(q>0){X.globalAlpha=.68*ez(q/.35);X.fillStyle='#05030f';X.fillRect(0,0,W,H);X.globalAlpha=1;const ls=quebra(P.pergunta.toUpperCase(),138,940);em(540,760-ls.length*75,bk(q/.3),()=>ls.forEach((l,i)=>txt(l,0,i*158,138,i==ls.length-1?'#ffd23f':'#fff',30)));if(q>.7)em(540,1010,bk((q-.7)/.25),()=>{txt('CONTINUA…',0,0,84,'#fff',20);X.fillStyle='#e0402a';X.strokeStyle='#fff';X.lineWidth=9;X.beginPath();X.roundRect(-380,60,760,140,70);X.fill();X.stroke();txt('SIGA PARA A PARTE '+(P.n+1),0,156,cabe('SIGA PARA A PARTE '+(P.n+1),76,690),'#fff')})}
 return so?1:out.toDataURL('image/jpeg',.94)};
// ---- FISCAL: rosto fora do quadro, coberto por objeto, por legenda ou por outro personagem
const ray=new T.Raycaster();window.fiscal=async t=>{await window.frame(Math.round(t*30),1);S.updateMatrixWorld();const p=planoEm(t),e=[],cx={};if(t>D.fim)return e;
 if(t-p.a>.35)for(const m of N.TEXTOS)if(m.visible&&m.parent.visible){const g=m.geometry.parameters;for(const[a,b]of[[-1,-1],[1,1],[-1,1],[1,-1]]){const w=new T.Vector3(a*g.width/2,b*g.height/2,0).applyMatrix4(m.matrixWorld).project(C);if(Math.abs(w.x)>1||Math.abs(w.y)>1){e.push([t,'texto do cenario','cortado na tela']);break}}}
 for(const[n,o]of Object.entries(CX)){const pt=(x,y)=>{const v=new T.Vector3(x*U,(-y)*U,.0).applyMatrix4(o.b.matrixWorld);return v},pr=v=>{const w=v.clone().project(C);return[(w.x+1)*540,(1-w.y)*960]};
  const[xa,ya]=pr(pt(-100,-560)),[xb,yb]=pr(pt(100,-346)),[ex,ey]=pr(pt(0,-450)),[mx,my]=pr(pt(0,-396));cx[n]=[xa,ya,xb,yb,o];
  if(o.foco&&p.cam!='ponto'&&p.cam!='aberto'){if(ex<120||ex>960||ey<200||ey>1500)e.push([t,n,'olhos fora do quadro']);if(my>1700)e.push([t,n,'boca fora do quadro'])}
  if(o.foco&&ultLeg&&my>ultLeg[1]-6&&ey<ultLeg[3]&&mx>ultLeg[0]&&mx<ultLeg[2])e.push([t,n,'legenda na boca']);
  if(o.foco)for(const[a,b]of[[-45,-452],[45,-452],[0,-396]]){const v=pt(a,b),d=v.clone().sub(C.position),L=d.length();ray.set(C.position,d.normalize());ray.far=L-.06;const h=ray.intersectObject(SETS[p.set].g,true).find(h=>h.object.visible&&h.object.material.opacity>.9&&!h.object.material.transparent&&h.object.material.side!==T.BackSide);if(h){e.push([t,n,'rosto coberto por objeto']);break}}}
 const K=Object.entries(cx);for(let i=0;i<K.length;i++)for(let j=i+1;j<K.length;j++){const[a,b]=[K[i][1],K[j][1]],ix=Math.min(a[2],b[2])-Math.max(a[0],b[0]),iy=Math.min(a[3],b[3])-Math.max(a[1],b[1]);if((a[4].foco||b[4].foco)&&ix>.22*(Math.min(a[2]-a[0],b[2]-b[0]))&&iy>.3*(a[3]-a[1]))e.push([t,K[i][0]+'+'+K[j][0],'um rosto na frente do outro'])}
 return e};window.PLANOS=PLANOS;window.PRONTO=1;
