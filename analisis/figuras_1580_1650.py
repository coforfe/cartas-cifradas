"""Imágenes del índice para la carta de Roma de 1580 y las cartas de Cárdenas de 1650-1653, desde las fotos y figuras de sus carpetas.
Uso: python3 -I analisis/figuras_1580_1650.py .

- 1580_roma.jpg y 1650_londres.jpg: la figura principal de cada repositorio, a 1400 px de ancho.
- 1580_ejemplo.jpg: renglón 2 de la h. 36v (BNE MSS/18181, imagen 41) con la salida literal de la clave (resultados/edicion_v2.txt, tramo A), con la corrección de la v3: el 11 con cruz vale «ga».
- 1650_ejemplo.jpg: renglón 2 de la cifra de la carta 11 (AHNOB OSUNA,CT.13,D.1, imagen 63) con la salida literal de la tabla B
  (resultados/lecturas_v1/carta11.txt, renglón 063_02).
Las posiciones de los valores están medidas a ojo sobre el recorte.
"""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont

raiz = pathlib.Path(sys.argv[1]).resolve(); S = raiz / "docs/img"; ROJO = (190, 20, 20)
F = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia Bold.ttf", 26)


def ancho(origen, destino):
    a = Image.open(origen).convert("RGB"); a.resize((1400, round(a.height * 1400 / a.width)), Image.LANCZOS).save(S / destino, quality=88)


def ejemplo(foto, caja, valores, destino):
    b = Image.open(foto).convert("RGB").crop(caja); k = 1400 / b.width; b = b.resize((1400, round(b.height * k)), Image.LANCZOS)
    o = Image.new("RGB", (1400, b.height + 52), "white"); o.paste(b, (0, 0)); d = ImageDraw.Draw(o)
    for x, v in valores:
        d.text((x * k, b.height + 26), v, fill=ROJO, font=F, anchor="mm")
    o.save(S / destino, quality=90)


Z = raiz.parent / "CartasZuniga1579"; C = raiz.parent / "CartasCardenas1650"
ancho(Z / "docs/img/carta_1580_cifra_y_descifrado.jpg", "1580_roma.jpg")
ancho(C / "docs/img/cartas_1650_cifra_y_descifrado.jpg", "1650_londres.jpg")
ejemplo(Z / "datos/derivados/img041.png", (250, 255, 1110, 318),
        [(80, "tra"), (144, "ta"), (190, "mi"), (221, "en"), (267, "to"), (393, "del"), (430, "le"), (464, "ga"), (519, "do"), (577, "si"),
         (636, "no"), (697, "to"), (737, "da"), (800, "satisf.")], "1580_ejemplo.jpg")
ejemplo(C / "datos/raw/pares_3939367/063.jpg", (230, 1305, 1184, 1365),
        [(102, "es"), (136, "que"), (184, "el"), (238, "rey"), (293, "no"), (334, "a"), (382, "sa"), (436, "li"), (487, "do"), (532, "de"),
         (586, "es"), (637, "co"), (678, "ci"), (722, "a"), (756, "se"), (818, "gu"), (855, "n"), (899, "lo"), (940, "s")], "1650_ejemplo.jpg")
print("hecho")
