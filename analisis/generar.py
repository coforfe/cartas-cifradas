"""Genera README.es.md y README.md a partir de cartas.py.
Uso: python3 -I analisis/generar.py ."""
import importlib.util, pathlib, sys

raiz = pathlib.Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("cartas", raiz / "analisis" / "cartas.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

T = {
 "es": dict(
  titulo="# Cartas en clave, 1530-1687", idioma="[English](README.md) · **Español**",
  entrada="Reyes, embajadores, un cardenal y algún conspirador escribían en cifra lo que nadie más debía leer. Aquí están reunidas las cartas de esta serie que ya hemos leído, por orden histórico. Cada una tiene una breve introducción, el momento en que se escribió, quién es quién y un enlace a su lectura completa.",
  aviso="> **Qué fiabilidad tienen.** Las claves se han reconstruido y se han comprobado en texto apartado de antemano. Las lecturas son de un modelo de Claude y **falta que las revise una persona experta**. Los originales están en la Biblioteca Nacional de España.",
  ir="**Ir a:** [Todas las cartas](#todas-las-cartas) · [Elegir por tema](#elegir-por-tema) · [Una a una](#una-a-una) · [Cómo se escribía en cifra](#cómo-se-escribía-en-cifra) · [Fuentes](#fuentes-del-contexto-histórico)",
  indice="## Todas las cartas", cab=["Fecha", "Carta", "De quién a quién", "Asunto", "Qué se lee"],
  temas="## Elegir por tema", una="## Una a una",
  porque="**Por qué se escribió.**", preocupa="**Qué preocupaba.**", quien="**Quién es quién**",
  leer="Leer la carta", clave="Ver la clave", estudio="Estudio completo", ancla="la-clave-y-el-sistema-de-cifrado", sufijo=".md", readme="README.es.md",
  volver="[↑ Todas las cartas](#todas-las-cartas)", foto="Foto: Biblioteca Nacional de España, {}, CC BY 4.0; recortada{}.", marca=" y con la marca añadida",
  cifra="""## Cómo se escribía en cifra

En estas cartas se ven dos maneras de escribir en cifra, y muchas mezclas de ambas:

- **Un signo por letra.** Es lo más sencillo. En algunas cartas, las letras más usadas tienen varios signos, para despistar. Así son las cartas de 1530, 1536, 1605 y 1632.
- **Signos para sílabas y palabras enteras.** «San» puede valer «la», y un número puede valer «cardenal» o «Francia». Así son, con variantes, las de 1573, 1575, 1624, 1675 y 1687.

A menudo solo va en cifra lo delicado, y el resto de la carta está en castellano corriente. La página de cada carta trae su clave completa y explica cómo se encontró.""",
  fuentes="## Fuentes del contexto histórico\n\nLo que dice cada carta sale de su propio estudio. El contexto es un resumen nuestro, con datos generales de la época y estas páginas de apoyo. Lo inferido va señalado.",
  final="""## Créditos y licencia

- **Los manuscritos y sus fotos:** [Biblioteca Nacional de España](https://bnedigital.bne.es/), CC BY 4.0.
- **Los textos y las figuras de esta página:** Carlos Ortega, [CC BY 4.0](LICENSE-CC-BY-4.0.md). El código, [MIT](LICENSE).
- Esta página se genera con `python3 -I analisis/generar.py .` a partir de [`analisis/cartas.py`](analisis/cartas.py). Se añadirán cartas a medida que se lean."""),
 "en": dict(
  titulo="# Letters in cipher, 1530-1687", idioma="**English** · [Español](README.es.md)",
  entrada="Kings, ambassadors, a cardinal and the odd conspirator wrote in cipher what nobody else was meant to read. This page gathers the letters of this series that we have read so far, in historical order. Each one has a short introduction, the moment when it was written, who is who, and a link to its full reading.",
  aviso="> **How reliable they are.** The keys have been reconstructed and tested on text set aside beforehand. The readings are by a Claude model and **have yet to be reviewed by an expert**. The originals are in the Biblioteca Nacional de España, the national library of Spain.",
  ir="**Go to:** [All the letters](#all-the-letters) · [Choose by theme](#choose-by-theme) · [One by one](#one-by-one) · [How people wrote in cipher](#how-people-wrote-in-cipher) · [Sources](#sources-for-the-historical-context)",
  indice="## All the letters", cab=["Date", "Letter", "From and to", "Subject", "How much can be read"],
  temas="## Choose by theme", una="## One by one",
  porque="**Why it was written.**", preocupa="**What was worrying them.**", quien="**Who is who**",
  leer="Read the letter", clave="See the key", estudio="Full study", ancla="the-key-and-the-cipher-system", sufijo=".en.md", readme="README.md",
  volver="[↑ All the letters](#all-the-letters)", foto="Photo: Biblioteca Nacional de España, {}, CC BY 4.0; cropped{}.", marca=", with the mark added",
  cifra="""## How people wrote in cipher

These letters show two ways of writing in cipher, and many mixtures of the two:

- **One sign per letter.** This is the simplest. In some letters the commonest letters of the alphabet have several signs, to mislead. The letters of 1530, 1536, 1605 and 1632 work like this.
- **Signs for syllables and whole words.** “San” may stand for “la”, and a number may stand for “cardinal” or “France”. The letters of 1573, 1575, 1624, 1675 and 1687 work like this, with variations.

Often only the delicate part is in cipher, and the rest of the letter is in ordinary Spanish. Each letter's page gives its full key and explains how it was found.""",
  fuentes="## Sources for the historical context\n\nWhat each letter says comes from its own study. The context is our summary, from general knowledge of the period and these supporting pages. What is inferred is marked as such.",
  final="""## Credits and licence

- **The manuscripts and their photographs:** [Biblioteca Nacional de España](https://bnedigital.bne.es/), CC BY 4.0.
- **The text and figures on this page:** Carlos Ortega, [CC BY 4.0](LICENSE-CC-BY-4.0.md). The code, [MIT](LICENSE).
- This page is generated with `python3 -I analisis/generar.py .` from [`analisis/cartas.py`](analisis/cartas.py). Letters will be added as they are read."""),
}

SIN_MARCA = {"1536_nieva.jpg", "1632_laxenburg.jpg"}
ids = [c["id"] for c in m.CARTAS]
assert len(ids) == len(set(ids))
for c in m.CARTAS:
    assert (raiz / "docs/img" / c["img"]).is_file(), c["img"]
    assert set(c["es"]) == set(c["en"]), c["id"]
    assert len(c["es"]["personas"]) == len(c["en"]["personas"]), c["id"]
for t in m.TEMAS:
    assert set(t["ids"]) <= set(ids), t

for L, t in T.items():
    por_id = {c["id"]: c[L] for c in m.CARTAS}
    o = [t["titulo"], "", t["idioma"], "", t["entrada"], "", t["aviso"], "", t["ir"], "", t["indice"], ""]
    o += ["| " + " | ".join(t["cab"]) + " |", "|:---:|:---|:---|:---|:---:|"]
    for c in m.CARTAS:
        d = c[L]
        a = d["a"]
        if a.split()[0] in ("El", "The", "Don") and not (L == "en" and a.startswith("Don")):
            a = a[0].lower() + a[1:]
        o.append(f"| {d['fecha']} | [{d['titulo']}](#carta-{c['id']}) | {d['de']} {'↔' if d.get('mutua') else '→'} {a} | {d['corto']} | {d['estado']} |")
    o += ["", t["temas"], ""]
    for x in m.TEMAS:
        o.append(f"- **{x[L]}:** " + " · ".join(f"[{por_id[i]['titulo']}](#carta-{i})" for i in x["ids"]))
    o += ["", t["una"], ""]
    for c in m.CARTAS:
        d, url = c[L], m.G + c["repo"]
        lect = f"{url}/blob/main/{c['lectura']}{t['sufijo']}"
        est = f"{url}/blob/main/{t['readme']}"
        mss = c["mss"] if L == "es" else c["mss_en"]
        o += [f"<a id=\"carta-{c['id']}\"></a>", "", f"### {d['fecha']} · {d['titulo']}", "",
              f"**{d['de']}** {'↔' if d.get('mutua') else '→'} **{d['a']}**  ", f"*{d['datos'][0].upper() + d['datos'][1:]}. {mss}.*", "", d["intro"], "",
              f"[![{d['alt']}](docs/img/{c['img']})]({lect})", "",
              f"*{d['pie']} {t['foto'].format(mss.split(',')[0], '' if c['img'] in SIN_MARCA else t['marca'])}*", "",
              f"{t['porque']} {d['contexto']}", "", f"{t['preocupa']} {d['problema']}", "", t["quien"], ""]
        o += [f"- *{a}:* {b}" for a, b in d["personas"]] + [""]
        if d.get("nota"):
            o += ["> " + d["nota"], ""]
        o += [f"➜ **[{t['leer']}]({lect})** · [{t['clave']}]({est}#{t['ancla']}) · [{t['estudio']}]({est})", "", t["volver"], "", "---", ""]
    o += [t["cifra"], "", t["fuentes"], ""]
    o += [f"- **{f[L]}:** " + " · ".join(f"[{n}]({u})" for n, u in v) for f, v in m.FUENTES]
    o += ["", t["final"], ""]
    (raiz / t["readme"]).write_text("\n".join(o), encoding="utf-8")
    print(t["readme"], len("\n".join(o).split()), "palabras")
