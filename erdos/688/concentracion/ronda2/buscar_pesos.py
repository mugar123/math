"""Exploración opcional. Las pruebas exactas están en los demás programas.

Requiere numpy y scipy. Busca una desigualdad de catorce o trece colores
que solo use el tercer primo en la banda L. Esta búsqueda guía la selección
de pesos pequeños para certificado_centros.py y catorce.py.
"""

import os
for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[variable] = "1"

from itertools import combinations_with_replacement
from math import comb, log
from warnings import catch_warnings, filterwarnings

import numpy as np
from scipy.integrate import quad
from scipy.optimize import linprog, OptimizeWarning


def restricciones(colores: int, lam: float) -> np.ndarray:
    filas = []
    for seq in combinations_with_replacement(range(9), colores):
        _, a, b, c, i, l, m, u, v = (seq.count(t) for t in range(9))
        j = a + 2 * i + l + u
        k = b + 2 * m + l + v
        r = c + u + v
        filas.append((
            comb(j, 2), j * (k + r), i, l, m,
            (lam - j + 2) * i,
            (lam - j + 1) * l,
            (lam - j) * m,
            (lam - j + 1) * u,
            (lam - j) * v,
            max(j + k + r - 1, 0)
        ))
    return np.array(filas)


def buscar(colores: int, x: float = 0.422) -> None:
    lam, mu = log(x / 0.36), log(0.5 / x)
    pares = [lam**2 / 2, lam * mu, mu**2 / 2]
    mixtos = quad(lambda t: log((1 - t) / x) / t, 0.36, x)[0]
    objetivo = np.array([pares[0], mixtos] + [t / colores for t in pares] + [0.0] * 5)
    matriz = restricciones(colores, lam)
    # El objetivo usa Jensen. Se comprueba la positividad de la forma al final.
    # Se agregan las restricciones que más se incumplen en cada iteración.
    indices = np.arange(0, len(matriz), max(1, len(matriz) // 200))
    for _ in range(100):
        filas = matriz[indices]
        with catch_warnings():
            filterwarnings("ignore", category=OptimizeWarning, message="Unrecognized options detected.*")
            opt = linprog(
                -objetivo,
                filas[:, :-1], filas[:, -1],
                bounds=[(-5, 5)] + [(0, 5)] * 9,
                method="highs", options={"threads": 1}
            )
        if not opt.success:
            raise RuntimeError(opt.message)
        error = matriz[:, :-1] @ opt.x - matriz[:, -1]
        if error.max() <= 1e-7:
            break
        top = np.argpartition(-error, 20)[:20]
        indices = np.r_[indices, top[error[top] > 1e-7]]
    else:
        raise RuntimeError("La generación de restricciones no ha convergido.")
    a, b, d = opt.x[2:5]
    print(f"{colores} colores, corte {x}, valor exploratorio {-opt.fun:.9f}")
    print("Pesos", np.round(opt.x, 6))
    print("Determinante", round(a * d - b * b, 7))


if __name__ == "__main__":
    buscar(13)
    buscar(14)
