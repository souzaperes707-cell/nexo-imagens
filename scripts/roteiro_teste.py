# Teste: roteirista automatico (Groq / Llama 3.3 70B) com as Diretrizes V1
import os, json, urllib.request, urllib.error
D=open("serie-nexo/roteiro/diretrizes-v1.md",encoding="utf-8").read()
T=open("serie-nexo/roteiro/trecho-parte2.txt",encoding="utf-8").read()
U=("Escreva o roteiro do Formato A, Parte 2 do Capitulo 1.\n"
   "A Parte 1 contou: Claudio mandou 'Se eu demorar, nao confia em ninguem.' para Helena, ela respondeu com um emoji; "
   "seis meses depois ele continua sumido; um ano antes o dinheiro sumiu as 23:47 (Confisco 2.0); a Parte 1 terminou com "
   "Helena entrando ao vivo: 'Em tres... dois... um...'.\n"
   "A cena do camarim com a mensagem ja foi usada na Parte 1, nao repita.\n\n"
   "TEXTO OFICIAL DO LIVRO PARA ESTA PARTE:\n<<<\n"+T+"\n>>>\nResponda so com o JSON.")
def call(url,key,model):
    b=json.dumps({"model":model,"temperature":0.7,"max_tokens":4000,
      "messages":[{"role":"system","content":D},{"role":"user","content":U}]}).encode()
    r=urllib.request.Request(url,b,{"Content-Type":"application/json","Accept":"application/json","User-Agent":"nexo-roteiro/1.0","X-GitHub-Api-Version":"2022-11-28","Authorization":"Bearer "+key})
    try: raw=urllib.request.urlopen(r,timeout=180).read().decode()
    except urllib.error.HTTPError as e: raw="HTTP %s %s"%(e.code,e.read().decode()[:800])
    try: return json.loads(raw)["choices"][0]["message"]["content"]
    except Exception: return "RAW "+raw[:1500]
out={}
g=os.environ.get("GROQ_API_KEY","")
if g:
    for m in ["llama-3.3-70b-versatile","openai/gpt-oss-120b"]:
        try: out["groq:"+m]=call("https://api.groq.com/openai/v1/chat/completions",g,m)
        except Exception as e: out["groq:"+m]="ERRO "+str(e)
else: out["groq"]="SEM CHAVE GROQ_API_KEY NO REPO"
t=os.environ.get("GITHUB_TOKEN","")
try:
    cat=json.load(urllib.request.urlopen(urllib.request.Request("https://models.github.ai/catalog/models",headers={"User-Agent":"nexo","Accept":"application/json","Authorization":"Bearer "+t}),timeout=60))
    out["catalogo"]=", ".join(x.get("id","") for x in cat)
except Exception as e: out["catalogo"]="ERRO "+str(e)
for u,m in [("https://models.github.ai/inference/chat/completions","meta/Llama-3.3-70B-Instruct"),("https://models.inference.ai.azure.com/chat/completions","Llama-3.3-70B-Instruct")]:
    try: out["ghmodels:"+u[8:30]+":"+m]=call(u,t,m)
    except Exception as e: out["ghmodels:"+u[8:30]+m]="ERRO "+str(e)
json.dump(out,open("serie-nexo/roteiro/teste-parte2.json","w"),ensure_ascii=False,indent=1)
print(json.dumps({k:v[:200] for k,v in out.items()},ensure_ascii=False,indent=1))
