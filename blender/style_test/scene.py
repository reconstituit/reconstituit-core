"""Aceeasi scena in doua stiluri: python3 scene.py macheta|realist out.png [latime] [samples]"""
import bpy, bmesh, sys, math, random
from mathutils import Vector, Matrix
STYLE, OUT = sys.argv[1], sys.argv[2]
W = int(sys.argv[3]) if len(sys.argv) > 3 else 960
SPP = int(sys.argv[4]) if len(sys.argv) > 4 else 48
M = STYLE == "macheta"
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene

# ---------- materiale
def mat(name, col, rough=.6, metal=0, bump=0, bscale=20, trans=0, emit=None, es=0, var=0, coat=0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal; b.inputs["Transmission Weight"].default_value = trans
    b.inputs["Coat Weight"].default_value = coat
    if emit: b.inputs["Emission Color"].default_value = (*emit, 1); b.inputs["Emission Strength"].default_value = es
    if bump or var:
        tc = nt.nodes.new("ShaderNodeTexCoord"); n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = bscale; n.inputs["Detail"].default_value = 8
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
        if bump:
            bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = .02
            nt.links.new(n.outputs[0], bp.inputs["Height"]); nt.links.new(bp.outputs[0], b.inputs["Normal"])
        if var:
            r = nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .7
            r.color_ramp.elements[0].color = (*[c * (1 - var) for c in col], 1); r.color_ramp.elements[1].color = (*[min(1, c * (1 + var)) for c in col], 1)
            n2 = nt.nodes.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = bscale / 8; n2.inputs["Detail"].default_value = 6
            nt.links.new(tc.outputs["Object"], n2.inputs["Vector"]); nt.links.new(n2.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs["Base Color"])
    return m
if M:
    clay = mat("clay", (.80, .79, .76), .75, bump=.12, bscale=60)
    MT = dict(wall=clay, roof=mat("roof", (.60, .59, .57), .8, bump=.15, bscale=60), trim=mat("trim", (.88, .87, .85), .7), door=mat("door", (.35, .34, .33), .7),
              asphalt=mat("asph", (.17, .175, .185), .85, bump=.25, bscale=90), walk=mat("walk", (.55, .545, .53), .8, bump=.15, bscale=70),
              grass=mat("grass", (.40, .405, .38), .95, bump=.8, bscale=120), wood=clay, bark=mat("bark", (.50, .48, .45), .8),
              car=mat("car", (.62, .018, .014), .32, coat=.4), glass=mat("glass", (.03, .03, .035), .15), tire=mat("tire", (.05, .05, .05), .7),
              rim=mat("rim", (.7, .7, .7), .4), man=mat("man", (.86, .85, .82), .6), metal=mat("met", (.12, .12, .13), .5),
              lit=mat("lit", (1, .75, .4), .5, emit=(1, .60, .26), es=5), dark=mat("dk", (.10, .11, .13), .25),
              line=mat("line", (.85, .85, .82), .7), lamp=mat("lampe", (1, .8, .5), .5, emit=(1, .66, .32), es=60),
              head=mat("hl", (.9, .9, .9), .2), tail=mat("tl", (.25, .01, .01), .3))
else:
    MT = dict(wall=mat("wall", (.46, .41, .33), .9, bump=.35, bscale=45, var=.22), roof=mat("roof", (.20, .075, .045), .75, bump=.4, bscale=30, var=.35), trim=mat("trim", (.55, .53, .48), .6, var=.1, bscale=30),
              door=mat("door", (.13, .06, .03), .45, bump=.2), asphalt=mat("asph", (.028, .029, .031), .34, bump=.16, bscale=170, var=.12),
              walk=mat("walk", (.17, .165, .155), .75, bump=.14, bscale=90, var=.15), grass=mat("grass", (.045, .06, .022), .95, bump=1, bscale=140, var=.5),
              wood=mat("wood", (.14, .085, .05), .75, bump=.5, bscale=40, var=.3), bark=mat("bark", (.06, .048, .038), .9, bump=.7, bscale=50),
              car=mat("car", (.055, .065, .08), .22, metal=.6, coat=1), glass=mat("glass", (.01, .012, .015), .04, coat=1), tire=mat("tire", (.012, .012, .012), .85),
              rim=mat("rim", (.45, .45, .47), .28, metal=1), man=mat("man", (.03, .032, .04), .85, bump=.3, bscale=90), metal=mat("met", (.05, .055, .055), .45, metal=.8),
              lit=mat("lit", (1, .7, .35), .5, emit=(1, .58, .24), es=6), dark=mat("dk", (.012, .015, .02), .05, coat=1),
              line=mat("line", (.42, .42, .40), .6, var=.4, bscale=60), lamp=mat("lampe", (1, .75, .4), .5, emit=(1, .62, .28), es=120),
              head=mat("hl", (.8, .8, .8), .1), tail=mat("tl", (.3, .01, .01), .2, emit=(1, .02, .01), es=1.5))

# ---------- unelte de geometrie
def obj(name, me, m, bevel=0, smooth=False):
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o); me.materials.append(MT[m] if isinstance(m, str) else m)
    if bevel:
        b = o.modifiers.new("b", "BEVEL"); b.width = bevel; b.segments = 2; b.limit_method = "ANGLE"
    if smooth: me.shade_smooth()
    return o
