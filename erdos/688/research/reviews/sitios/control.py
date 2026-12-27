"""B-164. Comprobación independiente de márgenes, diagramas y bloques."""
from fractions import Fraction as F
from functools import cache
from math import ceil, comb, isqrt, lcm
from sys import argv

C = F(9, 25)
BETA = F(5969682832, 10**10)
# r, t, b, z, N, D, gamma, omega. Los cuatro exponentes van por 100000.
TABLA = (
    (4, 7, 45153, 99280, 50000, 10**11, 59987, 81801),
    (3, 8, 43595, 98976, 100000, 4*10**11, 60109, 82429),
    (5, 5, 48517, 99148, 120000, 5*10**11, 60040, 80446),
    (4, 6, 45527, 97942, 65536, 2*10**11, 60526, 81651),
    (4, 7, 45380, 100000, 128, 700000, 59696, 81710),
)
# a, H, menores números de bajos en las igualdades mixtas del prefijo.
PESOS = {
    (4, 7): (F(1, 15), F(1, 3), [5, 6]),
    (3, 8): (F(-1, 10), F(2, 5), [4, 5]),
    (5, 5): (F(3, 14), F(1, 4), [7, 8]),
    (4, 6): (F(2, 15), F(1, 3), [5, 6]),
}


def exigir(condicion, *msg):
    if not condicion:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


@cache
def logaritmo(y):
    """Serie de -log(1-x) con resto positivo."""
    x = 1 - 1/y
    exigir(0 <= x < 1 and isinstance(x, F), "dominio", y)
    s = sum(x**j / j for j in range(1, 85))
    return s, s + x**85 / (85*(1-x))


def integral(b, z):
    """u=c(1+x). Acotar los momentos de x^j/(1+x) por recurrencia."""
    s, S = logaritmo(b/C)
    l, L = logaritmo((z-C)/b)
    y, q = (b-C)/C, C/(z-C)
    exigir(0 < y*q < 1, "serie de la integral")
    ia, ib = s*l, S*L
    ma, mb = s, S
    for j in range(1, 23):
        ma, mb = y**j/j - mb, y**j/j - ma
        ia -= q**j * mb/j
        ib -= q**j * ma/j
    ia -= S * (q*y)**23 / (23*(1-q*y))
    exigir(0 < ia < ib and ib-ia < F(1, 10**15), "precisión de J")
    return ia, ib


def aritmetica(fila, esperado):
    r, t, nb, nz, N, D, ng, no = fila
    a, H, _ = PESOS[r, t]
    b, z, g, o = (F(v, 100000) for v in (nb, nz, ng, no))
    exigir(1 < 3*C and C < b < 2*C and 2*b <= z <= 1, "exponentes")
    dg = 1 - (1-BETA)*z - g
    do = 1 - (1-BETA)*b - o
    exigir(dg > 0 and do > 0, "redondeo de potencias")
    s, S = logaritmo(b/C)
    i, I = integral(b, z)
    w, W = (x - 1 + F(1, 50000) for x in logaritmo(1/C))
    B = max(t*H, (r+t-1)*a)
    lo, hi = sorted((a*s*s/2, a*S*S/2))
    inferior = (lo + H*i - W)/B - S*S/(2*N) - F(N, D)
    superior = (hi + H*I - w)/B - s*s/(2*N) - F(N, D)
    exigir(1 <= esperado < inferior*10**9 < superior*10**9 < esperado+1,
           "margen", r, t, nb)
    print(f"{r}+{t} b={nb}/10^5 B={B} 10^9 delta en ({esperado},{esperado+1})"
          f" 10^15 (dg,do)=({dg*10**15},{do*10**15})")


def prefijos(r, t):
    a, H, iguales = PESOS[r, t]
    m = r+t
    exigir(0 < H and H*(r-1) <= 1, "primeras filas")
    # También se comprueba la cota alternativa B=tH gastando la unidad de w.
    exigir(a <= H and (m-1)*a <= 1 + H*t, "columna baja", r, t)
    mixtos = []
    for d in range(m):
        for u in range(d+1):
            v = d-u
            resto = max(0, d-1) - a*comb(u, 2) - H*u*v
            exigir(resto >= 0, "prefijo", r, t, u, v)
            if resto == 0 and u*v:
                mixtos.append((u, v))
    exigir(mixtos == [(u, m-1-u) for u in iguales], "igualdades", mixtos)


