#!/usr/bin/env python3
"""Clean renderer: blocky 3D humanoid, horizontal brows/pupils, RMS-driven
horizontal mouth, STATIC arms, one silhouette feature, pure-emission Cycles.

Invoked by Blender: BRAIN_ENV=<session.json> BRAIN_OUT=<frame_dir> blender -b --python clean_render.py
Prints CLEAN_RENDER_OK <count> on success.
"""
import bpy, math, os, json, sys
from mathutils import Vector

ENV = os.environ.get("BRAIN_ENV")
OUT = os.environ.get("BRAIN_OUT")
if not ENV or not OUT:
    raise SystemExit("clean_render: BRAIN_ENV and BRAIN_OUT required")
S = json.load(open(ENV))
os.makedirs(OUT, exist_ok=True)

# Clear the default startup scene (cube/camera/light) — its cube occludes the rig.
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

W, H, FPS, N = int(S["w"]), int(S["h"]), int(S["fps"]), int(S["nframes"])
MOUTH = S.get("mouth", [0.0] * N)
CH = S["char"]
BG, BG2 = S["bg"], S["bg2"]

# ---------- scene ----------
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 1
scene.cycles.use_denoising = False
scene.render.resolution_x, scene.render.resolution_y = W, H
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "JPEG"
scene.render.image_settings.quality = 92
scene.view_settings.view_transform = "Standard"
scene.view_settings.look = "Medium High Contrast"
scene.render.film_transparent = False
scene.world.color = (0.0, 0.0, 0.0)

def emat(name, rgb):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (rgb[0], rgb[1], rgb[2], 1.0)
    e.inputs["Strength"].default_value = 1.0
    nt.links.new(e.outputs["Emission"], out.inputs["Surface"])
    return m

