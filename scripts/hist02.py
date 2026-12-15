# Formato A - Historinha, Parte 1 (texto fiel ao Capitulo 1), narrador homem
import torch, torchaudio as ta, os, json
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
L={
"n0":"Tudo começa com uma mensagem.",
"n1":"No centro antigo, um senhor aposentado batia com a palma da mão num caixa eletrônico desligado.",
"n2":"Eu trabalhei quarenta anos!",
"n3":"Ninguém respondeu.",
}
torch.set_num_threads(os.cpu_count()); os.makedirs("serie-nexo/hist02",exist_ok=True)
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu",t3_model="v3")
ref="serie-nexo/ref/narrador.wav"
for k,t in L.items():
    for take,sd in enumerate((5,77)):
        torch.manual_seed(sd)
        w=m.generate(t,language_id="pt",audio_prompt_path=ref,exaggeration=0.8 if k=="n2" else 0.55,cfg_weight=0.4,temperature=0.7)
        ta.save(f"serie-nexo/hist02/{k}_t{take}.wav",w,m.sr); print("ok",k,take,flush=True)
import whisper
wm=whisper.load_model("small"); out={}
for f in sorted(os.listdir("serie-nexo/hist02")):
    if not f.endswith(".wav"): continue
    r=wm.transcribe("serie-nexo/hist02/"+f,language="pt",word_timestamps=True)
    out[f]={"text":r["text"],"words":[[w["word"],round(w["start"],2),round(w["end"],2)] for s in r["segments"] for w in s["words"]]}
json.dump(out,open("serie-nexo/hist02/check.json","w"),ensure_ascii=False,indent=1)
