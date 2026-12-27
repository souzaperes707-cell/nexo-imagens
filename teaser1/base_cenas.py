"""Abertura T1: um objeto por personagem, 3D de cinema. python3 cenas.py NOME saida.png largura amostras"""
import bpy,math,random,sys,mathutils
V=mathutils.Vector;R=math.radians;NOME,OUT,W,AM=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);B='/home/claude/abertura_t1/'
random.seed(7);bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def mat(c,met=0,ro=.5,em=None,es=0,coat=0,tr=0,ior=1.45,bump=None,rr=None,tex=None):
    m=bpy.data.materials.new('m');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];I=b.inputs;I['Base Color'].default_value=(*c,1);I['Metallic'].default_value=met;I['Roughness'].default_value=ro;I['Coat Weight'].default_value=coat;I['Transmission Weight'].default_value=tr;I['IOR'].default_value=ior
    if em:I['Emission Color'].default_value=(*em,1);I['Emission Strength'].default_value=es
    if bump or rr:
        n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=(bump or (20,0))[0];n.inputs['Detail'].default_value=9;co=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');t.links.new(co.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],n.inputs[0])
        if bump and len(bump)>2:mp.inputs['Scale'].default_value=bump[2]
        if bump:u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump[1];u.inputs['Distance'].default_value=.02;t.links.new(n.outputs[0],u.inputs['Height']);t.links.new(u.outputs[0],I['Normal'])
        if rr:r=t.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.35;r.inputs[2].default_value=.65;r.inputs[3].default_value,r.inputs[4].default_value=rr;t.links.new(n.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],I['Roughness'])
    if tex:
        i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(B+tex[0]);i.extension='CLIP';t.links.new(i.outputs[0],I['Emission Color']);I['Emission Strength'].default_value=tex[1]
    return m
def madeira(a,b,ro=(.25,.5)):
    m=mat(a,0,.4,coat=.35,bump=(9,.12,(1,9,9)),rr=ro);t=m.node_tree;n=[x for x in t.nodes if x.type=='TEX_NOISE'][0];c=t.nodes.new('ShaderNodeValToRGB');c.color_ramp.elements[0].position=.38;c.color_ramp.elements[1].position=.66;c.color_ramp.elements[0].color=(*a,1);c.color_ramp.elements[1].color=(*b,1);t.links.new(n.outputs[0],c.inputs[0]);t.links.new(c.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']);return m
def fim(o,m,liso=True):
    o.data.materials.append(m)
    if liso:
        for p in o.data.polygons:p.use_smooth=True
    return o
def cx(l,d,m,bv=.01,r=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l,rotation=r);o=bpy.context.object;o.scale=d;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bv:q=o.modifiers.new('b','BEVEL');q.width=bv;q.segments=4
    return fim(o,m,bool(bv))
def cil(l,r,h,m,rot=(0,0,0),bv=.01,v=96):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=l,rotation=rot,vertices=v);o=bpy.context.object
    if bv:q=o.modifiers.new('b','BEVEL');q.width=bv;q.segments=3;q.limit_method='ANGLE'
    return fim(o,m)
def toro(l,a,b,m,rot=(0,0,0),esc=None):
    bpy.ops.mesh.primitive_torus_add(location=l,rotation=rot,major_radius=a,minor_radius=b,major_segments=96,minor_segments=20);o=bpy.context.object
    if esc:o.scale=esc
    return fim(o,m)
def torno(P,m,l=(0,0,0),rot=(0,0,0),n=96):
    v=[];f=[]
    for r,z in P:v+=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for i in range(n)]
    for k in range(len(P)-1):f+=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for i in range(n)]
    d=bpy.data.meshes.new('t');d.from_pydata(v,[],f);d.update();o=bpy.data.objects.new('t',d);o.location=l;o.rotation_euler=rot;S.collection.objects.link(o);q=o.modifiers.new('n','NORMAL_EDIT') if 0 else None
    import bmesh;bm=bmesh.new();bm.from_mesh(d);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(d);bm.free();return fim(o,m)
