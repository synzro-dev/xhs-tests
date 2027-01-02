# 《门后的声音》玄关五镜 Blender 预演
# 镜序以锁定剧本为准: S1暗光回头敲击灯亮 / S2身后跟推敲击2.0s停 / S3推门屋内无人窗帘水杯
# S4墙印空相框水渍脚印低头 / S5身后灯亮猛回头切黑
# 轴线: 林晚-门 (走廊纵轴 x~-0.2), 全部机位在轴线东侧(+X), 不越轴.
# 渲染: Cycles CPU (零显存, 留6GB+不动常驻服务)
import bpy, math, os, sys, json, time
from mathutils import Vector

argv = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
OUT = argv[0] if argv else r"D:\muse-3d\blender-demo\suspense-previz\output"
MODE = argv[1] if len(argv) > 1 else "all"   # stills | frames | all | test
os.makedirs(OUT, exist_ok=True)
os.makedirs(os.path.join(OUT, "frames"), exist_ok=True)
os.makedirs(os.path.join(OUT, "turn_frames"), exist_ok=True)
D = math.radians

def mat(name, color, rough=0.85, emit=None, emit_strength=2.0, metallic=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metallic
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = emit_strength
    return m

def box(name, loc, dims, material, rot=(0,0,0), parent=None):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if material: o.data.materials.append(material)
    if parent: parent_to(o, parent)
    return o

def cyl(name, loc, r1, r2, depth, material, rot=(0,0,0), parent=None):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot, vertices=24)
    o = bpy.context.object; o.name = name
    bpy.ops.object.shade_smooth()
    if material: o.data.materials.append(material)
    if parent: parent_to(o, parent)
    return o

def sph(name, loc, r, material, scale=(1,1,1), parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=24, ring_count=16)
    o = bpy.context.object; o.name = name; o.scale = scale
    bpy.ops.object.shade_smooth()
    if material: o.data.materials.append(material)
    if parent: parent_to(o, parent)
    return o

def parent_to(o, parent):
    bpy.context.view_layer.update()
    o.parent = parent
    o.matrix_parent_inverse = parent.matrix_world.inverted()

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
sc.frame_start, sc.frame_end = 1, 168
sc.view_settings.view_transform = 'Filmic'
sc.view_settings.look = 'Medium Contrast'
world = bpy.data.worlds.new("World"); sc.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.015, 0.03, 0.04, 1)   # 冷青灰
bg.inputs[1].default_value = 0.30

# ---------- materials ----------
M = {
 "corr_wall": mat("corr_wall", (0.32, 0.38, 0.34)),          # 灰绿旧漆
 "corr_wall_low": mat("corr_wall_low", (0.16, 0.20, 0.18)),
 "room_wall": mat("room_wall", (0.34, 0.37, 0.35)),
 "cement": mat("cement", (0.20, 0.21, 0.21), 0.95),
 "wood_floor": mat("wood_floor", (0.19, 0.13, 0.08), 0.8),
 "door": mat("door", (0.30, 0.18, 0.10), 0.75),
 "door_frame": mat("door_frame", (0.20, 0.12, 0.07)),
 "ceiling": mat("ceiling", (0.30, 0.32, 0.31)),
 "mark": mat("wall_mark", (0.47, 0.46, 0.40)),               # 浅色矩形印
 "frame": mat("empty_frame", (0.35, 0.24, 0.12)),
 "frame_inner": mat("frame_inner", (0.10, 0.10, 0.09)),
 "wet": mat("wet_footprint", (0.02, 0.035, 0.05), 0.25),     # 水渍深色反光
 "table": mat("table", (0.34, 0.22, 0.13)),
 "cup": mat("cup", (0.75, 0.78, 0.80), 0.4),
 "curtain": mat("curtain", (0.34, 0.42, 0.46), 0.95, emit=(0.14, 0.22, 0.28), emit_strength=0.3),
 "coat": mat("linwan_coat_deep_blue", (0.015, 0.04, 0.13), 0.9),
 "coat_dark": mat("coat_belt", (0.02, 0.04, 0.13)),
 "turtleneck": mat("turtleneck_grey", (0.55, 0.56, 0.57)),
 "pants": mat("pants_dark", (0.07, 0.07, 0.09)),
 "boot": mat("boot", (0.05, 0.04, 0.04), 0.6),
 "skin": mat("skin", (0.80, 0.58, 0.44), 0.65),
 "hair": mat("hair_black", (0.03, 0.025, 0.02), 0.7),
 "eye": mat("eye", (0.01, 0.01, 0.01), 0.3),
 "metal": mat("key_metal", (0.7, 0.7, 0.72), 0.35, metallic=0.9),
 "lamp_fixture": mat("lamp_fixture", (0.8, 0.85, 0.85), 0.5, emit=(0.65, 0.8, 0.85), emit_strength=1.2),
 "warm_glow": mat("warm_glow", (1.0, 0.62, 0.25), 1.0, emit=(1.0, 0.55, 0.18), emit_strength=3.0),
}

