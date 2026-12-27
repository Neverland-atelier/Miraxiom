# Prueba de estrés

Reglas antes válidas, probadas con entradas nuevas. Se repite el análisis porque un 0 puede estar fuera de lo que el enunciado permite.

# Enteros generados desde 0

| Estrategia | Siguen aceptando el código correcto | Válidas sobre el total, tras el estrés |
|---|---|---|
| directo | 23/32 = 72% (IC 95%: 55 a 84) | 23/50 = 46% (IC 95%: 33 a 60) |
| guiado | 31/38 = 82% (IC 95%: 67 a 91) | 31/50 = 62% (IC 95%: 48 a 74) |
| propiedades | 25/33 = 76% (IC 95%: 59 a 87) | 25/50 = 50% (IC 95%: 37 a 63) |

## Comparación pareada (McNemar exacto, sin corregir por comparaciones múltiples)

- directo contra guiado: p = 0.008
- directo contra propiedades: p = 0.688
- guiado contra propiedades: p = 0.070

## Contraejemplos para revisar a mano

Un rechazo puede ser un error de la regla o una entrada que el enunciado no permite.

- Tarea 271 (directo): `[0]`
- Tarea 17 (directo): `[0]`
- Tarea 266 (propiedades): `[0]`
- Tarea 586 (directo): `[[1, 2, 3, 4], 6]`
- Tarea 586 (guiado): `[[1, 2, 3, 4], 6]`
- Tarea 586 (propiedades): `[[1, 2, 3, 4], 6]`
- Tarea 388 (directo): `[0]`
- Tarea 388 (guiado): `[0]`
- Tarea 388 (propiedades): `[0]`
- Tarea 286 (directo): `[[-1, 10, -30, 21], 3, 2]`
- Tarea 286 (guiado): `[[-1, 10, -30, 21], 3, 2]`
- Tarea 286 (propiedades): `[[-1, 10, -30, 21], 3, 2]`
- Tarea 555 (directo): `[0]`
- Tarea 555 (propiedades): `[0]`
- Tarea 733 (directo): `[[2, 5, 5, 5, 6, 6, 8, 9, 9, 9], 10]`
- Tarea 733 (guiado): `[[2, 5, 5, 5, 6, 6, 8, 9, 9, 9], 10]`
- Tarea 733 (propiedades): `[[2, 5, 5, 5, 6, 6, 8, 9, 9, 9], 10]`
- Tarea 453 (directo): `[2]`
- Tarea 453 (guiado): `[2]`
- Tarea 453 (propiedades): `[2]`
- Tarea 279 (directo): `[0]`
- Tarea 279 (guiado): `[0]`
- Tarea 279 (propiedades): `[0]`
- Tarea 454 (guiado): `['h.tnpyoz']`

# Enteros generados desde 1

| Estrategia | Siguen aceptando el código correcto | Válidas sobre el total, tras el estrés |
|---|---|---|
| directo | 27/31 = 87% (IC 95%: 71 a 95) | 27/50 = 54% (IC 95%: 40 a 67) |
| guiado | 32/37 = 86% (IC 95%: 72 a 94) | 32/50 = 64% (IC 95%: 50 a 76) |
| propiedades | 28/32 = 88% (IC 95%: 72 a 95) | 28/50 = 56% (IC 95%: 42 a 69) |

## Comparación pareada (McNemar exacto, sin corregir por comparaciones múltiples)

- directo contra guiado: p = 0.062
- directo contra propiedades: p = 1.000
- guiado contra propiedades: p = 0.219

## Contraejemplos para revisar a mano

Un rechazo puede ser un error de la regla o una entrada que el enunciado no permite.

- Tarea 586 (directo): `[[1, 2, 3, 4], 6]`
- Tarea 586 (guiado): `[[1, 2, 3, 4], 6]`
- Tarea 586 (propiedades): `[[1, 2, 3, 4], 6]`
- Tarea 286 (directo): `[[-1, 10, -30, 21], 3, 2]`
- Tarea 286 (guiado): `[[-1, 10, -30, 21], 3, 2]`
- Tarea 286 (propiedades): `[[-1, 10, -30, 21], 3, 2]`
- Tarea 733 (directo): `[[2, 5, 5, 5, 6, 6, 8, 9, 9, 9], 10]`
- Tarea 733 (guiado): `[[2, 5, 5, 5, 6, 6, 8, 9, 9, 9], 10]`
- Tarea 733 (propiedades): `[[2, 5, 5, 5, 6, 6, 8, 9, 9, 9], 10]`
- Tarea 453 (directo): `[2]`
- Tarea 453 (guiado): `[2]`
- Tarea 453 (propiedades): `[2]`
- Tarea 454 (guiado): `['h.tnpyoz']`
