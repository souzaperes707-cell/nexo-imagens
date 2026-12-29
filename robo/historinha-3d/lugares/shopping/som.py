import numpy as np,wave,subprocess,glob
from scipy.signal import butter,sosfilt
sr=44100;D=18.;N=int(D*sr);r=np.random.default_rng(8);t=np.arange(N)/sr
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x);lp=lambda x,k:sosfilt(butter(2,k,fs=sr,output='sos'),x);rms=lambda x:np.sqrt((x**2).mean())+1e-9
# conversa ao fundo: falas reais do projeto, 16 ao mesmo tempo, tom e velocidade mudados, sem dar para entender
arq=sorted(glob.glob('/home/claude/sn/serie-nexo/cap1/p*/*[rhcdn]_t0.wav'));r.shuffle(arq);fala=np.zeros(N);k=0
for v in range(16):
    i=-int(r.uniform(0,3)*sr);tom=r.uniform(.84,1.28);g=r.uniform(.4,1)
    while i<N:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',arq[k%len(arq)],'-af',f'asetrate=24000*{tom:.3f},aresample=44100','-ac','1','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768;k+=1
        a,b=max(0,i),min(N,i+len(x))
        if b>a:fala[a:b]+=x[a-i:b-i]*g
        i+=len(x)+int(r.uniform(.3,1.8)*sr)
fala=bp(fala,260,2600);ec=fala.copy()
for d,g in((.037,.6),(.079,.5),(.131,.42),(.211,.33),(.337,.22),(.48,.13)):i=int(d*sr);ec[i:]+=fala[:-i]*g
fala=lp(ec,2200);fala/=rms(fala)
passos=np.zeros(N)
for a in np.arange(0,D,.32):
    a=max(0,a+r.uniform(-.12,.12));q=np.arange(int(.07*sr))/sr;p=bp(r.standard_normal(len(q)),700,2600)*np.exp(-q*90)*r.uniform(.4,1);i=int(a*sr);m=min(len(p),N-i)
    if m>0:passos[i:i+m]+=p[:m]
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/home/claude/souzaperes707-cell/nexo-imagens/robo/musicas/back-in-back-3-01.m4a','-t',str(D),'-ar','44100','-ac','1','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768;m=np.pad(m,(0,max(0,N-len(m))))[:N];m=bp(m,150,5000);m/=rms(m)
escada=bp(r.standard_normal(N),90,170)*(1+.4*np.sin(2*np.pi*1.25*t));escada/=rms(escada)
o=m*.10+fala*.055+passos*.10+escada*.0045
print('dB em relacao a musica: conversa %.0f, escada %.0f'%(20*np.log10(.055/.10),20*np.log10(.0045/.10)))
o*=np.interp(t,[0,.4,D-1,D],[0,1,1,0]);o=np.tanh(o);o/=np.abs(o).max()
w=wave.open('a0.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*28000).astype(np.int16).tobytes());w.close()
subprocess.run('ffmpeg -v error -y -i a0.wav -af loudnorm=I=-20:TP=-2 -ar 44100 -ac 2 a.wav',shell=True)