def box(name, loc, scale, mat):
    bpy.ops.mesh.primitive_cube_add(size=2, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    o.data.materials.append(mat)
    return o

def ball(name, loc, radius, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=radius, location=loc)
    o = bpy.context.object
    o.name = name
    o.data.materials.append(mat)
    return o

# ---------- palette ----------
head_m = emat("head", CH["head"])
body_m = emat("body", CH["body"])
acc_m = emat("accent", CH["accent"])
skin_m = emat("face", CH.get("face", [0.96, 0.80, 0.62]))
white_m = emat("white", [0.97, 0.97, 0.99])
dark_m = emat("dark", [0.05, 0.05, 0.08])
lip_m = emat("lip", CH.get("lip", [0.35, 0.07, 0.10]))
bg_m = emat("bg", BG)
bg2_m = emat("bg2", BG2)
teeth_m = emat("teeth", [0.98, 0.98, 0.94])
# arms in a slightly darker body tone + pushed out from the torso, so the
# silhouette does not fuse into one slab (silhouette-readability law)
arm_m = emat("arm", [c * 0.86 for c in CH["body"]])

# ---------- background (two-tone gradient via stacked bands) ----------
for i in range(24):
    t = i / 23.0
    r = BG[0] * (1 - t) + BG2[0] * t
    g = BG[1] * (1 - t) + BG2[1] * t
    b = BG[2] * (1 - t) + BG2[2] * t
    m = emat("bgband%02d" % i, [r, g, b])
    z = -2.4 + t * 5.4
    box("bg%02d" % i, (0, 1.2, z), (5.0, 0.02, 0.125), m)

# ---------- camera ----------
# Framing law (2026-11-25): the caption band starts at 74.5% of H, so at ortho
# 5.0 the feet (z=-1.25) fell at y=787px and were hidden by the captions. This
# song is about feet, so the figure is framed to put the whole body above the
# band: head top 90px, feet 700px, band 715px.
CAM_O = float(os.environ.get("CAM_ORTHO", "5.68"))
CAM_Z = float(os.environ.get("CAM_Z", "0.05"))
# ---------- second framing: a CUT to a close-up (2026-11-30) ----------
# Anthony Wong (Animation Mentor, 2026): a pose whose spine and legs run parallel to
# the frame edges "feels dead", and the fix is a second MAJOR pose — but on this rig it
# cannot be a zoom: the full-body framing has the serif title at rows 14-78 and the
# caption band from 715, so a 7% punch-in walks the head into the title and the feet
# into the band (measured, not guessed). A CUT to a head-and-shoulders shot is the
# second pose instead: the authored freeze plays wide, then the button (anticipation ->
# pop -> settle) lands on the FACE. A cut is one frame, never a ramp.
# Driver writes `shot_cut`; the gate measures each shot in its own box.
SC = int(S.get("shot_cut") or 0)
SHOT_ORTHO_B = float(os.environ.get("SHOT_ORTHO_B", "3.60"))
SHOT_Z_B = float(os.environ.get("SHOT_Z_B", "0.86"))
cam = bpy.data.cameras.new("cam")
cam.type = "ORTHO"
cam.ortho_scale = CAM_O
co = bpy.data.objects.new("cam", cam)
scene.collection.objects.link(co)
co.location = (0.0, -7.0, CAM_Z)
co.rotation_euler = (math.radians(90), 0.0, 0.0)
scene.camera = co

# ---------- character ----------
ROOT = [0.0, 0.0, 0.0]  # head-centered rig, body below

# torso + legs + feet (STATIC)
torso = box("torso", (0, 0, 0.30), (0.50, 0.34, 0.62), body_m)
TORSO_Z = 0.62
hip = box("hip", (0, 0, -0.34), (0.46, 0.30, 0.14), acc_m)
# Stance group: what a weight shift moves (Garcia, 2026-11-29). The upper torso and
# the shoulders carry most of the read; the thin hip band follows at a third so the
# waist does not tear; legs and feet stay planted (a planted foot is where the weight
# GOES). Each entry: (object, base location, x-follow, roll-factor).
STANCE = [(torso, torso.location.copy(), 1.0, 1.0, 0.0),
          (hip, hip.location.copy(), 0.35, -0.55, 0.0)]
for side in (-1, 1):
    box("leg_%d" % side, (side * 0.24, 0, -0.72), (0.17, 0.19, 0.42), body_m)
    box("foot_%d" % side, (side * 0.24, -0.10, -1.12), (0.20, 0.30, 0.13), dark_m)
    # arms touch the torso (inner edge 0.51 vs torso edge 0.50 = 1.7 px contact).
    # At x=0.80 they read as detached sleeves floating beside the body — measured
    # 26 px of background between arm and torso on the full frame 2026-11-25.
    _arm = box("arm_%d" % side, (side * 0.66, 0, 0.32), (0.15, 0.17, 0.56), arm_m)
    _hand = box("hand_%d" % side, (side * 0.66, 0, -0.24), (0.17, 0.18, 0.15), skin_m)
    # The arm rolls with the torso about its OWN centre, so at the arm's top its
    # inner edge walks ~2-3 px off the leaning torso and a hairline of background
    # shows (measured at row 440 on the first stance probe: runs 141-191 / 194-363 /
    # 366-416 = a 2-3 px gap each side). A 2.5 px inward drift while swayed closes it
    # without changing the rest contact.
    STANCE.append((_arm, _arm.location.copy(), 1.0, 1.0, -side * 0.015))
    STANCE.append((_hand, _hand.location.copy(), 1.0, 1.0, -side * 0.015))

# head
HEAD_PARTS = []  # (object, base_z) — the whole head group can breathe together

def head_part(o):
    HEAD_PARTS.append((o, o.location.z))
    return o

head_part(box("head", (0, 0, 1.22), (0.74, 0.60, 0.76), head_m))
head_part(box("face_plate", (0, -0.612, 1.22), (0.66, 0.02, 0.66), skin_m))

# eyes: white plate + pupil, horizontal brows above
EYES, PUPS, BROWS = [], [], []
for side in (-1, 1):
    ex = side * 0.27
    e = head_part(box("eye_%d" % side, (ex, -0.64, 1.34), (0.15, 0.02, 0.12), white_m))
    p = head_part(box("pupil_%d" % side, (ex, -0.665, 1.33), (0.052, 0.012, 0.060), dark_m))
    b = box("brow_%d" % side, (ex, -0.652, 1.55), (0.17, 0.02, 0.032), dark_m)
    EYES.append(e); PUPS.append(p); BROWS.append(b)
BROW_Z = 1.55
# Pupils keep their rest column so a gaze dart can translate them without losing the
# plate (Sintay "business in the hold" + Kelly "interior monologue", 2026-11-29).
PUP_X0 = {p.name: p.location.x for p in PUPS}

# mouth: dark horizontal opening, anchored at top (jaw drops from upper lip line)
MOUTH_TOP = 1.20
MOUTH_W = 0.52
mouth = box("mouth", (0, -0.67, 1.16), (MOUTH_W / 2, 0.03, 0.02), lip_m)

# one clean silhouette feature
# The hardware that rides the skull is the trailing end of the chain: it is recorded
# separately from the skull/face so it can drag 2 frames behind it (Wong, overlap =
# timing offsets; learned 2026-11-30, wizard_hut/studied/2026-11-30-overlap-and-the-place.md).
_FEAT_I0 = len(HEAD_PARTS)
feat = CH.get("feature", "antenna")
if feat == "antenna":
    head_part(box("stalk", (0, 0, 2.10), (0.045, 0.045, 0.32), acc_m))
    head_part(ball("bulb", (0, 0, 2.46), 0.16, acc_m))
elif feat == "cap":
    # A uniform cap must be darker than the head, not an accent slab: with the
    # accent colour it read as a salmon roof across the whole skull (measured on
    # the 2026-11-25 THIRD SHIFT face sheet). CAP_DARK=0 restores accent.
    cap_m = arm_m if os.environ.get("CAP_DARK", "1") != "0" else acc_m
    head_part(box("cap", (0, 0, 2.02), (0.78, 0.62, 0.16), cap_m))
    head_part(box("brim", (0, -0.52, 1.98), (0.80, 0.30, 0.06), dark_m))
elif feat == "ears":
    for side in (-1, 1):
        head_part(box("ear_%d" % side, (side * 0.46, 0, 2.00), (0.16, 0.16, 0.28), acc_m))
elif feat == "fin":
    head_part(box("fin", (0, 0, 2.10), (0.10, 0.34, 0.38), acc_m))
elif feat == "crown":
    for side in (-1, 0, 1):
        head_part(box("crown_%d" % side, (side * 0.30, 0, 2.06), (0.09, 0.12, 0.30), acc_m))
    head_part(box("crown_base", (0, 0, 1.98), (0.72, 0.55, 0.10), acc_m))

# Rest columns for the head group, so the stance counter-shift is an offset, not a
# reset. Built AFTER the silhouette feature so every head part is in the table.
FEAT_IDX = set(range(_FEAT_I0, len(HEAD_PARTS)))
HD_X0 = {o.name: o.location.x for o, _ in HEAD_PARTS}
for _b in BROWS:
    HD_X0[_b.name] = _b.location.x
HD_X0[mouth.name] = mouth.location.x

# ---------- set: stage line + contact shadow (staging law) ----------
# A character with no ground line floats. One thin stage line just under the
# feet plus a shadow ellipse behind them reads as standing, and it never
# crosses the face.
stage_m = emat("stage", [min(1.0, c * 1.9) for c in BG2])
shadow_m = emat("shadow", [BG2[0] * 0.30, BG2[1] * 0.30, BG2[2] * 0.30])
box("stage_line", (0, 0.9, -1.33), (5.0, 0.02, 0.018), stage_m)
bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=8, radius=1.0,
                                     location=(0, 0.22, -1.285))
