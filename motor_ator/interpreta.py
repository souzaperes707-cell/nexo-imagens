# Etapa 1: o ator. Qwen3-TTS VoiceDesign (Apache 2.0) interpreta a fala com direcao escrita.
import json,sys,os,torch,soundfile as sf,time
from qwen_tts import Qwen3TTSModel
p=sys.argv[1];J=json.load(open('ator.json'))[p];os.makedirs('ator',exist_ok=True);torch.set_num_threads(os.cpu_count())
m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign',device_map='cpu',dtype=torch.float32,attn_implementation='sdpa')
for i,s in enumerate((11,47,203,512,888,1301)):
    for k,(t,d) in enumerate(J['falas']):
        torch.manual_seed(s);a=time.time();w,sr=m.generate_voice_design(text=t,language='Portuguese',instruct=J['voz']+' '+d);sf.write(f'ator/{p}_{k}_t{i}.wav',w[0],sr);print('ok',p,k,i,round(len(w[0])/sr,2),'s em',round(time.time()-a),flush=True)
