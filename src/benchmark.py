from __future__ import annotations
import timeit
import statistics
import csv
from dataclasses import dataclass
from typing import Callable, List, Dict, Any

from sorting import bubble_sort, quicksort
from datasets import generar_lista_aleatoria, generar_lista_invertida, generar_lista_casi_ordenada


@dataclass
class Resultado:
    tamano: int
    escenario: str
    algoritmo: str
    repeticiones: int
    promedio_s: float
    std_s: float


def medir_tiempo(func: Callable[[List[int]], List[int]], data: List[int], repeticiones: int) -> Dict[str, float]:
    """
    Mide tiempos usando timeit, asegurando que cada ejecución reciba una copia (por seguridad).
    """
    def wrapper():
        func(data)  # nuestras funciones ya copian internamente, pero dejamos así por claridad

    tiempos = timeit.repeat(wrapper, repeat=repeticiones, number=1)
    return {
        "mean": statistics.mean(tiempos),
        "stdev": statistics.pstdev(tiempos)  # desviación estándar poblacional (simple y estable)
    }


def main():
    tamanos = [100, 1000, 5000, 10000]
    repeticiones = 5

    escenarios = {
        "aleatoria": lambda n: generar_lista_aleatoria(n, seed=42),
        "invertida": lambda n: generar_lista_invertida(n),
        # Si prefieres casi ordenada en vez de invertida, cambia el mapping:
        # "casi_ordenada": lambda n: generar_lista_casi_ordenada(n, swaps=max(1, n//100), seed=42),
    }

    algoritmos = {
        "bubble_sort": bubble_sort,
        "quicksort": quicksort,
    }

    resultados: List[Resultado] = []

    for n in tamanos:
        for nombre_esc, gen in escenarios.items():
            data = gen(n)
            for nombre_alg, func in algoritmos.items():
                metrica = medir_tiempo(func, data, repeticiones)
                resultados.append(
                    Resultado(
                        tamano=n,
                        escenario=nombre_esc,
                        algoritmo=nombre_alg,
                        repeticiones=repeticiones,
                        promedio_s=metrica["mean"],
                        std_s=metrica["stdev"]
                    )
                )
                print(f"[OK] n={n} esc={nombre_esc} alg={nombre_alg} mean={metrica['mean']:.6f}s std={metrica['stdev']:.6f}s")

    # Guardar CSV como evidencia
    out_path = "../resultados/resultados.csv"
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["tamano", "escenario", "algoritmo", "repeticiones", "promedio_s", "std_s"])
        for r in resultados:
            writer.writerow([r.tamano, r.escenario, r.algoritmo, r.repeticiones, r.promedio_s, r.std_s])

    print(f"\nResultados guardados en: {out_path}")


if __name__ == "__main__":
    main()