# ---------- architecture ----------
# 坐标: 走廊 y -6..0 (宽 x -1.2..1.2), 门墙 y=0, 屋内 y 0..5 (宽 x -2.4..2.4), 层高 2.7
# 门洞 x -0.8..0.1 (宽0.9, 偏左), 铰链 x=-0.8, 向屋内开
box("CorrFloor", (0, -3, -0.05), (2.4, 6.0, 0.1), M["cement"])
box("RoomFloor", (0, 2.5, -0.05), (4.8, 5.0, 0.1), M["wood_floor"])
box("CorrCeiling", (0, -3, 2.75), (2.4, 6.0, 0.1), M["ceiling"])
box("RoomCeiling", (0, 2.5, 2.75), (4.8, 5.0, 0.1), M["ceiling"])
box("CorrWallW", (-1.28, -3, 1.35), (0.16, 6.0, 2.7), M["corr_wall"])
box("CorrWallE", (1.28, -3, 1.35), (0.16, 6.0, 2.7), M["corr_wall"])
box("CorrWallW_low", (-1.19, -3, 0.45), (0.02, 6.0, 0.9), M["corr_wall_low"])
box("CorrWallE_low", (1.19, -3, 0.45), (0.02, 6.0, 0.9), M["corr_wall_low"])
box("CorrEndWall", (0, -6.08, 1.35), (2.72, 0.16, 2.7), M["corr_wall"])
# 走廊两侧闭门 (纵深参照)
for i, y in enumerate((-4.9,)):
    box(f"CorrSideDoorW{i}", (-1.18, y, 1.05), (0.05, 0.92, 2.1), M["door_frame"])
for i, y in enumerate((-3.9, -5.7)):
    box(f"CorrSideDoorE{i}", (1.18, y, 1.05), (0.05, 0.92, 2.1), M["door_frame"])
# 门墙 (y=0) 三段: 左 x-2.4..-0.8 / 右 x0.1..2.4 / 门楣
box("DoorWallL", (-1.6, 0, 1.35), (1.6, 0.16, 2.7), M["room_wall"])
box("DoorWallR", (1.25, 0, 1.35), (2.3, 0.16, 2.7), M["room_wall"])
box("DoorLintel", (-0.35, 0, 2.4), (0.9, 0.16, 0.6), M["room_wall"])
box("DoorFrameL", (-0.82, 0, 1.05), (0.07, 0.22, 2.1), M["door_frame"])
box("DoorFrameR", (0.12, 0, 1.05), (0.07, 0.22, 2.1), M["door_frame"])
box("DoorFrameTop", (-0.35, 0, 2.12), (1.0, 0.22, 0.07), M["door_frame"])
# 屋内墙
box("RoomWallW", (-2.48, 2.5, 1.35), (0.16, 5.0, 2.7), M["room_wall"])
box("RoomWallE", (2.48, 2.5, 1.35), (0.16, 5.0, 2.7), M["room_wall"])
box("RoomWallFar", (0, 5.08, 1.35), (5.12, 0.16, 2.7), M["room_wall"])

# 半开门: 铰链组, 初始开 38 度向屋内
door_pivot = empty("DoorPivot_hinge_x-0.8", (-0.8, 0, 0))
box("DoorPanel_halfopen", (-0.35, 0, 1.05), (0.88, 0.05, 2.08), M["door"], parent=door_pivot)
box("DoorPanelInset", (-0.35, -0.035, 1.35), (0.62, 0.02, 0.95), M["door_frame"], parent=door_pivot)
sph("DoorKnob", (0.0, -0.07, 1.02), 0.035, M["metal"], parent=door_pivot)
door_pivot.rotation_euler = (0, 0, D(38))

