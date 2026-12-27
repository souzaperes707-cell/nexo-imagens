# Cada opcao fala no motor final (Chatterbox), com frases do livro
import torch, torchaudio as ta, os, json
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
torch.set_num_threads(os.cpu_count()); O="serie-nexo/elenco"; os.makedirs(O,exist_ok=True)
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu",t3_model="v3")
F={"maira":["Demoraram.","Isso não é uma frase. É uma instrução.","Se eu errar a senha três vezes, apaga tudo."],
"nando":["Sempre é problema quando você aparece.","Conheço um lugar onde câmera não alcança. Dois minutos.","Mecânico tem muito tempo livre esperando peça."]}
for q,l in F.items():
    for i in (1,2,3):
        for k,t in enumerate(l,1):
            for c,sd in enumerate((5,77)):
                torch.manual_seed(sd);w=m.generate(t,language_id="pt",audio_prompt_path=f"serie-nexo/ref/{q}_op{i}.wav",exaggeration=.6,cfg_weight=.4,temperature=.75)
                ta.save(f"{O}/{q}_op{i}_f{k}_t{c}.wav",w,m.sr);print(q,i,k,c,flush=True)
import whisper
wm=whisper.load_model("small");out={f:wm.transcribe(f"{O}/{f}",language="pt")["text"] for f in sorted(os.listdir(O)) if f.endswith(".wav")}
json.dump(out,open(f"{O}/check.json","w"),ensure_ascii=False,indent=1)
