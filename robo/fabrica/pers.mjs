// NEXO elenco travado (mesma geometria e cores de 15/12/2026) + sombra e brilho
const OL='#23202b',SW=6;let uid=0;
const PERS={
 helena:{pele:'#e8b58f',cabelo:'#5a3526',estilo:'helena',roupa:'#1f2d52',roupa2:'#f3ead9',calca:'#1c2540',sapato:'#141821'},
 claudio:{pele:'#d9a27c',cabelo:'#23201f',estilo:'claudio',roupa:'#2f3640',roupa2:'#2f3640',calca:'#3b3f46',sapato:'#1a1a1a'},
 marta:{pele:'#c98f68',cabelo:'#6b6159',estilo:'marta',roupa:'#7a4a3a',roupa2:'#f6f1e7',calca:'#4a5160',sapato:'#3a2a22'},
 rafael:{pele:'#e2b08a',cabelo:'#6a4a32',estilo:'curto',roupa:'#dfe6ee',roupa2:'#dfe6ee',calca:'#4b5563',sapato:'#3a3a3a'},
 davi:{pele:'#a9714f',cabelo:'#1d1512',estilo:'davi',roupa:'#e9e4d8',roupa2:'#e9e4d8',calca:'#2f3b55',sapato:'#222'},
 pai:{pele:'#b07a58',cabelo:'#1f1712',estilo:'curto',roupa:'#3f6b5a',roupa2:'#3f6b5a',calca:'#33404f',sapato:'#2a2a2a'},
 mae:{pele:'#b9835f',cabelo:'#2b1d16',estilo:'rabo',roupa:'#7a4b78',roupa2:'#7a4b78',calca:'#3a3f4d',sapato:'#2a2a2a'},
 filho:{pele:'#b9835f',cabelo:'#1f1712',estilo:'curto',roupa:'#3f7ec4',roupa2:'#3f7ec4',calca:'#2f3b55',sapato:'#c8371e'},
 aposentado:{pele:'#e3b896',cabelo:'#e9e6e0',estilo:'careca',roupa:'#8a6a45',roupa2:'#c9c2b3',calca:'#5b5650',sapato:'#3a3530'}};
const S=(w=SW)=>`stroke="${OL}" stroke-width="${w}"`;
function eyes(ex,b){if(b)return `<path d="M-48 -450 q12 9 24 0 M24 -450 q12 9 24 0" ${S()} fill="none" stroke-linecap="round"/>`;const r=ex==='surpresa'?15:12;
 return `<ellipse cx="-36" cy="-452" rx="9.5" ry="${r}" fill="${OL}"/><ellipse cx="36" cy="-452" rx="9.5" ry="${r}" fill="${OL}"/><circle cx="-33" cy="-457" r="3.6" fill="#fff"/><circle cx="39" cy="-457" r="3.6" fill="#fff"/><circle cx="-39" cy="-446" r="1.8" fill="#fff" opacity=".7"/><circle cx="33" cy="-446" r="1.8" fill="#fff" opacity=".7"/>`}
function brows(ex,c){const k={triste:-7,firme:7,grito:11,preocupado:-6,surpresa:-2}[ex]||0,y=-484-(ex==='surpresa'?8:0);
 return `<line x1="-54" y1="${y-k*.7}" x2="-20" y2="${y+k*.7}" stroke="${c}" stroke-width="8" stroke-linecap="round"/><line x1="20" y1="${y+k*.7}" x2="54" y2="${y-k*.7}" stroke="${c}" stroke-width="8" stroke-linecap="round"/>`}
function mouth(ex,k){const y=-404;
 if(ex==='grito'||k>.75)return `<path d="M-20 ${y-6} q20 -6 40 0 q-3 30 -20 30 q-17 0 -20 -30z" fill="#7a2a2a" ${S(5)}/><path d="M-13 ${y+15} q13 -9 26 0 q-5 8 -13 8 q-8 0 -13 -8z" fill="#d9666b"/>`;
 if(k>.35)return `<ellipse cx="0" cy="${y+2}" rx="12" ry="9" fill="#7a2a2a" ${S(5)}/>`;
 const p={triste:`M-15 ${y+6} q15 -12 30 0`,preocupado:`M-15 ${y+6} q15 -12 30 0`,sorriso:`M-17 ${y-4} q17 16 34 0`,torto:`M-14 ${y+2} q14 2 26 -8`}[ex]||`M-12 ${y} L12 ${y}`;
 return `<path d="${p}" ${S(5)} fill="none" stroke-linecap="round"/>`}
