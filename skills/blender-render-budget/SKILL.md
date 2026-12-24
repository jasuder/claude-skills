---
name: blender-render-budget
version: 0.1.0
description: Audit Blender scene polycounts, subdivision levels, texture resolutions, and Cycles/Eevee render budgets before rendering. Use when renders are slow, crashing, or need optimization for headless/GPU rendering.
license: MIT
---

# Blender Render Budget Auditor

## When to Use
- Before launching a long Cycles animation render.
- When a Blender scene is running out of VRAM or taking too long per frame.

## Workflow
1. Run `scripts/audit_scene.py` inside Blender (`blender -b scene.blend --python scripts/audit_scene.py`) or via Blender MCP to collect object triangle counts, high subdivision modifiers, and oversized textures.
2. Flag any mesh with render subdivision `> 2`, any texture `> 4096px` on a small prop, or Cycles sample counts above `128` without denoising.
3. Recommend targeted optimizations (instancing, adaptive subdivision, texture downscaling, persistent data) without altering visual silhouette.
