import json,subprocess,wave,numpy as np
B='/home/claude/sn/serie-nexo/hist06/';C=json.load(open(B+'check.json'));sr=44100
A='/home/claude/sn/serie-nexo/'
Q={h:json.load(open(A+h+'/check.json')) for h in('hist04','hist06','vozes2')}
# id, pasta/arquivo, texto, corte por palavra (ini,fim), pausa depois
SEQ=[('hb1','hist06/hb1_t9','Boa noite. O seu dinheiro não sumiu.',None,.42),('hb2','hist06/hb2_t0','Alguém pegou.',None,.5),('hb3','hist06/hb3_t2','E eu estou lendo o que mandaram eu ler.',None,.75),('n1','hist06/n1_t1','Foi isso que ela quis dizer. O que ela disse… foi outra coisa.',None,.35),
('p2','hist04/p2_t1','Oito anos de telejornal. Voz firme. E uma regra: nunca olhar para o telão.',None,.35),
('p3','hist04/p3_t0','Até que uma imagem trava. Uma mãe, com o filho no colo. A Helena conhece esse olhar. Viu na própria mãe, aos oito anos.',None,.45),
('p4','hist04/p4_t0','Então ela faz uma coisa pequena. Uma palavra que não estava no teleprompter. Uma só.',(0,-2),.35),
('h','vozes2/h_p4_t0','…segundo fontes oficiais…',None,.45),('p4b','hist04/p4_t0','Ninguém percebeu.',(-2,None),1.0),
('p5','hist04/p5_t1','O estúdio voltou ao normal. A Helena, não completamente.',None,.55),
('van','hist04/p1_t1','Lá fora, uma van escura, sem logotipo. Parada tempo demais.',(8,None),0)]
def rd(f,a=0,d=None):
    c=['ffmpeg','-v','error','-ss',str(a)]+(['-t',str(d)] if d else [])+['-i',f,'-af','loudnorm=I=-17:TP=-2','-ar','44100','-ac','1','-f','f32le','-'];return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).copy()
t=.12;L=[];V=[];M={}
for k,f,tx,ct,gap in SEQ:
    h,f=f.split('/');ws=[list(w) for w in Q[h][f+'.wav']['words']];x=rd(A+h+'/'+f+'.wav');cw=tx.split()
    if ct:
        W=ws[ct[0]:ct[1]];a=max(0,W[0][1]-.07);b=min(len(x)/sr,W[-1][2]+(.12 if ct[1] else .4));x=x[int(a*sr):int(b*sr)].copy();ws=[[w[0],w[1]-a,w[2]-a] for w in W]
    e=int(.05*sr);x[-e:]*=np.linspace(1,0,e);print(k,round(len(x)/sr,2),len(ws),len(cw),' '.join(w[0].strip() for w in ws))
    if len(ws)!=len(cw):
        s0,s1=(ws[0][1],ws[-1][2]) if ws else (.05,len(x)/sr-.1);wt=[len(q)+2 for q in cw];z=0;n=[]
        for q in wt:n.append(['',s0+(s1-s0)*z/sum(wt),s0+(s1-s0)*(z+q)/sum(wt)]);z+=q
        ws=n
    h=sr//30;r=np.array([np.sqrt((x[j*h:(j+1)*h]**2).mean()+1e-9) for j in range(len(x)//h)]);M[k]=[round(float(v),2) for v in r/np.percentile(r,92)]
    L.append(dict(id=k,t=t,e=t+len(x)/sr,w=[[c,round(t+w[1],3),round(t+w[2],3)] for c,w in zip(cw,ws)]));V.append((t,x));t+=len(x)/sr+gap
