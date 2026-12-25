"""PriceOn: junta a base (Procon, encartes) com os precos do robo e gera priceon/index.html."""
import json,re,os,unicodedata
A=os.path.dirname(os.path.abspath(__file__));L=lambda f:os.path.join(A,f)
D=json.load(open(L('base.json')));J=json.load(open(L('atacadao.json')))
nz=lambda s:re.sub(r'[^a-z0-9 ]',' ',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
SIN={'3':'tres','cla':'tres'}
def tam(s):
    m=re.findall(r'(\d+(?:[.,]\d+)?)\s*(kg|g|ml|litros?|l|un(?:idades)?)\b',s,re.I)
    if not m:return None
    q,u=m[-1];q=float(q.replace(',','.'));u=u.lower()
    if u[0]=='l' :return('v',q*1000)
    if u=='ml':return('v',q)
    if u=='kg':return('m',q*1000)
    if u=='g':return('m',q)
    return('u',q)
NEUTRO=set('tradicional pacote pct uht lavagem perfeita tetra pak embalagem garrafa frasco lata bandeja sache caixa long neck tipo com de do da e para sabor cerveja ln lt torrado moido em um 1 unidade premium lager pilsen puro malte perfeita diluicao leve forma pao'.split())
def tk(s):return [('tres' if w=='3' else w) for w in nz(re.sub(r'\d+(?:[.,]\d+)?\s*(kg|g|ml|litros?|l|un(?:idades)?)\b','',s,flags=re.I)).split()]
raw={n:(set(tk(n)),tam(n)) for n in J['p']}
D['p']=[p for p in D['p']]
usado=set();S={}
def poe(i,n):
    x=J['p'][n];p=D['p'][i];p['v']=[v for v in p['v'] if not(v[0]=='Atacadão' and v[1]=='H')]
    p['v'].append(['Atacadão','H'+x['u'],x['h'][-1][1]]+([x['c']] if x.get('c') else []));S[i]=x['h'];usado.add(n)
par=[]
for i,p in enumerate(D['p']):
    t=tam(p['u']);alvo=set(tk(p['n']+' '+p['m']))
    if not t or not p['m']:continue
    c=[n for n,(w,z) in raw.items() if n not in usado and z==t and set(tk(p['m']))<=w and not((alvo^w)-NEUTRO)]
    if len(c)==1:poe(i,c[0]);par.append((p['n']+' '+p['m']+' '+p['u'],c[0]))
for n,x in J['p'].items():
    if n in usado:continue
    m=re.search(r'\s*(\d+(?:[.,]\d+)?)\s*(kg|g|ml|litros?|l)\s*$',n,re.I);u='un'
    nome=n
    if m:
        u=m[1].replace('.',',')+' '+{'litro':'L','litros':'L','l':'L'}.get(m[2].lower(),m[2].lower());nome=n[:m.start()]
    D['p'].append({'n':nome.strip(' -,'),'m':'','u':u,'s':x['s'],'v':[]});poe(len(D['p'])-1,n)
D['s']=S;D['dias']=J['dias']
h=open(L('modelo.html')).read();open(L('index.html'),'w').write(h.replace('/*DADOS*/',json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')))
print(len(D['p']),'produtos,',len(J['p']),'do robo,',len(par),'casados com a base')
for x in par:print('  =',*x,sep=' | ')
