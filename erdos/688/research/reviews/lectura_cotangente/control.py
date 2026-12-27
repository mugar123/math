"""B-285. Cálculo independiente con raíces explícitas y fases ciclotómicas."""
import sys
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def niveles(mutar):
    """Dos clases de período 2, con multiplicidades a,b y cotangente Y."""
    entradas = inversas = bordes = 0
    for a, b in product(range(1, 6), repeat=2):
        s = Q(a + b, 2)

        def c(t):
            return t / 2, -1 / (2 * t)

        def btotal(t):
            u, v = c(t)
            return a * (u * u + Q(1, 4)) + b * (v * v + Q(1, 4))

        def suma(t):
            u, v = c(t)
            return a * u + b * v

        for t in (Q(1), Q(1, 3), Q(3, 5), Q(2), Q(19)):
            y = suma(t)
            raices = (t, -b / (a * t))
            exigir(all(suma(r) == y for r in raices), "nivel", a, b, t)
            # Y=1 corresponde a los dos extremos 1/2 y 5/2.
            muestras = [(r, 1) for r in raices if r != 1]
            if t == 1:
                bordes += 1
                muestras.extend([(t, 1 if mutar else Q(1, 2))] * 2)
            for i, j in product(range(2), repeat=2):
                k = sum(peso * c(r)[i] * c(r)[j] / btotal(r) for r, peso in muestras)
                valor = k + s / (2 * (s * s + y * y))
                meta = Q(int(i == j), (a, b)[i])
                exigir(valor == meta, "extremos", a, b, t, i, j, valor, meta)
                entradas += 1
            for z in (Q(-13), Q(-2, 5), Q(7, 9), Q(5), Q(23)):
                if z in raices:
                    continue
                cotas = [(z * r + 1) / (r - z) / (2 * btotal(r)) for r in raices]
                exigir(1 / (suma(z) - y) == -y / (s * s + y * y) - sum(cotas),
                       "signo en la inversa", a, b, t, z)
                inversas += 1
            exigir(sum(1 / btotal(r) for r in raices) == 2 * s / (s * s + y * y),
                   "masa en la inversa", a, b, t)
    return entradas, inversas, bordes


# Q[ζ], ζ=e(1/36), Φ_36(X)=X^12-X^6+1.
def reducir(p):
    for k in range(len(p) - 1, 11, -1):
        p[k - 6] += p[k]
        p[k - 12] -= p[k]
    return tuple(p[:12])


def fase(t):
    k = 36 * t
    exigir(k == int(k), "fase ajena al cuerpo", t)
    p = [0] * 36
    p[int(k) % 36] = 1
    return reducir(p)


UNO = fase(0)
IM = fase(Q(1, 4))
CERO = (0,) * 12


def sumar(*vv):
    return tuple(map(sum, zip(CERO, *vv)))


def esc(a, v=UNO):
    return tuple(a * x for x in v)


@lru_cache(maxsize=4096)
def mul(a, b):
    p = [0] * 23
    for j, x in enumerate(a):
        if x:
            for k, y in enumerate(b):
                if y:
                    p[j + k] += x * y
    return reducir(p)


@lru_cache(maxsize=512)
def conj(a):
    return sumar(*(esc(x, fase(Q(-j, 36))) for j, x in enumerate(a) if x))


@lru_cache(maxsize=512)
def cot(p, x):
    d, b = p
    r = Q(x - b, d)
    h = r.denominator
    exigir(h > 1, "muestra en polo", p, x)
    inv = sumar(*(esc(Q(-k, h), fase(k * r)) for k in range(1, h)))
    exigir(mul(inv, sumar(UNO, esc(-1, fase(r)))) == UNO, "inversa geométrica")
    return mul(esc(Q(1, d), IM), sumar(UNO, esc(-2, inv)))


def seno(p, x, t):
    d, b = p
    return mul(fase(t * Q(x - b, d)), sumar(cot(p, x), esc(Q(-1, d), IM)))


def parcial(p, x, k):
    d, b = p
    return esc(Q(1, d), sumar(*(fase(Q(-l * (x - b), d)) for l in range(1, k + 1))))


def columna(p, x, theta):
    d, b = p
    k = int(d * theta)
    z = mul(fase(-theta * (x - b)), seno(p, x, d * theta - k))
    directo = sumar(cot(p, x), esc(Q(-1, d), IM), esc(-2, mul(IM, parcial(p, x, k))))
    exigir(z == directo, "piso de la fase", p, x, theta)
    return z


def muestras(r):
    for j in range(4):
        x = j + r
        if Q(1, 2) <= x <= Q(7, 2):
            yield x, Q(1, 2) if x in (Q(1, 2), Q(7, 2)) else 1


