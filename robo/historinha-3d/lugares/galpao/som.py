"""som da cena do galpao: efeitos GRAVADOS (free-sfx-library, Starter-Kit-Racing CC0), falas e musica do Peres"""
import numpy as np,subprocess,wave,json
from scipy.signal import butter,sosfilt
from tempo import S,VO,FIM,D
sr=44100;N=int(FIM*sr);r=np.random.default_rng(4);t=np.arange(N)/sr
X='/home/claude/sfx/free-sfx-library/sounds/';L=X+'lavender-cc0-sounds/';W=L+'100-CC0-wood-metal-SFX/';K='/home/claude/sfx/kr/audio/'
def rd(f,af='anull',norm=True):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ar',str(sr),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float);return x/(np.abs(x).max()+1e-9) if norm else x
fl=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x);lp=lambda x,k:sosfilt(butter(2,k,fs=sr,output='sos'),x);rms=lambda x:np.sqrt((x[np.abs(x)>.005]**2).mean())
B={k:np.zeros(N) for k in('voz','fx','amb','mus')}
def put(x,a,g=1.,b='fx'):
    i=int(a*sr);j=max(0,-i);i=max(0,i);m=min(len(x)-j,N-i)
    if m>0:B[b][i:i+m]+=x[j:j+m]*g
I=lambda n:S[n][0];Fm=lambda n:S[n][1]
# falas; dentro do galpao ganham um eco curto
for a,k,q in VO:
    x=rd(f'voz/{k}.wav',norm=False);x/=rms(x)/.16
    if a<I('roda'):x=fl(x,140,6500)*1.05      # dentro do furgao
    if a>I('fecha'):
        y=np.concatenate([x,np.zeros(int(.5*sr))]);e=lp(y,3200)
        for d_,g in((.031,.16),(.067,.12),(.113,.085),(.181,.05)):i=int(d_*sr);y[i:]+=e[:-i]*g
        x=y
    put(x,a,1.,'voz')
# motor e freada
m=np.concatenate([rd(K+'engine.ogg')]*3);q=I('roda')+1.25;n=int((q+.95)*sr);m=lp(m[:n],1500);env=np.interp(np.arange(n)/sr,[0,3.0,I('fuga'),I('roda'),q-.2,q+.2,q+.85,q+.95],[.05,.34,.42,.5,.6,.32,.28,0]);put(m*env,0,.36)
sk=rd(K+'skid.ogg');sk=lp(sk,3000)[int(2.35*sr):int(3.05*sr)].copy();sk*=np.interp(np.linspace(0,1,len(sk)),[0,.15,.7,1],[0,1,.7,0]);put(sk,q-.55,.13)
G=[rd(X+f'plinkfx/footstep/step-gravel-{i}.wav') for i in(1,2,3,4)];CC=[rd(L+f'kenney_impactsounds/Audio/footstep_concrete_00{i}.ogg') for i in range(5)]
for k in range(60):put(G[k%4],I('fuga')+k*.08,.018)
for k in range(9):put(G[k%4],q-.9+k*.105,.05)             # terra sob o pneu
sw=rd(X+'sfx-kit/mechanical/mechanical-switch-heavy.wav');put(sw,I('roda')+2.0,.22)
# porta do furgao, pe na terra, porta batendo
put(rd(L+'100-CC0-SFX/door_open.ogg'),I('pe')-.12,.24);put(G[0]+0,I('pe')+.50,.75);put(lp(CC[0],600),I('pe')+.50,.6);dc=rd(L+'100-CC0-SFX/door_close_04.ogg');put(dc,I('frente')-.35,.42);put(dc,I('frente')+.15,.25)
# passos dos seis
def passos(a,b,v,P,g,quem=6,ab=None):
    c=.80/v/2
    for j in range(quem):
        u=a+r.uniform(0,c)
        while u<b:
            x=P[r.integers(len(P))];f=r.uniform(.9,1.12);x=np.interp(np.arange(0,len(x),f),np.arange(len(x)),x);put(x,u,g*r.uniform(.55,1)*(ab(u) if ab else 1));u+=c*r.uniform(.95,1.05)
passos(I('frente'),Fm('lado'),1.05,G,.13)
for a in(I('lado')+.7,I('lado')+1.05,I('porta')+4.4):put(lp(rd(X+'plinkfx/creature/dog-bark-3.ogg'),1300),a,.045)
# chaves, porta de aco subindo e descendo: chapas de metal reais, uma por ripa
put(rd(W+'keys_03.ogg'),I('porta')+.05,.24);put(rd(W+'lock_open_01.ogg'),I('porta')+.02+.15,.22)
MS=[lp(rd(W+f'metal_sheet_0{i}.ogg'),4200) for i in(2,3,5,6)];rk=rd(X+'sfx-kit/mechanical/mechanical-ratchet-heavy.wav')
def aco(a,b,g,ac=1.):
    u=a
    while u<b:
        w=(u-a)/(b-a);x=MS[r.integers(4)][:int(.22*sr)].copy();x*=np.linspace(1,0,len(x));put(x,u,g*r.uniform(.6,1));u+=.085-.03*w*ac
    put(rk,a,g*.6);put(rk,(a+b)/2,g*.6)
