from pathlib import Path

test_file = Path("project/survival-predators/tests/simulation/world-simulation.test.ts")
source = test_file.read_text(encoding="utf-8")
old = "    expect(combatModel.message).toContain('defeated');"
new = (
    "    expect(combatModel.progression.getMetric('kill:scavenger')).toBe(1);\n"
    "    expect(combatModel.progression.completedQuestCount).toBeGreaterThan(0);"
)
if old in source:
    source = source.replace(old, new, 1)
elif new not in source:
    raise SystemExit("Expected combat simulation assertion was not found; refusing to patch an unknown test.")
test_file.write_text(source, encoding="utf-8")
print("Updated combat simulation to assert kill credit and quest progression.")