# 墙印 + 倾斜空相框 (门内侧墙, y=0.08 面朝屋内)
box("WallMark_light_rect", (0.95, 0.09, 1.58), (0.56, 0.02, 0.72), M["mark"])
frame_grp = empty("EmptyFrame_tilted", (1.62, 0.10, 1.52))
box("FrameInner_empty", (1.62, 0.095, 1.52), (0.40, 0.015, 0.52), M["frame_inner"], parent=frame_grp)
for nm, loc, dims in [("FrameTop", (1.62, 0.11, 1.80), (0.48, 0.03, 0.05)),
                      ("FrameBot", (1.62, 0.11, 1.24), (0.48, 0.03, 0.05)),
                      ("FrameL", (1.40, 0.11, 1.52), (0.05, 0.03, 0.60)),
                      ("FrameR", (1.84, 0.11, 1.52), (0.05, 0.03, 0.60))]:
    box(nm, loc, dims, M["frame"], parent=frame_grp)
frame_grp.rotation_euler = (0, 0, D(-9))   # 倾斜

# 水渍脚印: 屋内朝向门口 (-Y), 左右交替
# 脚印 v8: 单一鞋底轮廓网格 (脚跟圆/足弓收窄/前掌宽/脚尖收), 脚尖朝 -Y 门口, 左右镜像交替
def footprint(name, x, y, side):
    # 轮廓点 (u=横向, v=纵向; v负=脚尖朝门口, v正=脚跟朝屋内), 长0.27m
    outline = [(0.000,-0.135),(0.032,-0.128),(0.048,-0.105),(0.052,-0.070),(0.046,-0.030),
               (0.030,0.010),(0.026,0.055),(0.034,0.100),(0.030,0.128),(0.000,0.138),
               (-0.030,0.128),(-0.036,0.095),(-0.030,0.045),(-0.038,0.000),(-0.050,-0.045),
               (-0.052,-0.085),(-0.040,-0.118)]
    if side == "R":
        outline = [(-u, v) for u, v in outline]
    verts = [(x+u, y+v, 0.008) for u, v in outline] + [(x, y, 0.008)]
    faces = [(len(outline), i, (i+1) % len(outline)) for i in range(len(outline))]
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    o.data.materials.append(M["wet"])
    o.rotation_euler = (0, 0, D(6 if side == "L" else -6))
    # 脚趾分离印 (脚尖前方三点, 强化方向)
    inner = -1 if side == "L" else 1
    for j, (du, dv, sc) in enumerate([(inner*0.030,-0.158,0.030),(-inner*0.004,-0.162,0.024),(-inner*0.034,-0.150,0.019)]):
        sph(f"{name}_toe{j+1}", (x+du, y+dv, 0.008), 0.5, M["wet"], scale=(sc*2, sc*2.4, 0.016))
    return o
prints = [(0.72, 2.42), (0.50, 2.04), (0.62, 1.64), (0.40, 1.24), (0.44, 0.84), (0.20, 0.46)]
for i, (x, y) in enumerate(prints):
    footprint(f"WetFootprint{i+1}_{'L' if i%2==0 else 'R'}_toe_to_door", x, y, "L" if i % 2 == 0 else "R")

# 桌 + 水杯 (S3, 不触碰)
box("TableTop", (-1.55, 3.15, 0.74), (0.70, 1.25, 0.05), M["table"])
for dx, dy in ((-0.26, -0.52), (0.26, -0.52), (-0.26, 0.52), (0.26, 0.52)):
    box("TableLeg", (-1.55 + dx, 3.15 + dy, 0.36), (0.06, 0.06, 0.72), M["table"])
cyl("WaterCup", (-1.32, 2.72, 0.83), 0.045, 0.053, 0.13, M["cup"])
cyl("WaterSurface", (-1.32, 2.72, 0.89), 0.047, 0.047, 0.005,
    mat("water", (0.35, 0.45, 0.5), 0.1))
box("ChairSeat", (-0.95, 3.75, 0.45), (0.42, 0.44, 0.05), M["table"])
box("ChairBack", (-0.73, 3.75, 0.78), (0.05, 0.44, 0.62), M["table"])

