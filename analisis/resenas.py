"""Une a la página las 26 cartas que entraron con su reseña el 1-1-2027 (resenas_a.py, resenas_b.py y resenas_tabla.py).
generar.py llama a montar(m, q, g, b) justo después de cargar cartas.py, tecnicas.py, retratos.py y biografias.py."""
import importlib.util, pathlib, re, urllib.parse

AQUI = pathlib.Path(__file__).resolve().parent
def cargar(n):
    s = importlib.util.spec_from_file_location(n, AQUI / f"{n}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

ORDEN = ["1521", "1525", "1524", "1530", "1536", "1546", "1551", "1555-savoya", "1555-flota", "1571", "1572-doria", "1572", "1573", "1575-paris", "1575-genova", "1576", "1578", "1580-farnesio", "1580", "1581-sfondrato", "1581-doria",
         "1585-olivares", "1585-doria", "1587", "1588", "1605", "1610", "1620", "1624", "1629", "1632", "1633", "1645", "1650-longone", "1650", "1652", "1675-borja", "1675-mendieta", "1675", "1676-mendieta", "1676-bergeyck", "1677", "1681", "1685", "1687", "1690",
         "1818", "1837-alcudia", "1837-burdeos", "1841"]

# Biografías que ya estaban, con el nombre corto que usan las reseñas.
YA = dict(carlos5="Q32500", felipe2="Q34417", juanaustria="Q157107", alencon="Q318380", carlosmanuel="Q318091", granvela="Q1355746", felipe4rey="felipe4", juanjose="Q442594", carlos2="Q36174", ronquillo="Q2066763", farnesio="farnesio", luis13="Q737533")
def e(es=None, en=None, **k): return {**({"es": es} if es else {}), **({"en": en} if en else {}), **k}
BIO = dict(
    arcos=e("Rodrigo Ponce de León (m. 1530)"), adriano6=e("Adriano VI", "Pope Adrian VI"), almirante=e("Fadrique Enríquez de Velasco", "Fadrique Enríquez de Velasco"),
    condestable=e("Íñigo Fernández de Velasco y Mendoza", "Íñigo Fernández de Velasco, 2nd Duke of Frías"), mariahungria=e("María de Hungría (1505-1558)", "Mary of Hungary (governor of the Netherlands)"),
    viglius=e("Viglius van Aytta", "Viglius"), granvela2=e("Antonio Perrenot de Granvela", "Antoine Perrenot de Granvelle"), andreadoria=e("Andrea Doria", "Andrea Doria"), gonzaga=e("Ferrante I Gonzaga", "Ferrante Gonzaga"),
    mariaaustria=e("María de Austria y Portugal", "Maria of Austria, Holy Roman Empress"), maximiliano2=e("Maximiliano II de Habsburgo", "Maximilian II, Holy Roman Emperor"), filiberto=e("Manuel Filiberto de Saboya", "Emmanuel Philibert, Duke of Savoy"),
    vazquezmolina=e("Juan Vázquez de Molina", "Juan Vázquez de Molina"), fugger=e("Familia Fúcar", "Fugger family"), birago=e(it="Ludovico Birago"), carlos9=e("Carlos IX de Francia", "Charles IX of France"), cosme1=e("Cosme I de Médici", "Cosimo I de' Medici"),
    jadoria=e("Giovanni Andrea Doria", "Giovanni Andrea Doria"), carretto=e(it="https://www.treccani.it/enciclopedia/del-carretto-alfonso-marchese-del-finale_(Dizionario-Biografico)/"), filiodone=e("https://dbe.rah.es/biografias/29280/daniel-filidon"),
    rodolfo2=e("Rodolfo II del Sacro Imperio Romano Germánico", "Rudolf II, Holy Roman Emperor"), lesdiguieres=e("François de Bonne", "François de Bonne, Duke of Lesdiguières"), mayenne=e(en="Charles, Duke of Mayenne"), enrique4=e("Enrique IV de Francia", "Henry IV of France"),
    conde=e("Enrique I de Borbón-Condé", "Henri I, Prince of Condé"), turena=e("Enrique de la Tour d'Auvergne", "Henri de La Tour d'Auvergne, Duke of Bouillon"), lanoue=e(en="François de la Noue"), olivares2=e("Enrique de Guzmán", "Enrique de Guzmán, 2nd Count of Olivares"),
    idiaquez=e("Juan de Idiáquez y Olazábal", "Juan de Idiáquez y Olazábal"), francisco1medici=e("Francisco I de Médici", "Francesco I de' Medici"), fernando1medici=e("Fernando I de Médici", "Ferdinando I de' Medici"), sixto5=e("Sixto V", "Pope Sixtus V"),
    osuna1=e("Pedro Téllez-Girón y de la Cueva", "Pedro Téllez-Girón y de la Cueva, 1st Duke of Osuna"), isabel1=e("Isabel I de Inglaterra", "Elizabeth I"), bromley=e(en="Thomas Bromley"), epernon=e("Jean Louis de Nogaret de La Valette", "Jean Louis de Nogaret de La Valette"),
    melo=e("Francisco de Melo", "Francisco de Melo"), cristina=e("Cristina de Francia", "Christine of France"), cardenalinfante=e("Fernando de Austria (cardenal-infante)", "Cardinal-Infante Ferdinand of Austria"), haro=e("Luis de Haro y Guzmán", "Luis Méndez de Haro"),
    infantado7=e("Rodrigo Díaz de Vivar Sandoval Hurtado de Mendoza", "Rodrigo Díaz de Vivar Mendoza y Sandoval, 7th Duke of the Infantado"), villahermosa=e("Carlos de Aragón de Gurrea y de Borja", "Carlos de Aragón de Gurrea, 9th Duke of Villahermosa"),
    monterrey=e("Juan Domingo de Haro", "Juan Domingo de Zuñiga y Fonseca"), guillermo3=e("Guillermo III de Inglaterra", "William III of England"), lira=e("https://dbe.rah.es/biografias/14867/manuel-francisco-de-lira-castillo"),
    bergeyck=e("Jan Baptist van Brouchoven", "Jean-Baptiste de Brouchoven"), vaudemont=e("Carlos Enrique de Lorena", "Charles Henri, Prince of Commercy"), leopoldo1=e("Leopoldo I del Sacro Imperio Romano Germánico", "Leopold I, Holy Roman Emperor"),
    lorena=e("Carlos V de Lorena", "Charles V, Duke of Lorraine"), nietosilva=e("Félix Nieto de Silva"), agurto=e("Francisco Antonio de Agurto", "Francisco Antonio de Agurto, 1st Marquess of Gastañaga"), marialuisa=e("María Luisa de Orleans", "Marie Louise d'Orléans"),
    bejar=e("Manuel López de Zúñiga y Sarmiento de Silva"), apodaca=e("Juan José Ruiz de Apodaca y Eliza", "Juan Ruiz de Apodaca, 1st Count of Venadito"), pizarro=e("José García de León y Pizarro", "José García de León y Pizarro"), lallemand=e(en="François Antoine Lallemand"))

CY = "https://github.com/dbourdeau/cyphersolver/"
# Cartas que ya tienen carpeta con su solución en Cyphersolver (comprobado el 1-1-2027).
FICHA = {"1521": "munozcordoba1521", "1546": "hungary1546", "1555-savoya": "savoia1555", "1555-flota": "sosa1554/letters2-5", "1571": "oviedo1571", "1572-doria": "doria1572", "1581-sfondrato": "genova1580/idiaquez1577/sfondrato1581", "1585-doria": "sfondrati1583/doria1585",
         "1650-longone": "juanjose1650", "1652": "juanjose1650", "1681": "trolope1680", "1685": "pena1685"}
# El anclaje de la clave en el README de cada carta, cuando no es el corriente.
CLAVE = {"1633": ("la-clave-y-cómo-se-aplicó", "the-key-and-how-it-was-applied")}
CARACTER = {"1521", "1546", "1551", "1555-savoya", "1555-flota"}
SITIO = {"pares": "PARES", "bnedigital": "Biblioteca Nacional"}

def texto_foto(c, L):
    s = next(v for k, v in SITIO.items() if k in c["url"])
    if L == "es":
        d = "Dibujo nuestro, no una foto: cada signo va con el carácter que le damos en la copia, que recuerda su forma." if c["id"] in CARACTER else "Dibujo nuestro con los signos copiados, de formas esquemáticas; no es una foto."
        return f"{d} El original se ve en {'PARES' if s == 'PARES' else 'la Biblioteca Nacional'}: [abrir]({c['url']})."
    d = "Our own drawing, not a photograph: each sign is shown with the character we give it in the copy, which recalls its shape." if c["id"] in CARACTER else "Our own drawing with the signs copied, in schematic shapes; not a photograph."
    return f"{d} The original can be seen {'on PARES' if s == 'PARES' else 'at the Biblioteca Nacional'}: [open]({c['url']})."

def limpiar(personas):
    claves = []
    def f(z): claves.append(z.group(2)); return f"**{z.group(1)}**"
    o = [(rol, re.sub(r"\*\*(.+?)\*\*(?:@(\w+))?", f, t)) for rol, t in personas]
    assert not any("@" in t for _, t in o), o
    return o, [None if k is None else YA.get(k, k) for k in claves]

# Nombre corto de cada carta en la tabla de técnicas.
CORTO = {"1521": ("1521", "1521"), "1525": ("1523-1526",) * 2, "1546": ("1546",) * 2, "1551": ("1551",) * 2, "1555-savoya": ("Londres, 1555", "London, 1555"), "1555-flota": ("Sevilla, 1555", "Seville, 1555"), "1571": ("1571",) * 2,
    "1572-doria": ("Génova, 1572", "Genoa, 1572"), "1572": ("Venecia, 1572", "Venice, 1572"), "1575-paris": ("París, 1575", "Paris, 1575"), "1575-genova": ("Génova, 1575", "Genoa, 1575"), "1580-farnesio": ("Mons, 1580",) * 2, "1580": ("Roma, 1580", "Rome, 1580"),
    "1581-sfondrato": ("Turín, 1581", "Turin, 1581"), "1581-doria": ("Doria, 1581",) * 2, "1585-olivares": ("Roma, 1585", "Rome, 1585"), "1585-doria": ("Loano, 1585",) * 2, "1650-longone": ("Porto Longone, 1650",) * 2, "1650": ("Londres, 1650", "London, 1650"),
    "1675-borja": ("Borja, 1675",) * 2, "1675-mendieta": ("Mendieta, 1675",) * 2, "1675": ("Aragón, 1675",) * 2, "1676-mendieta": ("Mendieta, 1676",) * 2, "1676-bergeyck": ("Bergeyck, 1676",) * 2, "1837-alcudia": ("Viena, 1837", "Vienna, 1837"), "1837-burdeos": ("Burdeos, 1837", "Bordeaux, 1837")}
USA = dict(
    simple="1521 1536 1632 1681 1818",
    homofonos="1525 1530 1546 1555-savoya 1605 1620 1624 1629 1675-borja 1676-bergeyck 1677 1685 1687 1690 1837-burdeos 1841",
    nulos="1525 1524 1530 1555-savoya 1555-flota 1575-paris 1575-genova 1576 1580-farnesio 1581-sfondrato 1629 1633 1645 1650 1675 1690 1837-burdeos",
    marca="1551 1555-flota 1571 1572-doria 1572 1573 1575-paris 1575-genova 1576 1578 1580-farnesio 1580 1581-sfondrato 1581-doria 1585-olivares 1585-doria 1587",
    cambiadas="1610 1620 1624 1629 1633 1645 1650-longone 1650 1652 1675-borja 1675-mendieta 1675 1676-mendieta 1676-bergeyck 1687",
    filas="1588 1650-longone 1652 1675-borja 1676-bergeyck 1677 1685 1687",
    nomenclator="1525 1524 1551 1555-savoya 1572-doria 1572 1573 1575-paris 1575-genova 1576 1578 1580-farnesio 1580 1581-sfondrato 1581-doria 1585-olivares 1585-doria 1587 1588 1610 1620 1624 1629 1633 1645 1650 1652 1675-borja 1675-mendieta 1676-mendieta 1676-bergeyck 1677 1687 1690 1837-burdeos")

def tecnicas(texto, L):
    """Pone en la tabla de técnicas los enlaces de USA, por orden de fecha."""
    n = 0 if L == "es" else 1
    for k, v in USA.items():
        ids = v.split(); assert len(ids) == len(set(ids)) and set(ids) <= set(ORDEN), k
        texto = texto.replace(f"@{k}@", " · ".join(f"[{CORTO.get(i, (i, i))[n]}](#carta-{i})" for i in sorted(ids, key=ORDEN.index)))
    assert "@" not in texto
    return texto

# Temas: lo que se añade a los de cartas.py, y los nuevos.
TEMAS = {"Espías y correos secretos": "1555-savoya 1681 1685", "Intrigas en la corte española": "1675-borja", "Roma y los papas": "1585-olivares 1585-doria",
         "La rivalidad con Francia": "1551 1571 1572-doria 1581-sfondrato 1581-doria 1633 1650-longone 1652", "La guerra en los Países Bajos": "1675-borja 1675-mendieta 1676-mendieta 1676-bergeyck 1677 1685", "Inglaterra vista desde la embajada": "1587"}
TEMAS_NUEVOS = [(0, "Carlos V, sus guerras y sus hijos", "Charles V, his wars and his children", "1521 1525 1524 1530 1546 1551"), (5, "Génova, la república amiga", "Genoa, the friendly republic", "1571 1572-doria 1576 1578 1585-doria 1587"),
                (6, "El mar, el Turco y Argel", "The sea, the Turk and Algiers", "1585-doria 1588"), (7, "La plata y las deudas", "Silver and debts", "1555-flota 1581-doria 1675-mendieta 1676-mendieta 1681"), (8, "América", "America", "1555-flota 1818")]
# Páginas consultadas para el contexto: (idioma, título en Wikipedia) o (nombre, dirección).
FUENTES = {"1521": [("en", "Revolt of the Comuneros"), ("en", "Battle of Villalar")], "1546": [("en", "Schmalkaldic War"), ("en", "Mary of Hungary (governor of the Netherlands)")], "1551": [("en", "Maria of Austria, Holy Roman Empress"), ("en", "Italian War of 1551–1559")],
    "1555-savoya": [("en", "Emmanuel Philibert, Duke of Savoy"), ("en", "Ercole II d'Este")], "1555-flota": [("es", "Casa de la Contratación de Indias"), ("en", "Fugger family")], "1571": [("it", "Ludovico Birago"), ("en", "Battle of Lepanto")], "1572-doria": [("en", "Giovanni Andrea Doria")],
    "1576": [("en", "Marquisate of Finale"), ("it", "Del Carretto"), ("Alfonso Del Carretto, Treccani", "https://www.treccani.it/enciclopedia/del-carretto-alfonso-marchese-del-finale_(Dizionario-Biografico)/")],
    "1578": [("Bartolomeo Coronata, Treccani", "https://www.treccani.it/enciclopedia/bartolomeo-coronata_(Dizionario-Biografico)/"), ("en", "Giovanni Battista Gentile Pignolo")], "1581-sfondrato": [("en", "François de Bonne, Duke of Lesdiguières"), ("en", "Charles, Duke of Mayenne")],
    "1581-doria": [("en", "Henri de La Tour d'Auvergne, Duke of Bouillon"), ("en", "Ingelmunster")], "1585-olivares": [("en", "1585 conclave"), ("en", "Ferdinando I de' Medici")], "1585-doria": [("en", "Pope Sixtus V"), ("it", "Cipriano Pallavicino")],
    "1587": [("en", "Thomas Bromley"), ("en", "Spanish Armada")], "1588": [("en", "Capture of Béjaïa (1555)")], "1633": [("en", "Cardinal-Infante Ferdinand of Austria"), ("en", "Christine of France")], "1650-longone": [("en", "John Joseph of Austria")],
    "1652": [("en", "Luis Méndez de Haro")], "1675-borja": [("en", "Treaties of Nijmegen"), ("es", "Juan Domingo de Haro")], "1675-mendieta": [("en", "Franco-Dutch War")], "1676-mendieta": [("en", "Franco-Dutch War")], "1676-bergeyck": [("nl", "Jan Baptist van Brouchoven")],
    "1677": [("en", "Charles Henri, Prince of Commercy"), ("en", "Charles V of Lorraine")], "1681": [("es", "Félix Nieto de Silva")], "1685": [("Francisco Antonio de Agurto, Historia Hispánica", "https://historia-hispanica.rah.es/biografias/1494-francisco-antonio-agurto-y-salcedo"), ("en", "Ottone Enrico del Caretto, Marquis of Savona")],
    "1818": [("en", "Champ d'Asile"), ("en", "Juan Ruiz de Apodaca, 1st Count of Venadito")]}
DE_ANTES = "1525 1524 1530 1536 1572 1573 1575-paris 1575-genova 1580-farnesio 1580 1605 1610 1620 1624 1629 1632 1645 1650 1675 1687 1690 1837-alcudia 1841".split()

def url(l, t):
    if t.startswith("https://"): return (l, t.replace("(", "%28").replace(")", "%29"))
    return (t, f"https://{l}.wikipedia.org/wiki/" + urllib.parse.quote(t.replace(" ", "_"), safe="_,-").replace("(", "%28").replace(")", "%29"))

def montar(m, q, g, b):
    filas = {f[1]: f for f in cargar("resenas_tabla").MAS}
    nuevas = cargar("resenas_a").R + cargar("resenas_b").R
    assert set(filas) == {c["repo"] for c in nuevas}
    b.BIO.update({k: v for k, v in BIO.items() if k not in b.BIO})
    for c in nuevas:
        i, f = c["id"], filas[c["repo"]]; base = i.replace("-", "_")
        r = dict(id=i, repo=c["repo"], lectura=None, img=base + ".jpg", mss=c["es"]["mss"], mss_en=c["en"]["mss"], foto={L: texto_foto(c, L) for L in ("es", "en")}, dibujo=True)
        bios = {}
        for n, L in enumerate(("es", "en")):
            x, (titulo, quien, asunto, lee) = c[L], f[3 + n]
            de, a = re.split(r" [→↔] ", quien)
            personas, bios[L] = limpiar(x["personas"])
            d = dict(fecha=x["fecha"], titulo=titulo, de=de, a=a[0].upper() + a[1:], corto=asunto, estado=lee, lect=("README.es.md", "README.md")[n] + c["lect"][n][c["lect"][n].find("#"):] if c["lect"][n].startswith("README") else c["lect"][n],
                     datos=x["datos"], pie=x["pie"], intro=x["intro"], contexto=x["contexto"], problema=x["problema"], nota=x["nota"], personas=personas,
                     alt=f"Signos de la cifra y, debajo en rojo, lo que vale cada uno: «{c['es']['frase']}»" if L == "es" else f"Cipher signs and, below in red, the value of each: “{c['es']['frase']}”",
                     ficha_cy=("Ficha en Cyphersolver", "Entry on Cyphersolver")[n] if i in FICHA else ("Aviso enviado a Cyphersolver", "Report sent to Cyphersolver")[n])
            if x.get("mutua"): d["mutua"] = True
            if i in CLAVE: d["ancla"] = CLAVE[i][n]
            elif not c["ancla"]: d["ancla"] = ("la-clave", "the-key")[n]
            r[L] = d
        assert bios["es"] == bios["en"], (i, bios)
        assert all(k is None or k in b.BIO for k in bios["es"]), (i, bios["es"])
        m.CARTAS.append(r); b.CARTAS[i] = bios["es"]; g.RETRATOS[i] = c["retratos"]
        t = dict(ficha=f"{CY}tree/main/targets/{FICHA[i]}" if i in FICHA else f"{CY}issues/{f[2][0]}", aviso=list(f[2]))
        if i not in FICHA: t["ver"] = dict(es="Ver aviso", en="See report")
        for L in ("es", "en"):
            x = c[L]; nombre, texto = x["tec"]
            t[L] = (nombre, texto, f"Signos y, debajo en rojo, lo que vale cada uno: «{c['es']['ej']}»" if L == "es" else f"Signs and, below in red, the value of each: “{c['es']['ej']}”", x["pie_ej"])
        q.TECNICAS[i] = t
    assert sorted(ORDEN) == sorted(c["id"] for c in m.CARTAS)
    m.CARTAS.sort(key=lambda c: ORDEN.index(c["id"]))
    por_id = {c["id"]: c for c in m.CARTAS}
    for x in m.TEMAS: x["ids"] = sorted(x["ids"] + TEMAS.get(x["es"], "").split(), key=ORDEN.index)
    assert set(TEMAS) <= {x["es"] for x in m.TEMAS}
    for k, es, en, ids in TEMAS_NUEVOS: m.TEMAS.insert(k, dict(es=es, en=en, ids=ids.split()))
    assert len(DE_ANTES) == len(m.FUENTES)
    todas = list(zip(DE_ANTES, m.FUENTES)) + [(i, ({L: por_id[i][L]["fecha"] for L in ("es", "en")}, [url(*x) for x in v])) for i, v in FUENTES.items()]
    m.FUENTES[:] = [f for _, f in sorted(todas, key=lambda x: ORDEN.index(x[0]))]
