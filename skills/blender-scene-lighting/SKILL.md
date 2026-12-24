---
name: blender-scene-lighting
version: 0.1.0
description: Configure 3-point lighting, HDRI world backgrounds, and Cycles/Eevee render settings in Blender. Use when the user asks to light a scene, improve render quality, or set up studio lighting.
license: MIT
---

# Blender Scene Lighting

## When to Use
- Setting up studio 3-point lighting (key, fill, rim) for a 3D model or animation.
- Configuring world background strength/color or HDRI environment nodes.
- Switching between `CYCLES` and `BLENDER_EEVEE_NEXT` / `BLENDER_EEVEE` and tuning sample counts.

## Instructions
1. **Measure subject bounds:** Check the bounding box and center of the target object(s) so light distances and area sizes scale proportionally.
2. **Build a 3-point rig:**
   - **Key light:** `AREA` light at ~45° off-axis and above, warm-neutral color, main intensity.
   - **Fill light:** Softer `AREA` light on the opposite side at 25–40% of key power, slightly cooler tint.
   - **Rim/Back light:** Behind the subject to separate silhouette from the background.
3. **Configure render engine safely:**
   - Use `EEVEE` for fast animation previews and `CYCLES` with denoising enabled for final renders.
   - Keep preview sample counts modest (e.g., 32–64) unless the user requests production quality.
4. **Report settings:** Summarize the created lights, render engine, and resolution/sample settings.