function back(P){const c=P.cabelo;
 if(P.estilo==='helena')return `<path d="M-112 -470 q-6 120 12 150 q30 22 60 6 l0 -60 l80 0 l0 60 q30 16 60 -6 q18 -30 12 -150 z" fill="${c}" ${S()}/><path d="M-100 -430 q-2 70 8 98 M100 -430 q2 70 -8 98" stroke="#3b2118" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>`;
 if(P.estilo==='rabo')return `<path d="M80 -520 q60 40 30 140 q-10 -60 -50 -110z" fill="${c}" ${S()}/>`;
 if(P.estilo==='marta')return `<circle cx="0" cy="-560" r="30" fill="${c}" ${S()}/>`;return ''}
function front(P){const c=P.cabelo;switch(P.estilo){
 case 'helena':return `<path d="M-104 -470 q-6 -98 104 -98 q110 0 104 98 q-30 -40 -70 -54 q-40 30 -138 54z" fill="${c}" ${S()}/><path d="M-70 -528 q40 -32 96 -26" stroke="#a86a4c" stroke-width="9" fill="none" stroke-linecap="round" opacity=".8"/><path d="M-30 -560 q-10 30 -40 52 M52 -548 q22 14 34 40" stroke="#3b2118" stroke-width="4" fill="none" stroke-linecap="round" opacity=".7"/>`;
 case 'claudio':return `<path d="M-100 -470 q-2 -96 100 -96 q102 0 100 96 q-16 -26 -40 -34 q-60 -6 -120 0 q-24 8 -40 34z" fill="${c}" ${S()}/><path d="M-101 -478 q4 -20 16 -28 M101 -478 q-4 -20 -16 -28" stroke="#b9b6b0" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M-50 -542 q45 -18 92 -6" stroke="#5c5653" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M-62 -400 q6 46 62 50 q56 -4 62 -50 q-20 18 -62 20 q-42 -2 -62 -20z" fill="#3a3330" opacity=".35"/>`;
 case 'marta':return `<path d="M-104 -462 q-4 -100 104 -100 q108 0 104 100 q-60 -36 -104 -36 q-44 0 -104 36z" fill="#c8371e" ${S()}/><path d="M-70 -530 q50 -28 110 -14" stroke="#ee7a5f" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="-30" cy="-516" r="6" fill="#f3d9c9"/><circle cx="20" cy="-526" r="6" fill="#f3d9c9"/><circle cx="60" cy="-503" r="6" fill="#f3d9c9"/><path d="M-104 -462 q-8 30 4 52 M104 -462 q8 30 -4 52" stroke="${c}" stroke-width="12" fill="none" stroke-linecap="round"/>`;
 case 'curto':return `<path d="M-100 -472 q-2 -94 100 -94 q102 0 100 94 q-20 -30 -46 -36 q-50 -10 -108 0 q-26 6 -46 36z" fill="${c}" ${S()}/><path d="M-50 -542 q45 -16 92 -4" stroke="#5a4436" stroke-width="7" fill="none" stroke-linecap="round"/>`;
 case 'rabo':return `<path d="M-102 -470 q-4 -96 102 -96 q106 0 102 96 q-50 -50 -102 -50 q-52 0 -102 50z" fill="${c}" ${S()}/><path d="M-56 -540 q50 -18 104 -4" stroke="#6a4a38" stroke-width="7" fill="none" stroke-linecap="round"/>`;
 case 'davi':{let q='';for(let i=0;i<9;i++)q+=`<circle cx="${-88+i*22}" cy="${-548+Math.abs(i-4)*6}" r="26" fill="${c}" ${S()}/>`;return q+`<path d="M-100 -500 q100 -60 200 0 l0 -20 q-100 -70 -200 0z" fill="${c}"/><path d="M-60 -556 q8 -8 16 0 M-16 -562 q8 -8 16 0 M28 -558 q8 -8 16 0" stroke="#5b463c" stroke-width="5" fill="none" stroke-linecap="round"/>`}
 case 'careca':return `<path d="M-100 -440 q-8 -40 10 -62 M100 -440 q8 -40 -10 -62" stroke="${c}" stroke-width="20" fill="none" stroke-linecap="round"/><path d="M-46 -536 q30 -16 60 -12" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".55"/>`}return ''}
