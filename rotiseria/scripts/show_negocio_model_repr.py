from pathlib import Path

path = Path(__file__).resolve().parent.parent / "apps" / "negocio" / "models.py"
text = path.read_text(encoding="utf-8")
print(repr(text))
