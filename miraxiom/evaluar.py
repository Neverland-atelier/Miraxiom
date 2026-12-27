"""Enfrenta cada regla contra el código correcto y contra sus sabotajes."""
import ast
import itertools
import json
import os
import pathlib
import subprocess
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from mutantes import generar

# Corre en un proceso aparte: guarda la salida (o None si falla) de una función por cada entrada
EJECUTOR = """
import sys, json, ast, copy, contextlib, io
d = json.load(sys.stdin)
entorno = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(d["preambulo"], entorno)
    exec(d["codigo"], entorno)
    salidas = []
    for i, texto in enumerate(d["entradas"]):
        try:
            args = eval(texto, entorno)
            if d["resultados"] is None:
                salidas.append(repr(entorno[d["nombre"]](*args)))
            elif d["resultados"][i] is None:
                salidas.append(None)
            else:
                salidas.append(bool(entorno["cumple"](*args, eval(d["resultados"][i], entorno))))
        except Exception:
            salidas.append(None if d["resultados"] is None else False)
print(json.dumps(salidas))
"""


def ejecutar(preambulo, codigo, nombre, entradas, resultados=None):
    entorno = {k: v for k, v in os.environ.items() if k != "GEMINI_API_KEY"}
    datos = dict(preambulo=preambulo, codigo=codigo, nombre=nombre, entradas=entradas, resultados=resultados)
    try:
        r = subprocess.run([sys.executable, "-c", EJECUTOR], input=json.dumps(datos),
                           capture_output=True, text=True, timeout=10, env=entorno)
        return json.loads(r.stdout) if r.returncode == 0 else None
    except subprocess.TimeoutExpired:
        return None


def entradas_de(item, nombre):
    """Argumentos de los tests de MBPP, más combinaciones entre ellos."""
    llamadas = []
    for test in item["test_list"]:
        for n in ast.walk(ast.parse(test)):
            if isinstance(n, ast.Call) and getattr(n.func, "id", None) == nombre:
                llamadas.append([ast.unparse(a) for a in n.args])
    combinadas = itertools.product(*[list(dict.fromkeys(col)) for col in zip(*llamadas)])
    todas = llamadas + [list(c) for c in itertools.islice(combinadas, 40)]
    return list(dict.fromkeys("[" + ", ".join(a) + "]" for a in todas))


def main():
    funciones = json.loads(pathlib.Path("data/funciones.json").read_text(encoding="utf-8"))
    specs = json.loads(pathlib.Path("results/specs.json").read_text(encoding="utf-8"))
    filas = []
    for item in funciones:
        nombre = next(n.name for n in ast.parse(item["code"]).body if isinstance(n, ast.FunctionDef))
        pre = "\n".join(item.get("test_imports") or [])
        entradas = entradas_de(item, nombre)
        correctas = ejecutar(pre, item["code"], nombre, entradas) or []
        validas = [(e, s) for e, s in zip(entradas, correctas) if s is not None]
        if not validas:
            continue
        entradas, correctas = map(list, zip(*validas))
        utiles = []
        for categoria, mutante in generar(item["code"]):
            salidas = ejecutar(pre, mutante, nombre, entradas)
            # Útil: devuelve algo distinto sin romperse
            if salidas and any(s is not None and s != c for s, c in zip(salidas, correctas)):
                utiles.append((categoria, salidas))
        for clave, spec in specs.items():
            tarea, estrategia, modelo = clave.split("|")
            if tarea != str(item["task_id"]):
                continue
            veredicto = ejecutar(pre, spec, nombre, entradas, correctas)
            valida = bool(veredicto) and all(veredicto)
            detectados = 0
            if valida:
                for _, salidas in utiles:
                    v = ejecutar(pre, spec, nombre, entradas, salidas)
                    detectados += v is not None and False in [x for x, s in zip(v, salidas) if s is not None]
            filas.append(dict(tarea=tarea, estrategia=estrategia, modelo=modelo, valida=valida,
                              detectados=detectados, mutantes=len(utiles)))
        print(".", end="", flush=True)

    pathlib.Path("results/evaluacion.json").write_text(json.dumps(filas, indent=2), encoding="utf-8")
    # Comparación justa: solo funciones donde las dos reglas son válidas
    ambas = {f["tarea"] for f in filas if f["estrategia"] == "directo" and f["valida"]} & \
            {f["tarea"] for f in filas if f["estrategia"] == "guiado" and f["valida"]} & \
            {f["tarea"] for f in filas if f["estrategia"] == "propiedades" and f["valida"]}
    resumen = {}
    print()
    for e in ("directo", "guiado", "propiedades"):
        propias = [f for f in filas if f["estrategia"] == e]
        comunes = [f for f in propias if f["tarea"] in ambas]
        validez = 100 * sum(f["valida"] for f in propias) / max(len(propias), 1)
        total = sum(f["mutantes"] for f in comunes)
        deteccion = 100 * sum(f["detectados"] for f in comunes) / max(total, 1)
        resumen[e] = (validez, deteccion)
        print(f"{e}: válidas {validez:.0f}% de {len(propias)} | detecta {deteccion:.0f}% "
              f"de {total} mutantes ({len(ambas)} funciones comunes)")
    fig, ejes = plt.subplots(1, 2, figsize=(10, 4))
    for i, titulo in enumerate(("Reglas que aceptan el código correcto", "Sabotajes detectados")):
        barras = ejes[i].bar(list(resumen), [v[i] for v in resumen.values()], color=["#5b6ee1", "#b05cc6", "#2a9d8f"])
        ejes[i].bar_label(barras, fmt="%.0f%%")
        ejes[i].set_title(titulo)
        ejes[i].set_ylim(0, 110)
    fig.tight_layout()
    fig.savefig("results/grafico.png", dpi=160)


if __name__ == "__main__":
    main()