# 窗 + 窗帘 (西墙, S3 微动靠关键帧小幅摆动)
box("WindowGlow", (-2.38, 2.9, 1.65), (0.04, 1.35, 1.55),
    mat("window_cool", (0.30, 0.42, 0.50), 1.0, emit=(0.25, 0.38, 0.48), emit_strength=0.8))
bpy.ops.mesh.primitive_grid_add(x_subdivisions=24, y_subdivisions=8, size=1.0,
                                location=(-2.30, 2.9, 1.62), rotation=(0, D(90), 0))
curtain = bpy.context.object; curtain.name = "Curtain"
curtain.scale = (1.75, 1.30, 1.0)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
for v in curtain.data.vertices:
    v.co.z += 0.016 * math.sin(v.co.y * 34.0)
curtain.data.materials.append(M["curtain"])
bpy.context.view_layer.objects.active = curtain
bpy.ops.object.shade_smooth()
box("CurtainRod", (-2.28, 2.9, 2.52), (0.04, 1.55, 0.04), M["metal"])

# 玄关鞋柜 (屋内门边, 交代玄关)
box("ShoeCabinet", (-1.75, 0.45, 0.5), (1.0, 0.38, 1.0), M["table"])
box("ShoeCabinetTop", (-1.75, 0.45, 1.02), (1.04, 0.42, 0.04), M["door_frame"])

# 声控灯灯具 (走廊顶)
cyl("VoiceLampFixture", (0, -3.2, 2.66), 0.16, 0.16, 0.05, M["lamp_fixture"])
cyl("RoomLampFixture", (0.3, 2.6, 2.66), 0.16, 0.16, 0.05, M["lamp_fixture"])

# ---------- 林晚占位人物 (身份冻结登记) ----------
linwan = empty("LinWan_placeholder", (0, 0, 0))
linwan["identity_freeze"] = json.dumps({
    "person_id": "LinWan", "role": "女主30岁",
    "immutable": {"coat": "深蓝风衣长至膝下腰带系紧", "coat_color_rgb": [0.03, 0.07, 0.22],
                  "inner": "浅灰高领", "pants": "深色长裤", "boots": "平底短靴",
                  "hair": "低马尾", "height_m": 1.65,
                  "prop_anchor": "右手钥匙串全程不换手", "no_jewelry": True},
    "mutable": ["position", "facing", "head_yaw_pitch", "pose"],
    "source": "G2_VISUAL_PACKAGE_v2 + SCRIPT_LOCKED v2"}, ensure_ascii=False)
# 风衣主体 (锥形长至膝下) + 腰带 + 领口
cyl("Coat_deep_blue", (0, 0, 0.92), 0.235, 0.155, 1.0, M["coat"], parent=linwan)
cyl("CoatBelt", (0, 0, 1.04), 0.185, 0.185, 0.07, M["coat_dark"], parent=linwan)
cyl("CoatCollar", (0, 0, 1.40), 0.115, 0.135, 0.10, M["coat"], parent=linwan)
cyl("Turtleneck", (0, 0, 1.44), 0.075, 0.075, 0.12, M["turtleneck"], parent=linwan)
# 腿 + 靴
for sx, nm in ((-0.095, "L"), (0.095, "R")):
    cyl(f"Leg{nm}", (sx, 0, 0.30), 0.062, 0.072, 0.52, M["pants"], parent=linwan)
    box(f"Boot{nm}", (sx, 0.045, 0.045), (0.10, 0.26, 0.09), M["boot"], parent=linwan)
# 手臂: 右臂(+X)下垂握钥匙, 左臂微弯
sph("ShoulderR", (0.165, 0, 1.37), 0.075, M["coat"], parent=linwan)
sph("ShoulderL", (-0.165, 0, 1.37), 0.075, M["coat"], parent=linwan)
cyl("ArmR", (0.215, 0.01, 1.08), 0.038, 0.048, 0.58, M["coat"], rot=(D(4), D(7), 0), parent=linwan)
cyl("ArmL", (-0.215, 0.03, 1.08), 0.038, 0.048, 0.58, M["coat"], rot=(D(-8), D(-7), 0), parent=linwan)
sph("HandR", (0.255, 0.03, 0.775), 0.042, M["skin"], parent=linwan)
sph("HandL", (-0.255, 0.075, 0.79), 0.042, M["skin"], parent=linwan)
# 右手钥匙串
bpy.ops.mesh.primitive_torus_add(major_radius=0.034, minor_radius=0.006,
                                 location=(0.265, 0.035, 0.715), rotation=(D(15), 0, 0))
