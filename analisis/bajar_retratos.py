"""Vuelve a bajar de Wikimedia Commons, a datos/retratos (fuera de git), los retratos anotados en docs/img/retratos/registro.json
y comprueba su SHA-256. Uso: python3 -I analisis/bajar_retratos.py ."""
import hashlib, json, pathlib, sys, time, urllib.request
raiz = pathlib.Path(sys.argv[1]).resolve(); sal = raiz / "datos/retratos"; sal.mkdir(parents=True, exist_ok=True)
for r in json.loads((raiz / "docs/img/retratos/registro.json").read_text()):
    f = sal / r["fichero"]
    if not f.is_file():
        f.write_bytes(urllib.request.urlopen(urllib.request.Request(r["url_descargada"], headers={"User-Agent": "historical-letters-index/1.0 (generic script)"}), timeout=30).read()); time.sleep(0.7)
    print("ok " if hashlib.sha256(f.read_bytes()).hexdigest() == r["sha256"] else "DISTINTO ", r["fichero"])