sho = bpy.context.object
sho.name = "contact_shadow"
sho.scale = (0.78, 0.34, 0.016)
sho.data.materials.append(shadow_m)

# ---------- set depth: two wall planes + baseboard + one light patch ----------
# A vertical gradient with no edges is a void, not a background: nothing in the frame
# tells the eye how far away anything is (staging: foreground/midground/background,
# overlapping elements, atmospheric perspective, background at LOW contrast --
# learned 2026-11-30). One corner edge gives the shot a place and a leading line, and
# it costs three boxes. Everything here sits BEHIND the character (y >= +0.54, rig at
# y = 0) and above the caption band (row 715 = z -1.34), so nothing can cross the face
# or the type. DEPTH=0 restores the bare gradient.
if os.environ.get("DEPTH", "1") != "0":
    _cl = lambda v: [min(1.0, max(0.0, c)) for c in v]
    wall_a_m = emat("wall_a", _cl([c * 1.10 for c in BG2]))   # rear wall, from the corner right
    wall_b_m = emat("wall_b", _cl([c * 0.68 for c in BG2]))   # near wall, left of the corner
    base_m = emat("base", _cl([c * 0.50 for c in BG2]))       # floor shadow line
    pane_m = emat("pane", _cl([c * 1.30 for c in BG2]))       # window, the motivated light
    fram_m = emat("frame", _cl([c * 0.30 for c in BG2]))      # window frame / mullion
    _CORNER = -0.98
    box("wall_a", (0.32, 1.15, 0.78), (1.30, 0.02, 2.12), wall_a_m)
    box("wall_b", (-1.30, 0.55, 0.78), (0.32, 0.02, 2.12), wall_b_m)
    box("baseboard", (0.00, 0.54, -1.21), (1.62, 0.02, 0.13), base_m)
    # A bare light rectangle reads as a floating panel (measured on the first probe);
    # a pane WITH a frame and a mullion reads as architecture and motivates the light.
    box("pane", (1.20, 1.14, 1.55), (0.32, 0.02, 0.60), pane_m)
    box("fr_t", (1.20, 1.13, 2.20), (0.38, 0.02, 0.05), fram_m)
    box("fr_b", (1.20, 1.13, 0.90), (0.38, 0.02, 0.05), fram_m)
    box("fr_l", (0.86, 1.13, 1.55), (0.04, 0.02, 0.65), fram_m)
    box("fr_r", (1.54, 1.13, 1.55), (0.04, 0.02, 0.65), fram_m)
    box("mullion", (1.20, 1.13, 1.55), (0.025, 0.02, 0.60), fram_m)
    print("DEPTH set: corner %.2f, wall_a x1.10 wall_b x0.68, framed pane x1.30" % _CORNER)

