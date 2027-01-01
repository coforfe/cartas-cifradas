"""Genera README.es.md y README.md a partir de cartas.py.
Uso: python3 -I analisis/generar.py ."""
import importlib.util, json, pathlib, re, sys, unicodedata, urllib.parse

raiz = pathlib.Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("cartas", raiz / "analisis" / "cartas.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
spec = importlib.util.spec_from_file_location("tecnicas", raiz / "analisis" / "tecnicas.py")
q = importlib.util.module_from_spec(spec); spec.loader.exec_module(q)
spec = importlib.util.spec_from_file_location("retratos", raiz / "analisis" / "retratos.py")
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
REG = {r["persona"]: r for r in json.loads((raiz / "docs/img/retratos/registro.json").read_text(encoding="utf-8"))}

spec = importlib.util.spec_from_file_location("biografias", raiz / "analisis" / "biografias.py")
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)

spec = importlib.util.spec_from_file_location("resenas", raiz / "analisis" / "resenas.py")
rs = importlib.util.module_from_spec(spec); spec.loader.exec_module(rs)
rs.montar(m, q, g, b)

def biografia(i, L):
    """(dirección, aclaración) de la biografía en el idioma de la página o, si no la hay, en otro."""
    x = b.BIO[i]; l = L if L in x else next(k for k in ("es", "en", "fr", "it", "nl") if k in x)
    u = x[l] if x[l].startswith("https://") else f"https://{l}.wikipedia.org/wiki/" + urllib.parse.quote(x[l].replace(" ", "_"), safe="_,-'")
    n = [T[L]["titulo_nob"]] * bool(x.get("titulo")) + ([] if l == L else [T[L]["idiomas"][l]])
    return u.replace("(", "%28").replace(")", "%29").replace("'", "%27"), f" ({', '.join(n)})" if n else ""

def enlazar(texto, cola, L):
    def f(z):
        i = cola.pop(0)
        if i is None: return z.group(0)
        u, n = biografia(i, L)
        return f"**[{z.group(1)}]({u})**{n}"
    return re.sub(r"\*\*(.+?)\*\*", f, texto)

def fichero(p):
    s = unicodedata.normalize("NFKD", p.lower()).encode("ascii", "ignore").decode().replace(" ", "_")
    return "docs/img/retratos/" + REG[p]["carta"].replace("-", "_") + "_" + s + ".jpg"

