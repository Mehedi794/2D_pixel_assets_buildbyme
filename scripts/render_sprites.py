"""Turn a (rigged, animated) model into big transparent frames for pixelate.py.

blender -b --python render_sprites.py -- --model hero.glb --out frames --cell 24x32 --height-px 28
        [--clips walk=Walking:8,idle=Idle:4] [--directions S,W,E,N] [--elevation 40] [--feet-margin 6]
        [--sun 2.2] [--fill 0.45]

--clips     name=action:frames. The action is matched by part of its name, ignoring case.
            Leave it out for a still object. "name=:N" bobs and squashes a model that has no rig.
--height-px how tall the resting model stands in the finished sprite.
--sun and --fill change how strong the light and the shade are.
The model must face the camera in its S view (glTF +Z forward, which Meshy uses).
"""
import argparse, json, math, os, sys
import bpy
from mathutils import Matrix, Vector

BIG = 8  # each finished pixel is rendered as BIG x BIG
ANGLES = {"S": 0, "E": 90, "N": 180, "W": -90}


def options():
    p = argparse.ArgumentParser()
    p.add_argument("--model", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--cell", required=True)
    p.add_argument("--height-px", type=float, required=True)
    p.add_argument("--clips", default="")
    p.add_argument("--directions", default="S,W,E,N")
    p.add_argument("--elevation", type=float, default=40)
    p.add_argument("--feet-margin", type=int, default=6)
    p.add_argument("--sun", type=float, default=2.2)
    p.add_argument("--fill", type=float, default=0.45)
    p.add_argument("--keep-root-motion", action="store_true")
    return p.parse_args(sys.argv[sys.argv.index("--") + 1:])


def load(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if path.lower().endswith((".glb", ".gltf")):
        bpy.ops.import_scene.gltf(filepath=path)
    elif path.lower().endswith(".fbx"):
        bpy.ops.import_scene.fbx(filepath=path)
    else:
        sys.exit("Use a GLB or FBX file")
    # The glTF importer adds hidden helper shapes for bones; they must not be rendered or measured.
    return [o for o in bpy.context.scene.objects if o.type == "MESH" and o.visible_get() and not o.name.startswith("Icosphere")]


def points(meshes):
    graph = bpy.context.evaluated_depsgraph_get()
    for mesh in meshes:
        shape = mesh.evaluated_get(graph)
        for vertex in shape.data.vertices:
            yield shape.matrix_world @ vertex.co


def set_action(rig, action):
    rig.animation_data_create()
    for track in rig.animation_data.nla_tracks:
        track.mute = True
    rig.animation_data.action = action
    # Blender 4.4 and later keep each action's channels in slots.
    if action and getattr(action, "slots", None) and rig.animation_data.action_slot is None:
        rig.animation_data.action_slot = action.slots[0]


def main():
    o = options()
    width, height = (int(n) for n in o.cell.lower().split("x"))
    meshes = load(o.model)
    if not meshes:
        sys.exit("No mesh in " + o.model)
    scene = bpy.context.scene
    rig = next((x for x in scene.objects if x.type == "ARMATURE"), None)
    if rig:
        set_action(rig, None)
        rig.data.pose_position = "REST"
        bpy.context.view_layer.update()

    # Everything hangs from one empty, so turning and squashing never touch the rig itself.
    stand = bpy.data.objects.new("stand", None)
    scene.collection.objects.link(stand)
    rest = list(points(meshes))
    low = Vector((min(p.x for p in rest), min(p.y for p in rest), min(p.z for p in rest)))
    high = Vector((max(p.x for p in rest), max(p.y for p in rest), max(p.z for p in rest)))
    foot = Vector(((low.x + high.x) / 2, (low.y + high.y) / 2, low.z))
    for thing in [x for x in scene.objects if x.parent is None and x is not stand]:
        thing.matrix_world = Matrix.Translation(-foot) @ thing.matrix_world
        thing.parent = stand
    if rig:
        rig.data.pose_position = "POSE"

    tilt = math.radians(o.elevation)
    up = Vector((0, math.sin(tilt), math.cos(tilt)))
    seen = [(p - foot).dot(up) for p in rest]
    unit = (max(seen) - min(seen)) / o.height_px  # model units in one finished pixel
    camera = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
    scene.collection.objects.link(camera)
    scene.camera = camera
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = max(width, height) * unit
    camera.data.clip_end = 10000 * unit + 1000
    away = max((high - low).length * 5, unit * 500)
    camera.rotation_euler = (math.pi / 2 - tilt, 0, 0)
    # The ground point under the model lands feet-margin pixels above the bottom of the cell.
    middle = up * ((height / 2 - o.feet_margin) * unit)
    camera.location = middle + Vector((0, -math.cos(tilt), math.sin(tilt))) * away

    # One sun from the upper left and an even fill, like every other picture in the game.
    engines = [e.identifier for e in scene.render.bl_rna.properties["engine"].enum_items]
    scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in engines else "BLENDER_EEVEE"
    scene.eevee.taa_render_samples = 1
    scene.render.filter_size = 0
    sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
    scene.collection.objects.link(sun)
    sun.data.energy, sun.data.use_shadow = o.sun, False
    sun.rotation_euler = Vector((0.55, 0.45, -0.75)).to_track_quat("-Z", "Y").to_euler()
    scene.world = bpy.data.worlds.new("fill")
    scene.world.use_nodes = True
    scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = o.fill
    scene.world.node_tree.nodes["Background"].inputs["Color"].default_value = (1, 1, 1, 1)
    for material in bpy.data.materials:
        for node in material.node_tree.nodes if material.node_tree else []:
            if node.type == "BSDF_PRINCIPLED":  # shiny or metallic surfaces turn into noise at this size
                for name, value in (("Metallic", 0), ("Roughness", 1), ("Specular IOR Level", 0)):
                    socket = node.inputs[name]
                    for link in list(socket.links):
                        material.node_tree.links.remove(link)
                    socket.default_value = value
    scene.view_settings.view_transform = "Standard"
    scene.render.film_transparent = True
    scene.render.resolution_x, scene.render.resolution_y = width * BIG, height * BIG
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"

    clips = []
    for part in filter(None, o.clips.split(",")):
        name, rest_of = part.split("=")
        wanted, count = rest_of.rsplit(":", 1)
        action = next((a for a in bpy.data.actions if wanted and wanted.lower() in a.name.lower()), None)
        if wanted and (action is None or rig is None):
            sys.exit(f"No action like '{wanted}'. This file has: {[a.name for a in bpy.data.actions]}")
        clips.append((name, action, int(count)))
    clips = clips or [("still", None, 1)]

    os.makedirs(o.out, exist_ok=True)
    root = next((b for b in rig.pose.bones if b.parent is None), None) if rig else None
    for name, action, count in clips:
        if rig:
            set_action(rig, action)
        for direction in o.directions.split(","):
            stand.rotation_euler = (0, 0, math.radians(ANGLES[direction]))
            start = None
            for index in range(count):
                stand.location, stand.scale = (0, 0, 0), (1, 1, 1)
                if action:
                    first, last = action.frame_range
                    at = first + (last - first) * index / count
                    scene.frame_set(int(at), subframe=at % 1)
                    if root and not o.keep_root_motion:
                        bpy.context.view_layer.update()
                        here = rig.matrix_world @ root.head
                        start = start or here.copy()
                        stand.location = (start.x - here.x, start.y - here.y, 0)
                elif count > 1:
                    beat = math.sin(math.tau * index / count)
                    stand.scale = (1 - 0.06 * beat, 1 - 0.06 * beat, 1 + 0.09 * beat)
                scene.render.filepath = os.path.join(os.path.abspath(o.out), f"{name}_{direction}_{index:02d}.png")
                bpy.ops.render.render(write_still=True)
    # Meshy gives some clips as separate files: rendering into the same folder adds to what is there.
    record = os.path.join(o.out, "frames.json")
    done = [[n, c] for n, _, c in clips]
    if os.path.exists(record):
        with open(record) as file:
            before = json.load(file)
        if before["cell"] != [width, height] or before["directions"] != o.directions.split(","):
            sys.exit("This folder holds frames of another size or other directions. Use a new folder.")
        done = [c for c in before["clips"] if c[0] not in [d[0] for d in done]] + done
    with open(record, "w") as file:
        json.dump({"cell": [width, height], "pivot": [width // 2, height - o.feet_margin], "big": BIG,
                   "directions": o.directions.split(","), "clips": done}, file)
    print("RENDERED", o.out)


main()
