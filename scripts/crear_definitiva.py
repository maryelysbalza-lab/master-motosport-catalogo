"""Copia la versión de prueba (/prueba/) a la raíz como versión definitiva.
Uso:  python3 scripts/crear_definitiva.py
Cambios que aplica: ES_PRUEBA=false (sin aviso amarillo y sin promociones pendientes)
y quita la etiqueta noindex. Los archivos de la raíz no dependen de /prueba/."""
import re, shutil, pathlib
raiz = pathlib.Path(__file__).resolve().parent.parent
src = raiz / "prueba"
html = (src / "index.html").read_text(encoding="utf-8")
def cambia(a, b):
    global html
    assert html.count(a) == 1, f"No encontré exactamente una vez: {a[:60]}"
    html = html.replace(a, b)
cambia("const ES_PRUEBA=true;", "const ES_PRUEBA=false;")
cambia('<meta name="robots" content="noindex, nofollow">\n', "")
html, n = re.subn(r'<div style="[^"]*" id="pv">[^<]*</div>\n', "", html)
assert n == 1, "No encontré el aviso de prueba"
(raiz / "index.html").write_text(html, encoding="utf-8")
for f in ["logo.jpg", "cursor-moto.png"]:
    shutil.copy2(src / f, raiz / f)
shutil.copytree(src / "img", raiz / "img", dirs_exist_ok=True)
print("Versión definitiva creada en", raiz / "index.html")
