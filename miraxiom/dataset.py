"""Descarga MBPP (versión saneada) y elige 50 funciones de forma reproducible."""
import ast
import json
import pathlib
import random
import subprocess
import sys
import urllib.request

from mutantes import generar

URL = "https://raw.githubusercontent.com/google-research/google-research/master/mbpp/sanitized-mbpp.json"
SALIDA = pathlib.Path("data/funciones.json")


def pasa_sus_tests(programa):
    try:
        return subprocess.run([sys.executable, "-c", programa], capture_output=True, timeout=5).returncode == 0
    except subprocess.TimeoutExpired:
        return False


def es_apta(item):
    arbol = ast.parse(item["code"])
    funciones = [n for n in arbol.body if isinstance(n, ast.FunctionDef)]
    # Una sola función, sin clases, y con suficientes sabotajes posibles
    return (len(funciones) == 1
            and not any(isinstance(n, ast.ClassDef) for n in arbol.body)
            and len(list(generar(item["code"]))) >= 4)


def main():
    with urllib.request.urlopen(URL, timeout=30) as respuesta:
        datos = json.load(respuesta)
    random.Random(42).shuffle(datos)
    elegidas = []
    for item in datos:
        programa = "\n".join(item.get("test_imports", []) + [item["code"]] + item["test_list"])
        if es_apta(item) and pasa_sus_tests(programa):
            elegidas.append({k: item.get(k) for k in ("task_id", "prompt", "code", "test_imports", "test_list")})
        if len(elegidas) == 50:
            break
    SALIDA.parent.mkdir(exist_ok=True)
    SALIDA.write_text(json.dumps(elegidas, indent=2), encoding="utf-8")
    total = sum(len(list(generar(f["code"]))) for f in elegidas)
    print(f"MBPP: {len(datos)} problemas | elegidas: {len(elegidas)} | mutantes posibles: {total}")


if __name__ == "__main__":
    main()
