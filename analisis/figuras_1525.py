"""Imágenes del índice para las cartas del abad de Nájera (1523-1526), desde las páginas de su carpeta (BNE, MSS/20213/21, CC BY 4.0).
Uso: python3 -I analisis/figuras_1525.py .

- 1525_najera.jpg: la misma figura que su README: cifra de la carta 14 de 1525 (p02b) junto a la hoja de «A Claro» (p04b).
- 1525_ejemplo.jpg: el primer renglón de cifra de esa carta, con lo que vale cada signo según la tabla de 1525
  (resultados/tabla_entrenamiento_v1.txt, bloque 25c14A): «confesso que todo lo». Las posiciones están medidas a ojo.
"""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont

raiz = pathlib.Path(sys.argv[1]).resolve(); S = raiz / "docs/img"; ROJO = (190, 20, 20)
F = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia Bold.ttf", 34)
P = raiz.parent / "CartasNajera1521/datos/derivados/paginas/bne_mss20213_21_1525_c14"

a = Image.open(P / "p02b.jpg").convert("RGB").crop((60, 445, 960, 655)); b = Image.open(P / "p04b.jpg").convert("RGB").crop((160, 310, 960, 580))
h = min(a.height, b.height); a = a.resize((round(a.width * h / a.height), h)); b = b.resize((round(b.width * h / b.height), h))
o = Image.new("RGB", (a.width + 24 + b.width, h), "white"); o.paste(a, (0, 0)); o.paste(b, (a.width + 24, 0))
o.resize((1400, round(h * 1400 / o.width)), Image.LANCZOS).save(S / "1525_najera.jpg", quality=88)

c = Image.open(P / "p02b.jpg").convert("RGB").crop((420, 487, 920, 514)); k = 1400 / c.width; c = c.resize((1400, round(c.height * k)), Image.LANCZOS)
o = Image.new("RGB", (1400, c.height + 60), "white"); o.paste(c, (0, 0)); d = ImageDraw.Draw(o)
for x, v in [(134, "c"), (145, "o"), (164, "n"), (179, "f"), (193, "e"), (205, "s"), (215, "o"), (246, "q"), (259, "u"), (286, "e"),
             (312, "t"), (334, "o"), (354, "d"), (375, "o"), (389, "l"), (402, "o")]:
    d.text((x * k, c.height + 30), v, fill=ROJO, font=F, anchor="mm")
o.save(S / "1525_ejemplo.jpg", quality=90)
print("hecho")
