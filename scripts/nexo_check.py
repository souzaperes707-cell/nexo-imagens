import whisper, glob, json, os
m=whisper.load_model("small")
out={}
for f in sorted(glob.glob("serie-nexo/ep1/*.wav")):
    r=m.transcribe(f,language="pt",word_timestamps=True)
    out[os.path.basename(f)]={"text":r["text"],"words":[[w["word"],round(w["start"],2),round(w["end"],2)] for s in r["segments"] for w in s["words"]]}
    print(os.path.basename(f),r["text"],flush=True)
json.dump(out,open("serie-nexo/check.json","w"),ensure_ascii=False,indent=1)
