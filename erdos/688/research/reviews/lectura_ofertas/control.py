"""B-280. Pruebas independientes en dominios finitos y aritmética exacta."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt, prod
import sys


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def primos(a, b):
    return [p for p in range(a + 1, b + 1) if p >= 2 and
            all(p % t for t in range(2, isqrt(p) + 1))]


def fila(n, q, z):
    return range((z - 1) % q + 1, n + 1, q)


def representante(p, z, q, y):
    x = z + p * ((y - z) * pow(p, -1, q) % q)
    return (x - 1) % (p * q) + 1


def marcas():
    """Reconstruye la truncación de B-253 por filas, también en el borde cero."""
    u = 100
    ps = primos(u, 2 * u)
    n = ps[0] * ps[1]
    k = (n - 1) // u**2 + 1
    etiquetas = {p: n if i < 10 else 1 if i < 19 else 0 for i, p in enumerate(ps)}
    aciertos = Counter(x for p in ps for x in fila(n, p, etiquetas[p]))
    total = sum(d * (d - 1) * min(max(0, d - 2), 2 * k) for d in aciertos.values())
    bruto = sum(d * (d - 1) * (d - 2) for d in aciertos.values())
    exigir(n < u**3 and k == 2 and aciertos[n] == 10 and bruto > total, "recorte")
    marcas_filas = negativas = 0
    for p, q in combinations(ps, 2):
        modulo = p * q
        z = representante(p, etiquetas[p], q, etiquetas[q])
        if [p, q] == ps[:2]:
            exigir(z == n == modulo, "representante de cero", z)
        usados = set()
        for t, x in enumerate(fila(n, modulo, z)):
            otros = [r for r in ps if r not in (p, q) and (x - etiquetas[r]) % r == 0]
            exigir(t < k and len(otros) == aciertos[x] - 2, "fila", p, q, t, x)
            for r in otros[:2 * k]:
                exigir(r not in usados, "marca repetida", r)
                usados.add(r)
                for j in range(k):
                    exigir(z + j * modulo + (t - j) * modulo == x, "traslado", j)
                    negativas += t < j
        marcas_filas += len(usados)
    exigir(2 * marcas_filas == total and negativas > 0 and
           total**2 <= 24**2 * len(ps)**5 * k, "marcas", total, marcas_filas)
    return n, k, bruto, total, negativas


N = 30000
S = (3, 5, 17)
P = primos(28, 173)
Q = primos(1300, 1367)
X = (1, 1 + 15 * Q[-1], 16)
RHO = F(947, 1000)
ALFA = F(1, 5)


def listas():
    """Listas completas a partir de dos uniones. La puntuación precede al borrado."""
    exigir(max(P)**2 < N < min(P) * min(Q) and min(Q)**2 > N, "escalas")
    d = Counter(x for p in S for x in fila(N, p, 1))
    residuos = list(fila(N, Q[0], 2))
    residuos.extend([1] * (len(P) - len(residuos)))
    e = Counter(x for p, z in zip(P, residuos) for x in fila(N, p, z))
    A, B, opciones = {}, {}, {}
    union_p, union_s = set(e), set(d)
    visitas = 0
    for q in Q:
        p_sitios = Counter(x % q for x in e)
        s_sitios = Counter(x % q for x in d)
        A[q] = {z for z in range(q) if p_sitios[z] * q <= RHO * N}
        B[q] = {z for z in A[q] if s_sitios[z] * q <= RHO**10 * N}
        for z in range(q):
            c = set(fila(N, q, z))
            exigir((z in A[q]) == (len(c & union_p) * q <= RHO * N) and
                   (z in B[q]) == (z in A[q] and len(c & union_s) * q <= RHO**10 * N),
                   "clasificación", q, z)
            visitas += 1
        exigir(all(x % q in B[q] for x in X[:2]), "opciones de la ley", q)
        # Una clase queda identificada en X por la máscara de sus visitas conservadas.
        opciones[q] = Counter(tuple(int(x % q == z and (q, x) not in
                                        {(Q[0], X[0]), (Q[1], X[1])}) for x in X)
                               for z in B[q])
        exigir(sum(opciones[q].values()) == len(B[q]), "compresión", q)
    q = Q[0]
    exigir(2 not in A[q] and (len(fila(N, q, 2)) - 3) * q <= RHO * N,
           "una prueba tras el borrado cambiaría la lista")
    exigir(any(A[q] - B[q] for q in Q) and any(len(A[q]) < q for q in Q),
           "las dos pruebas deben descartar opciones")
    exigir(tuple(d[x] for x in X) == (3, 2, 2) and e[X[0]] > 1 and e[X[1]] == 0,
           "grados bajos", X)
    return A, B, d, e, opciones, (visitas, sum(len(A[q]) for q in Q),
                                   sum(len(B[q]) for q in Q))


def ley(A, B, d, e, negativo):
    """Dos clases de peso positivo en cada lista. Opción ausente, primera o segunda."""
    F0 = Q[:-1]
    clases = {}
    pesos = {}
    for i, q in enumerate(F0):
        pesos[q] = (F(i + 1, 8), F(7 - i, 8))
        for j, x in enumerate(X[:2]):
            clases[q, j] = set(fila(N, q, x))
            if i == j:
                clases[q, j].discard(x)
    Z = Counter()
    for (q, j), sitios in clases.items():
        for x in sitios:
            Z[x] += pesos[q][j]
    H = {3, 5}
    W = {x for x in Z if x not in H and min(d[x], Z[x]) >= RHO**-9 and
         sum(x % q in A[q] for q in Q) <= len(Q)}
    exigir(W == set(X[:2]), "sitios de la ley", W)
    omega = {x: 1 if e[x] >= RHO**-9 else RHO for x in W}
    previsto = F(0)
    for x in W:
        z = [sum(pesos[q][j] for j in (0, 1) if x in clases[q, j]) for q in F0]
        exigir(sum(z) == Z[x] and max(z) <= 1, "probabilidades", x)
        # Mutación deliberada. Tratar como indicador la probabilidad fraccionaria Z_q.
        diagonal = sum(z) if negativo else sum(t**2 for t in z)
        previsto += omega[x] * ALFA**2 * (Z[x]**2 - diagonal) / 2
    observada = exacta = masa = F(0)
    conjunta = Counter()
    for eleccion in product((-1, 0, 1), repeat=len(F0)):
        prob = prod(1 - ALFA if j < 0 else ALFA * pesos[q][j]
                    for q, j in zip(F0, eleccion))
        masa += prob
        grados = tuple(sum(j >= 0 and x in clases[q, j]
                           for q, j in zip(F0, eleccion)) for x in X[:2])
        conjunta[tuple(g == 2 for g in grados)] += prob
        for x, g in zip(X, grados):
            observada += prob * omega[x] * comb(g, 2)
            exacta += prob * omega[x] * (g == 2)
    exigir(observada == previsto, "diagonal por primo", previsto, observada)
    exigir(masa == 1 and 0 < (1 - ALFA * max(Z.values())) * observada <= exacta < observada,
           "coste de terceras filas", masa, exacta, observada)
    marginales = [sum(p for estado, p in conjunta.items() if estado[i]) for i in (0, 1)]
    exigir(conjunta[True, True] != prod(marginales), "la opción no está congelada")
    exigir(all(x % Q[-1] in B[Q[-1]] for x in X[:2]), "consulta de dos sitios")
    return 3**len(F0), str(observada), str(exacta)


def intercambios(opciones, d):
    """Un óptimo por cambios individuales. Incluye la fila que toca ambos sitios."""
    bloques = (Q[:3], Q[3:])
    f = {Q[1]: 0, Q[2]: 0, Q[3]: 0, Q[4]: 1, Q[5]: 1}
    y = tuple(Counter(f.values())[j] for j in range(3))
    c = F(3, 2)
    k = tuple(min(v for v in range(1, 10) if v >= RHO**-9 and v**2 >= c * d[x]) for x in X)
    exigir(y == (3, 2, 0) and k == (3, 2, 2), "techos", y, k)

    def valor(grados):
        return sum(d[x] * min(limite, v) for x, limite, v in zip(X, k, grados))

    inicial = valor(y)
    cambios = iguales = fallos_estricto = ganancias = 0
    for bloque in bloques:
        elegidos = [r for r in bloque if r in f]
        costes = {r: d[X[f[r]]] for r in elegidos}
        suma = 0
        for q in bloque:
            mejor = 0
            for mascara, multiplicidad in opciones[q].items():
                gana = sum(d[x] for x, b, v, lim in zip(X, mascara, y, k) if b and v < lim)
                mejor = max(mejor, gana)
                for r in ([q] if q in f else elegidos):
                    u = f[r]
                    exigir(tuple(int(u == j) for j in range(3)) in opciones[r], "opción", r)
                    quitado = tuple(v - (i == u) for i, v in enumerate(y))
                    final = tuple(v + b for v, b in zip(quitado, mascara))
                    exigir(inicial - valor(quitado) == costes[r] and
                           gana - costes[r] <= valor(final) - inicial <= 0, "cambio", q, r, mascara)
                    cambios += multiplicidad
                    iguales += (q == r) * multiplicidad
                    ganancias += (gana > 0) * multiplicidad
                    fallos_estricto += (gana > costes[r] * (y[u] < k[u])) * multiplicidad
            suma += mejor
        exigir(suma * len(elegidos) <= len(bloque) * sum(costes.values()), "media del bloque")
    exigir(min(iguales, ganancias, fallos_estricto) > 0, "frontera del intercambio")
    # El testigo local no necesita ser óptimo frente a dos cambios coordinados.
    exigir((1, 1, 0) in opciones[Q[-1]] and (0, 0, 1) in opciones[Q[4]] and
           valor((3, 2, 1)) > inicial, "dos cambios")
    return f, (cambios, iguales, ganancias, fallos_estricto)


def monedas(f, d):
    """La clase se congela antes de muestrear. Las dos monedas son independientes."""
    q = Q[-1]
    etiquetas = sorted(f)
    filas = {r: set(fila(N, r, X[f[r]])) for r in f}
    for r in f:
        exigir(filas[r].intersection(fila(N, q, 1)) == {X[f[r]]}, "contacto", r)
    y = [sum(x in sitios for sitios in filas.values()) for x in X[:2]]
    reserva = [F(3 * d[x], 2 * v**2) for x, v in zip(X, y)]
    aceptar = [(1 + p) / 2 for p in reserva]
    exigir(reserva == [F(1, 2), F(3, 4)] and
           sum(p * v * (v - 1) for p, v in zip(aceptar, y)) == F(25, 4), "interpolación")
    dist = Counter()
    anulados = 0
    for bits in product((False, True), repeat=len(f)):
        T = [r for r, b in zip(etiquetas, bits) if b]
        pt = ALFA**len(T) * (1 - ALFA)**(len(f) - len(T))
        cuenta = Counter(x for r in T for x in filas[r])
        dobles = {x for x, v in cuenta.items() if v == 2}
        # Con borrados posteriores se podría matar todo el conjunto de sitios dobles.
        for r in T:
            exigir(len(dobles & filas[r]) <= len(T) - 1, "coste del borrado posterior")
        anulados += len(dobles)
        for caras in product((False, True), repeat=2):
            prob = pt * prod(p if b else 1 - p for p, b in zip(aceptar, caras))
            dist[tuple(b and x in dobles for x, b in zip(X, caras))] += prob
    m = [sum(p for estado, p in dist.items() if estado[j]) for j in range(2)]
    exigir(sum(dist.values()) == 1 and dist[True, True] == prod(m) > 0, "independencia", m)
    for j in range(2):
        v = y[j]
        exigir(m[j] == aceptar[j] * comb(v, 2) * ALFA**2 * (1 - ALFA)**(v - 2) and
               m[j] >= reserva[j] * comb(v, 2) * ALFA**2 * (1 - ALFA)**max(y),
               "cuota por sitio", j)
    return tuple(map(str, m)), str(prod(m)), anulados


def media(B):
    """Prueba roja en dos sitios. El máximo usa la lista y la media recorre q residuos."""
    rojos = {Q[1]: X[0], Q[4]: X[1]}
    f = {x: sum((x - z) % q == 0 for q, z in rojos.items()) for x in X[:2]}
    exigir(list(f.values()) == [1, 1], "función roja")
    umbral = F(1, 25)
    promedio = F(sum(f.values()), N)
    mu = energia = F(0)
    azules = 0
    for q in Q:
        niveles = Counter()
        for x, v in f.items():
            niveles[x % q] += v
        aptas = {z for z in range(q) if F(q * niveles[z], N) - promedio >= umbral}
        mu += F(len(aptas), q)
        azules += q not in rojos and bool(B[q] & aptas)
        hist = sum(F((q * niveles[z] - sum(f.values()))**2, q * N**2) for z in range(q))
        pares = sum((q * int((x - y) % q == 0) - 1) * u * v
                    for x, u in f.items() for y, v in f.items())
        exigir(hist == F(pares, N**2), "histograma y pares", q)
        energia += hist
    exigir(mu * umbral**2 <= energia <= F((max(Q)**2 + 13 * N) * 2, N**2) and
           azules == len(Q) - 2 and azules > 500 * mu > 0, "media y máximo", azules, mu)
    return azules, str(mu), str(energia)


def energia_inversos():
    """Reconstrucción de todas las parejas por factorización, incluso D > raíz."""
    total = casos = 0
    for p, D in ((43, 3), (71, 8), (251, 16)):
        exigir(4 * D < p and D**1000 <= p**503, "escala", p, D)
        inv = {d: pow(d, -1, p) for d in range(1, 2 * D + 1)}
        ref = Counter((ix + iy) % p for ix in inv.values() for iy in inv.values())
        reconstruida = Counter()
        for h in range(1, p):
            V = isqrt(p // D)
            c = pow(h, -1, p)
            v = min(range(1, V + 1), key=lambda k: min(k * c % p, -k * c % p))
            u = (v * c + p // 2) % p - p // 2
            exigir(0 < u**2 <= p * D, "aproximación", p, h, v, u)
            J = isqrt(64 * D**3 // p)
            for j in range(-J, J + 1):
                m = u**2 + v * j * p
                exigir(m % p, "producto nulo")
                div = set()
                for z in range(1, isqrt(abs(m)) + 1):
                    if m % z == 0:
                        div.update((z, -z, m // z, -m // z))
                for z in div:
                    x, r = divmod(z + u, v)
                    y, s = divmod(m // z + u, v)
                    if not r and not s and x in inv and y in inv:
                        reconstruida[h] += 1
                        casos += j != 0
        exigir(ref == reconstruida, "energía por factores", p, D)
        total += sum(v**2 for v in ref.values())
    exigir(casos > 0 and 16**2 > 251, "extensión")
    return total, casos


def vaughan():
    """Agrupa los coeficientes de log r por progresión y por inverso, con múltiplos omitidos."""
    ensayos = superiores = 0
    for p, n in ((193, 199), (251, 257)):
        exigir(p < n and n**500 <= p**503, "longitud ampliada")
        ps = primos(1, n)
        potencia = {}
        mu = [1] * (n + 1)
        log = [Counter() for _ in range(n + 1)]
        for r in ps:
            for j in range(r, n + 1, r):
                mu[j] *= -1
                if j % (r * r) == 0:
                    mu[j] = 0
            d = r
            while d <= n:
                potencia[d] = r
                for j in range(d, n + 1, d):
                    log[j][r] += 1
                d *= r
        for t, U, V in ((1, 2, 1), (3, 5, 2), (4, 9, 3)):
            suma, referencia = Counter(), Counter()

            def agregar(j, r, k):
                if j % p:
                    suma[j % t, pow(j, -1, p), r] += k

            for j, r in potencia.items():
                if j % p:
                    referencia[j % t, pow(j, -1, p), r] += 1
                    superiores += j > p
                if j <= V:
                    agregar(j, r, 1)
            for d in range(1, U + 1):
                for a in range(1, n // d + 1):
                    for r, k in log[a].items():
                        agregar(d * a, r, mu[d] * k)
                for e, r in potencia.items():
                    if e <= V:
                        for j in range(d * e, n + 1, d * e):
                            agregar(j, r, -mu[d])
            cola = Counter()
            for d in range(U + 1, n + 1):
                for j in range(d, n + 1, d):
                    cola[j] += mu[d]
            for a, valor in cola.items():
                for e, r in potencia.items():
                    if V < e <= n // a:
                        agregar(a * e, r, valor)
            exigir(suma == referencia, "convolución en progresiones", p, t)
            ensayos += len(referencia)
    exigir(superiores > 0, "primos por encima del módulo")
    return ensayos, superiores


def centros_y_pares():
    """Una prohibición común frente a centros de grupos. Se comprueba cada pareja."""
    n = 10**6
    qs = primos(1468, 1493)
    centros = (17, 89, 101)
    a = qs[0]**2 - n // 4
    exigir(min(qs)**2 > 2 * n and len(qs) == 6 and n < a < 2 * n, "centros")
    etiquetas = {q: centros[i // 2] for i, q in enumerate(qs)}
    fijas, reserva = {}, {}
    for q, r in combinations(qs, 2):
        x = representante(q, -a, r, -a)
        exigir(1 <= x <= n and x == q * r - a and x not in fijas and
               sum((x + a) % u == 0 for u in qs) == 2, "productos", q, r, x)
        fijas[x] = q, r
        y = representante(q, -etiquetas[q], r, -etiquetas[r])
        if y <= n:
            exigir(etiquetas[q] != etiquetas[r] and y not in reserva and
                   sum((y + etiquetas[u]) % u == 0 for u in qs) == 2, "pares", q, r)
            reserva[y] = q, r
    exigir(all((x + a) % (q * r) == 0 for x, (q, r) in fijas.items()), "raíz común")
    exigir(all((y + h) % (q * r) for y, (q, r) in reserva.items() for h in centros),
           "raíz de un grupo")
    cuentas = []
    for y, (q, r) in reserva.items():
        # X^2+c es irreducible sobre los racionales porque c>0.
        c = representante(q, -etiquetas[q]**2, r, -etiquetas[r]**2)
        malas = {u for u in qs if (etiquetas[u]**2 + c) % u == 0}
        prohibidas = {x for x, (v, w) in reserva.items() if (x**2 + c) % (v * w) == 0}
        exigir(y in prohibidas and prohibidas ==
               {x for x, (v, w) in reserva.items() if v in malas and w in malas},
               "prohibición posterior", y, c)
        cuentas.append(len(prohibidas))
    exigir(cuentas and max(cuentas) < len(reserva), "dispersión")
    return len(fijas), len(reserva), sum(cuentas)


def tramos():
    """Suma exacta de incidencias parciales en (20). Se admiten centros fuera de I."""
    n, t = 1500, 3
    ps, qs = primos(22, 38), primos(70, 179)
    bajas = {p: (p * p // 5 + 2) % p for p in ps}
    D = Counter(x for p, z in bajas.items() for x in fila(n, p, z))
    perdida = sum(D.values()) - len(D)
    centros = (-2001, -bajas[23], 0, 77, 2350)
    coste = ensayos = pasos = 0
    for A in centros:
        parciales = [p for p in ps if (bajas[p] + A) % p]
        for q in qs:
            sitios = fila(n, q, -A)
            bruto = 0
            for p in parciales:
                izq, der = (q + A) // q, (n + A) // q
                j0 = (bajas[p] + A) * pow(q, -1, p) % p
                cantidad = (der - j0) // p - (izq - 1 - j0) // p
                exigir(cantidad == sum(x % p == bajas[p] for x in sitios) <= 1,
                       "índice desplazado", A, p, q)
                bruto += cantidad
                ensayos += 1
            coste += max(bruto - sum(x in D for x in sitios), 0)
        for h in range(t):
            bloque = [q for q in qs if q % t == h]
            for i in range(0, len(bloque), 3):
                for p in parciales:
                    for q in bloque[i:i + 3]:
                        k = (q - h) // t
                        desplazado = (k + h * pow(t, -1, p)) % p
                        exigir(pow(q, -1, p) == pow(t, -1, p) * pow(desplazado, -1, p) % p,
                               "inversión por tramos")
                        pasos += 1
    exigir(0 < coste <= 2 * len(centros) * perdida and pasos == ensayos, "coste conjunto", coste)
    return ensayos, coste, perdida


def escalas():
    """Todos los exponentes se introducen como decimales racionales."""
    a, b = F(".501"), F(".502")
    h, kappa = 1 - b, 2 * b - 1
    alta, baja = F(".0576"), F(".0535")
    cola = (baja - alta + kappa) / 2
    holder = (2 * baja + 3 * kappa - F(".120")) / 6
    exigir(kappa * 2 - 2 * F(".064") == -F(".120") and
           max(cola, holder, alta - F(".061")) < 0 and
           alta < F(".05775") < F(".060") - kappa / 2, "cortes")
    alfa, prefijo, palabra = -h / 2, a - h / 2, b - h / 2
    exigir(3 * prefijo < 3 * palabra < 2 * b and alfa + F(".064") < 0 and
           2 * prefijo > b and a / 2 + alfa > 0 and
           1 - a + a + 2 * alfa == b and a < b, "muestreo y prohibiciones")
    tipo_i = 2 * F(".110") + F(".75")
    tipo_ii = (4 - F(".110")) / 4
    ampliada = tipo_ii + 3 * F(".006") / 4
    exigir(tipo_i < tipo_ii < F(".975") and ampliada < F(".980") and
           F(".005") + b * F(".975") < h, "suma sobre primos")
    u, v = F(".4992"), F(".4998")
    dual = F(".005") - h + F(".980") * v
    tramos_libres = 1 - F("1.980") * v
    exigir(F("1.006") * u > b and dual < b - v - F(".005") and
           tramos_libres > F(".010") == F(".005") + 2 * F(".0025"), "tramos")
    adelgazamiento = alfa + h - palabra
    vecino = adelgazamiento + palabra
    umbral = vecino - h
    media_roja = vecino + palabra - 1
    perdida_criba = kappa + media_roja - 2 * umbral
    exigir(adelgazamiento < 0 and vecino == b - palabra and
           perdida_criba < vecino < palabra and 2 * palabra > b and
           2 * h > F(".880") and h < b, "muestra roja")
    exigir(2 * F(1, 368)**2 < F(1, 502) and F(1000, 502) > F("1.9"), "constantes")
    return tuple(str(x) for x in (cola, holder, tipo_ii, ampliada, dual,
                                   tramos_libres, perdida_criba, palabra - perdida_criba))


def main():
    exigir(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    A, B, d, e, opciones, tamanos = listas()
    prueba = ley(A, B, d, e, len(sys.argv) > 1)
    f, cambios = intercambios(opciones, d)
    print("CONTROL_OK", "recorte", marcas(), "listas", tamanos, "ley", prueba,
          "cambios", cambios, "monedas", monedas(f, d), "media", media(B),
          "inversos", energia_inversos(), "progresiones", vaughan(),
          "prohibiciones", centros_y_pares(), "tramos", tramos(), "escalas", escalas())


if __name__ == "__main__":
    main()
