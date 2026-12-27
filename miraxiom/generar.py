"""Pide a Gemini una regla por función y estrategia. Si se corta, al reejecutar continúa."""
import ast
import json
import os
import pathlib
import sys
import time
import urllib.error
import urllib.request

MODELO = os.environ.get("MODELO", "gemini-3.5-flash-lite")
SALIDA = pathlib.Path("results/specs.json")

BASE = """Problema: {prompt}
Firma de la función: {firma}

Escribí en Python una función `cumple({parametros}, resultado)` que devuelva True solo si
`resultado` es una respuesta correcta para esas entradas.
No llames a `{nombre}`. Poné los import necesarios. Respondé solo con código Python."""

PROMPTS = {
    "directo": BASE,
    "propiedades": BASE + "\nPROHIBIDO recalcular la respuesta o reimplementar el algoritmo. "
                   "Verificá solo propiedades que una respuesta correcta debe cumplir "
                   "(tipo, rango, longitud, orden, relación con las entradas).",
    "guiado": "Antes de escribir, analizá precondiciones, postcondiciones e invariantes, "
              "incluidos los casos límite. Reflejá ese análisis como comentarios.\n\n" + BASE,
}


def datos_de(item):
    funcion = next(n for n in ast.parse(item["code"]).body if isinstance(n, ast.FunctionDef))
    parametros = ast.unparse(funcion.args)
    return {"prompt": item["prompt"], "nombre": funcion.name, "parametros": parametros,
            "firma": f"{funcion.name}({parametros})"}


def limpiar(texto):
    if "```" in texto:
        texto = texto.split("```")[1].removeprefix("python")
    return texto.strip()


def preguntar(prompt):
    pedido = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODELO}:generateContent",
        data=json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
    for intento in range(4):
        try:
            with urllib.request.urlopen(pedido, timeout=90) as r:
                partes = json.load(r)["candidates"][0]["content"]["parts"]
            return limpiar("".join(p.get("text", "") for p in partes))
        except urllib.error.HTTPError as error:
            if error.code not in (429, 500, 503) or intento == 3:
                sys.exit(f"Error {error.code}: {error.read().decode()[:400]}\nLo generado quedó guardado.")
            print(f"  Error {error.code}, espero 60 s...")
            time.sleep(60)


def main():
    if "GEMINI_API_KEY" not in os.environ:
        sys.exit("Falta el secreto GEMINI_API_KEY (reiniciá el Codespace después de crearlo).")
    funciones = json.loads(pathlib.Path("data/funciones.json").read_text(encoding="utf-8"))
    if "--prueba" in sys.argv:
        funciones = funciones[:1]
    SALIDA.parent.mkdir(exist_ok=True)
    hechas = json.loads(SALIDA.read_text(encoding="utf-8")) if SALIDA.exists() else {}
    for item in funciones:
        for estrategia, plantilla in PROMPTS.items():
            clave = f"{item['task_id']}|{estrategia}|{MODELO}"
            if clave in hechas:
                continue
            hechas[clave] = preguntar(plantilla.format(**datos_de(item)))
            SALIDA.write_text(json.dumps(hechas, indent=2, ensure_ascii=False), encoding="utf-8")
            print(f"[{len(hechas)}] {clave}")
            time.sleep(5)
    print(f"Listo: {len(hechas)} reglas en {SALIDA}")


if __name__ == "__main__":
    main()