def galeria(lista, L):
    """Tabla HTML de retratos, en filas de cinco como mucho."""
    if not lista: return []
    n = len(lista); filas = -(-n // 5); por = -(-n // filas); o = ['<table align="center">']
    for k in range(0, n, por):
        o.append("<tr>")
        for p, nes, pes, nen, pen in lista[k:k + por]:
            nom, pap = (nes, pes) if L == "es" else (nen, pen)
            o.append(f'<td align="center" valign="top" width="130"><a href="{REG[p]["page"]}"><img src="{fichero(p)}" width="110" alt="{T[L]["retrato_de"]} {nom}"></a><br><sub><b><a href="{biografia(b.RETRATOS[p], L)[0]}">{nom}</a></b><br>{pap}</sub></td>')
        o.append("</tr>")
    return o + ["</table>"]

T = {
 "es": dict(
  titulo="# Cartas en clave, 1517-1897", idioma="[English](README.md) · **Español**",
  video="""<p align="center"><a href="https://cdn.jsdelivr.net/gh/coforfe/cartas-cifradas@92fae60/docs/video/cartas_en_clave_es.mp4"><img src="docs/img/video_es.jpg" width="640" alt="Ver el vídeo: cómo se lee una carta en clave, un minuto, con subtítulos"></a><br><sub>Pulsa la imagen para ver el vídeo. Foto: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; recortada. La voz del vídeo es sintética.</sub></p>""",
  portada="![Portada: cinco renglones de cartas en cifra de 1536, 1573, 1575, 1632 y 1687](docs/img/portada_es.jpg)",
  entrada="Un rescate real, un papel que había que quemar, un espía del que nadie se fía, un papa que agoniza. Reyes, embajadores y cardenales escribían en cifra lo que nadie más debía leer, y muchas de esas cartas siguen en los archivos sin que se sepa qué dicen.\n\nAquí están reunidas las que ya hemos leído, y una que todavía no se deja leer, por orden histórico. De cada una se cuenta **por qué se escribió**, **qué preocupaba en la Corte**, **quién es quién** y **con qué técnica se ocultó**, con un enlace a la lectura completa.\n\n**Página hermana:** [Anuncios en clave en la prensa española antes de la Guerra Civil](https://github.com/coforfe/anuncios-en-clave/blob/main/README.es.md), mensajes disfrazados que se publicaban en los periódicos, a la vista de todos.",
  intro="""## Qué es una carta en cifra

En los siglos XVI y XVII una carta de Londres o de Roma a Madrid viajaba durante días o semanas en manos de un correo, y por el camino la podían robar, abrir o copiar. Por eso lo delicado se escribía con signos. Quien enviaba y quien recibía tenían la misma **tabla de equivalencias**, la *clave*: este signo es una letra, aquel es una sílaba, este número es «el rey de Francia». Un secretario cifraba, y otro descifraba al llegar. En 1837 y 1841, las fechas de las tres últimas de la serie, se seguía haciendo de forma parecida.

A menudo solo va en cifra una parte, y el resto está en castellano corriente. Eso deja ver qué temían que se supiera.

El problema de hoy es que **la carta se ha conservado y la tabla no**, o nadie sabe dónde está. Tenemos la página llena de signos, sabemos más o menos quién escribe y cuándo, y hay que reconstruir la tabla para volver a leerla.

## Cómo se vuelve a leer

1. **Mirar.** Se amplían las fotos y se copian los signos uno a uno, distinguiendo rayas, puntos y colas. Es lo más lento, y un signo mal copiado estropea la palabra.
2. **Contar.** En castellano la *e* y la *a* salen mucho más que las demás letras. Si cada letra tiene un solo signo, las cuentas la delatan. Por eso los secretarios daban varios signos a las letras más usadas o cifraban sílabas enteras.
3. **Buscar un apoyo.** Una palabra que se repite, el orden de la tabla o, con suerte, otra carta con la misma clave que lleve la solución de la época. Muchas claves han salido así, y unas pocas, solo de contar los signos. **No todas son nuestras.** Algunas ya estaban publicadas sin que lo supiéramos, o las habían sacado antes otras personas: J. P. Devos (Roma y Mons, 1580), Alberto Garvía García (1610), José Luis Rodríguez Gómez (1620), George Lasry y Carlos Köpte (1551), y los colaboradores de Cyphersolver Michael Brackx (las letras de la de 1517), Brice Dudout (1578, 1581, 1595, 1624 y la primera tabla de 1650, que es también la de Laura), tttzqw (1585 y 1587), WAINUT (la flota de 1555), Craig Vander Galien (1633 y 1647), Andrew Beling (las dos de Mendieta y, con Daniel Bourdeau, las de Monterrey) y fauxnatty (1677). También son de allí las de 1524, 1588 y 1629 y la de Alcudia, de 1837. La de 1841 estaba en el mismo expediente que las cartas, y la de 1818 la dejó escrita alguien en la propia carta. Cada apartado lo dice.
4. **Proponer una tabla y ponerla a prueba.** Se aparta un trozo sin mirarlo, se cierra la clave con el resto y se ve si también da castellano en lo apartado. Que unas sílabas suenen bien no basta: por azar aparecen palabras en cualquier sitio.
5. **Contar qué dice y qué no se sabe.** Lo dudoso se marca, y lo que no se lee se deja sin leer.""",
  aviso="> **Qué fiabilidad tienen.** Las claves se han reconstruido y se han comprobado en texto apartado de antemano. Las lecturas son de un modelo de Claude y **falta que las revise una persona experta**. Los originales están en la Biblioteca Nacional de España y en cuatro archivos estatales: Simancas, el de Indias, el Histórico de la Nobleza y el Histórico Nacional. Cada apartado dice dónde está su carta.",
  ir="**Ir a:** [Qué es una carta en cifra](#qué-es-una-carta-en-cifra) · [Cómo se vuelve a leer](#cómo-se-vuelve-a-leer) · [Todas las cartas](#todas-las-cartas) · [Elegir por tema](#elegir-por-tema) · [Las técnicas](#las-técnicas-de-un-vistazo) · [Una a una](#una-a-una) · [Cyphersolver y la Biblioteca Nacional](#de-dónde-vienen-y-adónde-van)",
  tecnica="**Cómo se cifró.**", titulo_nob="el título", idiomas=dict(en="en inglés", fr="en francés", it="en italiano", nl="en neerlandés"), nota_bio="*En «Quién es quién», cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*", retrato_de="Retrato de", creditos=("Retratos: autores, fechas y licencias", "Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. Al pulsar en cada uno se abre el original. No todos son de la época de la carta: unos son anteriores, otros posteriores y algunos se hicieron cuando la persona ya había muerto. Autor y fecha son los que da Commons; la identificación es la de esa ficha.", "Quien no tiene retrato aquí es porque no lo hemos encontrado con origen claro o porque su foto tiene derechos reclamados.", "Dominio público"), ficha_cy="Solución en Cyphersolver", aviso_cy="Aviso enviado", valores=" y con los valores añadidos",
  indice="## Todas las cartas", cab=["Fecha", "Carta", "De quién a quién", "Asunto", "Qué se lee", "Solución en Cyphersolver"], ver="Ver ficha",
  temas="## Elegir por tema", una="## Una a una",
  porque="**Por qué se escribió.**", preocupa="**Qué preocupaba.**", quien="**Quién es quién**",
  leer="Leer la carta", clave="Ver la clave", estudio="Estudio completo", ancla="la-clave-y-el-sistema-de-cifrado", sufijo=".md", readme="README.es.md",
  volver="[↑ Todas las cartas](#todas-las-cartas)", foto="Foto: Biblioteca Nacional de España, {}, CC BY 4.0; recortada{}.", marca=" y con la marca añadida",
  cifra="""## Las técnicas, de un vistazo

De la más sencilla a la más trabajada. Casi todas las cartas mezclan varias, y la página de cada una trae su tabla completa.

| Técnica | En qué consiste | Ejemplo | Cartas |
|:---|:---|:---|:---:|
| **Sustitución simple** | Cada letra tiene un signo, siempre el mismo | «duda» → r2rq | @simple@ |
| **Homófonos** | Las letras más usadas tienen varios signos, para que contar no las delate | la *e* de 1605: un 5, un 4 o un triángulo | @homofonos@ |
| **Nulos** | Signos que no valen nada, puestos para despistar | en París, los que llevan dos puntos encima | @nulos@ |
| **Sílabas con marca** | El signo da la consonante, y una cruz, un punto o una cola, la vocal | 21 con cruz → «te»; con cola larga → «ta» | @marca@ |
| **Sílabas cambiadas** | Se escribe una sílaba y se lee otra con la misma vocal | san, sen, sin → «la», «le», «li» | @cambiadas@ |
| **Filas de cinco** | Cada consonante ocupa cinco números seguidos, uno por vocal | 41, 42, 43 → «de», «di», «do» | @filas@ |
| **Nomenclátor** | Una lista de palabras, títulos y lugares con número o signo propio | 122 → «Francia» | @nomenclator@ |
| **Palabra clave (Vigenère)** | El abecedario se corre en cada letra según una palabra secreta que se repite | clave «babilonico»: fsqmdd → «espero» | [Viena, 1837](#carta-1837-alcudia) |
| **Frase numerada** | Se numeran las letras de una frase, y cada número vale la letra de ese puesto | 1, 2, 3 → «las» | [1841](#carta-1841) |

La técnica no mejora sin más con los años: la cifra de 1818 es tan sencilla como la de 1521, y la de 1573 es mucho más elaborada que ambas. Dependía de quién escribía y de qué tabla tenía a mano.""",
  destino="""## De dónde vienen y adónde van

**Cyphersolver, donde se plantean los problemas.** [Cyphersolver](https://cyphersolver.com/) es un proyecto abierto que reúne cifras históricas de muchos archivos: unas ya leídas y miles aún pendientes, cada una con su ficha. Lo lleva Daniel Bourdeau, con Brice Dudout, George Lasry y otros colaboradores, y cualquiera puede proponer una solución o completar una lectura a medias. Unas cartas estaban en su catálogo, sin leer o con algo pendiente; otras las encontramos mirando en los archivos, y se las señalamos nosotros. Al terminar cada una mandamos allí la clave y la lectura, para que otros puedan revisarlas. El 1 de enero de 2027, treinta y dos de las sesenta y siete tienen ya ficha con su solución. La de Nápoles de 1517 también tiene ficha, con la clave anterior, pero todavía sin nuestra lectura. La de Venecia de 1572 está recogida en la ficha de la de [Roma de 1573](https://github.com/dbourdeau/cyphersolver/tree/main/targets/zuniga1573), que usa la misma clave; las de Fuensalida de 1690 forman parte de una ficha abierta, sin solución, y la de México de 1818 consta como descifrada en su época. Las demás están avisadas y esperan respuesta. Todas tienen su enlace en la [tabla de cartas](#todas-las-cartas) y al pie de cada una.

Su cuenta es más estricta que la nuestra: solo vale la palabra que la clave da entera y sin dudas. Por eso allí la mayoría consta como «leída en parte», aunque aquí digamos que se lee entera o casi entera. Repiten el paso de la clave al texto; los signos y la lectura siguen pendientes de que los revise una persona.

**Dónde se guardan.** De las sesenta y siete, treinta y ocho están en la Biblioteca Nacional de España, en Madrid. Diecisiete son del Archivo General de Simancas; siete, del Archivo Histórico de la Nobleza, en Toledo; tres, del Archivo Histórico Nacional, en Madrid, y dos, del Archivo General de Indias, en Sevilla. Las de los archivos se ven en [PARES](https://pares.cultura.gob.es/). De varias de las suyas hemos enviado una nota a la Biblioteca, con la signatura, los folios, la clave y la lectura, por si le sirve para la ficha del manuscrito y para quien venga después a consultarlo.

**Dos claves que esperan su carta.** En la misma Biblioteca hay una clave de hacia 1531-1534 (RES/17) en la que los reyes y los cardenales son aves de cetrería: el papa es *girifalte*, y el emperador, *neblí*. Está copiada casi entera, pero todavía no hemos encontrado ninguna carta escrita con ella: [la clave de los pájaros](https://github.com/coforfe/clave-velasco-1531/blob/main/README.es.md). La otra es una hoja suelta, «Al Conde de Monte Rey», fechada en Bruselas, seguramente el 24 de mayo de 1679, aunque el doblez tapa el año (Mss/2415, f. 218): 389 entradas, con las plazas fuertes de Flandes y unas cuantas palabras en francés. Tampoco hemos encontrado ninguna carta escrita con ella: [la clave de Monterrey](https://github.com/coforfe/cifra-monterrey-1675/blob/main/README.es.md).

**Nada de esto habría sido posible sin la digitalización.** La Biblioteca Nacional ofrece estos manuscritos en la [Biblioteca Digital Hispánica](https://bnedigital.bne.es/), en buena resolución, gratis y con licencia abierta, y los archivos estatales hacen lo mismo en PARES. Gracias a eso, cualquiera puede ampliar desde su casa un signo de 1530, comprobar si la lectura es correcta y corregirla. Es un trabajo discreto y muy valioso, y merece reconocimiento: cada tomo digitalizado abre la puerta a leer cartas que nadie había podido leer en siglos.

**¿Ves un error, o sabes algo más de una carta?** Se agradece mucho. Se puede abrir un aviso (*issue*) en la página de la carta.""",
  fuentes="## Fuentes del contexto histórico\n\nLo que dice cada carta sale de su propio estudio. El contexto es un resumen nuestro, con datos generales de la época y estas páginas de apoyo. Lo inferido va señalado.",
  final="""## Créditos y licencia

- **Los manuscritos y sus fotos:** [Biblioteca Nacional de España](https://bnedigital.bne.es/), CC BY 4.0; las cartas de Cárdenas, Ministerio de Cultura, Archivo Histórico de la Nobleza, OSUNA,CT.13,D.1(1-37), en [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3939367); la de Briceño, OSUNA,CT.7,D.17(1-3), en [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3939447); las de Fuensalida, FRIAS,C.61,D.137-162, en [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3962173); todas de libre reproducción citando la fuente. De las demás no se reproduce ninguna foto: sus figuras son dibujos nuestros, y debajo se dice.
- **Los retratos:** Wikimedia Commons, cada uno con la licencia que se indica arriba.
- **Los textos y las demás figuras de esta página:** Carlos Ortega, [CC BY 4.0](LICENSE-CC-BY-4.0.md). El código, [MIT](LICENSE).
- Esta página se genera con `python3 -I analisis/generar.py .` a partir de [`analisis/cartas.py`](analisis/cartas.py) y [`analisis/resenas.py`](analisis/resenas.py). Se añadirán cartas a medida que se lean."""),
 "en": dict(
  titulo="# Letters in cipher, 1517-1897", idioma="**English** · [Español](README.es.md)",
  video="""<p align="center"><a href="https://cdn.jsdelivr.net/gh/coforfe/cartas-cifradas@d465554/docs/video/cartas_en_clave_en.mp4"><img src="docs/img/video_en.jpg" width="640" alt="Watch the video: how a letter in cipher is read, one minute, with subtitles"></a><br><sub>Click the image to watch the video. Photo: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; cropped. The voice in the video is synthetic.</sub></p>""",
  portada="![Cover: five lines from letters in cipher of 1536, 1573, 1575, 1632 and 1687](docs/img/portada_en.jpg)",
  entrada="A royal ransom, a paper that should have been burned, a spy nobody trusts, a dying pope. Kings, ambassadors and cardinals wrote in cipher what nobody else was meant to read, and many of those letters are still in the archives without anyone knowing what they say.\n\nThis page gathers the ones we have read so far, and one that still cannot be read, in historical order. For each one this page tells **why it was written**, **what was worrying the Court**, **who is who** and **which technique was used to hide it**, with a link to the full reading.\n\n**Sister page:** [Notices in cipher in the Spanish press before the Civil War](https://github.com/coforfe/anuncios-en-clave/blob/main/README.md), disguised messages that were published in the newspapers, in plain sight.",
  intro="""## What a letter in cipher is

In the sixteenth and seventeenth centuries a letter from London or Rome to Madrid spent days or weeks in the hands of a courier, and on the way it could be stolen, opened or copied. So the delicate parts were written in signs. Sender and recipient had the same **table of equivalents**, the *key*: this sign is a letter, that one is a syllable, this number is “the King of France”. One secretary enciphered, and another deciphered on arrival. In 1837 and 1841, the dates of the last three in the series, it was still done in much the same way.

Often only part of the letter is in cipher, and the rest is in ordinary Spanish. That shows what they were afraid might become known.

Today's problem is that **the letter has survived and the table has not**, or nobody knows where it is. We have a page full of signs, we know more or less who is writing and when, and the table has to be rebuilt before the letter can be read again.

## How it is read again

1. **Look.** The photographs are enlarged and the signs copied one by one, telling strokes, dots and tails apart. It is the slowest part, and one badly copied sign spoils the word.
2. **Count.** In Spanish, *e* and *a* turn up far more often than the other letters. If each letter has a single sign, the counts give it away. That is why secretaries gave several signs to the commonest letters, or enciphered whole syllables.
3. **Find a foothold.** A word that keeps coming back, the order of the table or, with luck, another letter in the same key that carries the solution of the time. Many keys came out that way, and a few, only from counting the signs. **Not all of them are ours.** Some had already been published without our knowing, or had been worked out earlier by others: J. P. Devos (Rome and Mons, 1580), Alberto Garvía García (1610), José Luis Rodríguez Gómez (1620), George Lasry and Carlos Köpte (1551), and the Cyphersolver contributors Michael Brackx (the letters of that of 1517), Brice Dudout (1578, 1581, 1595, 1624 and the first table of 1650, which is also Laura's), tttzqw (1585 and 1587), WAINUT (the fleet of 1555), Craig Vander Galien (1633 and 1647), Andrew Beling (the two by Mendieta and, with Daniel Bourdeau, those by Monterrey) and fauxnatty (1677). Those of 1524, 1588 and 1629 and Alcudia's, of 1837, also come from there. That of 1841 was in the same file as the letters, and that of 1818 was written by someone on the letter itself. Each entry says so.
4. **Propose a table and put it to the test.** A stretch is set aside unseen, the key is settled with the rest, and then we see whether it also gives Spanish in the part set aside. It is not enough that some syllables sound right: words turn up anywhere by chance.
5. **Say what it says and what is not known.** Doubtful readings are marked, and what cannot be read is left unread.""",
  aviso="> **How reliable they are.** The keys have been reconstructed and tested on text set aside beforehand. The readings are by a Claude model and **have yet to be reviewed by an expert**. The originals are in the Biblioteca Nacional de España, the national library of Spain, and in four state archives: Simancas, the Archivo de Indias, the Archivo Histórico de la Nobleza and the Archivo Histórico Nacional. Each entry says where its letter is.",
  ir="**Go to:** [What a letter in cipher is](#what-a-letter-in-cipher-is) · [How it is read again](#how-it-is-read-again) · [All the letters](#all-the-letters) · [Choose by theme](#choose-by-theme) · [The techniques](#the-techniques-at-a-glance) · [One by one](#one-by-one) · [Cyphersolver and the national library](#where-they-come-from-and-where-they-go)",
  tecnica="**How it was enciphered.**", titulo_nob="the title", idiomas=dict(es="in Spanish", fr="in French", it="in Italian", nl="in Dutch"), nota_bio="*Under “Who is who”, each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*", retrato_de="Portrait of", creditos=("Portraits: artists, dates and licences", "The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Clicking on one opens the original. Not all of them are from the time of the letter: some are earlier, others later, and a few were made when the person had already died. Artist and date are those given by Commons; the identification is the one on that page.", "People without a portrait here are those for whom we have not found one with a clear origin, or whose photograph is under a rights claim.", "Public domain"), ficha_cy="Solution on Cyphersolver", aviso_cy="Notice sent", valores=", with the values added",
  indice="## All the letters", cab=["Date", "Letter", "From and to", "Subject", "How much can be read", "Solution on Cyphersolver"], ver="See entry",
  temas="## Choose by theme", una="## One by one",
  porque="**Why it was written.**", preocupa="**What was worrying them.**", quien="**Who is who**",
  leer="Read the letter", clave="See the key", estudio="Full study", ancla="the-key-and-the-cipher-system", sufijo=".en.md", readme="README.md",
  volver="[↑ All the letters](#all-the-letters)", foto="Photo: Biblioteca Nacional de España, {}, CC BY 4.0; cropped{}.", marca=", with the mark added",
  cifra="""## The techniques at a glance

From the simplest to the most elaborate. Almost every letter mixes several, and each letter's page gives its full table.

| Technique | How it works | Example | Letters |
|:---|:---|:---|:---:|
| **Simple substitution** | Each letter has one sign, always the same | “duda” → r2rq | @simple@ |
| **Homophones** | The commonest letters have several signs, so that counting does not give them away | the *e* of 1605: a 5, a 4 or a triangle | @homofonos@ |
| **Nulls** | Signs that mean nothing, put there to mislead | in Paris, those with two dots above | @nulos@ |
| **Syllables with a mark** | The sign gives the consonant, and a cross, a dot or a tail gives the vowel | 21 with a cross → “te”; with a long tail → “ta” | @marca@ |
| **Swapped syllables** | One syllable is written and another with the same vowel is read | san, sen, sin → “la”, “le”, “li” | @cambiadas@ |
| **Rows of five** | Each consonant takes five numbers in a row, one per vowel | 41, 42, 43 → “de”, “di”, “do” | @filas@ |
| **Nomenclator** | A list of words, titles and places with a number or sign of their own | 122 → “Francia” | @nomenclator@ |
| **Key word (Vigenère)** | The alphabet is shifted at each letter according to a secret word that repeats | key “babilonico”: fsqmdd → “espero” | [Vienna, 1837](#carta-1837-alcudia) |
| **Numbered sentence** | The letters of a sentence are numbered, and each number stands for the letter in that position | 1, 2, 3 → “las” | [1841](#carta-1841) |

The technique does not simply improve over the years: the cipher of 1818 is as simple as that of 1521, and the one of 1573 is far more elaborate than both. It depended on who was writing and which table they had to hand.""",
  destino="""## Where they come from and where they go

**Cyphersolver, where the problems are posed.** [Cyphersolver](https://cyphersolver.com/) is an open project that gathers historical ciphers from many archives: some already read and thousands still pending, each with its own entry. It is run by Daniel Bourdeau, with Brice Dudout, George Lasry and other contributors, and anyone can propose a solution or finish a partial reading. Some letters were in its catalogue, unread or with something pending; others we found by looking in the archives, and pointed out to them. When each one is finished we send the key and the reading there, so that others can check them. On 1 January 2027, thirty-two of the sixty-seven already have an entry with their solution. The one from Naples of 1517 also has an entry, with the earlier key, but not yet with our reading. The one from Venice of 1572 is recorded in the entry for [Rome, 1573](https://github.com/dbourdeau/cyphersolver/tree/main/targets/zuniga1573), which uses the same key; the Fuensalida letters of 1690 belong to an open entry, without a solution; and the one from Mexico of 1818 is listed as deciphered at the time. The rest have been reported and await an answer. All of them have a link in the [table of letters](#all-the-letters) and at the foot of each one.

Their count is stricter than ours: a word only counts if the key gives it whole and without doubt. That is why most of them appear there as “read in part”, even where we say here that all or almost all can be read. They repeat the step from key to text; the signs and the reading still have to be checked by a person.

**Where they are kept.** Of the sixty-seven, thirty-eight are in the Biblioteca Nacional de España, the national library, in Madrid. Seventeen belong to the Archivo General de Simancas; seven, to the Archivo Histórico de la Nobleza, in Toledo; three, to the Archivo Histórico Nacional, in Madrid; and two, to the Archivo General de Indias, in Seville. Those in the archives can be seen on [PARES](https://pares.cultura.gob.es/). For several of its letters we have sent the library a note with the shelfmark, the folios, the key and the reading, in case it is useful for the manuscript's record and for whoever comes to consult it later.

**Two keys waiting for their letters.** In the same library there is a key of about 1531-1534 (RES/17) in which kings and cardinals are birds of falconry: the pope is *girifalte* (gyrfalcon), and the emperor, *neblí* (peregrine). It has been copied almost whole, but we have not yet found any letter written with it: [the key of the birds](https://github.com/coforfe/clave-velasco-1531/blob/main/README.md). The other is a loose sheet, “To the Count of Monterrey”, dated in Brussels, most likely on 24 May 1679, though the fold hides the year (Mss/2415, f. 218): 389 entries, with the fortresses of Flanders and a few words in French. We have not found any letter written with it either: [the Monterrey key](https://github.com/coforfe/cifra-monterrey-1675/blob/main/README.md).

**None of this would have been possible without digitisation.** The library offers these manuscripts in the [Biblioteca Digital Hispánica](https://bnedigital.bne.es/), in good resolution, free of charge and under an open licence, and the state archives do the same on PARES. Thanks to that, anyone can enlarge a sign from 1530 at home, check whether the reading is right and correct it. It is quiet and very valuable work, and it deserves recognition: every volume digitised opens the door to letters that nobody had been able to read for centuries.

**Have you spotted an error, or do you know more about a letter?** We would be very grateful. You can open an issue on the letter's own page.""",
  fuentes="## Sources for the historical context\n\nWhat each letter says comes from its own study. The context is our summary, from general knowledge of the period and these supporting pages. What is inferred is marked as such.",
  final="""## Credits and licence

- **The manuscripts and their photographs:** [Biblioteca Nacional de España](https://bnedigital.bne.es/), CC BY 4.0; the Cárdenas letters, Ministerio de Cultura, Archivo Histórico de la Nobleza, OSUNA,CT.13,D.1(1-37), on [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3939367); the Briceño letter, OSUNA,CT.7,D.17(1-3), on [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3939447); the Fuensalida letters, FRIAS,C.61,D.137-162, on [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3962173); all free to reproduce citing the source. No photograph is reproduced of the others: their figures are our own drawings, and the caption says so.
- **The portraits:** Wikimedia Commons, each under the licence given above.
- **The text and the other figures on this page:** Carlos Ortega, [CC BY 4.0](LICENSE-CC-BY-4.0.md). The code, [MIT](LICENSE).
- This page is generated with `python3 -I analisis/generar.py .` from [`analisis/cartas.py`](analisis/cartas.py) and [`analisis/resenas.py`](analisis/resenas.py). Letters will be added as they are read."""),
}

def foto(c, L, mss, cola):
    """Pie de la foto: el de la BNE, salvo que la carta traiga el suyo (otro archivo)."""
    return c["foto"][L].format(cola) if c.get("foto") else T[L]["foto"].format(mss.split(",")[0], cola)

SIN_MARCA = {"1580_farnesio.jpg", "1841_brook.jpg", "1837_alcudia.jpg", "1837_burdeos.jpg", "1525_najera.jpg", "1645_briceno.jpg", "1690_fuensalida.jpg", "1580_roma.jpg", "1650_londres.jpg", "1620_gondomar.jpg", "1610_milan.jpg", "1524_venecia.jpg", "1629_aytona.jpg", "1536_nieva.jpg", "1632_laxenburg.jpg"}
ids = [c["id"] for c in m.CARTAS]
assert len(ids) == len(set(ids)) and set(ids) == set(q.TECNICAS)
for c in m.CARTAS:
    assert (raiz / "docs/img" / c["img"]).is_file(), c["img"]
    c["ejemplo"] = c["id"].replace("-", "_") + "_ejemplo.jpg"
    assert (raiz / "docs/img" / c["ejemplo"]).is_file(), c["ejemplo"]
    assert set(c["es"]) == set(c["en"]), c["id"]
    assert len(c["es"]["personas"]) == len(c["en"]["personas"]), c["id"]
assert set(g.RETRATOS) == set(ids) and {x[0] for v in g.RETRATOS.values() for x in v} == set(REG) == set(g.CREDITOS)
assert all((raiz / fichero(p)).is_file() for p in REG) and set(b.RETRATOS) == set(REG)
for t in m.TEMAS:
    assert set(t["ids"]) <= set(ids), t

for L, t in T.items():
    por_id = {c["id"]: c[L] for c in m.CARTAS}
    o = [t["titulo"], "", t["idioma"], "", t["portada"], "", t["video"], "", t["entrada"], "", t["ir"], "", t["aviso"], "", t["intro"], "", t["indice"], ""]
    o += ["| " + " | ".join(t["cab"]) + " |", "|:---:|:---|:---|:---|:---:|:---:|"]
    for c in m.CARTAS:
        d = c[L]
        a = d["a"]
        if a.split()[0] in ("El", "La", "The", "Don", "Su", "His", "Destinatario", "Unknown") and not (L == "en" and a.startswith("Don")):
            a = a[0].lower() + a[1:]
        o.append(f"| {d['fecha']} | [{d['titulo']}](#carta-{c['id']}) | {d['de']} {'↔' if d.get('mutua') else '→'} {a} | {d['corto']} | {d['estado']} | [{q.TECNICAS[c['id']].get('ver', {}).get(L, t['ver'])}]({q.TECNICAS[c['id']]['ficha']}) |")
    o += ["", t["temas"], ""]
    for x in m.TEMAS:
        o.append(f"- **{x[L]}:** " + " · ".join(f"[{por_id[i]['titulo']}](#carta-{i})" for i in x["ids"]))
    o += ["", rs.tecnicas(t["cifra"], L), "", t["una"], "", t["nota_bio"], ""]
    for c in m.CARTAS:
        d, url = c[L], m.G + c["repo"]
        lect = f"{url}/blob/main/" + (d.get("lect") or f"{c['lectura']}{t['sufijo']}")
        est = f"{url}/blob/main/{t['readme']}"
        mss = c["mss"] if L == "es" else c["mss_en"]
        o += [f"<a id=\"carta-{c['id']}\"></a>", "", f"### {d['fecha']} · {d['titulo']}", "",
              f"**{d['de']}** {'↔' if d.get('mutua') else '→'} **{d['a']}**  ", f"*{d['datos'][0].upper() + d['datos'][1:]}. {mss}.*", "", d["intro"], "",
              f"[![{d['alt']}](docs/img/{c['img']})]({lect})", "",
              f"*{d['pie']} {foto(c, L, mss, '' if c['img'] in SIN_MARCA or c.get('dibujo') else t['marca'])}*", "",
              f"{t['porque']} {d['contexto']}", "", f"{t['preocupa']} {d['problema']}", "", t["quien"], ""] + galeria(g.RETRATOS[c["id"]], L) + [""]
        nombre, texto, alt, pie = q.TECNICAS[c["id"]][L]
        numeros = q.TECNICAS[c["id"]]["aviso"]
        avisos = " · ".join(f"[{t['aviso_cy']}{f' ({k})' if len(numeros) > 1 else ''}]({q.AVISOS}{n})" for k, n in enumerate(numeros, 1) if f"{q.AVISOS}{n}" != q.TECNICAS[c["id"]]["ficha"])
        cola = list(b.CARTAS[c["id"]])
        o += [f"- *{rol}:* {enlazar(txt, cola, L)}" for rol, txt in d["personas"]] + [""]
        assert not cola, c["id"]
        o += [f"{t['tecnica']} *{nombre}.* {texto}", "", f"![{alt}](docs/img/{c['ejemplo']})", "",
              f"*{pie} {foto(c, L, mss, t['valores'])}*", ""]
        if d.get("nota"):
            o += ["> " + d["nota"], ""]
        # más lecturas de la misma carta (cartas.py, «mas») y más fichas de Cyphersolver (tecnicas.py, «otras»)
        mas = "".join(f" · **[{n}]({url}/blob/main/{u})**" for n, u in d.get("mas", []))
        otras = "".join(f" · [{x[L]}]({x['url']})" for x in q.TECNICAS[c["id"]].get("otras", []))
        o += [f"➜ **[{d.get('leer', t['leer'])}]({lect})**{mas} · [{t['clave']}]({est}#{d.get('ancla', t['ancla'])}) · [{t['estudio']}]({est}{'#' + d['apartado'] if d.get('apartado') else ''}) · [{d.get('ficha_cy', t['ficha_cy'])}]({q.TECNICAS[c['id']]['ficha']}){otras}{' · ' + avisos if avisos else ''}", "", t["volver"], "", "---", ""]
    o += [t["destino"], "", t["fuentes"], ""]
    o += [f"- **{f[L]}:** " + " · ".join(f"[{n}]({u})" for n, u in v) for f, v in m.FUENTES]
    cr = t["creditos"]; k = 0 if L == "es" else 1
    LIC = {"Public domain": cr[3], "CC BY 2.0": "[CC BY 2.0](https://creativecommons.org/licenses/by/2.0/)", "CC BY-SA 4.0": "[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)", "CC0": "CC0"}
    nombres = {}
    for v in g.RETRATOS.values():
        for x in v: nombres.setdefault(x[0], x[1] if L == "es" else x[3])
    o += ["", f"<details><summary><b>{cr[0]}</b></summary>", "", cr[1], ""]
    o += [f"- **{n}:** {g.CREDITOS[p][k]}. {LIC[REG[p]['LicenseShortName']]}. [Wikimedia Commons]({REG[p]['page'].replace('(', '%28').replace(')', '%29')})" for p, n in nombres.items()]
    o += ["", cr[2], "", "</details>"]
    o += ["", t["final"], ""]
    (raiz / t["readme"]).write_text("\n".join(o), encoding="utf-8")
    print(t["readme"], len("\n".join(o).split()), "palabras")