function torso(P,n){const id='t'+(++uid);let s=`<clipPath id="${id}"><rect x="-72" y="-338" width="144" height="182" rx="34"/></clipPath><rect x="-72" y="-338" width="144" height="182" rx="34" fill="${P.roupa}" ${S()}/>`;
 if(n==='helena')s+=`<path d="M-26 -338 l26 52 l26 -52 z" fill="${P.roupa2}" ${S(4)}/><path d="M-26 -338 l-18 70 l20 -10 z M26 -338 l18 70 l-20 -10z" fill="#16213e" ${S(3)}/><rect x="26" y="-280" width="30" height="20" rx="3" fill="#fff" ${S(3)}/><rect x="31" y="-275" width="10" height="4" fill="#c8371e"/>`;
 if(n==='claudio')s+=`<path d="M-22 -338 l22 26 l22 -26" fill="none" ${S(4)}/><line x1="0" y1="-312" x2="0" y2="-170" ${S(3)}/>`;
 if(n==='marta')s+=`<path d="M-50 -300 h100 v140 h-100z" fill="${P.roupa2}" ${S(4)}/><path d="M-50 -300 q50 -40 100 0" fill="none" ${S(4)}/><circle cx="0" cy="-250" r="10" fill="#d9a35e" ${S(3)}/>`;
 if(n==='davi')s+=`<path d="M-22 -338 l22 22 l22 -22" fill="none" ${S(4)}/><path d="M-72 -300 h20 M52 -300 h20" stroke="#cfc8b8" stroke-width="5"/>`;
 if(n==='rafael')s+=`<rect x="60" y="-270" width="22" height="110" rx="4" fill="#9aa3ad" ${S(4)}/><path d="M-22 -338 l22 24 l22 -24" fill="none" ${S(4)}/><path d="M-10 -280 q10 6 20 0 M-30 -220 q12 6 24 0" stroke="#b9c2cc" stroke-width="3" fill="none"/>`;
 if(n==='pai')s+=`<path d="M-22 -338 l22 30 l22 -30" fill="#e8e8e8" ${S(4)}/>`;
 if(n==='filho')s+=`<g transform="rotate(-6)"><rect x="-30" y="-290" width="60" height="70" rx="6" fill="#f2d46b" ${S(4)}/><path d="M-30 -270 h60" ${S(3)}/></g>`;
 if(n==='barista')s+=`<path d="M-46 -290 h92 v134 h-92z" fill="#efe6d2" ${S(4)}/><path d="M-46 -290 L-30 -336 M46 -290 L30 -336" ${S(5)} fill="none"/>`;
 if(n==='aposentado')s+=`<rect x="-24" y="-338" width="48" height="178" fill="${P.roupa2}"/><path d="M-24 -338 v178 M24 -338 v178" ${S(3)}/><circle cx="34" cy="-280" r="4" fill="${OL}"/><circle cx="34" cy="-240" r="4" fill="${OL}"/>`;
 return s+`<g clip-path="url(#${id})"><path d="M22 -345 q26 90 6 200 h60 v-200z" fill="#0a0a28" opacity=".26"/><path d="M-72 -345 h150 v26 q-75 22 -150 0z" fill="#0a0a28" opacity=".22"/></g><rect x="-72" y="-338" width="144" height="182" rx="34" fill="none" ${S()}/>`}
