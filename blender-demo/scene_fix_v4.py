import bpy, os, sys, json
from mathutils import Vector

OUT = r"D:\muse-3d\blender-demo\output"
bpy.ops.wm.open_mainfile(filepath=os.path.join(OUT, "room_demo_v2.blend"))

def look_at(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

A = bpy.data.objects["PersonA"]; B = bpy.data.objects["PersonB"]
print("A at", tuple(A.location), "B at", tuple(B.location))
assert abs(A.location.x - (-2.25)) < 0.01, "A not at window position, abort"

# --- Fix 1 (P0): Cam2 follows A to window, reframe A close-up with headroom ---
cam2 = bpy.data.objects["Cam2_A_Close"]
cam2.location = (A.location.x + 0.45, -2.15, 1.72)
look_at(cam2, (A.location.x, 0.35, 1.28))
cam2.data.lens = 50

# --- Fix 2: Cam1 two-shot pull back + raise + wider lens, reduce B foreground dominance ---
cam1 = bpy.data.objects["Cam1_TwoShot"]
cam1.location = (2.55, -2.35, 1.95)
look_at(cam1, (-0.95, 0.35, 1.00))
cam1.data.lens = 30

# --- Fix 3: Cam3 B reaction, pull back slightly for headroom ---
cam3 = bpy.data.objects["Cam3_B_Reaction"]
cam3.location = (2.45, -1.95, 1.76)
look_at(cam3, (0.85, 0.35, 1.24))
cam3.data.lens = 50

# --- Fix 4: neck connectors for placeholder persons (head-torso gap) ---
for person in (A, B):
    if person.name + "_neck" not in bpy.data.objects:
        bpy.ops.mesh.primitive_cylinder_add(radius=0.055, depth=0.22, location=(0, 0, 1.47))
        neck = bpy.context.object
        neck.name = person.name + "_neck"
        skin = bpy.data.materials.get(person.name + "_skin")
        if skin: neck.data.materials.append(skin)
        neck.parent = person

# --- Fix 5: lower chair backs to reduce occlusion ---
for o in bpy.data.objects:
    if o.name.startswith("ChairBack"):
        o.dimensions = (0.45, 0.06, 0.42)
        o.location.z = 0.66

scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE'
scene.render.resolution_x = 960; scene.render.resolution_y = 540
scene.render.image_settings.file_format = 'PNG'
blend = os.path.join(OUT, "room_demo_v4.blend")
bpy.ops.wm.save_as_mainfile(filepath=blend)
for cam_name, suffix in [("Cam1_TwoShot", "cam1_twoshot"), ("Cam2_A_Close", "cam2_a_close"), ("Cam3_B_Reaction", "cam3_b_reaction")]:
    scene.camera = bpy.data.objects[cam_name]
    scene.render.filepath = os.path.join(OUT, f"v4_{suffix}.png")
    bpy.ops.render.render(write_still=True)
    print("RENDERED", scene.render.filepath)
print("SAVED", blend)
for n in ("PersonA", "PersonB", "Cam1_TwoShot", "Cam2_A_Close", "Cam3_B_Reaction"):
    o = bpy.data.objects[n]; print("OBJ", n, tuple(round(v, 2) for v in o.location))
