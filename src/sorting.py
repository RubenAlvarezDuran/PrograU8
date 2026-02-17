from __future__ import annotations
from typing import List

def bubble_sort(lista: List[int]) -> List[int]:
    """
    Bubble Sort (Burbuja)
    - Complejidad: O(n^2)
    - Devuelve una NUEVA lista ordenada (no modifica la original).
    """
    arr = lista.copy()
    n = len(arr)
    for i in range(n):
        swapped = False
        # Últimos i ya quedan colocados
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:  # optimización: si no hubo cambios, ya está ordenado
            break
    return arr


def quicksort(lista: List[int]) -> List[int]:
    """
    Quicksort recursivo
    - Promedio: O(n log n), peor caso: O(n^2)
    - Devuelve una NUEVA lista ordenada.
    
    Justificación (para tu reporte):
    Elegí versión recursiva por claridad y por reflejar el enfoque divide-y-vencerás.
    En tamaños moderados (hasta 10k) es suficiente y más fácil de documentar.
    """
    if len(lista) <= 1:
        return lista.copy()

    pivot = lista[len(lista) // 2]  # pivote central reduce prob. de peor caso en listas ya ordenadas
    menores = [x for x in lista if x < pivot]
    iguales = [x for x in lista if x == pivot]
    mayores = [x for x in lista if x > pivot]
    return quicksort(menores) + iguales + quicksort(mayores)
