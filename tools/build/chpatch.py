s=open('char_v5.py').read()
def R(a,b,n=1):
    global s
    assert a in s,a[:80];s=s.replace(a,b,n)
R("WHO in('b1','b2','b3','f1','dad')","WHO in('b1','b2','b3','f1','dad','g1','g2','k1','drv')")
R("elif BU=='dad':","""elif BU in('g1','g2'):
    A_=.10 if BU=='g1' else .22;eth='caucasian' if BU=='g1' else 'asian';W_='averagemuscle-averageweight'
    V=V+(1-A_)*(tgt(M+eth+'-female-child')+tgt(M+'universal-female-child-'+W_))+A_*(tgt(M+eth+'-female-young')+tgt(M+'universal-female-young-'+W_))
elif BU=='k1':V=V+.85*(tgt(M+'african-male-child')+tgt(M+'universal-male-child-averagemuscle-averageweight'))+.15*(tgt(M+'african-male-young')+tgt(M+'universal-male-young-averagemuscle-averageweight'))
elif BU=='drv':V=V+.8*(tgt(M+'caucasian-male-old')+tgt(M+'universal-male-old-averagemuscle-maxweight'))+.2*(tgt(M+'caucasian-male-young')+tgt(M+'universal-male-young-averagemuscle-maxweight'))+.5*tgt('head/head-round')
elif BU=='dad':""")
R("'f1':.35,'dad':.42}","'f1':.35,'dad':.42,'k1':.22,'drv':.30}")
R("NH=1900 if BU","BUN=MOM or WHO=='g2';NH=(2600 if BUN or WHO=='g1' else 2300) if BU")
R("    if MOM: # vlasy stiahnuté","""    if WHO=='g1': # dlhé rovné vlasy s cestičkou
        px=.010;sg=1 if r0.x>px else -1;p=r0-n*.002;pts=[p.copy()];lay=.002+.012*rnd.random();Lz=neckz-.045+rnd.gauss(0,.018)+.03*rnd.random()
        fr_=r0.y<hcen.y-.045;j=rnd.gauss(0,.006)
        for k in range(16):
            if p.z<Lz:break
            rd=(p-hcen).normalized();hz=max(0,min(1,(p.z-eyez)/.07))
            d=Vector((sg*(.95*hz+.02),(.42 if fr_ else .20)*hz+.03,-.35-.9*(1-hz)));d=d-rd*min(0,d.dot(rd))*1.0;d=(d.normalized()+Vector((rnd.gauss(0,.03),rnd.gauss(0,.03),0))).normalized();p=p+d*.018
            if p.z>eyez-.045:
                q,nn,_,ds=bv.find_nearest(p);rad=(q-hcen).normalized()
                dd_=(p-q).dot(rad);p=q+rad*max(lay+.003,min(dd_,lay+.007))
            hx=.066+lay*.8;ang=math.atan2(p.x-hcen.x,p.y-hcen.y);rr=math.hypot(p.x-hcen.x,p.y-hcen.y-.012);mn_=(headw*1.02+lay)*min(1,max(0,(eyez+.02-p.z)/.03))
            if rr<mn_:f_=mn_/max(rr,1e-4);p.x=hcen.x+(p.x-hcen.x)*f_;p.y=hcen.y+.012+(p.y-hcen.y-.012)*f_
            mx_=headw*1.05+.004+lay*1.5;rr=math.hypot(p.x-hcen.x,p.y-hcen.y-.012)
            if rr>mx_:f_=mx_/rr;p.x=hcen.x+(p.x-hcen.x)*f_;p.y=hcen.y+.012+(p.y-hcen.y-.012)*f_
            if p.z<eyez+.03 and p.y<hcen.y-.030 and abs(p.x)<headw*.98:p.x=sg*(headw*.98+lay*.6);p.y=max(p.y,hcen.y-.052)
            pts.append(p.copy())
        if len(pts)>4:ribbon(pts,.0115*(.7+.6*rnd.random()),Vector((hcen.x,hcen.y,min(p.z+.05,hcen.z))) if 0 else hcen)
        continue
    if BUN: # vlasy stiahnuté""")