def box(x0, x1, y0, y1, z0, z1, m, bevel=.01):
    me = bpy.data.meshes.new("box"); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.transform(bm, verts=bm.verts, matrix=Matrix.Translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)) @ Matrix.Diagonal((x1 - x0, y1 - y0, z1 - z0, 1)))
    bm.to_mesh(me); return obj("box", me, m, bevel)
def prism(pts, axis, a, b, m, bevel=0):
    """poligon extrudat pe axa x sau y"""
    me = bpy.data.meshes.new("pr"); f = (lambda p, t: (t, p[0], p[1])) if axis == "x" else (lambda p, t: (p[0], t, p[1]))
    n = len(pts); v = [f(p, a) for p in pts] + [f(p, b) for p in pts]
    me.from_pydata(v, [], [list(range(n))[::-1], list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)])
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); return obj("pr", me, m, bevel)
def cyl(p, r, h, m, axis="z", r2=None, seg=32, bevel=0):
    me = bpy.data.meshes.new("cy"); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    R = {"z": Matrix(), "x": Matrix.Rotation(math.pi / 2, 4, "Y"), "y": Matrix.Rotation(math.pi / 2, 4, "X")}[axis]
    bmesh.ops.transform(bm, verts=bm.verts, matrix=Matrix.Translation(p) @ R); bm.to_mesh(me)
    o = obj("cy", me, m, bevel); me.shade_smooth()
    if hasattr(me, "set_sharp_from_angle"): me.set_sharp_from_angle(angle=.7)
    return o