ring = bpy.context.object; ring.name = "KeyRing_right_hand"
ring.data.materials.append(M["metal"]); parent_to(ring, linwan)
box("Key1", (0.255, 0.035, 0.645), (0.018, 0.006, 0.075), M["metal"], rot=(0, D(8), 0), parent=linwan)
box("Key2", (0.278, 0.035, 0.65), (0.018, 0.006, 0.065), M["metal"], rot=(0, D(-10), 0), parent=linwan)
# 头组 (可转头/低头): 脸朝 +Y
head = empty("LinWan_HeadPivot", (0, 0, 1.48), parent=linwan)
sph("Head", (0, 0, 1.585), 0.104, M["skin"], scale=(0.92, 0.98, 1.08), parent=head)
sph("HairCap", (0, -0.030, 1.618), 0.108, M["hair"], scale=(0.96, 1.0, 1.05), parent=head)
sph("FaceFront", (0, 0.036, 1.575), 0.091, M["skin"], scale=(0.88, 0.82, 1.02), parent=head)
for sx in (-0.038, 0.038):
    sph("Eye", (sx, 0.108, 1.60), 0.011, M["eye"], parent=head)
sph("Nose", (0, 0.115, 1.565), 0.016, M["skin"], parent=head)
# 低马尾: 后脑低处垂下
cyl("LowPonytail", (0, -0.135, 1.40), 0.024, 0.036, 0.34, M["hair"], rot=(D(14), 0, 0), parent=head)
sph("PonytailTie", (0, -0.115, 1.555), 0.038, M["hair"], parent=head)

# ---------- 灯光 ----------
def light(name, typ, loc, color, energy, target=None, size=1.0):
    ld = bpy.data.lights.new(name, typ)
    ld.color = color; ld.energy = energy
    if typ == 'AREA':
        ld.shape = 'RECTANGLE'; ld.size = size; ld.size_y = size
    o = bpy.data.objects.new(name, ld)
    bpy.context.collection.objects.link(o); o.location = loc
    if target: look_at(o, target)
    return o

# 走廊声控灯 冷青灰 (动画: S1暗->亮, S5亮->闪烁熄灭)
voice = light("VoiceLamp_corridor_cold", 'POINT', (0, -3.2, 2.5), (0.62, 0.78, 0.85), 3)
voice.data.shadow_soft_size = 0.25
# 门缝暖黄: 屋内暖光源 + 朝走廊的暖色面光 (唯一暖源)
warm_room = light("WarmRoomLight", 'POINT', (-0.6, 1.3, 2.25), (1.0, 0.60, 0.26), 11)
warm_room.data.shadow_soft_size = 0.3
warm_spill = light("WarmDoorGapSpill", 'AREA', (-0.25, 0.30, 1.20), (1.0, 0.58, 0.22), 62,
                   target=(0.0, -1.8, 0.0), size=0.5)
# 屋内冷窗光 + 微弱冷填充 (肤色不暖化: 人物主光偏冷)
window_light = light("WindowCoolLight", 'AREA', (-2.15, 2.9, 1.65), (0.55, 0.70, 0.85), 48,
                     target=(0.6, 2.2, 1.0), size=1.4)
room_fill = light("RoomColdFill", 'POINT', (1.6, 3.4, 2.45), (0.60, 0.72, 0.82), 6)
corr_fill = light("CorrColdFill", 'POINT', (0.7, -5.2, 2.4), (0.55, 0.70, 0.82), 3)

# ---------- 机位 (全在轴线东侧) ----------
def camera(name, loc, target, lens):
    cd = bpy.data.cameras.new(name); cd.lens = lens
    cd.clip_start, cd.clip_end = 0.05, 60
    o = bpy.data.objects.new(name, cd)
    bpy.context.collection.objects.link(o); o.location = loc; look_at(o, target)
    return o