def diagrama(r, t, j, finales, tope, cobrar=True):
    """Maximiza el defecto de (3) aun sin monotonía entre columnas altas."""
    a, H, _ = PESOS[r, t]
    den = lcm(a.denominator, H.denominator)
    bajo, alto = int(a*den), int(H*den)
    # El menor B, tH, basta para esta prueba más exigente.
    B = t*alto
    coste = sum(comb(y-x, 2) for x, y in zip([0]+finales, finales))
    exceso = bajo*comb(j, 2) - B*(coste if cobrar else 0)
    grupos = set()
    retiradas = 0
    for col in range(r+t, tope+1):
        for s in range(r, min(j, col-t)+1):
            corte = next(f for f in finales if f >= s)
            if col-t < corte:
                retiradas += 1
                continue
            g = (*range(s-r+1, s+1), *range(col-t+1, col+1))
            exigir(g[r-1] <= corte < g[r] and g not in grupos,
                   "selección", s, col, corte)
            grupos.add(g)
    exigir(retiradas <= coste, "retirada", j, finales)
    # En la columna l son admisibles los rangos bajos 1..v. Los que
    # generan grupo son r..min(v,f), con f la última frontera <= l-t.
    por_columna = 0
    for d in range(tope+1):
        f = max((x for x in finales if x <= d-t), default=0)
        por_columna += max(0, f-r+1)
        if d <= j:
            exceso -= B*max(0, f-r+1)
        else:
            exceso += max(alto*v - B*max(0, min(f, v)-r+1) for v in range(j+1))
        if d >= j:
            exigir(exceso <= den*max(0, d-1),
                   "con coste" if cobrar else "sin coste de franja",
                   f"{r}+{t}, bajos={j}, grado={d}, cortes={finales},",
                   F(exceso, den), ">", max(0, d-1))
    exigir(por_columna == len(grupos), "dos recuentos")


def diagramas(tope=14):
    total = 0
    for r, t in PESOS:
        prefijos(r, t)
        for j in range(tope+1):
            for mask in range(1 << max(j-1, 0)):
                finales = [i+1 for i in range(j-1) if mask >> i & 1]
                if j:
                    finales.append(j)
                diagrama(r, t, j, finales, tope)
                total += 1
    print(f"{total} particiones, todos los grados hasta {tope}")


def bloques():
    """Prueba finita de las dos particiones, incluidas filas a ambos lados."""
    n = 10000
    exigir(27**25 < n**9 < 28**25 and 63**20 < n**9 < 64**20, "pisos")
    primos = [p for p in range(28, n//28+1)
              if all(p % i for i in range(2, isqrt(p)+1))]
    total = 0
    for L, z in ((6309, 19), (10000, 20)):
        exigir(L**20 <= n**z < (L+1)**20, "producto")
        for modo in (0, 1, 2):
            def marca(p):
                return (1, n, p*p//7 + 37)[modo] % p

            directos, filas = set(), set()
            lados, escalas = set(), set()
            for q in primos:
                ps = [p for p in primos if p < q and p <= 63 and p*q <= L]
                if not ps:
                    continue
                X = min(63, L//q)
                lados.add(q*q > n)
                escalas.add(X == 63)
                fila = list(range(marca(q) or q, n+1, q))
                exigir(28 <= X <= len(fila), "piso de fila", q)
                for p in ps:
                    directos.update((p, q, x) for x in range(marca(p) or p, n+1, p)
                                    if x % q == marca(q))
                for i in range(len(fila)//X):
                    fin = len(fila) if i+1 == len(fila)//X else (i+1)*X
                    exigir(X <= fin-i*X < 2*X, "fusión")
                    pasos = {}
                    for p in ps:
                        posiciones = [j for j in range(i*X, fin) if fila[j] % p == marca(p)]
                        filas.update((p, q, fila[j]) for j in posiciones)
                        for j, k in zip(posiciones, posiciones[1:]):
                            exigir(k-j == p, "progresión en fila")
                        for k in posiciones[1:]:
                            d = k-posiciones[0]
                            exigir(pasos.setdefault(d, p) == p, "divisores en índices")
            exigir(lados == escalas == {False, True}, "fronteras de q")
            exigir(directos == filas, "incidencias recuperadas")
            pasos = {}
            for p, q, x in filas:
                for d in range(p*q, (x-1) % L + 1, p*q):
                    exigir((p, q, x-d) in directos, "intersección CRT")
                    exigir(pasos.setdefault(d, (p, q)) == (p, q), "divisores en I")
            total += len(filas)
    print(f"{total} incidencias en los seis controles de bloques")


def proyecciones():
    """Iteración del apéndice. En cada etapa se debilita la cota hacia arriba."""
    e = F(2)
    M = 10**14
    escala = 10**15
    for _ in range(16):
        exigir(1 < e <= 2, "exponente de entrada")
        paso = (3*e**2 + 2*e - 2 + 4*e**2/M)/(e**2 + 3*e - 2)
        e = F(ceil(paso*escala), escala)
        exigir(paso <= e < paso + F(1, escala), "redondeo")
    exigir(1 < e < 1/BETA, "exponente de salida")
    print(f"16 iteraciones, exponente de proyecciones <= {e}")


def main():
    if argv[1:] == ["--self-test"]:
        diagrama(5, 5, 10, [10], 10, cobrar=False)
        raise SystemExit("El caso adverso pasó indebidamente")
    if len(argv) != 1:
        raise SystemExit(2)
    u = 1/BETA
    exigir(F(3, 2) < u < 2 and u**3 - 4*u + 2 > 0, "raíz")
    for fila, esperado in zip(TABLA, (92, 28, 19, 119, 7742), strict=True):
        aritmetica(fila, esperado)
    proyecciones()
    diagramas()
    bloques()
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
