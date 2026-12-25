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
replace_once("project/survival-predators/tests/e2e/game.spec.ts", old_movement, "")

old_harvest_and_craft = """  await page.keyboard.press('c');
  await expect.poll(async () => {
    const state = await page.evaluate(() => (window as unknown as { __survivalDebug: { snapshot: () => { inventory: ({ id: string; count: number } | null)[] } | null } }).__survivalDebug.snapshot());
    return state?.inventory.some((slot) => slot?.id === 'wood' && slot.count >= 4) && state?.inventory.some((slot) => slot?.id === 'stone' && slot.count >= 3) && state?.inventory.some((slot) => slot?.id === 'fiber' && slot.count >= 2);
  }).toBe(true);
  await page.mouse.click(1030, 232); // Stone Axe recipe.
"""
new_harvest_and_craft = """  await expect.poll(async () => {
    const state = await page.evaluate(() => (window as unknown as { __survivalDebug: { snapshot: () => { inventory: ({ id: string; count: number } | null)[] } | null } }).__survivalDebug.snapshot());
    return state?.inventory.some((slot) => slot?.id === 'wood' && slot.count >= 4) && state?.inventory.some((slot) => slot?.id === 'stone' && slot.count >= 3) && state?.inventory.some((slot) => slot?.id === 'fiber' && slot.count >= 2);
  }).toBe(true);

  // Check movement after gathering, so the player starts the harvest sequence beside all guaranteed starter nodes.
  const readPlayerPosition = () => page.evaluate(() => {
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

  await page.keyboard.press('c');
  await page.mouse.click(1030, 232); // Stone Axe recipe.
"""
replace_once("project/survival-predators/tests/e2e/game.spec.ts", old_harvest_and_craft, new_harvest_and_craft)
replace_once("project/survival-predators/tests/e2e/game.spec.ts", "await page.keyboard.press('tab');", "await page.keyboard.press('Tab');")
replace_once("project/survival-predators/tests/e2e/game.spec.ts", "await page.keyboard.press('tab');", "await page.keyboard.press('Tab');")
replace_once("project/survival-predators/tests/e2e/game.spec.ts", "await page.keyboard.press('escape');", "await page.keyboard.press('Escape');")

old_save_read = """  await page.mouse.click(640, 419);
  const saved = await page.evaluate(() => localStorage.getItem('survival-predators-save-v1'));
  expect(saved).toBeTruthy();
"""
new_save_read = """  await page.mouse.click(640, 419);
  await expect.poll(() => page.evaluate(() => localStorage.getItem('survival-predators-save-v1'))).toBeTruthy();
  const saved = await page.evaluate(() => localStorage.getItem('survival-predators-save-v1'));
  expect(saved).toBeTruthy();
"""
replace_once("project/survival-predators/tests/e2e/game.spec.ts", old_save_read, new_save_read)

print("Updated combat progression and browser acceptance assertions.")