tot=t+3.0
json.dump(dict(L=L,M=M,tot=tot),open('tempo.json','w'),ensure_ascii=False)
D={l['id']:l for l in L};N=int(tot*sr);rng=np.random.default_rng(4);voz=np.zeros(N);fx=np.zeros(N);mu=np.zeros(N)
for a,x in V:i=int(a*sr);voz[i:i+len(x)]+=x[:N-i]
T=lambda d:np.arange(int(d*sr))/sr
def put(x,a,g):i=max(0,int(a*sr));m=min(len(x),N-i);fx[i:i+m]+=x[:m]*g
def boom(d=1.6):q=T(d);return np.sin(2*np.pi*(36*q+30*(1-np.exp(-q*14))/7))*np.exp(-q*3)+.2*rng.standard_normal(len(q))*np.exp(-q*24)
def lp(n,k):return np.convolve(n,np.ones(k)/k,'same')
def wh(d,up=False):q=T(d);n=lp(rng.standard_normal(len(q)),20)*2;e=(q/d)**2*3 if up else np.sin(np.pi*q/d)**2*2;return n*e*np.minimum(1,(d-q)/.03)
a2=D['hb2']['t'];a3=D['hb3']['t'];an=D['n1']['t'];pj=D['hb3']['w'][-2][1];w=D['n1']['w'];cut=w[6][1]-.12
put(wh(.35,True),a2-.33,.35);put(boom(),a2,.6)
q=T(.5);pap=lp(rng.standard_normal(len(q)),3)*np.exp(-q*7)*(1+.8*np.sin(2*np.pi*23*q));put(pap,pj,.35);put(pap[::-1]*.7,pj+.35,.2)
q=T(.95);rew=np.sin(2*np.pi*(500*q+900*q*q))*.18*np.sign(np.sin(2*np.pi*18*q))+lp(rng.standard_normal(len(q)),6)*.35;put(rew*np.minimum(1,(.95-q)/.05),an-.45,.28)
put(boom(.5),cut,.35)
# sala do estudio (so depois do corte)
q=T(tot-cut);put(lp(rng.standard_normal(len(q)),90)*1.2+.05*np.sin(2*np.pi*60*q),cut,.10)
W3=D['p3']['w'];tr=W3[4][1];mm=W3[17][1]-.1;hh=D['h']['t']
q=T(.35);put(np.sign(np.sin(2*np.pi*31*q))*lp(rng.standard_normal(len(q)),4)*np.exp(-q*5),tr,.4);put(boom(1.0),tr,.35)
put(wh(.7),mm-.35,.3)
for a in(tr+.9,tr+1.75,tr+2.6,D['p4']['t']+.3,D['p4']['t']+1.2,hh-1.0,hh-.35):
    for o,g in((0,.5),(.2,.3)):q=T(.22);put(np.sin(2*np.pi*52*q)*np.exp(-q*16),a+o,g)
put(boom(1.2),hh+.05,.3)
q=T(.16);put(rng.standard_normal(len(q))*np.exp(-q*70),D['p5']['t']-.78,.5);q=T(.6);put(np.sin(2*np.pi*(180-150*q)*q)*np.exp(-q*4),D['p5']['t']-.25,.3)
put(wh(.6),D['van']['t']-.45,.3);put(boom(1.8),tot-2.95,.55)
R='/home/claude/souzaperes707-cell/nexo-imagens/robo/musicas/';p=0
for k in('08','09','10'):
    x=rd(R+f'back-in-back-3-{k}.m4a');e=int(.3*sr);x[:e]*=np.linspace(0,1,e);x[-e:]*=np.linspace(1,0,e);m=min(len(x),N-p)
    if m<=0:break
    mu[p:p+m]+=x[:m];p+=len(x)-e
i=int((an-.45)*sr);f=int(.25*sr);mu[i:i+f]*=np.linspace(1,0,f);mu[i+f:]=0;z0=int((D['p2']['t']-.3)*sr);x=np.concatenate([rd(R+f'back-in-back-3-{k}.m4a') for k in('01','02','03','04')])[:max(0,int((hh-.3)*sr)-z0)];g=int(.6*sr);x[:g]*=np.linspace(0,1,g);x[-g:]*=np.linspace(1,0,g);mu[z0:z0+len(x)]=x*.8;z1=int((D['van']['t']-.3)*sr);x=np.concatenate([rd(R+f'back-in-back-3-{k}.m4a') for k in('05','06')])[:N-z1];x[:g]*=np.linspace(0,1,g);x[-g:]*=np.linspace(1,0,g);mu[z1:z1+len(x)]=x
rm=lambda x:np.sqrt((x**2).mean()+1e-12);vr=rm(voz[np.abs(voz)>.01]);env=np.clip(np.convolve(np.abs(voz),np.ones(8820)/8820,'same')/.03,0,1)
mix=voz+mu/rm(mu[mu!=0])*vr*.17*(1-.5*env)+fx*.45;mix=np.tanh(mix);o=wave.open('m0.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes((mix/np.abs(mix).max()*31000).astype(np.int16).tobytes());o.close()
subprocess.run('ffmpeg -v error -y -i m0.wav -af loudnorm=I=-16:TP=-1.5 -ar 44100 -ac 2 mix.wav',shell=True,check=True);print('total',tot,{k:round(v['t'],2) for k,v in D.items()},'corte',cut)
