# "Generic Sedan Car" - Marcio Meireles (MMC Works), CC BY 4.0 -> hra
import bpy,sys,json,numpy as np
from PIL import Image
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath='/tmp/au/open-vehicle-control-system_godot_simulator/simulator/default_packs/default_car/vehicle.glb')
K=.93;T='/tmp/au/tx/'
im=lambda n:np.asarray(Image.open(T+n+'.png').convert('RGB')).astype(float)/255
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
A={'interior':('Image_8','Image_7'),'suspension-pipe-brakes':None,'engine':('Image_10','Image_11'),'car-bottom':None}
# [farba, drsnosť, kov, druh]  druh 1=lak s textúrou
F={'Glass_-_Clear_-_Bumps':([.5,.52,.55],.08,.3),'honeycomb-grill-pattern':([.012]*3,.5,0),'honeycomb-grill-pattern-small':([.012]*3,.5,0),'Metal_-_Black_-_Rough_0.2':([.02]*3,.3,.4),
'Plastic_ext_gloss':([.01]*3,.18,0),'Plastic_ext_matt':([.014]*3,.7,0),'Rubber_-_Black':([.008]*3,.85,0),'Glass_-_Red_-_Rough':([.5,.008,.006],.22,0),'Glass_-_Red':([.36,.006,.005],.06,0),
'suspension-pipe-brakes':([.09,.09,.095],.5,.7),'car-bottom':([.012]*3,.9,0),'Metal-dark':([.08]*3,.45,.8),'Metal_-_Chrome_-_Rough':([.3]*3,.2,1),'Headlight_Metal':([.62,.63,.65],.12,1),'Mirror':([.8]*3,.03,1),
'MetalStainlessSteelBrushedElongated005_2K':([.55,.56,.58],.27,1),'tire-low':([.012,.012,.013],.86,0)}
GL={'Glass_-_Clear':0,'Glass_ext':0,'Glass_ext-tinted':1}
def ge(names,flt=None):
    R=[[],[]]
    for n in names:
        o=bpy.data.objects[n];m=o.data;m.calc_loop_triangles();M=np.array(o.matrix_world)
        nl=len(m.loops);v=np.empty(len(m.vertices)*3);m.vertices.foreach_get('co',v);v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]
        li=np.empty(nl,int);m.loops.foreach_get('vertex_index',li);N=np.empty(nl*3);m.corner_normals.foreach_get('vector',N);N=N.reshape(-1,3)@M[:3,:3].T
        uv=np.empty(nl*2);m.uv_layers[0].data.foreach_get('uv',uv);uv=uv.reshape(-1,2)
        L=np.array([t.loops[:] for t in m.loop_triangles]);mi=np.array([t.material_index for t in m.loop_triangles])
        for i,mt in enumerate(m.materials):
            l=L[mi==i].ravel()
            if not len(l):continue
            q=mt.name.split('.0')[0] if mt.name[-4:-3]=='.' else mt.name
            if q=='engine':continue
            u=uv[l];C=np.zeros((len(l),3));P=np.zeros((len(l),4));P[:,3]=1;g=0
            sm=lambda I:I[np.clip(((1-u[:,1]%1.0001)*I.shape[0]).astype(int),0,I.shape[0]-1),np.clip((u[:,0]%1.0001*I.shape[1]).astype(int),0,I.shape[1]-1)]
            if q=='Car_Paint_-_All_Colors':C[:]=1;P[:,0]=.35;P[:,2]=1
            elif q=='interior':C=lin(sm(im('Image_8')));o_=sm(im('Image_7'));P[:,0]=np.clip(o_[:,1]*.8+.2,0,1) if o_[:,1].mean()<.9 else .75;P[:,3]=.5
            elif q in GL:
                g=1;C[:]=.01;P[:,0]=.03;P[:,3]=.18 if q!='Glass_-_Clear' or 1 else 0
                c=v[li[l]];P[:,2]=np.where(c[:,2]>.83,1,0)   # okná tmavšie, svetlomety číre
            else:C[:],P[:,0],P[:,1]=F[q]
            p=v[li[l]]*K;n_=N[l]
            R[g].append(np.concatenate([np.stack([-p[:,1],p[:,0],p[:,2]],1),np.stack([-n_[:,1],n_[:,0],n_[:,2]],1),np.stack([u[:,0],u[:,1]],1),C,P],1))
    return [np.concatenate(r) if r else None for r in R]
b=ge(['Body','Cockpit_Steer']);w=ge(['Wheel'])
for n,a in (('body',b[0]),('glass',b[1]),('wheel',w[0])):
    print(n,len(a)//3,a[:,:3].min(0).round(3),a[:,:3].max(0).round(3));
    if n=='body':
        # veko kufra ako samostatný diel (druh .9 = lak veka, .1 = svetlá na veku)
        from scipy.sparse import coo_matrix
        from scipy.sparse.csgraph import connected_components as cc
        u,i=np.unique(np.round(a[:,:3]*5000).astype(int),axis=0,return_inverse=True);i=i.ravel().reshape(-1,3);E=np.concatenate([i[:,:2],i[:,1:]])
        c=np.repeat(cc(coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),(len(u),len(u))),False)[1][i[:,0]],3)
        for k in np.unique(c[a[:,0]<-2]):
            q=c==k;v=a[q];x0,y0,z0=v[:,:3].min(0);x1,y1,z1=v[:,:3].max(0)
            if v[0,13]>.9 and x0<-2.3 and z0>.5 and x1<-1.7 and z1>1: a[q,13]=.9;print('veko',q.sum()//3)
            elif v[0,13]<.1 and x0<-2.1 and z0>.77 and max(abs(y0),abs(y1))<.54: a[q,13]=.1
    a[:,:3]*=.968
    if n!='wheel':a[:,0]+=.115;a[:,2]*=1.05
    a.astype('f4').tofile(f'/tmp/au/{n}.f32')
# lak: R=tieň, G=maska farby, B=drsnosť plastu
o=im('Image_4');c=im('Image_5');k=np.clip((c.mean(2)-.12)/.25,0,1)
Image.fromarray((np.stack([o[:,:,0],k,c.mean(2)],2)*255).astype('u1')).save('/home/claude/repo/game/a/au_p.jpg',quality=90)