# ---------- living hold ----------
# Limited animation reads cheap as "lifeless mouth flaps" unless something in the
# hold is still moving, and a 3D standing figure that is byte-identical between
# accents looks like a robot (Pixune limited-animation study + moving-hold law,
# note: wizard_hut/studied/2026-11-25-limited-animation-living-hold.md). Two
# channels only, both inside the user's laws: a breathing torso and a brow accent
# on sentence onsets. The brow TRANSLATES VERTICALLY and keeps its horizontal bar
# — a rotated brow is the diagonal-brow rejection.
LIVING = os.environ.get("LIVING_HOLD", "1") != "0"
BROW_LIFT = 0.022
HEAD_BOB = float(os.environ.get("HEAD_BOB", "0.022"))  # 0.022 world = 3.7 px @540x960

# ---------- authored stillness + brow drop (Paez, 2026-11-26) ----------
# "Some of the strongest acting happens in a pause: a held moment before a reaction,
# when the character takes in the news and has not yet answered." The driver writes a
# still window onto the written pause before the button: bob, blink and brow accents go
# to zero so the figure is genuinely frozen, then the button lands with a brow DROP
# (translation only, never rotation) so the face change arrives on the last word.
# Note: wizard_hut/studied/2026-11-26-beat-before-the-reaction.md
_ST = S.get("still") or [0, 0]
STILL0, STILL1 = int(_ST[0]), int(_ST[1])
_BD = S.get("brow_pop") or S.get("brow_drop") or [0, 0]
DROP0, DROP1 = int(_BD[0]), int(_BD[1])
# The clean rig has NO headroom BELOW the brow: measured at 540x960 the eye plate
# top sits 1 px under the brow bar, so a downward drop fuses the brow into the eye
# (and cancels against the ordinary lift). There are ~47 px of clearance ABOVE, so
# the button's expression change is a BROW POP: the same lift at 2.4x, which reads
# as one clear change instead of a 3 px slide nobody sees.
BROW_POP = float(os.environ.get("BROW_POP_MULT", "2.4"))

# ---------- stance / weight shift (Garcia + Mendenhall, 2026-11-29) ----------
# The driver writes a per-frame `sway` 0..1 in a quiet pause. Body shifts and rolls,
# head counter-shifts a quarter of it so it stays level and inside the fixed face crop
# (Vilppu: the shift "extends to the neck and head, going up, which tends to move in
# the opposite direction again").
SWAY_X = float(os.environ.get("SWAY_X", "0.055"))      # 0.055 world = 9.3 px @540x960
SWAY_ROLL = float(os.environ.get("SWAY_ROLL", "2.2"))  # degrees, screen-plane lean
SWV = S.get("sway") or []
# ---------- character take on the button (School of Motion, 2026-11-28) ----------
# Four poses: start -> ANTICIPATION (the opposite of the accent: head DOWN, eyes
# closing) -> 1-frame POP to the accent (head up, eyes open, brow pop) -> SETTLE (a
# smaller accent held to the end, the pose the viewer reads). The article's Warner
# Bros timing: 6 frames easing into the anticipation, a 1-frame pop, 7 frames easing
# out into the settle. Bound to the button frame by the driver, never to a word count.
_TK = S.get("take") or [0, 0, 0]
TAKE0, TAKE1, TAKE2 = int(_TK[0]), int(_TK[1]), int(_TK[2])
TK_ANT, TK_ACC, TK_SET = -0.024, 0.042, 0.026     # world units (4.0 / 7.1 / 4.4 px)
# ---------- word-gap accents (song fix) ----------
# The envelope detector below needs six quiet frames before a word; a music bed has
# none (measured 0 onsets on two Suno cuts). The driver also sends word-gap onsets.
ACC = [int(f) for f in (S.get("accents") or [])]
# ---------- gaze darts (Sintay / Kelly, 2026-11-29) ----------
# The only piece of face hardware nothing drove: pupils sat centred for the whole
# clip, so the character had no interior life. A dart is authored in the GAPS (the
# mouth owns the loud frames) and translated in X only, so it cannot cross the face,
# rotate a brow, or move the head out of a measurement crop.
GZ = [float(v) for v in (S.get("gaze") or [])]
GAZE_X = float(os.environ.get("GAZE_X", "0.045"))   # world; 0.045 = 7.6 px at 540x960
if GZ:
    _dg = [i for i, v in enumerate(GZ) if abs(v) > 0.01]
    print("GAZE darts %d frames, peak %.2f (%d px)" % (
        len(_dg), max(abs(v) for v in GZ), round(max(abs(v) for v in GZ) * GAZE_X * 169)))
