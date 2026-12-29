# Falas da cena-teste do galpao (Capitulo 8), vozes escolhidas pelo Peres. Uso: python scripts/galpao.py 0|1|2
import torch, torchaudio as ta, os, json, sys
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
torch.set_num_threads(os.cpu_count()); g=int(sys.argv[1]); O="serie-nexo/galpao"; os.makedirs(O,exist_ok=True)
F=[("01d","davi",.55,.4,"Tem viatura dois quarteirões atrás."),
("02n","nando_op3",.5,.4,"Conheço um lugar onde câmera não alcança. Dois minutos."),
("03v","vargas",.5,.4,"Vai."),
("04n","nando_op3",.55,.4,"Onde estávamos mesmo?"),
("05r","rafael",.6,.4,"Estávamos descobrindo que o chip não diz tudo que precisamos saber. E que o sistema sabe que temos o chip."),
("06n","nando_op3",.55,.4,"Então eles sabem o que temos. Nós não sabemos o que eles têm."),
("07h","helena",.65,.35,"Tem como descobrir o que eles sabem sobre nós?"),
("08m","maira_op1",.55,.4,"Não diretamente. Mas tem como inferir pela forma como eles estão respondendo."),
("09v","vargas",.5,.4,"Temos tempo. Pouco. Mas temos.")]
L=[l for i,l in enumerate(F) if i%3==g]
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu",t3_model="v3")
for k,r,ex,cf,t in L:
    for take,sd in enumerate((5,77,31,12) if len(t)<32 else (5,77,31)):
        torch.manual_seed(sd); w=m.generate(t,language_id="pt",audio_prompt_path=f"serie-nexo/ref/{r}.wav",exaggeration=ex,cfg_weight=cf,temperature=0.75)
        ta.save(f"{O}/{k}_t{take}.wav",w,m.sr); print("ok",k,take,flush=True)
import whisper
wm=whisper.load_model("small"); out={}; A={l[0]:l[4] for l in L}
for f in sorted(os.listdir(O)):
    if not f.endswith(".wav") or f[:3] not in A: continue
    r=wm.transcribe(f"{O}/{f}",language="pt",word_timestamps=True)
    out[f]={"alvo":A[f[:3]],"text":r["text"],"words":[[w["word"],round(w["start"],2),round(w["end"],2)] for s in r["segments"] for w in s["words"]]}
json.dump(out,open(f"{O}/check{g}.json","w"),ensure_ascii=False,indent=1)
