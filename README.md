<div align="center">

<img src="docs/banner.svg" alt="MIRAXIOM" width="100%">

![estado](https://img.shields.io/badge/estado-en%20desarrollo-ff7ac6?style=for-the-badge)
![python](https://img.shields.io/badge/python-3.10+-5ee7ff?style=for-the-badge&logo=python&logoColor=white)
![tema](https://img.shields.io/badge/IA%20%2B%20verificación-b78cff?style=for-the-badge)

### ¿Las especificaciones escritas por IA capturan lo que de verdad queríamos?

</div>

---

## 01 · El espejismo

La regla dice: **"el resultado debe estar ordenado"**. Este código la cumple:

```python
def ordenar(lista):
    return []   # ¡ordenado... y completamente inútil!
```

> [!WARNING]
> Pasar la verificación no significa hacer lo correcto.

| Sabotaje en la demo | Regla débil | Regla completa |
|---|:---:|:---:|
| Devolver `[]` | `NO DETECTADO` | `DETECTADO` |
| Perder un elemento | `NO DETECTADO` | `DETECTADO` |
| Borrar duplicados | `NO DETECTADO` | `DETECTADO` |
| Invertir el orden | `DETECTADO` | `DETECTADO` |

```bash
python demo.py
```

## 02 · El experimento

```mermaid
flowchart TD
    A([50 funciones]) --> B[La IA escribe la regla]
    A --> C[Generador de sabotajes]
    B --> D{¿Acepta el código correcto?}
    D -->|No| X[Regla inválida]
    D -->|Sí| E{¿Detecta el sabotaje?}
    C --> E
    E -->|Sí| F[Detectado]
    E -->|No| G[Espejismo]
    classDef ia fill:#2b1459,stroke:#b78cff,color:#fff
    classDef bien fill:#063b32,stroke:#3ee6a8,color:#fff
    classDef mal fill:#4a0f2e,stroke:#ff7ac6,color:#fff
    class A,B,C,D,E ia
    class F bien
    class X,G mal
```

Comparamos tres formas de pedir la regla: **directa**, **guiada** (precondiciones, postcondiciones e invariantes) y **propiedades** (sin recalcular la respuesta).

## 03 · Resultados preliminares

![Resultados](results/grafico.png)

| Estrategia | Reglas válidas (de 50) | Sabotajes detectados* | Comparan con `==` |
|---|:---:|:---:|:---:|
| Directa | 66% | 100% | 37 |
| Guiada | 78% | 100% | 36 |
| Propiedades | 68% | 98% | 31 |

<sub>*Sobre 265 mutantes de las 32 funciones donde las tres reglas son válidas.</sub>

**Un espejismo real (tarea 89):** la regla solo exige `resultado < N`, sin pedir que sea el número más cercano.

**Revisión de los espejismos:** de 7 casos, 4 son reglas que piden demasiado poco (todas de «propiedades») y 3 solo confunden `0` o `None` con `False`. Detalle en [revision.md](results/revision.md).

**Límites:** las reglas se evalúan con pruebas por ejemplos, no con demostraciones formales; un solo modelo, pocas entradas por función, posible contaminación de MBPP y reglas que recalculan la solución pese a la instrucción.

## 04 · Hoja de ruta

- [x] Demo del problema
- [x] Selección del dataset
- [x] Generador de sabotajes
- [x] Experimentos con un modelo
- [x] Resultados preliminares y gráficos
- [ ] Verificación simbólica con CrossHair
- [ ] Comparar con otro modelo

<sub>La demo es un ejemplo ilustrativo. Los resultados son preliminares.</sub>

**Datos:** subconjunto de [MBPP](https://github.com/google-research/google-research/tree/master/mbpp) (Google Research, CC BY 4.0).

**Página interactiva:** https://neverland-atelier.github.io/Miraxiom/
