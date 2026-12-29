import numpy as np,wave,subprocess
from scipy.signal import butter,sosfilt
sr=44100;D=18.;N=int(D*sr);r=np.random.default_rng(8);t=np.arange(N)/sr
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x);lp=lambda x,k:sosfilt(butter(2,k,fs=sr,output='sos'),x)
o=np.zeros(N)
# murmurio: muitas "vozes" de ruido em faixas de fala, cada uma com seu ritmo de silabas
for k in range(26):
    f=r.uniform(220,620);e=np.clip(lp(r.standard_normal(N),r.uniform(2.5,5))*60,0,None);e/=e.max();g=np.clip(lp(r.standard_normal(N),.35)*200,0,1);o+=(bp(r.standard_normal(N),f,f*1.7)+.5*bp(r.standard_normal(N),f*3.2,f*4.4))*e*g
o/=np.sqrt((o**2).mean());ec=o.copy()
for d,g in((.043,.5),(.091,.4),(.167,.3),(.29,.2)):i=int(d*sr);ec[i:]+=o[:-i]*g
o=ec*.05
o+=lp(r.standard_normal(N),140)*.10+bp(r.standard_normal(N),95,130)*.06*(1+.5*np.sin(2*np.pi*1.25*t))   # ar e motor da escada
for a in np.arange(0,D,.8/2.5):   # passos espalhados
    a+=r.uniform(-.12,.12)
    if a<0:continue
    q=np.arange(int(.07*sr))/sr;p=bp(r.standard_normal(len(q)),900,3800)*np.exp(-q*90)*r.uniform(.05,.16);i=int(a*sr);m=min(len(p),N-i);o[i:i+m]+=p[:m] if m>0 else 0
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/home/claude/souzaperes707-cell/nexo-imagens/robo/musicas/back-in-back-3-01.m4a','-t',str(D),'-ar','44100','-ac','1','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768;m=np.pad(m,(0,max(0,N-len(m))))[:N];m=bp(m,220,3600);m2=m.copy();i=int(.11*sr);m2[i:]+=m[:-i]*.35;o+=m2/np.sqrt((m2**2).mean())*.028
o*=np.interp(t,[0,.4,D-1,D],[0,1,1,0]);o=np.tanh(o);o/=np.abs(o).max()
w=wave.open('a0.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*28000).astype(np.int16).tobytes());w.close()
subprocess.run('ffmpeg -v error -y -i a0.wav -af loudnorm=I=-20:TP=-2 -ar 44100 -ac 2 a.wav',shell=True)