def tube(pts, rad, m):
    cu = bpy.data.curves.new("t", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 1; cu.bevel_resolution = 3
    sp = cu.splines.new("POLY"); sp.points.add(len(pts) - 1)
    for q, p, r in zip(sp.points, pts, rad): q.co = (*p, 1); q.radius = r
    o = bpy.data.objects.new("t", cu); S.collection.objects.link(o); cu.materials.append(MT[m]); return o

# ---------- teren: strada pe x, casa la y>0
EX = 9.5 if M else 60
Y1 = 10.5 if M else 40
Y0 = -5.2 if M else -30
box(-EX, EX, -3.6, 1.0, -.1, 0, "asphalt", 0)
box(-EX, EX, 1.0, 1.15, -.1, .15, "trim", .02)
for i in range(int(-EX), int(EX) + 1):
    if -EX <= i and i + 1 <= EX + .5: box(max(-EX, i + .008), min(EX, i + .992), 1.16, 2.4, -.1, .13, "walk", .008)
box(-EX, EX, 2.4, Y1, -.1, .12, "grass", 0)
box(-EX, EX, Y0, -3.6, -.1, .13, "walk", 0)
for i in range(int(-EX // 3), int(EX // 3) + 1):
    if abs(i * 3 + .8) < EX - .8: box(i * 3, i * 3 + 1.6, -1.36, -1.26, 0, .004, "line", 0)
# ---------- casa
X0, X1, H0, H1, Z = -3.4, 3.2, 4.6, 9.0, 2.95
box(X0 - .06, X1 + .06, H0 - .06, H1 + .06, 0, .42, "walk", .02)
wall = box(X0, X1, H0, H1, .4, Z, "wall", 0)
WIN = [(-2.45, -1.15, 1.15, 2.4, "lit"), (1.35, 2.55, 1.15, 2.4, "dark")]
def cut(o, *b):
    c = box(*b, "wall", 0); c.hide_render = True; md = o.modifiers.new("c", "BOOLEAN"); md.object = c; md.operation = "DIFFERENCE"; md.solver = "EXACT"
for a, b, c, d, k in WIN: cut(wall, a, b, H0 - .2, H0 + .28, c, d)
cut(wall, -.42, .52, H0 - .2, H0 + .28, .42, 2.45)
for a, b, c, d, k in WIN:
    box(a, b, H0 + .22, H0 + .24, c, d, k, 0)
    if k == "lit":   # perdele
        cl = mat("curt", (.75, .55, .33), .9, emit=(1, .5, .18), es=.9)
        for x0, x1 in ((a, a + .34), (b - .34, b)):
            for j in range(5): cyl((x0 + (j + .5) * .068, H0 + .19, (c + d) / 2), .034, d - c, cl, seg=12)
    t = .07
    for bb in ((a - t, a, c - t, d + t), (b, b + t, c - t, d + t), (a, b, d, d + t), (a, b, c - t, c)): box(bb[0], bb[1], H0 - .045, H0 + .05, bb[2], bb[3], "trim", .008)
    mx = (a + b) / 2; box(mx - .025, mx + .025, H0 + .06, H0 + .12, c, d, "trim", .004); box(a, b, H0 + .06, H0 + .12, c + (d - c) * .66 - .02, c + (d - c) * .66 + .02, "trim", .004)
    box(a - .12, b + .12, H0 - .13, H0 + .02, c - .13, c - .07, "trim", .01)
box(-.38, .48, H0 + .1, H0 + .16, .42, 2.41, "door", .01)
for z0, z1 in ((.6, 1.25), (1.4, 2.2)): box(-.24, .34, H0 + .075, H0 + .11, z0, z1, "door", .02)
cyl((.38, H0 + .06, 1.33), .03, .08, "rim", "y")
for a, b, c, d in ((-.49, -.42, .42, 2.52), (.52, .59, .42, 2.52), (-.42, .52, 2.45, 2.52)): box(a, b, H0 - .045, H0 + .05, c, d, "trim", .008)
for i in range(3): box(-.75 + i * .06, .85 - i * .06, H0 - 1.0 + i * .3, H0, .1 + i * .11, .21 + i * .11 - .0, "walk", .012)
# acoperis in doua ape, coama pe x
Ym, RZ, OV = (H0 + H1) / 2, Z + 1.95, .45
prism([(H0, Z), (H1, Z), (Ym, RZ - .06)], "x", X0 + .02, X1 - .02, "wall")
run, rise = Ym - (H0 - OV), 0
sl = (RZ - Z) / (Ym - H0); ez = Z - OV * sl
for sgn in (1, -1):
    yf = lambda t: Ym - sgn * (Ym - H0 + OV) * (1 - t); zf = lambda t: ez + (RZ - ez) * t
    prism([(yf(0), zf(0)), (yf(1), zf(1)), (yf(1), zf(1) - .1), (yf(0), zf(0) - .1)], "x", X0 - .4, X1 + .4, "trim")
    rows, L = 15, math.hypot(Ym - H0 + OV, RZ - ez); ang = math.atan2(RZ - ez, Ym - H0 + OV)
    me = bpy.data.meshes.new("tiles"); bm = bmesh.new(); tw = .26
    for r in range(rows):
        t = (r + .5) / rows; n = int((X1 - X0 + .84) / tw)
        for c in range(n):
            x = X0 - .42 + (c + .5) * tw + random.uniform(-.004, .004)
            g = bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=tw * .5, radius2=tw * .46, depth=L / rows * 1.22)
            T = Matrix.Translation((x, yf(t), zf(t) + .02)) @ Matrix.Rotation(sgn * (ang) , 4, "X") @ Matrix.Diagonal((1, 1, .42, 1)) @ Matrix.Rotation(-sgn * math.pi / 2 + random.uniform(-.02, .02), 4, "X")
            bmesh.ops.transform(bm, verts=g["verts"], matrix=T)
    bm.to_mesh(me); o = obj("tiles", me, "roof"); me.shade_smooth()
    if hasattr(me, "set_sharp_from_angle"): me.set_sharp_from_angle(angle=.7)
cyl(((X0 + X1) / 2, Ym, RZ + .03), .11, X1 - X0 + .84, "roof", "x")
box(1.5, 2.1, Ym + .3, Ym + .85, RZ - 1, RZ + .75, "wall", .01); box(1.42, 2.18, Ym + .22, Ym + .93, RZ + .75, RZ + .85, "trim", .015)
cyl((X0 + X1 - X0 - 0 - (X1 - X0) / 2, H0 - OV - .06, ez - .03), .065, X1 - X0 + .8, "metal", "x")
tube([(X1 + .25, H0 - OV - .06, ez - .05), (X1 + .1, H0 - .1, ez - .35), (X1 + .06, H0 - .1, .2)], [.04] * 3, "metal")
# ---------- gard cu poarta deschisa
FY = 2.62
def pick(x0, x1, y=FY):
    n = int((x1 - x0) / .16)
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n; h = 1.18 + random.uniform(-.012, .012)
        prism([(x - .05, .16), (x + .05, .16), (x + .05, h), (x, h + .07), (x - .05, h)], "y", y - .012, y + .012, "wood", .003)
    for z in (.42, .95): box(x0 - .05, x1 + .05, y + .012, y + .05, z, z + .07, "wood", .005)
    for x in [x0 - .1 + (x1 - x0 + .2) * k / max(1, round((x1 - x0) / 2.4)) for k in range(max(1, round((x1 - x0) / 2.4)) + 1)]: box(x - .06, x + .06, y - .02, y + .1, .1, 1.35, "wood", .01)
pick(-min(EX, 14) + .3, -.62); pick(.72, min(EX, 14) - .3)
for i in range(6): box(.62 + .02, .62 + .045, FY + .1 + i * .19, FY + .2 + i * .19, .2, 1.2, "wood", .003)
for z in (.42, .95): box(.6, .64, FY + .08, FY + 1.2, z, z + .07, "wood", .004)
for i in range(7): box(-.45 + random.uniform(-.03, .03), .55 + random.uniform(-.03, .03), 2.5 + i * .17, 2.62 + i * .17, .1, .135, "walk", .015)
# ---------- copaci desfrunziti
def tree(x, y, h, seed):
    R = random.Random(seed)
    def br(p, d, L, r, lv):
        pts, rad = [p], [r]; n = 6
        for i in range(n):
            d = (d + Vector((R.uniform(-1, 1), R.uniform(-1, 1), R.uniform(-.3, .7))) * (.035 + .075 * min(lv, 3))).normalized(); p = p + d * L / n; pts.append(p.copy()); rad.append(r * (1 - .55 * (i + 1) / n))
        tube(pts, rad, "bark")
        if lv < 5:
            for k in range(2 if lv == 0 else R.choice((2, 3))):
                i = R.randint(3, n) if k else n
                ax = d.orthogonal().normalized(); ax.rotate(Matrix.Rotation(R.uniform(0, 6.28), 3, d))
                br(pts[i], (d * 1 + ax * R.uniform(.45, .85)).normalized(), L * R.uniform(.62, .8), rad[i] * .82, lv + 1)
    br(Vector((x, y, .05)), Vector((0, 0, 1)), h * .3, h * .026, 0)
tree(-6.6, 4.6, 6.6, 3); tree(6.7, 6.4, 6.0, 11)
if not M:
    for k in range(9): tree(random.uniform(-26, 26), random.uniform(13, 24), random.uniform(6, 9), 40 + k)
# ---------- stalp de iluminat
LX, LY = -4.3, 1.5
cyl((LX, LY, .3), .1, .5, "metal", r2=.075); cyl((LX, LY, 2.6), .055, 4.6, "metal", r2=.04)
tube([(LX, LY, 4.85), (LX + .05, LY - .12, 5.2), (LX + .1, LY - .5, 5.4), (LX + .15, LY - 1.1, 5.42)], [.04, .04, .037, .034], "metal")
cyl((LX + .15, LY - 1.25, 5.37), .20, .13, "metal", r2=.07); cyl((LX + .15, LY - 1.25, 5.29), .14, .03, "lamp")
# ---------- masina (berlina), fata spre +x
CX, CY = 3.7, -.02
def car():
    # sectiuni transversale pe lungime: x, z jos, z umar, z sus, semi-latime jos/umar/sus
    P = [(-2.18, .42, .74, .80, .66, .70, .60), (-2.12, .30, .80, .90, .78, .80, .70), (-1.75, .24, .88, .97, .83, .85, .74), (-1.28, .22, .90, 1.02, .84, .87, .72), (-.70, .22, .91, 1.36, .85, .88, .60),
         (-.15, .22, .90, 1.43, .85, .88, .60), (.42, .22, .88, 1.36, .85, .88, .60), (.98, .22, .86, .97, .84, .87, .72), (1.5, .24, .80, .88, .83, .85, .73), (1.95, .30, .70, .77, .78, .79, .67), (2.14, .38, .62, .66, .64, .66, .55)]
    bm = bmesh.new(); rings = []
    for x, zb, zs, zt, wb, ws, wt in P:
        half = [(0, zb), (wb * .8, zb), (wb, zb + .1), (ws + .015, (zb + zs) / 2 + .04), (ws, zs), (wt, zt - .035), (wt * .72, zt), (0, zt + .012)]
        ring = half + [(-y, z) for y, z in half[-2:0:-1]]; rings.append([bm.verts.new((x, y, z)) for y, z in ring])
    n = len(rings[0])
    for a, b in zip(rings, rings[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new("car"); bm.to_mesh(me); o = obj("car", me, "car", smooth=True); me.materials.append(MT["glass"])
    s = o.modifiers.new("s", "SUBSURF"); s.levels = s.render_levels = 3
    parts = [o]
    WX = (-1.32, 1.32)
    for x in WX:
        for y in (-.86, .86):
            c = cyl((x, y, .34), .40, .52, "tire", "y", seg=48); c.hide_render = True
            md = o.modifiers.new("w", "BOOLEAN"); md.object = c; md.operation = "DIFFERENCE"; md.solver = "EXACT"; parts.append(c)
            yy = y * .86; parts.append(cyl((x, yy, .335), .335, .21, "tire", "y", seg=48, bevel=.03)); so = math.copysign(.108, y)
            parts.append(cyl((x, yy + so * .9, .335), .225, .03, "rim", "y", seg=40, bevel=.006)); parts.append(cyl((x, yy + so * 1.0, .335), .05, .035, "metal", "y"))
            for k in range(5):
                a = k * 2 * math.pi / 5; parts.append(cyl((x + math.cos(a + .63) * .135, yy + so * 1.03, .335 + math.sin(a + .63) * .135), .042, .012, "tire", "y", seg=14))
    # geamuri: placi asezate prin proiectie pe caroserie
    dg = bpy.context.evaluated_depsgraph_get(); ev = o.evaluated_get(dg)
    def patch(corners, m, off=.006, N=14):
        """patrulater in (x, z) proiectat lateral, sau in (x, y) proiectat de sus"""
        out = []
        for side, cs in corners:
            bm = bmesh.new(); g = {}
            for i in range(N + 1):
                for j in range(N + 1):
                    u, v = i / N, j / N; a = Vector(cs[0]).lerp(Vector(cs[1]), u); b = Vector(cs[3]).lerp(Vector(cs[2]), u); p = a.lerp(b, v)
                    if side in (1, -1): org, d = Vector((p.x, side * 2, p.y)), Vector((0, -side, 0))
                    elif side == "top": org, d = Vector((p.x, p.y, 3)), Vector((0, 0, -1))
                    elif side == "front": org, d = Vector((4, p.x, p.y)), Vector((-1, 0, 0))
                    else: org, d = Vector((-4, p.x, p.y)), Vector((1, 0, 0))
                    ok, loc, nr, _ = ev.ray_cast(org, d)
                    if ok: g[i, j] = bm.verts.new(loc + nr * off)
            for i in range(N):
                for j in range(N):
                    q = [g.get(k) for k in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]
                    if all(q): bm.faces.new(q)
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("pt"); bm.to_mesh(me); out.append(obj("pt", me, m, smooth=True))
        return out
    for s in (1, -1):
        parts += patch([(s, [(-.98, .945), (-.24, .945), (-.24, 1.30), (-.62, 1.27)]), (s, [(-.16, .945), (.74, .93), (.34, 1.285), (-.16, 1.30)])], "glass")
        parts += patch([(s, [(-.205, .40), (-.195, .40), (-.195, .90), (-.205, .90)]), (s, [(.80, .42), (.81, .42), (.80, .88), (.79, .88)])], "tire", .002, 6)
        parts += patch([(s, [(-.42, .80), (-.28, .80), (-.28, .83), (-.42, .83)]), (s, [(.50, .79), (.64, .79), (.64, .82), (.50, .82)])], "rim", .012, 4)
        parts += patch([("front", [(s * .34, .60), (s * .60, .60), (s * .60, .70), (s * .34, .69)])], "head", .008)
        parts += patch([("back", [(s * .40, .70), (s * .66, .70), (s * .66, .80), (s * .40, .80)])], "tail", .008)
        mir = cyl((.66, s * .93, .99), .075, .13, "car", "y", seg=20, bevel=.03); parts.append(mir)
    parts += patch([("top", [(.50, -.50), (.92, -.60), (.92, .60), (.50, .50)]), ("top", [(-1.14, -.56), (-.80, -.50), (-.80, .50), (-1.14, .56)])], "glass")
    parts += patch([("front", [(-.30, .50), (.30, .50), (.30, .60), (-.30, .60)])], "tire", .006); parts += patch([("front", [(-.22, .40), (.22, .40), (.22, .47), (-.22, .47)])], "trim", .012)
    return parts
CARROOT = bpy.data.objects.new("carroot", None); S.collection.objects.link(CARROOT)
for p in car(): p.parent = CARROOT
CARROOT.location = (CX, CY, 0); CARROOT.rotation_euler[2] = math.radians(180.4)
# ---------- omul de la poarta (figurina, fara fata)
def man(x, y, z, rot, m, h=1.78):
    k = h / 1.8; bm = bmesh.new()
    def cap(a, b, r1, r2):
        a, b = Vector(a), Vector(b); d = b - a; q = Vector((0, 0, 1)).rotation_difference(d).to_matrix().to_4x4()
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=r1, radius2=r2, depth=d.length); bmesh.ops.transform(bm, verts=g["verts"], matrix=Matrix.Translation((a + b) / 2) @ q)
        for c, r in ((a, r1), (b, r2)):
            g = bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=r); bmesh.ops.transform(bm, verts=g["verts"], matrix=Matrix.Translation(c))
    def ell(c, s):
        g = bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=16, radius=1); bmesh.ops.transform(bm, verts=g["verts"], matrix=Matrix.Translation(c) @ Matrix.Diagonal((*s, 1)))
    ell((0, .0, 1.665), (.088, .104, .122)); ell((0, .014, 1.70), (.098, .112, .102)); cap((0, 0, 1.44), (0, 0, 1.60), .075, .064); cap((-.07, .02, 1.485), (.07, .02, 1.485), .062, .062)   # cap, par, gat
    ell((0, .004, 1.405), (.205, .105, .10)); cap((0, .0, 1.30), (0, .0, 1.02), .135, .128)                                              # umeri, piept
    for dx in (-.075, -.045, -.015, .015, .045, .075): cap((dx, 0, 1.36), (dx * 1.35, .005, .62), .108, .122)                                               # palton
    for s in (1, -1):
        cap((s * .172, .0, 1.395), (s * .232, .012, 1.12), .072, .055); cap((s * .232, .012, 1.12), (s * .205, -.075, .90), .055, .045); ell((s * .200, -.088, .865), (.034, .042, .05))
        cap((s * .085, 0, .66), (s * .095, .012, .11), .07, .05); ell((s * .102, -.045, .045), (.05, .13, .045))
    me = bpy.data.meshes.new("man"); bm.to_mesh(me); o = obj("man", me, m, smooth=True)
    r = o.modifiers.new("r", "REMESH"); r.mode = "VOXEL"; r.voxel_size = .009; r.use_smooth_shade = True
    sm = o.modifiers.new("s", "SMOOTH"); sm.factor = .5; sm.iterations = 14
    o.location = (x, y, z); o.rotation_euler[2] = rot; o.scale = (k,) * 3; return o
man(-.1, 1.85, .13, math.radians(28), "man")

# ---------- lumina, camera
def light(t, loc, e, col, size=.3, tgt=None, spot=None):
    l = bpy.data.lights.new("l", t); l.energy = e; l.color = col
    if t == "AREA": l.size = size
    else: l.shadow_soft_size = size
    if spot: l.spot_size = math.radians(spot); l.spot_blend = .6
    o = bpy.data.objects.new("l", l); o.location = loc; S.collection.objects.link(o)
    if tgt: o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return o
wd = bpy.data.worlds.new("w"); S.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes["Background"]
cam = bpy.data.cameras.new("c"); co = bpy.data.objects.new("c", cam); S.collection.objects.link(co); S.camera = co
def look(loc, tgt, lens, f, focus):
    co.location = loc; co.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); cam.lens = lens
    cam.dof.use_dof = True; cam.dof.aperture_fstop = f; cam.dof.focus_distance = (Vector(focus) - Vector(loc)).length
