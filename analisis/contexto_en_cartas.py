"""Escribe «Contexto histórico y personajes» en los dos README de cada carta, entre las marcas <!-- contexto -->, y copia allí sus retratos.
Los textos salen de cartas.py, retratos.py y biografias.py: se corrigen aquí, no en cada carta. Se puede repetir sin duplicar nada.
Uso: python3 -I analisis/contexto_en_cartas.py . [id de carta ...]   (vuelve a generar también la página de entrada)"""
import importlib.util, pathlib, re, shutil, sys
raiz = pathlib.Path(sys.argv[1]).resolve(); pedidas = sys.argv[2:]
spec = importlib.util.spec_from_file_location("generar", raiz / "analisis/generar.py"); G = importlib.util.module_from_spec(spec); spec.loader.exec_module(G)

CARPETAS = {"1525": "CartasNajera1521", "1524": "CartaVenecia1523", "1530": "CartaCarlosV1530", "1536": "CartaNieva1536", "1573": "CartaRoma1573", "1575-paris": "CartaParis1575", "1575-genova": "CartaGandia1575", "1580": "CartasZuniga1579", "1645": "CartaBriceno1645",
            "1605": "CartaSaboya1607", "1610": "CartaMilan1610", "1620": "CartaGondomar1620", "1624": "CartaLondres1624", "1629": "CartaAytona1629", "1632": "CartaLaxenburg1632", "1650": "CartasCardenas1650", "1675": "CartaAragon1675", "1687": "CartaLondres1687", "1690": "CartasFuensalida1688"}
X = {"es": dict(h="Contexto histórico y personajes", ir="[Contexto y personajes](#contexto-histórico-y-personajes)", ir_a="**Ir a:** ",
        bio="*Cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*",
        cred="Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. No todos son de la época de la carta. Autor, fecha e identificación son los que da Commons.",
        lic="- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes)."),
     "en": dict(h="Historical context and people", ir="[Context and people](#historical-context-and-people)", ir_a=("**Go to:** ", "**Jump to:** "),
        bio="*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*",
        cred="The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.",
        lic="- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).")}
# Avisos propios de la página de una carta, delante del contexto.
ANTES = {"1605": {
 "es": "**Sobre el año.** Esta página fecha la carta en 1607, como parece leerse al final de la copia. El contexto que sigue supone que es de 1605, que nos parece más probable (inferido): el encabezado de la misma copia parece decir 1605; la carta habla del «postrer cónclave»; el cardenal Valier murió en mayo de 1606, y Villena dejó la embajada de Roma ese mismo año. Además, la carta dice que en Francia solo queda el cardenal Gondi y que otros siguen en España, como cuenta la [historia de Pastor](https://www.cristoraul.org/ENGLISH/readinghall/THIRDMILLENNIUMLIBRARY/LUDWIG-VON-PASTOR/1-PAUL-V_The-Conclaves-in-the-Spring-of-1605-Leo-XI-and-Paul-V.html) de la primavera de 1605.",
 "en": "**On the year.** This page dates the letter 1607, as the end of the copy seems to read. The context below assumes it is from 1605, which we think more likely (inferred): the heading of the same copy seems to say 1605; the letter speaks of the “last conclave”; Cardinal Valier died in May 1606, and Villena left the embassy in Rome that same year. The letter also says that only Cardinal Gondi is left in France and that others are still in Spain, as [Pastor's history](https://www.cristoraul.org/ENGLISH/readinghall/THIRDMILLENNIUMLIBRARY/LUDWIG-VON-PASTOR/1-PAUL-V_The-Conclaves-in-the-Spring-of-1605-Leo-XI-and-Paul-V.html) tells of the spring of 1605."}}

# Páginas con su propio apartado de contexto: este programa no las toca.
CON_SU_CONTEXTO = {"1580-farnesio", "1837-alcudia", "1837-burdeos", "1841"}
# Las de resenas.py tampoco: su contexto está solo en el índice o en su propia página.
CON_SU_CONTEXTO |= set(G.rs.ORDEN) - set(G.rs.DE_ANTES) - {"1837-burdeos"}

# Cartas sin página propia: van en la página de otra, dentro de su mismo apartado.
OTRA = {"1573": "1572"}
OTRA_H = {"es": "### La otra carta de esta página", "en": "### The other letter on this page"}

def propios(j):
    """Retratos de la otra carta que no están ya en la principal."""
    ya = {r[0] for i, k in OTRA.items() if k == j for r in G.g.RETRATOS[i]}
    return [r for r in G.g.RETRATOS[j] if r[0] not in ya]

