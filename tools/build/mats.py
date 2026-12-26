import bpy
def img(n,cs='sRGB'):
    i=bpy.data.images.load('/home/claude/g/'+n,check_existing=True);i.colorspace_settings.name=cs;return i
def tex(mn,c,n=None,rough=.5,alpha=False,ns=1,sheen=0):
    m=bpy.data.materials[mn];t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough
    x=t.nodes.new('ShaderNodeTexImage');x.image=img(c);t.links.new(x.outputs[0],b.inputs['Base Color'])
    if alpha:t.links.new(x.outputs[1],b.inputs['Alpha'])
    if n:
        y=t.nodes.new('ShaderNodeTexImage');y.image=img(n,'Non-Color');k=t.nodes.new('ShaderNodeNormalMap');k.inputs[0].default_value=ns;t.links.new(y.outputs[0],k.inputs[1]);t.links.new(k.outputs[0],b.inputs['Normal'])
def go():
    for o in bpy.data.objects:
        if o.type=='MESH' and 'old' in o.data.uv_layers:o.data.uv_layers.active=o.data.uv_layers['UVMap'];o.data.uv_layers['UVMap'].active_render=True
    tex('skin','t_skin.jpg','t_skin_n.jpg',.52);tex('shirt','t_shirt.jpg','t_shirt_n.jpg',.92);tex('trim','t_shirt.jpg','t_shirt_n.jpg',.92);tex('pants','t_pants.jpg','t_pants_n.jpg',.92)
    p=bpy.data.materials['trim'].copy();p.name='trimp';bpy.data.objects['pants'].data.materials[1]=p
    for n in p.node_tree.nodes:
        if n.type=='TEX_IMAGE':n.image=img('t_pants.jpg') if n.image.name.startswith('t_shirt.') else img('t_pants_n.jpg','Non-Color')
    tex('hair','t_hair.png',None,.45,True);tex('eyes','t_eye.png',None,.05,True)
    tex('lashes','t_lash.png',None,.6,True)
