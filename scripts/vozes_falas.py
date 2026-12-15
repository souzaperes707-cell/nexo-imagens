# Falas dos baloes da Parte 2: Helena (voz ja existente) e Rafael (3 opcoes)
import torch, torchaudio as ta, os, json
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
torch.set_num_threads(os.cpu_count()); O="serie-nexo/vozes2"; os.makedirs(O,exist_ok=True)
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu",t3_model="v3")
H={"h_p2":"Boa noite. Hoje completamos um ano…","h_p4":"…segundo fontes oficiais…","h_p7":"Você encontrou algo."}
R={"r_p6":"O de sempre?","r_p8":"De algo que não querem que apareça.","r_amostra":"Ele não sumiria assim. Perto demais."}
def gen(txt,ref,name):
    for take,sd in enumerate((5,77)):
        torch.manual_seed(sd)
        w=m.generate(txt,language_id="pt",audio_prompt_path=ref,exaggeration=0.7,cfg_weight=0.4,temperature=0.75)
        ta.save(f"{O}/{name}_t{take}.wav",w,m.sr); print("ok",name,take,flush=True)
for k,t in H.items(): gen(t,"serie-nexo/ref/narradora_s7.wav",k)
for sd in (7,21,33):
    for k,t in R.items(): gen(t,f"serie-nexo/ref/rafael_s{sd}.wav",f"{k}_s{sd}")
import whisper
wm=whisper.load_model("small"); out={}
for f in sorted(os.listdir(O)):
    if not f.endswith(".wav"): continue
    r=wm.transcribe(f"{O}/{f}",language="pt",word_timestamps=True)
    out[f]={"text":r["text"],"words":[[w["word"],round(w["start"],2),round(w["end"],2)] for s in r["segments"] for w in s["words"]]}
json.dump(out,open(f"{O}/check.json","w"),ensure_ascii=False,indent=1)
