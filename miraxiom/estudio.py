"""Prueba de estrés: muchas más entradas, intervalos de confianza y comparación pareada."""
import ast
import json
import math
import pathlib
import random

from evaluar import ejecutar, entradas_de
from mutantes import generar

ESTRATEGIAS = ("directo", "guiado", "propiedades")


MINIMO = [0]  # menor entero generado; se analiza con 0 y con 1


def variar(v, rng):
    """Cambia un valor sin cambiar su tipo."""
    if isinstance(v, bool):
        return rng.random() < 0.5
    if isinstance(v, int):
        return max(MINIMO[0], rng.choice([v + 1, abs(v - 1), v * 2, rng.randint(0, 30)]))
    if isinstance(v, str):
        return "".join(rng.sample(v, len(v))) if rng.random() < 0.5 else v + v[: rng.randint(0, 3)]
    if isinstance(v, (list, tuple)) and v:
        nuevo = [variar(x, rng) if rng.random() < 0.4 else x for x in v]
        rng.shuffle(nuevo)
        return type(v)(nuevo)
    return v


def muchas_entradas(base, cantidad=150):
    rng = random.Random(42)
    todas = list(base)
    for _ in range(cantidad * 3):
        try:
            args = ast.literal_eval(rng.choice(base))
        except (ValueError, SyntaxError):
            continue
        if args:
            i = rng.randrange(len(args))
            args[i] = variar(args[i], rng)
            todas.append(repr(args))
    return list(dict.fromkeys(todas))[:cantidad]


def wilson(k, n, z=1.96):
    if not n:
        return "sin datos"
    p, d = k / n, 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return f"{k}/{n} = {100 * p:.0f}% (IC 95%: {100 * (c - m):.0f} a {100 * (c + m):.0f})"


def mcnemar(a, b):
    """p exacto, bilateral, para dos resultados pareados."""
    x = sum(a[t] and not b[t] for t in a)
    y = sum(b[t] and not a[t] for t in a)
    n = x + y
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(min(x, y) + 1)) / 2 ** n) if n else 1.0


def analizar():
    leer = lambda r: json.loads(pathlib.Path(r).read_text(encoding="utf-8"))
    specs = leer("results/specs.json")
    antes = {(f["tarea"], f["estrategia"]): f["valida"] for f in leer("results/evaluacion.json")}
    filas = []
    for item in leer("data/funciones.json"):
        tarea = str(item["task_id"])
        nombre = next(n.name for n in ast.parse(item["code"]).body if isinstance(n, ast.FunctionDef))
        pre = "\n".join(item.get("test_imports") or [])
        base = entradas_de(item, nombre)
        entradas, correctas, extra = [], [], muchas_entradas(base)
        # Por tandas: una entrada lenta no arruina toda la función
        for i in range(0, len(extra), 15):
            tanda = extra[i:i + 15]
            for e, s in zip(tanda, ejecutar(pre, item["code"], nombre, tanda) or []):
                if s is not None:
                    entradas.append(e)
                    correctas.append(s)
        if not entradas:
            continue
        for clave, spec in specs.items():
            t, estrategia, _ = clave.split("|")
            if t != tarea or not antes.get((t, estrategia)):
                continue
            v = ejecutar(pre, spec, nombre, entradas, correctas)
            fallo = next((e for e, ok in zip(entradas, v or []) if not ok), None)
            filas.append(dict(tarea=t, estrategia=estrategia, resiste=bool(v) and all(v),
                              contraejemplo=fallo, entradas=len(entradas)))
        print(".", end="", flush=True)

    lineas = ["# Prueba de estrés", "",
              "Reglas que antes eran válidas, evaluadas con entradas nuevas generadas automáticamente.", "",
              "| Estrategia | Siguen aceptando el código correcto | Válidas sobre el total, tras el estrés |", "|---|---|---|"]
    finales = {}
    total = len({f["task_id"] for f in leer("data/funciones.json")})
    for e in ESTRATEGIAS:
        propias = [f for f in filas if f["estrategia"] == e]
        finales[e] = {str(f["task_id"]): False for f in leer("data/funciones.json")}
        finales[e].update({f["tarea"]: f["resiste"] for f in propias})
        k = sum(f["resiste"] for f in propias)
        lineas.append(f"| {e} | {wilson(k, len(propias))} | {wilson(k, total)} |")
    lineas += ["", "## Comparación pareada (McNemar exacto, sin corregir por comparaciones múltiples)", ""]
    for a, b in (("directo", "guiado"), ("directo", "propiedades"), ("guiado", "propiedades")):
        lineas.append(f"- {a} contra {b}: p = {mcnemar(finales[a], finales[b]):.3f}")
    lineas += ["", "## Contraejemplos para revisar a mano", "",
               "Un rechazo puede ser un error de la regla o una entrada que el enunciado no permite.", ""]
    lineas += [f"- Tarea {f['tarea']} ({f['estrategia']}): `{(f['contraejemplo'] or 'tiempo agotado')[:120]}`"
               for f in filas if not f["resiste"]]
    return lineas[4:]


def main():
    informe = ["# Prueba de estrés", "", "Reglas antes válidas, probadas con entradas nuevas. Se repite el análisis "
               "porque un 0 puede estar fuera de lo que el enunciado permite."]
    for minimo in (0, 1):
        MINIMO[0] = minimo
        informe += ["", f"# Enteros generados desde {minimo}", ""] + analizar()
    pathlib.Path("results/INFORME.md").write_text("\n".join(informe) + "\n", encoding="utf-8")
    print("\nListo: results/INFORME.md")


if __name__ == "__main__":
    main()
