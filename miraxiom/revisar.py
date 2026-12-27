"""Genera results/revision.md: cada espejismo con su código, regla y sabotajes que escapan."""
import ast
import json
import pathlib

from evaluar import ejecutar, entradas_de
from mutantes import generar

leer = lambda r: json.loads(pathlib.Path(r).read_text(encoding="utf-8"))
funciones = {str(f["task_id"]): f for f in leer("data/funciones.json")}
specs = leer("results/specs.json")
informe = []
for fila in leer("results/evaluacion.json"):
    if not (fila["valida"] and fila["detectados"] < fila["mutantes"]):
        continue
    item = funciones[fila["tarea"]]
    spec = specs[f'{fila["tarea"]}|{fila["estrategia"]}|{fila["modelo"]}']
    nombre = next(n.name for n in ast.parse(item["code"]).body if isinstance(n, ast.FunctionDef))
    pre = "\n".join(item.get("test_imports") or [])
    pares = [(e, s) for e, s in zip(entradas_de(item, nombre), ejecutar(pre, item["code"], nombre, entradas_de(item, nombre))) if s is not None]
    entradas, correctas = map(list, zip(*pares))
    informe.append(f'\n# Tarea {fila["tarea"]} ({fila["estrategia"]})\n{item["prompt"]}\n\n## Código\n{item["code"]}\n\n## Regla\n{spec}\n')
    for categoria, mutante in generar(item["code"]):
        salidas = ejecutar(pre, mutante, nombre, entradas)
        if not salidas or not any(s is not None and s != c for s, c in zip(salidas, correctas)):
            continue
        veredicto = ejecutar(pre, spec, nombre, entradas, salidas)
        if veredicto and not any(v is False and s is not None for v, s in zip(veredicto, salidas)):
            e, c, s = next(t for t in zip(entradas, correctas, salidas) if t[2] is not None and t[2] != t[1])
            informe.append(f"## Escapa: {categoria}\n{mutante}\nEntrada {e}: correcto {c}, saboteado {s}\n")

pathlib.Path("results/revision.md").write_text("\n".join(informe), encoding="utf-8")
print(sum(t.startswith("## Escapa") for t in informe), "sabotajes escapados en results/revision.md")
