import json,numpy as np,subprocess,wave
T=json.load(open('tempo.json'));tot=T['tot'];sr=44100;N=int(tot*sr);rng=np.random.default_rng(3)
L={l['id']:l for l in T['L']}
def rd(f,ss=0):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f,'-ar','44100','-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout;return np.frombuffer(b,np.float32).copy()
voz=np.zeros(N);
for f,t in T['parts']:
    x=rd(f);i=int(t*sr);voz[i:i+len(x)]+=x[:N-i]
sfx=np.zeros(N)
def put(x,t,g=1):
    i=max(0,int(t*sr));m=min(len(x),N-i);sfx[i:i+m]+=x[:m]*g
def tt(d):return np.arange(int(d*sr))/sr
def boom(d=1.6):t=tt(d);return np.sin(2*np.pi*(38*t+30*(1-np.exp(-t*14))/14*2))*np.exp(-t*3)+.25*rng.standard_normal(len(t))*np.exp(-t*22)
def tick():t=tt(.05);return np.sin(2*np.pi*2100*t)*np.exp(-t*120)
def pop():t=tt(.12);return np.sin(2*np.pi*(420*t+1500*t*t))*np.exp(-t*30)
def whoosh(d=.45):
    t=tt(d);n=rng.standard_normal(len(t));k=np.ones(24)/24;n=np.convolve(n,k,'same');return n*np.sin(np.pi*t/d)**2*2
def bip(f,d=.13):t=tt(d);return np.sin(2*np.pi*f*t)*np.minimum(1,(d-t)/.02)
z=L['abre']['w'][-1][1]-.1
for i in range(int(z/.5)):put(tick(),.1+i*.5,.35)
put(boom(),z,.55)
v=L['vin']['t0'];put(whoosh(.7),v+.35,.5);put(tick(),v+.05,.5);put(tick(),v+.45,.6);put(boom(2.2),v+.95,.75)
for k in('p3','p4','p6','p8'):put(whoosh(),L[k]['t0']-.2,.28)
put(pop(),L['p1']['w'][2][2]+.9,.3);put(pop(),[w for w in L['p2']['w'] if w[0].startswith('emoji')][0][1],.35)
put(boom(1.2),L['p3']['w'][-2][1],.5);put(pop(),L['p6']['t0'],.3)
t0=L['p6']['t0']
while t0<L['p7']['t0']-.1:put(boom(.18),t0,.28);t0+=.62
for w,f in zip(L['p8']['w'][-3:],(880,880,1320)):put(bip(f),w[1],.10)
put(whoosh(),L['p9']['t0']-.2,.3);put(boom(1.4),L['p9']['t0'],.35)
# musica do autor (back-in-back), baixinha; riff so na vinheta
mus=np.zeros(N);cf=int(.4*sr);pos=int((L['p0']['t0']-.4)*sr)
for k in('06','07','08','09','10','11'):
    x=rd(f'mus/back-in-back-3-{k}.m4a');e=np.ones(len(x));e[:cf]=np.linspace(0,1,cf);e[-cf:]=np.linspace(1,0,cf);x=x*e
    if pos>=N:break
    m=min(len(x),N-pos);mus[pos:pos+m]+=x[:m];pos+=len(x)-cf
r=lambda x:np.sqrt((x**2).mean()+1e-12)
mus/=r(mus[mus!=0])
rf=rd('mus/raw-power-riff-01.m4a');i=int((v+.95)*sr);d=int(2.4*sr);x=rf[:d]*np.minimum(1,np.linspace(6,0,d));x/=r(x);mus2=np.zeros(N);mus2[i:i+d]=x
env=np.convolve(np.abs(voz),np.ones(8820)/8820,'same');duck=1-.55*np.clip(env/.03,0,1)
vr=r(voz[np.abs(voz)>.01]);mus*=vr*.20*duck
fo=int(2*sr);mus[-fo:]*=np.linspace(1,0,fo)
mix=voz+mus+mus2*vr*.42+sfx*.38
wv=wave.open('mix0.wav','w');wv.setnchannels(1);wv.setsampwidth(2);wv.setframerate(sr);mix=np.tanh(mix*1.0);wv.writeframes((mix*32000/max(1,np.abs(mix).max())).astype(np.int16).tobytes());wv.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','mix0.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar','44100','-ac','2','mix.wav'],check=True)
