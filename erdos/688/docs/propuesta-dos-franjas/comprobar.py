"""Comprobaciones del diseño. No evalúa la hipótesis aritmética (P)."""
from fractions import Fraction as F
import sys


def require(ok, message):
    if not ok:
        raise SystemExit("ERROR " + message)


def exp_bounds(x):
    # Serie hasta grado 20, con cola geométrica desde grado 21 para 0 ≤ x ≤ 2.
    require(0 <= x <= 2, "argumento")
    t = s = F(1)
    for k in range(1, 21):
        t *= x / k
        s += t
    return s, s + t * x / 21 / (1 - x / 22)


def main():
    require(sys.argv[1:] in ([], ["--self-test"]), "opciones")
    lo, hi = exp_bounds(F(2))
    inc = F(691, 1000)
    cost = F(567, 1000)
    require(((hi + 1 / lo) / 2 - 1) / 4 < inc, "cosh")
    require((1 + 1 / hi) / 2 > cost, "hoja")
    price = F(3, 4) if not sys.argv[1:] else F(4, 5)
    ratio = (F(15, 10000) + inc * price) / cost
    require(ratio < F(92, 100), "umbral de visitas")
    require(629 + 110 - 2 * 369 == 1, "margen de criba")
    require((F(1) + 3 * F(369, 1000)) / 2 == F(10535, 10000), "B-253")
    # Densidad límite < 1/368 por log(1+t) < t.
    require(F(1, 368) < F(3, 1000), "masa")
    print("Cociente superior sin el error asintótico", ratio)
    print("Márgenes de la criba y de B-253 confirmados")
    for h in (1, 2, 4, 8, 16, 32, 64):
        w = [1] * h + [-1] * h
        values = []
        for ell in range(2 * h + 1):
            pairs = sum(a * b for a, b in zip(w, w[ell:]))
            expected = 2 * h - 3 * ell if ell <= h else ell - 2 * h
            require(pairs == expected, "signo")
            values.append(pairs)
        require(values[0] + 2 * sum(values[1:]) == 0, "suma")
    print("Identidad del signo en siete tamaños")
    base = F(5, 24) + F(31, 96) + F(63, 256)
    require(base == F(199, 256) > F(3, 4), "grupos")
    atom = F(0)
    for k in (64, 128, 256, 512):
        width = k // 64
        total = F(0)
        for h in (k // 4, k // 2, k):
            z = F(k, 2 * h)
            lower = 1 / exp_bounds(z)[1]
            count = 0
            for j in range(1 - 2 * h, width):
                if (j <= 0 and width <= j + h) or (j + h <= 0 and width <= j + 2 * h):
                    count += 1
            require(count == 2 * (h - width + 1), "inicios")
            total += count * z * z * lower / k
            if k == 64:
                atom += z * lower
        require(total > base, "cota por grupo")
    require(atom > F(94, 100), "sitio aislado")
    print("Cotas inferiores de los ejemplos", base, "y 94/100")
    print("CONTROL_OK sin prueba de (P)")


if __name__ == "__main__":
    main()
