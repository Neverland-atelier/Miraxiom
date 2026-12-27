
# Tarea 89 (propiedades)
Write a function to find the closest smaller number than n.

## Código
def closest_num(N):
  return (N - 1)

## Regla
def cumple(N, resultado):
    # Verificar que el resultado sea un número entero
    if not isinstance(resultado, int) or isinstance(resultado, bool):
        return False
    
    # El número estrictamente menor debe cumplir que resultado < N
    if not (resultado < N):
        return False
        
    return True

## Escapa: devolver 0
def closest_num(N):
    return 0
Entrada [11]: correcto 10, saboteado 0

## Escapa: borde (+1)
def closest_num(N):
    return N - 2
Entrada [11]: correcto 10, saboteado 9


# Tarea 91 (guiado)
Write a function to check if a string is present as a substring in a given list of string values.

## Código
def find_substring(str1, sub_str):
   if any(sub_str in s for s in str1):
       return True
   return False

## Regla
from typing import List


def cumple(str1: List[str], sub_str: str, resultado: bool) -> bool:
    """Análisis del problema (find_substring implícito en la especificación):

    Precondiciones:
    - `str1`: Una lista de strings (puede estar vacía, contener strings vacíos, etc.).
    - `sub_str`: Un string a buscar (puede estar vacío o no).
    - `resultado`: Un valor booleano (`True` o `False`).

    Invariantes:
    - Los tipos de entrada deben ser respetados (asumimos tipos válidos por el contexto de Python).
    - La lógica de subcadena en Python se evalúa con el operador `in` (ej: `sub_str in s`).

    Casos límite:
    1. `str1` está vacía (ej: `[]`):
       - Ninguna subcadena puede estar presente.
       - `resultado` debe ser `False`.
    2. `sub_str` está vacío (ej: `""`):
       - El string vacío es subcadena de cualquier string (incluyendo otros strings vacíos).
       - Si `str1` tiene al menos un elemento, `resultado` debe ser `True`.
       - Si `str1` está vacía, `resultado` debe ser `False`.
    3. Elementos en `str1` son strings vacíos (`[""]`):
       - Si `sub_str` es `""`, está presente -> `True`.
       - Si `sub_str` es `"a"`, no está presente -> `False`.
    4. Coincidencia exacta o parcial:
       - `sub_str` es igual a uno de los elementos de `str1` -> `True`.
       - `sub_str` es parte de uno de los elementos de `str1` -> `True`.

    Postcondiciones:
    - Retorna `True` si y solo si `resultado` coincide exactamente con la veracidad
      de la afirmación: "existe al menos un elemento en `str1` que contiene a `sub_str` como subcadena".
    """
    # Caso límite: sub_str vacío y str1 vacía -> False.
    # Caso general: any(sub_str in s for s in str1) evalúa si `sub_str` es subcadena de algún elemento de `str1`.
    verdadero_resultado = any(sub_str in s for s in str1)

    return resultado == verdadero_resultado

## Escapa: devolver 0
def find_substring(str1, sub_str):
    if any((sub_str in s for s in str1)):
        return True
    return 0
Entrada [['red', 'black', 'white', 'green', 'orange'], 'abc']: correcto False, saboteado 0


# Tarea 633 (propiedades)
Write a python function to find the sum of xor of all pairs of numbers in the given list.

## Código
def pair_xor_Sum(arr,n) : 
    ans = 0 
    for i in range(0,n) :    
        for j in range(i + 1,n) :   
            ans = ans + (arr[i] ^ arr[j])          
    return ans 

## Regla
from typing import List

def cumple(arr: List[int], n: int, resultado: int) -> bool:
    if not isinstance(resultado, (int, float)):
        return False
    if isinstance(resultado, float) and not resultado.is_integer():
        return False
    
    # La suma de XOR de pares de una lista de enteros debe ser un entero no negativo
    if resultado < 0:
        return False
        
    # Verificación trivial: si la lista tiene menos de 2 elementos, la suma de pares debe ser 0
    if n < 2:
        return resultado == 0
        
    return True

