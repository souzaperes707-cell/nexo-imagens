import {giraAnda as G} from './figura.mjs';import fs from 'fs';
JSON.parse(fs.readFileSync('pedidos.json')).forEach((q,i)=>{const[n,g,f,o,h]=q,k=h/560;fs.writeFileSync(`sp/${i}.svg`,`<svg xmlns="http://www.w3.org/2000/svg" viewBox="-190 -620 380 680" width="${Math.ceil(380*k)}" height="${Math.ceil(680*k)}">${G(n,g,{fase:f/24,...o}).replace(/<ellipse cx="0" cy="0" rx="96"[^>]*>/,'')}</svg>`)})
