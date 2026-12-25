# Historinha Ep1 Parte 2 V3: fala imaginada da Helena (aprovada pelo Peres em 25/12/2026), narrador e Claudio na TV
import torch, torchaudio as ta, os, json
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
torch.set_num_threads(os.cpu_count()); O="serie-nexo/hist06"; os.makedirs(O,exist_ok=True)
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu",t3_model="v3")
R="serie-nexo/ref/"
L=[("hb1","Boa noite. O seu dinheiro não sumiu.","helena",.8,.35),("hb2","Alguém pegou.","helena",.85,.35),("hb3","E eu estou lendo o que mandaram eu ler.","helena",.85,.35),
("n1","Foi isso que ela quis dizer. O que ela disse… foi outra coisa.","narrador",.62,.35),("n2","No telão atrás dela, uma imagem trava. Uma mãe, com o filho no colo.","narrador",.62,.35),
("c1a","Se você está vendo isso… então funcionou.","narrador_s33",.7,.4),("c1b","Se você está vendo isso… então funcionou.","narrador_s7",.7,.4)]
for k,t,r,ex,cf in L:
    for take,sd in enumerate((5,77,31)):
        torch.manual_seed(sd)
        w=m.generate(t,language_id="pt",audio_prompt_path=R+r+".wav",exaggeration=ex,cfg_weight=cf,temperature=0.75)
        ta.save(f"{O}/{k}_t{take}.wav",w,m.sr); print("ok",k,take,flush=True)
import whisper
wm=whisper.load_model("small"); out={}
for f in sorted(os.listdir(O)):
    if not f.endswith(".wav"): continue
    r=wm.transcribe(f"{O}/{f}",language="pt",word_timestamps=True)
    out[f]={"text":r["text"],"words":[[w["word"],round(w["start"],2),round(w["end"],2)] for s in r["segments"] for w in s["words"]]}
json.dump(out,open(f"{O}/check.json","w"),ensure_ascii=False,indent=1)