def fases():
    unidad = (1, 0)
    tercios = ((3, 0), (3, 1), (3, 2))
    pares = pruebas = 0
    for a, b in ((0, 1), (1, 1), (2, 3)):
        lista = (unidad,) * a + tercios * b
        m = a + b
        for num, factor in ((1, 4), (2, Q(4, 3)), (3, 1), (4, Q(4, 3)), (5, 4)):
            puntos = list(muestras(Q(num, 6)))
            for x, _ in puntos:
                den = sumar(*(sumar(mul(cot(p, x), cot(p, x)), esc(Q(1, p[0] ** 2)))
                              for p in lista))
                exigir(den == esc(m * factor), "derivada", a, b, x)
            # Un representante de cada columna, incluida la unidad de prueba.
            tipos = (unidad,) + tercios
            for theta in (Q(0), Q(1, 3), Q(1, 2), Q(2, 3), Q(5, 6)):
                datos = {(p, x): columna(p, x, theta) for p in tipos for x, _ in puntos}
                for p, q in product(tipos, repeat=2):
                    comun = sum((j - p[1]) % p[0] == (j - q[1]) % q[0] == 0
                                for j in range(3))
                    meta = esc(comun * factor)  # B = m * factor, D = m.
                    gram = sumar(*(esc(w, mul(datos[p, x], conj(datos[q, x])))
                                    for x, w in puntos))
                    exigir(gram == meta, "columna adicional", a, b, num, p, q, theta)
                    pruebas += 1
                    if theta or p not in lista or q not in lista:
                        continue
                    v = sumar(*(esc(w, mul(cot(p, x), cot(q, x))) for x, w in puntos))
                    exigir(sumar(v, esc(Q(3, p[0] * q[0]))) == meta, "rango uno")
                    u = sumar(*(esc(w, mul(seno(p, x, Q(1, 2)), seno(q, x, Q(1, 2))))
                                for x, w in puntos))
                    exigir(esc((-1) ** (p[1] + q[1]), u) == meta, "paridad")
                    pares += 1

    # El supremo con fases libres de (20) no es exacto en un período.
    p, q = tercios[:2]
    z = sumar(*(esc(w / Q(3), mul(seno(p, x, Q(2, 3)), conj(seno(q, x, Q(1, 2)))))
                for x, w in muestras(Q(1, 2))))
    predicho = sumar(*(esc(Q(c, 27), fase(Q(k, 36)))
                       for k, c in ((1, -2), (3, 2), (5, 2), (7, -2))))
    exigir(z == predicho and z != CERO, "fases libres", z)

    # La media en theta recupera la cotangente regular en los enteros.
    lista = (unidad, p, p, q)
    tabla = []
    for j in range(3):
        cortes = [sumar(*(parcial(r, j, k) for r in lista if r != unidad))
                  for k in range(3)]
        no_polos = [r for r in lista if (j - r[1]) % r[0]]
        c = sumar(*(cot(r, j) for r in no_polos))
        meta = sumar(esc(Q(len(lista) - len(no_polos) - 2, 2)), esc(Q(-1, 2), mul(IM, c)))
        exigir(esc(Q(1, 3), sumar(*cortes)) == meta, "media de cortes", j)
        tabla.append([mul(v, conj(v)) for v in cortes])
    esperado = ((0, Q(1, 3), 1), (0, Q(1, 3), 0), (0, Q(1, 3), 1))
    exigir(tabla == [[esc(x) for x in fila] for fila in esperado], "orden del supremo")
    return pares, pruebas, len(tabla)


def centros_reales():
    # S = 3 cot(3πx), y = 0, B = 9. Dos unidades reales, seis raíces con pesos.
    lista = tuple((1, Q(j, 3)) for j in range(3))
    puntos = [(Q(k, 6), Q(1, 2) if k in (3, 15) else 1) for k in range(3, 16, 2)]
    exigir(sum(w for _, w in puntos) == 6 > 2 + 2, "raíces con centros reales")
    casos = 0
    for x, _ in puntos:
        exigir(sumar(*(cot(p, x) for p in lista)) == CERO, "nivel real", x)
        derivada = sumar(*(mul(cot(p, x), cot(p, x)) for p in lista))
        exigir(sumar(derivada, esc(3)) == esc(9), "derivada real", x)
    for p, q in product(lista, repeat=2):
        suma = sumar(*(esc(w, mul(cot(p, x), cot(q, x))) for x, w in puntos))
        meta = esc(18 * int(p == q))
        exigir(sumar(suma, esc(6)) == meta, "Gram real", p, q)
        for t in (Q(1, 6), Q(1, 3), Q(1, 2), Q(2, 3), Q(5, 6)):
            seno_pq = sumar(*(esc(w, mul(seno(p, x, t), conj(seno(q, x, t))))
                              for x, w in puntos))
            exigir(seno_pq == meta, "fase común real", p, q, t)
            casos += 1
    return casos