def todos(i): return G.g.RETRATOS[i] + (propios(OTRA[i]) if i in OTRA else [])

def otra(c, L):
    t, d = G.T[L], c[L]; cola = list(G.b.CARTAS[c["id"]]); indice = f"{G.m.G}cartas-cifradas/blob/main/{t['readme']}#carta-{c['id']}"
    ver = f"[Su ficha en la serie]({indice}) · [Cómo se comprobó la clave en ella](#{d['apartado']})" if L == "es" else f"[Its entry in the series]({indice}) · [How the key was tested on it](#{d['apartado']})"
    return [OTRA_H[L], "", f"**{d['de']} → {d['a']}.** *{d['datos']}. {c['mss'] if L == 'es' else c['mss_en']}.* {d['intro']}", "", f"{t['porque']} {d['contexto']}", "", f"{t['preocupa']} {d['problema']}", ""] + (G.galeria(propios(c["id"]), L) + [""] if propios(c["id"]) else []) + [
        f"- *{r}:* {G.enlazar(x, cola, L)}" for r, x in d["personas"]] + ["", ver, ""]

def seccion(c, L):
    t, x, d, i = G.T[L], X[L], c[L], c["id"]; k = 0 if L == "es" else 1; lista = G.g.RETRATOS[i]
    lic = {"Public domain": t["creditos"][3], "CC BY 2.0": "[CC BY 2.0](https://creativecommons.org/licenses/by/2.0/)", "CC BY-SA 4.0": "[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)", "CC0": "CC0"}
    cola = list(G.b.CARTAS[i]); o = [f"## {x['h']}", ""]
    if i in ANTES: o += [ANTES[i][L], ""]
    o += [f"{t['porque']} {d['contexto']}", "", f"{t['preocupa']} {d['problema']}", "", t["quien"], ""] + G.galeria(lista, L) + [""]
    o += [f"- *{r}:* {G.enlazar(txt, cola, L)}" for r, txt in d["personas"]] + [""]; assert not cola, i
    if i in OTRA: o += otra(next(y for y in G.m.CARTAS if y["id"] == OTRA[i]), L)
    o += [x["bio"], ""]
    o += [f"<details><summary><b>{t['creditos'][0]}</b></summary>", "", x["cred"], ""]
    for r in todos(i):
        reg = G.REG[r[0]]; u = reg["page"].replace("(", "%28").replace(")", "%29")
        o.append(f"- **{r[1] if L == 'es' else r[3]}:** {G.g.CREDITOS[r[0]][k]}. {lic[reg['LicenseShortName']]}. [Wikimedia Commons]({u})")
    return "\n".join(o + ["", "</details>"])

def main():
    cartas = {c["id"]: c for c in G.m.CARTAS}; assert set(cartas) == set(CARPETAS) | set(OTRA.values()) | CON_SU_CONTEXTO
    for i, carpeta in CARPETAS.items():
        if pedidas and i not in pedidas: continue
        R = raiz.parent / carpeta; dest = R / "docs/img/retratos"; dest.mkdir(parents=True, exist_ok=True)
        for r in todos(i): shutil.copyfile(raiz / G.fichero(r[0]), R / G.fichero(r[0]))
        for L, f in (("es", "README.es.md"), ("en", "README.md")):
            p = R / f; s = p.read_text(encoding="utf-8"); a, z = "<!-- contexto -->", "<!-- /contexto -->"; cuerpo = f"{a}\n{seccion(cartas[i], L)}\n\n{z}"
            if a in s:
                assert s.count(a) == s.count(z) == 1; s = s[:s.index(a)] + cuerpo + s[s.index(z) + len(z):]
            else:
                h = [m.start() for m in re.finditer(r"^## ", s, re.M)]; assert len(h) > 3
                s = s[:h[1]] + cuerpo + "\n\n" + s[h[1]:]
                ir = [q for q in ((X[L]["ir_a"],) if L == "es" else X[L]["ir_a"]) if s.count("\n" + q) == 1]; assert len(ir) == 1, (i, f)
                s = s.replace("\n" + ir[0], "\n" + ir[0] + X[L]["ir"] + " · ", 1)
                assert re.search(r"^## Licen", s, re.M) and s.rstrip().splitlines()[-1].startswith("- **"); s = s.rstrip() + "\n" + X[L]["lic"] + "\n"
            p.write_text(s, encoding="utf-8")
        print(i, carpeta, len(todos(i)), "retratos")
main()
