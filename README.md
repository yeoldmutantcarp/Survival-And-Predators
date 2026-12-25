# Survival & Predators

A low-poly 3D-style wilderness survival game built with TypeScript 5, Vite, and the HTML5 Canvas 2D API. The visuals use custom shaded polygon meshes and an isometric orthographic camera—no game engine or third-party runtime renderer.

## Play

**https://yeoldmutantcarp.github.io/Survival-And-Predators/**

## Download the complete source

[Survival-and-Predators-source.zip](https://yeoldmutantcarp.github.io/Survival-And-Predators/Survival-and-Predators-source.zip)

## The low-poly expansion

- A shaded isometric wilderness with faceted terrain, beaches, water, trees, rocks, bushes, structures, enemies, and player.
- Ground-plane mouse aiming and building placement use the inverse camera projection.
- Camera-follow view, minimap, weather, night lighting, and warm campfire effects.
- **100 unique data-driven quests** across 10 expedition chapters.
- **24 achievements**, survivor XP and levels, and **12 unlockable perks** that change gathering, movement, combat, food, water, stamina, protection, warmth, and loot.
- Expedition journal (**J**) and survivor perks panel (**P**), with progression persisted in versioned saves.

The survival loop includes a deterministic 128×128 world, resource gathering, 24-slot inventory, hotbar, crafting, hunger, thirst, stamina, temperature, day/night, weather, hostile creatures, combat, base building, and local save/load.

## Controls

| Input | Action |
|---|---|
| WASD | Move |
| Shift | Sprint |
| Hold E | Gather a nearby resource |
| Mouse move | Aim / choose a ground tile |
| Left-click | Attack or use the selected item |
| Right-click | Place/remove a structure |
| Tab | Inventory |
| C | Crafting |
| J | Expedition journal and quest tracking |
| P | Survivor perks and progression |
| 1–5 | Select hotbar slot |
| Esc | Pause / close a panel |
| M | Mute audio |

## Run locally

Requirements: Node.js 20+ and npm 10+.

```bash
npm install
npm run dev
```

## Build and test

```bash
npm run typecheck
npm run build
npm test
npm run test:e2e
```

Install Playwright Chromium for browser tests when needed:

```bash
npx playwright install chromium
```

## GitHub Pages deployment

Every push to `main` runs `.github/workflows/pages.yml`. The workflow restores the source archive, installs dependencies, runs unit/simulation tests, performs the strict TypeScript and Vite production build, runs Playwright acceptance tests, and deploys `dist/` to GitHub Pages.

For first-time setup, open repository **Settings → Pages** and choose **GitHub Actions** under Build and deployment.

## Stretch roadmap (out of scope)

Fishing, farming, taming, multiplayer, controller support, additional regions, and handcrafted boss encounters remain out of scope for this slice.

## Technology and cost

TypeScript 5 strict mode, Vite, Vitest, Playwright, and the native Canvas 2D API. No paid APIs, hosting services, or runtime libraries. The repository is public and uses GitHub Pages / GitHub Actions for publishing.
