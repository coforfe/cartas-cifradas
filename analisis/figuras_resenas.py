"""Dibujos del índice para las cartas que entraron con reseña desde el 1-1-2027. No son fotos: los signos salen de la copia de cada repositorio.
Cada renglón son dos textos con el mismo número de piezas: los signos, con la notación de la copia, y lo que vale cada uno; « / » separa palabras.
Las formas son esquemáticas. Las marcas de encima y de debajo se ponen en su sitio cuando el protocolo de la carta lo dice. Lo que vale cada signo va en rojo.
Uso: python3 -I analisis/figuras_resenas.py . [id …]"""
import pathlib, re, sys
from PIL import Image, ImageDraw, ImageFont

raiz = pathlib.Path(sys.argv[1]).resolve(); S = raiz / "docs/img"
P, TINTA, ROJO = (246, 240, 226), (52, 40, 30), (190, 20, 20)
D = "/System/Library/Fonts/Supplemental/"
SIG, VAL = ImageFont.truetype(D + "Times New Roman Italic.ttf", 40), ImageFont.truetype(D + "Georgia Bold.ttf", 24)

VOL = ImageFont.truetype(D + "Times New Roman Italic.ttf", 25)

# nombre de la marca -> cómo se dibuja, por familias: {carácter de la copia: (sitio, dibujo)}
G1577 = {"_": "raya", "^": "angulo", "'": "agudo", "`": "grave", ":": "dos"}
CG12 = {"'": "agudo", "^": "angulo", "*": "cruz", ":": "dos", "=": "raya", "!": "cruz", ",": "_coma", ";": "_tilde"}
SIMB = ImageFont.truetype("/System/Library/Fonts/Apple Symbols.ttf", 46)
def fuente(t): return SIMB if any(ord(c) > 0x2100 or c in "§※" for c in t) else SIG      # los signos de planetas, flechas y cuadrados no están en la letra corriente
FAM = {"volado": {}, "llano": {}, "simbolos": {}, "mendoza": {"=": "raya", "-": "tacha", ",": "_cruz"}, "curiel": {"~": "_onda", "^": "angulo", ",": "_aspa", ".": "punto"}, "1551": {"^": "punto", "_": "_punto"}, "flota": {"'": "punto", ",": "_punto"}, "breve": {"~": "breve"},
       "1571": {";": "_agudo", "*": "punto", "'": "agudo", "=": "raya"}, "1572": {"*": "punto", ",": "_punto", "'": "agudo", ";": "_agudo", "_": "_raya"},
       "1576": {"~": "breve", "*": "punto"}, "paris": {"'": "agudo", ".": "punto"}, "1577": G1577, "cg12": CG12, "1679": {"~": "raya", "_": "_raya"}, "1685": {"=": "raya", "-": "tacha", "^": "angulo"}}


def partir(s, fam):
    m = [FAM[fam][c] for c in s[1:] if c in FAM[fam]]
    return s[0] + "".join(c for c in s[1:] if c not in FAM[fam]), m


def marca(g, c, y, m, an):
    if m == "tacha": g.line((c - an / 2 - 3, y + 30, c + an / 2 + 3, y + 22), fill=TINTA, width=3); return
    if m[0] == "_": y += 52; m = m[1:]
    R = {"raya": [(-12, 2, 12, 2)], "angulo": [(-9, 8, 0, -3), (0, -3, 9, 8)], "agudo": [(-5, 8, 7, -4)], "grave": [(-7, -4, 5, 8)], "cruz": [(-8, 2, 8, 2), (0, -6, 0, 10)],
         "coma": [(3, 0, -3, 9)], "tilde": [(-3, 0, 4, 4), (4, 4, -4, 10)], "onda": [(-11, 5, -5, 1), (-5, 1, 4, 6), (4, 6, 11, 2)], "aspa": [(-7, -2, 7, 10), (-7, 10, 7, -2)]}
    if m == "punto": g.ellipse((c - 4, y - 2, c + 4, y + 6), fill=TINTA)
    elif m == "dos":
        for d in (-7, 7): g.ellipse((c + d - 3, y - 1, c + d + 3, y + 5), fill=TINTA)
    elif m == "breve": g.arc((c - 11, y - 12, c + 11, y + 7), 15, 165, fill=TINTA, width=3)
    else:
        for a, b, x, z in R[m]: g.line((c + a, y + b, c + x, y + z), fill=TINTA, width=3)


