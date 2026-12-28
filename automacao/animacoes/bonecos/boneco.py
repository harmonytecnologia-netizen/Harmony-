# Boneco da Tripo (esqueleto Mixamo) com poses simples. Olha para -Y, altura em metros.
# Angulos em graus, braco parado = para baixo: negativo em X levanta o braco para a frente. D = lado +X da tela.
import bpy,math,os
from mathutils import Matrix,Euler,Vector,Quaternion
AQ=os.path.dirname(os.path.abspath(__file__))
E_=lambda a:Euler([math.radians(x) for x in a]).to_quaternion()
class Boneco:
    def __init__(s,arq,alt=1.75):
        antes=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=os.path.join(AQ,arq));nov=[o for o in bpy.data.objects if o not in antes]
        s.arm=[o for o in nov if o.type=='ARMATURE'][0];s.objs=[o for o in nov if o.type=='MESH' and o.name.startswith('tripo')]
        for o in nov:
            if o not in s.objs and o is not s.arm:bpy.data.objects.remove(o)
        for o in s.objs:
            bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=.0004);bpy.ops.object.mode_set(mode='OBJECT');bpy.ops.object.shade_smooth();o.select_set(False)
            m=o.modifiers.new('sub','SUBSURF');m.levels=m.render_levels=1
            for sl in o.material_slots:
                b=sl.material.node_tree.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.62
                for l in list(b.inputs['Metallic'].links)+list(b.inputs['Roughness'].links):sl.material.node_tree.links.remove(l)
                b.inputs['Metallic'].default_value=0
        s.arm.animation_data_clear();s.k=alt;s.arm.rotation_mode='XYZ'
        s.B={b.name.split(':')[-1]:b for b in s.arm.pose.bones}
        for b in s.arm.pose.bones:b.rotation_mode='QUATERNION';b.matrix_basis=Matrix()
        # espaco do esqueleto -> mundo (com o objeto na origem)
        s.base=s.arm.matrix_world.to_quaternion().copy();s.M={n:(s.base@b.bone.matrix_local.to_quaternion()) for n,b in s.B.items()}
        s.par={n:(b.parent.name.split(':')[-1] if b.parent else None) for n,b in s.B.items()}
    def ver(s,v):
        for o in s.objs:o.hide_render=not v
    def pose(s,loc,rz,**k):
        g=lambda n:E_(k.get(n,(0,0,0)));I=Quaternion();t=g('torso');T3=I.slerp(t,.34);T6=I.slerp(t,.67)
        AD=Quaternion((0,1,0),math.radians(82));AE=Quaternion((0,1,0),math.radians(-82))
        d={'Hips':I,'Spine':T3,'Spine1':T6,'Spine2':t,'Neck':t@I.slerp(g('head'),.4),'Head':t@g('head')}
        for l,A,L in(('D',AD,'Left'),('E',AE,'Right')):
            u=t@g('om'+l);f=u@g('ct'+l);h=f@g('mo'+l);d[L+'Shoulder']=t@I.slerp(g('om'+l),.12);d[L+'Arm']=u@A;d[L+'ForeArm']=f@A;d[L+'Hand']=h@A
            fe=k.get('mao'+l,.35);s_=1 if l=='D' else -1
            for q in('Index','Middle','Ring','Pinky'):
                ac=h@A
                for j in(1,2,3):ac=ac@Quaternion((0,1,0),math.radians(s_*fe*70));d[f'{L}Hand{q}{j}']=ac
            if k.get('aponta')==l:
                for j in(1,2,3):d[f'{L}HandIndex{j}']=h@A
            c=g('cx'+l);j_=c@g('jo'+l);d[L+'UpLeg']=c;d[L+'Leg']=j_;d[L+'Foot']=I.slerp(j_,.25)
        for n,b in s.B.items():
            if n not in d:
                p=s.par[n]
                while p and p not in d:p=s.par[p]
                d[n]=d.get(p,I)
        for n,b in s.B.items():
            p=s.par[n];D=(d[p].inverted()@d[n]) if p else d[n];b.rotation_quaternion=s.M[n].inverted()@D@s.M[n]
        s.arm.scale=(s.k,)*3;s.arm.rotation_mode='QUATERNION';s.arm.rotation_quaternion=E_((0,0,rz))@s.base;s.arm.location=(loc[0],loc[1],loc[2]+k.get('dz',0)*s.k/1.75)