LP = (LX + .15, LY - 1.25, 5.2)
if M:
    bg.inputs[0].default_value = (.02, .025, .035, 1); bg.inputs[1].default_value = .35
    MT["base"] = mat("base", (.022, .021, .02), .45, bump=.05); MT["table"] = mat("table", (.045, .028, .018), .42, bump=.25, bscale=3, var=.35)
    box(-EX - .25, EX + .25, Y0 - .25, Y1 + .25, -.75, -.1, "base", .05); box(-60, 60, -45, 60, -1.2, -.75, "table", 0)
    light("AREA", (-9, -9, 15), 1500, (.78, .86, 1), 5, (0, 3, 0)); light("AREA", (13, 13, 9), 1300, (.62, .75, 1), 4, (0, 4, 1))
    light("SPOT", LP, 950, (1, .66, .34), .12, (LX + .6, LY - 1.2, 0), 125); light("AREA", (-3, -16, 7), 260, (1, .82, .62), 3, (0, 0, 1)); light("POINT", (-1.8, H0 - .5, 1.7), 22, (1, .6, .28), .25)
    look((13.2, -21.5, 15.2), (.35, 2.55, .75), 44, .11, (0, 1.9, .9))
else:
    bg.inputs[0].default_value = (.012, .020, .042, 1); bg.inputs[1].default_value = .55
    light("AREA", (-25, 35, 30), 9000, (.45, .60, 1), 12, (0, 3, 0)); light("SPOT", LP, 1500, (1, .60, .27), .12, (LX + .6, LY - 1.0, 0), 140)
    light("AREA", (3, -14, 6), 260, (.45, .6, 1), 5, (3, 0, .8)); light("POINT", (-1.8, H0 - .55, 1.7), 45, (1, .56, .24), .25)
    vm = bpy.data.materials.new("fog"); vm.use_nodes = True; nt = vm.node_tree; nt.nodes.remove(nt.nodes["Principled BSDF"])
    vs = nt.nodes.new("ShaderNodeVolumeScatter"); vs.inputs["Density"].default_value = .012; vs.inputs["Anisotropy"].default_value = .45
    nt.links.new(vs.outputs[0], nt.nodes["Material Output"].inputs["Volume"]); MT["fog"] = vm; box(-40, 40, -14, 34, -.2, 14, "fog", 0)
    look((8.6, -7.6, 1.55), (-.4, 3.0, 1.62), 30, 2.8, (0, 1.9, 1.2))