def volado(g, c, y, t):
    """Una letra grande y, arriba a la derecha, otra pequeña: «f^7»."""
    a, b = t.split("^"); wa, wb = g.textlength(a, SIG), g.textlength(b, VOL); x = c - (wa + wb) / 2
    g.text((x, y + 46), a, font=SIG, fill=TINTA, anchor="ls"); g.text((x + wa + 1, y + 26), b, font=VOL, fill=TINTA, anchor="ls")


def dibujo(filas, fam, destino):
    M, alto = 45, 132; im = Image.new("RGB", (1400, 26 + alto * len(filas)), P); g = ImageDraw.Draw(im)
    for n, (s, v) in enumerate(filas):
        ps, pv = ([w.split() for w in t.split(" / ")] for t in (s, v)); assert [len(x) for x in ps] == [len(x) for x in pv], (destino, n, ps, pv)
        W = [[(partir(a, fam), b.replace("_", " ")) for a, b in zip(x, y)] for x, y in zip(ps, pv)]
        an = [[max(g.textlength(a[0].replace("^", ""), fuente(a[0])), g.textlength(b, VAL), 18) for a, b in w] for w in W]
        hu = sum(len(w) - 1 for w in W) + 2.6 * (len(W) - 1); h = min(26, (1400 - 2 * M - sum(map(sum, an))) / max(hu, 1)); assert h > 4.5, (destino, n, round(h, 1))
        x, y = M, 26 + alto * n
        for w, aw in zip(W, an):
            for ((b, ms), val), a in zip(w, aw):
                c = x + a / 2; (volado(g, c, y, b) if "^" in b else g.text((c, y + 46), b, font=fuente(b), fill=TINTA, anchor="ms"))
                for k, m in enumerate(ms): marca(g, c + 12 * (k - (len(ms) - 1) / 2) * (len({z[0] == "_" for z in ms}) == 1), y, m, g.textlength(b, SIG))
                g.text((c, y + 92), val, font=VAL, fill=ROJO, anchor="ms"); x += a + h
            x += 1.6 * h
    im.save(S / destino, quality=92); print(destino, im.size)


def letras(s, v):
    return " / ".join(" ".join(w) for w in s.split()), " / ".join(" ".join(w) for w in v.split())


