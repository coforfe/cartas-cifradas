"""Une a la página las cartas que entraron con su reseña el 1-1-2027 (resenas_a.py, resenas_b.py y resenas_tabla.py).
generar.py llama a montar(m, q, g, b) justo después de cargar cartas.py, tecnicas.py, retratos.py y biografias.py."""
import importlib.util, pathlib, re, urllib.parse

AQUI = pathlib.Path(__file__).resolve().parent
def cargar(n):
    s = importlib.util.spec_from_file_location(n, AQUI / f"{n}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

ORDEN = ["1517", "1521", "1522", "1525", "1524", "1530", "1536", "1546", "1551", "1555-savoya", "1555-flota", "1571", "1572-doria", "1572", "1573", "1575-idiaquez", "1575-paris", "1575-genova", "1576", "1578", "1578-curiel", "1578-mendoza", "1579-mendoza", "1580-farnesio", "1580", "1581-sfondrato", "1581-doria",
         "1585-olivares", "1585-doria", "1587", "1588", "1595", "1595-champagney", "1595-champlitte", "1605", "1610", "1615", "1620", "1624", "1629", "1632", "1633", "1645", "1647", "1650-laura", "1650-longone", "1650", "1650-caracena", "1652", "1674", "1675-borja", "1675-mendieta", "1675", "1676-monterrey", "1676-mendieta", "1676-bergeyck", "1677", "1679", "1681", "1685", "1687", "1690",
         "1818", "1837-alcudia", "1837-burdeos", "1841", "1897"]

# Biografías que ya estaban, con el nombre corto que usan las reseñas.
YA = dict(carlos5="Q32500", felipe2="Q34417", juanaustria="Q157107", enrique3="Q53448", alencon="Q318380", carlosmanuel="Q318091", granvela="Q1355746", felipe4rey="felipe4", juanjose="Q442594", carlos2="Q36174", ronquillo="Q2066763", farnesio="farnesio", luis13="Q737533")
def e(es=None, en=None, **k): return {**({"es": es} if es else {}), **({"en": en} if en else {}), **k}
BIO = dict(
    cardona=e("Ramón Folch de Cardona-Anglesola", "Ramón de Cardona"), leon10=e("León X", "Pope Leo X"), navarro=e("Pedro Navarro", "Pedro Navarro"), petrucci=e(en="Borghese Petrucci"), moncada=e("Hugo de Moncada"), baglioni=e("Gian Paolo Baglioni", "Gian Paolo Baglioni"),
    arcos=e("Rodrigo Ponce de León (m. 1530)"), adriano6=e("Adriano VI", "Pope Adrian VI"), colonna=e("Próspero Colonna", "Prospero Colonna"), almirante=e("Fadrique Enríquez de Velasco", "Fadrique Enríquez de Velasco"),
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
    lamotte=e(fr="Valentin de Pardieu"), mendozalondres=e(en="Bernardino de Mendoza"), casimiro=e("Juan Casimiro del Palatinado-Simmern", "John Casimir of the Palatinate-Simmern"),
    champagney=e(fr="Frédéric Perrenot de Granvelle"), condestable5=e("Juan Fernández de Velasco y Tovar", "Juan Fernández de Velasco y Tovar, 5th Duke of Frías"), varax=e(fr="Philibert de Rye (comte)"),
    hinojosa=e("Juan de Mendoza y Velasco"), santacruz2=e("Álvaro de Bazán y Benavides"), lemos7=e("Pedro Fernández de Castro y Andrade"), tursi=e("Carlo Doria", "Carlo Doria"),
    bejar=e("Manuel López de Zúñiga y Sarmiento de Silva"), apodaca=e("Juan José Ruiz de Apodaca y Eliza", "Juan Ruiz de Apodaca, 1st Count of Venadito"), pizarro=e("José García de León y Pizarro", "José García de León y Pizarro"), lallemand=e(en="François Antoine Lallemand"))

# Retratos nuevos (descargados el 1-1-2027 con permiso): clave de registro.json -> (biografía, nombre en inglés, autor y fecha es, autor y fecha en).
KHM = ("Kunsthistorisches Museum de Viena", "Kunsthistorisches Museum, Vienna")
PARRINO = ("grabado anónimo del libro de Parrino sobre los virreyes de Nápoles, hacia 1692-1694, un siglo posterior; Biblioteca Nacional de España", "anonymous print from Parrino's book on the viceroys of Naples, about 1692-1694, a century later; Biblioteca Nacional de España")
NUEVOS = {
    "Adriano VI": ("adriano6", "Adrian VI", "según Jan van Scorel, siglo XVI; Centraal Museum de Utrecht", "after Jan van Scorel, 16th century; Centraal Museum, Utrecht"),
    "Fadrique Enríquez": ("almirante", "Fadrique Enríquez", "litografía de Eusebio Letre, siglo XIX, muy posterior; Biblioteca Nacional de España", "lithograph by Eusebio Letre, 19th century, much later; Biblioteca Nacional de España"),
    "María de Hungría": ("mariahungria", "Mary of Hungary", "Hans Krell, 1524; Bayerische Staatsgemäldesammlungen", "Hans Krell, 1524; Bayerische Staatsgemäldesammlungen"),
    "Viglius": ("viglius", "Viglius", "Frans Pourbus el Viejo, entre 1562 y 1567", "Frans Pourbus the Elder, between 1562 and 1567"),
    "Andrea Doria": ("andreadoria", "Andrea Doria", "Sebastiano del Piombo, hacia 1526", "Sebastiano del Piombo, about 1526"),
    "Ferrante Gonzaga": ("gonzaga", "Ferrante Gonzaga", "Fermo Guisoni, siglo XVI", "Fermo Guisoni, 16th century"),
    "María de Austria": ("mariaaustria", "Maria of Austria", f"anónimo, después de 1557; {KHM[0]}", f"anonymous, after 1557; {KHM[1]}"),
    "Maximiliano II": ("maximiliano2", "Maximilian II", f"taller de Nicolas Neufchatel, 1566; {KHM[0]}", f"workshop of Nicolas Neufchatel, 1566; {KHM[1]}"),
    "Antonio de Granvela": ("granvela2", "Antoine de Granvelle", "Frans Floris, siglo XVI; Fundación Bemberg, Toulouse. Foto de Didier Descouens", "Frans Floris, 16th century; Fondation Bemberg, Toulouse. Photo by Didier Descouens"),
    "Manuel Filiberto": ("filiberto", "Emmanuel Philibert", "atribuido a Giorgio Soleri, segunda mitad del siglo XVI; El Escorial", "attributed to Giorgio Soleri, second half of the 16th century; El Escorial"),
    "Carlos IX": ("carlos9", "Charles IX", "François Clouet, siglo XVI; Fundación Bemberg, Toulouse. Foto de Didier Descouens", "François Clouet, 16th century; Fondation Bemberg, Toulouse. Photo by Didier Descouens"),
    "Cosme I de Médici": ("cosme1", "Cosimo I de' Medici", "Bronzino, 1545", "Bronzino, 1545"),
    "Juan Andrea Doria": ("jadoria", "Juan Andrea Doria", "Alessandro Vaiani, hacia 1594", "Alessandro Vaiani, about 1594"),
    "Rodolfo II": ("rodolfo2", "Rudolf II", "Joseph Heintz el Viejo, 1594", "Joseph Heintz the Elder, 1594"),
    "Lesdiguières": ("lesdiguieres", "Lesdiguières", "anónimo, 1597; musée Magnin, Dijon", "anonymous, 1597; Musée Magnin, Dijon"),
    "Mayenne": ("mayenne", "Mayenne", "según Étienne Dumonstier, hacia 1580", "after Étienne Dumonstier, about 1580"),
    "Enrique IV": ("enrique4", "Henry IV", "Frans Pourbus el Joven, antes de 1622", "Frans Pourbus the Younger, before 1622"),
    "Turena": ("turena", "Turenne", "Merry-Joseph Blondel, 1835, copia de un original del castillo de Beauregard", "Merry-Joseph Blondel, 1835, copy of an original in the Château de Beauregard"),
    "La Noue": ("lanoue", "La Noue", "anónimo, siglo XVI", "anonymous, 16th century"),
    "Conde de Olivares": ("olivares2", "Count of Olivares", *PARRINO), "Primer duque de Osuna": ("osuna1", "First Duke of Osuna", *PARRINO),
    "Bromley": ("bromley", "Bromley", "grabado anónimo; de su época, según Commons", "anonymous print; from his time, according to Commons"),
    "Épernon": ("epernon", "Épernon", "anónimo, 1593", "anonymous, 1593"),
    "Cristina de Francia": ("cristina", "Christine of France", "escuela francesa, hacia 1640; Walters Art Museum, Baltimore. El museo la titula como su hermana Enriqueta María; Commons la identifica como Cristina", "French school, about 1640; Walters Art Museum, Baltimore. The museum titles it as her sister Henrietta Maria; Commons identifies her as Christine"),
    "Francisco de Melo": ("melo", "Francisco de Melo", "grabado anónimo, siglo XVII", "anonymous print, 17th century"),
    "Luis de Haro": ("haro", "Luis de Haro", "Joannes Meyssens, entre 1659 y 1670", "Joannes Meyssens, between 1659 and 1670"),
    "Villahermosa": ("villahermosa", "Villahermosa", "Johann Friedrich Leonart, entre 1675 y 1677; Rijksmuseum", "Johann Friedrich Leonart, between 1675 and 1677; Rijksmuseum"),
    "Leopoldo I": ("leopoldo1", "Leopold I", f"Benjamin von Block, 1672; {KHM[0]}", f"Benjamin von Block, 1672; {KHM[1]}"),
    "Agurto": ("agurto", "Agurto", "Richard Collin, 1687; Biblioteca Digital Hispánica", "Richard Collin, 1687; Biblioteca Digital Hispánica"),
    "Béjar": ("bejar", "Duke of Béjar", "Romeyn de Hooghe, 1682", "Romeyn de Hooghe, 1682"),
    "Apodaca": ("apodaca", "Apodaca", "anónimo, siglo XIX", "anonymous, 19th century"),
    "García de León y Pizarro": ("pizarro", "García de León y Pizarro", "Ángel de Saavedra, duque de Rivas, hacia 1813", "Ángel de Saavedra, Duke of Rivas, about 1813")}
ROTULO = {"Mayenne": "El duque de Mayenne", "Turena": "El vizconde de Turena", "Villahermosa": "El duque de Villahermosa", "Conde de Olivares": "El conde de Olivares", "Primer duque de Osuna": "El primer duque de Osuna", "Béjar": "El duque de Béjar", "Épernon": "El duque de Épernon",
    "Apodaca": "Juan Ruiz de Apodaca", "García de León y Pizarro": "José García de León y Pizarro", "Bromley": "Thomas Bromley", "La Noue": "François de La Noue", "Agurto": "Francisco Antonio de Agurto", "Juan José de Austria": "Don Juan José de Austria", "Duque de Alençon": "El duque de Alençon", "Granvela": "Nicolás de Granvela"}
ROTULO_EN = {"Mayenne": "The Duke of Mayenne", "Turena": "The Viscount of Turenne", "Villahermosa": "The Duke of Villahermosa", "Conde de Olivares": "The Count of Olivares", "Primer duque de Osuna": "The first Duke of Osuna", "Béjar": "The Duke of Béjar", "Épernon": "The Duke of Épernon",
    "Apodaca": "Juan Ruiz de Apodaca", "García de León y Pizarro": "José García de León y Pizarro", "Bromley": "Thomas Bromley", "La Noue": "François de La Noue", "Agurto": "Francisco Antonio de Agurto", "Juan José de Austria": "Don Juan José de Austria", "Duque de Alençon": "The Duke of Alençon", "Granvela": "Nicolas de Granvelle",
    "Carlos V": "Charles V", "Felipe II": "Philip II", "Felipe IV": "Philip IV", "Carlos II": "Charles II", "Enrique III": "Henry III", "Carlos Manuel I": "Charles Emmanuel I", "Don Juan de Austria": "Don John of Austria", "Luis XIII": "Louis XIII"}
ESC, REC, ELREY = ("escribe", "writer"), ("recibe", "recipient"), ("el rey", "the King")
# Retratos de cada carta, en orden: quien escribe, quien recibe y los nombrados.
CARAS = {
    "1517": [("Carlos V", *REC)],
    "1521": [("Adriano VI", "el cardenal, gobernador (inferido)", "the cardinal, governor (inferred)"), ("Fadrique Enríquez", "el almirante, gobernador (inferido)", "the admiral, governor (inferred)"), ("Carlos V", "rey, ausente de España", "King, away from Spain")],
    "1522": [("Carlos V", *REC), ("Adriano VI", "el papa, que duda", "the pope, who hesitates")],
    "1546": [("Viglius", "quizá, quien escribe", "perhaps the writer"), ("María de Hungría", *REC), ("Carlos V", "el Emperador, su hermano", "the Emperor, her brother"), ("Granvela", "a quien esperaban", "whom they were waiting for")],
    "1551": [("Carlos V", *ESC), ("Andrea Doria", *REC), ("Ferrante Gonzaga", *REC), ("María de Austria", "a quien hay que recoger", "to be fetched"), ("Maximiliano II", "a quien hay que recoger", "to be fetched")],
    "1555-savoya": [("Antonio de Granvela", *REC), ("Manuel Filiberto", "duque de Saboya", "Duke of Savoy")],
    "1555-flota": [("Carlos V", "recibe (inferido)", "recipient (inferred)")],
    "1571": [("Felipe II", *REC), ("Carlos IX", "rey de Francia", "King of France"), ("Cosme I de Médici", "duque de Florencia", "Duke of Florence")],
    "1572-doria": [("Juan Andrea Doria", *ESC), ("Felipe II", *REC)],
    "1575-idiaquez": [("Don Juan de Austria", "su carta va con el correo (inferido)", "his letter goes with the courier (inferred)"), ("Juan Andrea Doria", "mandaba a los de fuera", "led those outside"), ("Felipe II", "el rey de los dos embajadores", "the king of both ambassadors")],
    "1576": [("Felipe II", *REC), ("Rodolfo II", "el Emperador", "the Emperor")],
    "1578": [("Felipe II", *ESC), ("Juan Andrea Doria", *REC), ("Don Juan de Austria", "«mi hermano» (inferido)", "“my brother” (inferred)")],
    "1578-curiel": [("Don Juan de Austria", *ESC), ("Enrique III", "«el Rey Cristianísimo»", "“the Most Christian King”"), ("Felipe II", *ELREY)],
    "1578-mendoza": [("Felipe II", "el rey a quien sirve", "the king he serves"), ("Don Juan de Austria", "«Su Alteza» (inferido)", "“Su Alteza” (inferred)")],
    "1579-mendoza": [("Felipe II", "el rey a quien sirve", "the king he serves")],
    "1581-sfondrato": [("Carlos Manuel I", "duque de Saboya, que propone el pago", "Duke of Savoy, who proposes the payment"), ("Lesdiguières", "a quien pagarían", "the man to be paid"), ("Mayenne", "«Umena»", "“Umena”"), ("Duque de Alençon", "«Lansón»", "“Lansón”"), ("Felipe II", "a quien se manda la copia", "who is sent the copy")],
    "1581-doria": [("Juan Andrea Doria", *ESC), ("Felipe II", *REC), ("Enrique IV", "en la carta, «el de Navarra»", "in the letter, “he of Navarre”"), ("Turena", "preso", "prisoner"), ("La Noue", "preso", "prisoner"), ("Enrique III", "el rey de Francia", "the King of France")],
    "1585-olivares": [("Conde de Olivares", *ESC), ("Felipe II", "el rey a quien sirve", "the king he serves")],
    "1585-doria": [("Juan Andrea Doria", *ESC), ("Felipe II", *REC), ("Conde de Olivares", "embajador en Roma", "ambassador in Rome"), ("Primer duque de Osuna", "virrey de Nápoles", "viceroy of Naples")],
    "1587": [("Felipe II", *REC), ("Bromley", "el canciller que acababa de morir", "the chancellor who had just died"), ("Épernon", "gobernador de Provenza", "governor of Provence")],
    "1588": [("Juan Andrea Doria", *ESC), ("Felipe II", "el rey que tendría que decidir", "the king who would have to decide")],
    "1595": [("Felipe II", *ESC), ("Mayenne", "«Umena» (inferido)", "“Umena” (inferred)"), ("Enrique IV", "«el de Bearne»", "“el de Bearne”")],
    "1595-champagney": [("Antonio de Granvela", "el hermano de quien escribe", "the writer's brother"), ("Felipe II", *ELREY), ("Enrique IV", "el enemigo al otro lado de la frontera", "the enemy across the border")],
    "1595-champlitte": [("Enrique IV", "«le prince de Bearn»", "“le prince de Bearn”"), ("Felipe II", *ELREY)],
    "1615": [("Carlos Manuel I", "duque de Saboya, el enemigo", "Duke of Savoy, the enemy"), ("Felipe III", *ELREY)],
    "1633": [("Francisco de Melo", "guardaba el papel", "kept the paper"), ("Luis XIII", "el rey de Francia", "the King of France"), ("Cristina de Francia", "«Madama» (inferido)", "“Madama” (inferred)"), ("Felipe IV", "el rey cuya clave se usa", "the King whose key is used")],
    "1647": [("Felipe IV", *REC)],
    "1650-laura": [],
    "1650-longone": [("Juan José de Austria", *ESC)],
    "1650-caracena": [("Felipe IV", "el rey al que sirven los dos", "the king both serve")],
    "1652": [("Luis de Haro", *ESC), ("Felipe IV", *ELREY)],
    "1674": [("Villahermosa", "recibe (inferido)", "recipient (inferred)"), ("Carlos II", *ELREY)],
    "1675-borja": [("Villahermosa", *REC), ("Carlos II", *ELREY), ("Juan José de Austria", "«el señor don Juan»", "“el señor don Juan”")],
    "1675-mendieta": [("Villahermosa", *REC), ("Carlos II", *ELREY)],
    "1676-monterrey": [("Villahermosa", *REC), ("Carlos II", *ELREY)],
    "1676-mendieta": [("Villahermosa", *REC), ("Carlos II", *ELREY), ("Pedro Ronquillo", "nombrado en la carta", "named in the letter")],
    "1679": [("Villahermosa", *REC)],
    "1676-bergeyck": [("Carlos II", *REC), ("Villahermosa", "el gobernador de Flandes", "the governor of Flanders")],
    "1677": [("Juan José de Austria", *ESC), ("Villahermosa", "recibe (inferido)", "recipient (inferred)"), ("Leopoldo I", "el Emperador", "the Emperor"), ("Carlos II", *ELREY)],
    "1681": [],
    "1685": [("Béjar", "quizá, quien recibe", "perhaps the recipient"), ("Agurto", "el gobernador", "the governor"), ("Carlos II", *ELREY)],
    "1818": [("Apodaca", *ESC), ("García de León y Pizarro", *REC)],
    "1897": []}

CY = "https://github.com/dbourdeau/cyphersolver/"
# Cartas que ya tienen carpeta con su solución en Cyphersolver (comprobado el 1-1-2027).
FICHA = {"1517": "cardona1517", "1521": "munozcordoba1521", "1546": "hungary1546", "1555-savoya": "savoia1555", "1555-flota": "sosa1554/letters2-5", "1571": "oviedo1571", "1572-doria": "doria1572", "1581-sfondrato": "genova1580/idiaquez1577/sfondrato1581", "1585-doria": "sfondrati1583/doria1585",
         "1650-longone": "juanjose1650", "1652": "juanjose1650", "1681": "trolope1680", "1685": "pena1685"}
# El anclaje de la clave en el README de cada carta, cuando no es el corriente.
CLAVE = {"1679": ("la-tabla-versión-1", "the-table-version-1"), "1595-champlitte": ("la-cifra", "the-cipher"), "1674": ("la-clave", "the-key"), "1676-monterrey": ("cómo-es-la-clave-de-cyphersolver", "the-key-cyphersolvers"), "1650-laura": ("cómo-es-la-clave", "what-the-key-is-like"), "1647": ("la-clave", "the-key"), "1650-caracena": ("la-clave", "the-key"), "1575-idiaquez": ("la-clave-y-cómo-se-aplicó", "the-key-and-how-it-was-applied"), "1633": ("la-clave-y-cómo-se-aplicó", "the-key-and-how-it-was-applied")}
CARACTER = {"1517", "1522", "1595-champlitte", "1578-curiel", "1578-mendoza", "1579-mendoza", "1595-champagney", "1521", "1546", "1551", "1555-savoya", "1555-flota"}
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
CORTO = {"1517": ("1517 y 1520", "1517 and 1520"), "1521": ("1521", "1521"), "1525": ("1523-1526",) * 2, "1546": ("1546",) * 2, "1551": ("1551",) * 2, "1555-savoya": ("Londres, 1555", "London, 1555"), "1555-flota": ("Sevilla, 1555", "Seville, 1555"), "1571": ("1571",) * 2,
    "1572-doria": ("Génova, 1572", "Genoa, 1572"), "1572": ("Venecia, 1572", "Venice, 1572"), "1575-idiaquez": ("Idiáquez, 1575",) * 2, "1575-paris": ("París, 1575", "Paris, 1575"), "1575-genova": ("Génova, 1575", "Genoa, 1575"), "1578-curiel": ("Namur, 1578",) * 2, "1578-mendoza": ("Londres, 1578", "London, 1578"), "1579-mendoza": ("Londres, 1579", "London, 1579"), "1580-farnesio": ("Mons, 1580",) * 2, "1580": ("Roma, 1580", "Rome, 1580"),
    "1581-sfondrato": ("Turín, 1581", "Turin, 1581"), "1581-doria": ("Doria, 1581",) * 2, "1585-olivares": ("Roma, 1585", "Rome, 1585"), "1585-doria": ("Loano, 1585",) * 2, "1595": ("San Lorenzo, 1595",) * 2, "1595-champagney": ("Dole, 1595",) * 2, "1595-champlitte": ("Champlitte, 1595",) * 2, "1615": ("Milán, 1615", "Milan, 1615"), "1647": ("Génova, 1647", "Genoa, 1647"), "1650-laura": ("Génova, 1650", "Genoa, 1650"), "1650-longone": ("Porto Longone, 1650",) * 2, "1650": ("Londres, 1650", "London, 1650"), "1650-caracena": ("Milán y Nápoles, 1650", "Milan and Naples, 1650"),
    "1675-borja": ("Borja, 1675",) * 2, "1675-mendieta": ("Mendieta, 1675",) * 2, "1675": ("Aragón, 1675",) * 2, "1676-monterrey": ("Monterrey, 1676",) * 2, "1676-mendieta": ("Mendieta, 1676",) * 2, "1676-bergeyck": ("Bergeyck, 1676",) * 2, "1837-alcudia": ("Viena, 1837", "Vienna, 1837"), "1837-burdeos": ("Burdeos, 1837", "Bordeaux, 1837")}
USA = dict(
    simple="1521 1536 1632 1681 1818",
    homofonos="1517 1522 1525 1530 1546 1555-savoya 1578-mendoza 1579-mendoza 1595-champagney 1595-champlitte 1605 1615 1620 1624 1629 1675-borja 1676-bergeyck 1677 1679 1685 1687 1690 1837-burdeos 1841 1897",
    nulos="1517 1522 1525 1524 1530 1555-savoya 1555-flota 1575-idiaquez 1575-paris 1575-genova 1576 1580-farnesio 1581-sfondrato 1595-champlitte 1615 1629 1633 1645 1647 1650 1650-caracena 1675 1690 1837-burdeos",
    marca="1522 1551 1555-flota 1571 1572-doria 1572 1573 1575-idiaquez 1575-paris 1575-genova 1576 1578 1578-curiel 1580-farnesio 1580 1581-sfondrato 1581-doria 1585-olivares 1585-doria 1587 1595 1615 1679",
    cambiadas="1610 1615 1620 1624 1629 1633 1645 1647 1650-laura 1650-longone 1650 1650-caracena 1652 1674 1675-borja 1675-mendieta 1675 1676-monterrey 1676-mendieta 1676-bergeyck 1687",
    filas="1588 1595 1615 1647 1650-laura 1650-longone 1650-caracena 1652 1675-borja 1676-bergeyck 1677 1685 1687",
    nomenclator="1517 1522 1525 1524 1551 1555-savoya 1572-doria 1572 1573 1575-idiaquez 1575-paris 1575-genova 1576 1578 1578-curiel 1578-mendoza 1580-farnesio 1580 1581-sfondrato 1581-doria 1585-olivares 1585-doria 1587 1588 1595 1595-champagney 1610 1615 1620 1624 1629 1633 1645 1647 1650-laura 1650 1650-caracena 1652 1674 1675-borja 1675-mendieta 1676-monterrey 1676-mendieta 1676-bergeyck 1677 1687 1690 1837-burdeos")

def tecnicas(texto, L):
    """Pone en la tabla de técnicas los enlaces de USA, por orden de fecha."""
    n = 0 if L == "es" else 1
    for k, v in USA.items():
        ids = v.split(); assert len(ids) == len(set(ids)) and set(ids) <= set(ORDEN), k
        texto = texto.replace(f"@{k}@", " · ".join(f"[{CORTO.get(i, (i, i))[n]}](#carta-{i})" for i in sorted(ids, key=ORDEN.index)))
    assert "@" not in texto
    return texto

# Temas: lo que se añade a los de cartas.py, y los nuevos.
TEMAS = {"Espías y correos secretos": "1555-savoya 1615 1681 1685", "Intrigas en la corte española": "1675-borja 1676-monterrey 1679", "Roma y los papas": "1517 1522 1585-olivares 1585-doria",
         "La rivalidad con Francia": "1517 1522 1551 1571 1572-doria 1575-idiaquez 1581-sfondrato 1581-doria 1595 1595-champagney 1595-champlitte 1633 1647 1650-longone 1652", "La guerra en los Países Bajos": "1578-curiel 1578-mendoza 1579-mendoza 1595 1674 1675-borja 1675-mendieta 1676-monterrey 1676-mendieta 1676-bergeyck 1677 1679 1685", "Inglaterra vista desde la embajada": "1578-mendoza 1579-mendoza 1587"}
TEMAS_NUEVOS = [(0, "Carlos V, sus guerras y sus hijos", "Charles V, his wars and his children", "1517 1521 1522 1525 1524 1530 1546 1551"), (5, "Génova, la república amiga", "Genoa, the friendly republic", "1571 1572-doria 1575-idiaquez 1576 1578 1585-doria 1587 1615 1647 1650-laura 1650-caracena"),
                (6, "El mar, el Turco y Argel", "The sea, the Turk and Algiers", "1585-doria 1588 1647"), (7, "La plata y las deudas", "Silver and debts", "1555-flota 1581-doria 1675-mendieta 1676-mendieta 1681"), (8, "América", "America", "1555-flota 1818 1897")]
# Páginas consultadas para el contexto: (idioma, título en Wikipedia) o (nombre, dirección).
FUENTES = {"1517": [("en", "Borghese Petrucci"), ("en", "Gian Paolo Baglioni"), ("Pedro Navarro, National Geographic", "https://historia.nationalgeographic.com.es/contexto/pedro-navarro-inventor-minas-explosivas-y-uno-corsarios-mas-temidos-mediterraneo_26932")], "1522": [("en", "Prospero Colonna"), ("en", "Battle of Bicocca"), ("en", "Pope Adrian VI"), ("Bergenroth, Calendar of State Papers, Spain, II, n.º 512", "https://www.british-history.ac.uk/cal-state-papers/spain/vol2/pp510-519")], "1521": [("en", "Revolt of the Comuneros"), ("en", "Battle of Villalar")], "1546": [("en", "Schmalkaldic War"), ("en", "Mary of Hungary (governor of the Netherlands)")], "1551": [("en", "Maria of Austria, Holy Roman Empress"), ("en", "Italian War of 1551–1559")],
    "1555-savoya": [("en", "Emmanuel Philibert, Duke of Savoy"), ("en", "Ercole II d'Este")], "1555-flota": [("es", "Casa de la Contratación de Indias"), ("en", "Fugger family")], "1571": [("it", "Ludovico Birago"), ("en", "Battle of Lepanto")], "1572-doria": [("en", "Giovanni Andrea Doria")],
    "1575-idiaquez": [("Giovanni Andrea Doria, Treccani", "https://www.treccani.it/enciclopedia/giovanni-andrea-doria_(Dizionario-Biografico)/")],
    "1576": [("en", "Marquisate of Finale"), ("it", "Del Carretto"), ("Alfonso Del Carretto, Treccani", "https://www.treccani.it/enciclopedia/del-carretto-alfonso-marchese-del-finale_(Dizionario-Biografico)/")],
    "1578": [("Bartolomeo Coronata, Treccani", "https://www.treccani.it/enciclopedia/bartolomeo-coronata_(Dizionario-Biografico)/"), ("en", "Giovanni Battista Gentile Pignolo")], "1578-curiel": [("en", "John of Austria"), ("en", "Battle of Gembloux (1578)"), ("fr", "Valentin de Pardieu")], "1578-mendoza": [("en", "Bernardino de Mendoza"), ("en", "Gravelines")], "1579-mendoza": [("en", "John Casimir of the Palatinate-Simmern")], "1581-sfondrato": [("en", "François de Bonne, Duke of Lesdiguières"), ("en", "Charles, Duke of Mayenne")],
    "1581-doria": [("en", "Henri de La Tour d'Auvergne, Duke of Bouillon"), ("en", "Ingelmunster")], "1585-olivares": [("en", "1585 conclave"), ("en", "Ferdinando I de' Medici")], "1585-doria": [("en", "Pope Sixtus V"), ("it", "Cipriano Pallavicino")],
    "1587": [("en", "Thomas Bromley"), ("en", "Spanish Armada")], "1588": [("en", "Capture of Béjaïa (1555)")], "1595": [("en", "Franco-Spanish War (1595–1598)"), ("Besançon, traité de neutralité, 22-9-1595", "https://memoirevive.besancon.fr/ark:/48565/m1pw596k7vsb")], "1595-champagney": [("fr", "Frédéric Perrenot de Granvelle"), ("fr", "Philibert de Rye (comte)"), ("en", "Franco-Spanish War (1595–1598)")], "1595-champlitte": [("en", "Franco-Spanish War (1595–1598)"), ("Besançon, traité de neutralité, 22-9-1595", "https://memoirevive.besancon.fr/ark:/48565/m1pw596k7vsb")], "1615": [("en", "War of the Montferrat Succession"), ("es", "Juan de Mendoza y Velasco")], "1633": [("en", "Cardinal-Infante Ferdinand of Austria"), ("en", "Christine of France")], "1647": [("en", "Cretan War (1645–1669)"), ("en", "Sala Regia (Vatican)"), ("en", "Louis, Grand Condé")], "1650-longone": [("en", "John Joseph of Austria")],
    "1652": [("en", "Luis Méndez de Haro")], "1674": [("en", "Franco-Dutch War")], "1679": [("en", "Treaties of Nijmegen")], "1675-borja": [("en", "Treaties of Nijmegen"), ("es", "Juan Domingo de Haro")], "1675-mendieta": [("en", "Franco-Dutch War")], "1676-monterrey": [("en", "Franco-Dutch War"), ("en", "Treaties of Nijmegen")], "1676-mendieta": [("en", "Franco-Dutch War")], "1676-bergeyck": [("nl", "Jan Baptist van Brouchoven")],
    "1677": [("en", "Charles Henri, Prince of Commercy"), ("en", "Charles V of Lorraine")], "1681": [("es", "Félix Nieto de Silva")], "1685": [("Francisco Antonio de Agurto, Historia Hispánica", "https://historia-hispanica.rah.es/biografias/1494-francisco-antonio-agurto-y-salcedo"), ("en", "Ottone Enrico del Caretto, Marquis of Savona")],
    "1818": [("en", "Champ d'Asile"), ("en", "Juan Ruiz de Apodaca, 1st Count of Venadito")], "1897": [("en", "Cuban War of Independence"), ("en", "Valeriano Weyler")]}
DE_ANTES = "1525 1524 1530 1536 1572 1573 1575-paris 1575-genova 1580-farnesio 1580 1605 1610 1620 1624 1629 1632 1645 1650 1675 1687 1690 1837-alcudia 1841".split()

def url(l, t):
    if t.startswith("https://"): return (l, t.replace("(", "%28").replace(")", "%29"))
    return (t, f"https://{l}.wikipedia.org/wiki/" + urllib.parse.quote(t.replace(" ", "_"), safe="_,-").replace("(", "%28").replace(")", "%29"))

def montar(m, q, g, b):
    filas = {f[1]: f for f in cargar("resenas_tabla").MAS}
    nuevas = cargar("resenas_a").R + cargar("resenas_b").R
    assert set(filas) == {c["repo"] for c in nuevas}
    b.BIO.update({k: v for k, v in BIO.items() if k not in b.BIO})
    b.RETRATOS.update({p: x[0] for p, x in NUEVOS.items()}); g.CREDITOS.update({p: x[2:] for p, x in NUEVOS.items()})
    assert set(CARAS) == {c["id"] for c in nuevas}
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
        m.CARTAS.append(r); b.CARTAS[i] = bios["es"]; g.RETRATOS[i] = [(p, ROTULO.get(p, p), pe, ROTULO_EN.get(p) or (NUEVOS[p][1] if p in NUEVOS else p), pi) for p, pe, pi in CARAS[i]]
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
