"""Dibujos del índice para las entradas de 1837 (Alcudia y Burdeos) y 1841 (Brook). No son fotos: no se han descargado ni se reproducen.
Los signos son los copiados en sus repositorios: CartaAlcudia1837/resultados/literal.txt (renglones 23,1-23,3 y 12,1) y
CartaBurdeos1837/transcripcion/img62_revision.txt (renglones 20-23). Los números de Brook, de CartaBrook1841/resultados/texto_unico.txt. Lo que vale cada signo va en rojo.
Uso: python3 -I analisis/figuras_1837.py ."""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont

raiz = pathlib.Path(sys.argv[1]).resolve(); S = raiz / "docs/img"; H = raiz.parent
P, TINTA, ROJO, GRIS = (246, 240, 226), (52, 40, 30), (190, 20, 20), (120, 105, 90)
D = "/System/Library/Fonts/Supplemental/"
def F(n, t): return ImageFont.truetype(D + n, t)
SIG, VAL, ROT = F("Georgia Italic.ttf", 40), F("Georgia Bold.ttf", 28), F("Georgia.ttf", 24)

def dibujo(filas, destino, clave=None, rotulos=()):
    """filas: lista de renglones; cada renglón, lista de (signo, valor). Con «clave», una fila gris en medio."""
    alto = 150 if clave else 112; M = 60; im = Image.new("RGB", (1400, 40 + alto * len(filas) + 6), P); g = ImageDraw.Draw(im)
    for n, fila in enumerate(filas):
        a = [max(g.textlength(s.replace("_", ""), SIG), g.textlength(v, VAL), 22) for s, v in fila]
        hueco = min(60, (1400 - 2 * M - sum(a)) / max(1, len(fila) - 1)); assert hueco > 5, (destino, n, hueco)
        x, y = M, 40 + alto * n
        for k, ((s, v), w) in enumerate(zip(fila, a)):
            c = x + w / 2; t = s.replace("_", ""); g.text((c, y + 34), t, font=SIG, fill=TINTA, anchor="ms")
            if "_" in s: g.line((c - 10, y + 43, c + 10, y + 43), fill=TINTA, width=3)
            if clave: g.text((c, y + 76), clave[n][k], font=ROT, fill=GRIS, anchor="ms")
            g.text((c, y + (116 if clave else 80)), v, font=VAL, fill=ROJO, anchor="ms"); x += w + hueco
    im.save(S / destino, quality=92); print(destino, im.size)

lit = {l.split("\t")[0]: l.split("\t") for l in (H / "CartaAlcudia1837/resultados/literal.txt").read_text(encoding="utf-8").splitlines() if "\t" in l}
def alc(*r): return [list(zip(lit[k][1], lit[k][3])) for k in r], [lit[k][2] for k in r]
f, c = alc("23,1", "23,2", "23,3"); dibujo(f, "1837_alcudia.jpg", c)
f, c = alc("12,1"); f[0], c[0] = f[0][:13], c[0][:13]; dibujo(f, "1837_alcudia_ejemplo.jpg", c)

bur = dict(l.split(" | ")[:2] for l in (H / "CartaBurdeos1837/transcripcion/img62_revision.txt").read_text(encoding="utf-8").splitlines() if l and l[0] != "#")
sys.path.insert(0, str(H / "CartaBurdeos1837/analisis")); sys.dont_write_bytecode = True
import tabla_v1 as t
def b(k): return [(s.rstrip("?"), t.T[s.rstrip("?")].strip("()")) for s in bur[k].split()]
dibujo([b("20"), b("21"), b("22"), b("23")], "1837_burdeos.jpg"); dibujo([b("22")[2:]], "1837_burdeos_ejemplo.jpg")

sys.path.insert(0, str(H / "CartaBrook1841/analisis"))
from clave import CLAVE
bro = [l.rstrip("_") for l in (H / "CartaBrook1841/resultados/texto_unico.txt").read_text(encoding="utf-8").splitlines()]
def k(ini):
    l = next(x for x in bro if x.startswith(ini)); o = []
    for w in l.strip(" —").split(" — "): o += ([("—", "")] if o else []) + [(n, CLAVE[int(n)]) for n in w.strip(".").split(".")]
    return o
dibujo([k("124.103"), k("118.100"), k("152.139")], "1841_brook.jpg"); dibujo([k("49.48.8")[:11]], "1841_ejemplo.jpg")