R = S.render; R.engine = "CYCLES"; C = S.cycles; C.device = "CPU"; C.samples = SPP; C.use_adaptive_sampling = True; C.adaptive_threshold = .015
C.use_denoising = True; C.max_bounces = 6; C.volume_bounces = 0; C.sample_clamp_indirect = 3; C.caustics_reflective = C.caustics_refractive = False
R.resolution_x = W; R.resolution_y = W * 9 // 16; R.filepath = OUT; R.image_settings.file_format = "PNG"
S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; S.view_settings.exposure = .35 if M else .75
# ---------- animatie: ANIM="total primul pas" -> OUT e un folder; altfel un singur cadru
import os
if os.environ.get("ANIM"):
    N, F0, STEP = map(int, os.environ["ANIM"].split()); os.makedirs(OUT, exist_ok=True); R.use_persistent_data = True
    A, B, TA, TB = (((17.5, -21, 17), (8.2, -17.5, 9.6), (.35, 2.6, .5), (.2, 2.6, 1.5)) if M else ((10.6, -8.6, 1.9), (7.2, -6.9, 1.5), (-.6, 3.0, 1.75), (-.5, 3.0, 1.6)))
    pl = [o for o in S.objects if o.type == "LIGHT" and o.data.type == "POINT"][0].data; e0 = pl.energy
    em = MT["lit"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; m0 = em.default_value
    ce = [m for m in bpy.data.materials if m.name == "curt"][0].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; c0 = ce.default_value
    for f in range(F0, N, STEP):
        t = f / (N - 1); u = t * t * (3 - 2 * t); k = max(0, min(1, (t - .38) / .03))      # lumina din casa se aprinde
        look(Vector(A).lerp(Vector(B), u), Vector(TA).lerp(Vector(TB), u), cam.lens, cam.dof.aperture_fstop, (0, 1.9, .9))
        pl.energy = e0 * k; em.default_value = m0 * k; ce.default_value = c0 * k; C.seed = f
        R.filepath = os.path.join(OUT, f"{f:04d}.png"); bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(write_still=True)
