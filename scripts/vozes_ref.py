# Voz do Rafael (personagem) - 3 opcoes via Qwen3 VoiceDesign
import torch, soundfile as sf, os, numpy as np
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(os.cpu_count())
TXT="Ele não sumiria assim. Se ele sumiu do jeito que sumiu, é porque chegou perto de algo. Perto demais."
DESC=("A Brazilian man in his early forties, a tired financial risk analyst talking quietly to a close friend in a café; "
 "medium-pitched tenor voice, slightly husky and worn, intimate conversational tone, restrained emotion, not a narrator, not radio voice. "
 "Native speaker from São Paulo, Brazil; definitely not European Portuguese and not a foreign accent.")
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.float32)
os.makedirs("serie-nexo/ref",exist_ok=True)
def f0(w,sr):
    x=w[::max(1,sr//16000)]; s=16000; out=[]
    for i in range(0,len(x)-1024,800):
        v=x[i:i+1024]
        if np.abs(v).mean()<0.02: continue
        v=v-v.mean(); c=np.correlate(v,v,'full')[1023:]; lo,hi=s//400,s//60; k=np.argmax(c[lo:hi])+lo
        if c[k]>0.3*c[0]: out.append(s/k)
    return float(np.median(out)) if out else 999
for sd in (7,21,33):
    torch.manual_seed(sd)
    w,sr=m.generate_voice_design(text=TXT,language="Portuguese",instruct=DESC)
    a=np.asarray(w[0],dtype=np.float32)
    sf.write(f"serie-nexo/ref/rafael_s{sd}.wav",a,sr); print("ok",sd,round(f0(a,sr)),flush=True)
