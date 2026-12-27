# Som da Fabrica: escolhe a melhor tomada de cada fala, monta voz, efeitos e trilha. Uso: som.py parte.json pasta_das_falas pasta_das_musicas
import json,sys,subprocess,re,os,wave,unicodedata,difflib,numpy as np
P=json.load(open(sys.argv[1]));A,MU=sys.argv[2],sys.argv[3];sr=44100;n=P['n'];O=A+f'/cap1/p{n:02d}/'
CK=json.load(open(O+'check.json'));_c={}
NUM={'cento e oitenta':'180','quinze':'15','oito anos':'8 anos','quarenta':'40','seis meses':'6 meses','cláudio':'claudio','teleprompter':'telepronte','van ':'va ','helena':'elena'}
def nz(s):
    s=s.lower()
    for a,b in NUM.items():s=s.replace(a,b)
    return re.sub(r'[^a-z0-9 ]','',unicodedata.normalize('NFD',s).encode('ascii','ignore').decode()).split()
def rd(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af','silenceremove=start_periods=1:start_threshold=-48dB,areverse,silenceremove=start_periods=1:start_threshold=-48dB,areverse,loudnorm=I=-17:TP=-2','-ar','44100','-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
AV=[];L=[];V=[];M=[];t=.10
for i,l in enumerate(P['linhas']):
    if l['a']:
        h,f=l['a'].split('/');ch=json.load(open(f'{A}/{h}/check.json'))[f+'.wav'];arq=f'{A}/{l["a"]}.wav';nota=1
    else:
        c=[]
        for k,v in CK.items():
            if k.startswith(f'{i:02d}{l["q"]}_') and v['words']:
                s=difflib.SequenceMatcher(None,' '.join(nz(l['t'])),' '.join(nz(v['text']))).ratio();d=v['words'][-1][2]-v['words'][0][1];r=d/max(1,len(l['t']))
                c.append((round(s,2)-(.15 if r>.115 or r<.03 else 0)+(.02 if .05<r<.085 else 0),k))
        c.sort(reverse=True);nota,k=c[0] if c else (0,None)
        if nota<.80:AV.append(f'fala {i} ({l["t"]}): melhor tomada com nota {nota}')
        if not k:continue
        ch=CK[k];arq=O+k
    x=rd(arq);cw=l['t'].split();ws=ch['words'];off=ws[0][1] if ws else 0;dur=len(x)/sr
    if len(ws)==len(cw):w=[[c,max(0,q[1]-off+.02),min(dur,q[2]-off+.02)] for c,q in zip(cw,ws)]
    else:
        wt=[len(q)+2+(3 if q[-1] in '.?!…,' else 0) for q in cw];z=0;w=[]
        for c,q in zip(cw,wt):w.append([c,dur*z/sum(wt),dur*(z+q)/sum(wt)]);z+=q
    t0=t;t+=l.get('antes',0);h=sr//30;r=np.array([np.sqrt((x[j*h:(j+1)*h]**2).mean()+1e-9) for j in range(len(x)//h)]);M.append([round(float(v),2) for v in r/np.percentile(r,92)] if l['q']!='n' else [])
    L.append(dict(q=l['q'],t0=round(t0 if i else 0,3),t=round(t,3),w=[[c,round(t+a,3),round(t+b,3)] for c,a,b in w]));V.append((t,x));t+=dur+l.get('depois',.32 if l['q']=='n' else .26)
fim=t+.15;tot=fim+3.0;N=int(tot*sr);rng=np.random.default_rng(4);voz=np.zeros(N);fx=np.zeros(N);mu=np.zeros(N)
json.dump(dict(L=L,M=M,fim=round(fim,3),tot=round(tot,3),gancho=min(3.4,L[0]['w'][-1][2]+.3)),open('tempo.json','w'),ensure_ascii=False)
for a,x in V:i=int(a*sr);voz[i:i+len(x)]+=x[:N-i]
T=lambda d:np.arange(int(d*sr))/sr
lp=lambda x,k:np.convolve(x,np.ones(k)/k,'same')
def put(x,a,g):i=max(0,int(a*sr));m=min(len(x),N-i);fx[i:i+m]+=x[:m]*g if m>0 else 0
def boom(d=1.5):q=T(d);return np.sin(2*np.pi*(36*q+30*(1-np.exp(-q*14))/7))*np.exp(-q*3)+.2*rng.standard_normal(len(q))*np.exp(-q*24)
def vibra(d=1.0):
    q=T(d);e=((q*1.05%1)<.55)*np.minimum(1,(q%.95)/.02);return e*(np.sign(np.sin(2*np.pi*155*q))*.35+.3*np.sin(2*np.pi*310*q)+.12*lp(rng.standard_normal(len(q)),6))
def amb(d,k,g):return lp(rng.standard_normal(int(d*sr)),k)*g
EF={'boom':lambda d:boom(),'vibra':lambda d:lp(vibra(min(d,3.0)),5),'coracao':lambda d:sum((np.pad(np.sin(2*np.pi*52*T(.22))*np.exp(-T(.22)*16)*g,(int(o*sr),int((1.4-o)*sr)))[:int(1.5*sr)] for o,g in((0,1),(.2,.6),(.85,1),(1.05,.6)))),
 'corte':lambda d:lp(rng.standard_normal(int(.5*sr)),20)*2*np.sin(np.pi*T(.5)/.5)**2,'tique':lambda d:rng.standard_normal(int(.05*sr))*np.exp(-T(.05)*120)+.5*np.sin(2*np.pi*1900*T(.05))*np.exp(-T(.05)*90),
 'sino':lambda d:sum(np.sin(2*np.pi*f*T(1.1))*np.exp(-T(1.1)*k) for f,k in((2093,5),(2637,6),(3136,8)))*.3,'xicara':lambda d:(np.sin(2*np.pi*2950*T(.3))+.6*np.sin(2*np.pi*4300*T(.3)))*np.exp(-T(.3)*22)*.5,
 'lampadas':lambda d:sum(np.pad(rng.standard_normal(int(.04*sr))*np.exp(-T(.04)*150),(int(i*d*.8/13*sr),int((d-i*d*.8/13)*sr)))[:int(d*sr)] for i in range(13)),'mensagem':lambda d:(np.sin(2*np.pi*880*T(.28))*np.exp(-T(.28)*14)+np.pad(np.sin(2*np.pi*1318*T(.18))*np.exp(-T(.18)*14),(int(.1*sr),0))[:int(.28*sr)])*.6,
 'chiado':lambda d:rng.standard_normal(int(min(d,1.2)*sr))*np.exp(-T(min(d,1.2))*2)*.6}
VOL=dict(boom=.45,vibra=.30,coracao=.5,corte=.22,tique=.30,sino=.10,xicara=.10,lampadas=.35,mensagem=.16,chiado=.22)
faixa=1;mus=None;ini=[l['t0'] for l in L]+[tot]
seg=[]
for i,l in enumerate(P['linhas']):
    d=ini[i+1]-ini[i]
    for e,fr in l.get('som',[]):put(EF[e](d),ini[i]+fr*d,VOL[e])
    m=l.get('musica')
    if m!=None or i==0:seg.append([ini[i],None,m or 'on'])
    if l.get('ambiente')=='cafe':
        x=amb(d+.3,60,1.6)*.05+amb(d+.3,9,1)*.012;q=int(.15*sr);x[:q]*=np.linspace(0,1,q);x[-q:]*=np.linspace(1,0,q);put(x,ini[i],1)
for a,b in zip(seg,seg[1:]+[[tot]]):a[1]=b[0]
fx_=0
for a,b,m in seg:
    if m=='nada':continue
    i=int(a*sr);w=int((b-a)*sr);x=np.zeros(0,np.float32)
    while len(x)<w+sr:
        y=rd(f'{MU}/{P.get("trilha","back-in-back-3")}-{faixa:02d}.m4a');faixa=faixa%13+1;x=np.concatenate([x[:-int(.3*sr)],x[-int(.3*sr):]*np.linspace(1,0,int(.3*sr))+y[:int(.3*sr)]*np.linspace(0,1,int(.3*sr)),y[int(.3*sr):]]) if len(x) else y
    x=x[:min(w,N-i)].copy();g=min(int(.5*sr),len(x)//3);x[:g]*=np.linspace(0,1,g);x[-g:]*=np.linspace(1,0,g);mu[i:i+len(x)]+=x*P.get('volume_trilha',1)
put(boom(1.8),fim,.5)
rm=lambda x:np.sqrt((x**2).mean()+1e-12);vr=rm(voz[np.abs(voz)>.01]);env=np.clip(np.convolve(np.abs(voz),np.ones(8820)/8820,'same')/.03,0,1)
mix=np.tanh(voz+(mu/rm(mu[mu!=0]) if mu.any() else 0)*vr*.17*(1-.5*env)+fx*.45);o=wave.open('m0.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes((mix/np.abs(mix).max()*31000).astype(np.int16).tobytes());o.close()
subprocess.run('ffmpeg -v error -y -i m0.wav -af loudnorm=I=-16:TP=-1.5 -ar 44100 -ac 2 mix.wav',shell=True,check=True);json.dump(AV,open('avisos_som.json','w'),ensure_ascii=False);print('total',round(tot,1),'s |',len(L),'falas | avisos:',AV)
