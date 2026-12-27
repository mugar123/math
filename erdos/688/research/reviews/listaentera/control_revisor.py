"""Control independiente del revisor para B-136, seccion 3.2 (reglas de ventana).

Enumera todas las cifras equilibradas para B impar y k pequenos. Agrupa segun
las cuatro reglas del informe (cifra grande, norma mayor, norma igual, norma
menor) y comprueba que ninguna diferencia cruzada dentro de un grupo coincide
con un color a_c + M f(v_i). Aritmetica entera exacta, sin assert.

El control negativo (--self-test) funde todos los grupos diadicos de norma
superior en uno solo y exige que aparezca una colision.
"""
import sys
from itertools import product


def f(v, B):
    return sum(c * B**j for j, c in enumerate(v))


def grupo(v, B, s, fundir=False):
    big = [j for j, c in enumerate(v) if abs(c) > B // 8]
    if big:
        j = big[0]
        return ("D", j, v[j] > 0, 30 * abs(v[j]) // B)
    nv = sum(c * c for c in v)
    if nv > s:
        return ("U",) if fundir else ("U", (nv - s).bit_length())
    if nv == s:
        return ("E",)
    return ("L", f(v, B) % 2)


def ensayo(B, k, fundir):
    rango = range(-(B - 1) // 2, (B - 1) // 2 + 1)
    chico = [c for c in rango if abs(c) <= B // 20]
    bases = [v for v in product(chico, repeat=k)]
    choques = 0
    for s in sorted({sum(c * c for c in v) for v in bases}):
        colores = {f(v, B) for v in bases if sum(c * c for c in v) == s}
        celdas = {}
        for v in product(rango, repeat=k):
            if f(v, B) in colores:
                continue                      # q en S, no lleva pareja auxiliar
            celdas.setdefault(grupo(v, B, s, fundir), []).append(v)
        for et, ms in celdas.items():
            regla2 = et[0] == "L"
            for v in ms:
                for w in ms:
                    if regla2:
                        t = f(v, B) + f(w, B)
                        if t % 2:
                            print("VIOLATION: paridad", et, v, w)
                            raise SystemExit(10)
                        d = t // 2
                    else:
                        d = f(tuple(2 * a - b for a, b in zip(v, w)), B)
                    if d in colores:
                        choques += 1
                        if not fundir:
                            print("VIOLATION: diferencia cruzada en S",
                                  B, k, s, et, v, w, d)
                            raise SystemExit(10)
    return choques


def main():
    negativo = sys.argv[1:] == ["--self-test"]
    if sys.argv[1:] and not negativo:
        raise SystemExit(2)
    for B, k in ((21, 2), (41, 2), (11, 3), (15, 3)):
        ch = ensayo(B, k, fundir=negativo)
        print(f"B={B} k={k} choques={ch}")
        if negativo and ch == 0:
            print("VIOLATION: el control negativo no detecta nada", B, k)
            raise SystemExit(10)
    print("CONTROL_REVISOR_OK" if not negativo else "NEGATIVO_DETECTADO")


main()
