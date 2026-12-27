# Vozes da Maira e do Nando (26/12/2026): 3 opcoes de cada, para o Peres escolher
import torch, soundfile as sf, os, numpy as np
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(os.cpu_count())
BR=" Native speaker from Brazil, natural Brazilian Portuguese; definitely not European Portuguese and not a foreign accent. Not a narrator, not a radio voice."
T={"maira":"Demoraram. Eu sabia que alguém ia aparecer, só não sabia quem. Se eu errar a senha três vezes, apaga tudo.",
"nando":"Eu sabia. Sempre é problema quando você aparece. Mas conheço um lugar onde câmera não alcança. Dois minutos."}
D={"maira":[(11,"A 26-year-old Brazilian woman, a self-taught hacker; light mezzo voice, dry and quick, low energy, precise, a little ironic, speaks as if thinking aloud while typing."),
(23,"A 26-year-old Brazilian woman, a guarded young hacker; slightly husky low female voice, calm and flat, few emotions shown, tired from sleepless nights, intimate."),
(42,"A 26-year-old Brazilian woman, a brilliant and restless hacker; clear bright young voice, fast, sharp, confident, urban, with contained tension.")],
"nando":[(11,"A Brazilian car mechanic of about forty; warm, slightly hoarse baritone, relaxed, good-humored, simple street-smart way of speaking, deadpan jokes."),
(23,"A Brazilian car mechanic of about forty; deep gravelly voice, slow, calm under pressure, loyal, dry humor, working-class neighborhood."),
(42,"A Brazilian car mechanic of about forty; medium-pitched lively voice, talkative and warm, a smile in the voice, quick reactions, neighborhood accent.")]}
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.float32)
os.makedirs("serie-nexo/ref",exist_ok=True)
for q,l in D.items():
    for i,(sd,d) in enumerate(l,1):
        torch.manual_seed(sd);w,sr=m.generate_voice_design(text=T[q],language="Portuguese",instruct=d+BR)
        sf.write(f"serie-nexo/ref/{q}_op{i}.wav",np.asarray(w[0],dtype=np.float32),sr);print("ok",q,i,len(w[0])/sr,flush=True)
