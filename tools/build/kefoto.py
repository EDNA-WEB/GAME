import sys;sys.path.insert(0,'/tmp/bs')
from lib import X
x=X(900,1200)
x.adm('black');x.E("()=>{G.clk=700;G.st='walk';G.mz='room';TR.x=.3;TR.y=-.9;TR.z=0}");x.qt(1.5)
x.pg.add_style_tag(content='body>*:not(canvas):not(#c){opacity:0!important}')
print(x.E("()=>{const n=C1.N.kel;return [n.T.x,n.T.y,n.T.yaw,n.act,n.C.g.visible]}"))
x.E("()=>{const n=C1.N.kel;kelBed(n,false);const g=new THREE.Group();g.rotation.copy(W.rotation);g.quaternion.copy(W.quaternion);g.position.copy(W.position);g.scale.copy(W.scale);scene.add(g);g.add(n.C.g);window.KG=g}")
for i,(cl,tt,yaw,dist,h,tz,f) in enumerate([('kk_laugh',2.2,.1,2.05,1.0,1.02,40),('kk_idle',1,.3,1.7,.55,1.05,42),('kk_sph',2.,-.2,1.5,1.2,1.15,36),('kk_walk',.3,.5,2.6,.6,.8,40)]):
  x.E("""([cl,tt,yaw,dist,h,tz,f])=>{const n=C1.N.kel;pose1(n.C,cl,tt,0,0,0,0,n.v);n.C.g.visible=true;n.C.g.updateMatrixWorld(true);W.visible=false;out.visible=glow.visible=false;const b=scene.background;b.setRGB=()=>b;b.r=0;b.g=1;b.b=0;
   const a=yaw,p=new THREE.Vector3(Math.sin(a)*dist,h,Math.cos(a)*dist),t=new THREE.Vector3(0,tz,0);cam.position.copy(p);cam.fov=f;cam.lookAt(t);cam.updateProjectionMatrix();cam.updateMatrixWorld(true);KG.visible=true;if(!window.TMX){window.TMX=1;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=.34;KG.traverse(o=>{for(const m of [o.material].flat())if(m)m.needsUpdate=true})}R.render(scene,cam);return 1}""",[cl,tt,yaw,dist,h,tz,f])
  open(f'/tmp/ed/kf{i}.png','wb').write(__import__('base64').b64decode(x.E("()=>{R.render(scene,cam);return R.domElement.toDataURL('image/png').split(',')[1]}")))
