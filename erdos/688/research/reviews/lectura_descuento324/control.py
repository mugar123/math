"""Cálculos exactos independientes de la revisión B-324, sin leer el paquete."""
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, permutations, product
from math import gcd, isqrt, lcm, prod


class Fallo(ValueError):
    """Una propiedad matemática falló en una instancia."""


def exige(prueba, *datos):
    if not prueba:
        raise Fallo(" ".join(map(str, datos)))


def primos(n):
    tabla = bytearray(b"\x01") * (n + 1)
    for p in range(2, isqrt(n) + 1):
        if tabla[p]:
            tabla[p*p::p] = bytes((n - p*p) // p + 1)
    return [p for p in range(2, n + 1) if tabla[p]]


@cache
def phi(n):
    return sum(gcd(i, n) == 1 for i in range(n))


def descuento(cambio, extenso):
    # Existencia de clases que arrancan en p, y encuentros de tres o cuatro filas.
    cuenta = 0
    ps = (3, 5, 7, 11)
    listas = [range(p) if extenso else (0, 1, p-1) for p in ps]
    for residuos in product(*listas):
        a = dict(zip(ps, residuos))
        n = 115 + sum(residuos)
        gr = [sum(x % p == a[p] for p in ps) for x in range(1, n+1)]
        total = sum(v - 1 for v in gr if v)
        for orden in permutations(ps):
            retirados = 0
            for j, p in enumerate(orden):
                r = a[p] or p
                M = (n-r)//p + 1
                indices = set()
                for q in orden[:j]:
                    b = ((a[q]-r) * pow(p, -1, q) + (0 if cambio else 1)) % q
                    indices.update(range(b or q, M+1, q))
                retirados += len(indices)
            exige(total == retirados, "descuento", residuos, orden, total, retirados)
            cuenta += 1
    return cuenta


def densidades(cambio, extenso):
    # Descomponer la medida de y = 0 (mod g) por gcd(y,h), sin factorizar h.
    casos = incidencias = 0
    for G, L in ((1, 2), (2, 6), (3, 12), (4, 8), (6, 12), (8, 24), (9, 18)):
        for C, h in product(range(-G, G+1, 1 if extenso else G),
                            (-2, 3, -18, 30, 72, -140, 315)):
            perfil = Counter(gcd(y, h) for y in range((-C) % G, L*abs(h), G))
            for g in (i for i in range(1, abs(h)+1) if h % i == 0):
                H = h//g
                N = abs(H)
                while gcd(N, L) > 1:
                    N //= gcd(N, L)
                buenos = sum((g*z+C) % G == 0 and
                             (cambio or gcd(z, H, L) == 1) for z in range(L))
                pred = F(buenos * phi(N), L*g*N)
                exige(pred == F(perfil[g], L*abs(h)), "valoración", G, L, C, h, g, pred)
                # Fijar primero p y q. El segundo cofactor se fuerza módulo L.
                for p, q in ((1, 1), (-1, 1), (L-1, L+1)):
                    crudo = sum((p*A-q*B-H) % L == 0 and (g*p*A+C) % G == 0
                                and gcd(A, B, L) == 1
                                for A, B in product(range(L), repeat=2))
                    exige(buenos == crudo, "máscara", G, L, C, h, g, p, q)
                    incidencias += crudo
                # La máscara de A en una progresión incompleta de la variante A.
                e = 11
                if gcd(e, L*H) == 1:
                    largo = 335
                    cuenta = sum((g*5*a+C) % G == 0 and gcd(a, H) == 1
                                 for a in range(-88, -88+largo, e))
                    centro = F(largo*buenos*phi(N), e*L*N)
                    tau = sum(1 for d in range(1, abs(H)+1) if H % d == 0)
                    exige(abs(cuenta-centro) <= tau, "inclusión", cuenta, centro)
                casos += 1
    return casos, incidencias


def criba(cambio, extenso):
    # Cuadrado medio EXACTO en periodos completos, también fuera de la recta.
    muestras = 0
    for plano in (False, True):
        for L in (1, 2, 3, 6):
            if plano:
                l = 5 if not extenso else 7
                formas = [(1, 1, 0, 0)]
            else:
                l = 7 if not extenso else 11
                # p=p0+Bt, q=q0+At.
                formas = [(2, 3, 2, 1), (-1, 2, 1, 1), (1, 1, 1, -1), (1, 1, 0, 1)]
            for A, B, p0, q0 in formas:
                H = A*p0-B*q0
                t = [p for p in primos(l) if L % p]
                P = prod(t)
                if plano:
                    valores = Counter(gcd(P, (1+L*x)*(1+L*y))
                                      for x, y in product(range(P), repeat=2))
                    g = {p: F(2*p - (0 if cambio else 1), p*p) for p in t}
                else:
                    valores = Counter(gcd(P, (p0+B*L*x)*(q0+A*L*x)) for x in range(P))
                    g = {p: F(1 + int((A*B*H) % p != 0), p) for p in t}
                Z = sum(valores.values())
                for p in t:
                    n = sum(m for d, m in valores.items() if d % p == 0)
                    exige(F(n, Z) == g[p], "raíces", plano, L, p, F(n, Z), g[p])
                if max(g.values()) == 1:
                    exige(valores[1] == 0, "paridad", L, H)
                    continue
                ds = [d for d in range(1, 24) if P % d == 0]
                f = {d: [p for p in t if d % p == 0] for d in ds}
                h = {d: prod((g[p]/(1-g[p]) for p in f[d]), start=F(1)) for d in ds}
                J = sum(h.values())
                pesos = {d: sum(h[e] for e in ds if e % d == 0) *
                         prod((-1/g[p] for p in f[d]), start=F(1))/J for d in ds}
                media = sum(m*sum(v for d, v in pesos.items() if z % d == 0)**2
                            for z, m in valores.items())/Z
                exige(media == 1/J and F(valores[1], Z) <= media, "cuadrado", L, H)
                muestras += Z
    return muestras


def variacion(cambio, extenso):
    # Área del rectángulo cortado por la banda mediante dos funciones de reparto.
    def positivo(x):
        return max(0, x)

    def volumen(a, b, t):
        return (positivo(t)**2 - positivo(t-a)**2 - positivo(t-b)**2
                + positivo(t-a-b)**2) / 2

    total = ceros = 0
    for A, B, r, s in ((F(7), F(5), 5, 7), (F(-4, 3), F(2), 3, -2),
                       (F(31, 8), F(-7, 5), 4, -11), (F(-10, 3), F(-8, 3), 5, 6)):
        E = A*r-B*s
        for P, Q, h in product((0, 18), (0, 19, 25), (-231, -6, 7, 111, 301)):
            p0, q0 = 20, 33
            C = 4
            base = min(A*p0, A*(p0+P)) - max(B*q0, B*(q0+Q))
            area = (volumen(P*abs(A), Q*abs(B), h+C-base)
                    - volumen(P*abs(A), Q*abs(B), h-C-base)) / abs(A*B)
            puntos = []
            D = lcm(A.denominator, B.denominator)
            DA, DB = int(D*A), int(D*B)
            for p, q in product(range(p0, p0+P+1), range(q0, q0+Q+1)):
                if abs(DA*p-DB*q-D*h) <= C*D:
                    m = r*q-s*p
                    lado = E*p-B*m+(r*h if cambio else -r*h)
                    exige(abs(lado) <= C*r, "traslado", p, q, m, h, lado)
                    puntos.append((p, q))
            ancho = (abs(E)*P + 2*C*r) / abs(B)
            alto = min(F(P, r), F(Q, abs(s)))
            if E:
                alto = min(alto, 2*C/abs(E))
            for l in range(1, 13 if extenso else 6):
                occ = Counter((p % l, q % l) for p, q in puntos)
                for n in set(occ.values()) | ({0} if len(occ) < l*l else set()):
                    exige(abs(l*l*n-area) <= l*l+l*(ancho+2*alto), "sección", A, B, l, n)
                total += l*l
                ceros += (area == 0 and len(puntos) > 0) * l*l
    # Una dirección con R muy pequeño, m no nulo y E igual a cero.
    M, p, q, A = 100000, 1009, 1013, 60
    h, x = A*(p-q), A*p
    exige(p in primos(q) and q in primos(q) and M//4 < x < M and x-h == A*q,
          "dirección corta", p, q)
    exige(q*90 < M and q-p+h//A == 0, "excepción m", q-p, h)
    return total, ceros


def aproximaciones(cambio, extenso):
    # Reconstruir dos aproximantes a partir de direcciones con casi coincidencia.
    def acerca(x):
        return abs(x-round(x))

    n = 252 if extenso else 108
    delta = F(1, 1500)
    pasos = coincidencias = exactos = 0
    for d, e in ((3, 3), (2, 4), (5, 5), (3, 2)):
        for perturb in (F(0), delta/(3*n)):
            alpha = F(1, d)+perturb
            beta = F(1, e)-perturb
            D = lcm(alpha.denominator, beta.denominator, delta.denominator)
            A, B, limite = int(D*alpha), int(D*beta), int(D*delta)
            hits = [(i, j) for i in range(1, n+1) for j in range(-n, n+1) if j
                    and (A*i-B*j+limite) % D <= 2*limite]
            coincidencias += len(hits)
            for t, theta in enumerate((alpha, beta)):
                fibras = defaultdict(list)
                for par in hits:
                    fibras[par[1-t]].append(par[t])
                xs = max(fibras.values(), key=len)
                gap = min(y-x for x, y in zip(xs, xs[1:]))
                nu = acerca((1 if cambio else gap)*theta)
                exige(nu <= 2*delta, "dos aciertos", gap, nu)
                if nu:
                    cota = 8*n*delta+2*gap
                    exige(len(xs) <= cota+4*gap*delta/nu, "arcos", gap, nu)
                    if len(xs) >= 2*cota:
                        exige(nu/gap <= 8*delta/len(xs), "aproximación", theta, gap)
                        pasos += 1
                else:
                    exactos += 1
    exige(pasos and exactos, "ramas de aproximación")
    return coincidencias, pasos, exactos


def bloques(cambio, extenso):
    # Coste agregado de los levantamientos y las subdivisiones, últimos trozos incluidos.
    casos = comparados = comunes = 0
    P, ancho = 401, 27
    ps = [p for p in primos(2*P) if p >= P]
    for t, d in product((1, 4, 6, 9), (3, 5, 6, 8, 12)):
        L = lcm(t, d)
        u = 1 % t
        restos = [r for r in range(L) if gcd(r, L) == 1 and r % t == u]
        exige(len(restos)*phi(t) == phi(L), "levantamientos", t, d)
        for centro, n in product((F(-31, 7), F(911, 2)), (0, 27, 119, 398)):
            a = 1-d
            eta = F(1, 34)
            theta = F(a, d)+eta
            coste = F()
            for inicio in range(P, P+n+1, ancho):
                fin = min(inicio+ancho-1, P+n)
                for r in restos:
                    b = (a*r) % d
                    inferior = (centro+F(b, d)+eta*inicio)//1
                    superior = (centro+F(b, d)+eta*fin)//1
                    exige(0 <= superior-inferior <= 1, "oscilación", t, d)
                    for desv in ((-2, -1, 0, 1, 2) if extenso else (-1, 0, 1)):
                        opciones = [F(k+desv)+F(b if cambio else -b, d)
                                    for k in range(inferior, superior+1)]
                        coste += F(len(opciones)*ancho, phi(L))
                        for p in ps:
                            if inicio <= p <= fin and p % L == r:
                                z = (centro+theta*p)//1 + desv
                                exige(any((z-y).numerator % p == 0 for y in opciones),
                                      "centro", p, z, t, d, opciones)
                                comparados += 1
            exige(coste*phi(t) <= (10 if extenso else 6)*(n+ancho), "coste", t, d, n)
            casos += 1
        for e, v, w in product((2, 3, 6, 10), (5, 41), (7, 37)):
            X, Y = (v+1)*d-1, (w+1)*e-1
            g, b = gcd(X, Y), gcd(d, e)
            r, s = (d//b)*(Y//g), (e//b)*(X//g)
            exige(X*r*e == Y*s*d and gcd(r, s) == 1 and gcd(d*e, g) == 1,
                  "factorización", d, e, X, Y)
            comunes += b > 1
    return casos, comparados, comunes


def determinante(filas):
    # Diferencias sucesivas de Newton. Al finalizar quedan los coeficientes
    # de interpolación por prefijos, en la diagonal de las diferencias.
    valores = [F(y) for x, y in filas]
    for s in range(1, len(filas)):
        for i in range(len(filas)-1, s-1, -1):
            valores[i] = (valores[i]-valores[i-1]) / (filas[i][0]-filas[i-s][0])
    V = prod(y[0]-x[0] for x, y in combinations(filas, 2))
    return V*valores[-1]


def diferencias(cambio, extenso):
    total = anulados = separados = 0
    for k in range(1, 31 if extenso else 14):
        js = [i*i+i+3 for i in range(k+1)]
        Y = js[-1]-js[0]
        V = prod(j-i for i, j in combinations(js, 2))
        for h, raiz, signo in product((125, -78293141, 10**17), (10**5, 1337), (1, -1)):
            alpha = signo*F(raiz*7+2, 7)
            f = [-h/(j+alpha) for j in js]
            m = [round(x) for x in f]
            W = max(abs(x-y) for x, y in zip(f, m))
            d = determinante(list(zip(js, m)))
            prod_den = prod(j+(0 if cambio else alpha) for j in js)
            exacto = (-1)**(k+1)*F(h*V, prod_den)
            exige(d.denominator == 1 and determinante(list(zip(js, f))) == exacto,
                  "diferencias", k, h, alpha)
            error = (k+1)*Y**(k*(k-1)//2)*W
            exige(abs(d-exacto) <= error, "menores", k, d)
            if abs(exacto)+error < 1:
                exige(d == 0, "anulación", k, d)
                anulados += 1
            if d == 0:
                suma = sum(F(1, abs(prod(i-j for j in js if i != j))) for i in js)
                exige(abs(exacto/V) <= W*suma, "separación", k)
                separados += 1
            total += 1
    return total, anulados, separados


def exponente(cambio, extenso):
    for eta, ga, lam, xi, m, n in ((167, 0, 0, 0, 1, 54), (0, 0, 167, 0, 1, 54),
                                  (40, 40, 80, 5, 3, 148), (20, 70, 70, 5, 3, 208)):
        exige(168-max(2*xi, eta+xi)-ga-lam == m and
              410-2*(eta+6+lam)-10 == n and min(m, n) > 0, "holguras", eta, lam)
    total = 0
    for b in (F(59, 100), F(2, 3), F(9, 10), F(49, 50) if extenso else F(7, 8)):
        K = -(-4//(1-b))
        A = 5
        for k in range(1, K+1):
            B = A+20
            siguiente = (k+1)**2 * B + 1
            exige(siguiente > B*k*(k+1)//2 and siguiente > B*k*(k-1)//2 + 5,
                  "grados", b, k)
            exige((B-15)*k >= A+5, "densidad", k)
            A = siguiente
            total += 1
        exige((K+1)*(1-b)/2 - (1-b)/4 > 1, "altura", b, K)
    return total


def sumas(cambio, extenso):
    # Reparto (19) con su error finito y paso a sumas con un Z propio.
    M, p, d, h = 1321, 41, 9, 7
    xp = list(range(3, M+1, p))
    visitantes = [q for q in primos(201) if q > p][:len(xp)]
    ys = [list(range(x % q or q, M+1, q)) for x, q in zip(xp, visitantes)]
    J = len(ys)
    exige(J == len(xp) and all(set(y) & set(xp) == {x} for x, y in zip(xp, ys)),
          "visitas", J)
    total = casos = 0
    for s in ((8, 16, 21, 33, 41) if extenso else (21, 41)):
        seleccion = [[t for t in y if t != x and 3*t % p < s] for x, y in zip(xp, ys)]
        elegidos = set().union(*seleccion)
        alfa = sum(F(len(z), len(y)) for z, y in zip(seleccion, ys)) / J
        marcas = [set() for _ in range(d)]
        for t in elegidos:
            marcas[(d*t-1)//M].add(t % p)
        V = F(sum(map(len, marcas)), d*p)
        error = F()
        for j, b in enumerate(marcas):
            bits = [int(i in b) for i in range(p)]
            m, var = {}, 0
            for paso in range(1, p):
                vals = [p*sum(bits[(i+t*paso) % p] for t in range(h))-h*len(b)
                        for i in range(p)]
                m[paso] = max(map(abs, vals))
                var += sum(v*v for v in vals)
                exige(m[paso]**3 <= 16*p*sum(v*v for v in vals), "cubo", paso)
            esperado = p*h*(p if cambio else p-h)*len(b)*(p-len(b))
            exige(var == esperado, "sin reemplazo", len(b), var, esperado)
            for q, y in zip(visitantes, ys):
                l = sum(j*M < d*t <= (j+1)*M for t in y)
                e = (l//h)*m[q % p]+(l % h)*p
                error += (F(e, p*len(y))+abs(F(l, len(y))-F(1, d))*F(len(b), p))/J
        exige(alfa <= V+error, "reparto", alfa, V, error)
        activos = len(set().union(*marcas))
        for k, omitidos in product((-2, -1, 1, 2), (0, 1)):
            Z = xp[omitidos:]
            n = len({k*y+z for y in elegidos for z in Z})
            extremo = M-1-2*F(abs(k)*M, d)
            cota = abs(k)*M*V+activos*(extremo/p-d-2*(1+abs(k))*omitidos)
            exige(n >= cota, "sumas", k, n, cota)
            total += n
            casos += 1
    return casos, total


def adversario(cambio, extenso):
    # Una instancia de §6.4 en la franja real con J justo en el umbral.
    M, bloque, J = 2**30, 150, 2**11
    ps = [q for q in primos(212927) if q*q > 2**35 and q**10 <= 2**177]
    p = ps[0]
    b = p//2
    qs = [q for q in ps[1:] if cambio or (bloque-1)*(q-p) >= b][:J]
    n = (M-1)//p+1
    exige(len(qs) == J <= n and 2*(qs[-1]-p) < p and p*p > M, "parámetros", p, n)
    grupo = defaultdict(list)
    for i, q in enumerate(qs):
        x = 1+i*p
        y = x % q or q
        paso = q-p
        while y+(bloque-1)*q <= M:
            t = max(0, (b-y % p+paso-1)//paso)
            u = y+t*q
            exige(t < bloque and u % p >= b, "bloque", p, q, y, t)
            if extenso:
                exige(all((y+j*q) % p < b for j in range(t)), "primero", p, q)
            grupo[(u+1) % p].append((u+1)//p)
            y += bloque*q
    # Sumar X_p equivale a unir intervalos de n enteros sobre cada resto.
    cantidad = 0
    for r, inicios in grupo.items():
        exige((r-1) % p >= b, "prohibido", r)
        fin = -1
        for a in sorted(inicios):
            cantidad += max(0, a+n-max(a, fin))
            fin = a+n
    exige(cantidad <= (p-b)*((2*M)//p+1), "densidad", cantidad)
    return p, qs[0], qs[-1], sum(map(len, grupo.values())), len(grupo), cantidad


def diagonal(cambio, extenso):
    # Ejemplo del anexo A en el extremo 2b-a+eta+lambda=1.
    M, P, X, t = 2**24, 2**17, 2**14, 4
    ps = [q for q in primos(P+X) if q > P]
    clase = max(range(t), key=lambda r: sum(q % t == r for q in ps))
    qs = [q for q in ps if q % t == clase]
    resultado = []
    for R in ((3, 15, 105, 165) if extenso else (105,)):
        fibras = defaultdict(list)
        for q in qs:
            fibras[q % R].append(q)
        por_d = Counter(p-q for f in fibras.values() for q, p in combinations(f, 2))
        d, multiplicidad = por_d.most_common(1)[0]
        Z = len(qs)
        exige(2*sum(por_d.values())*phi(R) >= Z*(Z-phi(R)) and
              len(por_d)*t*R <= X and d % (t*R) == 0, "diferencias", R, d)
        u = M//(4*P)
        centro = (-1 if cambio else 1)*u*d
        disponibles = set(qs)
        retenidos = 0
        for p in qs:
            q = p-d
            if p not in disponibles or q not in disponibles:
                continue
            x = u*p
            exige(M//4 <= x <= M and x-centro == u*q >= M//4,
                  "centro diagonal", p, q, x, centro)
            disponibles.difference_update((p, q))
            retenidos += 1
        exige(2*retenidos >= multiplicidad, "parejas disjuntas", d)
        resultado.append((R, d, multiplicidad, retenidos))
    return clase, len(qs), resultado


def principal():
    args = sys.argv[1:]
    exige(args in ([], ["--completo"], ["--self-test"]), "opciones", args)
    pruebas = (descuento, densidades, criba, variacion, aproximaciones, bloques,
               diferencias, sumas, adversario, diagonal)
    if args == ["--self-test"]:
        rechazos = []
        for prueba in pruebas:
            try:
                prueba(True, False)
            except Fallo as error:
                rechazos.append(str(error))
            else:
                print("Mutación aceptada por", prueba.__name__)
                return 1
        print("VIOLATION:", " | ".join(rechazos))
        return 10
    datos = [f"{p.__name__} {p(False, bool(args))}" for p in (*pruebas, exponente)]
    print("CONTROL_OK", " ".join(datos))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(principal())
    except Fallo as error:
        print("VIOLATION:", error)
        sys.exit(10)
