# Liquid Glass Theme

A premium glass-morphism theme for Home Assistant — translucent surfaces, soft accents, refined dark UI.

> 🎯 **True plug-and-play (since v1.4.0).** Install via HACS → activate the theme → done. Every Lovelace card automatically renders with the full glass-morphism look — translucent surface, backdrop blur, soft border, glass-grade shadow, WCAG-AA-compliant text. Prerequisites: `card-mod` installed via HACS (one-time, the global glass rule rides on top of card-mod's `card-mod-theme` mechanism) and Bubble Card on the current official release. Mushroom and Bubble Card are supported; pop-ups remain intact thanks to the upstream fix in Bubble Card issue #2347 (post-v3.2.0-beta4).

## Seven variants

- **Liquid Glass** ⭐ — default, always dark with aurora background
- **Liquid Glass Auto (experimental)** — OS-driven, known limitations
- **Liquid Glass Light only** — always light
- **Liquid Glass Compact** — wall-tablets, dense layouts
- **Liquid Glass Sunset** — warm rose/amber palette
- **Liquid Glass Floorplan** — heatmap-glow for picture-element cards
- **Liquid Glass Lite** — no `backdrop-filter`, for wall tablets and low-end devices

## Setup

After install, restart HA. Then **Profile → Theme → Liquid Glass**.

The default backgrounds are embedded in the theme (since v1.6.0), so nothing has to be copied into `/config/www/`. Upgrading from 1.5.x: delete `/config/www/liquid_glass/aurora.png` and `dawn.png`, they are no longer used.

`configuration.yaml`:

```yaml
frontend:
  themes: !include_dir_merge_named themes/
```

## Tested

HA Core 2026.8.1 · Frontend 20260729.6 · Supervisor 2026.07.5 · OS 18.2
Minimum supported: Core 2024.1.0.

## Maintainer

[studio-prisma](https://github.com/studio-prisma)
