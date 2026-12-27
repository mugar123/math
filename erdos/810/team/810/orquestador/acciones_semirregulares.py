"""Verificación íntegra de las fórmulas de Fourier de acciones_semirregulares.md."""
from random import Random
from recurrencia_cuadratica import linear_table, multiply

def check(Q, rng):
    n = len(Q)
    V = range(n)
    sign = [1-2*(x.bit_count() & 1) for x in V]
    P = [[Q[i ^ y] ^ i for y in V] for i in V]
    D = [{y for y in V if rng.randrange(3)==0} for i in V]
    F = [[int((s ^ i) in D[i]) for s in V] for i in V]
    Fourier = [[sum(sign[u&i]*F[i][s] for i in V) for s in V] for u in V]
    original = sum(len({P[i][s] for s in D[j]} & {P[j][t] for t in D[i]})
                   for i in V for j in V)
    inverseQ = [Q.index(x) for x in V]
    count = 0
    by_e = [0]*n
    weights = [[[0]*n for u in V] for e in V]
    for d in V:
        for s in V:
            t = d ^ inverseQ[d ^ Q[s ^ d]]
            e = t ^ s
            for i in V:
                by_e[e] += F[i][s]*F[i ^ d][t]
            for u in V:
                weights[e][u][s] += sign[u & d]
    assert sum(by_e) == original
    for e in V:
        B = [Q[s ^ e] ^ Q[s] ^ Q[e] for s in V]
        T = [B[s]^s for s in V]
        subtotal = 0
        for u in V:
            frequencies = [v for v in V if all(sign[v & T[x]] == sign[u & B[x]] for x in V)]
            for s in V:
                w = sum(sign[(u ^ v) & Q[e]]*sign[v & s] for v in frequencies)
                assert w == weights[e][u][s]
                subtotal += w*Fourier[u][s]*Fourier[u][s ^ e]
        assert subtotal == n*by_e[e]
    return (sum(map(len,D)),original,max(by_e))

if __name__=="__main__":
    rng=Random(810)
    print("n, prueba, total de celdas, retornos, máximo por desplazamiento")
    for m in (3,5):
        n = 1 << m
        P = n | (4 if m == 5 else 2) | 1
        cube = [multiply(x,multiply(x,x,n,P),n,P) for x in range(n)]
        for trial in range(5):
            if trial:
                a = linear_table(n,rng)
                b = linear_table(n,rng)
                alpha = [b[cube[a[x]]] for x in range(n)]
            else: alpha = cube
            print(n,trial,*check(alpha,rng))
