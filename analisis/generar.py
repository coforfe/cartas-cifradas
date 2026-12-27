"""Genera README.es.md y README.md a partir de cartas.py.
Uso: python3 -I analisis/generar.py ."""
import importlib.util, pathlib, sys

raiz = pathlib.Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("cartas", raiz / "analisis" / "cartas.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
spec = importlib.util.spec_from_file_location("tecnicas", raiz / "analisis" / "tecnicas.py")
q = importlib.util.module_from_spec(spec); spec.loader.exec_module(q)

T = {
 "es": dict(
  titulo="# Cartas en clave, 1530-1687", idioma="[English](README.md) · **Español**",
  portada="![Portada: cinco renglones de cartas en cifra de 1536, 1573, 1575, 1632 y 1687](docs/img/portada_es.jpg)",
  entrada="Un rescate real, un papel que había que quemar, un espía del que nadie se fía, un papa que agoniza. Reyes, embajadores y cardenales escribían en cifra lo que nadie más debía leer, y muchas de esas cartas siguen en los archivos sin que se sepa qué dicen.\n\nAquí están reunidas las que ya hemos leído, por orden histórico. De cada una se cuenta **por qué se escribió**, **qué preocupaba en la Corte**, **quién es quién** y **con qué técnica se ocultó**, con un enlace a la lectura completa.",
  intro="""## Qué es una carta en cifra

En los siglos XVI y XVII una carta de Londres o de Roma a Madrid viajaba durante días o semanas en manos de un correo, y por el camino la podían robar, abrir o copiar. Por eso lo delicado se escribía con signos. Quien enviaba y quien recibía tenían la misma **tabla de equivalencias**, la *clave*: este signo es una letra, aquel es una sílaba, este número es «el rey de Francia». Un secretario cifraba, y otro descifraba al llegar.

A menudo solo va en cifra una parte, y el resto está en castellano corriente. Eso deja ver qué temían que se supiera.

El problema de hoy es que **la carta se ha conservado y la tabla no**, o nadie sabe dónde está. Tenemos la página llena de signos, sabemos más o menos quién escribe y cuándo, y hay que reconstruir la tabla para volver a leerla.

## Cómo se vuelve a leer

1. **Mirar.** Se amplían las fotos y se copian los signos uno a uno, distinguiendo rayas, puntos y colas. Es lo más lento, y un signo mal copiado estropea la palabra.
2. **Contar.** En castellano la *e* y la *a* salen mucho más que las demás letras. Si cada letra tiene un solo signo, las cuentas la delatan. Por eso los secretarios daban varios signos a las letras más usadas o cifraban sílabas enteras.
3. **Buscar un apoyo.** Una palabra que se repite, el orden de la tabla o, con suerte, otra carta con la misma clave que lleve la solución de la época. Cuatro de estas diez claves salieron de una carta así.
4. **Proponer una tabla y ponerla a prueba.** Se aparta un trozo sin mirarlo, se cierra la clave con el resto y se ve si también da castellano en lo apartado. Que unas sílabas suenen bien no basta: por azar aparecen palabras en cualquier sitio.
5. **Contar qué dice y qué no se sabe.** Lo dudoso se marca, y lo que no se lee se deja sin leer.""",
  aviso="> **Qué fiabilidad tienen.** Las claves se han reconstruido y se han comprobado en texto apartado de antemano. Las lecturas son de un modelo de Claude y **falta que las revise una persona experta**. Los originales están en la Biblioteca Nacional de España.",
  ir="**Ir a:** [Qué es una carta en cifra](#qué-es-una-carta-en-cifra) · [Cómo se vuelve a leer](#cómo-se-vuelve-a-leer) · [Todas las cartas](#todas-las-cartas) · [Elegir por tema](#elegir-por-tema) · [Las técnicas](#las-técnicas-de-un-vistazo) · [Una a una](#una-a-una) · [Cyphersolver y la Biblioteca Nacional](#de-dónde-vienen-y-adónde-van)",
  tecnica="**Cómo se cifró.**", ficha_cy="Solución en Cyphersolver", aviso_cy="Aviso enviado", valores=" y con los valores añadidos",
  indice="## Todas las cartas", cab=["Fecha", "Carta", "De quién a quién", "Asunto", "Qué se lee", "Solución en Cyphersolver"], ver="Ver ficha",
  temas="## Elegir por tema", una="## Una a una",
  porque="**Por qué se escribió.**", preocupa="**Qué preocupaba.**", quien="**Quién es quién**",
  leer="Leer la carta", clave="Ver la clave", estudio="Estudio completo", ancla="la-clave-y-el-sistema-de-cifrado", sufijo=".md", readme="README.es.md",
  volver="[↑ Todas las cartas](#todas-las-cartas)", foto="Foto: Biblioteca Nacional de España, {}, CC BY 4.0; recortada{}.", marca=" y con la marca añadida",
  cifra="""## Las técnicas, de un vistazo

De la más sencilla a la más trabajada. Casi todas las cartas mezclan varias, y la página de cada una trae su tabla completa.

| Técnica | En qué consiste | Ejemplo | Cartas |
|:---|:---|:---|:---:|
| **Sustitución simple** | Cada letra tiene un signo, siempre el mismo | «duda» → r2rq | [1536](#carta-1536) · [1632](#carta-1632) |
| **Homófonos** | Las letras más usadas tienen varios signos, para que contar no las delate | la *e* de 1605: un 5, un 4 o un triángulo | [1530](#carta-1530) · [1605](#carta-1605) · [1624](#carta-1624) · [1687](#carta-1687) |
| **Nulos** | Signos que no valen nada, puestos para despistar | en París, los que llevan dos puntos encima | [1530](#carta-1530) · [París, 1575](#carta-1575-paris) · [Génova, 1575](#carta-1575-genova) · [1675](#carta-1675) |
| **Sílabas con marca** | El signo da la consonante, y una cruz, un punto o una cola, la vocal | 21 con cruz → «te»; con cola larga → «ta» | [1573](#carta-1573) · [París, 1575](#carta-1575-paris) · [Génova, 1575](#carta-1575-genova) |
| **Sílabas cambiadas** | Se escribe una sílaba y se lee otra con la misma vocal | san, sen, sin → «la», «le», «li» | [1624](#carta-1624) · [1675](#carta-1675) · [1687](#carta-1687) |
| **Nomenclátor** | Una lista de palabras, títulos y lugares con número o signo propio | 122 → «Francia» | [1573](#carta-1573) · [París, 1575](#carta-1575-paris) · [Génova, 1575](#carta-1575-genova) · [1624](#carta-1624) · [1687](#carta-1687) |

La técnica no mejora sin más con los años: la cifra de 1632 es casi tan sencilla como la de 1536, y la de 1573 es mucho más elaborada que ambas. Dependía de quién escribía y de qué tabla tenía a mano.""",
  destino="""## De dónde vienen y adónde van

**Cyphersolver, donde se plantean los problemas.** [Cyphersolver](https://cyphersolver.com/) es un proyecto abierto que reúne cifras históricas de muchos archivos: unas ya leídas y miles aún pendientes, cada una con su ficha. Lo lleva Daniel Bourdeau, con Brice Dudout, George Lasry y otros colaboradores, y cualquiera puede proponer una solución o completar una lectura a medias. Nueve de estas diez entradas estaban en su catálogo como pendientes; la otra, la de 1675, es de un tomo que Brice Dudout ya había leído en parte. Al terminar cada una mandamos allí la clave y la lectura, para que otros puedan revisarlas. Las diez están ya registradas, con su enlace en la [tabla de cartas](#todas-las-cartas) y al pie de cada una.

Su cuenta es más estricta que la nuestra: solo vale la palabra que la clave da entera y sin dudas. Por eso allí la mayoría consta como «leída en parte», aunque aquí digamos que se lee entera o casi entera. Repiten el paso de la clave al texto; los signos y la lectura siguen pendientes de que los revise una persona.

**La Biblioteca Nacional de España, que guarda las cartas.** Todas están en su colección de manuscritos. Cuando una queda leída, enviamos una nota a la Biblioteca con la signatura, los folios, la clave y la lectura, por si le sirve para la ficha del manuscrito y para quien venga después a consultarlo.

**Nada de esto habría sido posible sin la digitalización.** La Biblioteca Nacional ofrece estos manuscritos en la [Biblioteca Digital Hispánica](https://bnedigital.bne.es/), en buena resolución, gratis y con licencia abierta. Gracias a eso, cualquiera puede ampliar desde su casa un signo de 1530, comprobar si la lectura es correcta y corregirla. Es un trabajo discreto y muy valioso, y merece reconocimiento: cada tomo digitalizado abre la puerta a leer cartas que nadie había podido leer en siglos.

**¿Ves un error, o sabes algo más de una carta?** Se agradece mucho. Se puede abrir un aviso (*issue*) en la página de la carta.""",
  fuentes="## Fuentes del contexto histórico\n\nLo que dice cada carta sale de su propio estudio. El contexto es un resumen nuestro, con datos generales de la época y estas páginas de apoyo. Lo inferido va señalado.",
  final="""## Créditos y licencia

- **Los manuscritos y sus fotos:** [Biblioteca Nacional de España](https://bnedigital.bne.es/), CC BY 4.0.
- **Los textos y las figuras de esta página:** Carlos Ortega, [CC BY 4.0](LICENSE-CC-BY-4.0.md). El código, [MIT](LICENSE).
- Esta página se genera con `python3 -I analisis/generar.py .` a partir de [`analisis/cartas.py`](analisis/cartas.py). Se añadirán cartas a medida que se lean."""),
 "en": dict(
  titulo="# Letters in cipher, 1530-1687", idioma="**English** · [Español](README.es.md)",
  portada="![Cover: five lines from letters in cipher of 1536, 1573, 1575, 1632 and 1687](docs/img/portada_en.jpg)",
  entrada="A royal ransom, a paper that should have been burned, a spy nobody trusts, a dying pope. Kings, ambassadors and cardinals wrote in cipher what nobody else was meant to read, and many of those letters are still in the archives without anyone knowing what they say.\n\nThis page gathers the ones we have read so far, in historical order. For each one we tell **why it was written**, **what was worrying the Court**, **who is who** and **which technique was used to hide it**, with a link to the full reading.",
  intro="""## What a letter in cipher is

In the sixteenth and seventeenth centuries a letter from London or Rome to Madrid spent days or weeks in the hands of a courier, and on the way it could be stolen, opened or copied. So the delicate parts were written in signs. Sender and recipient had the same **table of equivalents**, the *key*: this sign is a letter, that one is a syllable, this number is “the King of France”. One secretary enciphered, and another deciphered on arrival.

Often only part of the letter is in cipher, and the rest is in ordinary Spanish. That shows what they were afraid might become known.

Today's problem is that **the letter has survived and the table has not**, or nobody knows where it is. We have a page full of signs, we know more or less who is writing and when, and the table has to be rebuilt before the letter can be read again.

## How it is read again

1. **Look.** The photographs are enlarged and the signs copied one by one, telling strokes, dots and tails apart. It is the slowest part, and one badly copied sign spoils the word.
2. **Count.** In Spanish, *e* and *a* turn up far more often than the other letters. If each letter has a single sign, the counts give it away. That is why secretaries gave several signs to the commonest letters, or enciphered whole syllables.
3. **Find a foothold.** A word that keeps coming back, the order of the table or, with luck, another letter in the same key that carries the solution of the time. Four of these ten keys came from a letter like that.
4. **Propose a table and put it to the test.** A stretch is set aside unseen, the key is settled with the rest, and then we see whether it also gives Spanish in the part set aside. It is not enough that some syllables sound right: words turn up anywhere by chance.
5. **Say what it says and what is not known.** Doubtful readings are marked, and what cannot be read is left unread.""",
  aviso="> **How reliable they are.** The keys have been reconstructed and tested on text set aside beforehand. The readings are by a Claude model and **have yet to be reviewed by an expert**. The originals are in the Biblioteca Nacional de España, the national library of Spain.",
  ir="**Go to:** [What a letter in cipher is](#what-a-letter-in-cipher-is) · [How it is read again](#how-it-is-read-again) · [All the letters](#all-the-letters) · [Choose by theme](#choose-by-theme) · [The techniques](#the-techniques-at-a-glance) · [One by one](#one-by-one) · [Cyphersolver and the national library](#where-they-come-from-and-where-they-go)",
  tecnica="**How it was enciphered.**", ficha_cy="Solution on Cyphersolver", aviso_cy="Notice sent", valores=", with the values added",
  indice="## All the letters", cab=["Date", "Letter", "From and to", "Subject", "How much can be read", "Solution on Cyphersolver"], ver="See entry",
  temas="## Choose by theme", una="## One by one",
  porque="**Why it was written.**", preocupa="**What was worrying them.**", quien="**Who is who**",
  leer="Read the letter", clave="See the key", estudio="Full study", ancla="the-key-and-the-cipher-system", sufijo=".en.md", readme="README.md",
  volver="[↑ All the letters](#all-the-letters)", foto="Photo: Biblioteca Nacional de España, {}, CC BY 4.0; cropped{}.", marca=", with the mark added",
  cifra="""## The techniques at a glance

From the simplest to the most elaborate. Almost every letter mixes several, and each letter's page gives its full table.

| Technique | How it works | Example | Letters |
|:---|:---|:---|:---:|
| **Simple substitution** | Each letter has one sign, always the same | “duda” → r2rq | [1536](#carta-1536) · [1632](#carta-1632) |
| **Homophones** | The commonest letters have several signs, so that counting does not give them away | the *e* of 1605: a 5, a 4 or a triangle | [1530](#carta-1530) · [1605](#carta-1605) · [1624](#carta-1624) · [1687](#carta-1687) |
| **Nulls** | Signs that mean nothing, put there to mislead | in Paris, those with two dots above | [1530](#carta-1530) · [Paris, 1575](#carta-1575-paris) · [Genoa, 1575](#carta-1575-genova) · [1675](#carta-1675) |
| **Syllables with a mark** | The sign gives the consonant, and a cross, a dot or a tail gives the vowel | 21 with a cross → “te”; with a long tail → “ta” | [1573](#carta-1573) · [Paris, 1575](#carta-1575-paris) · [Genoa, 1575](#carta-1575-genova) |
| **Swapped syllables** | One syllable is written and another with the same vowel is read | san, sen, sin → “la”, “le”, “li” | [1624](#carta-1624) · [1675](#carta-1675) · [1687](#carta-1687) |
| **Nomenclator** | A list of words, titles and places with a number or sign of their own | 122 → “Francia” | [1573](#carta-1573) · [Paris, 1575](#carta-1575-paris) · [Genoa, 1575](#carta-1575-genova) · [1624](#carta-1624) · [1687](#carta-1687) |

The technique does not simply improve over the years: the cipher of 1632 is almost as simple as that of 1536, and the one of 1573 is far more elaborate than both. It depended on who was writing and which table they had to hand.""",
  destino="""## Where they come from and where they go

**Cyphersolver, where the problems are posed.** [Cyphersolver](https://cyphersolver.com/) is an open project that gathers historical ciphers from many archives: some already read and thousands still pending, each with its own entry. It is run by Daniel Bourdeau, with Brice Dudout, George Lasry and other contributors, and anyone can propose a solution or finish a partial reading. Nine of these ten entries were pending in its catalogue; the other one, of 1675, belongs to a volume that Brice Dudout had already read in part. When each one is finished we send the key and the reading there, so that others can check them. All ten are now recorded, with a link in the [table of letters](#all-the-letters) and at the foot of each one.

Their count is stricter than ours: a word only counts if the key gives it whole and without doubt. That is why most of them appear there as “read in part”, even where we say here that all or almost all can be read. They repeat the step from key to text; the signs and the reading still have to be checked by a person.

**The Biblioteca Nacional de España, which keeps the letters.** All of them are in the manuscript collection of the national library of Spain. When one has been read, we send the library a note with the shelfmark, the folios, the key and the reading, in case it is useful for the manuscript's record and for whoever comes to consult it later.

**None of this would have been possible without digitisation.** The library offers these manuscripts in the [Biblioteca Digital Hispánica](https://bnedigital.bne.es/), in good resolution, free of charge and under an open licence. Thanks to that, anyone can enlarge a sign from 1530 at home, check whether the reading is right and correct it. It is quiet and very valuable work, and it deserves recognition: every volume digitised opens the door to letters that nobody had been able to read for centuries.

**Have you spotted an error, or do you know more about a letter?** We would be very grateful. You can open an issue on the letter's own page.""",
  fuentes="## Sources for the historical context\n\nWhat each letter says comes from its own study. The context is our summary, from general knowledge of the period and these supporting pages. What is inferred is marked as such.",
  final="""## Credits and licence

- **The manuscripts and their photographs:** [Biblioteca Nacional de España](https://bnedigital.bne.es/), CC BY 4.0.
- **The text and figures on this page:** Carlos Ortega, [CC BY 4.0](LICENSE-CC-BY-4.0.md). The code, [MIT](LICENSE).
- This page is generated with `python3 -I analisis/generar.py .` from [`analisis/cartas.py`](analisis/cartas.py). Letters will be added as they are read."""),
}

SIN_MARCA = {"1536_nieva.jpg", "1632_laxenburg.jpg"}
ids = [c["id"] for c in m.CARTAS]
assert len(ids) == len(set(ids)) and set(ids) == set(q.TECNICAS)
for c in m.CARTAS:
    assert (raiz / "docs/img" / c["img"]).is_file(), c["img"]
    c["ejemplo"] = c["id"].replace("-", "_") + "_ejemplo.jpg"
    assert (raiz / "docs/img" / c["ejemplo"]).is_file(), c["ejemplo"]
    assert set(c["es"]) == set(c["en"]), c["id"]
    assert len(c["es"]["personas"]) == len(c["en"]["personas"]), c["id"]
for t in m.TEMAS:
    assert set(t["ids"]) <= set(ids), t

for L, t in T.items():
    por_id = {c["id"]: c[L] for c in m.CARTAS}
    o = [t["titulo"], "", t["idioma"], "", t["portada"], "", t["entrada"], "", t["ir"], "", t["aviso"], "", t["intro"], "", t["indice"], ""]
    o += ["| " + " | ".join(t["cab"]) + " |", "|:---:|:---|:---|:---|:---:|:---:|"]
    for c in m.CARTAS:
        d = c[L]
        a = d["a"]
        if a.split()[0] in ("El", "The", "Don") and not (L == "en" and a.startswith("Don")):
            a = a[0].lower() + a[1:]
        o.append(f"| {d['fecha']} | [{d['titulo']}](#carta-{c['id']}) | {d['de']} {'↔' if d.get('mutua') else '→'} {a} | {d['corto']} | {d['estado']} | [{t['ver']}]({q.TECNICAS[c['id']]['ficha']}) |")
    o += ["", t["temas"], ""]
    for x in m.TEMAS:
        o.append(f"- **{x[L]}:** " + " · ".join(f"[{por_id[i]['titulo']}](#carta-{i})" for i in x["ids"]))
    o += ["", t["cifra"], "", t["una"], ""]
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
        nombre, texto, alt, pie = q.TECNICAS[c["id"]][L]
        numeros = q.TECNICAS[c["id"]]["aviso"]
        avisos = " · ".join(f"[{t['aviso_cy']}{f' ({k})' if len(numeros) > 1 else ''}]({q.AVISOS}{n})" for k, n in enumerate(numeros, 1))
        o += [f"- *{a}:* {b}" for a, b in d["personas"]] + [""]
        o += [f"{t['tecnica']} *{nombre}.* {texto}", "", f"![{alt}](docs/img/{c['ejemplo']})", "",
              f"*{pie} {t['foto'].format(mss.split(',')[0], t['valores'])}*", ""]
        if d.get("nota"):
            o += ["> " + d["nota"], ""]
        o += [f"➜ **[{t['leer']}]({lect})** · [{t['clave']}]({est}#{t['ancla']}) · [{t['estudio']}]({est}) · [{t['ficha_cy']}]({q.TECNICAS[c['id']]['ficha']}) · {avisos}", "", t["volver"], "", "---", ""]
    o += [t["destino"], "", t["fuentes"], ""]
    o += [f"- **{f[L]}:** " + " · ".join(f"[{n}]({u})" for n, u in v) for f, v in m.FUENTES]
    o += ["", t["final"], ""]
    (raiz / t["readme"]).write_text("\n".join(o), encoding="utf-8")
    print(t["readme"], len("\n".join(o).split()), "palabras")
