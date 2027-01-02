# 三题材导演方法验证 Blender 预演: emotion / comedy / action
# 新方法: 意图->行为链->视线->信息->摄影机->节奏; old1/old2 为旧方法对照 (帧201/213)
# 渲染 Cycles CPU (零显存, 不动常驻生成服务)
import bpy, math, os, sys, time
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
CASE = argv[0] if argv else "emotion"
OUT = argv[1] if len(argv) > 1 else r"D:\muse-3d\blender-demo\director-cases\emotion"
MODE = argv[2] if len(argv) > 2 else "stills"   # stills | frames | all
os.makedirs(OUT, exist_ok=True)
os.makedirs(os.path.join(OUT, "frames"), exist_ok=True)
os.makedirs(os.path.join(OUT, "stills"), exist_ok=True)
D = math.radians

def mat(name, color, rough=0.85, emit=None, es=2.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = es
    return m

def parent_to(o, parent):
    bpy.context.view_layer.update()
    o.parent = parent
    o.matrix_parent_inverse = parent.matrix_world.inverted()

def box(name, loc, dims, material, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if material: o.data.materials.append(material)
    if parent: parent_to(o, parent)
    return o

def cyl(name, loc, r1, r2, depth, material, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=depth,
                                    location=loc, rotation=rot, vertices=24)
    o = bpy.context.object; o.name = name
    bpy.ops.object.shade_smooth()
    if material: o.data.materials.append(material)
    if parent: parent_to(o, parent)
    return o

def sph(name, loc, r, material, scale=(1, 1, 1), parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=24, ring_count=16)
    o = bpy.context.object; o.name = name; o.scale = scale
    bpy.ops.object.shade_smooth()
    if material: o.data.materials.append(material)
    if parent: parent_to(o, parent)
    return o

def empty(name, loc, parent=None):
    o = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(o); o.location = loc
    if parent: parent_to(o, parent)
    return o

def look_at(obj, target):
    d = Vector(target) - Vector(obj.location)
    obj.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

# ---------- scene reset ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.device = 'CPU'
sc.cycles.samples = 32
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 4
sc.render.fps = 12
sc.view_settings.view_transform = 'Filmic'
sc.view_settings.look = 'Medium Contrast'
world = bpy.data.worlds.new("World"); sc.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.55, 0.58, 0.60, 1)
bg.inputs[1].default_value = 0.35

SKIN = mat("skin", (0.82, 0.60, 0.46), 0.65)
EYE = mat("eye", (0.02, 0.02, 0.02), 0.3)
HAIR_D = mat("hair_dark", (0.05, 0.035, 0.03), 0.7)
SHOE = mat("shoe", (0.08, 0.07, 0.07), 0.6)

def person(name, coat_c, pants_c, hair="ponytail", cap_c=None, skirt=False, scale=1.0):
    coat = mat(name + "_coat", coat_c, 0.9)
    pants = mat(name + "_pants", pants_c, 0.9)
    root = empty(name, (0, 0, 0))
    body = empty(name + "_body", (0, 0, 0), parent=root)
    # 躯干: 锥形外套 + 腰带 (+长外套下摆)
    cyl(name + "_torso", (0, 0, 1.09), 0.195, 0.145, 0.72, coat, parent=body)
    cyl(name + "_belt", (0, 0, 0.88), 0.20, 0.20, 0.07, pants, parent=body)
    if skirt:
        cyl(name + "_coatskirt", (0, 0, 0.62), 0.24, 0.195, 0.46, coat, parent=body)
    cyl(name + "_collar", (0, 0, 1.43), 0.10, 0.125, 0.10, coat, parent=body)
    sph(name + "_shL", (-0.175, 0, 1.38), 0.078, coat, parent=body)
    sph(name + "_shR", (0.175, 0, 1.38), 0.078, coat, parent=body)
    parts = {"root": root, "body": body}
    for side, sx in (("L", -1), ("R", 1)):
        hip = empty(f"{name}_leg{side}", (sx * 0.095, 0, 0.84), parent=body)
        cyl(f"{name}_legmesh{side}", (sx * 0.095, 0, 0.44), 0.055, 0.068, 0.80, pants, parent=hip)
        box(f"{name}_shoe{side}", (sx * 0.095, 0.05, 0.045), (0.10, 0.27, 0.09), SHOE, parent=hip)
        parts["leg" + side] = hip
        sh = empty(f"{name}_arm{side}", (sx * 0.20, 0, 1.38), parent=body)
        cyl(f"{name}_armmesh{side}", (sx * 0.24, 0, 1.09), 0.040, 0.052, 0.58, coat, parent=sh)
        sph(f"{name}_hand{side}", (sx * 0.255, 0.005, 0.775), 0.045, SKIN, parent=sh)
        parts["arm" + side] = sh
    head = empty(name + "_head", (0, 0, 1.47), parent=body)
    cyl(name + "_neck", (0, 0, 1.47), 0.05, 0.055, 0.10, SKIN, parent=head)
    sph(name + "_skull", (0, 0, 1.60), 0.105, SKIN, scale=(0.92, 0.98, 1.08), parent=head)
    sph(name + "_haircap", (0, -0.030, 1.638), 0.109, HAIR_D, scale=(0.97, 1.0, 1.03), parent=head)
    sph(name + "_face", (0, 0.038, 1.59), 0.090, SKIN, scale=(0.88, 0.80, 1.0), parent=head)
    for sx in (-0.037, 0.037):
        sph(name + "_eye", (sx, 0.104, 1.615), 0.0115, EYE, parent=head)
    sph(name + "_nose", (0, 0.112, 1.578), 0.015, SKIN, parent=head)
    if hair == "ponytail":
        cyl(name + "_ponytail", (0, -0.135, 1.40), 0.023, 0.037, 0.36, HAIR_D,
            rot=(D(13), 0, 0), parent=head)
    if cap_c:
        capm = mat(name + "_cap", cap_c, 0.85)
        cyl(name + "_capdome", (0, -0.012, 1.688), 0.118, 0.10, 0.055, capm, parent=head)
        box(name + "_capbrim", (0, 0.135, 1.662), (0.17, 0.13, 0.018), capm, parent=head)
    parts["head"] = head
    root.scale = (scale, scale, scale)
    return parts

# ---------- keyframe helpers ----------
def kp(p, f, x, y, yaw, bob=0.0):
    p["root"].location = (x, y, bob)
    p["root"].rotation_euler = (0, 0, D(yaw))
    p["root"].keyframe_insert("location", frame=f)
    p["root"].keyframe_insert("rotation_euler", frame=f)

def kh(p, f, yaw, pitch):   # pitch 负=低头
    p["head"].rotation_euler = (D(pitch), 0, D(yaw))
    p["head"].keyframe_insert("rotation_euler", frame=f)

def ka(p, f, side, pitch, out=0.0):   # pitch 正=手臂前抬; out 正=向外张
    s = 1 if side == "R" else -1
    p["arm" + side].rotation_euler = (D(pitch), D(-s * out), 0)
    p["arm" + side].keyframe_insert("rotation_euler", frame=f)

def klean(p, f, lean):   # lean 正=前倾/鞠躬
    p["body"].rotation_euler = (D(-lean), 0, 0)
    p["body"].keyframe_insert("rotation_euler", frame=f)

def klegs(p, f, l, r):
    p["legL"].rotation_euler = (D(l), 0, 0)
    p["legR"].rotation_euler = (D(r), 0, 0)
    p["legL"].keyframe_insert("rotation_euler", frame=f)
    p["legR"].keyframe_insert("rotation_euler", frame=f)

def swing(p, f0, f1, amp=26, arm_amp=20, skip_arm=None):
    """跑步摆腿/摆臂, 每3帧交替"""
    klegs(p, f0, 0, 0)
    f, phase = f0, 1
    while f <= f1:
        klegs(p, f, amp * phase, -amp * phase)
        if skip_arm != "L": ka(p, f, "L", arm_amp * phase)
        if skip_arm != "R": ka(p, f, "R", -arm_amp * phase)
        phase = -phase
        f += 3
    klegs(p, f1 + 2, 0, 0)

def camera(name, loc, target, lens):
    cd = bpy.data.cameras.new(name); cd.lens = lens
    cd.clip_start, cd.clip_end = 0.05, 60
    o = bpy.data.objects.new(name, cd)
    bpy.context.collection.objects.link(o); o.location = loc; look_at(o, target)
    return o

def kcam(cam, f, loc, target):
    cam.location = loc; look_at(cam, target)
    cam.keyframe_insert("location", frame=f)
    cam.keyframe_insert("rotation_euler", frame=f)

def light(name, typ, loc, color, energy, target=None, size=1.0):
    ld = bpy.data.lights.new(name, typ)
    ld.color = color; ld.energy = energy
    if typ == 'AREA':
        ld.shape = 'RECTANGLE'; ld.size = size; ld.size_y = size
    o = bpy.data.objects.new(name, ld)
    bpy.context.collection.objects.link(o); o.location = loc
    if target: look_at(o, target)
    return o

def krot(obj, f, rx, ry, rz):
    obj.rotation_euler = (D(rx), D(ry), D(rz))
    obj.keyframe_insert("rotation_euler", frame=f)

def kvis(obj, f, on):
    s = 1.0 if on else 0.001
    obj.scale = (s, s, s)
    obj.keyframe_insert("scale", frame=f)

def room(floor_c, wall_c, back_y=3.2, w=8.4):
    box("Floor", (0, 0.4, -0.05), (w, 7.2, 0.1), mat("floor", floor_c, 0.9))
    box("BackWall", (0, back_y + 0.08, 1.5), (w, 0.16, 3.0), mat("wall", wall_c, 0.95))
    box("WallL", (-w / 2, 0.4, 1.5), (0.16, 7.2, 3.0), mat("wallL", wall_c, 0.95))
    box("WallR", (w / 2, 0.4, 1.5), (0.16, 7.2, 3.0), mat("wallR", wall_c, 0.95))

def base_lights(warm=1.0):
    light("Key", 'AREA', (-2.5, -2.0, 3.2), (1.0, 0.92 * warm, 0.82 * warm), 900,
          target=(0, 1.2, 1.0), size=3.0)
    light("Fill", 'AREA', (3.0, -1.5, 2.6), (0.85, 0.9, 1.0), 420,
          target=(0, 1.2, 1.0), size=3.0)
    light("Top", 'POINT', (0, 1.0, 2.85), (1.0, 0.95, 0.88), 60)

# =====================================================================
# 案例① 情绪双人
# =====================================================================
def build_emotion():
    room((0.42, 0.32, 0.22), (0.72, 0.68, 0.60), back_y=3.2)
    # 左后门洞(深色门板+框) / 右后窗(发光)
    box("DoorPanel", (-2.45, 3.16, 1.08), (0.98, 0.06, 2.16), mat("door", (0.16, 0.20, 0.24), 0.8))
    box("DoorFrameT", (-2.45, 3.13, 2.20), (1.12, 0.08, 0.09), mat("frame", (0.35, 0.26, 0.17)))
    box("WindowGlow", (1.85, 3.17, 1.62), (1.55, 0.05, 1.45),
        mat("win", (0.75, 0.82, 0.85), 1.0, emit=(0.65, 0.75, 0.82), es=1.1))
    box("WindowBarV", (1.85, 3.13, 1.62), (0.05, 0.06, 1.45), mat("winbar", (0.3, 0.28, 0.25)))
    box("WindowBarH", (1.85, 3.13, 1.62), (1.55, 0.06, 0.05), mat("winbar2", (0.3, 0.28, 0.25)))
    # 长椅 + 小桌 + 盆栽 + 吊灯
    wood = mat("wood", (0.40, 0.27, 0.16), 0.8)
    box("BenchSeat", (2.35, 2.62, 0.46), (1.7, 0.45, 0.07), wood)
    box("BenchBack", (2.35, 2.86, 0.82), (1.7, 0.06, 0.55), wood)
    for dx in (-0.75, 0.75):
        box("BenchLeg", (2.35 + dx, 2.62, 0.22), (0.07, 0.4, 0.44), wood)
    cyl("SideTable", (0.95, 2.68, 0.36), 0.30, 0.30, 0.72, wood)
    cyl("Cup", (0.85, 2.60, 0.79), 0.045, 0.053, 0.13, mat("cup", (0.85, 0.85, 0.86), 0.4))
    cyl("PlantPot", (-3.35, 2.55, 0.26), 0.24, 0.30, 0.52, mat("pot", (0.45, 0.25, 0.16)))
    green = mat("plant", (0.16, 0.38, 0.18), 0.95)
    sph("Plant1", (-3.35, 2.55, 0.95), 0.38, green)
    sph("Plant2", (-3.12, 2.42, 1.22), 0.27, green)
    sph("Plant3", (-3.58, 2.66, 1.18), 0.25, green)
    for x in (-1.4, 1.2):
        cyl("Pendant", (x, 1.2, 2.62), 0.20, 0.07, 0.20,
            mat("pend", (0.25, 0.25, 0.27), 0.6, emit=(1.0, 0.8, 0.5), es=0.7))
    base_lights()

    A = person("A_teal_coat", (0.05, 0.32, 0.38), (0.10, 0.10, 0.13), skirt=True)
    B = person("B_rust_sweater", (0.48, 0.22, 0.13), (0.16, 0.15, 0.17),
               hair="short", scale=1.05)
    # A 手提包 (左手侧)
    box("A_bag", (-0.30, 0.02, 0.58), (0.13, 0.34, 0.38), mat("bag", (0.55, 0.40, 0.24), 0.8),
        parent=A["body"])
    box("A_bagflap", (-0.30, 0.02, 0.74), (0.14, 0.35, 0.08), mat("bag2", (0.42, 0.30, 0.18), 0.8),
        parent=A["body"])

    # --- 动画: S1 f1-30 发现 / S2 f31-54 回头 / S3 f55-84 靠近停住
    #          S4 f85-108 手悬停 / S5 f109-132 对视缓推
    # A: 门口 (-2.45,2.72) -> (-2.05,2.42) 停 -> (-0.72,1.35) -> (-0.58,1.35)
    kp(A, 1, -2.45, 2.72, -104); kh(A, 1, 0, 2)
    kp(A, 16, -2.08, 2.45, -102); kh(A, 16, 0, 0)      # 认出, 停步
    kp(A, 54, -2.05, 2.42, -100); kh(A, 54, 0, 0)
    kp(A, 66, -1.45, 1.95, -82); kh(A, 66, 0, -3)
    kp(A, 78, -0.74, 1.36, -90); kh(A, 78, 0, -2)
    kp(A, 84, -0.72, 1.35, -90)
    kp(A, 108, -0.72, 1.35, -90)
    kp(A, 118, -0.58, 1.35, -90); kh(A, 118, 0, 0)
    kp(A, 132, -0.58, 1.35, -90); kh(A, 132, 0, 1)
    # B: 窗边背影 (1.55,1.55) 看窗 -> 回头 -> (0.78,1.35) -> (0.68,1.35)
    kp(B, 1, 1.55, 1.55, 12); kh(B, 1, -6, -8)          # 看窗外, 头微垂
    kp(B, 34, 1.55, 1.55, 12); kh(B, 34, -6, -8)
    kp(B, 42, 1.55, 1.55, 48); kh(B, 42, 18, -2)        # 察觉视线, 先转头
    kp(B, 52, 1.52, 1.54, 76); kh(B, 52, 0, 0)          # 转身面对 A
    kp(B, 62, 1.30, 1.46, 84)
    kp(B, 80, 0.80, 1.36, 90); kh(B, 80, 0, -2)
    kp(B, 84, 0.78, 1.35, 90)
    kp(B, 108, 0.78, 1.35, 90)
    kp(B, 118, 0.68, 1.35, 90); kh(B, 118, 0, 0)
    kp(B, 132, 0.68, 1.35, 90); kh(B, 132, 0, 1)
    # 手: S4 A 右手抬起悬停再落下; B 左手半抬又停 (B 面对西, 左手朝南=镜头侧)
    for p in (A, B):
        ka(p, 1, "L", 4); ka(p, 1, "R", 4); klean(p, 1, 1); klegs(p, 1, 0, 0)
    ka(A, 84, "R", 4)
    ka(A, 94, "R", 52)          # 伸向 B, 停在半空
    ka(A, 100, "R", 54)
    ka(A, 108, "R", 8)          # 落下
    ka(A, 132, "R", 6); ka(A, 132, "L", 4)
    kh(A, 90, 0, -6); kh(A, 98, 0, -16)   # 视线落到自己的手
    kh(A, 108, 0, -10); kh(A, 116, 0, 0)  # 抬眼相接
    ka(B, 84, "L", 4)
    ka(B, 96, "L", 26)          # 半抬回应
    ka(B, 104, "L", 10)
    ka(B, 132, "L", 5); ka(B, 132, "R", 4)
    kh(B, 90, 0, -4); kh(B, 98, 0, -18)   # 视线落到 A 的手
    kh(B, 108, 0, -8); kh(B, 116, 0, 0)
    klean(A, 98, 5); klean(A, 132, 2)
    klean(B, 98, 4); klean(B, 132, 2)

    cam1 = camera("CAM_S1_wide_depth", (3.05, -2.85, 1.78), (-0.75, 2.05, 1.12), 28)
    cam2 = camera("CAM_S2_over_shoulder", (-2.85, 3.30, 1.72), (1.05, 1.45, 1.28), 34)
    cam3 = camera("CAM_S3_profile_distance", (0.05, -3.55, 1.52), (0.0, 1.35, 1.08), 30)
    cam4 = camera("CAM_S4_hand", (-0.10, -1.30, 1.44), (0.03, 1.33, 1.10), 40)
    cam5 = camera("CAM_S5_push_eyeline", (1.20, -1.25, 1.60), (-0.05, 1.34, 1.30), 44)
    kcam(cam5, 109, (1.20, -1.25, 1.60), (-0.05, 1.34, 1.30))
    kcam(cam5, 132, (0.88, -0.62, 1.56), (-0.02, 1.34, 1.32))

    # 旧方法对照: old1 对称等大站定 / old2 并排朝镜头合影式近景
    kp(A, 201, -0.85, 1.35, -90); kh(A, 201, 0, 0); ka(A, 201, "R", 4); ka(A, 201, "L", 4)
    kp(B, 201, 0.85, 1.35, 90); kh(B, 201, 0, 0); ka(B, 201, "L", 4); ka(B, 201, "R", 4)
    kp(A, 213, -0.42, 1.35, 180); kh(A, 213, 0, 0)
    kp(B, 213, 0.42, 1.35, 180); kh(B, 213, 0, 0)
    cam_o1 = camera("CAM_old1_symmetric", (0, -3.35, 1.55), (0, 1.35, 1.12), 32)
    cam_o2 = camera("CAM_old2_to_camera", (0, -0.55, 1.58), (0, 1.35, 1.30), 40)

    sc.frame_start, sc.frame_end = 1, 132
    stills = [("old1_symmetric", cam_o1, 201), ("old2_to_camera", cam_o2, 213),
              ("S1_discovery_wide", cam1, 22), ("S2_turn_overshoulder", cam2, 50),
              ("S3_distance_profile", cam3, 82), ("S4_hand_hovers", cam4, 98),
              ("S5_eyeline_push", cam5, 126)]
    ranges = [(cam1, 1, 30), (cam2, 31, 54), (cam3, 55, 84), (cam4, 85, 108), (cam5, 109, 132)]
    return stills, ranges

# =====================================================================
# 案例② 喜剧
# =====================================================================
def build_comedy():
    floor_m = mat("floor", (0.50, 0.42, 0.33), 0.9)
    wall_m = mat("wall", (0.78, 0.72, 0.62), 0.95)
    box("Floor", (0, 0.4, -0.05), (8.4, 7.2, 0.1), floor_m)
    # 后墙 y=3.0, 门洞 x -0.2..0.8
    box("WallLseg", (-2.2, 3.08, 1.5), (4.0, 0.16, 3.0), wall_m)
    box("WallRseg", (2.5, 3.08, 1.5), (3.4, 0.16, 3.0), wall_m)
    box("Lintel", (0.3, 3.08, 2.58), (1.0, 0.16, 0.84), wall_m)
    box("WallL", (-4.2, 0.4, 1.5), (0.16, 7.2, 3.0), wall_m)
    box("WallR", (4.2, 0.4, 1.5), (0.16, 7.2, 3.0), wall_m)
    box("OutsideGlow", (0.3, 4.45, 1.5), (3.4, 0.1, 3.0),
        mat("outside", (0.82, 0.86, 0.84), 1.0, emit=(0.75, 0.82, 0.80), es=1.2))
    box("DoorFrameL", (-0.24, 3.02, 1.08), (0.09, 0.10, 2.16), mat("dframe", (0.32, 0.21, 0.12)))
    box("DoorFrameR", (0.84, 3.02, 1.08), (0.09, 0.10, 2.16), mat("dframe2", (0.32, 0.21, 0.12)))
    # 红毯 + 彩旗 + 边桌蛋糕
    box("RedCarpet", (0.3, 0.55, 0.012), (1.15, 4.7, 0.025), mat("carpet", (0.55, 0.07, 0.09), 0.95))
    flag_cols = [(0.75, 0.15, 0.15), (0.9, 0.65, 0.1), (0.15, 0.45, 0.65), (0.2, 0.6, 0.3)]
    for i in range(9):
        x = -1.7 + i * 0.5
        z = 2.52 - 0.10 * math.sin(i / 8 * math.pi)
        box(f"Flag{i}", (x, 2.94, z), (0.30, 0.02, 0.34),
            mat(f"flag{i}", flag_cols[i % 4], 0.9), rot=(0, 0, D(45)))
    wood = mat("wood", (0.40, 0.27, 0.16), 0.8)
    cyl("CakeTable", (-2.45, 2.25, 0.38), 0.42, 0.42, 0.76, wood)
    cyl("Cake", (-2.45, 2.25, 0.88), 0.30, 0.30, 0.24, mat("cake", (0.92, 0.82, 0.78), 0.7))
    cyl("CakeTop", (-2.45, 2.25, 1.06), 0.20, 0.20, 0.14, mat("cake2", (0.95, 0.55, 0.60), 0.7))
    cyl("PlantPot", (2.9, 2.5, 0.26), 0.24, 0.30, 0.52, mat("pot", (0.45, 0.25, 0.16)))
    sph("Plant", (2.9, 2.5, 0.98), 0.40, mat("plant", (0.16, 0.38, 0.18), 0.95))
    base_lights()

    # 门 (铰链 x=-0.2, 向外/北开)
    door = empty("DoorPivot", (-0.2, 3.0, 0))
    box("DoorPanel", (0.3, 3.0, 1.06), (0.98, 0.06, 2.12), mat("door", (0.36, 0.20, 0.11), 0.75),
        parent=door)
    box("DoorInset", (0.3, 2.955, 1.38), (0.66, 0.03, 1.05), mat("door2", (0.28, 0.15, 0.08), 0.75),
        parent=door)
    sph("DoorKnob", (0.66, 2.92, 1.02), 0.038, mat("knob", (0.75, 0.62, 0.25), 0.35), parent=door)

    A = person("A_host_mustard", (0.72, 0.52, 0.10), (0.20, 0.16, 0.12), hair="short")
    B = person("B_delivery_teal", (0.08, 0.42, 0.42), (0.13, 0.16, 0.20),
               hair="short", cap_c=(0.08, 0.42, 0.42))
    # 花束 (A 身前左)
    bouquet = empty("Bouquet", (-0.20, 0.26, 0.98), parent=A["body"])
    cyl("BouquetWrap", (-0.20, 0.26, 1.04), 0.045, 0.17, 0.34,
        mat("wrap", (0.92, 0.86, 0.72), 0.9), parent=bouquet)
    flower_cols = [(0.85, 0.25, 0.35), (0.95, 0.55, 0.62), (0.92, 0.88, 0.85), (0.80, 0.15, 0.22)]
    spots = [(0, 0, 0.30), (-0.11, 0.03, 0.24), (0.11, 0.03, 0.24), (-0.06, -0.09, 0.26),
             (0.07, -0.08, 0.27), (-0.13, -0.05, 0.18), (0.14, -0.04, 0.19), (0, 0.10, 0.25)]
    for i, (dx, dy, dz) in enumerate(spots):
        sph(f"Flower{i}", (-0.20 + dx, 0.26 + dy, 0.98 + dz), 0.075,
            mat(f"flower{i}", flower_cols[i % 4], 0.8), parent=bouquet)
    # 大纸箱 + 箱顶小包裹 (B 身前)
    card = mat("cardboard", (0.62, 0.47, 0.30), 0.95)
    box("BigBox", (0, 0.36, 1.00), (0.66, 0.38, 0.68), card, parent=B["body"])
    box("BoxTape", (0, 0.36, 1.345), (0.14, 0.39, 0.015), mat("tape", (0.48, 0.36, 0.22), 0.9),
        parent=B["body"])
    box("BoxLabel", (-0.16, 0.558, 1.08), (0.22, 0.012, 0.16), mat("label", (0.92, 0.92, 0.90), 0.8),
        parent=B["body"])
    box("TinyParcel", (0.19, 0.36, 1.42), (0.20, 0.17, 0.15), mat("parcel", (0.75, 0.62, 0.42), 0.9),
        parent=B["body"])
    box("ParcelRibbon", (0.19, 0.36, 1.42), (0.205, 0.05, 0.155), mat("ribbon", (0.70, 0.08, 0.12), 0.8),
        parent=B["body"])

    # --- 动画 S1 f1-30 隆重准备 / S2 f31-54 门把停顿 / S3 f55-78 开门鞠躬箱子进
    #          S4 f79-102 全貌僵住 / S5 f103-132 花垂下
    kp(A, 1, -0.85, 0.85, -28); kh(A, 1, 0, -6); klean(A, 1, 6)
    ka(A, 1, "L", 48); ka(A, 1, "R", 18)
    kp(A, 14, -0.80, 0.95, -26); kh(A, 14, 0, 2); klean(A, 14, -2)   # 挺胸整衣
    ka(A, 14, "R", 34)                                                  # 抚平衣襟
    kp(A, 30, -0.55, 1.45, -24); kh(A, 30, 0, 0); klean(A, 30, 0)
    ka(A, 30, "R", 12)
    kp(A, 42, -0.28, 2.28, -18); kh(A, 42, 0, -4)                       # 到门边
    ka(A, 42, "R", 62)                                                  # 手搭门把方向
    kp(A, 54, -0.28, 2.28, -18); kh(A, 54, 8, -2)                       # 停顿, 侧耳
    kp(A, 64, -0.78, 1.92, -12); kh(A, 64, 0, -6)                       # 拉门退开
    ka(A, 64, "R", 40, out=30)
    kp(A, 74, -0.82, 1.88, -8); klean(A, 74, 38); kh(A, 74, 0, -14)     # 深鞠躬
    ka(A, 74, "R", 6, out=55)                                           # 右臂迎宾展开
    kp(A, 94, -0.82, 1.88, -8); klean(A, 94, 38); kh(A, 94, 0, -14)     # 僵住
    kp(A, 104, -0.82, 1.88, -6); klean(A, 104, 14); kh(A, 104, 0, 2)    # 抬头看清
    kp(A, 116, -0.80, 1.90, -4); klean(A, 116, 2); kh(A, 116, 10, -10)  # 视线落小包裹
    ka(A, 116, "R", 8)
    kp(A, 132, -0.80, 1.90, -4); kh(A, 132, 4, -4); klean(A, 132, 3)
    ka(A, 132, "L", 30)                                                 # 花随臂垂
    klegs(A, 1, 0, 0); klegs(A, 132, 0, 0)
    # 花束垂下
    krot(bouquet, 1, -8, 0, 0); krot(bouquet, 104, -8, 0, 0)
    krot(bouquet, 122, -52, 0, 10); krot(bouquet, 132, -56, 0, 12)
    # 门: 关 -> 轻震 -> 开 108 度
    krot(door, 1, 0, 0, 0); krot(door, 44, 0, 0, 0)
    krot(door, 47, 0, 0, 2.5); krot(door, 50, 0, 0, 0); krot(door, 54, 0, 0, 0)
    krot(door, 68, 0, 0, 108); krot(door, 132, 0, 0, 108)
    # B: 门后等待 -> 抱箱进门 -> 探头 -> 示意小包裹
    kp(B, 1, 0.30, 3.85, 180); kh(B, 1, 0, -4)
    ka(B, 1, "L", 58); ka(B, 1, "R", 58); klean(B, 1, 4); klegs(B, 1, 0, 0)
    kp(B, 62, 0.30, 3.80, 180)
    kp(B, 78, 0.32, 3.02, 178); kh(B, 78, 0, -4)       # 箱子先进门, 脸被挡
    kp(B, 94, 0.32, 2.95, 176); kh(B, 94, -26, 0)      # 探头看鞠躬的人
    kp(B, 108, 0.34, 2.72, 172); kh(B, 108, -14, 0)
    ka(B, 108, "R", 58)
    kp(B, 120, 0.34, 2.62, 170); kh(B, 120, -8, -8)
    ka(B, 120, "R", 96)                                 # 抬手示意箱顶小包裹
    kp(B, 132, 0.34, 2.62, 170); kh(B, 132, -8, -6)
    ka(B, 132, "R", 92); ka(B, 132, "L", 58); klean(B, 132, 3); klegs(B, 132, 0, 0)

    cam1 = camera("CAM_S1_grand_prep", (-2.75, -2.35, 1.32), (0.05, 2.05, 1.12), 30)
    cam2 = camera("CAM_S2_doorknob_pause", (-1.55, 0.35, 1.52), (-0.05, 2.45, 1.18), 40)
    cam3 = camera("CAM_S3_bow_vs_box", (3.05, 0.15, 1.52), (-0.05, 2.45, 1.05), 30)
    cam4 = camera("CAM_S4_reveal_freeze", (0.05, -3.35, 1.68), (0.0, 2.25, 1.02), 28)
    cam5 = camera("CAM_S5_bouquet_droops", (-2.15, -0.55, 1.52), (-0.05, 2.30, 1.18), 38)

    # 旧方法: old1 门开人全对称朝镜头 / old2 并排近景
    krot(door, 201, 0, 0, 108); krot(door, 213, 0, 0, 108)
    kp(A, 201, -0.85, 1.95, 180); kh(A, 201, 0, 0); klean(A, 201, 0)
    ka(A, 201, "L", 48); ka(A, 201, "R", 10)
    kp(B, 201, 0.55, 2.35, 180); kh(B, 201, 0, 0); ka(B, 201, "L", 58); ka(B, 201, "R", 58)
    krot(bouquet, 201, -8, 0, 0)
    kp(A, 213, -0.55, 2.05, 180); kh(A, 213, 0, 0)
    kp(B, 213, 0.55, 2.05, 180); kh(B, 213, 0, 0)
    cam_o1 = camera("CAM_old1_all_revealed", (0, -3.35, 1.60), (0, 2.15, 1.05), 30)
    cam_o2 = camera("CAM_old2_side_by_side", (0, -0.35, 1.58), (0, 2.05, 1.22), 40)

    sc.frame_start, sc.frame_end = 1, 132
    stills = [("old1_all_revealed", cam_o1, 201), ("old2_side_by_side", cam_o2, 213),
              ("S1_grand_prep", cam1, 20), ("S2_doorknob_pause", cam2, 50),
              ("S3_bow_vs_box", cam3, 76), ("S4_reveal_freeze", cam4, 92),
              ("S5_bouquet_droops", cam5, 124)]
    ranges = [(cam1, 1, 30), (cam2, 31, 54), (cam3, 55, 78), (cam4, 79, 102), (cam5, 103, 132)]
    return stills, ranges

# =====================================================================
# 案例③ 动作动态
# =====================================================================
def envelope(name, parent, loc, rot):
    g = empty(name, loc, parent=parent)
    box(name + "_body", loc, (0.36, 0.025, 0.24), mat(name + "_red", (0.72, 0.06, 0.08), 0.55),
        rot=rot, parent=g)
    cyl(name + "_seal", (loc[0], loc[1] + 0.016, loc[2]), 0.055, 0.055, 0.012,
        mat(name + "_gold", (0.85, 0.65, 0.20), 0.4), rot=(D(90), 0, 0), parent=g)
    return g

def build_action():
    room((0.46, 0.44, 0.42), (0.70, 0.74, 0.72), back_y=3.0)
    box("WindowGlow", (-1.6, 2.97, 1.75), (2.2, 0.05, 1.3),
        mat("win", (0.75, 0.82, 0.85), 1.0, emit=(0.65, 0.75, 0.82), es=1.0))
    box("Whiteboard", (1.9, 2.97, 1.70), (1.9, 0.05, 1.25), mat("board", (0.90, 0.91, 0.90), 0.5))
    wood = mat("wood", (0.42, 0.30, 0.18), 0.8)
    # 长桌 (赛道分隔) x -1.35..1.35, y 0.32..1.48
    box("TableTop", (0, 0.90, 0.74), (2.7, 1.16, 0.06), wood)
    for dx, dy in ((-1.22, 0.45), (1.22, 0.45), (-1.22, 1.35), (1.22, 1.35)):
        box("TableLeg", (dx, dy, 0.36), (0.07, 0.07, 0.72), wood)
    box("Papers", (0.55, 1.05, 0.785), (0.55, 0.40, 0.03), mat("paper", (0.92, 0.92, 0.90), 0.9),
        rot=(0, 0, D(12)))
    cyl("Mug", (-0.35, 1.22, 0.84), 0.05, 0.055, 0.14, mat("mug", (0.15, 0.35, 0.65), 0.5))
    box("Laptop", (1.0, 0.70, 0.80), (0.38, 0.28, 0.04), mat("laptop", (0.25, 0.25, 0.28), 0.5))
    # 椅子: 远侧两把 + 近侧西端障碍椅
    chair_m = mat("chair", (0.20, 0.32, 0.45), 0.85)
    for x, y, yaw in ((-0.7, 1.78, 180), (0.75, 1.78, 180)):
        g = empty("Chair", (x, y, 0))
        box("ChairSeat", (x, y, 0.46), (0.46, 0.44, 0.05), chair_m, parent=g)
        box("ChairBack", (x, y + 0.22, 0.82), (0.46, 0.05, 0.68), chair_m, parent=g)
        g.rotation_euler = (0, 0, D(yaw))
    obs = empty("ObstacleChair", (-1.28, -0.48, 0))
    box("ObsSeat", (-1.28, -0.48, 0.46), (0.46, 0.44, 0.05), chair_m, parent=obs)
    box("ObsBack", (-1.28, -0.70, 0.82), (0.46, 0.05, 0.68), chair_m, parent=obs)
    obs.rotation_euler = (0, 0, D(28))
    # 书架东墙
    box("Shelf", (3.55, 1.6, 1.05), (0.35, 1.6, 2.1), wood)
    base_lights()

    A = person("A_blue_chaser", (0.10, 0.28, 0.62), (0.12, 0.13, 0.18), hair="ponytail")
    B = person("B_orange_thief", (0.80, 0.38, 0.08), (0.15, 0.15, 0.16),
               hair="short", cap_c=(0.75, 0.12, 0.12))
    env_table = envelope("EnvTable", None, (-0.95, 0.62, 0.80), (D(90), 0, D(15)))
    env_b = envelope("EnvB", B["armR"], (0.26, 0.10, 0.74), (D(65), 0, D(-10)))
    env_a = envelope("EnvA", A["armR"], (0.26, 0.10, 0.74), (D(65), 0, D(-10)))
    kvis(env_table, 1, True); kvis(env_table, 11, True); kvis(env_table, 12, False)
    kvis(env_b, 1, False); kvis(env_b, 11, False); kvis(env_b, 12, True)
    kvis(env_b, 91, True); kvis(env_b, 92, False)
    kvis(env_a, 1, False); kvis(env_a, 91, False); kvis(env_a, 92, True)
    kvis(env_table, 201, True); kvis(env_b, 201, False); kvis(env_a, 201, False)

    # --- 动画 S1 f1-24 抢包向东 / S2 f25-48 跟拍东行绕东端 / S3 f49-78 全景西行折返
    #          S4 f79-102 西端绊椅夺回 / S5 f103-120 举包停顿
    # B 路径: (-1.60,0.45) 抓包 -> 近侧东行 -> 东端北绕 -> 远侧西行 -> 西端南绕被抓
    kp(B, 1, -1.62, 0.42, -55); kh(B, 1, 0, -10); klean(B, 1, 8)
    ka(B, 1, "R", 30); ka(B, 1, "L", 6); klegs(B, 1, 0, 0)
    kp(B, 10, -1.50, 0.48, -70); ka(B, 10, "R", 72)          # 探手抓包
    kp(B, 16, -1.05, 0.02, -88); klean(B, 16, 14); ka(B, 16, "R", 58)  # 攥包贴胸逃
    kp(B, 24, -0.15, -0.08, -90)
    kp(B, 36, 0.95, -0.08, -90)
    kp(B, 44, 1.72, 0.30, -55)
    kp(B, 52, 1.85, 1.15, -8)                                 # 绕东端向北
    kp(B, 58, 1.55, 1.92, 62)
    kp(B, 68, 0.45, 2.00, 90)                                 # 远侧西行
    kp(B, 78, -0.75, 2.00, 90)
    kp(B, 86, -1.62, 1.85, 118)
    kp(B, 92, -1.88, 1.05, 168); klean(B, 92, 20)             # 西端南绕, 绊椅前倾
    kp(B, 98, -1.72, 0.55, 178); klean(B, 98, 6)
    kp(B, 106, -1.68, 0.42, 182); kh(B, 106, 0, -4)
    ka(B, 106, "L", 138, out=18); ka(B, 106, "R", 138, out=18)  # 举手投降
    kp(B, 120, -1.68, 0.42, 182); kh(B, 120, 0, -2); klean(B, 120, 3)
    ka(B, 120, "L", 132, out=20); ka(B, 120, "R", 132, out=20)
    kh(B, 16, 0, -2); kh(B, 92, 0, -12); kh(B, 98, 0, 0)
    swing(B, 14, 90, amp=28, arm_amp=22, skip_arm="R")
    ka(B, 14, "R", 58); ka(B, 90, "R", 58); ka(B, 98, "R", 70)
    klegs(B, 96, 6, -6); klegs(B, 104, 0, 0); klegs(B, 120, 0, 0)
    # A 路径: 远侧西 (-1.15,2.0) -> 远侧东行切角 -> 东端南绕 -> 近侧西行 -> 西端扑抓
    kp(A, 1, -1.18, 2.02, 128); kh(A, 1, 0, -8); klean(A, 1, 6)
    ka(A, 1, "R", 46); ka(A, 1, "L", 20); klegs(A, 1, 0, 0)   # 伸手护包
    kp(A, 12, -1.12, 2.00, 96); ka(A, 12, "R", 30); klean(A, 12, 10)  # 包被抢, 反应
    kp(A, 24, -0.55, 2.00, -88)
    kp(A, 36, 0.55, 2.00, -90)
    kp(A, 46, 1.42, 1.92, -68)
    kp(A, 56, 1.95, 1.05, -178)                               # 东端南绕 (比 B 晚半拍)
    kp(A, 64, 1.70, 0.05, 92)
    kp(A, 74, 0.65, -0.10, 90)                                # 近侧西行
    kp(A, 84, -0.55, -0.10, 90)
    kp(A, 92, -1.30, 0.18, 128); klean(A, 92, 22)             # 扑抓攥包的手
    ka(A, 92, "R", 88)
    kp(A, 100, -1.18, 0.05, 150); klean(A, 100, 8)
    ka(A, 100, "R", 120)                                      # 举包
    kp(A, 108, -1.12, 0.02, 168); kh(A, 108, 0, 4); klean(A, 108, 2)
    ka(A, 108, "R", 152, out=8); ka(A, 108, "L", 24, out=26)  # 举包确认
    kp(A, 120, -1.12, 0.02, 168); kh(A, 120, 0, 2)
    ka(A, 120, "R", 148, out=8); ka(A, 120, "L", 18, out=24)
    kh(A, 24, 0, 0); kh(A, 92, 0, -10)
    swing(A, 16, 90, amp=28, arm_amp=24)
    ka(A, 92, "R", 88); ka(A, 92, "L", 30)
    klegs(A, 96, 8, -8); klegs(A, 104, 0, 0); klegs(A, 120, 0, 0)

    cam1 = camera("CAM_S1_snatch", (-3.05, -2.45, 1.62), (-0.85, 0.95, 0.98), 30)
    cam2 = camera("CAM_S2_tracking_east", (-0.85, -3.15, 1.48), (0.0, 0.75, 0.98), 32)
    kcam(cam2, 25, (-0.85, -3.15, 1.48), (-0.05, 0.75, 0.98))
    kcam(cam2, 48, (1.35, -3.05, 1.48), (1.80, 1.05, 0.98))
    cam3 = camera("CAM_S3_wide_reverse", (0, -3.95, 1.95), (0, 1.05, 0.92), 26)
    cam4 = camera("CAM_S4_west_grab", (-3.15, -1.85, 1.52), (-1.55, 0.75, 0.98), 34)
    cam5 = camera("CAM_S5_hold_up", (0.35, -3.60, 1.70), (-1.35, 0.30, 1.30), 38)
    kcam(cam5, 103, (0.35, -3.60, 1.70), (-1.35, 0.30, 1.30))
    kcam(cam5, 120, (0.05, -3.05, 1.66), (-1.38, 0.30, 1.32))

    # 旧方法: old1 高机位大全景棋子 / old2 正面静止被桌挡
    kp(A, 201, -0.85, 2.0, 180); kh(A, 201, 0, 0); klean(A, 201, 0)
    ka(A, 201, "L", 6); ka(A, 201, "R", 6); klegs(A, 201, 0, 0)
    kp(B, 201, 0.85, -0.05, 180); kh(B, 201, 0, 0); klean(B, 201, 0)
    ka(B, 201, "L", 6); ka(B, 201, "R", 6); klegs(B, 201, 0, 0)
    kp(A, 213, -0.55, 0.95, 180); kh(A, 213, 0, 0)
    kp(B, 213, 0.55, 0.95, 180); kh(B, 213, 0, 0)
    cam_o1 = camera("CAM_old1_high_wide", (0, -4.6, 4.4), (0, 1.0, 0.6), 28)
    cam_o2 = camera("CAM_old2_front_static", (0, -3.45, 1.52), (0, 0.95, 1.0), 32)

    sc.frame_start, sc.frame_end = 1, 120
    stills = [("old1_high_wide", cam_o1, 201), ("old2_front_static", cam_o2, 213),
              ("S1_snatch", cam1, 13), ("S2_tracking_east", cam2, 40),
              ("S3_wide_reverse", cam3, 70), ("S4_west_grab", cam4, 93),
              ("S5_hold_up", cam5, 114)]
    ranges = [(cam1, 1, 24), (cam2, 25, 48), (cam3, 49, 78), (cam4, 79, 102), (cam5, 103, 120)]
    return stills, ranges

BUILDERS = {"emotion": build_emotion, "comedy": build_comedy, "action": build_action}
stills, ranges = BUILDERS[CASE]()

def render_one(cam, frame, path, res, samples):
    sc.camera = cam
    sc.frame_set(frame)
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.cycles.samples = samples
    sc.render.filepath = path
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"RENDERED {path} frame={frame} {time.time() - t0:.1f}s", flush=True)

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "scene.blend"))
print("SAVED blend", flush=True)

if MODE in ("stills", "all"):
    for name, cam, f in stills:
        render_one(cam, f, os.path.join(OUT, "stills", f"{name}.png"), (1280, 720), 32)
if MODE in ("frames", "all"):
    for cam, f0, f1 in ranges:
        for f in range(f0, f1 + 1):
            render_one(cam, f, os.path.join(OUT, "frames", f"f{f:04d}.png"), (640, 360), 12)
print("ALL_DONE", CASE, MODE, flush=True)
