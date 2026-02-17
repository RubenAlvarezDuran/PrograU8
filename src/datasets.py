from __future__ import annotations
from typing import List
import random

def generar_lista_aleatoria(n: int, seed: int = 42) -> List[int]:
    rnd = random.Random(seed)
    return [rnd.randint(0, n * 10) for _ in range(n)]

def generar_lista_invertida(n: int) -> List[int]:
    return list(range(n, 0, -1))

def generar_lista_casi_ordenada(n: int, swaps: int = 10, seed: int = 42) -> List[int]:
    """
    Lista casi ordenada: se crea ordenada y se hacen unos swaps aleatorios.
    """
    arr = list(range(1, n + 1))
    rnd = random.Random(seed)
    swaps = max(1, swaps)
    for _ in range(swaps):
        i = rnd.randrange(n)
        j = rnd.randrange(n)
        arr[i], arr[j] = arr[j], arr[i]
    return arr