function arm(P,s,p){const x=s*66,d={baixo:`M${x} -322 q${s*24} 60 ${s*22} 128`,frente:`M${x} -322 q${s*20} 70 ${-s*20} 110`}[p],e={baixo:[s*88,-194],frente:[x-s*66,-212]}[p];
 return `<path d="${d}" stroke="${OL}" stroke-width="34" fill="none" stroke-linecap="round"/><path d="${d}" stroke="${P.roupa}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="${d}" transform="translate(5,3)" stroke="#0a0a28" stroke-width="9" fill="none" stroke-linecap="round" opacity=".25"/><circle cx="${e[0]}" cy="${e[1]}" r="17" fill="${P.pele}" ${S(5)}/>`}
function leg(P){return [-44,6].map(x=>`<rect x="${x}" y="-172" width="38" height="158" rx="14" fill="${P.calca}" ${S()}/><rect x="${x+23}" y="-166" width="12" height="146" rx="6" fill="#0a0a28" opacity=".25"/><rect x="${x-(x<0?10:4)}" y="-22" width="52" height="24" rx="12" fill="${P.sapato}" ${S(5)}/>`).join('')}
function headShape(P){const id='h'+(++uid);return `<circle cx="-100" cy="-446" r="17" fill="${P.pele}" ${S(5)}/><circle cx="100" cy="-446" r="17" fill="${P.pele}" ${S(5)}/><clipPath id="${id}"><rect x="-100" y="-560" width="200" height="214" rx="96"/></clipPath><rect x="-100" y="-560" width="200" height="214" rx="96" fill="${P.pele}" ${S()}/><g clip-path="url(#${id})"><path d="M104 -560 v220 h-150 q110 -20 118 -110 q4 -60 -20 -110z" fill="#6a2a4a" opacity=".20"/><path d="M-104 -500 q104 -62 208 0 v-70 h-208z" fill="#6a2a4a" opacity=".20"/></g><rect x="-100" y="-560" width="200" height="214" rx="96" fill="none" ${S()}/>`}
function personagem(n,o={}){const P=PERS[n],ex=o.ex||'neutro',bc=P.estilo==='careca'?'#cfcac2':(n==='marta'?'#5a5049':P.cabelo),t=o.tilt||0;
 const br=1+0.006*Math.sin((o.t||0)*2.4);
 return `<g><ellipse cx="0" cy="0" rx="110" ry="14" fill="#000" opacity=".30"/>${leg(P)}<g transform="translate(0,-160) scale(1,${br}) translate(0,160)">
 <g transform="rotate(${t} 0 -350)">${back(P)}</g><g transform="rotate(${o.aL||0} -66 -322)">${arm(P,-1,o.armL||'baixo')}</g>${torso(P,n)}
 <g transform="rotate(${o.aR||0} 66 -322)">${arm(P,1,o.armR||'baixo')}</g>
 <g transform="rotate(${t} 0 -350)"><rect x="-18" y="-356" width="36" height="26" fill="${P.pele}" ${S(5)}/>${headShape(P)}
 <ellipse cx="-60" cy="-418" rx="16" ry="8" fill="#e4575f" opacity=".4"/><ellipse cx="60" cy="-418" rx="16" ry="8" fill="#e4575f" opacity=".4"/>
 ${front(P)}${eyes(ex,o.blink)}${brows(ex,bc)}<path d="M-5 -430 q5 8 10 0" ${S(4)} fill="none" stroke-linecap="round"/>
 ${mouth(ex,o.talk||0)}${n==='aposentado'?`<path d="M-34 -420 q34 -16 68 0 q-14 12 -34 4 q-20 8 -34 -4z" fill="#f2efe9" ${S(4)}/><g fill="#ffffff" fill-opacity=".22" ${S(5)}><rect x="-62" y="-470" width="48" height="36" rx="12"/><rect x="14" y="-470" width="48" height="36" rx="12"/></g><line x1="-14" y1="-456" x2="14" y2="-456" ${S(5)}/>`:''}
 ${n==='helena'?`<circle cx="-99" cy="-422" r="6.5" fill="#fff" ${S(3)}/><circle cx="99" cy="-422" r="6.5" fill="#fff" ${S(3)}/>`:''}
 ${o.lagrima?`<path d="M-40 -436 q-7 14 0 18 q7 -4 0 -18z" fill="#bfe6ff" ${S(2)} transform="translate(0,${o.lagrima*40})"/>`:''}</g>
 ${o.cel?`<g transform="rotate(-12 0 -230)"><rect x="-22" y="-266" width="44" height="74" rx="8" fill="#15161c" ${S(4)}/><rect x="-17" y="-260" width="34" height="60" rx="4" fill="#a9d8ff"/></g>`:''}</g></g>`}