def tubo(P,w,m,suave=True):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=w;c.bevel_resolution=4;s=c.splines.new('NURBS' if suave else 'POLY');s.points.add(len(P)-1);s.use_endpoint_u=True
    for i,p in enumerate(P):s.points[i].co=(*p,1)
    o=bpy.data.objects.new('t',c);S.collection.objects.link(o);c.materials.append(m);return o
def plano(l,rot,a,b,m):
    bpy.ops.mesh.primitive_plane_add(size=1,location=l,rotation=rot);o=bpy.context.object;o.scale=(a,b,1);return fim(o,m,False)
def texto(s,l,rot,t,m,e=.004):
    c=bpy.data.curves.new('x','FONT');c.body=s;c.size=t;c.extrude=e;c.bevel_depth=e*.4;c.align_x='CENTER';c.align_y='CENTER';c.font=bpy.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf');o=bpy.data.objects.new('x',c);o.location=l;o.rotation_euler=rot;S.collection.objects.link(o);c.materials.append(m);return o
def luz(l,al,s,p,c,sp=None):
    d=bpy.data.lights.new('a','SPOT' if sp else 'AREA');d.energy=p;d.color=c
    if sp:d.spot_size=R(sp);d.spot_blend=.6;d.shadow_soft_size=s
    else:d.size=s
    o=bpy.data.objects.new('a',d);o.location=l;o.rotation_euler=(V(al)-V(l)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
def cam(l,al,mm,foco=None,f=2,rol=0):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;o.location=l;o.rotation_euler=(V(al)-V(l)).to_track_quat('-Z','Y').to_euler();o.rotation_euler.rotate_axis('Z',R(rol));c.lens=mm;c.dof.use_dof=True;c.dof.focus_distance=(V(foco or al)-V(l)).length;c.dof.aperture_fstop=f
AZ=(.3,.5,1);QU=(1,.68,.38);VM=(1,.1,.06)
ACO=lambda:mat((.62,.63,.66),1,.3,bump=(180,.05),rr=(.2,.33));PRETO=lambda:mat((.01,.011,.014),0,.35,bump=(90,.05))
def gotas(n,x,y,z=0):
    m=mat((1,1,1),0,.02,tr=1,ior=1.33)
    for _ in range(n):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=20,ring_count=12,location=(random.uniform(*x),random.uniform(*y),z));o=bpy.context.object;r=random.choice([.015,.02,.03,.05]);o.scale=(r*random.uniform(.9,1.4),r,r*.55);o.visible_shadow=False;fim(o,m)
def mundo(c):w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(*c,1)
mundo((.004,.007,.016))
def celular():
    cx((0,0,-.1),(12,12,.2),madeira((.05,.02,.01),(.16,.07,.03)),0);cx((0,0,.05),(.78,1.6,.09),PRETO(),.045);plano((0,0,.0965),(0,0,0),.72,1.48,mat((0,0,0),0,.15,coat=1,tex=('t_cel.png',2.2)))
    for (x,y,r) in ((.75,-.55,.3),(.62,.35,.5),(-.72,.15,1.1)):cil((x,y,.03),.13,.03,mat((.8,.55,.25),1,.25,bump=(40,.15)));toro((x,y,.045),.115,.008,mat((.85,.6,.3),1,.2))
    gotas(26,(-1.2,1.2),(-1.4,1.4));luz((-2,2.2,2.6),(0,0,0),1.5,60,AZ);luz((2.2,-1,1.4),(0,0,0),.6,14,QU);cam((.5,-1.75,1.35),(0,.12,.08),45,(0,.05,.1),1.6,-9)
