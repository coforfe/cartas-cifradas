"""Dibujos del índice para la carta de Farnesio de 1580 (Simancas, EST,LEG,1416,225). No son fotos: la carta solo se ha mirado en PARES.
Signos y valores salen de su repositorio: CartaFarnesio1580/transcripcion/consenso_v1.txt (renglones p4.28-p4.30) y analisis/tabla_farnesio_v3.py.
Las formas son esquemáticas, como en CartaFarnesio1580/docs/img/silabas.svg. Lo que vale cada signo va en rojo.
Uso: python3 -I analisis/figuras_1580_farnesio.py ."""
import pathlib, re, sys
from PIL import Image, ImageDraw, ImageFont

raiz = pathlib.Path(sys.argv[1]).resolve(); S = raiz / "docs/img"; C = raiz.parent / "CartaFarnesio1580"
sys.path.insert(0, str(C / "analisis")); sys.dont_write_bytecode = True
import tabla_farnesio_v3 as T

P, TINTA, ROJO = (246, 240, 226), (52, 40, 30), (190, 20, 20)
D = "/System/Library/Fonts/Supplemental/"
SIG, VAL = ImageFont.truetype(D + "Georgia Italic.ttf", 38), ImageFont.truetype(D + "Georgia Bold.ttf", 25)
ren = {l.split()[0]: l.split()[1:] for l in (C / "transcripcion/consenso_v1.txt").read_text(encoding="utf-8").splitlines() if re.match(r"p\d\.\d\d ", l)}


def signos(k, desde=0, hasta=None):
    o = []
    for g, _, v, _ in T.renglon(k, ren[k]):
        z = re.fullmatch(r"(\d+|[a-z]+?)([.+bei]?)([=^v':*]?)", T.notacion(g).replace("?", ""))
        assert z, (k, g)
        o.append((z.group(1) + {"i": "ı"}.get(z.group(2), z.group(2)), z.group(3), v))
    return o[desde:hasta]


def encima(g, c, y, m):
    """La marca de encima: ángulo n, raya s, uve r, rasgo l, dos puntos (doble) o cruz (palabra entera)."""
    L = {"^": [(-9, 8, 0, -4), (0, -4, 9, 8)], "=": [(-12, 2, 12, 2)], "v": [(-8, -4, 0, 8), (0, 8, 8, -4)], "'": [(-4, 9, 7, -5)], "*": [(-9, 2, 9, 2), (0, -7, 0, 11)], "": []}
    if m == ":":
        for d in (-6, 6): g.ellipse((c + d - 3, y - 1, c + d + 3, y + 5), fill=TINTA)
    else:
        for a, b, x, z in L[m]: g.line((c + a, y + b, c + x, y + z), fill=TINTA, width=3)


def dibujo(filas, destino):
    M, alto = 45, 122; im = Image.new("RGB", (1400, 30 + alto * len(filas)), P); g = ImageDraw.Draw(im)
    for n, fila in enumerate(filas):
        a = [max(g.textlength(s, SIG), g.textlength(v, VAL), 20) for s, _, v in fila]
        hueco = min(46, (1400 - 2 * M - sum(a)) / max(1, len(fila) - 1)); assert hueco > 7, (destino, n, hueco)
        x, y = M, 30 + alto * n
        for (s, m, v), w in zip(fila, a):
            c = x + w / 2; g.text((c, y + 50), s, font=SIG, fill=TINTA, anchor="ms"); encima(g, c, y + 8, m)
            g.text((c, y + 90), v, font=VAL, fill=ROJO, anchor="ms"); x += w + hueco
    im.save(S / destino, quality=92); print(destino, im.size)


dibujo([signos("p4.28"), signos("p4.29"), signos("p4.30", 0, 15)], "1580_farnesio.jpg")
dibujo([signos("p4.28", 4, 21)], "1580_farnesio_ejemplo.jpg")
