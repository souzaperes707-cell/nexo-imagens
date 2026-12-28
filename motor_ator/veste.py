# Etapa 2: a voz travada. Chatterbox VC (MIT) passa a interpretacao para a voz do personagem.
import sys,os,glob,json,torch,torchaudio as ta;sys.path.insert(0,'motor')
from vozes_trava import voz
from chatterbox.vc import ChatterboxVC
p=sys.argv[1];os.makedirs('at',exist_ok=True);POVO=p.startswith('povo');torch.set_num_threads(os.cpu_count());m=None if POVO else ChatterboxVC.from_pretrained('cpu')
for f in sorted(glob.glob(f'ator/{p}_*.wav')):
    b=os.path.basename(f)
    if POVO:os.rename(f,'at/'+b);continue
    torch.manual_seed(5);w=m.generate(f,target_voice_path=voz(p));ta.save('at/'+b,w,m.sr);os.rename(f,'at/cru_'+b);print('ok',b,flush=True)
import whisper
wm=whisper.load_model('small');json.dump({f:wm.transcribe('at/'+f,language='pt')['text'] for f in sorted(os.listdir('at')) if f.endswith('.wav')},open(f'at/check_{p}.json','w'),ensure_ascii=False,indent=1)
