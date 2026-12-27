import sys,base64,threading,http.server,functools,time,subprocess
from playwright.sync_api import sync_playwright
H=type('H',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None,'extensions_map':{**http.server.SimpleHTTPRequestHandler.extensions_map,'.mjs':'text/javascript','.js':'text/javascript'}})
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=__import__('os').path.dirname(__import__('os').path.abspath(__file__))));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox']);g=b.new_page();g.on('console',lambda m:print(m.text[:500]) if m.type=='error' else None);g.goto(f'http://127.0.0.1:{sv.server_port}/index.html')
    for _ in range(300):
        if g.evaluate('window.ERR'):sys.exit(g.evaluate('window.ERR'))
        if g.evaluate('window.PRONTO'):break
        time.sleep(.2)
    q=lambda i:base64.b64decode(g.evaluate(f'frame({i})').split(',')[1])
    if sys.argv[1]=='s':
        fs=[];t=time.time()
        for s in sys.argv[2:]:open(f's_{s}.jpg','wb').write(q(round(float(s)*30)));fs+=['-i',f's_{s}.jpg']
        print((time.time()-t)/len(sys.argv[2:]),'s/quadro');n=len(sys.argv)-2
        subprocess.run(['ffmpeg','-v','error','-y']+fs+['-filter_complex',''.join(f'[{i}]scale=380:-1[a{i}];' for i in range(n))+''.join(f'[a{i}]' for i in range(n))+f'hstack={n}','folha.jpg'])
    else:
        a,z,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-threads','1',o],stdin=subprocess.PIPE)
        for i in range(a,z):f.stdin.write(q(i))
        f.stdin.close();sys.exit(f.wait())
