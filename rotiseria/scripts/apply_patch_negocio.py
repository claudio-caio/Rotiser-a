from pathlib import Path

path = Path(__file__).resolve().parent.parent / "apps" / "negocio" / "models.py"
text = path.read_text(encoding="utf-8")
needle = "    def __str__(self):\n\n        return self.nombre\n"

if needle not in text:
    raise SystemExit("needle not found")

replacement = """    def __str__(self):
        return self.nombre

    def esta_abierto(self, ahora=None):
        \"\"\"Determina si el negocio está abierto en el momento dado.\"\"\"

        if not self.abierto:
            return False

        from django.utils import timezone
        ahora = ahora or timezone.localtime().time()

        if self.hora_apertura <= self.hora_cierre:
            return self.hora_apertura <= ahora < self.hora_cierre

        # Cruza medianoche (p.ej. 19:00 - 00:30)
        return ahora >= self.hora_apertura or ahora < self.hora_cierre

    @classmethod
    def obtener_activo(cls):
        \"\"\"Devuelve el primer negocio configurado (o None).\"\"\"
        return cls.objects.first()
"""

text = text.replace(needle, replacement)
path.write_text(text, encoding="utf-8")
print("updated")
