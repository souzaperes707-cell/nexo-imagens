"""PriceOn: le os precos do Atacadao (loja Coronel Antonino, Campo Grande) uma vez por dia.
Usa so paginas de categoria, que o robots.txt do site libera. Nao usa a busca, nao faz login."""
import re,json,os,sys,datetime
from zoneinfo import ZoneInfo
from playwright.sync_api import sync_playwright
AQ=os.path.dirname(os.path.abspath(__file__));ARQ=os.path.join(AQ,'atacadao.json')
HOJE=datetime.datetime.now(ZoneInfo('America/Campo_Grande')).date().isoformat()
CAT=[('padaria-e-matinais/paes-e-torradas','Padaria'),('padaria-e-matinais/panetones-e-chocotones','Padaria'),('padaria-e-matinais/bolos-e-tortas','Padaria'),
('padaria-e-matinais/leites','Frios'),('mercearia/cafes-chas-e-achocolatados','Cesta'),('bebidas/cervejas','Bebidas'),('limpeza/limpeza-de-roupas','Limpeza'),('limpeza/limpeza-de-cozinha','Limpeza')]
EXTRA=[(re.compile(r'farin|ferment|mistura'),'Padaria'),(re.compile(r'arroz|feij|gr[ao]os|massa|macarr|ole|azeite|acucar|sal|biscoito|enlatad|conserva|molho'),'Cesta'),
(re.compile(r'carne|aves|bovin|suin|frango|linguic|embutid'),'Açougue'),(re.compile(r'peix|pescad|frutos-do-mar'),'Peixaria'),(re.compile(r'hortifruti|frutas|legumes|verdura'),'FLV'),
(re.compile(r'frios|queijo|margarin|manteiga|laticin|iogurt'),'Frios'),(re.compile(r'refrigerante|suco|agua'),'Bebidas'),(re.compile(r'papel|sabonete|creme-dental|higiene-bucal'),'Higiene')]
def lista(a):
    o={}
    for z in a:
        L=[x.strip() for x in z.inner_text().split('\n') if x.strip()]
        pr=[float(m.replace('.','').replace(',','.')) for m in re.findall(r'R\$\s*([\d.]*\d,\d\d)',' '.join(L))]
        n=next((x for x in L if len(x)>8 and 'R$' not in x and not re.match(r'^-?\d+%|A partir|Adicionar|Oferta',x)),None)
        if not n or not pr:continue
        c=re.search(r'A partir de (\d+)',' '.join(L))
        o[n]=[pr[0],f"R$ {pr[-1]:.2f} a partir de {c[1]}".replace('.',',') if c and len(pr)>1 else '']
    return o
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(locale='pt-BR',timezone_id='America/Campo_Grande',viewport={'width':1280,'height':900});pg=c.new_page();pg.set_default_timeout(15000)
    arv=[]
    pg.on('response',lambda r:arv.append(r.text()) if 'categoryTreeQuery' in r.url else None)
    U='https://www.atacadao.com.br/'
    pg.goto(U+CAT[0][0],wait_until='domcontentloaded',timeout=60000);pg.wait_for_timeout(6000)
    D=pg.locator('[role=dialog]:visible,dialog:visible').last
    pg.locator('button:visible',has_text=re.compile('informar localiza',re.I)).first.click();pg.wait_for_timeout(2500)
    D.locator('button',has_text='Retirada na Loja').click();pg.wait_for_timeout(2500)
    i=D.locator('input:visible').first;i.click();i.press_sequentially('79016000',delay=90);pg.wait_for_timeout(4000)
    D.get_by_text(re.compile('Coronel Antonino',re.I)).first.click();pg.wait_for_timeout(2500)
    D.locator('button:visible',has_text='Confirmar').click();pg.wait_for_timeout(7000)
    if 'Campo Grande - Coronel Antonino' not in pg.inner_text('body'):sys.exit('loja de Campo Grande nao confirmada: nada gravado')
    base=pg.url.split('/padaria')[0]+'/'
    slugs=sorted({m for t in arv for m in re.findall(r'"(?:slug|url|href|Url)"\s*:\s*"(?:https?://[^/"]+)?/?([a-z0-9-]+/[a-z0-9-]+)/?"',t)})
    print('arvore',len(arv),len(slugs),slugs[:200])
    if arv and not slugs:print(arv[0][:1500])
    ja={x for x,_ in CAT}
    for s in slugs:
        if s in ja:continue
        for r,st in EXTRA:
            if r.search(s.split('/')[1]) and re.match(r'mercearia|bebidas|carnes|acougue|horti|frios|congelad|higiene|pescad|refriger',s):CAT.append((s,st));ja.add(s);break
    novo={}
    for s,st in CAT[:30]:
        n0=len(novo)
        for k in range(6):
            try:
                pg.goto(f'{base}{s}'+(f'?page={k}' if k else ''),wait_until='domcontentloaded',timeout=45000)
                try:pg.wait_for_selector('article a[href$="/p"]',timeout=12000)
                except Exception:break
                pg.wait_for_timeout(2500)
                for _ in range(4):pg.mouse.wheel(0,1200);pg.wait_for_timeout(350)
                if 'Coronel Antonino' not in pg.inner_text('body'):print('perdeu a loja em',s);break
                l=lista(pg.query_selector_all('article'));f=[x for x in l if x not in novo]
                for x in f:novo[x]=l[x]+[st]
                if not f:break
            except Exception as e:print('!!',s,k,repr(e)[:120]);break
        print(s,st,'pagina',k,'novos',len(novo)-n0)
if len(novo)<40:sys.exit(f'so {len(novo)} produtos: nada gravado')
J=json.load(open(ARQ)) if os.path.exists(ARQ) else {'dias':[],'p':{}}
if HOJE not in J['dias']:J['dias']=(J['dias']+[HOJE])[-90:]
for n,(pr,cd,st) in novo.items():
    x=J['p'].setdefault(n,{'s':st,'h':[]});x['c']=cd;x['u']=HOJE
    if x['h'] and x['h'][-1][0]==HOJE:x['h'].pop()
    if not x['h'] or x['h'][-1][1]!=pr:x['h'].append([HOJE,pr])
json.dump(J,open(ARQ,'w'),ensure_ascii=False,separators=(',',':'))
print('TOTAL',len(novo),'produtos em',HOJE)
