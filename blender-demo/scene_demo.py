import bpy, math, os, sys, json
from mathutils import Vector

OUT = r"D:\muse-3d\blender-demo\output"
os.makedirs(OUT, exist_ok=True)
mode = sys.argv[sys.argv.index("--")+1] if "--" in sys.argv else "build"

def mat(name, color, rough=0.8, emit=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*color, 1)
    bsdf.inputs["Roughness"].default_value = rough
    if emit:
        bsdf.inputs["Emission Color"].default_value = (*emit, 1)
        bsdf.inputs["Emission Strength"].default_value = 2.0
    return m

def box(name, loc, scale, material):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object; o.name = name; o.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if material: o.data.materials.append(material)
    return o

def person(name, loc, body_color, skin=(0.85,0.62,0.45), facing=0):
    # identity freeze data structure (placeholder person, retained per spec)
    grp = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(grp)
    grp.location = loc; grp.rotation_euler = (0,0,facing)
    grp["identity_freeze"] = json.dumps({
        "person_id": name, "immutable": {"body_color": body_color, "height_m": 1.72,
        "marker": "red top" if name=="PersonA" else "blue top"},
        "mutable": ["position", "facing", "expression", "pose"]}, ensure_ascii=False)
    bm = mat(name+"_body", body_color); sm = mat(name+"_skin", skin)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.19, depth=0.95, location=(0,0,0.95))
    torso = bpy.context.object; torso.name = name+"_torso"; torso.data.materials.append(bm); torso.parent = grp
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.14, location=(0,0,1.62))
    head = bpy.context.object; head.name = name+"_head"; head.data.materials.append(sm); head.parent = grp
    for sx in (-0.11, 0.11):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.07, depth=0.55, location=(sx,0,0.28))
        leg = bpy.context.object; leg.name = name+"_leg"; leg.data.materials.append(mat(name+"_pants",(0.2,0.2,0.25))); leg.parent = grp
    return grp

def look_at(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat('-Z','Y').to_euler()

def camera(name, loc, target, lens=35):
    cd = bpy.data.cameras.new(name); cd.lens = lens
    o = bpy.data.objects.new(name, cd); bpy.context.collection.objects.link(o)
    o.location = loc; look_at(o, target); return o

if mode == "build":
    bpy.ops.wm.read_factory_settings(use_empty=True)
    wall = mat("wall",(0.82,0.78,0.70)); floor_m = mat("floor",(0.45,0.32,0.20))
    box("Floor",(0,0,-0.05),(6.4,4.4,0.1),floor_m)
    box("BackWall",(0,2.1,1.5),(6.4,0.2,3.0),wall)
    box("LeftWall",(-3.1,0,1.5),(0.2,4.4,3.0),wall)
    box("RightWall",(3.1,0,1.5),(0.2,4.4,3.0),wall)
    # window on left wall (emissive pane + frame) - daylight source motivation
    box("WindowPane",(-2.98,0.3,1.7),(0.06,1.6,1.4),mat("window",(0.75,0.85,0.95),emit=(0.75,0.85,0.95)))
    box("WindowFrameH",(-2.96,0.3,1.7),(0.08,1.7,0.07),mat("frame",(0.3,0.25,0.2)))
    box("WindowFrameV",(-2.96,0.3,1.7),(0.08,0.07,1.5),mat("frame2",(0.3,0.25,0.2)))
    # door on back wall
    box("Door",(2.2,1.98,1.05),(0.95,0.08,2.1),mat("door",(0.4,0.26,0.16)))
    # table + chairs + cups
    box("Table",(0,0.3,0.74),(1.5,0.8,0.06),mat("table",(0.55,0.38,0.24)))
    for x,y in [(-0.65,0.0),(0.65,0.0),(-0.65,0.6),(0.65,0.6)]:
        box("TableLeg",(x,y,0.36),(0.06,0.06,0.72),mat("leg",(0.35,0.24,0.15)))
    for x in (-0.45,0.45):
        box("Chair",(x,-0.35,0.45),(0.45,0.45,0.06),mat("chair",(0.5,0.35,0.22)))
        box("ChairBack",(x,-0.56,0.8),(0.45,0.06,0.7),mat("chairb",(0.5,0.35,0.22)))
    for x in (-0.35,0.35):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.045, depth=0.1, location=(x,0.3,0.82))
        cup=bpy.context.object; cup.name="Cup"; cup.data.materials.append(mat("cup",(0.9,0.9,0.88)))
    A = person("PersonA", (-0.85,0.35,0), (0.75,0.18,0.15))
    B = person("PersonB", (0.85,0.35,0), (0.15,0.30,0.70))
    # lights: window key (area from left), warm ceiling fill
    ld = bpy.data.lights.new("WindowKey",'AREA'); ld.energy=450; ld.shape='RECTANGLE'; ld.size=1.6; ld.size_y=1.4
    lo = bpy.data.objects.new("WindowKey",ld); bpy.context.collection.objects.link(lo)
    lo.location=(-2.8,0.3,1.8); look_at(lo,(0.5,0.3,1.0))
    ld2 = bpy.data.lights.new("CeilingFill",'POINT'); ld2.energy=60; ld2.color=(1.0,0.85,0.65)
    lo2 = bpy.data.objects.new("CeilingFill",ld2); bpy.context.collection.objects.link(lo2); lo2.location=(0.8,-0.8,2.7)
    camera("Cam1_TwoShot",(0,-4.3,1.65),(0,0.35,1.05),35)
    camera("Cam2_A_Close",(-0.85,-1.7,1.62),(-0.85,0.35,1.35),50)
    camera("Cam3_B_Reaction",(2.05,-1.05,1.62),(0.85,0.35,1.35),50)
    blend = os.path.join(OUT,"room_demo_v1.blend")
else:
    bpy.ops.wm.open_mainfile(filepath=os.path.join(OUT,"room_demo_v1.blend"))
    # Director instruction: A moves toward window, B stays, two-shot more side-on
    A = bpy.data.objects["PersonA"]; A.location = (-2.25,0.35,0)
    cam1 = bpy.data.objects["Cam1_TwoShot"]
    cam1.location = (2.75,-1.35,1.65); look_at(cam1,(-0.7,0.35,1.05))
    blend = os.path.join(OUT,"room_demo_v2.blend")

scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE'
scene.render.resolution_x = 960; scene.render.resolution_y = 540
scene.render.image_settings.file_format = 'PNG'
scene.world = bpy.data.worlds.new("World") if not scene.world else scene.world
scene.world.use_nodes = True
scene.world.node_tree.nodes["Background"].inputs[0].default_value = (0.55,0.6,0.68,1)
scene.world.node_tree.nodes["Background"].inputs[1].default_value = 0.55

bpy.ops.wm.save_as_mainfile(filepath=blend)
tag = "v1" if mode=="build" else "v2"
for cam_name, suffix in [("Cam1_TwoShot","cam1_twoshot"),("Cam2_A_Close","cam2_a_close"),("Cam3_B_Reaction","cam3_b_reaction")]:
    scene.camera = bpy.data.objects[cam_name]
    scene.render.filepath = os.path.join(OUT, f"{tag}_{suffix}.png")
    bpy.ops.render.render(write_still=True)
    print("RENDERED", scene.render.filepath)
print("SAVED", blend)
for n in ("PersonA","PersonB","Cam1_TwoShot","Cam2_A_Close","Cam3_B_Reaction"):
    o=bpy.data.objects[n]; print("OBJ",n,tuple(round(v,2) for v in o.location))
