# Fiscal da imagem: 2 quadros por segundo do video inteiro. Sai com erro se achar defeito.
import sys,json,time,os,threading,http.server,functools
from playwright.sync_api import sync_playwright
A=os.path.dirname(os.path.abspath(__file__))
H=type('H',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None,'extensions_map':{**http.server.SimpleHTTPRequestHandler.extensions_map,'.mjs':'text/javascript','.js':'text/javascript'}})
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=A));threading.Thread(target=sv.serve_forever,daemon=True).start()
D=json.load(open('tempo.json'))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox']);g=b.new_page();g.goto(f'http://127.0.0.1:{sv.server_port}/index.html')
    for _ in range(300):
        if g.evaluate('window.ERR'):sys.exit(g.evaluate('window.ERR'))
        if g.evaluate('window.PRONTO'):break
        time.sleep(.2)
    r=[];t=.2
    while t<D['fim']:r+=g.evaluate(f'fiscal({t:.2f})');t+=.5
u={}
for t,q,e in r:u.setdefault((q,e),[]).append(round(t,1))
s=[f'{q}: {e} em {v[:12]} s' for (q,e),v in u.items()];json.dump(s,open('avisos_imagem.json','w'),ensure_ascii=False)
print('FISCAL',len(s),'defeito(s)');[print(' -',x) for x in s];sys.exit(1 if s else 0)
