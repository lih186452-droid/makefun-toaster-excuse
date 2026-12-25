from pathlib import Path

line = "You left half a Pop-Tart in my left slot since March. I had to cremate it, and your rye was next of kin."
assert len(line) <= 160

output = Path("/output")
output.mkdir(exist_ok=True)
(output / "entry.txt").write_text(line + "\n", encoding="utf-8")