if STILL1 > STILL0:
    print("STILL window %d-%d (%.2fs)" % (STILL0, STILL1, (STILL1 - STILL0) / FPS))
if DROP1 > DROP0:
    print("BROW POP %d-%d x%.1f" % (DROP0, DROP1, BROW_POP))

# ---------- asymmetric brow: voluntary doubt breaks symmetry (AnimSchool, 2026-12-02) ----------
# Involuntary reactions (surprise, fear) are symmetrical; VOLUNTARY ones -- curiosity,
# suspicion, contempt -- are not, and "raise one brow more than the other" is the cheapest
# way to read doubt on a face. On this rig the brow is one rigid bar, so the asymmetry is a
# TRANSLATION: one bar rises and travels slightly OUTWARD (Weg: the inner brow is the active
# one; when the brow goes up it pulls out), the other stays put. Rotation stays banned --
# that is the diagonal-brow rejection, not this.
ASYM = S.get("brow_asym") or []          # [[f0, f1, side]]  side -1 = screen-left brow
ASYM_LIFT = float(os.environ.get("ASYM_LIFT", "0.050"))   # 0.050 world = 8.5 px @540x960
ASYM_OUT = float(os.environ.get("ASYM_OUT", "0.012"))     # 2 px of outward travel
ASYM_L, ASYM_R = [0.0] * N, [0.0] * N
for _a in ASYM:
    _f0, _f1, _sd = int(_a[0]), int(_a[1]), int(_a[2])
    for _j in range(max(0, _f0), min(N, _f1)):
        if _j < _f0 + 2:
            _v = (_j - _f0 + 1) / 2.0                    # 2 frames up
        elif _j >= _f1 - 6:
            _v = max(0.0, (_f1 - 1 - _j) / 6.0)          # 6 frames back down
        else:
            _v = 1.0                                     # hold
        if _sd < 0:
            ASYM_L[_j] = max(ASYM_L[_j], _v)
        else:
            ASYM_R[_j] = max(ASYM_R[_j], _v)
if ASYM:
    print("BROW ASYM %d window(s), side(s) %s, peak %.1f px"
          % (len(ASYM), [a[2] for a in ASYM], round(ASYM_LIFT * 169)))
brow_lift = [0.0] * N
if LIVING:
    _onsets = []
    for i in range(2, N):
        _prev = MOUTH[max(0, i - 8):max(1, i - 1)]
        if MOUTH[i] > 0.15 and max(_prev or [0.0]) < 0.06:
            _onsets.append(i)
    for _o in _onsets:
        # A gesture that accents dialogue leads it: Lemay (Lip Sync Book) asks for
        # 4-6 frames of anticipation at 24 fps (2-3 drawings on twos). Two frames
        # is a twitch; four reads as the face deciding to speak before it does.
        for _k, _v in ((-4, 0.30), (-3, 0.55), (-2, 0.80), (-1, 0.95), (0, 1.0),
                       (1, 1.0), (2, 0.85), (3, 0.55), (4, 0.30)):
            _j = _o + _k
            if 0 <= _j < N:
                brow_lift[_j] = max(brow_lift[_j], _v)
    print("LIVING_HOLD on, brow onsets %d (envelope) + %d (word gaps)" % (
        len(_onsets), len(ACC)))
    for _o in ACC:
        if _o in _onsets or _o < 8 or _o >= N-8:
            continue
        for _k, _v in ((-4, 0.30), (-3, 0.55), (-2, 0.80), (-1, 0.95), (0, 1.0),
                       (1, 1.0), (2, 0.85), (3, 0.55), (4, 0.30)):
            _j = _o + _k
            if 0 <= _j < N and not (STILL0 <= _j < STILL1):
                brow_lift[_j] = max(brow_lift[_j], _v)

# ---------- render loop ----------
import os as _os
if _os.environ.get("DUMP_OBJS"):
    for _o in bpy.data.objects:
        if _o.type == 'MESH':
            _mn = _o.data.materials[0].name if _o.data.materials else 'NONE'
            print("OBJDBG", _o.name, _mn,
                  [round(v, 3) for v in _o.location],
                  [round(v, 3) for v in _o.scale])

_FROM = int(os.environ.get("FRAME_FROM", "0") or 0)
_TO = int(os.environ.get("FRAME_TO", "0") or 0) or N
if _FROM:
    print("PARTIAL RENDER from frame %d of %d" % (_FROM, N))
