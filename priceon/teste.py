import re,json
from playwright.sync_api import sync_playwright
S=lambda t,n=900:re.sub(r'\s+',' ',t)[:n]
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(locale='pt-BR',timezone_id='America/Campo_Grande',viewport={'width':1280,'height':900});pg=c.new_page();pg.set_default_timeout(8000)
    J=[]
    def rs(r):
        if 'api/graphql' in r.url:
            m=re.search('operationName=(\\w+)',r.url)
            try:J.append((m and m[1],r.url,r.text()))
            except Exception as e:J.append((m and m[1],r.url,repr(e)))
    pg.on('response',rs)
    pg.goto('https://www.atacadao.com.br/padaria-e-matinais/paes-e-torradas',wait_until='domcontentloaded',timeout=45000);pg.wait_for_timeout(5000)
    D=pg.locator('[role=dialog]:visible,dialog:visible').last
    def dump(n):
        print('##',n);print('DIALOGO',S(D.inner_text(),1800) if D.count() else '-')
        if D.count():
            for e in D.locator('input,select,button').all()[:14]:print('   ',S(re.sub(r'class="[^"]*"|<svg.*?</svg>','',e.evaluate('e=>e.outerHTML')),260))
    def passo(n,f):
        try:f()
        except Exception as e:print('!!',n,repr(e)[:250])
        pg.wait_for_timeout(3500);dump(n)
    passo('abrir',lambda:pg.locator('button:visible',has_text=re.compile('informar localiza',re.I)).first.click())
    passo('retirada',lambda:D.locator('button',has_text='Retirada na Loja').click())
    def cep():
        i=D.locator('input:visible').first;i.click();i.press_sequentially('79016000',delay=90)
    passo('cep',cep)
    n=len(J)
    def busca():
        b=D.locator('button:visible',has_text=re.compile('buscar|continuar|confirmar|ok|pesquisar',re.I))
        b.first.click() if b.count() else D.locator('input:visible').first.press('Enter')
    passo('buscar',busca)
    passo('loja',lambda:D.get_by_text(re.compile('Coronel Antonino',re.I)).first.click())
    passo('confirma',lambda:D.locator('button:visible',has_text=re.compile('confirmar|continuar|salvar|selecionar|retirar',re.I)).last.click())
    pg.wait_for_timeout(6000);print('TOPO',S(pg.inner_text('body'),650))
    for nm,u,t in J:print('GQL',nm,len(t),S(u,120))
    for nm,u,t in J[::-1]:
        if nm in('ProductsQuery','ProductGalleryQuery'):print(nm,S(t,2600));print(u[:900]);break
    a=pg.query_selector_all('article');print('artigos',len(a))
    for z in a[:4]:print(S(z.inner_text(),300))
    print('links',[x.get_attribute('href') for x in pg.query_selector_all('article a')][:4])