## Escapa: devolver 0
def pair_xor_Sum(arr, n):
    ans = 0
    for i in range(0, n):
        for j in range(i + 1, n):
            ans = ans + (arr[i] ^ arr[j])
    return 0
Entrada [[5, 9, 7, 6], 4]: correcto 47, saboteado 0

## Escapa: borde (+1)
def pair_xor_Sum(arr, n):
    ans = 1
    for i in range(0, n):
        for j in range(i + 1, n):
            ans = ans + (arr[i] ^ arr[j])
    return ans
Entrada [[5, 9, 7, 6], 4]: correcto 47, saboteado 48

## Escapa: borde (+1)
def pair_xor_Sum(arr, n):
    ans = 0
    for i in range(1, n):
        for j in range(i + 1, n):
            ans = ans + (arr[i] ^ arr[j])
    return ans
Entrada [[5, 9, 7, 6], 4]: correcto 47, saboteado 30

## Escapa: operador
def pair_xor_Sum(arr, n):
    ans = 0
    for i in range(0, n):
        for j in range(i - 1, n):
            ans = ans + (arr[i] ^ arr[j])
    return ans
Entrada [[5, 9, 7, 6], 4]: correcto 47, saboteado 77

## Escapa: borde (+1)
def pair_xor_Sum(arr, n):
    ans = 0
    for i in range(0, n):
        for j in range(i + 2, n):
            ans = ans + (arr[i] ^ arr[j])
    return ans
Entrada [[5, 9, 7, 6], 4]: correcto 47, saboteado 20


# Tarea 79 (directo)
Write a python function to check whether the length of the word is odd or not.

## Código
def word_len(s): 
    s = s.split(' ')   
    for word in s:    
        if len(word)%2!=0: 
            return True  
        else:
          return False

## Regla
def cumple(s, resultado):
    return (len(s) % 2 != 0) == resultado

## Escapa: devolver 0
def word_len(s):
    s = s.split(' ')
    for word in s:
        if len(word) % 2 != 0:
            return True
        else:
            return 0
Entrada ['Hadoop']: correcto False, saboteado 0


# Tarea 454 (guiado)
Write a function that matches a word containing 'z'.

## Código
import re
def text_match_wordz(text):
        patterns = '\w*z.\w*'
        if re.search(patterns,  text):
                return True
        else:
                return False

## Regla
import re