def tv():
    cx((0,0,-.1),(9,5,.2),madeira((.05,.022,.012),(.15,.07,.035)),0);plano((0,1.6,2),(R(90),0,0),10,6,mat((.05,.07,.09),0,.8,bump=(5,.2)))
    P=PRETO();cx((0,.35,1.0),(2.7,1.0,1.95),mat((.05,.045,.045),0,.4,bump=(70,.08)),.12);cx((-.22,-.16,1.02),(2.05,.1,1.62),P,.1)
    m=mat((0,0,0),0,.08,coat=1,tex=('t_tv.png',2.6));plano((-.22,-.222,1.02),(R(90),0,0),1.86,1.42,m)
    for z in(1.45,1.12):cil((1.07,-.17,z),.12,.12,ACO(),(R(90),0,0),.02);cx((1.07,-.24,z+.05),(.02,.02,.09),P,.004)
    for i in range(9):cx((1.07,-.155,.35+i*.055),(.3,.02,.022),P,.004)
    for s in(-1,1):tubo([(0,.4,1.95),(s*.45,.45,2.6),(s*.95,.5,3.3)],.012,ACO(),False)
    X=mat((.75,.72,.66),0,.2,coat=.8);torno([(.0,.0),(.2,0),(.24,.05),(.27,.42),(.25,.42),(.22,.08),(0,.06)],X,(.75,-1.0,0));toro((1.03,-1.0,.22),.12,.03,X,(R(90),0,0))
    luz((-3,-2.5,3),(0,0,.8),1.4,60,AZ);luz((3,-1.4,2.6),(.8,-.6,.3),.5,50,QU);cam((1.25,-3.6,1.15),(0.02,-.1,1.12),38,(-.2,-.2,1.05),1.4,-3)
def cafe():
    cx((0,0,-.1),(9,9,.2),madeira((.05,.02,.01),(.2,.09,.04)),0);X=mat((.78,.75,.68),0,.18,coat=.9);torno([(0,0),(.7,0),(1.02,.1),(1.04,.13),(.72,.05),(0,.05)],X);torno([(0,.06),(.36,.06),(.44,.12),(.6,.62),(.605,.64),(.57,.64),(.42,.16),(0,.12)],X);toro((.72,0,.36),.2,.045,X,(R(90),0,0),(1,1,1))
    # cafe com o rosto do Rafael no reflexo e ondas
    m=mat((.012,.005,.002),0,.03,coat=1,tex=('t_raf.png',.5));N=72;M=30;v=[(0,0,0)];f=[]
    for k in range(1,M+1):
        r=.545*k/M;v+=[(r*math.cos(2*math.pi*i/N),r*math.sin(2*math.pi*i/N),.0035*math.sin(r*62)*(r>.12)) for i in range(N)]
    f+=[(0,1+i,1+(i+1)%N) for i in range(N)];f+=[(1+(k-1)*N+i,1+k*N+i,1+k*N+(i+1)%N,1+(k-1)*N+(i+1)%N) for k in range(1,M) for i in range(N)]
    d=bpy.data.meshes.new('c');d.from_pydata(v,[],f);u=d.uv_layers.new()
    for l in d.loops:p=d.vertices[l.vertex_index].co;u.data[l.index].uv=(.5+p.x/1.02,.56+p.y/1.24)
    o=bpy.data.objects.new('c',d);o.location=(0,0,.56);S.collection.objects.link(o);fim(o,m)
    tubo([(-1.35,-.55,.03),(-.9,-.75,.035),(-.35,-.95,.04)],.022,ACO());bpy.ops.mesh.primitive_uv_sphere_add(radius=.13,location=(-.25,-.98,.05));o=bpy.context.object;o.scale=(1.35,.85,.22);fim(o,ACO());gotas(14,(-1.3,1.2),(-1.5,1.4))
    luz((-2.4,1.6,2.2),(0,0,.4),1,70,AZ);luz((2,2.2,1.5),(0,0,.4),.5,45,QU);cam((.35,-1.35,2.65),(0,-.03,.5),45,(0,0,.56),2.4,7)
