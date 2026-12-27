# ďalšie autá: SUV (MMC Works, CC BY 4.0), hatchback a kombi (vinish.dev, CC BY 4.0)
import bpy,sys,json,re,numpy as np
A='/tmp/au/'
CFG={'suv':(A+'suv.glb',1.0),'hat':(A+'adokce_cartan/web/models/hot-hatchback.glb',.95),'kom':(A+'olaheavy-dev_kerbscope/frontend/src/assets/vehicles/3d/estate.glb',.94)}
DROP=r'^(Spring|Damper|Cast|Pad|Chassis|Belt|Speaker|Pedal|Bolt|Plate|Screens|mechanics-chassis|Frit)'
INT=r'^(Seat|Trim$|Carpet|Headliner|Plastic|interior|Belt|Steel)'
META={}
for T,(F,K) in CFG.items():
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=F)
    I={}
    def im(m,sock):
        for l in m.node_tree.links:
            if l.from_node.type=='TEX_IMAGE' and l.to_socket.name==sock:
                i=l.from_node.image
                if i.name not in I:
                    p=np.array(i.pixels[:]).reshape(i.size[1],i.size[0],-1)[:,:,:3];I[i.name]=np.where(p<=.04045,p/12.92,((p+.055)/1.055)**2.4) if sock=='Base Color' else p
                return I[i.name]
    B,G,W,PL=[],[],[],[];wh={}
    P0=[]
    for o in bpy.data.objects:
        if o.type!='MESH':continue
        m=o.data;m.calc_loop_triangles();M=np.array(o.matrix_world);nl=len(m.loops)
        v=np.empty(len(m.vertices)*3);m.vertices.foreach_get('co',v);v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]
        li=np.empty(nl,int);m.loops.foreach_get('vertex_index',li);N=np.empty(nl*3);m.corner_normals.foreach_get('vector',N);N=N.reshape(-1,3)@np.linalg.inv(M[:3,:3]);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
        uv=np.zeros((nl,2))
        if m.uv_layers:
            u=np.empty(nl*2);m.uv_layers[0].data.foreach_get('uv',u);uv=u.reshape(-1,2)
        L=np.array([t.loops[:] for t in m.loop_triangles]);mi=np.array([t.material_index for t in m.loop_triangles])
        iw=re.match(r'(Wheel_|tire-low-|wheel-|brake-disc-)([fr][lr])',o.name,re.I)
        for i,mt in enumerate(m.materials):
            l=L[mi==i].ravel()
            if not len(l):continue
            n=re.sub(r'\.\d+$','',mt.name);p=v[li[l]]
            if n.startswith('Plate') and n!='Plate_Back':PL.append(p)
            if re.match(DROP,n):continue
            b=mt.node_tree.nodes['Principled BSDF'];C=np.tile(np.array(b.inputs['Base Color'].default_value[:3]),(len(l),1));Q=np.zeros((len(l),4));Q[:,0]=b.inputs['Roughness'].default_value;Q[:,1]=b.inputs['Metallic'].default_value;Q[:,3]=1
            t=im(mt,'Base Color')
            if t is not None:
                u=uv[l]
                if T=='suv':C=t[np.clip((u[:,1]%1.0001*t.shape[0]).astype(int),0,t.shape[0]-1),np.clip((u[:,0]%1.0001*t.shape[1]).astype(int),0,t.shape[1]-1)]
                else:C[:]=t.mean((0,1))
            g=0
            if n.startswith('Paint_'):C[:]=1;Q[:,0]=.35;Q[:,1]=0;Q[:,2]=.65
            elif n=='body':
                lum=C.reshape(-1,3,3).mean((1,2)).repeat(3);k=lum>.25;C=np.repeat(np.where(k[:,None],1,.008),3,1);Q[:,0]=np.where(k,.35,.12);Q[:,1]=0;Q[:,2]=np.where(k,.65,0)
            elif n=='wheels-brakes':
                Q[:,1]=np.clip(C.mean(1)*2,0,1);Q[:,0]=.32;C=np.maximum(C,.02)
            elif re.match(INT,n):Q[:,0]=np.maximum(Q[:,0],.6);Q[:,1]=0;Q[:,3]=.45;C=np.minimum(C,.25)
            elif n in('Glass','Windscreen','Side_Glass','Glass_ext-tinted','glass-windshield'):g=1;Q[:,2]=1
            elif n in('Lens','glass-headlight-cover'):g=1;Q[:,2]=0
            elif n=='Lens_Smoke':g=1;Q[:,2]=.35
            elif n=='mirror':C[:]=.7;Q[:,0]=.05;Q[:,1]=1
            elif n.startswith('Glass_-_Red'):C[:]=[.45,.008,.006];Q[:,0]=.12;Q[:,1]=0
            elif n in('Headlight_Metal','headligth-lines'):C[:]=.6;Q[:,0]=.12;Q[:,1]=1
            elif n=='black-plastic-glossy' or n.startswith('Car_paint'):C[:]=.008;Q[:,0]=.16;Q[:,1]=0
            elif n in('Lamp_RedDark','LED_Red','Lamp_Red'):C[:]=[.5,.012,.01];Q[:,0]=.15;Q[:,1]=0
            elif n=='LED':C[:]=.85
            elif n=='tire-low':C[:]=.012;Q[:,0]=.86
            a=np.concatenate([p,N[l],uv[l]*0,C,Q],1)
            if iw:wh.setdefault(iw[2].lower(),[]).append(a)
            else:(G if g else B).append(a)
    B,G=np.concatenate(B),np.concatenate(G);wh={k:np.concatenate(x) for k,x in wh.items()}
    cen={k:(x[:,:3].min(0)+x[:,:3].max(0))/2 for k,x in wh.items()}
    f=(cen['fl']+cen['fr'])/2;r=(cen['rl']+cen['rr'])/2;d=f-r;d[2]=0;d/=np.linalg.norm(d);s=np.array([-d[1],d[0],0]) # vpred, vľavo
    R=np.stack([d,s,[0,0,1]]);
    def tr(a,o):
        a=a.copy();a[:,:3]=(a[:,:3]-o)@R.T*K;a[:,3:6]=a[:,3:6]@R.T;return a
    allp=B[:,:3]@R.T;o=np.zeros(3);o=R.T@np.array([(allp[:,0].min()+allp[:,0].max())/2,(allp[:,1].min()+allp[:,1].max())/2,min(x[:,2].min() for x in wh.values())])
    B,G=tr(B,o),tr(G,o);C={k:R@(c-o)*K for k,c in cen.items()};print(T,{k:v.round(3).tolist() for k,v in C.items()})
    left='fl' if C['fl'][1]>0 else 'fr'
    w=tr(wh[left],cen[left])
    # osadenie ŠPZ
    x=B[:,0];pl=[]
    for sg,z in((1,.40),(-1,.0)):
        q=[(p-o)@R.T*K for p in PL];q=[p[p[:,0]*sg>1] for p in q];q=[p for p in q if len(p)]
        if q:q=np.concatenate(q);c=(q.min(0)+q.max(0))/2;pl.append([float(q[:,0].max() if sg>0 else q[:,0].min())+sg*.006,float(c[2]),sg,0])
        else:pl.append([float(x.max() if sg>0 else x.min())+sg*.012,.42 if sg>0 else .80,sg,0])
    rd=B[(B[:,8]>.2)&(B[:,9]<.02)&(B[:,0]<-1.5)&(B[:,1]>.2)][:,:3];hl=G[(G[:,13]<.2)&(G[:,0]>1.3)&(G[:,1]>.2)&(G[:,2]>.4)][:,:3]
    def mid(q,sg):c=(q.min(0)+q.max(0))/2;return [round(float(q[:,0].max() if sg>0 else q[:,0].min()),3),round(float(c[1]),3),round(float(c[2]),3)]
    W_=(C['fl']+C['rl'])/2
    META[T]=dict(f=round(float(C['fl'][0]),3),r=round(float(C['rl'][0]),3),y=round(abs(float(C['fl'][1])),3),z=round(float(C['fl'][2]),3),lf=mid(hl,1),lr=mid(rd,-1),pl=pl)
    for n,a in(('body',B),('glass',G),('wheel',w)):print(' ',n,len(a)//3,a[:,:3].min(0).round(2),a[:,:3].max(0).round(2));a.astype('f4').tofile(f'/tmp/au/{T}_{n}.f32')
    print(META[T])
json.dump(META,open('/tmp/au/meta.json','w'))
