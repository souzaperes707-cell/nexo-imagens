# Historinha Ep1 Parte 2 "E o boleto?" (25/12/2026)
import torch, torchaudio as ta, os, json
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
N,P,M,D="narrador","narrador_s21","narradora_s21","davi"
L={
"n1":(N,"Abre o aplicativo do seu banco. Agora imagina… zero."),
"n2":(N,"O dinheiro sumiu. O boleto? Não."),
"n3":(N,"Em Pionópolis foi assim. Num minuto, o saldo estava lá. No outro, não estava mais."),
"n4":(N,"A dona Marta abre a padaria todo dia. E todo dia, para um segundo na porta. Vai que hoje voltou?"),
"n5":(N,"Não voltou."),
"n6":(N,"Ali perto, um casal fala baixinho, que é para a criança não ouvir."),
"p1":(P,"Eu falei que ia resolver."),
"m1":(M,"Resolver como?"),
"p2":(P,"Ainda não sei."),
"n7":(N,"A criança ouviu."),
"n8":(N,"E você? Ia dizer o quê para o seu filho?"),
"n9":(N,"Um ano depois, quase ninguém grita mais. Quase."),
"d1":(D,"Você acha que foi falha? Ou acha que alguém ganhou com isso?"),
"n10":(N,"Se todo mundo perdeu… para onde foi o dinheiro?"),
"n11":(N,"Continua."),
}
O="serie-nexo/hist05"; torch.set_num_threads(os.cpu_count()); os.makedirs(O,exist_ok=True)
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu",t3_model="v3")
for k,(v,t) in L.items():
    for take,sd in enumerate((5,77,21) if len(t)<45 else (5,77)):
        torch.manual_seed(sd)
        w=m.generate(t,language_id="pt",audio_prompt_path=f"serie-nexo/ref/{v}.wav",exaggeration=0.62 if v==N else 0.5,cfg_weight=0.35,temperature=0.75)
        ta.save(f"{O}/{k}_t{take}.wav",w,m.sr); print("ok",k,take,flush=True)
import whisper
wm=whisper.load_model("small"); out={}
for f in sorted(os.listdir(O)):
    if not f.endswith(".wav"): continue
    r=wm.transcribe(f"{O}/{f}",language="pt",word_timestamps=True)
    out[f]={"text":r["text"],"words":[[w["word"],round(w["start"],2),round(w["end"],2)] for s in r["segments"] for w in s["words"]]}
json.dump(out,open(f"{O}/check.json","w"),ensure_ascii=False,indent=1)