R("if MOM: # pár voľných","if BUN: # pár voľných")
R("""if MOM:
    for _ in range(420):""","""if WHO=='g2': # vrkoč
    for _ in range(520):
        a=rnd.random()*6.283;r=.017*math.sqrt(rnd.random());p=bun+Vector((math.cos(a)*r,-.006,math.sin(a)*r));pts=[p.copy()];w_=rnd.uniform(.8,1.1);L=.19*rnd.uniform(.75,1.05)
        for k in range(8):
            t=(k+1)/8;sp=math.sin(math.pi*min(1,t*1.1))*.016*(1-t*.5);pts.append(bun+Vector((math.cos(a)*(r+sp)*w_,.030*math.sin(min(1,t*2.2)*math.pi/2)+math.sin(a)*(r+sp)*.8,-L*t**1.15+.012*math.sin(math.pi*t))))
        ribbon(pts,.010,bun+Vector((0,.01,-.08)))
if MOM:
    for _ in range(420):""")
# topánky aj pre chlapca (samostatný objekt 'shoes')
R("if BU: # tenisky: obal okolo chodidla","if 1: # tenisky: obal okolo chodidla")
R("    bpy.data.objects.remove(_sk);bm=bmesh.new();side=[]","    if BU:bpy.data.objects.remove(_sk)\n    NS_='socks' if BU else 'shoes'\n    if not BU:_ps=P+_vn*.0125\n    bm=bmesh.new();side=[]")
R("me_=bpy.data.meshes.new('socks');bm.to_mesh(me_);bm.free();_sk=bpy.data.objects.new('socks',me_)","me_=bpy.data.meshes.new(NS_);bm.to_mesh(me_);bm.free();_sk=bpy.data.objects.new(NS_,me_)")
open('char.py','w').write(s)
t=open('tex_v5.py').read()
def R(a,b,n=1):
    global t
    assert a in t,a[:80];t=t.replace(a,b,n)