def oculos():
    P=mat((.012,.012,.014),0,.25,coat=.7);cx((0,0,-.1),(9,9,.2),mat((.015,.017,.022),0,.45,bump=(120,.1)),0)
    for i in range(9):
        for j in range(5):cx((-1.6+i*.4,.75+j*.4,.09),(.35,.35,.16),mat((.02,.022,.03),0,.45,em=VM if (i,j) in((3,0),(6,1)) else (.05,.35,.5),es=1.6 if (i,j) in((3,0),(6,1)) else .05),.05)
    for s in(-1,1):
        l=(s*.62,0,.42);n=64;pt=[]
        for i in range(n+1):a=2*math.pi*i/n;c,q=math.cos(a),math.sin(a);e=.72;pt.append((l[0]+.5*math.copysign(abs(c)**e,c),0,l[2]+.38*math.copysign(abs(q)**e,q)))
        tubo(pt,.042,P,False);v=[(x,-.0,z) for x,_,z in pt[:-1]];d=bpy.data.meshes.new('l');d.from_pydata(v,[],[tuple(range(n))]);u=d.uv_layers.new()
        for k in d.loops:p=d.vertices[k.vertex_index].co;u.data[k.index].uv=((p.x-l[0])/1.0*s*.98+.5,(p.z-l[2])/.8+.5)
        o=bpy.data.objects.new('l',d);S.collection.objects.link(o);fim(o,mat((.01,.012,.02),0,.05,coat=1,tex=('t_cod.png',.9)),False);tubo([(s*1.12,0,.55),(s*1.17,.35,.56),(s*1.17,1.3,.5),(s*1.13,1.75,.25)],.035,P)
    tubo([(-.14,0,.5),(0,-.02,.57),(.14,0,.5)],.04,P)
    luz((-3,1.5,2.6),(0,0,.3),1.2,60,AZ);luz((2.5,-1.5,1.2),(0,0,.3),.6,18,VM);luz((0,3.4,2.2),(0,.6,.1),1.5,130,(.3,.75,1));cam((-.55,-3.3,1.25),(-.02,.1,.42),36,(-.3,0,.42),1.4,5)
def megafone():
    cx((0,0,-.1),(14,14,.2),mat((.03,.03,.035),0,.5,bump=(14,.7),rr=(.12,.6)),0);BR=mat((.75,.72,.66),0,.32,coat=.4,bump=(40,.05));VR=mat((.55,.03,.02),0,.3,coat=.5);rot=(R(90),0,R(-28));g=bpy.data.objects.new('g',None);S.collection.objects.link(g)
    L=[torno([(.16,-.1),(.19,.3),(.3,.75),(.52,1.15),(.86,1.42),(.88,1.44),(.84,1.44),(.5,1.18),(.27,.76),(.15,.3)],BR),toro((0,0,1.44),.87,.035,VR),torno([(0,-.55),(.2,-.55),(.24,-.5),(.24,-.12),(.17,-.08),(0,-.08)],VR),torno([(0,.55),(.05,.56),(.13,.8),(.14,1.0),(0,1.02)],PRETO()),tubo([(0,-.23,-.35),(0,-.6,-.32),(0,-.85,-.25)],.09,PRETO(),False)]
    for o in L:o.parent=g
    g.location=(.05,.75,.92);g.rotation_euler=(R(90),0,R(-20))
    # panfletos no chao molhado
    for _ in range(22):plano((random.uniform(-2.6,2.6),random.uniform(-1.6,3.5),.006+_*.0006),(0,0,random.random()*6),.5,.7,mat((.5,.47,.42),0,.7,bump=(8,.3)))
    gotas(60,(-2,2),(-1.8,2));luz((-3,2,3),(0,.5,.8),1.2,150,AZ);luz((3.2,3,2.4),(0,.5,.8),.8,170,(1,.35,.15));luz((.5,-3,2.5),(0,0,.8),.8,18,QU);cam((1.5,-3.9,.95),(.12,.5,.86),36,(.15,-.5,.9),1.6,-5)
