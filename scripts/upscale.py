import torch, glob, os, numpy as np, cv2
from spandrel import ModelLoader
m=ModelLoader().load_from_file("anime6B.pth").model.eval()
os.makedirs("serie-nexo/personagens/x4",exist_ok=True)
for f in sorted(glob.glob("serie-nexo/personagens/raw/*.png")):
    im=cv2.imread(f)[:,:,::-1].astype(np.float32)/255.
    t=torch.from_numpy(im.copy()).permute(2,0,1)[None]
    with torch.no_grad(): o=m(t)[0].clamp(0,1).permute(1,2,0).numpy()
    cv2.imwrite("serie-nexo/personagens/x4/"+os.path.basename(f),(o[:,:,::-1]*255).round().astype(np.uint8)); print("ok",f,flush=True)
