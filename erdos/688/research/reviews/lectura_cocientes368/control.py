#!/usr/bin/env python3
"""B-368. Pruebas independientes con un centro común, enteros e intervalos racionales."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from math import comb, gcd, isqrt, lcm, prod


class Fallo(ValueError):
    pass


def exigir(condicion, motivo):
    if not condicion:
        raise Fallo(motivo)


def primos(n):
    tabla = bytearray([1]) * (n + 1)
    for p in range(2, isqrt(n) + 1):
        if tabla[p]:
            tabla[p*p::p] = bytes(n // p - p + 1)
    return [p for p in range(2, n + 1) if tabla[p]]


def parte(x, ps):
    resto = x
    for p in ps:
        while resto % p == 0:
            resto //= p
    return x // resto


def logaritmo(x):
    """Cotas por la serie de -log(1-u) y una cola geométrica."""
    exigir(1 <= x <= 3, "rango del logaritmo")
    u = 1 - Q(1, x)
    n = 150
    suma = Q(0)
    for k in range(n, 0, -1):
        suma = u * (suma + Q(1, k))
    return suma, suma + u**(n+1) / ((n+1) * (1-u))


def preparar(fallo=""):
    """Subprogresión de paso compuesto y un traslado elegido para varios módulos."""
    n = 3**10
    prim = primos(n)
    libres = bytearray([1]) * (n + 1)
    for p in prim:
        if p > 3**6:
            libres[p::p] = bytes(n // p)
    R = {x for x in range(11, n+1, 36) if libres[x]}
    M, inicio, paso = n, 1, 1
    while True:
        dens = [Q(sum(x in R for x in range(k, M+1, 6)), len(range(k, M+1, 6)))
                for k in range(1, 7)]
        media = Q(len(R), M)
        if max(dens) <= media + Q(1, 18):
            exigir(min(dens) >= media - Q(2, 3), "déficit al parar")
            break
        k = 1 + dens.index(max(dens))
        R = {1 + (x-k)//6 for x in R if (x-k) % 6 == 0}
        inicio += (k-1)*paso
        M, paso = (M-k)//6 + 1, paso*6
        exigir(Q(len(R), M) > media + Q(1, 18), "incremento insuficiente")
    exigir((M, inicio, paso) == (1640, 11, 36) and M**9 > n**6, "cambio de escala")
    grandes = [p for p in prim if M**9 < p**10 and p <= M]
    for p in grandes:
        omitido = (int(fallo != "paso") - inicio*pow(paso, -1, p)) % p
        exigir(all(i % p != omitido for i in R), "paso")
    medios = [p for p in prim if p**4 > M and p**10 <= M**9]
    f = [0] * (3*M+1)
    divisores = {1: 1}
    for p in medios:
        divisores.update({p*d: -v for d, v in divisores.items() if p*d <= 3*M})
    for d, signo in divisores.items():
        for m in range(d, 3*M+1, d):
            f[m] += signo
    exigir(all(f[m] == int(all(m % p for p in medios)) for m in range(1, 3*M+1)),
           "expansión de divisores")
    partes = [[x for x in R if x % k == v] for k in range(1, 4) for v in range(k)]
    total = sum(f)
    errores = [sum((3*M*sum(f[h+x] for x in T)-len(T)*total)**2 for T in partes)
               for h in range(M, 2*M)]
    h = M + errores.index(min(errores))
    A = [x for x in sorted(R) if f[h+x]]
    exigir(M * errores[h-M] <= sum(errores) and A, "traslado simultáneo")
    exigir(all((x+h) % p for x in A for p in medios), "intervalo intermedio")
    z, modulo = h, prod(medios)
    for p in grandes:
        resto = inicio*pow(paso, -1, p)-1
        z += modulo*((resto-z)*pow(modulo, -1, p) % p)
        modulo *= p
    return M, A, (z, modulo), (len(R), len(grandes), len(divisores), h, len(A))


def frecuencias(A, B, ds, fallo=""):
    """Ortogonalidad de caracteres primitivos por potencias primas."""
    diferencias = Counter(x-y for x in A for y in A)
    energias = {}
    frecuencias = Counter()
    directa = 0
    for d in ds:
        m = d*B
        hist = Counter(x % m for x in A)
        directa += Q(m*sum(v*v for v in hist.values())-len(A)**2, d)
        for i in range(1, m):
            frecuencias[Q(i, m)] += Q(1, d)
    for t, peso in frecuencias.items():
        q = t.denominator
        r = q if fallo == "módulo" else q // gcd(q, B)
        exigir(peso == sum(Q(1, d) for d in ds if d % r == 0), "módulo")
        if q in energias:
            continue
        factores = []
        u = q
        for p in primos(q):
            a = 1
            while u % p == 0:
                a *= p
                u //= p
            if a > 1:
                factores.append((a, a//p))
        valor = sum(n*prod(a*(h % a == 0)-b*(h % b == 0) for a, b in factores)
                    for h, n in diferencias.items())
        exigir(valor >= 0, "energía primitiva")
        energias[q] = peso*valor
    exigir(sum(energias.values()) == directa, "suma agrupada")
    return len(frecuencias), len(energias)


def conjunto(M, A, altas, limite, Y, tope, K, fallo=""):
    """Enumerar una sola variable t para todos los d de cada soporte ampliado."""
    ps = primos(Y)
    tempranos, tardios = primos(K), [p for p in ps if p > K]
    B, G = prod(tempranos), prod(tardios)
    phi = prod(p-1 for p in tempranos)
    phiG = prod(p-1 for p in tardios)
    P = Q(phiG, G)
    cola = prod(1+Q(1, p*(p-1)) for p in tardios)-1
    ds = [d for d in range(1, tope+1) if parte(d, primos(limite)) == d]
    escala = lcm(*ds)
    periodo = escala*B*G
    clases = [0] + [parte(i, ps) for i in range(1, M+periodo)]
    cuentas = [Counter(clases[x+t] for x in A) for t in range(periodo)]
    errores = [0]*periodo
    minimos = 0
    filas, compartidas, parejas = 0, 0, 0
    for d in ds:
        m = d*B
        U = [c[d] for c in cuentas]
        exigir(sum(U)*d*B == len(A)*phi*P*periodo, "media sin condicionar")
        terminos = [(u*d*B*G-len(A)*phi*phiG)**2 * (escala//d) for u in U]
        minimos += min(terminos)
        errores = [x+y for x, y in zip(errores, terminos)]
        V0, V1 = 0, 0
        hist = Counter(x % m for x in A)
        for t in range(m):
            filas += 1
            compartidas += gcd(d, G) > 1
            valores = U[t::m]
            T = [(x+t)//d for x in A if (x+t) % d == 0 and gcd((x+t)//d, B) == 1]
            p0 = P
            if fallo == "dígito":
                p0 = prod(Q(p-1, p) for p in tardios if d % p)
            exigir(sum(valores) == p0*len(valores)*len(T), "dígito")
            diag = len(T) * (P*P if fallo == "diagonal" else P)
            resto = sum(prod(p-2+((x-y) % p == 0) for p in tardios)
                        for x in T for y in T if x != y)
            parejas += len(T)*(len(T)-1)
            segundo = Q(sum(v*v for v in valores), len(valores))
            exigir(segundo == diag + Q(resto, G), "diagonal")
            var = segundo/(P*P) - len(T)**2
            N = (M+t)//d - t//d
            limite_var = N/P + N*N*cola
            exigir(0 <= var <= limite_var, "varianza de la cola")
            V0 += (m*len(T)-len(A)*phi)**2
            V1 += m*m*var
        exigir(V0 <= phi**2*m*(m*sum(x*x for x in hist.values())-len(A)**2), "Jensen")
        bruto = Q(sum(terminos), (escala//d)*phiG**2*periodo)
        exigir(bruto == (V0+V1)/m, "varianza total")
    exigir(minimos < min(errores) and min(errores)*periodo < sum(errores),
           "diferencia entre mínimos y media")
    exigir(periodo*sum(c[1]*c[2] for c in cuentas) !=
           sum(c[1] for c in cuentas)*sum(c[2] for c in cuentas),
           "dependencia entre cocientes")
    # Completar por CRT el mínimo común y contar directamente con el primorial.
    t = errores.index(min(errores))
    z, modulo = altas
    z += modulo*((t-z)*pow(modulo, -1, periodo) % periodo)
    P_M = modulo*B*G
    exigir(z % periodo == t and P_M == prod(primos(M)), "CRT")
    if fallo == "centro":
        z += modulo
    for d in ds:
        directa = sum((x+z) % d == 0 and gcd((x+z)//d, P_M) == 1 for x in A)
        exigir(directa == cuentas[t][d], "centro")
    return periodo, len(ds), filas, compartidas, parejas, t, *frecuencias(A, B, ds, fallo)


def momentos(H, orden):
    """Integración directa por Fubini, expandiendo log(w-1) alrededor de w=3."""
    t = 3-H
    lh, uh = logaritmo(H)
    l2, u2 = logaritmo(Q(2))
    l0, u0 = logaritmo(H/2)
    inferior, superior = 1-uh+l2*l0, 1-lh+u2*u0
    a, b = l0, u0
    N = 32
    for j in range(1, N+1):
        # Integral de u^j/(3-u) desde 3-H hasta 1.
        a, b = (3*v-(1-t**j)/j for v in (a, b))
        exigir(0 < a <= b, "integral con signo")
        inferior -= b/(j*2**j)
        superior -= a/(j*2**j)
    inferior -= u0/((N+1)*2**N)
    R = H-1
    lr, ur = logaritmo(R)

    def integral(m, rho, logR):
        resto = sum(comb(m-1, j-1)*(R**j*logR/j-(R**j-1)/j**2)
                    for j in range(1, m+1))
        return (rho*H**m+(H**m-1)/m-resto)/m

    lista = [(integral(m, inferior, ur), integral(m, superior, lr))
             for m in range(1, orden+2)]
    exigir(all(0 < a <= b for a, b in lista), "momentos con signo")
    return lista


def certificados(fallo=""):
    n = 1024
    h = sum(Q(1, i) for i in range(1, n+1))
    ll, ul = logaritmo(2)
    e0 = Q("0.561459")
    exigir(logaritmo(Q("1.78"))[1] < h-10*ul-Q(1, 2*n), "Euler inferior")
    exigir(h-10*ll-Q(1, 2*n+2) < logaritmo(1/e0)[0], "Euler superior")
    a, s, H = Q("0.582"), Q(3, 20), Q(8, 3)
    c = (1-a)/H
    exigir(logaritmo(1+1/a)[1] < 1 and c == Q("0.15675") > s, "corte crítico")
    D = e0*sum(c**k*j for k, (j, _) in enumerate(momentos(H, 11)))
    meta = Q("1.16125") if fallo != "perfil" else Q("1.16127")
    exigir(D > meta, "perfil")
    alfa = meta*(s-s*s/2)
    beta = meta*Q("1.78")*s*(1-s)
    exigir(alfa > Q("0.161") and alfa/(1-meta*s) > Q("0.195"), "altura breve")
    exigir(1 > beta > Q("0.263") and beta/(1-beta) > Q("0.356"), "altura ampliada")
    L, U = zip(*momentos(Q(3), 7))
    rectas = ((Q(1, 8), Q("0.6458"), Q("0.37645")),
              (Q(1, 20), Q("0.6698"), Q("0.34372")))
    coeficientes = []
    for v, A, B in rectas:
        w2 = [(4-abs(k-3))*v**k for k in range(7)]
        den = e0*sum(v**k*L[k] for k in range(4))**2
        a0 = sum(w*(U[k]-L[k+1]/3) for k, w in enumerate(w2))/den
        b0 = sum(w*U[k+1]/3 for k, w in enumerate(w2))/den
        exigir(a0 < A and b0 < B, "mayorante afín")
        coeficientes.extend((int(10**9*a0)+1, int(10**9*b0)+1))
    huecos = []
    punto = Q("0.423")
    for g, C, r, corte in (("0.35998", "1.009", "0.483", 43),
                           ("0.35895", "1", "0.489", 79),
                           ("0.36", "1.009", "0.483", 91)):
        g, C, r = Q(g), Q(C), Q(r)
        exigir((1-2*r)/(3*(1-r)) > Q(1, 80), "extremo de integración")
        if fallo == "huecos":
            C += Q(1, 1000)
        margen = 1-logaritmo(1/r)[1]
        for (_, A, B), x, y in zip(rectas, (g, punto), (punto, r)):
            margen -= C*(A*logaritmo(y/x)[1]+B*logaritmo((1-x)/(1-y))[1])
        exigir(margen > Q(corte, 10**6), "huecos")
        huecos.append(int(10**9*margen))
    return int(10**9*D), tuple(coeficientes), tuple(huecos)


def altura(fallo=""):
    """Parte aritmética de §7.2, grupos de (20) y raíz en el coste de altura."""
    centros = candidatos = grupos = raices = 0
    for M in (43, 61, 97):
        ps = primos(M)
        P = prod(ps)
        D = isqrt(M-1)
        for q, r in ((1, -7), (3, 2), (4, 3), (8, 3), (12, 5), (24, 13), (40, 7)):
            L = q*M+abs(r)
            libres = gcd(q, P)
            buenos = P//libres
            z0 = (r*pow(q, -1, buenos)) % buenos
            X = {x for x in range(1, M+1) if M < q*x+r <= q*M and gcd(q*x+r, P) == 1}
            # Para esta prueba q <= M. Todo compuesto hasta qM tiene un primo <= M.
            candidatos += len(X)
            aciertos = 0
            for j in range(libres):
                z = z0 + j*buenos
                centros += 1
                aciertos += sum(gcd(x+z, P) == 1 for x in X)
                cuentas = Counter()
                coste = 1
                for x in range(1, M+1):
                    g = gcd(buenos, x+z)
                    exigir((q*x+r) % g == 0, "traslado de la progresión")
                    if q*x+r == 0:
                        raices += 1
                        if fallo != "raíz":
                            g = 1
                    exigir(g <= L, "raíz")
                    coste *= g
                    d = parte(x+z, ps)
                    if d <= D:
                        exigir(d % g == 0, "coste del grupo")
                        cuentas[d] += 1
                        if parte(d, [2, 3]) == d:
                            exigir(gcd(x+z, P//6) == 1, "inclusión de grupos")
                grupos += sum(cuentas.values())
                exigir(coste <= L**(M-sum(cuentas.values())) *
                       prod(d**n for d, n in cuentas.items()), "altura agregada")
            factor = prod(p-1 for p in ps if q % p == 0)
            if fallo == "completar":
                factor = libres
            exigir(aciertos == len(X)*factor, "completar")
    exigir(candidatos*grupos*raices > 0, "cobertura del control")
    return centros, candidatos, grupos, raices


def colas(fallo=""):
    """Versión finita del corte de la suma armónica de los lisos en (20)."""
    def cotas(x):
        k = x.bit_length()-1
        return tuple(k*a+b for a, b in zip(logaritmo(2), logaritmo(Q(x, 2**k))))

    casos = 0
    for D in (4, 8, 27, 32, 63, 512):
        for y in (2, 3, 5):
            if y >= D:
                continue
            ps = primos(y)
            todos = prod(Q(p, p-1) for p in ps)
            restringida = sum(Q(1, d) for d in range(1, D+1) if parte(d, ps) == d)
            descuento = sum(cotas(p)[0]/(p-1) for p in ps) / cotas(D)[1]
            exigir(restringida < todos, "cola vacía")
            exigir(restringida >= todos*(1-(0 if fallo == "cola" else descuento)), "cola")
            casos += 1
    return casos


def negativos():
    M, A, altas, _ = preparar()

    def comun(fallo):
        return conjunto(M, A, altas, 4, 6, 29, 2, fallo)

    pruebas = (("paso", preparar), ("módulo", comun), ("dígito", comun),
               ("diagonal", comun), ("centro", comun),
               ("perfil", certificados), ("huecos", certificados),
               ("raíz", altura), ("completar", altura), ("cola", colas))
    for motivo, prueba in pruebas:
        try:
            prueba(motivo)
        except Fallo as error:
            exigir(str(error) == motivo, "fallo inesperado")
        else:
            raise Fallo("no detectado " + motivo)
    print("VIOLATION:", ", ".join(motivo for motivo, _ in pruebas))
    return 10


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    if parser.parse_args().self_test:
        return negativos()
    M, A, altas, resumen = preparar()
    # Extremos M / log(M)^2 para las dos elecciones de escala.
    for n, tope, exponente in ((M, 29, 10), (2**16, 532, 16)):
        lo, hi = logaritmo(Q(n, 2**exponente))
        l2, u2 = logaritmo(2)
        exigir(tope <= n/(exponente*u2+hi)**2 <=
               n/(exponente*l2+lo)**2 < tope+1, "corte ampliado")
    corto = conjunto(M, A, altas, 4, 6, 29, 2)
    S = [x for x in range(1, 2**16+1) if parte(x, [2, 3]) == x]
    largo = conjunto(2**16, S, (0, prod(primos(2**16))//30), 2, 5, 532, 3)
    print("CONTROL_OK", resumen, corto, largo, certificados(), altura(), colas())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
