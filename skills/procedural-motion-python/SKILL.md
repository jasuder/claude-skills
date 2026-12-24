---
name: procedural-motion-python
version: 0.1.0
description: Generate clean, deterministic bpy Python scripts for procedural animation, looping motion, and object arrays in Blender. Use when the user wants math-driven motion, wave effects, or reusable animation scripts.
license: MIT
---

# Procedural Motion in Python (`bpy`)

## When to Use
- Creating wave, spiral, orbit, or oscillating animations across multiple objects.
- Building reusable `bpy` scripts that run cleanly from Blender's Scripting workspace or via Blender MCP.

## Instructions
1. **Keep scripts idempotent:** Clear or namespace generated collections (e.g., `ProceduralAnim`) so re-running the script does not duplicate stale objects.
2. **Use deterministic math:** Use `math.sin`, `math.cos`, and normalized phase `t = (frame - start) / (end - start) * 2 * math.pi` so animations loop seamlessly.
3. **Bake or keyframe cleanly:** Insert keyframes per step or attach simple drivers, avoiding heavy frame-change handlers unless requested.
4. **Structure:** Keep parameters (`COUNT`, `START_FRAME`, `END_FRAME`, `AMPLITUDE`) at the top of the script so the user can tweak them easily.
