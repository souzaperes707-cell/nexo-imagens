import subprocess,json,numpy as np,wave
V='/home/claude/sn/serie-nexo/galpao/';C={}
for g in range(3):C.update(json.load(open(V+f'check{g}.json')))
T={'01':('01d_t0','davi'),'02':('02n_t2','nando'),'03':('03v_t2','vargas'),'04':('04n_t1','nando'),'05':('05r_t1','rafaelJ'),'06':('06n_t1','nando'),'07':('07h_t1','helena'),'08':('08m_t2','maira'),'09':('09v_t0','vargas')}
AL={'01':"Tem viatura dois quarteirões atrás.",'02':"Conheço um lugar onde câmera não alcança. Dois minutos.",'03':"Vai.",'04':"Onde estávamos mesmo?",'05':"Estávamos descobrindo que o chip não diz tudo que precisamos saber. E que o sistema sabe que temos o chip.",'06':"Então eles sabem o que temos. Nós não sabemos o que eles têm.",'07':"Tem como descobrir o que eles sabem sobre nós?",'08':"Não diretamente. Mas tem como inferir pela forma como eles estão respondendo.",'09':"Temos tempo. Pouco. Mas temos."}
F={}
for k,(f,q) in T.items():
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V+f+'.wav','-af','highpass=f=70,loudnorm=I=-17:TP=-2','-ar','24000','-ac','1','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768.
    e=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same'));a=np.where(e>.012)[0];i,j=max(0,a[0]-1200),min(len(x),a[-1]+2400);x=x[i:j].copy();x[-1200:]*=np.linspace(1,0,1200)
    w=wave.open(f'voz/{k}.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes((x*32000).astype(np.int16).tobytes());w.close()
    # palavras certas (texto do livro) distribuidas nos tempos ouvidos
    ow=C[f+'.wav']['words'];al=AL[k].split();n=len(al);m=len(ow);t0=[max(0,w[1]-i/24000) for w in ow]+[ow[-1][2]-i/24000];ws=[]
    for z,p in enumerate(al):u=z*m/n;ws.append([p,round(float(np.interp(u,range(m+1),t0)),2),round(float(np.interp((z+1)*m/n,range(m+1),t0)),2)])
    F[k]=dict(dur=round(len(x)/24000,3),quem=q,w=ws);print(k,F[k]['dur'],m,n)
json.dump(F,open('falas.json','w'),ensure_ascii=False,indent=0)
