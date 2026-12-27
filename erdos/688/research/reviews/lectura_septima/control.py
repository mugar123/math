#!/usr/bin/env python3
"""B-336. Control independiente de la revisión y del apéndice sobre los órdenes."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, permutations, product
from math import isqrt, prod


class Fallo(ValueError):
    pass


def exigir(condicion, causa):
    if not condicion:
        raise Fallo(causa)


class Intervalo:
    """Intervalos racionales cerrados. Las comparaciones separan ambos extremos."""
    def __init__(self, bajo, alto=None):
        self.lo = Q(bajo)
        self.hi = Q(alto) if alto is not None else self.lo
        exigir(self.lo <= self.hi, "intervalo vacío")

    def __neg__(self):
        return Intervalo(-self.hi, -self.lo)

    def __add__(self, otro):
        otro = intervalo(otro)
        return Intervalo(self.lo + otro.lo, self.hi + otro.hi)

    __radd__ = __add__

    def __sub__(self, otro):
        return self + (-otro)

    def __rsub__(self, otro):
        return otro + (-self)

    def __mul__(self, otro):
        otro = intervalo(otro)
        extremos = [a*b for a in (self.lo, self.hi) for b in (otro.lo, otro.hi)]
        return Intervalo(min(extremos), max(extremos))

    __rmul__ = __mul__

    def __truediv__(self, otro):
        otro = intervalo(otro)
        exigir(otro.lo * otro.hi > 0, "divisor")
        return self * Intervalo(1/otro.hi, 1/otro.lo)

    def __rtruediv__(self, otro):
        return intervalo(otro) / self

    def __lt__(self, otro):
        return self.hi < intervalo(otro).lo

    def __gt__(self, otro):
        return self.lo > intervalo(otro).hi

    def __pow__(self, k):
        exigir(isinstance(k, int) and k >= 0, "potencia")
        return prod([self]*k, start=Intervalo(1))


def intervalo(x):
    return x if isinstance(x, Intervalo) else Intervalo(x)


@lru_cache(maxsize=None)
def log_punto(x):
    """Serie de -log(1-y) en punto fijo. Cada división redondea hacia fuera."""
    exigir(x > 0, "logaritmo")
    y = 1 - min(x, 1/x)
    exigir(0 <= y <= Q(2, 3), "cola logarítmica")
    a, b = y.numerator, y.denominator
    escala = 10**32
    u = v = escala
    lo = hi = 0
    for j in range(1, 161):
        u, v = u*a//b, -(-v*a//b)
        lo += u//j
        hi -= -v//j
    hi -= (-v*a)//(161*(b-a))
    magnitud = Intervalo(Q(lo, escala), Q(hi, escala))
    return magnitud if x >= 1 else -magnitud


def log(x):
    x = intervalo(x)
    return Intervalo(log_punto(x.lo).lo, log_punto(x.hi).hi)


def digitos(x, k=12):
    f = intervalo(x)
    n = f.lo * 10**k // 1
    exigir(n == f.hi * 10**k // 1, "dígitos ambiguos")
    return n


c, a0 = Q(9, 25), Q(2, 3)
H, C, Z = log(1/c)-1, log(1/(2*c)), log((1-c)/c)


def B(a, d):
    t = a/(1+a)
    J = log((1+a-d)/((1-d)*(1+a)))/a
    return d*log(t/c) + log((1+a)/(1+a-d)) - (1-d)*J


def B_mas(a, d, x):
    t = a/(1+a)
    y = (1-d)/a*(x-t+x*t*(log(x/(1-x))-log(a)))
    return d*log(t/c) + log(x/t) - y


def margenes(fallo):
    d = Q(1, 7)
    W = B(a0, d)
    exigir(Q(".021685562321") < W < Q(".021685562322"), "integral")
    extra = log(c/Q(".35999"))
    if fallo == "corte":
        extra = log(c/Q(".35998"))
    exigir(extra < Q(".000027779") and W-H-extra > Q(".000006536"), "corte")
    for a, dato, margen in (("2/3", "1/7", ".00003431478"), ("2/3", "3/20", ".0014979"),
                            ("7/10", "1/8", ".0000672"), ("4/5", "1/10", ".002")):
        exigir(B(Q(a), Q(dato))-H > Q(margen), "tabla")
    exigir(B(a0, Q(".14268735")) < H < B(a0, Q(".14268736")), "raíz decreciente")
    x = Q(7, 16)
    nuevo = B_mas(a0, d, x) if fallo != "reordenación" else W
    exigir(nuevo-H > Q(".0001142") and B_mas(a0, Q(".1423"), x) > H, "reordenación")

    # En (4) tomo y=1-2t e integro la serie del cociente de logaritmo por 1-y.
    v = 1-2*c
    acum = valor = Q(0)
    for k in range(1, 51):
        if k % 2:
            acum += Q(2, k)
        valor += acum * v**(k+1)/(k+1)
    U = Intervalo(valor, valor+2*v**52/(1-v))
    if fallo == "orientación":
        U += C**2/2
    exigir(Q(".098376869711") < U < Q(".098376869712"), "orientación")
    exigir(Q(".22008473735") < H/U < Q(".22008473736") and
           Q(".221")*U-H > Q(".0000900"), "cuota")
    exigir(C**2/5 < Q(".021584") < H, "techo")
    s, t = log(Q(3, 2)), log(Q(27, 20))
    exigir(s-Q(2, 7) > Q(".11975") and t-Q(2, 7) > Q(".01438")
           and Q(24, 25)*t-Q(2, 7) > Q(".00238"), "poda")
    return tuple(map(digitos, (W, W-H-extra, U, nuevo-H)))


def optimizacion(fallo):
    a = Q(".69129063")
    z, w = log(1/a), log(a/((1+a)*c))
    theta = Q(".34925079") if fallo != "máximo" else Q(".34925081")
    d = theta*z
    J = log((1+a-d)/((1-d)*(1+a)))/a
    pendiente = theta*w-(1-d-theta)*J
    exigir(Q(".36")*Z < Q(".21") and Q(".21")/(Q(".79")*(1+Q(9, 16)-Q(".21"))) < Q(".2"),
           "curvatura")
    exigir(B(a, d)+5*pendiente**2 < H < B(a, Q(".34925081")*z), "máximo")
    d, alfa = Q(".1416"), Q(".89")
    b = 1/alfa-1-log((1-d)/alfa)
    k = log(1/a0)-b
    exigir(0 < k and k/2+k**2/8 < Q(".131") < Q(".15974") < b < Q(".15975"), "rango")
    superior = alfa*(b*log(Q(10, 9))+Q(3, 10)*b**2-b**3/25)
    exigir(superior < Q(".021649") < H, "tangente libre")
    return digitos(superior)


def primos(n):
    tabla = [True]*(n+1)
    for j in range(2, isqrt(n)+1):
        if tabla[j]:
            for k in range(j*j, n+1, j):
                tabla[k] = False
    return [p for p in range(2, n+1) if tabla[p]]


def filas(fallo):
    # La fila corta de 5 carece de su propia etiqueta, la larga ya la excluye.
    longitudes = [len(range(r, 58, 5)) for r in range(1, 6)]
    exigir(set(longitudes) == {11, 12} and 11**2 < 5**3 < 12**2 and 5**5 < 57**2,
           "borde")
    n, p = 2222, 29
    fila = list(range(p, n+1, p))
    M = len(fila)
    banda = [q for q in primos(M) if q**3 > M**2]
    falta = [q for q in banda if q <= p]
    if fallo == "etiqueta propia":
        falta.remove(p)
    exigir(falta == [19, 23, 29] and p**5 > n**2 and p**16 < n**7, "etiqueta propia")
    usados = set()
    pares = 0
    for q in banda:
        if q <= p:
            continue
        a = (12*p if q <= 41 else 3*q+4) % q
        por_sitio = {i for i, x in enumerate(fila, 1) if x % q == a}
        por_indice = {i for i in range(1, M+1) if i % q == a*pow(p, -1, q) % q}
        exigir(por_sitio == por_indice, "índices")
        pares += len(por_indice)
        usados.update(por_sitio)
    exigir(pares > len(usados), "multiplicidad")
    libres = sum(1 << i for i in range(1, M+1) if i not in usados)
    mascaras = [[sum(1 << i for i in range(r, M+1, q)) for r in range(1, q+1)] for q in falta]
    total = sum((libres & ~(u | v | w)).bit_count() for u, v, w in product(*mascaras))
    exigir(total == (M-len(usados))*prod(q-1 for q in falta), "completado")

    # En n=1020, para la fila q=17 y a=log(13)/log(60), el extremo es abierto.
    exigir(1020 == 17*60 and 13**25 > 1020**9 and 13**16 > 60**9 and 13 < 60,
           "extremo estricto")
    # El segundo bloque necesita trasladar las clases en cada primo.
    m, N = 17, 36
    qs = [q for q in primos(m) if q**3 > N**2]
    exigir(qs == [11, 13, 17] and [q for q in primos(m) if m*m < q**3 <= N*N] == [7],
           "bloques")
    cambios = 0
    for restos in product(*(range(q) for q in qs)):
        ocupados = {j for j in range(1, N+1) if any(j % q == r for q, r in zip(qs, restos))}
        base = {i for i in ocupados if i <= m}
        segundo = {j-m for j in ocupados if m < j <= 2*m}
        cambios += base != segundo
        esperados = {i for i in range(1, m+1) if any(
            i % q == (r-(0 if fallo == "traslado" else m)) % q for q, r in zip(qs, restos))}
        exigir(segundo == esperados, "traslado")
    exigir(cambios > 0, "sin cambios")
    return M, pares, len(usados), total, cambios


def cargo(x, a, R, T, sin_alto=False):
    """Cota multiplicativa de (16). R=exp(r), T=exp(kappa)."""
    A = max(x, 1-x/a)
    D = max(x, a*(1-x))
    u = min(Q(1, 2), x/a if R <= T else x*T)
    alto = 1 if sin_alto else (1-x)/(1-u)
    return max(A, R*x)*alto/D


def rescates(fallo):
    medio = Q(1, 2)
    casos = 0
    ramas = set()
    for a in (Q(9, 16), Q(3, 5), a0, Q(7, 10), Q(4, 5), Q(19, 20)):
        for j in range(100, 146, 2):
            T = Q(j, 100)
            if a*T*(1+T) > 2:
                continue
            for R in [Q(i, 100) for i in range(100, 140, 2)] + [(1+T)/2, T]:
                for x in {c, a/2, medio/R, medio/T, a/(1+a), a/(1+a*R), a/(1+a*T)}:
                    if not c <= x <= medio/R:
                        continue
                    exigir(cargo(x, a, R, T, fallo == "altos") >= min(T, 2*R-1), "altos")
                    ramas.add((x < a/(1+a), R > T))
                    casos += 1
    exigir(len(ramas) == 4, "ramas")
    # Fuera de la hipótesis, I0=[9/25,9/20] da r(3/8)=log(6/5).
    x, T = Q(3, 8), Q(7, 5)
    R = Q(9, 20)/x
    exigir(a0*T*(1+T) > 2 and cargo(x, a0, R, T) == Q(27, 20) < min(T, 2*R-1),
           "frontera")
    return casos


def tabla(fallo):
    """Filas de tamaños enteros reales, incidencias abstractas en bloques de rectas."""
    N = 43
    M = N**3
    qs = [q for q in primos(M) if q > N*N]
    sitios = {}
    pares = set()
    filas_cortas = {}
    for i, q in enumerate(qs):
        bloque, clave = divmod(i, N*N)
        u, v = divmod(clave, N)
        if fallo == "rectas" and i == 1:
            v = 0
        fila = []
        for j in range(1, M//q+1):
            x = (bloque, j, (u+v*j) % N)
            vecinos = sitios.setdefault(x, [])
            for p in vecinos:
                etiqueta = p*M+q
                exigir(etiqueta not in pares, "rectas")
                pares.add(etiqueta)
            vecinos.append(q)
            fila.append(x)
        if q**10 <= M**9:
            filas_cortas[q] = set(fila)
    total = sum(M//q for q in qs)
    exigir(len(sitios) <= N*N+Q(total, N) < 2*N*N and 7*len(sitios) < M, "soporte")
    vivo = sum(map(len, filas_cortas.values()))
    inicial = vivo
    while True:
        grado = {}
        for fila in filas_cortas.values():
            for x in fila:
                grado[x] = grado.get(x, 0)+1
        for q, fila in list(filas_cortas.items()):
            fila.difference_update(x for x in tuple(fila) if grado[x] < 3)
            if 25*len(fila) < M//q:
                del filas_cortas[q]
        actual = sum(map(len, filas_cortas.values()))
        if actual == vivo:
            break
        vivo = actual
    exigir(25*vivo >= 24*inicial-50*len(sitios) and 100000*vivo > 238*M, "poda abstracta")
    return len(qs), len(sitios), total, inicial, vivo


def ciclos(fallo):
    s = log(Q(6, 5))
    exigir(s-Q(1, 7) > 16*Q(".00246") and
           Q(9, 10)*s-Q(1, 7) > 16*Q(".00132") and
           s/5 < Q(1, 16), "márgenes de ciclos")
    # Seis bloques distintos, uno de los primos se repite en dos bloques.
    N = 101
    M = N**3
    K = 80
    exigir((K-1)**5 < 5**5*M <= K**5, "longitud de bloque")
    pasos = (11003, 10733, 11273, 11003, 11393, 10613)
    saltos = (1, 40, 40, -1, -40, -40 if fallo != "ciclo" else -39)
    ps = set(primos(max(pasos)))
    puntos = [1]
    clases, bloques, pares = {}, set(), set()
    for i, (q, h) in enumerate(zip(pasos, saltos)):
        exigir(q in ps and q > N*N and q**5 <= M**4 and 0 < abs(h) < K, "ciclo")
        x = puntos[-1]
        y = x+h*q
        exigir(1 <= y <= M and clases.setdefault(q, x % q) == y % q, "ciclo")
        bloque = (x-1)//q//K
        exigir((y-1)//q//K == bloque, "ciclo")
        bloques.add((q, bloque))
        pares.add(tuple(sorted((pasos[i-1], q))))
        puntos.append(y)
    exigir(puntos[-1] == puntos[0] and len(set(puntos)) == len(bloques) == len(pares) == 6
           and len(clases) == 5, "ciclo")
    return K, len(bloques), len(clases)


def orden_finito(fallo):
    # Pesos enteros en unidades log(500/499). El coste no lineal tiene
    # denominador común 7*500**sum(pesos) después de quitar dicha unidad.
    sistemas = [
        ((368, 386, 397, 405, 420, 436, 451, 468, 490, 516, 544, 570, 600, 630),
         (23, 19, 12, 14, 18, 18, 18, 21, 24, 26, 25, 25, 25, 20)),
        ((370, 390, 399, 407, 422, 437, 462, 488, 530, 557, 575, 602, 631),
         (27, 19, 11, 14, 18, 23, 28, 35, 33, 20, 19, 23, 19))]
    salidas = []
    for numero, (t, pesos) in enumerate(sistemas):
        n = len(t)
        ids = range(n)
        L = [i for i in ids if t[i] <= 400]
        E = [i for i in ids if 400 < t[i] <= 500]
        Hs = [i for i in ids if t[i] > 500]
        legal = [sum(1 << j for j in ids if i != j and 2*(1000-t[i]) < 3*t[j] <= 3*(1000-t[i]))
                 for i in ids]
        W = sum(pesos)
        escala = 7*500**W
        phi = [max(0, escala-9*499**k*500**(W-k)) for k in range(W+1)]
        kappa = 125
        masa = [0]*(1 << n)
        lineal = [0]*(1 << n)
        libre = [0]*(1 << n)
        for mask in range(1, 1 << n):
            bit = mask & -mask
            masa[mask] = masa[mask-bit] + pesos[bit.bit_length()-1]
            # Todos los posibles últimos elementos, sin hipótesis de orden.
            candidatos = mask
            while candidatos:
                bit = candidatos & -candidatos
                i = bit.bit_length()-1
                resto = mask-bit
                m = masa[resto & legal[i]]
                lineal[mask] = max(lineal[mask], lineal[resto]+pesos[i]*max(0, m-kappa))
                libre[mask] = max(libre[mask], libre[resto]+pesos[i]*phi[m])
                candidatos -= bit

        aristas = []
        for i, j in combinations(ids, 2):
            activos = 0
            if (legal[i] >> j) & 1:
                activos += 1 << i
            if (legal[j] >> i) & 1:
                activos += 1 << j
            if activos:
                aristas.append((activos, pesos[i]*pesos[j]))
        por_partes = max(sum(w for S, w in aristas if mask & S)-kappa*masa[mask]
                          for mask in range(1 << n))
        exigir(por_partes == lineal[-1] > 0, "activación")

        def valor(orden):
            previos = coste = 0
            for i in orden:
                coste += pesos[i]*phi[masa[previos & legal[i]]]
                previos |= 1 << i
            return coste

        restringido = max(valor(Hs+list(p)+L[::-1]) for p in permutations(E))
        inicial = valor(reversed(ids))

        def clave(i):
            return 2*t[i] if t[i] > 400 else 2000-3*t[i]

        mezcla = max(valor(Hs+E[r:]+sorted(L+E[:r], key=clave)) for r in range(len(E)+1))
        if fallo == "intercalación":
            mezcla = restringido
        exigir(inicial < restringido < mezcla <= libre[-1], "intercalación")
        exigir((mezcla == libre[-1]) == (numero == 0), "átomos finitos")
        salidas.append((por_partes, *(10**9*u//escala for u in
                                     (inicial, restringido, mezcla, libre[-1]))))
    return salidas


def T(a, d, x):
    L = log(x/(a*(1-x)))
    P = (1-x)*L-x*(1+1/a)+1
    return d*log(x/c)+(1-d)*P


def Tx(a, d, x):
    return 1/x-(1-d)*(1+1/a+log(x/(a*(1-x))))


def Tz(a, theta, x):
    d = theta*log(1/a)
    P = (1-x)*log(x/(a*(1-x))) - x*(1+1/a) + 1
    return theta*(log(x/c)-P)+(1-d)*(1-x*(1+1/a))


def apendice(fallo):
    amin, amax = a0, Q(".71")
    tmin, tmax = Q(".34795753"), Q(".34795754")
    zmin, zmax = log(1/amax), log(1/amin)
    nu0, nu1 = Q(".857"), Q(".881")
    x0, x1 = Q(".42"), Q(".455")
    exigir(nu0 < 1-tmax*zmax and 1-tmin*zmin < nu1, "banda")
    exigir(Tx(amin, 1-nu1, x0) > 0 and Tx(amax, 1-nu0, x1) < 0, "localización")
    exigir(1/(1-tmax*zmax)**2 < 2*c*(1+zmin)/amax, "monotonía de la cota alta")
    for a, dato in ((a0, Q(1, 7)), (amax, tmax*zmin)):
        nu = 1-dato
        g = 1-2*c*nu/a
        exigir(0 < g < Q(".11") and dato*g/nu+g**2/(2*(1-g**2)) < Q(".0203"),
               "filas altas")
    for a, dato in ((a0, Q(".14")), (amin, tmin*zmax), (amax, tmin*zmin)):
        exigir(T(a, dato, Q(".443")) > Q(".021"), "ensayo interior")
    exigir(1/x1**2+4*nu0 > 8 and
           nu0*x0/amax-2*tmax*(x1*(1+1/amin)-1) > Q(".4") and
           (nu1-tmin)*(1+1/amin) < Q("1.34") and
           log(x1/((1-x1)*amin)) < Q(".23") and Q("1.34")**2 < Q("7.9")*Q(".3"),
           "hessiano")

    x, d0, d1 = Q(".43847409"), Q(".14200757"), Q(".14200759")
    exigir(T(a0, d0, x)+Tx(a0, d0, x)**2/8 < H < T(a0, d1, x), "óptimo séptima")
    septima = T(a0, Q(1, 7), Q(".43873"))-H
    exigir(septima > Q(".000174114") > log(c/Q(".35993733")), "corte mejorado")
    a, x = Q(".68976821"), Q(".44301842")
    theta = tmin if fallo != "dos variables" else tmax
    d = theta*log(1/a)
    superior = T(a, d, x)+5*(Tx(a, d, x)**2+Tz(a, theta, x)**2)
    inferior = T(a, tmax*log(1/a), x)
    exigir(superior < H < inferior, "dos variables")

    alfa = Q(".9")
    exigir(tmin*log(1/alfa)*Z < H and tmin/(1-tmin*Z) < 1, "exterior")
    z = log(1/alfa)
    exigir(z > 1/alfa-1-log((1-tmin*z)/alfa), "rango de tangencia")
    for a in (amin, amax):
        z, w = log(1/a), log(a/((1+a)*c))
        nu = 1-tmin*z
        b, bp = 1/alfa-1-log(nu/alfa), tmin/nu
        h = 1/(1+a)
        tope = alfa*(b*w+b**2*h/2-b**3*a*h*h/6)
        derivada = bp*w-(1-bp)*b*(Q(1, 2) if a == amin else h)
        exigir(tope < H and (derivada < 0 if a == amin else derivada > 0), "franjas exteriores")
    return digitos(septima), digitos(H-superior, 15), digitos(inferior-H, 15)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    controles = [margenes, optimizacion, filas, rescates, tabla, ciclos, orden_finito, apendice]
    if args.self_test:
        fallos = [(margenes, "corte"), (margenes, "orientación"), (margenes, "reordenación"),
                  (optimizacion, "máximo"), (filas, "etiqueta propia"), (filas, "traslado"),
                  (rescates, "altos"), (tabla, "rectas"), (ciclos, "ciclo"),
                  (orden_finito, "intercalación"),
                  (apendice, "dos variables")]
        for f, error in fallos:
            try:
                f(error)
            except Fallo as exc:
                if str(exc) != error:
                    raise
            else:
                raise Fallo("mutación aceptada "+error)
        print("VIOLATION: se detectaron", len(fallos), "mutaciones")
        return 10
    print("CONTROL_OK", *(f("") for f in controles))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
