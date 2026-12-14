# Ganchos 1, 2 e 3 (fato real + corte para Pionopolis)
import torch, torchaudio as ta, os, json
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
L={
"h1c":"O governo anunciou um novo pacote: cortes de gastos e novos impostos. Seiscentos e quarenta e cinco bilhões de reais até dois mil e trinta. As medidas ainda precisam passar pelo Congresso. Na lista de quem paga mais: bancos, big techs e produtores rurais ricos. E você? Vai sentir no bolso?",
"h2c":"Golpes do Pix: mais de cinco bilhões e seiscentos milhões de reais não foram devolvidos às vítimas. Um estudo projeta que o Brasil vai fechar o ano com cerca de trinta e nove milhões de contestações. Dinheiro que some, e não volta.",
"h3c":"A reforma tributária vai mudar o jeito de pagar imposto. A partir de dois mil e vinte e sete, um mecanismo vai separar os tributos automaticamente, no momento do pagamento. Na hora. Sem você fazer nada.",
}
OLD={
"h1a":"Cortes e novos impostos. Seiscentos e quarenta e cinco bilhões, até dois mil e trinta.",
"h1b":"Em Pionópolis, ninguém pediu licença. Levaram tudo às vinte e três e quarenta e sete.",
"h2a":"Mais de cinco bilhões e seiscentos milhões em golpes do Pix não foram devolvidos.",
"h2b":"Em Pionópolis, não foi golpe. Foi o sistema.",
"h3a":"Em dois mil e vinte e sete, o imposto vai ser separado automaticamente, na hora do pagamento.",
"h3b":"E se um dia o sistema decidir levar tudo? Em Pionópolis, levou. Às vinte e três e quarenta e sete.",
}
torch.set_num_threads(os.cpu_count()); os.makedirs("serie-nexo/gancho03",exist_ok=True)
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu",t3_model="v3")
ref="serie-nexo/ref/narradora_s7.wav"
for k,t in L.items():
    for take,sd in enumerate((5,77)):
        torch.manual_seed(sd)
        w=m.generate(t,language_id="pt",audio_prompt_path=ref,exaggeration=0.7 if k.endswith("c") else 0.6,cfg_weight=0.45,temperature=0.7)
        ta.save(f"serie-nexo/gancho03/{k}_t{take}.wav",w,m.sr); print("ok",k,take,flush=True)
import whisper
wm=whisper.load_model("small"); out={}
for f in sorted(os.listdir("serie-nexo/gancho03")):
    if not f.endswith(".wav"): continue
    r=wm.transcribe("serie-nexo/gancho03/"+f,language="pt",word_timestamps=True)
    out[f]={"text":r["text"],"words":[[w["word"],round(w["start"],2),round(w["end"],2)] for s in r["segments"] for w in s["words"]]}
json.dump(out,open("serie-nexo/gancho03/check.json","w"),ensure_ascii=False,indent=1)