def proyecciones():
    total = 0
    for polos, ceros in (((0, 8), (4,)), ((0, 3, 8), (Q(4, 3), 6)),
                         ((-7, -1, 1, 7), (-5, 0, 5))):
        filas = [[Q(1, z - p) for p in polos] for z in ceros]
        exigir(all(sum(fila) == 0 for fila in filas), "raíz del grupo")
        for u, v in combinations(filas, 2):
            exigir(sum(x * y for x, y in zip(u, v)) == 0, "ortogonalidad")
        d = len(polos)
        for i, j in product(range(d), repeat=2):
            proy = sum(v[i] * v[j] / sum(x * x for x in v) for v in filas)
            exigir(proy == int(i == j) - Q(1, d), "salto", d, i, j)
            total += 1
    return total


def boole():
    n, t = 181, 8
    casos = positivos = 0
    posiciones = (1, 2, 60, 90, 120, 180, 181)
    for k in (1, 2, 3):
        for polos in combinations(posiciones, k):
            for masas in product((1, 31, 53), repeat=k):
                m = sum(masas)
                cuenta = sum(abs(sum(Q(a, j - p) for a, p in zip(masas, polos))) > t
                             for j in range(1, n + 1) if j not in polos)
                inferior = Q(2 * m, t) - m / (t - Q(2 * m, n)) - 2 * k
                superior = Q(2 * m, t) + 2 * k
                exigir(inferior <= cuenta <= superior, "colas de Boole", polos, masas)
                casos += 1
                positivos += inferior > 0
    exigir(positivos > casos // 2, "pocos casos no vacíos")
    return casos, positivos


def ventanas():
    casos = bordes = 0
    for n in (71, 109, 163):
        primos = [p for p in range(2, n + 1)
                  if p ** 3 > n and all(p % q for q in range(2, p))]
        paso = 2
        while paso < n:
            bloque = [p for p in primos if paso < p <= 2 * paso]
            if bloque:
                nodos = [(Q(k, p), Q(1, p)) for p in bloque for k in range(1, p)]
                extremos = (Q(0), Q(1, 2), Q(1, n), Q(1, bloque[0]), Q(1, bloque[-1]))
                limite = lambda d: min(Q(1, paso) + 4 * paso * d,
                                      len(bloque) * (Q(1, paso) + d))
                for u, ancho in product(extremos, (Q(1, n), Q(2, n), Q(1, 9), Q(1))):
                    v = min(1, u + ancho)
                    cajas = [0] * n
                    for a, peso in nodos:
                        if u < a <= v:
                            cajas[int(a * n)] += peso
                        if u == a or v == a:
                            bordes += 1
                    esperado = sum(Q(min(p - 1, int(v * p)) - int(u * p), p)
                                   for p in bloque)
                    exigir(sum(cajas) == esperado <= limite(v - u), "masa por corte", n, u, v)
                    exigir(max(cajas) <= limite(Q(1, n)), "masa por caja", n, u, v)
                    exigir(sum(x * x for x in cajas) <= limite(Q(1, n)) * limite(v - u),
                           "energía de las cajas", n, u, v)
                    casos += 1
            paso *= 2
    exigir(bordes > 0, "extremos racionales ausentes")
    return casos, bordes


def aleatorias():
    # Promedio exhaustivo con una sola clase por primo para todas las ventanas.
    elecciones = [((2, a), (3, b)) for a, b in product(range(2), range(3))]
    huecos = 0
    for lista in elecciones:
        huecos += sum(all((j - b) % p for p, b in lista) for j in range(1, 7))
    exigir(Q(huecos, 36) == Q(1, 3), "media de huecos")
    casos = 0
    for x in (Q(0), Q(1, 2), Q(1), Q(5), Q(11, 3)):
        for a, b in combinations((Q(0), Q(1, 3), Q(1, 2), Q(2, 3), Q(5, 6)), 2):
            ensayos = []
            for lista in elecciones:
                datos = [sumar(*(parcial(p, x, int(theta * p[0])) for p in lista))
                         for theta in (a, b)]
                ensayos.append(sumar(datos[1], esc(-1, datos[0])))
            varianza = sum(Q(int(b * p) - int(a * p), p * p) for p in (2, 3))
            segundo = sumar(*(mul(v, conj(v)) for v in ensayos))
            exigir(sumar(*ensayos) == CERO, "media de la ventana", x, a, b)
            exigir(segundo == esc(6 * varianza), "varianza de la ventana", x, a, b)
            casos += 1
    return casos


def main():
    args = sys.argv[1:]
    exigir(args in ([], ["--self-test"]), "argumentos")
    datos = niveles(bool(args))
    if args:
        raise SystemExit("Mutación no detectada")
    print("CONTROL_OK niveles", datos, "fases", fases(), "reales", centros_reales(),
          "saltos", proyecciones(),
          "Boole", boole(), "ventanas", ventanas(), "azar", aleatorias())


if __name__ == "__main__":
    main()
