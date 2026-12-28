#!/usr/bin/env python3
"""Control finito de la interpolación de A y del mayorante triangular."""

from argparse import ArgumentParser
from cmath import exp
from math import ceil, log, pi, prod


PRIMES = (2, 3, 5)
HIGH = (13, 17, 19)
BETA = 0.5
TOL = 1e-10


def wave(theta):
    return exp(2j * pi * theta)


def mean(values):
    return sum(values) / len(values)


def verify(ok, msg):
    if not ok:
        print("VIOLATION:", msg)
        raise SystemExit(10)


def test(x):
    return (0.25 + 0.12j
            + sum(wave(-x / p + p / 9) / p for p in PRIMES))


def fejer(n, q, z):
    length = 2 * ceil(n / q)
    actual = sum(abs(test(x)) ** 2 for x in range(z, n + 1, q))
    major = sum((1 - abs(k) / length) *
                abs(abs(0.25 + 0.12j)
                    + sum(wave(-k * q / p) / p for p in PRIMES)) ** 2
                for k in range(1 - length, length))
    verify(actual <= 2 * major + TOL, "fallo en el mayorante de Fejér")


def check(n, shift, t, damaged):
    residues = {q: 1 + (shift * q + 5 * shift + q // 2) % q for q in HIGH}
    for q, z in residues.items():
        fejer(n, q, z)

    interval = range(1, n + 1)
    torus = range(prod(PRIMES))
    degree = {x: sum((x - z) % q == 0 for q, z in residues.items())
              for x in interval}
    occupied = {x: int(degree[x] > 0) for x in interval}
    mu = mean(list(occupied.values()))
    profile = {(p, z): p * sum(occupied[x] for x in interval if x % p == z) / n - mu
               for p in PRIMES for z in range(p)}
    phases = {(p, z): exp(1j * t * log(1 - BETA * y))
              for (p, z), y in profile.items()}
    avg = {p: mean([phases[p, z] for z in range(p)]) for p in PRIMES}

    def factor(x, s, omit=None):
        return test(x) * prod(avg[p] + s * (phases[p, x % p] - avg[p])
                              for p in PRIMES if p != omit)

    def defect(s):
        return (mean([factor(x, s) for x in interval])
                - mean([factor(x, s) for x in torus]))

    def centered(grid, p, s):
        values = {x: factor(x, s, p) for x in grid}
        m = mean(list(values.values()))
        return [p * sum(values[x] for x in grid if x % p == z) / len(grid) - m
                for z in range(p)]

    local = {}
    for p in PRIMES:
        integrals = [0j] * p
        for s, weight in ((0, 1), (0.5, 4), (1, 1)):
            at_x = centered(interval, p, s)
            at_t = centered(torus, p, s)
            for z in range(p):
                integrals[z] += weight * (at_x[z] - at_t[z]) / 6
        block = []
        for z, value in enumerate(integrals):
            y = profile[p, z]
            phi = ((phases[p, z] - 1) / y if abs(y) > TOL else -1j * t * BETA)
            block.append(phi * value)
        for z in range(p):
            local[p, z] = block[z] - mean(block)

    signal = {x: sum(local[p, x % p] for p in PRIMES) for x in interval}
    ed = mean([degree[x] * signal[x] for x in interval])
    eg = mean([(degree[x] - occupied[x]) * signal[x] for x in interval])
    error = defect(1) - defect(0) - ed + eg
    if damaged:
        error += 0.125
    verify(abs(error) <= TOL, "fallo en la identidad integrada")


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    count = 0
    for n in (106, 119, 137):
        for shift in range(7):
            for t in (0.0, -0.75, 0.5, 1.0):
                check(n, shift, t, args.self_test)
                count += 1
    print(f"CONTROL_OK integrales={count} triangulos={count * len(HIGH)}")


if __name__ == "__main__":
    main()