R("WHO in('b1','b2','b3','f1','dad')","WHO in('b1','b2','b3','f1','dad','g1','g2','k1','drv')")
R("cheek=G(.043,fr+.025,ez-.036,.026)*.62+","cheek=G(.043,fr+.025,ez-.036,.026)*(.62 if not (MOM or BU) else .36)*.72+")
R("col=np.ones((N,N,3),np.float32)*np.array([228,184,160],np.float32)","SKT={'k1':(126,84,62),'g2':(226,186,152),'g1':(236,198,178),'drv':(214,166,142),'dad':(222,178,154)}.get(WHO,(230,189,167));col=np.ones((N,N,3),np.float32)*np.array(SKT,np.float32)")
R("red=np.array([-6,-42,-36],np.float32)","red=np.array([-6,-42,-36],np.float32)*(.5 if WHO=='k1' else 1)")
R("lc=np.array([176,74,76] if MOM else [206,130,120],np.float32)","lc=np.array([176,74,76] if MOM else [120,66,60] if WHO=='k1' else [208,122,118] if WHO[0]=='g' else [206,130,120],np.float32)")
R("hairc=np.array([74,48,31],np.float32)","hairc=np.array({'k1':(26,18,14),'g2':(24,18,16),'g1':(150,112,66),'drv':(130,126,120)}.get(WHO,(74,48,31)),np.float32)")
R("f=noise3(p,430,9,1);col-=0 if MOM","f=noise3(p,430,9,1);col-=0 if (MOM or WHO in('k1','g2','drv','dad'))")
R("save('t_skin.jpg',col,91)","""if WHO in('dad','drv'): # strnisko
    st=ss(-.030,-.052,zz-ez)*ss(neckz_-.03,neckz_+.01,zz)*(y<fr+.075)*(1-lips)*np.clip(1-G(.043,fr+.025,ez-.036,.030)*1.2,0,1);g_=.55+.9*(noise3(p,700,21,1)-.3)
    col=col*(1-(st*g_*.30)[...,None])+np.array([92,84,82] if WHO=='dad' else [170,166,160])*(st*g_*.30)[...,None]
# jemné škvrnky a cievky, aby pleť nebola voskovo hladká
v3=noise3(p,150,31,2);v4=noise3(p,1100,32,1);col*=(1+.07*(v3-.5)+.10*(v4-.5))[...,None]
save('t_skin.jpg',col,91)""")
R("face=(zz>ez-.13)","neckz_=C['neckz'];face=(zz>ez-.13)")
R("h=noise3(p,900,11,2)*.6+noise3(p,260,12,2)*.5","h=noise3(p,900,11,2)*.95+noise3(p,1500,14,1)*.8+noise3(p,260,12,2)*.6")
R("m2=ss(.44,.5,np.abs((sv/.052)%1-.5)*1.0+.25*0+.22);","sv=np.where(arm,np.sqrt((np.abs(p[...,0])-.10)**2+(1.02-p[...,2])**2),p[...,2]);m2=ss(.44,.5,np.abs((sv/.052)%1-.5)*1.0+.25*0+.22);")
R("        if style.get('fire'):","""        ax_=np.abs(p[...,0]);Z_=p[...,2];front=nr[...,1]<-.05
        if 'sleeve' in style: # raglán
            q=ax_-.115-(1.03-Z_)*.42;k=ss(-.0012,.0012,q)*ss(.70,.74,Z_+ax_*.9);c=c*(1-k[...,None])+np.array(style['sleeve'])*(.92+.16*n)[...,None]*k[...,None];sm=ss(.0022,.0008,np.abs(q))*ss(.70,.74,Z_+ax_*.9);c*=(1-.35*sm)[...,None]
        if 'plaid' in style:
            arm=ax_>.175;u_=np.where(arm,np.arctan2(p[...,1]+.01,Z_-.95+ax_*.75-.13)*.055,np.where(np.abs(nr[...,0])>.75,p[...,1]+p[...,0],p[...,0]));w_=np.where(arm,np.sqrt((ax_-.10)**2+(1.02-Z_)**2),Z_)
            c1,c2,c3=[np.array(q,np.float32) for q in style['plaid']];a_=ss(.24,.26,np.abs((u_/.072)%1-.5));b_=ss(.24,.26,np.abs((w_/.072)%1-.5));c=(c1*(1-(a_+b_)[...,None]/2)+c2*(a_+b_)[...,None]/2)*(.9+.2*n)[...,None]
            for q in(u_,w_):l_=ss(.045,.03,np.abs(((q/.072)+.25)%1-.5));c=c*(1-.75*l_[...,None])+c3*.75*l_[...,None]
            pl=(~arm)&front;k=ss(.0135,.0125,ax_)*pl;c*=(1+.10*k)[...,None];e_=ss(.0016,.0006,np.abs(ax_-.0132))*pl;c*=(1-.45*e_)[...,None]
            for i in range(7):bt=ss(.0052,.0044,np.sqrt(p[...,0]**2+(Z_-(.985-i*.052))**2))*pl;c=c*(1-bt[...,None])+np.array([232,226,212])*bt[...,None];ho=ss(.0012,.0007,np.sqrt((ax_-.0015)**2+(Z_-(.985-i*.052))**2))*pl;c=c*(1-ho[...,None])
        if 'print' in style: # potlač na hrudi
            im=Image.new('RGBA',(1200,1200),(0,0,0,0));d=ImageDraw.Draw(im)
            if style['print']=='rocket':rocket(d,600,560,330,(244,240,230),(196,58,34),(240,170,60),.45);[d.ellipse((x_-9,y_-9,x_+9,y_+9),fill=(224,161,63)) for x_,y_ in((250,300),(330,820),(900,250),(960,700),(210,620),(820,960))]
            elif style['print']=='star':
                for r_,cc in((420,(250,214,90)),(300,(255,240,190))):d.polygon([(600+r_*(1 if k%2==0 else .45)*math.sin(k*math.pi/5),600-r_*(1 if k%2==0 else .45)*math.cos(k*math.pi/5)) for k in range(10)],fill=cc)
            elif style['print']=='band':d.rectangle((0,470,1200,730),fill=style.get('pc',(232,232,230)));d.rectangle((0,560,1200,640),fill=(190,52,38))
            else:
                import glob;from PIL import ImageFont;F_=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Bold' in f and 'Mono' not in f and 'Italic' not in f and 'Oblique' not in f][0];d.text((600,600),style['print'],font=ImageFont.truetype(F_,860),fill=style.get('pc',(240,238,230)),anchor='mm')
            a4=cv2.GaussianBlur(np.array(im).astype(np.float32),(0,0),1.2);W2=.19 if style['print']!='band' else .62;zc=.945;s=cv2.remap(a4,((p[...,0]/W2+.5)*1200).astype(np.float32),((.5-(Z_-zc)/ (W2 if style['print']!='band' else .19))*1200).astype(np.float32),cv2.INTER_LINEAR);al=s[...,3:]/255*(front|(style['print']=='band'))[...,None]*(ax_<(.115+(1.03-Z_)*.42 if style['print']!='band' else .20))[...,None]*.93;c=c*(1-al)+s[...,:3]*al*(.93+.14*n)[...,None]
        if 'pocket' in style: # klokanie vrecko a zips
            k=front&(ax_<.085)&(Z_<.80)&(Z_>.70);e_=ss(.0022,.0008,np.minimum(np.abs(ax_-.085+np.clip(Z_-.735,0,1)*.45),np.abs(Z_-.80)))*front*(ax_<.09)*(Z_<.802)*(Z_>.69);c*=(1-.40*e_)[...,None]
            for x_ in(-.018,.018):dr=ss(.0024,.0016,np.abs(p[...,0]-x_-.002*np.sin(Z_*90)))*front*(Z_>.90);c=c*(1-dr[...,None])+np.array([226,222,212])*dr[...,None]
        if style.get('fire'):""")