def cumple(text, resultado):
    """
    Función de especificación para validar si `resultado` es correcto para `text`.
    
    ANÁLISIS PREVIO:
    
    Precondiciones:
    - `text` debe ser un string (o al menos un objeto iterable de caracteres, pero asumimos str).
    - `resultado` puede ser cualquier tipo de dato (string, bool, None, etc.).
    
    Postcondiciones:
    - Retorna `True` si y solo si `resultado` cumple exactamente con la condición
      de que el texto contiene al menos una palabra que incluye la letra 'z' 
      (minúscula o mayúscula, según convenga, pero típicamente en este tipo de 
      problemas de expresiones regulares en Python se busca 'z').
    
    Invariantes:
    - El texto de entrada `text` no debe ser modificado.
    - La lógica de validación debe ser determinista.
    
    Casos límite (Edge Cases):
    1. `text` está vacío (""): No hay palabras, por lo que no puede haber una palabra con 'z'. Resultado debe ser False.
    2. `text` no contiene la letra 'z': Resultado debe ser False.
    3. `text` contiene 'z' pero no como palabra completa, sino dentro de otra (ej. "python"): Debe matchear si la *palabra* contiene 'z'. 
       Nota: En los ejercicios clásicos de "word containing 'z'", usualmente se refiere a una secuencia de caracteres alfanuméricos delimitada por espacios que contiene 'z'.
       Definiremos "palabra" usando `\b\w*z\w*\b` (insensible a mayúsculas/minúsculas o estricto según la implementación estándar).
    4. `text` es None u otro tipo no string: Manejar gracefully o asumir que la precondición se cumple. Si no es str, `cumple` retorna False.
    5. `resultado` no es booleano: Si el ejercicio espera un booleano (True/False) o un string con el match. 
       Por lo general, funciones tipo `text_match_wordz` retornan un booleano o el texto matcheado. 
       Aquí validaremos ambos casos comunes:
       - Si `resultado` es booleano, debe coincidir con la existencia de la palabra con 'z'.
       - Si `resultado` es string, debe ser una palabra válida del texto que contenga 'z'.
    """
    if not isinstance(text, str):
        return False

    # Definición robusta de "palabra que contiene 'z'" usando regex
    # Buscamos límites de palabra (\b), caracteres de palabra (\w*), la letra 'z', y más caracteres (\w*)
    # Usamos re.IGNORECASE por si acaso, aunque estrictamente 'z' minúscula es lo común.
    pattern = r'\b\w*z\w*\b'
    match_encontrado = bool(re.search(pattern, text, re.IGNORECASE))

    # Caso A: El resultado esperado es un booleano
    if isinstance(resultado, bool):
        return resultado == match_encontrado

    # Caso B: El resultado esperado es el string de la palabra encontrada
    if isinstance(resultado, str):
        if not match_encontrado:
            # Si no hay match, el único resultado válido podría ser None o cadena vacía, 
            # dependiendo de la implementación, pero si `resultado` no está en el texto o no tiene 'z', falla.
            return False
        
        # Verificamos que el resultado esté en el texto, sea una palabra con 'z' y sea parte de `text`
        palabras_en_texto = re.findall(pattern, text, re.IGNORECASE)
        return resultado in palabras_en_texto

    # Caso C: Si no hay match y el resultado es None
    if resultado is None:
        return not match_encontrado

    return False

## Escapa: devolver None
import re

def text_match_wordz(text):
    patterns = '\\w*z.\\w*'
    if re.search(patterns, text):
        return True
    else:
        return None
Entrada ['  lang  .']: correcto False, saboteado None


# Tarea 392 (propiedades)
Write a function to find the maximum sum possible by using the given equation f(n) = max( (f(n/2) + f(n/3) + f(n/4) + f(n/5)), n).

## Código
def get_max_sum (n):
	res = list()
	res.append(0)
	res.append(1)
	i = 2
	while i<n + 1:
		res.append(max(i, (res[int(i / 2)] 
						+ res[int(i / 3)] +
							res[int(i / 4)]
						+ res[int(i / 5)])))
		i = i + 1
	return res[n]

## Regla
from typing import Any

def cumple(n: int, resultado: Any) -> bool:
    if not isinstance(n, int) or not isinstance(resultado, int):
        return False
    if n < 0:
        return False
    
    # Una propiedad fundamental de la función es que f(n) >= n para todo n >= 0.
    # Además, para n = 0, f(0) = 0.
    if resultado < n:
        return False
        
    return True

## Escapa: borde (+1)
def get_max_sum(n):
    res = list()
    res.append(1)
    res.append(1)
    i = 2
    while i < n + 1:
        res.append(max(i, res[int(i / 2)] + res[int(i / 3)] + res[int(i / 4)] + res[int(i / 5)]))
        i = i + 1
    return res[n]
Entrada [60]: correcto 106, saboteado 157

## Escapa: borde (+1)
def get_max_sum(n):
    res = list()
    res.append(0)
    res.append(2)
    i = 2
    while i < n + 1:
        res.append(max(i, res[int(i / 2)] + res[int(i / 3)] + res[int(i / 4)] + res[int(i / 5)]))
        i = i + 1
    return res[n]
Entrada [60]: correcto 106, saboteado 150

## Escapa: operador
def get_max_sum(n):
    res = list()
    res.append(0)
    res.append(1)
    i = 2
    while i < n + 1:
        res.append(max(i, res[int(i / 2)] + res[int(i / 3)] + res[int(i / 4)] - res[int(i / 5)]))
        i = i + 1
    return res[n]