aco(I('porta')+.55,I('porta')+1.55,.17);put(rd(W+'metal_close_01.ogg'),I('porta')+1.52,.16)
for k,s in enumerate((1.75,2.05,2.15,2.35,2.45,3.75)):passos(I('porta')+s,min(Fm('porta'),I('porta')+s+1.6),1.45,CC,.22,1)
f=I('fecha');passos(f,f+.7,1.2,CC,.20,5);aco(f+.55,f+1.24,.20,2.);sl=rd(W+'metal_slam_01.ogg');put(sl,f+1.25-.09,.7);put(rd(K+'impact.ogg'),f+1.25,.45);put(lp(rd(W+'metal_falling_01.ogg'),2500),f+1.3,.10)
for d_,g in((.09,.25),(.19,.16),(.33,.09)):put(lp(sl,1400),f+1.16+d_,g)
# luz, teclado, tela
l=I('luz');lc=rd(X+'soundkit/sfx/light-switch-click.wav');put(lc,l+.25,.5);[put(sw,l+z,.08) for z in(.38,.52,.60)]
hum=(np.sin(2*np.pi*120*t)+.5*np.sin(2*np.pi*240*t))*np.interp(t,[l+.3,l+.6,I('tela'),I('tela')+.2],[0,1,1,.3]);B['amb']+=hum*.0022
ty=rd(X+'barty-motion-graphics/typing/fs-79388-keyboard-typing-wav.ogg')
def teclas(a,b,g):x=np.concatenate([ty,ty])[:int((b-a)*sr)].copy();x*=np.interp(np.arange(len(x)),[0,2000,len(x)-6000,len(x)],[0,1,1,0]);put(x,a,g)
teclas(l+.8,Fm('luz'),.09);a,b=S['maira'];teclas(a,a+(b-a)*.35,.11);teclas(a+(b-a)*.75,b,.11);T=I('tela');teclas(T,T+1.0,.16)
pu=rd(X+'soundkit/sfx/light-switch-click-off.wav');[put(pu,T+.12+i*.07,.09) for i in range(13)]
hb=rd(X+'plinkfx/alert/heartbeat-1.wav')
for k in range(4):put(hb,T+1.45+k*.9*.82,.5)
import glob
ci=rd(X+'sfx-kit/booms-and-bass/boom-hit-strong.wav') if glob.glob(X+'sfx-kit/booms-and-bass/boom-hit-strong.wav') else hb;put(ci,T+1.42,.28)
# noite la fora (vento real) e galpao fechado (abafado)
v=rd(X+'redeclipse-ambience/eerie_wind.ogg','aloop=2:2e9');v=np.resize(v,N);v/=rms(v);fora=np.interp(t,[0,f+1.1,f+1.3,FIM],[1,.8,.12,.12]);B['amb']+=v*fora*.011
# musica do Peres, baixa, abaixa na fala, some quando a porta bate
M=rd('/home/claude/souzaperes707-cell/nexo-imagens/robo/musicas/back-in-back-2-01.m4a','aloop=2:2e9');M=np.resize(M,N);M/=rms(M);B['mus']=M*np.interp(t,[0,.4,f+1.15,f+1.3,l+.8,l+2.5,T,T+1.4,FIM-.5,FIM],[.6,1,1,0,0,.62,.62,1.05,1.05,0])*.030
ev=np.convolve(np.abs(B['voz']),np.ones(8820)/8820,'same');du=1-.5*np.clip(ev/.05,0,1)
o=B['voz']+(B['fx']*1.12)*(1-.35*np.clip(ev/.05,0,1))+B['amb']+B['mus']*du;o[-int(.12*sr):]*=np.linspace(1,0,int(.12*sr));o=np.tanh(o*1.1)
def db(x):return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
for n,(a,b) in S.items():
    z=slice(int(a*sr),int(b*sr));print(f"{n:7s} voz {db(B['voz'][z]):6.1f}  efeitos {db(B['fx'][z]*1.12):6.1f}  musica {db((B['mus']*du)[z]):6.1f}  ambiente {db(B['amb'][z]):6.1f}")
o/=np.abs(o).max();w=wave.open('som0.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*30000).astype(np.int16).tobytes());w.close()
subprocess.run('ffmpeg -v error -y -i som0.wav -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 44100 -ac 2 som.wav',shell=True)
# legenda
al=[]
hms=lambda s:f'{int(s//3600)}:{int(s//60)%60:02d}:{s%60:05.2f}'
for a,k,q in VO:
    w=D[k]['w'];g=[];G_=[]
    for p in w:
        g.append(p)
        if len(' '.join(z[0] for z in g))>17 or p[0][-1] in '.,?!':G_.append(g);g=[]
    if g:G_.append(g)
    for i,g in enumerate(G_):
        s=a+g[0][1]-.03;e=a+(G_[i+1][0][1]-.03 if i+1<len(G_) else D[k]['dur']+.15);al.append(f"Dialogue: 0,{hms(max(0,s))},{hms(max(s+.2,e))},L,,0,0,0,,{{\\fscx92\\fscy92\\t(0,90,\\fscx100\\fscy100)}}{' '.join(z[0] for z in g).upper()}")
open('leg.ass','w').write("[Script Info]\nPlayResX: 720\nPlayResY: 1280\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: L,Anton,74,&H00FFFFFF,&H00180F0E,&H80000000,0,1,5,1,2,50,50,200\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n"+'\n'.join(al)+'\n')
print(len(al),'legendas')