def chave():
    cx((0,0,-.1),(12,12,.2),mat((.13,.14,.15),.9,.4,bump=(22,.35,(1,7,1)),rr=(.2,.6)),0);A=ACO();LT=mat((.8,.52,.2),1,.28,bump=(160,.04))
    # chave de carro
    cx((-.15,-.35,.06),(.42,.6,.12),PRETO(),.055,(0,0,R(24)));q=(0,0,R(24));d=V((-math.sin(R(24)),math.cos(R(24)),0));p=V((-.15,-.35,.06))+d*.68;cx(p,(.13,.86,.045),A,.012,q)
    e=V((math.cos(R(24)),math.sin(R(24)),0))
    for i in range(7):cx(V((-.15,-.35,.06))+d*(.42+i*.1)+e*.062,(.05,.05,.05),A,.006,(0,0,R(24+45)))
    toro((.06,-.86,.1),.2,.016,A,(R(14),R(10),0));P0=V((.2,-1.0,.05));cil((.42,-1.12,.045),.2,.03,LT,(R(4),0,0));texto('N',(.42,-1.12,.066),(R(4),0,R(12)),.22,mat((.25,.13,.04),1,.4))
    # chave de boca e porcas
    cx((.95,.55,.05),(.2,2.1,.07),A,.03,(0,0,R(-16)));c=(1.25,1.6,.05);t=toro(c,.24,.075,A,esc=(1,1,.6))
    for x,y in((.62,-.35),(-.85,.45),(-.95,-.75),(.35,.6),(-.6,1.15)):
        cil((x,y,.05),.13,.1,A,(0,0,random.random()),.014,6);cil((x,y,.102),.07,.004,PRETO(),bv=0)
    o=mat((.004,.003,.002),0,.04,coat=1)
    for x,y,r in((-.78,-.05,.2),):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,0));k=bpy.context.object;k.scale=(1.3,.85,.03);fim(k,o)
    luz((-2.2,2,2),(0,0,0),.8,75,QU);luz((2.6,.5,1.6),(0,0,0),.7,40,AZ);luz((0,3.4,1.2),(0,.4,0),.7,26,(1,.45,.15));cam((.5,-2.5,2.0),(.14,-.05,.0),38,(-.1,-.3,.1),1.7,8)
def plaqueta():
    A=ACO();plano((0,1.2,0),(R(90),0,0),9,9,mat((.012,.013,.016),0,.85,bump=(160,.5)))
    def tag(x,y,z,r):
        n=48;pt=[]
        for i in range(n):a=2*math.pi*i/n;pt.append((max(-.27,min(.27,1.9*.27*math.cos(a)))*1.0,math.sin(a)*.27+(.27 if math.sin(a)>0 else -.27)))
        P=[(.3*math.cos(a),.3+.0+.3*math.sin(a)) for a in [math.pi*i/24 for i in range(25)]]+[(-.3*math.cos(a),-.3-.3*math.sin(a)) for a in [math.pi*i/24 for i in range(25)]]
        v=[(a,-.02,b) for a,b in P]+[(a,.02,b) for a,b in P];k=len(P);f=[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)];d=bpy.data.meshes.new('t');d.from_pydata(v,[],f);o=bpy.data.objects.new('t',d);S.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=r;b=o.modifiers.new('b','BEVEL');b.width=.012;b.segments=3;fim(o,A,False);return o
    b=tag(.14,.12,-.05,(R(5),R(-14),R(-16)));a=tag(0,0,0,(R(-4),R(7),R(10)))
    F=mat((.012,.012,.014),.5,.5)
    for i,s in enumerate(('VARGAS','23:47')):o=texto(s,(0,-.026,.12-i*.22),(R(90),0,0),.135 if i==0 else .12,F,.003);o.parent=a
    pts=[]
    for s in(-1,1):
        for i in range(34):t=i/33;x=s*(.03+.95*t**1.25);z=.52+2.1*t;bpy.ops.mesh.primitive_uv_sphere_add(radius=.034,segments=16,ring_count=10,location=(x,.02,z));fim(bpy.context.object,A)
    toro((0,0,.5),.07,.012,A,(0,R(90),0));gotas_=0
    luz((-2.3,-1.4,1.6),(0,0,0),.5,55,AZ);luz((2.4,-.7,.6),(0,0,0),.35,45,VM);luz((.3,-2.5,2.6),(0,0,.1),.9,14,(1,.9,.8));cam((.28,-2.35,.05),(0,0,.17),50,(0,-.03,.05),1.5,-6)
