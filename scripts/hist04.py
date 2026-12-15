# Formato A - Historinha, Parte 2 (texto fiel ao Capitulo 1), narrador homem
import torch, torchaudio as ta, os, json
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
L={
"p0":"E se a notícia que você ouve toda noite… não fosse bem a verdade?",
"p1":"Na parte um, a Helena entrou ao vivo. Lá fora, uma van escura. Sem logotipo. Parada tempo demais.",
"p2":"Oito anos de telejornal. Voz firme. E uma regra: nunca olhar para o telão.",
"p3":"Até que uma imagem trava. Uma mãe, com o filho no colo. A Helena conhece esse olhar. Viu na própria mãe, aos oito anos.",
"p4":"Então ela faz uma coisa pequena. Uma palavra que não estava no teleprompter. Uma só. Ninguém percebeu.",
"p5":"O estúdio voltou ao normal. A Helena… não completamente.",
"p6":"Três quadras dali, num café, o Rafael já esperava. De costas para a parede. Quem senta assim gosta de ver quem entra.",
"p7":"Ela pergunta se ele achou alguma coisa. Ele hesita. Um segundo só. Mas jornalista ouve até o que não é dito.",
"p8":"Segundo o Rafael, o Cláudio chegou perto de algo. Perto demais. Perto de quê?",
"p9":"Continua.",
}
torch.set_num_threads(os.cpu_count()); os.makedirs("serie-nexo/hist04",exist_ok=True)
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu",t3_model="v3")
ref="serie-nexo/ref/narrador.wav"
for k,t in L.items():
    for take,sd in enumerate((5,77)):
        torch.manual_seed(sd)
        w=m.generate(t,language_id="pt",audio_prompt_path=ref,exaggeration=0.62,cfg_weight=0.35,temperature=0.75)
        ta.save(f"serie-nexo/hist04/{k}_t{take}.wav",w,m.sr); print("ok",k,take,flush=True)
import whisper
wm=whisper.load_model("small"); out={}
for f in sorted(os.listdir("serie-nexo/hist04")):
    if not f.endswith(".wav"): continue
    r=wm.transcribe("serie-nexo/hist04/"+f,language="pt",word_timestamps=True)
    out[f]={"text":r["text"],"words":[[w["word"],round(w["start"],2),round(w["end"],2)] for s in r["segments"] for w in s["words"]]}
json.dump(out,open("serie-nexo/hist04/check.json","w"),ensure_ascii=False,indent=1)
