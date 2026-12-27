"""Demo: una especificación débil acepta código roto."""
import random
from collections import Counter

def correcta(xs): return sorted(xs)

MUTANTES = {
    "valor por defecto": lambda xs: [],
    "pierde un elemento": lambda xs: sorted(xs)[:-1],
    "borra duplicados": lambda xs: sorted(set(xs)),
    "operador invertido": lambda xs: sorted(xs, reverse=True),
}

def ordenado(xs, r): return all(a <= b for a, b in zip(r, r[1:]))
def completa(xs, r): return ordenado(xs, r) and Counter(xs) == Counter(r)

def pasa(spec, f, casos):
    return all(spec(xs, f(list(xs))) for xs in casos)

rng = random.Random(42)
casos = [[rng.randint(-5, 5) for _ in range(rng.randint(0, 8))] for _ in range(500)]

for nombre, spec in [("débil", ordenado), ("completa", completa)]:
    assert pasa(spec, correcta, casos), "la spec rechaza el código correcto"
    vivos = [m for m, f in MUTANTES.items() if pasa(spec, f, casos)]
    print(f"Spec {nombre}: detecta {len(MUTANTES) - len(vivos)}/{len(MUTANTES)} sabotajes. Sobreviven: {vivos}")
