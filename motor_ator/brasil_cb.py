# Chatterbox Multilingual pt-BR (MIT), voz travada
import sys,os,json,torch,torchaudio as ta;sys.path.insert(0,'motor')
from vozes_trava import voz
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
from huggingface_hub import hf_hub_download
from safetensors.torch import load_file
p=sys.argv[1];J=json.load(open('brasil.json'))[p]['falas'];os.makedirs('at',exist_ok=True);torch.set_num_threads(os.cpu_count());m=ChatterboxMultilingualTTS.from_pretrained(device='cpu',t3_model='v3')
s=load_file(hf_hub_download('ResembleAI/Chatterbox-Multilingual-pt-br','t3_pt_br.safetensors'));s=s.get('model',[s])[0] if 'model' in s else s;print(m.t3.load_state_dict(s,strict=False));m.t3.eval()
for k,(t,x,c,_) in enumerate(J):
    for i,sd in enumerate((5,77,131,404,911)):torch.manual_seed(sd);w=m.generate(t,language_id='pt',audio_prompt_path=voz(p),exaggeration=x,cfg_weight=c,temperature=.8);ta.save(f'at/{p}_{k}_cb{i}.wav',w,m.sr);print('ok',p,k,i,flush=True)