function perfil(n,o={}){const P=PERS[n],ph=(o.fase||0)*Math.PI*2,sw=Math.sin(ph),a=26*sw,bob=Math.abs(Math.cos(ph))*-7;
 const L=(g,b)=>`<g transform="rotate(${g} 0 -168)"><rect x="-19" y="-172" width="38" height="158" rx="14" fill="${P.calca}" ${S()}/>${b?`<rect x="-19" y="-172" width="38" height="158" rx="14" fill="#000" opacity=".28"/>`:''}<rect x="-22" y="-22" width="58" height="24" rx="12" fill="${P.sapato}" ${S(5)}/></g>`;
 const A=(g,b)=>`<g transform="rotate(${g} 0 -322)"><path d="M0 -322 L0 -200" stroke="${OL}" stroke-width="34" stroke-linecap="round"/><path d="M0 -322 L0 -200" stroke="${P.roupa}" stroke-width="22" stroke-linecap="round"/>${b?`<path d="M0 -322 L0 -200" stroke="#000" stroke-width="22" stroke-linecap="round" opacity=".28"/>`:''}<circle cx="0" cy="-194" r="17" fill="${P.pele}" ${S(5)}/></g>`;
 return `<g transform="translate(0,${bob})"><ellipse cx="0" cy="${-bob}" rx="84" ry="12" fill="#000" opacity=".3"/>${A(-a*.8,true)}${L(-a,true)}${L(a,false)}<circle cx="-50" cy="-560" r="30" fill="${P.cabelo}" ${S()}/>
 <rect x="-50" y="-338" width="100" height="182" rx="30" fill="${P.roupa}" ${S()}/><path d="M16 -300 h34 v140 h-34z" fill="${P.roupa2}" ${S(4)}/><rect x="-16" y="-356" width="32" height="26" fill="${P.pele}" ${S(5)}/>
 <rect x="-98" y="-560" width="196" height="214" rx="94" fill="${P.pele}" ${S()}/><path d="M-60 -372 q60 30 130 -10 q-60 40 -130 10z" fill="#6a2a4a" opacity=".3"/><path d="M-14 -462 q-18 16 0 34" fill="none" ${S(5)} stroke-linecap="round"/>
 <path d="M-102 -462 q-4 -100 104 -100 q100 0 96 80 q-60 -30 -110 -26 q-50 4 -90 46z" fill="#c8371e" ${S()}/><circle cx="-20" cy="-520" r="6" fill="#f3d9c9"/><circle cx="30" cy="-530" r="6" fill="#f3d9c9"/>
 ${o.blink?`<path d="M38 -450 q12 9 24 0" ${S()} fill="none" stroke-linecap="round"/>`:`<ellipse cx="52" cy="-452" rx="9.5" ry="12" fill="${OL}"/><circle cx="55" cy="-457" r="3.4" fill="#fff"/>`}<line x1="34" y1="-484" x2="68" y2="-486" stroke="#5a5049" stroke-width="7" stroke-linecap="round"/><path d="M96 -446 q14 10 0 20" fill="${P.pele}" ${S(5)}/><line x1="60" y1="-404" x2="80" y2="-404" ${S(5)} stroke-linecap="round"/><ellipse cx="44" cy="-418" rx="14" ry="8" fill="#e4575f" opacity=".4"/>${A(a*.8,false)}</g>`}
export {personagem,OL,S,PERS};
