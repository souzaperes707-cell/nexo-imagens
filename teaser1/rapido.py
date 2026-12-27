# primitivas sem bpy.ops (montagem muito mais rapida)
def _o(v,f,m,l,r,liso):
    d=bpy.data.meshes.new('m');d.from_pydata(v,[],f);o=bpy.data.objects.new('m',d);o.location=l;o.rotation_euler=r;S.collection.objects.link(o);return fim(o,m,liso)
def cx(l,d,m,bv=.01,r=(0,0,0)):
    a,b,c=(q/2 for q in d);v=[(x,y,z) for x in(-a,a) for y in(-b,b) for z in(-c,c)];o=_o(v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,l,r,bool(bv))
    if bv:q=o.modifiers.new('b','BEVEL');q.width=bv;q.segments=4 if bv>.02 else 2
    return o
def cil(l,r,h,m,rot=(0,0,0),bv=.01,v=96):
    P=[(r*math.cos(2*math.pi*i/v),r*math.sin(2*math.pi*i/v)) for i in range(v)];o=_o([(x,y,-h/2) for x,y in P]+[(x,y,h/2) for x,y in P],[tuple(range(v-1,-1,-1)),tuple(range(v,2*v))]+[(i,(i+1)%v,(i+1)%v+v,i+v) for i in range(v)],m,l,rot,True)
    for p in list(o.data.polygons)[:2]:p.use_smooth=False
    if bv:q=o.modifiers.new('b','BEVEL');q.width=bv;q.segments=3;q.limit_method='ANGLE'
    return o
def toro(l,a,b,m,rot=(0,0,0),esc=None,N=96,M=18):
    v=[((a+b*math.cos(q))*math.cos(p),(a+b*math.cos(q))*math.sin(p),b*math.sin(q)) for p in [2*math.pi*i/N for i in range(N)] for q in [2*math.pi*j/M for j in range(M)]];o=_o(v,[(i*M+j,(i+1)%N*M+j,(i+1)%N*M+(j+1)%M,i*M+(j+1)%M) for i in range(N) for j in range(M)],m,l,rot,True)
    if esc:o.scale=esc
    return o
def esf(l,r,m,N=24,M=14):
    v=[(r*math.sin(math.pi*j/M)*math.cos(2*math.pi*i/N),r*math.sin(math.pi*j/M)*math.sin(2*math.pi*i/N),r*math.cos(math.pi*j/M)) for j in range(1,M) for i in range(N)]+[(0,0,r),(0,0,-r)];K=(M-1)*N;f=[(j*N+i,(j+1)*N+i,(j+1)*N+(i+1)%N,j*N+(i+1)%N) for j in range(M-2) for i in range(N)]+[(K,i,(i+1)%N) for i in range(N)]+[(K+1,(M-2)*N+(i+1)%N,(M-2)*N+i) for i in range(N)];return _o(v,f,m,l,(0,0,0),True)
def plano(l,rot,a,b,m):
    d=bpy.data.meshes.new('p');d.from_pydata([(-a/2,-b/2,0),(a/2,-b/2,0),(a/2,b/2,0),(-a/2,b/2,0)],[],[(0,1,2,3)]);u=d.uv_layers.new()
    for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))):u.data[i].uv=q
    o=bpy.data.objects.new('p',d);o.location=l;o.rotation_euler=rot;S.collection.objects.link(o);return fim(o,m,False)