def bar():
    cx((0,0,-.1),(9,3.4,.2),madeira((.06,.02,.008),(.26,.1,.035),(.12,.32)),.03)
    # prateleira e garrafas
    plano((0,3.2,1.5),(R(90),0,0),10,7,mat((.10,.035,.02),0,.8,bump=(3,.5)));PR=madeira((.05,.02,.01),(.14,.06,.03));G=[mat(c,0,.05,tr=.92) for c in((.05,.3,.08),(.45,.16,.02),(.75,.45,.1),(.6,.7,.7),(.35,.03,.02))];RT=[mat(c,0,.6) for c in((.7,.62,.45),(.5,.08,.05),(.08,.12,.25))]
    for z in(.35,1.6,2.85):
        cx((0,2.6,z),(8,.6,.06),PR,.01)
        for i in range(17):
            x=-3.2+i*.4+random.uniform(-.05,.05);h=random.uniform(.85,1.05);r=.12;torno([(0,0),(r,0),(r,h*.55),(r*.8,h*.66),(r*.32,h*.78),(r*.3,h),(0,h)],random.choice(G),(x,2.55,z+.03),n=40);torno([(r*1.01,h*.15),(r*1.01,h*.43)],random.choice(RT),(x,2.55,z+.03),n=40)
    for x in(-2,-.2,1.8):bpy.ops.mesh.primitive_uv_sphere_add(radius=.09,location=(x,1.9,2.75));fim(bpy.context.object,mat((1,.6,.25),0,.4,(1,.55,.2),45));luz((x,1.9,2.7),(x,2.6,.8),.15,35,QU)
    # copo facetado com cerveja
    V1=mat((1,1,1),0,.01,tr=1,ior=1.45);c=(-.35,-.15,0);torno([(0,0),(.27,0),(.29,.03),(.36,.9),(.335,.9),(.265,.1),(0,.09)],V1,c,n=12);torno([(0,.1),(.262,.105),(.318,.66),(0,.66)],mat((.95,.5,.08),0,.02,(1,.3,.02),.05,tr=.93,ior=1.33),c,n=48);torno([(0,.655),(.318,.655),(.33,.8),(.2,.83),(0,.82)],mat((.95,.88,.74),0,.8,bump=(60,.7)),c,n=48)
    # chip de memoria
    q=(0,0,R(-22));cx((.42,-.72,.03),(.34,.46,.045),PRETO(),.014,q);O=mat((1,.62,.2),1,.2,bump=(40,.08))
    for i in range(6):
        e=V((-.12+i*.048,.13,0));e.rotate(mathutils.Euler(q));cx(V((.42,-.72,.055))+e,(.034,.13,.006),O,.002,q)
    e=V((0,-.1,0));e.rotate(mathutils.Euler(q));cx(V((.42,-.72,.054))+e,(.26,.18,.004),mat((.4,.02,.01),0,.3,VM,1.2),.001,q)
    plano((-.35,-.05,2.2),(0,0,0),.01,.01,V1);gotas(46,(-1.1,1.2),(-1.3,.3));toro((.75,.05,.004),.3,.008,mat((1,1,1),0,.02,tr=1,ior=1.33),esc=(1,1,.5))
    luz((-2.4,-1.8,2.4),(0,-.3,0),.9,45,AZ);luz((1.6,.4,2.3),(.2,-.4,0),.35,60,QU);cam((.55,-2.55,.92),(.03,.2,.42),36,(.3,-.55,.12),1.3,3)