R("    cloth('shirt',1024,dict(c=(150,62,66),t=(132,50,56)));cloth('pants',1024,dict(c=(70,72,80),t=(62,64,72)))","    cloth('shirt',2048,dict(c=(156,66,68),t=(134,50,56),knit=1));cloth('pants',1024,dict(c=(70,72,80),t=(62,64,72)))")
R("s_,p_={'dad':(dict(c=(74,98,88),t=(52,72,64),stripe=(172,164,140)),","s_,p_={'g1':(dict(c=(196,176,214),t=(150,120,176),print='star',sleeve=(150,120,176)),dict(c=(72,92,130),t=(60,78,112),jean=1)),'g2':(dict(c=(226,176,66),t=(196,146,44),pocket=1),dict(c=(58,60,74),t=(48,50,62))),'k1':(dict(c=(178,54,44),t=(236,232,222),print='23'),dict(c=(74,80,92),t=(60,66,78),jean=1)),'drv':(dict(c=(158,182,206),t=(120,146,174),plaid=((158,182,206),(150,174,200),(128,152,182))),dict(c=(44,48,60),t=(38,42,54))),'dad':(dict(c=(74,98,88),t=(120,40,34),plaid=((172,60,48),(44,52,74),(222,206,172))),")
R("'b1':(dict(c=(44,46,54),t=(34,36,42)),","'b1':(dict(c=(44,46,54),t=(34,36,42),print='band',pocket=1),")
R("'b3':(dict(c=(92,104,66),t=(74,84,52)),","'b3':(dict(c=(92,104,66),t=(74,84,52),sleeve=(58,62,50),print='7'),")
R("    cloth('shirt',1024,s_);","    cloth('shirt',2048,s_);")
R("cloth('shirt',1024,dict(c=(222,218,206),t=(44,92,104),stripe=(44,92,104)),'tee')","cloth('shirt',2048,dict(c=(226,221,208),t=(38,86,100),sleeve=(42,92,106),print='rocket'),'tee')")
R("    h=np.where(trim,","    if style and style.get('knit'):u_=np.where(np.abs(p[...,0])>.175,(p[...,0]*np.sign(p[...,0])+(1.02-p[...,2]))*.7,np.where(np.abs(nr[...,0])>.75,p[...,1],p[...,0]));h=h+np.sin(u_*760)*.9+np.sin(p[...,2]*760+1.57*(np.sin(u_*380)>0)*2)*.5\n    if style and ('plaid' in style):h=h*.8\n    h=np.where(trim,")
open('tex.py','w').write(t)
