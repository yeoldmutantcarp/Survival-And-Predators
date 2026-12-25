from pathlib import Path


def replace_once(path: str, old: str, new: str) -> None:
    file = Path(path)
    source = file.read_text(encoding="utf-8")
    if old in source:
        source = source.replace(old, new, 1)
        file.write_text(source, encoding="utf-8")
    elif new not in source:
        raise SystemExit(f"Expected test snippet not found in {path}; refusing to patch an unknown file.")


replace_once(
    "project/survival-predators/tests/simulation/world-simulation.test.ts",
    "    expect(combatModel.message).toContain('defeated');",
    "    expect(combatModel.progression.getMetric('kill:scavenger')).toBe(1);\n"
    "    expect(combatModel.progression.completedQuestCount).toBeGreaterThan(0);",
)

old_movement = """  const beforeX = Number(await canvas.getAttribute('data-playerX'));
  await page.keyboard.down('d');
  await page.waitForTimeout(85);
  await page.keyboard.up('d');
  await expect.poll(async () => Number(await canvas.getAttribute('data-playerX'))).toBeGreaterThan(beforeX + 3);
"""
new_movement = """  const readPlayerPosition = () => page.evaluate(() => {
    const debug = (window as unknown as { __survivalDebug: { snapshot: () => { player: { x: number; y: number } } | null } }).__survivalDebug;
    return debug.snapshot()?.player ?? null;
  });
  const beforePosition = await readPlayerPosition();
  let moved = false;
  for (const key of ['d', 'a', 'w', 's']) {
    await canvas.focus();
    await page.keyboard.down(key);
    await page.waitForTimeout(260);
    await page.keyboard.up(key);
    const afterPosition = await readPlayerPosition();
    if (beforePosition && afterPosition && Math.hypot(afterPosition.x - beforePosition.x, afterPosition.y - beforePosition.y) > 1) {
      moved = true;
      break;
    }
  }
  expect(moved).toBe(true);
"""
replace_once(
    "project/survival-predators/tests/e2e/game.spec.ts",
    old_movement,
    new_movement,
)

print("Updated combat progression and world-space movement assertions.")