def cadeiras():
    cx((0,0,-.1),(40,40,.2),mat((.02,.02,.024),0,.4,bump=(3,.12),rr=(.15,.5)),0);MD=madeira((.05,.02,.01),(.17,.07,.03));cil((0,0,.74),2.15,.08,MD,bv=.02);cil((0,0,.36),.35,.7,MD)
    CR=mat((.028,.016,.012),0,.4,coat=.3);VZ=mat((.5,.02,.015),0,.4,coat=.4)
    for i in range(13):
        a=2*math.pi*i/13-math.pi/2;f=3.0 if i else 3.35;g=bpy.data.objects.new('g',None);S.collection.objects.link(g);m=CR if i else VZ
        for o in [cx((0,0,.46),(.5,.5,.07),m,.03),cx((0,.24,.98),(.5,.05,.42),m,.025)]+[cx((s*.21,t*.21,.23 if t<0 else .5),(.05,.05,.46 if t<0 else 1.0),m,.01) for s in(-1,1) for t in(-1,1)]:o.parent=g
        g.location=(f*math.cos(a),f*math.sin(a),0);g.rotation_euler=(0,0,a-math.pi/2+(R(14) if i==0 else 0))
    cx((0,-1.35,.795),(.17,.23,.02),mat((.01,.01,.012),0,.3,VM,5),.004)
    luz((0,0,5.2),(0,0,0),.25,2600,(1,.85,.65),62);luz((0,-7,5),(0,-1,.4),2.5,750,(.45,.6,1));luz((0,-3.35,5),(0,-3.35,0),.12,1100,(1,.3,.2),24);luz((-7,6,4),(0,0,.5),2,160,AZ);cam((0,-10,7.4),(0,-.2,.1),36,(0,-3.2,.6),1.4)
def titulo():
    cx((0,0,-.1),(30,30,.2),mat((.012,.013,.017),0,.22,bump=(4,.10),rr=(.06,.3)),0)
    A=mat((.72,.73,.76),1,.24,bump=(120,.05),rr=(.16,.3));c=bpy.data.curves.new('x','FONT');c.body='NEXO';c.size=1.55;c.space_character=1.06;c.extrude=.13;c.bevel_depth=.014;c.bevel_resolution=3;c.align_x='CENTER';c.font=bpy.data.fonts.load('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf');o=bpy.data.objects.new('x',c);o.location=(0,0,.02);o.rotation_euler=(R(90),0,0);S.collection.objects.link(o);c.materials.append(A)
    L=mat((1,.1,.05),0,.4,(1,.06,.03),16);tubo([(-6,1.2,.03),(-2.1,.5,.03),(-1.55,-.32,.03),(-.75,-.32,.03),(-.4,-.55,.03),(.35,-.55,.03),(.7,-.3,.03),(1.5,-.3,.03),(2.1,.6,.03),(6,2.2,.03)],.013,L,False)
    luz((-3,-2.4,3.2),(0,0,.7),1,120,AZ);luz((2.6,-2.8,1.2),(0,0,.6),.8,36,(1,.75,.55));luz((0,3,2.6),(0,0,.8),2,45,(.35,.5,1));luz((0,1.2,.3),(0,-.1,.8),.5,40,VM);cam((.0,-7.4,1.25),(0,0,.75),54,(0,-.1,.8),2)
globals()[NOME]()
S.render.engine='CYCLES';S.cycles.samples=AM;S.cycles.use_denoising=True;S.cycles.max_bounces=8;S.cycles.transmission_bounces=6;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False;S.cycles.sample_clamp_indirect=6;S.render.resolution_x,S.render.resolution_y=W,W*16//9;S.view_settings.view_transform='AgX';S.view_settings.exposure=.5;S.render.filepath=OUT;bpy.ops.render.render(write_still=True)
