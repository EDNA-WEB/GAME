import bpy
from mathutils import Vector
def lights():
    S=bpy.context.scene
    def area(p,d,sx,sy,e,c):
        a=bpy.data.lights.new('a','AREA');a.shape='RECTANGLE';a.size=sx;a.size_y=sy;a.energy=e*.55;a.color=c;o=bpy.data.objects.new('a',a);S.collection.objects.link(o);o.location=p;o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
    def pt(p,e,c,r=.12):
        a=bpy.data.lights.new('p','POINT');a.energy=e*.55;a.color=c;a.shadow_soft_size=r;o=bpy.data.objects.new('p',a);S.collection.objects.link(o);o.location=p
    sky=(.82,.91,1);warm=(1,.84,.64)
    pt((1.4,-3.9,2.25),42,warm);pt((1.4,-6.4,2.25),42,warm);area((1.4,-10.95,.95),(0,1,-.1),.8,1.6,95,sky)
    area((-2.12,-3.15,1.72),(1,0,-.1),.8,.65,75,sky);pt((-.75,-3.1,2.28),45,(1,.90,.78));pt((-.40,-2.06,1.84),7,(1,.92,.82),.05)
    area((-2.22,-6.3,1.5),(1,0,-.05),1.25,1.15,150,sky)
