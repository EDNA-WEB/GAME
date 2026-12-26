import bpy,numpy as np,cv2
bpy.ops.wm.open_mainfile(filepath='liv.blend');me=bpy.data.objects['liv'].data;l=me.uv_layers['LM'].data;mi=[i for i,m in enumerate(me.materials) if m.name.startswith('lampshade')]
for N in(4096,2048):
    M=np.zeros((N,N),np.uint8)
    for p in me.polygons:
        if p.material_index in mi:cv2.fillPoly(M,[np.round(np.array([[l[i].uv[0]*N,(1-l[i].uv[1])*N] for i in p.loop_indices])-.5).astype(np.int32)],255)
    cv2.imwrite(f'lvmask{N}.png',cv2.dilate(M,np.ones((3,3),np.uint8)));print(N,M.mean())
