"""Generador de sabotajes: cada mutante tiene UN solo cambio en el código."""
import ast
import copy
import random

COMPARADORES = {ast.Lt: ast.LtE, ast.LtE: ast.Lt, ast.Gt: ast.GtE,
                ast.GtE: ast.Gt, ast.Eq: ast.NotEq, ast.NotEq: ast.Eq}
OPERADORES = {ast.Add: ast.Sub, ast.Sub: ast.Add, ast.Mult: ast.Add}


def cambios(nodo):
    """Devuelve (categoría, función que modifica el nodo)."""
    if isinstance(nodo, ast.Compare):
        for i, op in enumerate(nodo.ops):
            if type(op) in COMPARADORES:
                yield "comparación", lambda n, i=i: n.ops.__setitem__(i, COMPARADORES[type(n.ops[i])]())
    if isinstance(nodo, (ast.BinOp, ast.AugAssign)) and type(nodo.op) in OPERADORES:
        yield "operador", lambda n: setattr(n, "op", OPERADORES[type(n.op)]())
    if isinstance(nodo, ast.Constant) and type(nodo.value) is int:
        yield "borde (+1)", lambda n: setattr(n, "value", n.value + 1)
    if isinstance(nodo, ast.If):
        yield "borrar condición", lambda n: setattr(n, "test", ast.Constant(False))
    if isinstance(nodo, ast.Return) and nodo.value is not None:
        for texto in ("[]", "0", "None"):
            yield f"devolver {texto}", lambda n, t=texto: setattr(n, "value", ast.parse(t, mode="eval").body)


def generar(codigo):
    arbol = ast.parse(codigo)
    for posicion, nodo in enumerate(ast.walk(arbol)):
        for categoria, aplicar in cambios(nodo):
            copia = copy.deepcopy(arbol)
            aplicar(list(ast.walk(copia))[posicion])
            yield categoria, ast.unparse(copia)


def comportamiento(codigo, nombre, entradas):
    entorno = {}
    exec(codigo, entorno)
    salidas = []
    for x in entradas:
        try:
            salidas.append(repr(entorno[nombre](copy.deepcopy(x))))
        except Exception as error:
            salidas.append(type(error).__name__)
    return salidas


def mutantes_utiles(codigo, nombre, entradas):
    """Descarta los que se comportan igual que el original en estas entradas."""
    original = comportamiento(codigo, nombre, entradas)
    return [(c, m) for c, m in generar(codigo)
            if comportamiento(m, nombre, entradas) != original]


if __name__ == "__main__":
    EJEMPLO = """
def positivos(xs):
    resultado = []
    for x in xs:
        if x > 0:
            resultado = resultado + [x]
    return resultado
"""
    rng = random.Random(42)
    entradas = [[rng.randint(-3, 3) for _ in range(rng.randint(0, 6))] for _ in range(200)]
    utiles = mutantes_utiles(EJEMPLO, "positivos", entradas)
    print(f"{len(list(generar(EJEMPLO)))} mutantes generados, {len(utiles)} útiles\n")
    for categoria, mutante in utiles:
        print(f"--- {categoria} ---\n{mutante}\n")
