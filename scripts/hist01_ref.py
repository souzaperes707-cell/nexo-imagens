import torch, soundfile as sf, os, numpy as np
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(os.cpu_count())
TXT="Pionópolis não parou. Esse foi o problema. O sol continuou nascendo no mesmo lugar, e a cidade fingiu que tudo estava normal."
DESC=("A Brazilian man in his forties, deep and warm baritone voice, serious true-crime documentary narrator; calm, measured pace with dramatic pauses; "
 "clear diction. Native speaker from São Paulo, Brazil; definitely not European Portuguese and not a foreign accent.")
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.float32)
os.makedirs("serie-nexo/ref",exist_ok=True)
def f0(w,sr):
    x=w[::max(1,sr//16000)]; s=16000; out=[]
    for i in range(0,len(x)-1024,800):
        v=x[i:i+1024]; 
        if np.abs(v).mean()<0.02: continue
        v=v-v.mean(); c=np.correlate(v,v,'full')[1023:]; lo,hi=s//400,s//60; k=np.argmax(c[lo:hi])+lo
        if c[k]>0.3*c[0]: out.append(s/k)
    return float(np.median(out)) if out else 999
best=None
for sd in (7,21,33):
    torch.manual_seed(sd)
    w,sr=m.generate_voice_design(text=TXT,language="Portuguese",instruct=DESC)
    a=np.asarray(w[0],dtype=np.float32); p=f0(a,sr)
    sf.write(f"serie-nexo/ref/narrador_s{sd}.wav",a,sr); print("ok",sd,p,flush=True)
    if 75<p<160 and (best is None or abs(p-110)<abs(best[1]-110)): best=(sd,p)
sd=best[0] if best else 7
import shutil; shutil.copy(f"serie-nexo/ref/narrador_s{sd}.wav","serie-nexo/ref/narrador.wav"); print("escolhido",sd,best)