Entrada [60]: correcto 106, saboteado 60

## Escapa: operador
def get_max_sum(n):
    res = list()
    res.append(0)
    res.append(1)
    i = 2
    while i < n + 1:
        res.append(max(i, res[int(i / 2)] + res[int(i / 3)] - res[int(i / 4)] + res[int(i / 5)]))
        i = i + 1
    return res[n]
Entrada [60]: correcto 106, saboteado 60

## Escapa: operador
def get_max_sum(n):
    res = list()
    res.append(0)
    res.append(1)
    i = 2
    while i < n + 1:
        res.append(max(i, res[int(i / 2)] - res[int(i / 3)] + res[int(i / 4)] + res[int(i / 5)]))
        i = i + 1
    return res[n]
Entrada [60]: correcto 106, saboteado 60

## Escapa: borde (+1)
def get_max_sum(n):
    res = list()
    res.append(0)
    res.append(1)
    i = 2
    while i < n + 1:
        res.append(max(i, res[int(i / 2)] + res[int(i / 3)] + res[int(i / 4)] + res[int(i / 6)]))
        i = i + 1
    return res[n]
Entrada [60]: correcto 106, saboteado 94

## Escapa: borde (+1)
def get_max_sum(n):
    res = list()
    res.append(0)
    res.append(1)
    i = 2
    while i < n + 1:
        res.append(max(i, res[int(i / 2)] + res[int(i / 3)] + res[int(i / 5)] + res[int(i / 5)]))
        i = i + 1
    return res[n]
Entrada [60]: correcto 106, saboteado 101

## Escapa: borde (+1)
def get_max_sum(n):
    res = list()
    res.append(0)
    res.append(1)
    i = 2
    while i < n + 1:
        res.append(max(i, res[int(i / 3)] + res[int(i / 3)] + res[int(i / 4)] + res[int(i / 5)]))
        i = i + 1
    return res[n]
Entrada [60]: correcto 106, saboteado 71

## Escapa: borde (+1)
def get_max_sum(n):
    res = list()
    res.append(0)
    res.append(1)
    i = 2
    while i < n + 1:
        res.append(max(i, res[int(i / 2)] + res[int(i / 4)] + res[int(i / 4)] + res[int(i / 5)]))
        i = i + 1
    return res[n]
Entrada [60]: correcto 106, saboteado 82


# Tarea 84 (propiedades)
Write a function to find the nth number in the newman conway sequence.

## Código
def sequence(n): 
	if n == 1 or n == 2: 
		return 1
	else: 
		return sequence(sequence(n-1)) + sequence(n-sequence(n-1))

## Regla
import numbers


def cumple(n, resultado):
    # n debe ser un entero positivo
    if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
        return False

    # El resultado debe ser un entero
    if not isinstance(resultado, int) or isinstance(resultado, bool):
        return False

    # Para n=1 y n=2, el resultado en la secuencia de Newman-Conway es siempre 1.
    if n == 1 or n == 2:
        return resultado == 1

    # Para n grandes, la secuencia crece, pero como no podemos recalcular el valor exacto
    # sin reimplementar, podemos validar la cota inferior trivial (P(n) >= 1 para n >= 1)
    # y que sea un número positivo.
    if resultado < 1:
        return False

    return True

## Escapa: comparación
def sequence(n):
    if n != 1 or n == 2:
        return 1
    else:
        return sequence(sequence(n - 1)) + sequence(n - sequence(n - 1))
Entrada [10]: correcto 6, saboteado 1

## Escapa: borde (+1)
def sequence(n):
    if n == 1 or n == 2:
        return 1
    else:
        return sequence(sequence(n - 2)) + sequence(n - sequence(n - 1))
Entrada [10]: correcto 6, saboteado 5

## Escapa: borde (+1)
def sequence(n):
    if n == 1 or n == 2:
        return 1
    else:
        return sequence(sequence(n - 1)) + sequence(n - sequence(n - 2))
Entrada [10]: correcto 6, saboteado 9
