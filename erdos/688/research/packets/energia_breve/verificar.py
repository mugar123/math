"""Pruebas exactas del patrón, la proyección y la retirada de esquinas."""
from fractions import Fraction as Q
from itertools import product
from math import factorial, isqrt
import sys


def require(condition, *why):
    if not condition:
        print("VIOLATION:", *why)
        raise SystemExit(10)


def prime(t):
    return t >= 2 and all(t % a for a in range(2, isqrt(t)+1))


def thresholds():
    lo_e = sum(Q(1, factorial(a)) for a in range(9))
    require(1/lo_e < Q(3679, 10000), "corte")
    require(1-2*Q(36795, 100000) > Q(264, 1000), "potencia")
    require(Q(130, 866) > Q(148, 1000), "masa inferior")
    # log 2 >= 2/3 y (1/6)^2 < (1/(4 sqrt(2)))^2.
    require(Q(1, 6)**2 < Q(1, 32), "barrera")


def rudin(k):
    u = v = [1]
    for _ in range(k):
        u, v = u + v, u + [-a for a in v]
    direct = [(-1)**bin(i & (i >> 1)).count("1") for i in range(1 << k)]
    require(u == direct, "signos de las esquinas", k)
    return u, v


def parseval():
    # Identidad formal con exponentes de Laurent, sin muestrear el toro.
    total = 0
    for k in range(1, 8):
        u, v = rudin(k)
        indices = list(product((0, 1), repeat=k))
        result = {}
        for j, a in enumerate(indices):
            for l, b in enumerate(indices):
                t = tuple(x-y for x, y in zip(a, b))
                result[t] = result.get(t, 0) + u[j]*u[l] + v[j]*v[l]
        require(result.pop((0,)*k) == 2**(k+1), "paralelogramo", k)
        require(not any(result.values()), "retardos", k)
        total += len(result)+1
    return total


def patterns(broken):
    # Dos cubos prescritos, con seis primos y dos compuestos cada uno.
    h = (6, 24, 96)
    u, _ = rudin(3)
    all_patterns = []
    min_relation = min(abs(sum(a*b for a, b in zip(h, l)))
                       for l in product(range(-2, 3), repeat=3) if any(l))
    require(min_relation > 0, "relación corta")
    for q in (257, 1001893177):
        den = [q + sum(h[i] for i in range(3) if j >> i & 1)
               for j in range(8)]
        mask = [prime(x) for x in den]
        require(mask == [x == 1 for x in u], "patrón real", den)
        for j in range(8):
            got = u[j] if broken or mask[j] else 0
            require(2*got == u[j]+1, "proyección de (20)",
                    "q", q, "esquina", j, "den", den[j],
                    "doble", 2*got, "objetivo", u[j]+1)
        all_patterns.append(sum(mask))
    # Una escala concreta con error < 1/1000 en cada multiplicador.
    n = 2048*q*q
    N = 200*q*q
    require(2*N < n and max(den)**2 < N, "escalas")
    for t in den:
        diff = 1/Q(t) - (1/Q(q) - Q(t-q, q*q))
        require(diff == Q((t-q)**2, q*q*t), "Taylor", t)
        # 2 pi < 7 y |1 - cos a| <= a²/2. Todos los otros
        # centros están a distancias por orden >= j/(4 max(den)^2).
        require(diff*max(den)**2 < Q(1, 2), "separación", t)
        near = (7*N*diff)**2/2
        tail = Q(8*max(den)**4, N*N)
        require(near+tail < Q(1, 1000), "Fejér", t, near, tail)
    return all_patterns, min_relation, n, N


def removal():
    trials = leaves = 0
    k = 3
    for distinguished in range(1 << k):
        cube = list(product((0, 1), repeat=k))
        special = cube[distinguished]
        others = [x for x in cube if x != special]
        for mask in range(1 << len(others)):
            forms = [(special, "difference")] + [
                (x, "prime") for j, x in enumerate(others) if mask >> j & 1]
            for i in range(k):
                updated = []
                for a, role in forms:
                    if a[i] != special[i]:
                        require(role != "difference", "pérdida de esquina")
                        updated.append((a, "sieve"))
                    else:
                        b = a[:i]+(2,)+a[i+1:]
                        updated.extend(((a, role), (b, role)))
                forms = updated
                require(len(forms) == len({a for a, _ in forms}),
                        "colisión en Cauchy", i)
            dif = sum(role == "difference" for _, role in forms)
            require(dif == 1 << k and all(r != "prime" for _, r in forms),
                    "factores finales")
            require(sum((-1)**bin(m).count("1") for m in range(1 << dif)) == 0,
                    "cancelación de las unidades")
            trials += 1
            leaves = max(len(forms), leaves)
    return trials, leaves


def grid(broken):
    # Se incluyen todos los índices en el radio, aunque supere un paso.
    primes = [p for p in range(17, 61) if prime(p)]
    weight = sum(1/Q(p) for p in primes)
    n = 19231
    scale = 3*max(primes)**2
    covered = {}
    initial = {}
    for p in primes:
        for a in range(1, p):
            floor = (a*n)//p
            left = -((p*n-scale*a*n)//(scale*p))
            right = (scale*a*n+p*n)//(scale*p)
            for j in range(left, right+1):
                require(0 <= j < n and j not in covered, "centros en colisión")
                covered[j] = p
                if j in (floor, floor+1):
                    initial[j] = p
    # Verificación independiente por el numerador más próximo en cada primo.
    nearest = {}
    for j in range(n):
        for p in primes:
            a = (2*j*p+n)//(2*n)
            if 1 <= a < p and scale*abs(j*p-a*n) <= p*n:
                require(j not in nearest, "doble retirada")
                nearest[j] = p
    require(covered == nearest, "barrido inverso")
    good = 0
    misses = []
    original = 0
    for j in range(0, n, 3):
        def choose(excluded):
            kept = []
            mass = Q(0)
            for p in primes:
                if p == excluded.get(j):
                    continue
                kept.append(p)
                mass += 1/Q(p)
                if mass >= weight/2:
                    break
            return kept, mass
        old, _ = choose(initial)
        if nearest.get(j) in old:
            misses.append((j, nearest[j]))
        kept, mass = choose(initial if broken else covered)
        require(nearest.get(j) not in kept and 0 <= mass-weight/2 <= 1/Q(min(primes)),
                "selección tras la señal", j, "prohibido", nearest.get(j),
                "elegidos", kept)
        good += int(j in nearest)
        original += int(j in initial)
    require((len(initial), original, len(misses), misses[0]) ==
            (776, 261, 42, (1011, 19)), "contraste con la malla original")
    require((len(covered), good) == (1438, 479), "cobertura completa")
    return len(covered), good, len(misses)


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    thresholds()
    a = patterns(False)
    print("CONTROL_OK cubos", *a, "Laurent", parseval(),
          "retirada", *removal(), "malla", *grid(bool(sys.argv[1:])))


if __name__ == "__main__":
    main()
