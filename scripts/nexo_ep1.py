import torch, torchaudio as ta, os, sys
sys.path.insert(0,os.path.dirname(__file__)); from nexo_falas import L
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
torch.set_num_threads(os.cpu_count()); os.makedirs("serie-nexo/ep1",exist_ok=True)
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu",t3_model="v3")
ref="serie-nexo/ref/narradora_s7.wav"
for i,t in enumerate(L,1):
    for take,sd in enumerate((5,77)):
        torch.manual_seed(sd)
        w=m.generate(t,language_id="pt",audio_prompt_path=ref,exaggeration=0.5,cfg_weight=0.4,temperature=0.7)
        ta.save(f"serie-nexo/ep1/f{i:02d}_t{take}.wav",w,m.sr); print("ok",i,take,flush=True)
