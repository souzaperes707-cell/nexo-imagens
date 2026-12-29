import {andaFrente as F,andaLado as L,andaCostas as C} from './pers3.mjs';import fs from 'fs';
fs.mkdirSync('sp',{recursive:true});const w=(f,g)=>fs.writeFileSync('sp/'+f+'.svg',`<svg xmlns="http://www.w3.org/2000/svg" viewBox="-190 -620 380 650" width="608" height="1040">${g}</svg>`);
const V={helena:['preocupado','surpresa'],rafael:['firme','preocupado']};
for(const n in V)for(let i=0;i<24;i++){const fase=i/24;w(`${n}_c_${i}`,C(n,{fase}));for(const ex of V[n])for(const[k,t]of[[0,0],[1,.5],[2,.9],[3,-1]]){const o={fase,ex,talk:Math.max(0,t),blink:k==3};w(`${n}_f_${ex}_${k}_${i}`,F(n,o));w(`${n}_l_${ex}_${k}_${i}`,L(n,o))}}
