# Robo da Fabrica. Pega a proxima parte da fila, gera, confere e guarda. Uso: gera.py [numero]
import json,os,sys,subprocess,datetime,shutil,re
A=os.path.dirname(os.path.abspath(__file__));os.chdir(A);RAIZ=os.path.abspath(A+'/../..');SN=os.environ.get('FALAS','/tmp/sn')+'/serie-nexo';MU=RAIZ+'/robo/musicas'
F=json.load(open('fila.json'));hoje=(datetime.datetime.utcnow()-datetime.timedelta(hours=4)).date()
if F.get('pausada'):print('Fila pausada.');sys.exit(0)
alvo=[p for p in F['partes'] if (str(p['n'])==sys.argv[1] if len(sys.argv)>1 and sys.argv[1] else p['situacao']=='pronta' and (datetime.date.fromisoformat(p['data'])-hoje).days<=F['dias_antes'])]
if not alvo:print('Nada para gerar hoje.');sys.exit(0)
q=alvo[0];n=q['n'];shutil.copy(f'roteiros/p{n:02d}.json','parte.json')
if '\n' in q.get('legenda','') or not q.get('legenda'):pass
def sai(sit,av):
    q['situacao']=sit;q['avisos']=av;json.dump(F,open('fila.json','w'),ensure_ascii=False,indent=1)
    if 'GITHUB_OUTPUT' in os.environ:open(os.environ['GITHUB_OUTPUT'],'a').write(f'parte={n}\nsituacao={sit}\n')
    open('/tmp/aviso.md','w').write(f'**Parte {n}: {sit}**\n\n'+'\n'.join('- '+x for x in av));print(sit,av);sys.exit(0)
R=lambda c:subprocess.run(c,shell=True)
if R(f'python3 som.py parte.json {SN} {MU}').returncode:sai('reprovada',['O som nao foi montado.'])
av=json.load(open('avisos_som.json'));R('python3 fiscal.py');av+=json.load(open('avisos_imagem.json')) if os.path.exists('avisos_imagem.json') else ['O fiscal da imagem nao rodou.']
D=json.load(open('tempo.json'))
if not 40<=D['tot']<=88:av.append(f'Duracao fora do padrao: {D["tot"]:.0f} s')
if av:sai('reprovada',av)
N=int(D['tot']*30);k=os.cpu_count() or 2;c=[N*i//k for i in range(k+1)]
ps=[subprocess.Popen(['python3','r.py',str(c[i]),str(c[i+1]),f'v{i}.mp4']) for i in range(k)]
if any([p.wait() for p in ps]):sai('reprovada',['Um pedaco do video falhou ao gerar.'])
open('l.txt','w').write(''.join(f'file v{i}.mp4\n' for i in range(k)))
d=f"{RAIZ}/{q['data'][:7]}/historinha-ep1-parte{n}";os.makedirs(d,exist_ok=True);o=d+'/video.mp4';kb=int(8.9*8*1000*1000/D['tot']/1000)-120;vb=min(kb,2600)
for p in(1,2):R(f"ffmpeg -v error -y -f concat -i l.txt {'-i mix.wav' if p==2 else ''} -c:v libx264 -preset slow -b:v {vb}k -maxrate {vb*2}k -bufsize {vb*4}k -pass {p} -pix_fmt yuv420p "+(f'-c:a aac -b:a 112k -shortest -movflags +faststart {o}' if p==2 else '-an -f null /dev/null'))
R(f'ffmpeg -v error -y -i {o} -vf "fps=1/2,scale=200:-1,tile=9x5" -frames:v 1 {d}/folha.jpg')
mb=os.path.getsize(o)/1048576;dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o]));lu=subprocess.run(['ffmpeg','-hide_banner','-i',o,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;lufs=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',lu)[-1])
if mb>9.4:av.append(f'Arquivo com {mb:.1f} MB')
if abs(dur-D['tot'])>.6:av.append('Video e som com duracoes diferentes')
if not -18.5<=lufs<=-14:av.append(f'Volume em {lufs} LUFS')
if av:sai('reprovada',av)
q['video']=os.path.relpath(o,RAIZ)
if F['soltar_sozinha']:
    e=json.load(open(RAIZ+'/robo/estoque.json'))
    if not any(i['id']==f'historinha-ep1-parte{n}' for i in e):
        h=int(q['hora'][:2])+1;e.append({'data':q['data'],'hora':f'{h:02d}:{q["hora"][3:]}','tipo':'video','id':f'historinha-ep1-parte{n}','formato':'historinha','video':'https://raw.githubusercontent.com/souzaperes707-cell/nexo-imagens/main/'+q['video'],'legenda':q['legenda'],'tiktok':q['titulo_tiktok']});json.dump(e,open(RAIZ+'/robo/estoque.json','w'),ensure_ascii=False,indent=1)
    sai('no estoque',[])
sai('conferir',[])
