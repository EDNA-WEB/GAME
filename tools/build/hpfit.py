# zmeria tvár modelu rovnakým detektorom ako fotku a uloží posuny
import bpy,sys,math,os,numpy as np;sys.path.insert(0,'/tmp/mpw')
from mathutils import Vector
src=open('chview.py').read();i=src.index("    sc=bpy.context.scene");exec(src[:i].replace("a=sys.argv[1:]","a=['hp']"))
import json;C=json.load(open('hp.json'));cz=C['eyez']-.035
for n in('hair',):bpy.data.objects[n].hide_render=True
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=24;sc.render.resolution_x=sc.render.resolution_y=900;sc.view_settings.view_transform='Standard'
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1);wd.node_tree.nodes['Background'].inputs[1].default_value=.6
l=bpy.data.lights.new('s','SUN');l.energy=1.6;o=bpy.data.objects.new('s',l);sc.collection.objects.link(o);o.rotation_euler=(1.0,0,0)
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=.30;co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co;co.location=(0,-1.5,cz);co.rotation_euler=(math.pi/2,0,0)
sc.render.filepath='/tmp/hpm.png';bpy.ops.render.render(write_still=True)
import cv2
from lm import fit
im=cv2.cvtColor(cv2.imread('/tmp/hpm.png'),cv2.COLOR_BGR2RGB);p,z,s,_=fit(im,450,450,620,0);print('skore',s)
dg=bpy.context.evaluated_depsgraph_get();X=np.zeros((468,3));hit=np.zeros(468,bool)
for i,q in enumerate(p):
    x=(q[0]-450)/900*.30;zz=cz-(q[1]-450)/900*.30;best=None
    for n in('skin','eyes'):
        ob=bpy.data.objects[n].evaluated_get(dg);ok,loc,_,_=ob.ray_cast(Vector((x,-1.5,zz)),Vector((0,1,0)))
        if ok and (best is None or loc.y<best):best=loc.y
    hit[i]=best is not None and best<.0;X[i]=(x,best if hit[i] else np.nan,zz)
# hĺbka mimo obrysu: z odhadu detektora
g=hit;k=np.polyfit(z[g],X[g,1],1);X[~g,1]=np.polyval(k,z[~g]);print('hit',hit.sum())
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
Q=X.copy();Q[:,0]-=np.median(Q[[1,4,168,152,10],0]);_,mi=linear_sum_assignment(cdist(Q*[-1,1,1],Q));mi=np.where(mi[mi]==np.arange(468),mi,np.arange(468))
F=np.load('/tmp/mpw/foto.npz');Y=np.stack([F['p'][:,0],F['z'],-F['p'][:,1]],-1)
def proc(A,B,w): # A->B
    w=w/w.sum();a=(A*w[:,None]).sum(0);b=(B*w[:,None]).sum(0);U,S,Vt=np.linalg.svd(((A-a)*w[:,None]).T@(B-b));D=np.diag([1,1,np.sign(np.linalg.det(Vt.T@U.T))]);R=Vt.T@D@U.T;s=(S*np.diag(D)).sum()/((A-a)**2*w[:,None]).sum();return s,R,b-s*R@a
w=np.where(np.abs(X[:,0])<.055,1,.3);s_,R,t=proc(Y,X,w);Z=s_*Y@R.T+t
Zs=(Z+Z[mi]*[-1,1,1])/2;print('roll/yaw/pitch',np.degrees([math.atan2(R[2,0],R[0,0]),math.atan2(R[1,0],R[0,0]),math.atan2(R[2,1],R[1,1])]).round(1))
D=Zs-(X+X[mi]*[-1,1,1])/2;print('odchylka mm',(np.abs(D).mean(0)*1000).round(2),(np.abs(D).max(0)*1000).round(1))
np.savez('hpfit_new.npz',X=X,D=D,mi=mi,cam=R,p=F['p'],hit=hit);v=im.copy()
for q in p:cv2.circle(v,(int(q[0]),int(q[1])),1,(0,255,80),-1)
ph=cv2.cvtColor(cv2.imread('/mnt/user-data/uploads/629f1f0b-image.jpg'),cv2.COLOR_BGR2RGB)
e=F['p'][263]-F['p'][33];a=math.degrees(math.atan2(e[1],e[0]));m=F['p'].mean(0);sc_=np.linalg.norm(p[10]-p[152])/np.linalg.norm(F['p'][10]-F['p'][152]);A=cv2.getRotationMatrix2D(tuple(map(float,m)),a,sc_);A[:,2]+=p.mean(0)-m;ph=cv2.warpAffine(ph,A,(900,900))
cv2.imwrite('/tmp/hpm.jpg',cv2.cvtColor(np.hstack([im,v,ph])[80:820],cv2.COLOR_RGB2BGR))
