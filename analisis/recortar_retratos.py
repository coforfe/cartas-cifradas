"""Recorta los retratos de datos/retratos a 240x300 en docs/img/retratos. Uso: python3 -I analisis/recortar_retratos.py .
Cada recorte: centro horizontal, borde de arriba y ancho, en fracción de la imagen."""
import json, pathlib, sys, unicodedata
from PIL import Image
raiz = pathlib.Path(sys.argv[1]).resolve(); R = {r["persona"]: r for r in json.loads((raiz / "docs/img/retratos/registro.json").read_text())}
C = {"Juan de Zúñiga": (.47,.125,.64), "Felipe IV": (.53,.06,.50), "Marqués de Aytona": (.49,.04,.56), "Isabel Clara Eugenia": (.52,.10,.62), "Fernando III": (.56,.11,.62), "Wallenstein": (.50,.03,.64),
 "Duque de Borbón": (.47,.13,.68), "Fernando de Austria": (.53,.01,.76), "Carlos V": (.34,.19,.46), "Delfín Francisco": (.46,.06,.72), "Enrique II": (.50,.04,.80), "Leonor de Austria": (.44,0,.72), "Anne de Montmorency": (.50,0,.76),
 "Duque de Alba": (.49,.02,.52), "Francisco de los Cobos": (.46,.04,.72), "Granvela": (.51,.06,.50), "Duque de Urbino": (.49,.13,.46), "Carlos III de Saboya": (.52,0,.95), "Francisco I": (.52,0,.66),
 "Nuncio Facchinetti": (.48,.055,.72), "Don Juan de Austria": (.49,.02,.50), "Catalina de Médicis": (.59,.06,.48), "Duque de Alençon": (.52,.03,.85), "Enrique III": (.46,.02,.50), "Mariscal de Montmorency": (.50,.02,.86),
 "Birague": (.48,.06,.66), "Retz": (.48,.04,.72), "Cheverny": (.56,.09,.72), "Cardenal Morone": (.51,.12,.60), "Felipe II": (.48,.02,.55), "Carlos Manuel I": (.54,.07,.72), "Felipe III": (.51,.10,.40),
 "Serafino": (.52,.13,.68), "Agostino Valier": (.49,.10,.50), "Baronio": (.50,.02,.88), "Pietro Aldobrandini": (.52,.02,.80), "Carlos Coloma": (.52,.02,.62), "Olivares": (.52,.12,.66),
 "Cardenal Borja": (.48,.09,.55), "Fernando II": (.36,.07,.50), "Urbano VIII": (.42,.04,.44), "Luis XIII": (.49,.01,.42), "Pascual de Aragón": (.52,.03,.44), "Carlos II": (.53,.06,.62),
 "Juan José de Austria": (.46,.10,.68), "Valenzuela": (.53,.10,.70), "Ramos del Manzano": (.475,.08,.34), "Medinaceli": (.47,.15,.62), "Osuna": (.53,.15,.66), "Alburquerque": (.47,.10,.62),
 "Pedro Ronquillo": (.505,.13,.72), "María de Módena": (.46,.06,.42),
 # los 32 del 1-1-2027
 "Adriano VI": (.54,.02,.62), "Fadrique Enríquez": (.48,.02,.62), "María de Hungría": (.51,.06,.78), "Viglius": (.50,.02,.62), "Andrea Doria": (.50,.03,.58), "Ferrante Gonzaga": (.53,0,.56), "María de Austria": (.47,.01,.56),
 "Maximiliano II": (.48,.01,.60), "Antonio de Granvela": (.46,.05,.66), "Manuel Filiberto": (.56,.02,.50), "Carlos IX": (.49,.03,.78), "Cosme I de Médici": (.50,0,.60), "Juan Andrea Doria": (.54,.17,.50), "Rodolfo II": (.53,.06,.66),
 "Lesdiguières": (.51,.02,.74), "Mayenne": (.54,.01,.74), "Enrique IV": (.53,.12,.62), "Turena": (.50,.06,.36), "La Noue": (.56,.03,.82), "Conde de Olivares": (.51,.10,.58), "Primer duque de Osuna": (.48,.12,.56), "Bromley": (.54,.04,.78),
 "Épernon": (.46,.03,.80), "Cristina de Francia": (.54,.06,.54), "Francisco de Melo": (.51,.11,.56), "Luis de Haro": (.53,.09,.60), "Villahermosa": (.51,.12,.58), "Leopoldo I": (.46,.11,.56), "Agurto": (.46,.03,.46), "Béjar": (.56,.02,.52),
 "Apodaca": (.53,.03,.58), "García de León y Pizarro": (.50,.08,.60)}
assert set(C) == set(R), set(C) ^ set(R)
def nombre(r):
    s = unicodedata.normalize("NFKD", r["persona"].lower()).encode("ascii", "ignore").decode().replace(" ", "_")
    return r["carta"].replace("-", "_") + "_" + s + ".jpg"
if __name__ == "__main__":
    for p, (cx, top, an) in C.items():
        i = Image.open(raiz / "datos/retratos" / R[p]["fichero"]).convert("RGB"); w, h = i.size; a = an * w; b = a * 1.25
        x = min(max(cx * w - a / 2, 0), w - a); y = min(top * h, h - b); assert y >= 0, p
        i.crop((round(x), round(y), round(x + a), round(y + b))).resize((240, 300), Image.LANCZOS).save(raiz / "docs/img/retratos" / nombre(R[p]), quality=88)
