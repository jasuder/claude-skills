# claude-skills

A collection of modular AI animation and Blender MCP skills for Claude Code and Claude Desktop.

## Included Skills

| Skill | Description |
| --- | --- |
| [`blender-keyframe-animator`](skills/blender-keyframe-animator/SKILL.md) | Set up timelines, keyframes, easing curves, and camera paths via Blender MCP. |
| [`blender-scene-lighting`](skills/blender-scene-lighting/SKILL.md) | Configure 3-point lighting, HDRI environments, and Cycles/Eevee render presets. |
| [`blender-render-budget`](skills/blender-render-budget/SKILL.md) | Audit polycounts, subdivision levels, and 4K+ textures before rendering. |
| [`procedural-motion-python`](skills/procedural-motion-python/SKILL.md) | Generate clean `bpy` Python scripts for looping animations and procedural motion. |
| [`seo-llms-txt-generator`](skills/seo-llms-txt-generator/SKILL.md) | Audit static HTML SEO tags and generate `llms.txt` for search and AI crawlers. |
| [`data-leakage-auditor`](skills/data-leakage-auditor/SKILL.md) | Audit tabular datasets and ML pipelines for data leakage, duplicates, and missingness. |

## Usage

### Option 1: Install as a Claude Code Plugin Marketplace
```text
/plugin marketplace add jasuder/claude-skills
```

### Option 2: Copy a Skill Locally
Copy any folder from `skills/` into:
- **Personal skills:** `~/.claude/skills/<skill-name>/`
- **Project skills:** `<your-project>/.claude/skills/<skill-name>/`

## License

MIT — see [LICENSE](LICENSE).