cam1 = camera("CAM_S1_corridor_close", (0.72, -5.05, 1.62), (0.02, -3.15, 1.32), 32)
cam2 = camera("CAM_S2_follow_push", (0.42, -4.85, 1.62), (0.05, -2.6, 1.30), 30)
cam3 = camera("CAM_S3_interior_wide", (2.12, 4.25, 1.78), (-0.85, 0.15, 1.05), 24)
cam4 = camera("CAM_S4_low_footprints", (2.12, 3.22, 0.72), (0.10, 0.40, 0.82), 24)
cam5 = camera("CAM_S5_door_and_her", (2.08, 3.05, 1.66), (-0.15, 0.35, 1.20), 28)

# ---------- 动画 ----------
# 站位: A走廊(0.25,-3.4) -> B门前(-0.02,-0.92) -> C屋内(0.05,0.95) -> D墙印前(0.55,1.45)
# 朝向角: 0=+Y朝门/屋内深处, 180=朝走廊南
def key_person(f, loc, yaw_deg, bob=0.0):
    linwan.location = (loc[0], loc[1], bob)
    linwan.rotation_euler = (0, 0, D(yaw_deg))
    linwan.keyframe_insert("location", frame=f)
    linwan.keyframe_insert("rotation_euler", frame=f)

def key_head(f, yaw_deg, pitch_deg):
    head.rotation_euler = (D(pitch_deg), 0, D(yaw_deg))
    head.keyframe_insert("rotation_euler", frame=f)

def key_light(obj, f, energy):
    obj.data.energy = energy
    obj.data.keyframe_insert("energy", frame=f)

# S1 f1-30: 暗光朝门 -> 敲击回头(头+身微转) -> 灯亮
key_person(1, (0.25, -3.4), 0); key_head(1, 0, 0)
key_person(6, (0.25, -3.4), 0); key_head(6, 0, 0)
key_person(14, (0.25, -3.4), -148); key_head(14, -16, -2)  # 惊恐回头看向走廊南端(空,镜头侧)
key_person(30, (0.25, -3.4), -148); key_head(30, -16, -2)
key_light(voice, 1, 2.5); key_light(voice, 15, 2.5); key_light(voice, 17, 38); key_light(voice, 30, 38)
# S2 f31-78: 转回朝门, 走两步停顿再走, 门前停住 (敲击 f55=入镜2.0s停, 仅登记)
key_person(31, (0.25, -3.4), -148); key_head(31, -16, -2)
key_person(34, (0.25, -3.38), -112, 0.006); key_head(34, -12, -1)   # 转身中: 侧脸
key_person(37, (0.24, -3.32), -78, 0.012); key_head(37, -8, 0)      # 转身中: 四分之三背
key_person(40, (0.23, -3.22), -52, 0.018); key_head(40, -6, 0)
key_person(43, (0.21, -3.02), -22, 0.010); key_head(43, -3, 0)
key_person(46, (0.19, -2.85), 6, 0.0); key_head(46, 0, 0)
key_person(50, (0.16, -2.55), 2, 0.0); key_head(50, 0, 0)
key_person(56, (0.14, -2.45), 2, 0.0)                      # 敲击停, 肩背绷紧停顿
key_person(68, (0.02, -1.35), 4, 0.018)
key_person(78, (-0.02, -0.92), 4, 0.0); key_head(78, 6, 2)
key_light(voice, 78, 38)
# S2 机位跟推: 身后齐肩 -> 推进一个身位+
def key_cam2(f, loc, target):
    cam2.location = loc; look_at(cam2, target)
    cam2.keyframe_insert("location", frame=f)
    cam2.keyframe_insert("rotation_euler", frame=f)
