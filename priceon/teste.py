import re,json
from playwright.sync_api import sync_playwright
def ld(pg):
    o=[]
    for s in pg.query_selector_all('script[type="application/ld+json"]'):
        t=s.inner_text()
        if '"Product"' in t or 'offers' in t:o.append(t[:900])
    return o
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(locale='pt-BR',timezone_id='America/Campo_Grande',viewport={'width':1280,'height':900});pg=c.new_page()
    for u in ['https://www.atacadao.com.br/padaria-e-matinais','https://www.atacadao.com.br/limpeza','https://mercado.carrefour.com.br/busca/pao%20frances','https://mercado.carrefour.com.br/produto/pao-frances-carrefour-aprox-65g-4714130']:
        try:
            r=pg.goto(u,wait_until='domcontentloaded',timeout=45000);pg.wait_for_timeout(8000)
            t=pg.inner_text('body')
            print('##',r.status,pg.url,pg.title());print(re.sub(r'\s+',' ',t)[:1800]);print('LD',ld(pg))
            L=[a.get_attribute('href') for a in pg.query_selector_all('a[href$="/p"],a[href*="/produto/"]')]
            print('links',len(L),L[:8]);print('precos',re.findall(r'R\$\s*[\d.,]+',t)[:12])
            print('cookies',[(k['name'],k['value'][:80]) for k in c.cookies()][:25])
        except Exception as e:print('!!',u,repr(e)[:300])
