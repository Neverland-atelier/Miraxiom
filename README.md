# 🪞 MIRAXIOM

**Cuando una demostración correcta no demuestra nada**

![estado](https://img.shields.io/badge/estado-en%20desarrollo-orange)
![python](https://img.shields.io/badge/python-3.10%2B-blue)

¿Las especificaciones que escriben los modelos de lenguaje capturan lo que de verdad queríamos?

```mermaid
flowchart LR
    A[50-100 funciones] --> B[El modelo escribe la spec]
    A --> C[Mutantes por taxonomía]
    B --> D{¿Acepta el código correcto?}
    D -->|sí| E{¿Detecta el mutante?}
    C --> E
    E --> F[Resultados por prompt y modelo]
```

## El problema en 10 segundos

"El resultado está ordenado" también se cumple si la función devuelve siempre `[]`.

```bash
python demo.py
```

## Diseño del experimento

| Elemento | Decisión |
|---|---|
| Datos | 50-100 funciones de MBPP o HumanEval |
| Prompts | Directo vs. guiado (precondiciones, postcondiciones, invariantes) |
| Mutaciones | Condiciones de borde, valores por defecto, operadores |
| Métricas | Specs válidas y tasa de mutantes detectados |

## Estado

- [x] Demo del problema
- [ ] Selección del dataset
- [ ] Generador de mutantes
- [ ] Experimentos con modelos
- [ ] Resultados y gráficos

Todavía no hay resultados experimentales.
