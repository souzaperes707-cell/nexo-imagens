import json,subprocess,re,wave,numpy as np
B='/home/claude/nx/serie-nexo/'
# id, arquivo, inicio, fim (corte), texto legenda
C3=json.load(open(B+'hist03/check.json'));V2=json.load(open(B+'vozes2/check.json'))
SEQ=[("abre",'hist03/p5_t1.wav',1.5,None,"Às 23h47 de uma quinta-feira, o dinheiro simplesmente… sumiu."),
("p0",'hist03/p0_t0.wav',0,None,"Tudo começa com uma mensagem. Daquelas que a gente lê… e ignora."),
("p1",'hist03/p1_t1.wav',0,None,"Seis meses atrás, o Cláudio mandou isso aqui para a esposa."),
("p2",'hist03/p2_t1.wav',0,None,"E a Helena respondeu com um emoji. Uma carinha feliz. Grande estratégia."),
("p3",'hist03/p3_t0.wav',0,None,"Seis meses depois, o marido continua sumido. Cento e oitenta dias. E só agora ela entende que não era drama. Era aviso."),
("p4",'hist03/p4_t1.wav',0,None,"Enquanto isso, Pionópolis segue a vida. Ônibus no horário, padaria abrindo. Normal. Normal até demais."),
("p6",'hist03/p6_t0.wav',0,None,"Tem gente que até hoje grita com o caixa eletrônico."),
("p7",'hist03/p7_t1.wav',0,None,"O caixa, educado como sempre, não respondeu."),
("p8",'hist03/p8_t0.wav',0,None,"E hoje, um ano depois, a Helena entra ao vivo. Será que ela vai falar o que sabe? Em três… dois… um…"),
("h",'vozes2/h_p2_t0.wav',0,None,"Boa noite. Hoje completamos um ano…"),
("p9",'hist03/p9_t0.wav',0,None,"Continua.")]
GAP={"abre":.35,"p0":.35,"p1":.75,"p2":.55,"p3":.7,"p4":.4,"p6":.2,"p7":.55,"p8":.25,"h":.35}
VIN=2.9; t=.12; L=[];parts=[]
for k,f,a0,_,tx in SEQ:
    ck=(C3 if 'hist03' in f else V2)[f.split('/')[1]]; W=[w for w in ck['words'] if w[1]>=a0-.01]
    a=max(a0,W[0][1]-.08); b=W[-1][2]+.3; o=f'a_{k}.wav'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-to',str(b),'-i',B+f,'-af','afade=t=in:d=0.02,areverse,afade=t=in:d=0.07,areverse,loudnorm=I=-17:TP=-2','-ar','44100','-ac','1',o],check=True)
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o],capture_output=True,text=True).stdout)
    cw=tx.split(); ww=[(x[1]-a,x[2]-a) for x in W]
    if k=='abre': ww=[ww[0],(ww[1][0],ww[3][1]),ww[4],ww[5],(ww[6][0],ww[7][1])]+ww[8:]
    if len(ww)==len(cw): P=ww
    else:
        s0,s1=ww[0][0],ww[-1][1]; wt=[len(x)+2 for x in cw];S=sum(wt);q=0;P=[]
        for x in wt: P.append((s0+(s1-s0)*q/S,s0+(s1-s0)*(q+x)/S)); q+=x
        print('estimado',k,len(ww),len(cw))
    if k=='p0': t+=VIN
    parts.append((o,t)); L.append(dict(id=k,t0=t-.12 if k!='abre' else 0,s=t+P[0][0],e=t+P[-1][1],w=[[w,round(t+p[0],3),round(t+p[1],3)] for w,p in zip(cw,P)]))
    t+=d+GAP.get(k,0)
tot=t+2.3
L.insert(1,dict(id='vin',t0=L[1]['t0']-VIN,s=0,e=0,w=[]))
json.dump(dict(L=L,tot=tot,parts=parts),open('tempo.json','w'),ensure_ascii=False)
# boca da Helena
w=wave.open('a_h.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float);h=44100//30
r=[float(np.sqrt((x[i*h:(i+1)*h]**2).mean()+1)) for i in range(len(x)//h)];m=np.percentile(r,92);json.dump([round(v/m,2) for v in r],open('boca.json','w'))
for l in L: print(l['id'],round(l['t0'],2),round(l['e'],2))
print('total',round(tot,2))