# ---------- overlap: the head is a chain, not a welded mass (Wong, 2026-11-30) ----------
# "Overlap is a product of timing offsets between parts." Torso = base, skull = joint 1,
# the silhouette hardware = joint 2. Offsets are 1-2 frames per link; most drag appears
# where the base is FASTEST, and the trailing part peaks a few frames after the base
# stops. The face pieces (skull, plate, eyes, pupils, brows, mouth) always share ONE
# offset — a jaw that trails its own skull reads as a broken face, not as overlap.
HEAD_LAG = int(os.environ.get("HEAD_LAG", "3"))    # frames the head counter-shift drags
FEAT_LAG = int(os.environ.get("FEAT_LAG", "2"))    # frames the cap/ear/fin trails the skull
# --- lead and follow INSIDE the face (Shawn Kelly, Animation Mentor 2014-12-09) ---
# "The eyebrows almost always lead expressions... yank his eyebrows up before widening
# his eyes at all! Sure, it's probably only offset by a frame or two." A face whose brow
# and eyes change on the SAME frame reads as one rigid mask moving; the brow has to
# arrive first and the eyes follow. FACE_LEAD reads the take's brow track this many
# frames AHEAD, so the pop lands on the brow while the eyes are still shut, and the
# eyes open into a brow that is already up.
FACE_LEAD = int(os.environ.get("FACE_LEAD", "2"))
HP = {}                                            # per-frame head offset, for the lag


def _take_rel(j):
    """Take's brow weight at any frame. Precomputed for the whole clip because the
    brow reads it AHEAD of the eyes: a dict filled inside the render loop only holds
    past frames, so a forward read silently returns 0 and the brow never pops at all
    (measured on the first build: identical to FACE_LEAD=0 AND the pop missing --
    15 px lower than the control at the accent frame)."""
    if TAKE1 <= TAKE0 or j < TAKE0 or j < TAKE1:
        return 0.0
    if j <= TAKE2:
        _v = (j - TAKE1) / float(max(1, TAKE2 - TAKE1))
        _q = _v ** 0.55
        return 1.0 * (1 - _q) + 0.60 * _q
    return 0.60


TKR = {j: _take_rel(j) for j in range(N)}           # per-frame take brow weight, for the lead
# ---------- phrase head accent (Goldberg, 2026-12-01) ----------
# "Head and body sync is more important than actual lip-sync": the head hit carries the
# phrase and the jaw only supplies the syllables. "Be telegraphic with your posing --
# spend very little time getting to the pose, spend more time once you arrive": two
# frames of DIP (a lift, the anticipation Goldberg asks for), a two-frame hit DOWN, a
# three-frame hold, then an eight-frame settle. Vertical only; the head never rolls.
NODF = [int(f) for f in (S.get("nod") or [])]
NOD_AMP = float(os.environ.get("NOD_AMP", "0.034"))   # 0.034 world = 5.7 px @540x960
NODV = [0.0] * N
_NOD_CURVE = ((-2, 0.30), (-1, 0.55), (0, -0.55), (1, -1.00), (2, -0.96), (3, -0.88),
              (4, -0.70), (5, -0.52), (6, -0.36), (7, -0.23), (8, -0.13), (9, -0.06),
              (10, -0.02))
for _f0 in NODF:
    for _k, _v in _NOD_CURVE:
        _j = _f0 + _k
        if 0 <= _j < N and not (STILL1 > STILL0 and STILL0 <= _j < STILL1):
            NODV[_j] = NOD_AMP * _v
if NODF:
    print("NOD hits %d at %s, peak %.1f px down, dip %.1f px up" % (
        len(NODF), NODF, round(NOD_AMP * 169, 1), round(0.55 * NOD_AMP * 169, 1)))
# ---------- blink for a reason (Shawn Kelly / Natasha Krinsky, 2026-12-02) ----------
# The old schedule was `(i - 48) % 106`: a 4.42 s metronome in every clip, which is the
# exact rule Kelly calls wrong — a character that blinks on a timer reads as a robot
# (his example is Ex Machina's android). The driver now authors blinks on SHIFTS OF
# THOUGHT (words that open a new phrase) plus a double blink on the button. Curve: 3
# frames closing, 2 held, 3 opening (Krinsky: most blinks are 3-5 down, a brief hold,
# 2-4 up). With no `blinks` key the metronome stays for old sessions.
BLINKF = [int(f) for f in (S.get("blinks") or [])]
BLINKV = [0.0] * N          # 1.0 = lid fully closed
_BL_CURVE = ((-3, 0.10), (-2, 0.45), (-1, 0.80), (0, 1.0), (1, 1.0),
             (2, 0.72), (3, 0.40), (4, 0.14), (5, 0.0))
for _f0 in BLINKF:
    for _k, _v in _BL_CURVE:
        _j = _f0 + _k
        if 0 <= _j < N and not (STILL1 > STILL0 and STILL0 <= _j < STILL1):
            BLINKV[_j] = max(BLINKV[_j], _v)
