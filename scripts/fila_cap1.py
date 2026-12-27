# Grava as falas de uma parte do roteiro_cap1.json com as vozes travadas. Uso: python scripts/fila_cap1.py 4
import torch, torchaudio as ta, os, json, sys
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
torch.set_num_threads(os.cpu_count()); n=int(sys.argv[1]); O=f"serie-nexo/cap1/p{n:02d}"; os.makedirs(O,exist_ok=True)
P=[p for p in json.load(open("serie-nexo/roteiro/roteiro_cap1.json"))["partes"] if p["n"]==n][0]
V={"n":("narrador",.62,.35),"h":("helena",.7,.35),"r":("rafael",.6,.4),"c":("claudio",.65,.4),"d":("davi",.7,.4)}
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu",t3_model="v3")
for i,l in enumerate(P["linhas"]):
    if l["a"]: continue
    r,ex,cf=V[l["q"]]
    for take,sd in enumerate((5,77,31,12) if len(l["t"])<22 else (5,77)):
        torch.manual_seed(sd)
        w=m.generate(l["t"],language_id="pt",audio_prompt_path=f"serie-nexo/ref/{r}.wav",exaggeration=ex,cfg_weight=cf,temperature=0.75)
        ta.save(f"{O}/{i:02d}{l['q']}_t{take}.wav",w,m.sr); print("ok",i,take,flush=True)
import whisper
wm=whisper.load_model("small"); out={}
for f in sorted(os.listdir(O)):
    if not f.endswith(".wav"): continue
    r=wm.transcribe(f"{O}/{f}",language="pt",word_timestamps=True)
    out[f]={"alvo":P["linhas"][int(f[:2])]["t"],"text":r["text"],"words":[[w["word"],round(w["start"],2),round(w["end"],2)] for s in r["segments"] for w in s["words"]]}
json.dump(out,open(f"{O}/check.json","w"),ensure_ascii=False,indent=1)
