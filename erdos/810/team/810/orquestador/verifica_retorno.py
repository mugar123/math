"""Verificación con aritmética racional de retornos y pesos. Sin dependencias."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product


def test(n, blocks, metric):
    points = range(n)
    pairs = tuple(product(points, repeat=2))

    def letter(x, y):
        return (x*y + y*y + 1) % n

    def pi(z, u, t):
        return (t - (u+z)**2 - 1 + z*u) % n

    def label(z, x, u):
        return pi(z, u, letter(x, (u+z) % n))

    def distance(a, b):
        return min((a-b) % n, (b-a) % n)

    def kernel(a, b):
        if metric:
            return Q(1, 2 ** distance(a, b))
        return Q(int(a == b))

    classes = [tuple(x for x in points if x % blocks == j) for j in range(blocks)]
    I = {x: classes[x % blocks] for x in points}
    size = {x: Q(len(I[x]), n) for x in points}

    def num(x, u, y):
        return kernel(letter(x, y), letter(u, y))

    p = {(x, y): sum(num(x, u, y) for u in I[x]) / len(I[x]) for x, y in pairs}
    # Asignar a cada marca el tipo de la diagonal y su denominador exacto.
    code = {(x, z): (label(z, x, x), p[x, (x+z) % n]) for x, z in pairs}
    hist = Counter((x % blocks, code[x, z]) for x, z in pairs)
    freq = {(x, z): Q(hist[x % blocks, code[x, z]], n * len(I[x])) for x, z in pairs}
    density = {(u, y): sum(num(x, u, y) / p[x, y] for x in I[u]) / len(I[u])
               for u, y in pairs}
    assert sum(density.values()) == n*n
    if not metric:
        assert set(density.values()) == {Q(1)}

    # Al sustituir el indicador del tipo de u por su frecuencia,
    # la masa entrante se calcula exactamente, ya que cada marca existe.
    incoming = Counter()
    total = predicted = error = Q(0)
    for z, x in pairs:
        y = (x + z) % n
        for u in I[x]:
            v = (u+z) % n
            assert label(z, x, u) == label(z, u, x)
            incoming[u, y] += num(x, u, y) / (size[x] * p[x, y] * n)
            if code[x, z] != code[u, z]:
                continue
            assert num(x, u, y) == num(u, x, v)
            base = 1 / (size[x] * freq[x, z])
            w = base * num(x, u, y) / p[x, y]
            assert w == num(u, x, v) / (size[u] * freq[u, z] * p[u, v])
            total += w
            predicted += base
            error += base * (num(x, u, y)-p[x, y])/p[x, y]
    assert incoming == Counter(density)
    assert total == predicted + error
    assert predicted >= n**3
    print("order", n, "blocks", blocks, "kernel", "metric" if metric else "equality",
          "types", len(set(code.values())), "mean_prediction", predicted/n**3,
          "mean_weight", total/n**3, "max_incoming", max(density.values()))


if __name__ == "__main__":
    for N in [5, 6, 8, 9]:
        for B in [1, 2]:
            for metric_kernel in [False, True]:
                test(N, B, metric_kernel)
