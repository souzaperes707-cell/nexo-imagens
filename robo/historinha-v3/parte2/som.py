import re
s=open('/home/claude/ep/som.py').read()
i=s.index("z=L['abre']");j=s.index("# musica do autor")
s=s[:i]+'''
W=lambda k,p:[w for w in L[k]['w'] if w[0].startswith(p)][0][1]
put(whoosh(.35),0,.5);put(tick(),.35,.5)
z=W('n1','zero')-.08
t0=W('n1','do')
while t0<z:put(tick(),t0,.16);t0+=.09
put(boom(),z,.6)
b=W('n2','boleto?')-.1
for i in range(10):put(boom(.12),b+.1+i*.09,.3)
put(boom(.5),b+1.0,.6)
v=L['vin']['t0'];put(whoosh(.4),v-.3,.5);put(boom(2.),v,.7)
z=[w for w in L['n3']['w'] if w[0]=='No'][0][1]-.05
for i in range(6):put(tick(),z-3+i*.5,.35)
put(boom(1.2),z,.55)
for k in('n4','n6','n9'):put(whoosh(),L[k]['t0']-.2,.28)
put(pop(),W('n4','Vai'),.35);put(boom(1.3),L['n5']['t0'],.55)
put(boom(1.),L['n7']['t0'],.3);put(boom(1.2),L['n8']['t0'],.45)
put(boom(1.),L['n9']['w'][-1][1]-.1,.5);put(whoosh(.3),W('d1','Ou')-.1,.35)
put(boom(1.4),W('n10','para'),.5)
for i in range(8):put(bip(1500+i*90,.06),W('n10','para')+.1+i*.11,.05)
put(whoosh(),L['n11']['t0']-.2,.3);put(boom(1.4),L['n11']['t0'],.4)
'''+s[j:]
s=s.replace("(L['p0']['t0']-.4)","(L['n3']['t0']-.3)").replace("(v+.95)*sr","v*sr").replace("2.4*sr","1.7*sr")
# baixa a musica no silencio do casal
s=s.replace("fo=int(2*sr)","a,b=[int(L[k]['t0']*sr) for k in('p1','n8')];mus[a:b]*=.55\nfo=int(2*sr)")
exec(compile(s,'som','exec'))
