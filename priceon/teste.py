import re
from playwright.sync_api import sync_playwright
S=lambda t,n=900:re.sub(r'\s+',' ',t)[:n]
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(locale='pt-BR',timezone_id='America/Campo_Grande',viewport={'width':1280,'height':900});pg=c.new_page()
    pg.on('response',lambda r:print('  xhr',r.status,r.request.method,r.url[:230]) if r.request.resource_type in('xhr','fetch') and 'atacadao' in r.url else None)
    pg.goto('https://www.atacadao.com.br/padaria-e-matinais/paes-e-torradas',wait_until='domcontentloaded',timeout=45000);pg.wait_for_timeout(6000)
    def dump(n):
        print('##',n,pg.url)
        for d in pg.query_selector_all('[role=dialog],dialog,[data-fs-modal],[aria-modal=true]'):
            print('DIALOGO',S(d.inner_text(),1500))
            for e in d.query_selector_all('input,button,select,label'):print('   ',S(e.evaluate('e=>e.outerHTML'),260))
        pg.screenshot(path=f'priceon/t_{n}.png')
    try:
        for t in ['Aceitar todos','Aceitar essenciais']:pass
        x=pg.locator('button:visible',has_text=re.compile('informar localiza',re.I)).first;x.click(timeout=8000);pg.wait_for_timeout(2500);dump('1')
        i=pg.locator('[role=dialog] input:visible,dialog input:visible,[aria-modal=true] input:visible').first
        i.click();i.press_sequentially('79016000',delay=80);pg.wait_for_timeout(1500);i.press('Enter');pg.wait_for_timeout(6000);dump('2')
        for t in ['Retirar na loja','Retirada','Retirar']:
            l=pg.get_by_text(re.compile(t,re.I)).locator('visible=true')
            print(t,l.count())
            if l.count():
                l.first.click(timeout=5000);pg.wait_for_timeout(4000);dump('3');break
    except Exception as e:print('!!',repr(e)[:600]);dump('erro')
    pg.wait_for_timeout(3000);print('TOPO',S(pg.inner_text('body'),700))
    a=pg.query_selector_all('article');print('artigos',len(a));pg.screenshot(path='priceon/t_fim.png')
    for z in a[:3]:print(S(z.inner_text(),300));print(S(z.evaluate('e=>e.outerHTML'),1500))
