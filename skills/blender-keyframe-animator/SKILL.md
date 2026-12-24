---
name: blender-keyframe-animator
version: 0.1.0
description: Animate 3D objects, cameras, and easing curves in Blender using bpy or Blender MCP. Use when the user asks to animate a scene, add keyframes, create camera flythroughs, or smooth motion curves.
license: MIT
---

# Blender Keyframe Animator

## When to Use
- Creating keyframe animations for object location, rotation, or scale.
- Setting up camera orbit, dolly, or tracking shots.
- Adjusting F-curve interpolation (`BEZIER`, `LINEAR`, `CONSTANT`) for smooth or looping motion.

## Instructions
1. **Inspect the scene first:** Check the active frame rate (`scene.render.fps`), start/end frames, and existing objects before inserting keyframes.
2. **Use explicit frame ranges:** Set `scene.frame_start` and `scene.frame_end` clearly (for example, `1` to `120` for a 5-second 24fps loop).
3. **Insert keyframes cleanly:**
   - Move to target frame with `scene.frame_set(frame)` or pass `frame=` to `obj.keyframe_insert(data_path=..., frame=...)`.
   - For seamless loops, match the first and last frame transforms and use `LINEAR` or matching `BEZIER` handles.
4. **Camera tracking:** When animating a camera around a subject, parent or constrain the camera with a `TRACK_TO` constraint targeting an Empty at the subject's center.
5. **Verify:** Confirm keyframe counts and frame bounds after running the script, and report the frame range and FPS back to the user.
