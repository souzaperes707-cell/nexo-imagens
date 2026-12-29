# VoxCPM2 (Apache 2.0): clona a voz travada e aceita direcao entre parenteses
import sys,os,json,torch,soundfile as sf;sys.path.insert(0,'motor')
from vozes_trava import voz
from voxcpm import VoxCPM
p=sys.argv[1];J=json.load(open('brasil.json'))[p]['falas'];os.makedirs('at',exist_ok=True);torch.set_num_threads(os.cpu_count());m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False)
for i,sd in enumerate((5,77,131)):
    for k,(t,_,_,d) in enumerate(J):torch.manual_seed(sd);w=m.generate(text=f'({d}){t}',reference_wav_path=voz(p),cfg_value=2.0,inference_timesteps=10);sf.write(f'at/{p}_{k}_vx{i}.wav',w,m.tts_model.sample_rate);print('ok',p,k,i,flush=True)
