import sys;sys.path.insert(0,'/tmp/bs')
from lib import X
F=-2.52;x=X(1280,900)
C="([a,b,f])=>{const p=new THREE.Vector3(a[0],a[2],-a[1]),t=new THREE.Vector3(b[0],b[2],-b[1]);cam.position.copy(p);cam.fov=f;cam.lookAt(t);cam.updateProjectionMatrix();cam.updateMatrixWorld(true);draw();draw()}"
x.adm('c6a');x.pg.add_style_tag(content='body>*:not(canvas):not(#c){opacity:0!important}')
x.qt(13)
for i,(a,b,f) in enumerate([((3.55,-17.0,F+1.75),(3.25,-14.7,F+1.0),58),((3.95,-16.55,F+1.5),(3.0,-14.8,F+1.05),60),((3.25,-15.9,F+1.25),(4.12,-15.8,F+1.16),40),((3.45,-16.35,F+1.3),(4.12,-15.8,F+1.15),38),((3.3,-15.5,F+1.2),(2.68,-15.8,F+1.05),40)]):
  x.E(C,[a,b,f]);x.pg.wait_for_timeout(200);x.pg.screenshot(path=f'/tmp/ed/fo{i}.jpg',type='jpeg',quality=95)
