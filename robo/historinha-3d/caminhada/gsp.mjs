import {giraAnda as G} from './giro.mjs';import fs from 'fs';
const N=+process.argv[2]||144,V={rafael:'firme',helena:'preocupado'},cic=+process.argv[3]||7;
for(const n in V)for(let i=0;i<N;i++)fs.writeFileSync(`gi/${n}_${String(i).padStart(3,'0')}.svg`,`<svg xmlns="http://www.w3.org/2000/svg" viewBox="-190 -620 380 650" width="608" height="1040">${G(n,(n=='helena'?-1:1)*i/N*360,{fase:i/N*cic,ex:V[n],passo:.72,blink:[40,41,42,100,101].includes(i)})}</svg>`);