# id: (familia, renglones, ejemplo)
F = {
 "1522": ("volado", [("f^7 / h^~ t^o m^o 6 / f^8 L^x d^x / gloria / d^D g^e L^y d^y / s^a", "de / h a ve r / di na ri / per / su ste ne re / lo"), ("ƻ– / m^k o– L^a / i t^~ u / delectatio", "et / te n go / c h e / el_Papa")],
          ("f^7 / h^~ t^o m^o 6 / f^8 L^x d^x", "de / h a ve r / di na ri")),
 "1517": ("llano", [("fid / g‡ m‡ ※ ff ø pp‡ m‡ / tue / tun g‡ ɔ ‡o ‡ / tef / gao", "la / c a r c o m a / de / en c i m a / del / papa"), ("χ‡ / ⊙ g‡ pul 5‡ ø fid / nag / tep / miq", "y / e c ha d o la / sobre / este / reyno")],
          ("nag / tep / miq", "sobre / este / reyno")),
 "1521": ("llano", [letras('p+s#Fo" 0Is 7f" "8o#f#F #0"sW"6+DI8 0#s#', "mirante por que estauan apercebidos para"), letras('+s 8I6s" oIss" TI6#oIF', "ir sobre torre lobaton")],
          letras('oIss" TI6#oIF', "torre lobaton")),
 "1546": ("llano", [(".. 8 # ^ 8 |- 8^ .. / o- T' 8 x // .. # ^ / .. 8 / o- : 8, +2 .. o- o- ^", "e n t e n d r e / l a n x i e t e / e n / l a q u e l l e"),
                    ("o- .. + / T = 8 + / + ^ 8^ +2 // # .. +2 8^ + / + 8- +2 +2 ^ 8 #", "l e s / b o n s / s e r v i t e u r s / s o u v e n t")], ("o- T' 8 x // .. # ^", "l a n x i e t e")),
 "1551": ("1551", [("9 h n v N / 9 a g^ D_ / gv / u s N i_ R / k s N / c B 9 q", "a l g u n / a c ha que / para / r o n pe r / c o n / e ll a s"),
                   ("y. N / D_ / i^ u_ q r^", "si n / que / pa re s ca")], ("9 h n v N / 9 a g^ D_ / gv / u s N i_ R", "a l g u n / a c ha que / para / r o n pe r")),
 "1555-savoya": ("breve", [("rh w- / w m2 q w- & s- c~ / w w- e' 30- u 30- u 30- w- p~", "h a / l a s a r e – / l a m i t i t i a –"),
                           ("w- t~ / e' 20- n~ / rh 30- s- & 30- / q 20- & w-", "a – / m e – / h i e r i / s e r a")], ("w w- e' 30- u 30- u 30- w- p~", "l a m i t i t i a –")),
 "1555-flota": ("flota", [("3, m . g N / s N / L' / m' A / r' i . w' m' / D, / c . A / g j / t' 3, q", "ve n i a n / e n / la / na o / ca p i ta na / que / d i o / a l / tra ve s"),
                          ("s N t, / w' u . S' / 7 / a, n, j", "e n tre / ta r i fa / y / be ge l")], ("L' / m' A / r' i . w' m'", "la / na o / ca p i ta na")),
 "1571": ("1571", [("7' 8; / 7' / 17 E* 14' 4+ / 12; / 20 10 28; / 20 8 / 96= / A / 20 8 / 80=", "ha le / ha / a vi sa do / que / e n tre / e l / [rey_de_Francia] / y / e l / [duque_de_Florencia]"),
                   ("17 / A / 28' 15+ 14 / 14; 21; 15+ 14", "a / y / tra to s / se cre to s")], ("17 / A / 28' 15+ 14 / 14; 21; 15+ 14", "a / y / tra to s / se cre to s")),
 "1572-doria": ("1572", [("X / S, 18, 13 7' / 11' / 6' 13 / 12; L' / 16* 6, 18'", "y / tra ta n do / lo / co n / mu cho / re ca to"), ("13* 9' 6. / n+ 17;", "ne go ci / o su")][:1],
                ("12; L' / 16* 6, 18'", "mu cho / re ca to")),
 "1575-idiaquez": ("paris", [("s' 2 / eb 3' 8b / 4' / v+ a+ 9. τ / h / #b eb f+ 2+ c+", "ha n / to ma do / la / es pe ci e / y / por to ve ne re")], ("#b eb f+ 2+ c+", "por to ve ne re")),
 "1576": ("1576", [("d6 h6 f / 8. oe 8e 3 h / ht 9+ e. ze 7 f / g+ h / ee a~6 h 9t / bt e", "ha ra n / qu al qui e r / re so lu ci o n / po r / li bra r se / de l")], ("g+ h / ee a~6 h 9t / bt e", "po r / li bra r se / de l")),
 "1578": ("1577", [("Zum / 23. 10^ / 7+_ 24i 11+ 6o_ / 15o_ / 7u' 20+ 6o_", "para_que / se an / cas ti ga dos / los / cul pa dos"),
                   ("7o^ 25i 17i 4 22.^ / 7o^ / 15o_ / 6. 23:+ / 22. 20u 30i= 7+", "con vi ni e ren / con / los / de ssa / re pu bli ca")], ("7+_ 24i 11+ 6o_ / 15o_ / 7u' 20+ 6o_", "cas ti ga dos / los / cul pa dos")),
 "1578-curiel": ("curiel", [("⊢~ / ▽^ / ○^ e~ $^ / ρ~ / σ7 ∠·⊢ 9 / ſ^ 6, / 3 e", "de / la / ma ne ra / que / po dri a / ha ver / e n"), ("⊢~ / ▽^ / σ·^ ⊣^ / ρ~ / ∞^ ⊕~ ⅃ ∞", "de / la / pla ca / que / sa be y s")],
                 ("▽^ / σ, ∞7 e^ / ⊢~ / ○7 ∞ / ⊢~ / ▽^ / ○7 Λ^", "la / per so na / de / mo s / de / la / mo ta")),
 "1578-mendoza": ("simbolos", [("g ○ / 4 m Ɔ 4 / q 10 ⊙ / 1 3 10 ⊙", "u m / a b r a / l o s / o i o s"), ("q ♁ / ⊙ ∝ ⊙ ſ 7 △ × 4", "l a / s o s p e c h a")], ("g ○ / 4 m Ɔ 4 / q 10 ⊙ / 1 3 10 ⊙", "u m / a b r a / l o s / o i o s")),
 "1579-mendoza": ("mendoza", [("qu= / 25 7, / 19 7, / 13 9 3 22 18 7,", "que / y o / n o / d u e r m o"), ("3= 19 / 3 8- 23 3= / 20 ƶ 22 23 6 12 9 17 ƶ 22", "e n / e s t e / p a r t i c u l a r")],
                  ("25 7, / 19 7, / 13 9 3 22 18 7,", "y o / n o / d u e r m o")),
 "1581-sfondrato": ("1577", [("60 16i' / 4_ 7u do_ / 24.^ 32i 10 / Vi V+ / 15+ / 11.u 22:+ / 4^ / pel", "60 mil / es cu dos / ten dri a / vi va / la / geu rra / en / Francia"), ("10 m. 23._", "10 me ses")][:1],
                    ("Vi V+ / 15+ / 11.u 22:+ / 4^ / pel", "vi va / la / geu rra / en / Francia")),
 "1581-doria": ("1577", [("20+ g+v / 20 mi' / 6u 7+ 6o_ / 10' / m._ / 28 / 6. / 4 / 4^ / 4 / m. 23._", "pa gar / 20 mil / du ca dos / al / mes / y / de / 4 / en / 4 / me ses"),
                         ("mo u. ri 10^ / til / 10' / 22. y / 6. / pel", "mo ue ri an / guerra / al / re y / de / Francia")], ("20+ g+v / 20 mi' / 6u 7+ 6o_ / 10' / m._", "pa gar / 20 mil / du ca dos / al / mes")),
 "1585-olivares": ("cg12", [("7' / 14e; 32|, / 7: / 4@ 22., / 2e / 8; 1.^ / 4e, 22| 11.^", "en / tem plar / el / hu mor / de / am bos / her ma nos")], ("8; 1.^ / 4e, 22| 11.^", "am bos / her ma nos")),
 "1585-doria": ("cg12", [("19e 13+ 8 / 10| / 12e, 2+ 9+ 21' / 2e / 10| / Vel", "se ri a / la / per di ci on / de / la / República"),
                         ("2e / 22|^ / 20e / 11. / 9.' 18+ 7 11e / 8: / com / 2e / rum", "de / mas / que / no / con ui e ne / al / servicio / de / V._Majestad")], ("12e, 2+ 9+ 21' / 2e / 10| / Vel", "per di ci on / de / la / República")),
 "1587": ("cg12", [("ful / 17, 11.^ / 7' 34e ve 11+ 7' 2. / 9.' / 12| 10| 24|^", "para / yr nos / en tre te ni en do / con / pa la bras"),
                   ("14| / ve 11e, / 8 / 12@ 11 9 14. / 19@ / co / { / 8, 22| 2|", "ta / te ner / a / pu n c to / su / gente / y / ar ma da")], ("9.' / 12| 10| 24|^", "con / pa la bras")),
 "1588": ("llano", [("m: / 13 60+ / 8 / 95 77 n / 88 / 11: 79 / 68+ / quen", "en / to mar / a / bu gi a / lo / ten gu / por / muy"), ("43 / 21 / 68 38' 8 / 39 93: 39+", "no / se / po dri a / de fen der")],
          ("43 / 21 / 68 38' 8 / 39 93: 39+", "no / se / po dri a / de fen der")),
 "1633": ("llano", [("H 13 / 113", "e l / rey_de_francia"), ("for p / pan / sel id ha / he 17 / 146", "co n / la / be ni da / de l / señor_cardenal")], ("pan / sel id ha", "la / be ni da")),
 "1647": ("1685", [("z / em ab / bac / 65 / 73 m ib q 51", "a / es ta / república / que / asi s ti e se"), ("z / az / et / V= / 28 s / 54 18 / zin m", "a / la / de / Venecia / co n / su s / galera s")],
          ("z / az / et / V=", "a / la / de / Venecia")),
 "1650-laura": ("llano", [("el 53 4 / 207 el / ne re r da 2 / 144 / na s", "es to s / señor es / de se a ba n / mucho / da r"), ("34 4 53 / at / 207 / 140", "gu s to / al / señor / marqués")],
          ("at / 207 / 140", "al / señor / marqués")),
 "1650-longone": ("llano", [("q+ / at / so 60 / 223 92 4 / 75 / 30 90 8 / at / 122", "a / la / po ca / infante ri a / que / t ra e / la / armada"), ("er / up / ud q+ 25 im 62 zo / om / ep / 4 / xo 60 or", "de / su / gu a r ni ci on / no / se / a / to ca do")],
                  ("er / up / ud q+ 25 im 62 zo", "de / su / gu a r ni ci on")),
 "1650-caracena": ("llano", [("fo / 53 / 3 se x / 60 / 56 o", "yo / no / c re o / que / se a"), ("56 u 32 ni x / pe / 180", "se r bi ci o / de / su_Majestad")],
                  ("ga / p pa / pe / cu o 51 ri 22", "la / i da / de / ju a ne ti n")),
 "1652": ("llano", [("ot 29 / 190 29 / 34 22 17 34 16 8 ep 19 / 4 / sa ap 25 / ot 29", "lo s / enemigo s / v o l v i e se n / a / pa sa r / lo s"), ("ob 19 xe 29 / 63 19 / 12 25 4 19 / za xi 62 sa 62 zo", "mo n te s / co n / g r a n / an ti ci pa ci on")],
          ("ob 19 xe 29 / 63 19 / 12 25 4 19 / za xi 62 sa 62 zo", "mo n te s / co n / g r a n / an ti ci pa ci on")),
 "1675-borja": ("llano", [("45 17 100 / 41 / 71 42 3 10", "fa l ta / de / me di o s"), ("83 11 / 41 10 81 11 42 37 14 n / 6 / 70 65", "po r / de s pe r di ci o s / i / ma la")], ("83 11 / 41 10 81 11 42 37 14 n", "po r / de s pe r di ci o s")),
 "1595-champlitte": ("simbolos", [("/// ч ϖ / ε н / θ /// ‡ 4 δ ∕ / 4 ч 4 б / 7 ★ ч 4 б", "r o y / d e / f r a n c e / n o u s / a v o n s")], ("/// ч ϖ / ε н / θ /// ‡ 4 δ ∕", "r o y / d e / f r a n c e")),
 "1674": ("llano", [("36 / 17 12 36 al 9 35 / uy f / eb / ar", "de / a u de na r da / por que / en / la"), ("id eb 7 en / 19 en 57 / f / 43 5", "si en p re / c re hi / que / co n")], ("36 / 17 12 36 al 9 35", "de / a u de na r da")),
 "1675-mendieta": ("llano", [("ir ip eb 78 / 36 / or y / 60 / ip 3 / θ / 66 / 7 in 5 42 em", "li mi en to / de / lo s / 60 / mi l / para / el / p ri n ci pe"), ("36 / 6 an 5 46", "de / o ra n ge")], ("θ / 66 / 7 in 5 42 em / 36 / 6 an 5 46", "para / el / p ri n ci pe / de / o ra n ge")),
 "1676-mendieta": ("llano", [("ar / om 40 / et eb 42 p / 36 / f / 55 5 / id 38 / θ / 66 / od 43 on", "la / po ca / es en ci a / de / que / ha n / si do / para / el / so co ro"), ("36 / l od y / gin or y", "de / e so s / estad o s")][:1],
                   ("θ / 66 / od 43 on", "para / el / so co ro")),
 "1595": ("llano", [("n. 81r / nh / tue 21 / p / pale 21 / 23 / 13: 31 64", "en tre / el / conda do / y / duca do / de / Bor go ña"), ("92 / 91 / 27e / 23 / 11e: 63", "si / se / fia / de / Bear ne")],
                    ("92 / 91 / 27e / 23 / 11e: 63", "si / se / fia / de / Bear ne")),
 "1615": ("llano", [("50 20 / no / fer / 45 xa ra / 80 / li / bo / 26 80 88 34 80 / 57 73 42", "po r / lo / que / to ca va / a / mi / no / h a u ri a / fa l ta"), ("83 71 14 32 34 80 / pu / 82 71 / 83 73 / x", "e n t ra ri a / yo / e n / e l / Piamonte")],
          ("68 48 32 lo 13 / Je / yel", "es pe ra mo s / de / Nápoles")),
 "1595-champagney": ("simbolos", [("♄ / w— → ⊡ / ♓ □ / w ♡ / 4+ ♀ w β / ← ♡+ / .33.", "y / a u n / e n / l a / v i l a / d e / ?"), ("♁ ⊠ o+o ← ♓ / ⇸ ♉ ⊡ ♡+ § / .79. / ♉ ⊡ / ♓ ⇷ ⇸ o+o", "p u e d e / t e n e r / ? / e n / e s t e")],
                     ("♁ △ § / ♁ v— § ⇸ o+o / ← ♉ w / .0.", "p o r / p a r t e / d e l / ?")),
 "1676-monterrey": ("llano", [("60 / 111 / gur λ 1 133", "la / Francia / princip a l mente"), ("em 61 / bez / z / 90 / 48 30 / man 76", "se le / continua / que / por / do s / razon es")],
                    ("60 / 111 / gur λ 1 133", "la / Francia / princip a l mente")),
 "1676-bergeyck": ("llano", [("6 80 10 95 41 / 96 fi / 72 113 76 n", "i pa s sa de / se is / mi llo ne s"), ("2 n 100 / 35 16 80 ta / 83 11 / 45 17 100", "e s ta / ca m pa ña / po r / fa l ta")], ("2 n 100 / 35 16 80 ta / 83 11 / 45 17 100", "e s ta / ca m pa ña / po r / fa l ta")),
 "1679": ("1679", [("44 21 f 73 / 54 / f 54~ / 42~ / 53 / 53 20 8 / 69~ n~ 0 21 54 y", "co n se il / ne / se ra / que / de / de u x / pe r so n ne s"), ("64 / 76 17 y 4 57~", "le / ma i s t re")],
          ("64 / 76 17 y 4 57~", "le / ma i s t re")),
 "1677": ("llano", [("153 96 160 / 68 121 33 / 7 18 76 131 52 / 81 42 115 / 455 / 81 37 / 18 41 77", "lo re na / to me n / qua r te le s / de s ta / parte / de l / r h in"), ("314 / 100 161 142 136 42 / 73 18 / 140 / 74 10 160", "general / ca pe li er s / po r / la / bu e na")],
          ("7 18 76 131 52 / 81 42 115 / 455 / 81 37 / 18 41 77", "qua r te le s / de s ta / parte / de l / r h in")),
 "1681": ("llano", [letras("lusomuno qasar xsulo", "gironimo peres trigo"), letras("ar fualo xsogoqa am nefsuf", "es diego trolope en madrid")], letras("fualo xsogoqa", "diego trolope")),
 "1685": ("1685", [("J t / 15 / o^ a 25 22= f / 11. / 15 m / o z 24= 35 30- f^", "e n / la / i g le si a / de / la s / u r su li na s"), ("y^ m 30= 10= / 24- q / a- t m^ 25- 13.", "e s ta va / mu y / e n g re y_do")][:1], ("J t / 15 / o^ a 25 22= f", "e n / la / i g le si a")),
 "1897": ("llano", [("25 38 33 62 19 44 42 55 / 13 75 96 19", "q u e m a r o n / c a ñ a"), ("13 42 21 / 10 31 55 53 40 12 / 32 15 70 57 36 41 68 87", "c o n / g a n a d o / r e c o g i d o")], ("17 41 / 47 15 / 70 12 55 23 11 54 73 33 / 37 31 81 68 12", "s i / l e / c o n v i e n e / m a n d o")),
 "1818": ("llano", [("805 1235 20 1236 100 92 1238 114 / 25 1239 1236 87 1238 114 / 25 1236", "h a c e r n o s / d u e ñ o s / d e"), ("92 1239 1236 77 1235 / 1238 100 305 1236 1235 92 114", "n u e v a / o r l e a n s")], ("92 1239 1236 77 1235 / 1238 100 305 1236 1235 92 114", "n u e v a / o r l e a n s")),
}
if __name__ == "__main__":
    for i, (fam, filas, ej) in F.items():
        if len(sys.argv) > 2 and i not in sys.argv[2:]: continue
        dibujo(filas, fam, i.replace("-", "_") + ".jpg"); dibujo([ej], fam, i.replace("-", "_") + "_ejemplo.jpg")
