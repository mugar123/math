"""B-182. Recuentos finitos independientes, aritmética exacta y prueba de fallo."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction as R
from itertools import combinations, permutations, product
from math import comb, factorial, gcd, isqrt


def check(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def logaritmo(x):
    """Extremos racionales de log(x), para x>1."""
    z = (x - 1) / (x + 1)
    inferior = sum(2 * z**j / j for j in range(1, 16, 2))
    return inferior, inferior + 2 * z**17 / (17 * (1 - z*z))


def B(d):
    return comb(max(d - 1, 0), 2)


def frontera(fallo):
    # Ejemplo en la banda indicada y con las listas SIN rotación.
    n = 10**6
    perfil = {769: 231, 811: 18, 877: 123, 919: 81}
    t_max = R(321, 10000)
    beta_min, beta_max = R(3, 100), R(31, 1000)
    check(32**1000 > n**249 and t_max**1000 * n**249 > 1, "t")
    check(beta_min**3000 * n**757 < 1 < beta_max**3000 * n**757, "beta")
    log2, log54 = logaritmo(R(2)), logaritmo(R(5, 4))
    check(13 < 6*(3*log2[0]+log54[0]) < 6*(3*log2[1]+log54[1]) < R(1382, 100),
           "logaritmo de un millón")
    check(sum(R(1, p) for p in perfil) < 3*beta_min/10, "masa")
    posiciones = defaultdict(set)
    for p, z in perfil.items():
        check(all(p % j for j in range(2, isqrt(p)+1)), "primalidad", p)
        check(n**37 < p**100 and p**200 <= n**99, "banda", p)
        check(z >= 0 and n*(z+1)**300 <= p**300, "oferta", p)
        check(n*beta_max**2 < 13*p, "frecuencia mínima", p)
        for x in range(z or p, n+1, p):
            posiciones[x].add(p)
    check(n < 2**2000, "multiplicadores")
    for p, q, r in permutations(perfil, 3):
        check(min(abs(p-q), abs(perfil[p]-perfil[q])) >= 32, "distancias")
        for signo in (-1, 1):
            check((p-signo*q) % r and (p*q-signo) % r, "prohibida", p, q, r)
    sitios = {x: h for x, h in posiciones.items() if len(h) >= 3}
    check(sitios == {1000: {769, 877, 919}, 806963: {811, 877, 919}}, "sitios")
    check(t_max * R(1382, 100) * (1 + R(n, 877*919)) < 1, "tope de la pareja")
    # Las demás parejas aparecen a lo sumo una vez incluso sin descartar registros.
    J = max(len(S) for k in range(3) for S in combinations(sitios, k)
            if sum({877, 919} <= sitios[x] for x in S) <= 1)
    check(J == (len(sitios) if fallo else 1), "J =", J, "sitios =", len(sitios))
    return J


def margenes(cuenta):
    a, u, v, t = R(1, 300), R(37, 100), R(99, 200), R(249, 1000)
    b = a+t
    m, c, f = R(248, 1000), R(246, 1000), R(497, 1000)
    check(3*u > 1 and 2*v < R(995, 1000) < 1, "banda y traslación")
    check(1-3*b == R(243, 1000) and 1-2*b-v == R(1, 3000), "escala")
    check(1-R(754, 1000) < t < u-a and 2*c < v < 2*m < 2*t, "grados")
    check(v+R(1, 1000) < f < 2*t and v-u+R(1, 1000) < c, "orientación")
    for r in (0, a):
        check(max(v-r+f, 1-r+m-u, 2*(v-r)) < 1-3*r, "pérdidas", r)
    check(2*v == 1-3*a < 1-2*a, "exponentes de las dos cribas")
    limite = (2-4*v)/3
    check(limite == R(1, 150) and 4*limite < u, "cambio de densidad")
    for sigma in (a/2, a, (a+limite)/2, limite-R(1, 10**6)):
        eta = (2-4*v-3*sigma)/4
        check(2*v < 1-eta and 4*v-1+eta < 4*v-1+2*eta < 1-3*sigma, "modos")
    s_inf, s_sup = logaritmo(R(99, 74))
    check(R(291, 1000) < s_inf < s_sup < R(295, 1000), "masa límite")
    P = s_inf*s_inf/2
    check(R(291, 1000)**2/2-R(1, 24) > R(6738, 10**7)
          and R(291, 1000)**2/2-R(1, 49) > R(219323, 10**7),
           "constantes de B-171")
    check(sum((1+R(219323, 10**7))**j/factorial(j) for j in range(11)) > R(10000, 3599),
          "umbral de B-171")
    for k, divisor, objetivo in ((2, 49, R(3599, 10000)), (3, 38, R(3599, 10000)),
                                (3, 37, R(36, 100))):
        w = 2*((2*k-1)*P-R(3, divisor))/(k*(k+1))
        check(sum((1+w)**j/factorial(j) for j in range(11)) * objetivo > 1,
               "capacidad", divisor)
    # Las siguientes cifras pertenecen a las propuestas pendientes de revisión.
    x = R(1101, 37000)
    triangulo = x*x/4 - x**3/6 + x**4/8
    check(R(29105, 100000) < s_inf and triangulo < R(217073, 10**9), "productos pequeños")
    w = (5*R(29105, 100000)**2/2 - 3*(R(1, 39)+5*triangulo))/6
    check(w > R(219323, 10**7), "variante sin repetir parejas")
    check(sum((1+w)**j/factorial(j) for j in range(11)) > R(10000, 3599), "umbral lineal")
    extremos = ((R(1, 100), 49, R(3599, 10000), 219310),
                (R(1, 50), 49, R(36, 100), 216609),
                (R(27, 1000), 24, None, 16), (R(1, 10), 49, None, 17006))
    for sigma, divisor, objetivo, inferior in extremos:
        D = 4*v - 2 + 3*sigma
        check(0 < D < 3*(v-u) and 2*sigma < u, "triángulo superior")
        check(40*(1-R(1, 1000)-2*v) > 3*sigma, "suavizado")
        perdida = D**2/(24*(v-D/3)**2)
        w = P - R(1, divisor) - perdida
        check(w > R(inferior, 10**7) > 0, "margen", sigma, divisor)
        if objetivo is not None:
            check(sum((1+w)**j/factorial(j) for j in range(11))*objetivo > 1,
                   "exponencial", sigma, divisor)
        cuenta["densidades"] += 1
    for k in range(2, 41):
        L = 2*k-1
        for d in range(257):
            exceso = max(d-1, 0)
            izq = L*comb(d, 2) - min(d, L)*B(d)
            holgura = k*(k+1)*exceso - 2*izq
            factor = (d-k)*(d-k-1) if d <= L else (k-1)*(k-2)
            check(holgura == exceso*factor >= 0, "comparación puntual", d, k)
            cuenta["grados"] += 1


def poda(cuenta):
    # Incidencias abstractas. Seis etiquetas forman una parte de grado dos.
    # El quinto conjunto crea la pareja de mayor multiplicidad y cuatro marcas.
    vertices = set(range(10))
    sitios = [(0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 4, 5), (0, 1, 6, 7),
              (0, 1, 8), (1, 6, 8), (4, 6, 9), (3, 5, 8), (2, 8, 9)]
    origen = {e: set(s) for s in sitios for e in combinations(s, 3)}
    check(len(origen) == sum(comb(len(s), 3) for s in sitios), "unicidad")
    cerca = [(5, 9), (2, 8)]
    conflictos = [(2, 6), (3, 7), (0, 8), (3, 9)]
    orientadas = {(1, 6, 8): 6, (0, 7, 8): 0, (0, 1, 9): 1, (0, 8, 9): 0}
    pesos = {e: R(3, len(s)) for e, s in origen.items()
             if e not in orientadas and not any(set(par) <= set(e) for par in cerca)}
    pares = {e: list(combinations(e, 2)) for e in pesos}
    opcionales = [e for e in pesos if pesos[e] != 1]
    check(len(opcionales) == 4, "marcas opcionales")
    # Probabilidad de retención 1/2, probabilidad de marca 1 o 3/4.
    total = 2**len(vertices)*4**len(opcionales)
    suma, vecinos, masa1, masa2, activas = (Counter() for _ in range(5))
    for bits in product(range(2), repeat=len(vertices)):
        R0 = {v for v in vertices if bits[v]}
        masa = sum(v+1 for v in R0)
        borrar = {p for e, p in orientadas.items() if set(e) <= R0}
        borrar |= {p for par in cerca if set(par) <= R0 for p in par}
        borrar |= {q for p, q in conflictos if {p, q} <= R0}
        C = R0-borrar if masa <= 37 else set()
        check(not any(set(e) <= C for e in [*orientadas, *cerca, *conflictos]), "borrado")
        retenidas = {e for e in pesos if set(e) <= R0}
        for marcas in product(range(2), repeat=len(opcionales)):
            multiplicidad = 3**sum(marcas)
            E = retenidas - {e for e, z in zip(opcionales, marcas) if not z}
            usos = Counter(par for e in E for par in pares[e])
            buenos = []
            for e in E:
                suma[e] += multiplicidad
                masa1[e] += multiplicidad*masa
                masa2[e] += multiplicidad*masa**2
                for par in pares[e]:
                    vecinos[e, par] += multiplicidad*(usos[par]-1)
                fallos = (masa > 37, bool(set(e) & borrar), len(origen[e] & R0) > 3,
                          any(usos[par] > 1 for par in pares[e]))
                activas.update(i for i, z in enumerate(fallos) if z)
                if not any(fallos):
                    check(origen[e] & C == set(e), "grado tras borrar", e)
                    buenos.append(e)
            check(len({tuple(sorted(origen[e])) for e in buenos}) == len(buenos), "doble cobro")
            antes = len(buenos)
            while True:
                frecuencias = Counter(v for e in buenos for v in e)
                raro = next((v for v in frecuencias if frecuencias[v] < 2), None)
                if raro is None:
                    break
                buenos = [e for e in buenos if raro not in e]
            check(antes-len(buenos) <= len(C), "coste de la poda")
            cuenta["escenarios"] += 1
            cuenta["con_núcleo"] += bool(buenos)
    check(len(activas) == 4 and cuenta["con_núcleo"] > 0, "casos no ejercitados")
    for e, w in pesos.items():
        check(suma[e] == total*w/8, "marca y retención", e)
        fijos = sum(v+1 for v in e)
        media = R(55+fijos, 2)
        varianza = sum(R((v+1)**2, 4) for v in vertices-set(e))
        check(masa1[e] == media*suma[e] and masa2[e] == (media**2+varianza)*suma[e],
               "momentos con la terna fijada", e)
        for par in pares[e]:
            resto = sum(pesos[g] for g in pesos if g != e and par in pares[g])
            check(2*vecinos[e, par] == suma[e]*resto, "tercer primo", e, par)
            cuenta["condicionales"] += 1


def traslados(cuenta):
    # Parámetros auxiliares. La masa de esta banda finita no se usa como asíntota.
    P = (17, 19, 23, 29, 31, 37)
    n, H, alfa = 6000, 1501, R(2, 5)
    check(2*H < n < P[0]*P[1]*P[2] and max(P)**2 < H, "perfil de control")
    origen = {p: 1 + max(i-3, 0)*17*19 for i, p in enumerate(P)}
    rotacion = {p: (i*i + 3*i + 2) % p for i, p in enumerate(P)}
    m = {p: int(alfa*p) for p in P}
    theta = {p: R(m[p], p) for p in P}
    filas = [tuple(p for p in P if (y-origen[p]) % p == 0) for y in range(1, n-2*H+1)]
    filas = [s for s in filas if len(s) >= 3]
    check(sum({17, 19} <= set(s) for s in filas) >= 3, "pareja concentrada")
    ternas = {e: R(3, len(s)) for s in filas for e in combinations(s, 3)}
    check(sum(ternas.values()) == sum(B(len(s)) for s in filas), "pesos distintos")
    masa_centrada = sum(theta[p]/p for p in P)
    varianza = R(0)
    suma, cuadrados, cruces = Counter(), Counter(), Counter()
    perdidas = 0
    for h in range(2*H-1):
        densidad = H-abs(h-H+1)
        z = {p: (origen[p]+h-rotacion[p]) % p for p in P}
        A = {p for p in P if z[p] < m[p]}
        varianza += densidad*(sum(R(1, p) for p in A)-masa_centrada)**2
        rivales = {p: {q for q in A if q < p and abs(z[p]-z[q]) < 3} for p in A}
        C = {p for p in A if not rivales[p]}
        for fila in filas:
            grado = len(set(fila) & C)
            ancladas = sum({fila[0], q, r} <= C for q, r in combinations(fila[1:], 2))
            check(ancladas == (B(grado) if fila[0] in C else 0), "ancla perdida")
            perdidas += int(fila[0] not in C and grado >= 3)
        # Cada valor es tres veces la prueba, incluidas las fraccionarias G_p.
        pruebas = {}
        for p in A:
            g = min(3, len(rivales[p]))
            pruebas["G", p, 0] = g
            for q in A-{p}:
                pruebas["F", p, q] = 3
                pruebas["Y", p, q] = 3*int(abs(z[p]-z[q]) < 3)
                pruebas["GF", p, q] = g
        for clave, v in pruebas.items():
            suma[clave] += densidad*v
            cuadrados[clave] += densidad*v*v
            for r in A:
                cruces[clave, r] += densidad*v
        cuenta["traslados"] += 1
    check(perdidas > 0, "ningún ancla eliminada")
    cuenta["sin_ancla"] = perdidas
    D = 3*H*H
    norma = (1 + R(3*max(P)**2, H))*alfa
    check(varianza <= norma*H**2*sum(R(1, p*p) for p in P), "criba de masa")
    errores, limites = {}, {}
    claves = [("G", p, 0) for p in P]
    for p, q in permutations(P, 2):
        oferta = R(suma["F", p, q], D)
        check(abs(oferta-theta[p]*theta[q]) <= R(m[p]*m[q], H), "resto chino")
        malas = sum(abs(i-j) < 3 for i in range(m[p]) for j in range(m[q]))
        check(R(suma["Y", p, q], D) <= malas*(R(1, p*q)+R(1, H)), "colisión interna")
        claves.extend((tipo, p, q) for tipo in ("F", "Y", "GF"))
    for p in P:
        check(3*suma["G", p, 0] <= sum(suma["Y", p, q] for q in P if q < p),
               "competidores externos", p)
    for clave in claves:
        for r in P:
            errores[clave, r] = R(cruces[clave, r]-theta[r]*suma[clave], D)
        limites[clave] = norma*R(cuadrados[clave], 3*D)
        check(sum(errores[clave, r]**2 for r in P) <= limites[clave], "criba", clave)
        cuenta["cribas"] += 1
    for tipo in ("F", "Y", "GF"):
        for orden in permutations(range(3)):
            aristas = {tuple(e[j] for j in orden): w for e, w in ternas.items()}
            d = Counter()
            err = R(0)
            for (p, q, r), w in aristas.items():
                err += w*abs(errores[(tipo, p, q), r])
                d[p, q] += w
            check(err**2 <= sum(w*w for w in aristas.values()) *
                   sum(limites[tipo, p, q] for p, q in d), "primera sustitución")
            if tipo == "GF":
                err = sum(w*abs(errores[("G", p, 0), q]) for (p, q), w in d.items())
                check(err**2 <= sum(w*w for w in d.values()) *
                       sum(limites["G", p, 0] for p in P), "segunda sustitución")
            cuenta["órdenes"] += 1


def modos(cuenta):
    # Reconstruir todos los (q,r) desde los divisores, incluidos los negativos.
    P = {7, 11, 13, 17, 19}
    inversa = defaultdict(set)
    for p, q, r in permutations(sorted(P), 3):
        d = p*q*r
        for a, b, c in product((-3, -1, 1, 3), repeat=3):
            s = a*q*r + b*p*r + c*p*q
            l = (2*s+d)//(2*d)
            j = s-l*d
            check(abs(l) <= 1 and 2*abs(j) < d and gcd(j, d) == 1, "numerador")
            inversa[a, b, c, p, l, j].add((q, r))
            cuenta["modos"] += 1
    check({k[-2] for k in inversa} == {-1, 0, 1} and min(abs(k[-1]) for k in inversa) == 1,
           "casos del entero próximo")
    # Acotar el núcleo por la suma sobre j sin suponer inyectividad de la factorización.
    umbral, H = 45000, 4001
    sumas = Counter()
    for (a, b, c, p, l, j), pares in inversa.items():
        for q, r in pares:
            if p < q < r and q**3*r <= umbral:
                check(p*q*r <= R(umbral, p), "par de primos mayores")
                sumas[a, b, c] += min(1, R(p*q*r, H*j)**2)
    multiplicidad = max(map(len, inversa.values()))
    cota = 12*multiplicidad*R(umbral, H)*sum(R(1, p) for p in P)
    check(len(sumas) == 64 and 0 < max(sumas.values()) <= cota, "sumas del núcleo")
    for (a, b, c, p, l, j), esperados in inversa.items():
        A = a-l*p
        u = A*j+b*c*p*p
        check(u % p and A, "factor nulo")
        divisores = set()
        for d in range(1, isqrt(abs(u))+1):
            if u % d == 0:
                divisores.update((d, -d, u//d, -u//d))
        candidatos = set()
        for x in divisores:
            q, resto_q = divmod(x-b*p, A)
            r, resto_r = divmod(u//x-c*p, A)
            if not resto_q and not resto_r and q in P and r in P and len({p, q, r}) == 3:
                if 2*abs(j) < p*q*r:
                    candidatos.add((q, r))
        check(candidatos == esperados, "inversa de la factorización")
        cuenta["inversas"] += 1


def criba_de_intervalo(cuenta):
    # Solo para la ampliación sobre separación reforzada del dictamen.
    for z in (4, 9, 15, 25):
        indices = range(1, z+1)
        mu = {1: 1}
        for j in range(2, z+1):
            mu[j] = -sum(mu[i] for i in range(1, j) if j % i == 0)
        phi = {r: sum(gcd(i, r) == 1 for i in range(1, r+1)) for r in indices}
        G = sum(R(mu[r]**2, phi[r]) for r in indices)
        y = {r: R(mu[r], phi[r])/G for r in indices}
        coef = {d: d*sum(mu[r//d]*y[r] for r in range(d, z+1, d)) for d in indices}
        check(coef[1] == 1 and all(abs(coef[d]) <= d for d in indices), "pesos de criba")
        forma = sum(coef[d]*coef[e]*gcd(d, e)/(d*e) for d in indices for e in indices)
        check(forma == 1/G and 4*G >= sum(R(1, j) for j in indices), "forma cuadrática")
        for inicio in (50, 193, 1100):
            tramo = range(inicio, inicio+231)
            cota = sum(sum(coef[d] for d in indices if j % d == 0)**2 for j in tramo)
            primos = sum(all(j % d for d in range(2, isqrt(j)+1)) for j in tramo)
            check(primos <= cota and abs(cota-len(tramo)/G) <= sum(map(abs, coef.values()))**2,
                   "criba de intervalo")
            cuenta["intervalos"] += 1


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    J = frontera(parser.parse_args().self_test)
    cuenta = Counter()
    for ensayo in (margenes, poda, traslados, modos, criba_de_intervalo):
        ensayo(cuenta)
    print(f"CONTROL_OK J={J}", *(f"{nombre}={valor}" for nombre, valor in cuenta.items()))


if __name__ == "__main__":
    main()
