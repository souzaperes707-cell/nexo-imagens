import subprocess,numpy as np,glob,json
def rd(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af','silenceremove=start_periods=1:start_threshold=-48dB,areverse,silenceremove=start_periods=1:start_threshold=-48dB,areverse,loudnorm=I=-17:TP=-2','-ar','44100','-ac','1','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
A='/home/claude/sn/serie-nexo/cap1/p05/'
if __name__=="__main__":
  c=json.load(open(A+'check.json'))
  for k in sorted(c):
      if k[:2] in('02','03'):print(k,c[k] if not isinstance(c[k],dict) else {a:b for a,b in c[k].items() if a!='w'},round(len(rd(A+k))/44100,2))
  print(glob.glob('/home/claude/sn/serie-nexo/**/r_p8_s21_t0.wav',recursive=True))
