const {Resvg}=require('@resvg/resvg-js'),{quadro,T}=require('./cena.js'),{spawn}=require('child_process'),fs=require('fs');
const op={font:{loadSystemFonts:false,fontFiles:['/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'],defaultFontFamily:'Anton'}};
if(process.argv[2]==='still'){for(const t of process.argv.slice(3))fs.writeFileSync(`s_${(+t).toFixed(2)}.png`,new Resvg(quadro(+t),op).render().asPng())}
else{(async()=>{const a=+process.argv[2],b=+process.argv[3],o=process.argv[4];const f=spawn('ffmpeg',['-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-threads','1','tmp_'+o],{stdio:['pipe','inherit','inherit']});
 for(let i=a;i<b;i++){const p=new Resvg(quadro(i/30),op).render().pixels;if(!f.stdin.write(p))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();f.on('close',c=>{if(c===0)fs.renameSync('tmp_'+o,o);process.exit(c)})})()}