if BLINKF:
    print("BLINKS authored %d at %s (%.2fs metronome OFF)" % (
        len(BLINKF), BLINKF, 106 / float(FPS)))
# ---------- pupil dilation (Krinsky, 2026-12-02) ----------
# A pure scale on the pupil: it cannot rotate a brow, cross the face, or push the head
# out of the gate crop. 0.42 = 17.6 px -> 25 px pupil; the white plate is 50 px wide and
# leaves 13 px of white on the far side at full dilation, so the eye never turns into a
# hole. DIL_AMT=0 disables it for an A/B control.
DIL = [float(v) for v in (S.get("dilate") or [])]
DIL_AMT = float(os.environ.get("DIL_AMT", "0.42"))
if any(v > 0.01 for v in DIL):
    _dk = [i for i, v in enumerate(DIL) if v > 0.99]
    _dk0, _dk1 = (_dk[0], _dk[-1]) if _dk else (0, 0)
    print("DILATE peak frames %d-%d, pupils x%.2f" % (_dk0, _dk1, 1 + DIL_AMT))
for i in range(_FROM, _TO):
    op = float(MOUTH[i]) if i < len(MOUTH) else 0.0
    op = max(0.0, min(1.0, op))
    _in_still = STILL1 > STILL0 and STILL0 <= i < STILL1
    # breathing rides on the head GROUP. The torso is fully occluded by the wider
    # head (head half-width 0.74 vs torso 0.50, and its top edge sits behind the
    # head), so scaling the torso produced a measured 0 px change — a living hold
    # that exists in code and nowhere on screen.
    _ph = 2 * math.pi * i / (FPS * 4.2)
    _bob = 0.0 if _in_still else (
        HEAD_BOB * (0.55 * math.sin(_ph) + 0.45 * math.sin(2 * _ph + 1.2)) if LIVING else 0.0)
    # ---- take on the button: anticipation -> pop -> settle ----
    _tkv, _tkeye, _tkrel = 0.0, None, None
    if TAKE1 > TAKE0 and i >= TAKE0:
        _bob *= 0.25                 # a pop needs a still base to pop off
        if i < TAKE1:                # anticipation: 90% ease IN to the opposite pose
            _u = (i - TAKE0 + 1) / float(max(1, TAKE1 - TAKE0))
            _p = _u * _u
            _tkv = TK_ANT * _p
            _tkeye = 0.12 * (1 - _p) + 0.006 * _p
            _tkrel = 0.0
        elif i <= TAKE2:             # linear out of the accent, 70% ease into settle
            _v = (i - TAKE1) / float(max(1, TAKE2 - TAKE1))
            _q = _v ** 0.55
            _tkv = TK_ACC * (1 - _q) + TK_SET * _q
            _tkeye = 0.12
            _tkrel = 1.0 * (1 - _q) + 0.60 * _q
        else:                        # settle holds to the end of the clip
            _tkv = TK_SET
            _tkeye = 0.12
            _tkrel = 0.60
    _hp = _bob + _tkv + (NODV[i] if TAKE1 <= TAKE0 or i < TAKE0 else 0.0)
    # one head offset for every face part + the jaw; the take owns its frames
    HP[i] = _hp
    _hp_f = HP.get(i - FEAT_LAG, _hp)   # hardware trails the skull: drag, then a catch-up
    # keep the opening clearly WIDER than tall: 0.52 x <=0.22. A 0.36-tall
    # opening on a 0.38-wide mouth renders as a square block (reads as a nose).
    h = 0.016 + 0.20 * op
    mouth.scale.z = h / 2.0
    mouth.location.z = MOUTH_TOP - h / 2.0 + _hp
    # Blink (one action at a time: eyes act in the gaps, never under a loud
    # vowel). Scheduled after frame 48 so the face-QC frames are always open.
    # Close over 1 frame, hold 2, open over 2. Width stays constant: a blink is
    # a lid line, not a missing eye.
    bf = (i - 48) % 106
    # never END on a blink: the last frame is the one the viewer holds, and a squashed
    # eye plate there reads as a broken face rather than a blink.
    _no_blink = _in_still or i >= N - 8
    _bv = 0.0 if (i >= N - 8) else BLINKV[i]
    if _bv > 0.0:                   # authored blink: the lid closes over 3, holds 2, opens 3
        ez = 0.12 * (1.0 - _bv) + 0.006 * _bv
        pz = 0.060 * (1.0 - _bv) + 0.0008 * _bv
    elif BLINKF:
        ez, pz = 0.12, 0.060        # authored schedule: OPEN is the default, not a timer
    elif (not _no_blink) and 48 <= i and bf in (0, 5):
        ez, pz = 0.055, 0.012
    elif (not _no_blink) and 48 <= i and bf in (1, 2, 3, 4):
        ez, pz = 0.006, 0.0008
    else:
        ez, pz = 0.12, 0.060
    # the take owns the eyes (closed on the dip, open on the pop), EXCEPT on an authored
    # blink: Kelly's double blink is played AFTER the pop, so a scheduled blink overrides
    # the take's held-open eyes instead of being cancelled by them.
    if _tkeye is not None and _bv <= 0.0:
        ez = _tkeye
        pz = 0.0008 if ez <= 0.02 else 0.060
    _dl = DIL[i] if i < len(DIL) else 0.0
    _dsc = 1.0 + DIL_AMT * _dl
    for e in EYES:
        e.scale.z = ez
    for p in PUPS:
        p.scale.z = pz * _dsc
        p.scale.x = 0.052 * _dsc
    _gv = GZ[i] if i < len(GZ) else 0.0
    if _gv:
        for p in PUPS:
            p.location.x = PUP_X0[p.name] + GAZE_X * _gv
    else:
        for p in PUPS:
            p.location.x = PUP_X0[p.name]
    # slow push-in across the clip: 1.4% of frame — enough to stop the shot
    # reading as a locked-off slab, too small to notice as a move
    if SC and i >= SC:
        cam.ortho_scale = SHOT_ORTHO_B
        co.location.z = SHOT_Z_B
    else:
        cam.ortho_scale = CAM_O - 0.08 * (i / max(1, N - 1))
    # ---- stance: body shifts and rolls, head counter-shifts ----
    _sv = float(SWV[i]) if i < len(SWV) else 0.0
    # The head is joint 1 of the chain: its counter-shift is read HEAD_LAG frames late,
    # so the torso rolls first and the head drags into place and settles after the body
    # has stopped (Wong: drag while the base is fast, follow-through once it decelerates).
    _svh = float(SWV[i - HEAD_LAG]) if 0 <= i - HEAD_LAG < len(SWV) else _sv
    _hx = -0.28 * SWAY_X * _svh
    for _o, _bl, _fx, _fr, _dxe in STANCE:
        _o.location.x = _bl.x + SWAY_X * _fx * _sv + _dxe * _sv
        _o.rotation_euler.y = math.radians(SWAY_ROLL * _fr * _sv)
    for _o, _z0 in HEAD_PARTS:
        if _o.name.startswith("pupil_"):
            continue                    # pupils own their own x (gaze darts)
        _o.location.x = HD_X0[_o.name] + _hx
    for _b in BROWS:
        _b.location.x = HD_X0[_b.name] + _hx
    mouth.location.x = HD_X0[mouth.name] + _hx
    for p in PUPS:
        p.location.x += _hx
    if LIVING:
        for _k, (_o, _z0) in enumerate(HEAD_PARTS):
            _o.location.z = _z0 + (_hp_f if _k in FEAT_IDX else _hp)
        # Brow: the ordinary accent leads each sentence; inside the pop window the
        # SAME lift runs at BROW_POP so the button's face change is bigger than every
        # other accent without inventing a second brow control. The take supersedes
        # both while it is running (its settle is a smaller accent, not a floor).
        _in_drop = DROP1 > DROP0 and DROP0 <= i < DROP1
        _lift = 0.0 if _in_still else BROW_LIFT * brow_lift[i]
        _lfi = min(N - 1, i + FACE_LEAD)          # the brow reads the take AHEAD of the eyes
        if TAKE1 > TAKE0 and _lfi >= TAKE0:
            _lift = BROW_LIFT * BROW_POP * TKR.get(_lfi, 0.0)
        elif _in_drop:
            _lift *= BROW_POP
            _lift = max(_lift, BROW_LIFT * BROW_POP * 0.85)
        for _b in BROWS:
            # Which bar is this? BROWS is built for side in (-1, 1); the name carries it.
            _sl = -1 if _b.name.endswith("_-1") else 1
            _av = (ASYM_L[i] if _sl < 0 else ASYM_R[i]) if ASYM else 0.0
            _b.location.z = BROW_Z + _lift + _hp + ASYM_LIFT * _av
            _b.location.x = HD_X0[_b.name] + _hx + ASYM_OUT * _av * _sl
    bpy.context.view_layer.update()
    scene.frame_set(i)
    scene.render.filepath = os.path.join(OUT, "frame_%05d.jpg" % i)
    bpy.ops.render.render(write_still=True)
    if i < 8:
        print("MOUTHDBG", i, round(op, 3), round(h, 3))

if _FROM or _TO < N:
    print("CLEAN_RENDER_PARTIAL_OK", _TO - _FROM)
else:
    print("CLEAN_RENDER_OK", N)
