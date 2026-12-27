"""Ejemplo finito de la barrera. Solo requiere la biblioteca estándar de Python."""
from math import isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def first_prime(n):
    while not prime(n):
        n += 1
    return n


def prime_counts(n):
    """pi(v) para v=floor(n/i) y todos los v <= sqrt(n), por criba de Eratóstenes."""
    r = isqrt(n)
    vlist = [n // i for i in range(1, r + 1)] + list(range(n // r - 1, 0, -1))
    cnt = {v: v - 1 for v in vlist}
    for d in range(2, r + 1):
        if cnt[d] == cnt[d - 1]:
            continue
        for v in vlist:
            if v < d * d:
                break
            cnt[v] -= cnt[v // d] - cnt[d - 1]
    return cnt


L = 10**9
p = 1
while p**16 <= L**9:
    p += 1
p = first_prime(p)
B, W = 10, 30
J = (L + p * B * W - 1) // (p * B * W)
R = B * W * J
m = first_prime(R)
counts = prime_counts(L)
pi_p = sum(prime(x) for x in range(2, p + 1))
s = counts[L] - pi_p
# Doble cuenta de los pares (i,q) con p < q primo e i*q <= L.
F = sum(counts[L // i] - pi_p for i in range(1, L // p + 1))
assert p**16 > L**9 and prime(p) and W < p
assert R <= m and prime(m) and s <= m * m
assert J * m <= L // (B * W)
assert 10**6 * R * m < 221000 * F - L
print(f"{L=} {p=} {B=} {W=} {J=} {R=} {m=} {s=} {F=}")
print(f"Unión relajada <= {R*m}, objetivo de LocalUnion >= {(221000*F-L+999999)//1000000}.")

# OneEighth. Las franjas pueden incluir más primos en la última banda.
# Los cortes son divisores de L y se usa el valor exacto de pi en ambos extremos.
L = 2**28
P = 2**21
assert P**4 == L**3 and L < 2**100  # L^(99/100)>L/2
B, W = 3, 30
assert W < P
counts = prime_counts(L)
Q = P
Ustar = 0
while Q < L:
    J = (L + Q * B * W - 1) // (Q * B * W)
    R = B * W * J
    size = counts[min(4 * Q, L)] - counts[Q]
    m = first_prime(max(R, isqrt(size) + 1))
    assert prime(m) and m * m >= size and R <= m
    Ustar += R * m
    print(f"{Q=} {size=} {J=} {R=} {m=}")
    Q *= 4
assert Ustar % (B * W) == 0
assert Ustar // (B * W) <= L // (B * W)
assert 8 * Ustar < L
# Sumamos k_q(k_q-1) para k_q=floor(L/q). Para k>=2 el corte superior X no afecta.
T = sum(2 * (k - 1) * (counts[L // k] - counts[P]) for k in range(2, L // P + 1))
umin = (1 + isqrt(1 + 4*T)) // 2
if umin * (umin - 1) < T:
    umin += 1
assert (umin - 1) * (umin - 2) < T <= umin * (umin - 1)
print(f"{L=} {P=} {B=} {W=} {T=}")
print(f"Unión relajada entre {umin} y {Ustar}, objetivo de OneEighth >= {L//8}.")
