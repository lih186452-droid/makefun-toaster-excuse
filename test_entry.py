from pathlib import Path

source = Path(__file__).with_name("main.py").read_text(encoding="utf-8")
expected = "You left half a Pop-Tart in my left slot since March. I had to cremate it, and your rye was next of kin."
assert f'"{expected}"' in source
assert len(expected) <= 160
print("OK")
