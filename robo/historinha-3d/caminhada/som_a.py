import numpy as np,wave,subprocess
from voz import rd
sr=44100;D=18.625;N=int(D*sr);rng=np.random.default_rng(3);V='/home/claude/sn/serie-nexo/'
def put(b,x,a,g=1):i=int(a*sr);m=min(len(x),N-i);b[i:i+m]+=x[:m]*g if m>0 else 0
def lp(x,k):
    from scipy.signal import butter,sosfilt;return sosfilt(butter(2,k,fs=sr,output='sos'),x)
def bp(x,a,b):
    from scipy.signal import butter,sosfilt;return sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
v=np.zeros(N,np.float64);
for a,x in((.9,rd(V+'cap1/p05/02r_t0.wav')),(7.55,rd(V+'cap1/p05/03h_t1.wav')),(8.85,rd(V+'vozes2/r_p8_s21_t0.wav'))):put(v,x,a)
fx=np.zeros(N);t=np.arange(N)/sr
fx+=lp(rng.standard_normal(N),260)*.16*(1+.3*np.sin(t*.8))+bp(rng.standard_normal(N),500,1800)*.012
c=.71/.86/2
for k in range(int(D/c)+1):
    for off,g,f in((0,1,150),(.42*c*2,.8,210)):
        a=k*c+off
        if a>=D-.2:continue
        q=np.arange(int(.12*sr))/sr;p=(bp(rng.standard_normal(len(q)),f*4,f*16)*np.exp(-q*55)*.55+np.sin(2*np.pi*f*.6*q)*np.exp(-q*60)*.5)*rng.uniform(.8,1.1)
        put(fx,p,a,g*(.13 if a<12.45 else .15-.012*(a-12.45)))
e=np.interp(t,[0,9,11.2,12.2,13.6,16,18.6],[.06,.12,.55,1,.5,.35,.18]);f0=np.interp(t,[0,11,12.2,14,18.6],[34,38,46,40,30]);ph=2*np.pi*np.cumsum(f0)/sr
fx+=(np.sin(ph)+.6*np.sin(2*ph)+.35*np.sin(3*ph)+lp(rng.standard_normal(N),180)*.9)*e*.16
q=np.arange(int(2*sr))/sr;boom=np.sin(2*np.pi*(34*q+28*(1-np.exp(-q*14))/7))*np.exp(-q*2.4);put(fx,boom,12.42,.7);put(fx,boom,17.0,.5)
for a in(14.2,14.5,15.5,15.8,16.8):put(fx,np.sin(2*np.pi*52*q[:9000])*np.exp(-q[:9000]*22),a,.35)
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/home/claude/souzaperes707-cell/nexo-imagens/robo/musicas/back-in-back-2-01.m4a','-t',str(D),'-ar','44100','-ac','1','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768;m=np.pad(m,(0,max(0,N-len(m))))[:N]
env=lp(np.abs(v),4);env/=env.max();rm=lambda x:np.sqrt((x[np.abs(x)>.01]**2).mean())
o=v+m/rm(m)*rm(v)*.15*(1-.5*np.clip(env*2,0,1))+fx*.5;fd=np.interp(t,[0,.15,D-.5,D],[0,1,1,0]);o=np.tanh(o*fd);o/=np.abs(o).max()
w=wave.open('a0.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*31000).astype(np.int16).tobytes());w.close()
subprocess.run('ffmpeg -v error -y -i a0.wav -af loudnorm=I=-16:TP=-1.5 -ar 44100 -ac 2 a.wav',shell=True)
