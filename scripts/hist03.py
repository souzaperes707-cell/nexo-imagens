# Formato A - Historinha, Parte 1 (texto fiel ao Capitulo 1), narrador homem
import torch, torchaudio as ta, os, json
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
L={
"p0":"Tudo começa com uma mensagem. Daquelas que a gente lê… e ignora.",
"p1":"Seis meses atrás, o Cláudio mandou isso aqui para a esposa.",
"p2":"E a Helena? Respondeu com um emoji. Uma carinha feliz. Grande estratégia.",
"p3":"Seis meses depois, o marido continua sumido. Cento e oitenta dias. E só agora ela entende que não era drama. Era aviso.",
"p4":"Enquanto isso, Pionópolis segue a vida. Ônibus no horário, padaria abrindo. Normal. Normal até demais.",
"p5":"Porque um ano antes, às vinte e três e quarenta e sete de uma quinta-feira, o dinheiro simplesmente… sumiu.",
"p6":"Tem gente que até hoje grita com o caixa eletrônico.",
"p7":"O caixa, educado como sempre, não respondeu.",
"p8":"E hoje, um ano depois, a Helena entra ao vivo. Será que ela vai falar o que sabe? Em três… dois… um…",
"p9":"Continua.",
}
torch.set_num_threads(os.cpu_count()); os.makedirs("serie-nexo/hist03",exist_ok=True)
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu",t3_model="v3")
ref="serie-nexo/ref/narrador.wav"
for k,t in L.items():
    for take,sd in enumerate((5,77)):
        torch.manual_seed(sd)
        w=m.generate(t,language_id="pt",audio_prompt_path=ref,exaggeration=0.62,cfg_weight=0.35,temperature=0.75)
        ta.save(f"serie-nexo/hist03/{k}_t{take}.wav",w,m.sr); print("ok",k,take,flush=True)
import whisper
wm=whisper.load_model("small"); out={}
for f in sorted(os.listdir("serie-nexo/hist03")):
    if not f.endswith(".wav"): continue
    r=wm.transcribe("serie-nexo/hist03/"+f,language="pt",word_timestamps=True)
    out[f]={"text":r["text"],"words":[[w["word"],round(w["start"],2),round(w["end"],2)] for s in r["segments"] for w in s["words"]]}
json.dump(out,open("serie-nexo/hist03/check.json","w"),ensure_ascii=False,indent=1)
