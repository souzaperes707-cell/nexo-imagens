import torch, soundfile as sf, os, sys
sys.path.insert(0,os.path.dirname(__file__)); from nexo_falas import REF_TXT, REF_DESC
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(os.cpu_count())
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.float32)
os.makedirs("serie-nexo/ref",exist_ok=True)
for sd in (7,21):
    torch.manual_seed(sd)
    w,sr=m.generate_voice_design(text=REF_TXT,language="Portuguese",instruct=REF_DESC)
    sf.write(f"serie-nexo/ref/narradora_s{sd}.wav",w[0],sr); print("ok",sd,flush=True)
