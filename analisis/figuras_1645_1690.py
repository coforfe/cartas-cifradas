"""Imágenes del índice para la carta de Briceño de 1645 y las de Fuensalida de 1690, desde las fotos de sus carpetas.
Uso: python3 -I analisis/figuras_1645_1690.py .

- 1645_briceno.jpg: principio de la cifra (AHNOB OSUNA,CT.7,D.17, imagen 002) junto al descifrado de la época (imagen 003).
- 1645_ejemplo.jpg: renglón 2 de la cifra con la salida literal de la tabla v3 (resultados/lectura_tabla_v3.txt, renglón 002_02).
- 1690_fuensalida.jpg: principio de la cifra D.145 (FRIAS,C.61, imagen 021) junto a su traducción de la época, D.146 (imagen 024).
- 1690_ejemplo.jpg: la figura d145_confianza.jpg de su repositorio, recortada, con «confianza» bajo el segundo recuadro.
Las posiciones de los valores están medidas a ojo sobre el recorte.
"""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont

raiz = pathlib.Path(sys.argv[1]).resolve(); S = raiz / "docs/img"; ROJO = (190, 20, 20)
F = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia Bold.ttf", 26)


def par(izq, caja_i, dch, caja_d, destino):
    a = Image.open(izq).convert("RGB").crop(caja_i); b = Image.open(dch).convert("RGB").crop(caja_d)
    h = min(a.height, b.height); a = a.resize((round(a.width * h / a.height), h), Image.LANCZOS); b = b.resize((round(b.width * h / b.height), h), Image.LANCZOS)
    o = Image.new("RGB", (a.width + 24 + b.width, h), "white"); o.paste(a, (0, 0)); o.paste(b, (a.width + 24, 0))
    o.resize((1400, round(h * 1400 / o.width)), Image.LANCZOS).save(S / destino, quality=88)


def ejemplo(foto, caja, valores, destino):
    b = Image.open(foto).convert("RGB").crop(caja); k = 1400 / b.width; b = b.resize((1400, round(b.height * k)), Image.LANCZOS)
    o = Image.new("RGB", (1400, b.height + 52), "white"); o.paste(b, (0, 0)); d = ImageDraw.Draw(o)
    for x, v in valores:
        d.text((x * k, b.height + 26), v, fill=ROJO, font=F, anchor="mm")
    o.save(S / destino, quality=90)


B = raiz.parent / "CartaBriceno1645/datos/raw/pares_3939447"; U = raiz.parent / "CartasFuensalida1688"
par(B / "002.jpg", (30, 96, 1069, 353), B / "003.jpg", (0, 20, 1018, 265), "1645_briceno.jpg")
ejemplo(B / "002.jpg", (80, 150, 650, 205),
        [(41, "pa"), (68, "pe"), (102, "l"), (150, "que"), (195, "se"), (229, "h"), (254, "a"), (284, "l"), (318, "lo"), (368, "en"),
         (408, "po"), (456, "de"), (497, "r"), (540, "de")], "1645_ejemplo.jpg")
R = U / "datos/raw/pares_3962173"
par(R / "021.jpg", (0, 260, 1150, 560), R / "024.jpg", (0, 200, 1086, 500), "1690_fuensalida.jpg")
ejemplo(U / "docs/img/d145_confianza.jpg", (40, 505, 980, 650), [(270, "con"), (325, "fi"), (398, "an"), (478, "za")], "1690_ejemplo.jpg")
print("hecho")
