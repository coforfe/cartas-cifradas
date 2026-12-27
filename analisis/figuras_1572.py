"""Recortes de la carta de Venecia de 1572 (BNE Mss/783, f. 259), desde las fotos guardadas en CartaRoma1573. Uso: python3 -I analisis/figuras_1572.py ."""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont
raiz = pathlib.Path(sys.argv[1]).resolve(); F = raiz.parent / "CartaRoma1573/datos/derivados"; S = raiz / "docs/img"; ROJO = (190, 20, 20)
a = Image.open(F / "img221.jpeg").convert("RGB").crop((1820, 860, 3170, 1262)); k = 1400 / a.width; a = a.resize((1400, round(a.height * k)), Image.LANCZOS)
q = [(x - 20, y - 20) for x, y in ((398, 68), (1325, 48), (1330, 121), (400, 146))]
ImageDraw.Draw(a).polygon([(x * k, y * k) for x, y in q], outline=ROJO, width=4); a.save(S / "1572_venecia.jpg", quality=88)
x0, y0 = 740, 1268; b = Image.open(F / "img222.jpeg").convert("RGB").crop((x0, y0, 1622, 1352)).rotate(1.6, Image.BICUBIC, fillcolor=(205, 195, 165)); k = 1400 / b.width; b = b.resize((1400, round(b.height * k)), Image.LANCZOS)
o = Image.new("RGB", (1400, b.height + 56), "white"); o.paste(b, (0, 0)); d = ImageDraw.Draw(o); f = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia Bold.ttf", 28)
for x, v in ((308, "e"), (348, "s"), (398, "me"), (462, "ne"), (520, "s"), (590, "te"), (640, "r"), (693, "le"), (765, "va"), (822, "r"), (887, "to"), (945, "da"), (994, "s"), (1036, "e"), (1080, "s"), (1135, "te")):
    d.text(((x + 450 - x0) * k, b.height + 26), v, fill=ROJO, font=f, anchor="mm")
o.save(S / "1572_ejemplo.jpg", quality=90)
