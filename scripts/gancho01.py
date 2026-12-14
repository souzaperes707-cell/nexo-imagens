# Video Gancho 01 - narracao (texto do livro; gancho adaptado)
import torch, torchaudio as ta, os, json
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
L={
"g01":"Às vinte e três e quarenta e sete, o seu dinheiro sumiu da conta. Sem erro de sistema.",
"g02":"Pionópolis não parou. Esse foi o problema.",
"g03":"No centro antigo, um senhor aposentado batia com a palma da mão num caixa eletrônico desligado. Eu trabalhei quarenta anos! Ninguém respondeu.",
"g04":"O problema já não era o dinheiro, era a sensação de que aquele dinheiro nunca tinha sido realmente deles.",
"g06":"Dentro do estúdio, a luz vermelha acendeu. Boa noite. Hoje completamos um ano do que ficou conhecido como Confisco, dois ponto zero.",
"g07":"Nexo. O capítulo um é grátis. Link na bio.",
}
torch.set_num_threads(os.cpu_count()); os.makedirs("serie-nexo/gancho01",exist_ok=True)
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu",t3_model="v3")
ref="serie-nexo/ref/narradora_s7.wav"
for k,t in L.items():
    for take,sd in enumerate((5,77,123) if k=="g01" else (5,77)):
        torch.manual_seed(sd)
        w=m.generate(t,language_id="pt",audio_prompt_path=ref,exaggeration=0.6 if k in("g01","g03") else 0.5,cfg_weight=0.4,temperature=0.7)
        ta.save(f"serie-nexo/gancho01/{k}_t{take}.wav",w,m.sr); print("ok",k,take,flush=True)
import whisper
wm=whisper.load_model("small"); out={}
for f in sorted(os.listdir("serie-nexo/gancho01")):
    if not f.endswith(".wav"): continue
    r=wm.transcribe("serie-nexo/gancho01/"+f,language="pt",word_timestamps=True)
    out[f]={"text":r["text"],"words":[[w["word"],round(w["start"],2),round(w["end"],2)] for s in r["segments"] for w in s["words"]]}
json.dump(out,open("serie-nexo/gancho01/check.json","w"),ensure_ascii=False,indent=1)
