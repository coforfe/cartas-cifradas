"""Cambia las fechas del subtítulo de las dos portadas (docs/img/portada_es.jpg y portada_en.jpg). Uso: python3 analisis/portada_fechas.py . 1524-1687"""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont
d = pathlib.Path(sys.argv[1]) / "docs/img"; F = ImageFont.truetype("/System/Library/Fonts/Supplemental/Baskerville.ttc", 36)
for f, t in (("portada_es.jpg", "la Corte española, "), ("portada_en.jpg", "Spanish Court, ")):
    i = Image.open(d / f).convert("RGB"); fondo = i.getpixel((20, 300)); g = ImageDraw.Draw(i)
    g.rectangle((50, 453, 560, 500), fill=fondo); g.text((58, 487), t + sys.argv[2], font=F, fill=(240, 228, 205), anchor="ls"); i.save(d / f, quality=92)
