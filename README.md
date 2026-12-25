# Survival & Predators

A procedural, 2D top-down survival game built with TypeScript 5, Vite, and the HTML5 Canvas 2D API.

## Play

After the first successful GitHub Pages deployment, play here:

**https://yeoldmutantcarp.github.io/Survival-And-Predators/**

## Source code

Download the complete Vite project: [Survival-and-Predators-source.zip](./Survival-and-Predators-source.zip).

## First-time GitHub Pages setup

In this repository, open **Settings → Pages**. Under **Build and deployment**, set **Source** to **GitHub Actions**. This is a one-time setting. The workflow will then build and publish the game on pushes to `main`.

## Run locally

Requirements: Node.js 20+ and npm 10+.

```bash
cd survival-predators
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

Install Playwright Chromium for the browser tests when needed:

```bash
npx playwright install chromium
```

## Controls

| Input | Action |
|---|---|
| WASD | Move |
| Shift | Sprint |
| Hold E | Harvest a nearby resource |
| Mouse move | Aim |
| Left-click | Attack or use selected item |
| Right-click | Place/remove a structure |
| Tab | Inventory |
| C | Crafting |
| 1–5 | Select hotbar slot |
| Esc | Pause |
| M | Mute audio |

## Automatic publishing

Every push to `main` runs the workflow in `.github/workflows/pages.yml`. It reassembles the source archive, installs dependencies, runs the production build, and deploys the `dist/` output to GitHub Pages.

## Game scope

Included: seeded 128×128 world, procedural pixel-art sprites, resource gathering, inventory/hotbar, crafting, survival meters, day/night cycle, weather, hostile creatures, combat, building, save/load, and canvas UI.

Stretch features explicitly out of scope: fishing, farming, taming, and multiplayer.

## Cost

The repository is public and the publishing setup uses GitHub Pages and GitHub Actions, with no paid runtime service or game-engine dependency.
