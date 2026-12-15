# Teste: roteirista automatico (Groq / Llama 3.3 70B) com as Diretrizes V1
import os, json, urllib.request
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
    r=urllib.request.Request(url,b,{"Content-Type":"application/json","Authorization":"Bearer "+key})
    return json.load(urllib.request.urlopen(r,timeout=180))["choices"][0]["message"]["content"]
out={}
g=os.environ.get("GROQ_API_KEY","")
if g:
    for m in ["llama-3.3-70b-versatile","openai/gpt-oss-120b"]:
        try: out["groq:"+m]=call("https://api.groq.com/openai/v1/chat/completions",g,m)
        except Exception as e: out["groq:"+m]="ERRO "+str(e)
else: out["groq"]="SEM CHAVE GROQ_API_KEY NO REPO"
t=os.environ.get("GITHUB_TOKEN","")
for m in ["meta/Llama-3.3-70B-Instruct"]:
    try: out["ghmodels:"+m]=call("https://models.github.ai/inference/chat/completions",t,m)
    except Exception as e: out["ghmodels:"+m]="ERRO "+str(e)
json.dump(out,open("serie-nexo/roteiro/teste-parte2.json","w"),ensure_ascii=False,indent=1)
print(json.dumps({k:v[:200] for k,v in out.items()},ensure_ascii=False,indent=1))
