# Formato A - Historinha, Parte 1 (texto fiel ao Capitulo 1), narrador homem
import torch, torchaudio as ta, os, json
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
L={
"m1":"Se eu demorar, não confia em ninguém.",
"m2":"A mensagem tinha seis meses. Helena tinha lido uma vez, respondido com um emoji e seguido em frente.",
"m3":"Agora, no camarim da emissora, com o marido sumido há cento e oitenta dias, ela entendia que não era drama. Era aviso.",
"m4":"Pionópolis não parou. Esse foi o problema.",
"m5":"Um ano antes, não houve explosão. Houve um número.",
"m6":"Um saldo bancário que existia às vinte e três e quarenta e seis de uma quinta-feira comum, e deixou de existir às vinte e três e quarenta e sete.",
"m7":"Dentro do estúdio, a luz vermelha acendeu. Em três... dois... um...",
"m8":"Continua.",
}
torch.set_num_threads(os.cpu_count()); os.makedirs("serie-nexo/hist01",exist_ok=True)
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu",t3_model="v3")
ref="serie-nexo/ref/narrador.wav"
for k,t in L.items():
    for take,sd in enumerate((5,77)):
        torch.manual_seed(sd)
        w=m.generate(t,language_id="pt",audio_prompt_path=ref,exaggeration=0.55,cfg_weight=0.4,temperature=0.7)
        ta.save(f"serie-nexo/hist01/{k}_t{take}.wav",w,m.sr); print("ok",k,take,flush=True)
import whisper
wm=whisper.load_model("small"); out={}
for f in sorted(os.listdir("serie-nexo/hist01")):
    if not f.endswith(".wav"): continue
    r=wm.transcribe("serie-nexo/hist01/"+f,language="pt",word_timestamps=True)
    out[f]={"text":r["text"],"words":[[w["word"],round(w["start"],2),round(w["end"],2)] for s in r["segments"] for w in s["words"]]}
json.dump(out,open("serie-nexo/hist01/check.json","w"),ensure_ascii=False,indent=1)