key_cam2(31, (0.72, -5.35, 1.66), (-0.28, -2.2, 1.25))
key_cam2(56, (0.64, -4.45, 1.63), (-0.34, -1.3, 1.22))
key_cam2(78, (0.56, -3.35, 1.60), (-0.40, -0.35, 1.20))
# S3 f79-108: 推门(38->80度) 入屋, 环视, 低声有人吗
key_person(79, (-0.02, -0.92), 4); key_head(79, 6, 2)
key_person(90, (-0.05, -0.25), 2, 0.015); key_head(90, 12, 0)
key_person(98, (0.02, 0.62), 16, 0.008); key_head(98, 34, 2)        # 视线落点: 窗帘(西墙)
key_person(103, (0.06, 0.85), 14, 0.0); key_head(103, 28, -4)       # 扫向水杯
key_person(108, (0.08, 0.95), 12, 0.0); key_head(108, 26, -13)       # 盯水杯, 不看镜头
door_pivot.rotation_euler = (0, 0, D(38)); door_pivot.keyframe_insert("rotation_euler", frame=79)
door_pivot.rotation_euler = (0, 0, D(80)); door_pivot.keyframe_insert("rotation_euler", frame=92)
door_pivot.rotation_euler = (0, 0, D(80)); door_pivot.keyframe_insert("rotation_euler", frame=168)
# 窗帘微动
curtain.rotation_euler = (0, D(90), 0); curtain.keyframe_insert("rotation_euler", frame=79)
curtain.rotation_euler = (D(1.6), D(90), 0); curtain.keyframe_insert("rotation_euler", frame=96)
curtain.rotation_euler = (0, D(90), 0); curtain.keyframe_insert("rotation_euler", frame=112)
# S4 f109-138: 转身欲走 -> 视线扫墙印/空相框 -> 低头看脚印停住
key_person(109, (0.08, 0.95), 12); key_head(109, 26, -13)
key_person(118, (0.42, 1.28), -128, 0.012); key_head(118, -20, -4)
key_person(126, (0.55, 1.45), -152, 0.0); key_head(126, -8, -10)    # 看墙印方向
key_person(138, (0.55, 1.45), -152, 0.0); key_head(138, 4, -34)     # 低头看脚印
# S5 f139-168: 身后走廊灯亮 -> 猛回头看门 -> 头顶灯闪烁熄灭切黑
key_person(139, (0.55, 1.45), -152); key_head(139, 4, -34)
key_person(146, (0.55, 1.45), -168); key_head(146, -28, -2)          # 猛回头朝门缝
key_person(168, (0.55, 1.45), -168); key_head(168, -28, -2)
key_light(voice, 108, 14); key_light(voice, 140, 14)                # 屋内段走廊灯渐暗
key_light(voice, 142, 65); key_light(voice, 156, 65)                # S5 身后灯亮
key_light(voice, 158, 8); key_light(voice, 160, 48); key_light(voice, 162, 5)
key_light(voice, 164, 30); key_light(voice, 166, 0); key_light(voice, 168, 0)
key_light(warm_room, 156, 11); key_light(warm_room, 166, 2); key_light(warm_room, 168, 0.4)
key_light(warm_spill, 156, 62); key_light(warm_spill, 166, 3); key_light(warm_spill, 168, 0.5)

# ---------- 渲染 ----------
SHOTS = [("S1", cam1, 22), ("S2", cam2, 62), ("S3", cam3, 102), ("S4", cam4, 132), ("S5", cam5, 152)]
RANGES = [("S1", cam1, 1, 30), ("S2", cam2, 31, 78), ("S3", cam3, 79, 108),
          ("S4", cam4, 109, 138), ("S5", cam5, 139, 168)]

def render_one(cam, frame, path, res, samples):
    sc.camera = cam
    sc.frame_set(frame)
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.cycles.samples = samples
    sc.render.filepath = path
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"RENDERED {path} frame={frame} {time.time()-t0:.1f}s", flush=True)

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "suspense_previz.blend"))
print("SAVED blend", flush=True)

if MODE in ("stills", "all"):
    for name, cam, f in SHOTS:
        render_one(cam, f, os.path.join(OUT, f"{name}_key.png"), (1280, 720), 48)
if MODE == "turn":
    for f in range(22, 55):
        cam = cam1 if f <= 30 else cam2
        render_one(cam, f, os.path.join(OUT, "turn_frames", f"t{f:04d}.png"), (854, 480), 16)
    for f in (22, 31, 34, 37, 40, 43, 46, 52):
        cam = cam1 if f <= 30 else cam2
        render_one(cam, f, os.path.join(OUT, f"turn_key_f{f}.png"), (854, 480), 24)
if MODE == "test":
    render_one(cam2, 62, os.path.join(OUT, "S2_key.png"), (1280, 720), 48)
if MODE in ("frames", "all"):
    for name, cam, f0, f1 in RANGES:
        for f in range(f0, f1 + 1):
            render_one(cam, f, os.path.join(OUT, "frames", f"f{f:04d}.png"), (854, 480), 16)
print("ALL_DONE", flush=True)
