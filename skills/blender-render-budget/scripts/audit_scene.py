"""Inspect a Blender scene's polycount, subdivision levels, and texture sizes."""

try:
    import bpy  # type: ignore[import-not-found]
except ImportError as exc:
    raise SystemExit("Run this script inside Blender: blender -b file.blend --python audit_scene.py") from exc


def main() -> None:
    scene = bpy.context.scene
    total_verts = 0
    high_subdiv = []

    for obj in scene.objects:
        if obj.type == "MESH" and obj.data:
            total_verts += len(obj.data.vertices)
            for mod in obj.modifiers:
                if mod.type == "SUBSURF" and mod.render_levels > 2:
                    high_subdiv.append((obj.name, mod.render_levels))

    large_images = [
        (img.name, img.size[0], img.size[1])
        for img in bpy.data.images
        if img.size[0] >= 4096 or img.size[1] >= 4096
    ]

    print(f"Engine: {scene.render.engine}")
    print(f"Frames: {scene.frame_start}-{scene.frame_end} @ {scene.render.fps} fps")
    print(f"Total base vertices: {total_verts}")
    print(f"High render subdivs (>2): {high_subdiv or 'None'}")
    print(f"4K+ textures: {large_images or 'None'}")


if __name__ == "__main__":
    main()
