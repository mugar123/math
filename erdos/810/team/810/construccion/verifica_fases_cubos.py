"""Prueba aritmética de las identidades de recurrencia_polinomica.md."""
from random import Random

SEED = 8102808
rng = Random(SEED)


def dist(v, w, modulus):
    return min((v - w) % modulus, (w - v) % modulus)


def check(d, modulus):
    terms = [([rng.randrange(4) for _ in range(k)], rng.randrange(modulus))
             for k in range(d + 1) for _ in range(3)]
    def phase(x):
        total = 0
        for indices, coeff in terms:
            for j in indices:
                coeff *= x[j]
            total += coeff
        return total % modulus

    corner = [rng.randrange(modulus) for _ in range(4)]
    steps = [[rng.randrange(modulus) for _ in range(4)]
             for _ in range(d + 1)]
    values = []
    for mask in range(1 << (d + 1)):
        point = corner.copy()
        for i, step in enumerate(steps):
            if (mask >> i) & 1:
                point = [(v + h) % modulus for v, h in zip(point, step)]
        values.append(phase(point))
    assert sum((-1) ** mask.bit_count() * v
               for mask, v in enumerate(values)) % modulus == 0
    for vals in (values, values[::-1]):
        err = max(dist(v, vals[-1], modulus) for v in vals[1:])
        assert dist(vals[0], vals[-1], modulus) <= (len(vals) - 1) * err


print("semilla", SEED)
for d in range(1, 6):
    for modulus in [2, 3, 5, 6, 8, 11, 24, 97]:
        for _ in range(70):
            check(d, modulus)
    print(f"grado={d}   casos=560   dos_esquinas=ok")
