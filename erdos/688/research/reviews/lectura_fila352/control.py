"""Contrastes independientes de B-352, con enteros y fracciones."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod
import sys


class Fallo(Exception):
    pass


def exigir(condicion, *datos):
    if not condicion:
        raise Fallo(" ".join(map(str, datos)))


def primo(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p) + 1))


def clase(m, p, a):
    return range(1 + (a - 1) % p, m + 1, p)


def distancia(a, m):
    return min(a % m, -a % m)


def arcos():
    """Fases u/6 y v/6, incluso cuando un primo divide el tamaño."""
    def capas(m, p, u):
        pesos = [F(0)] * m
        tabla = {}
        h = 1
        while True:
            tabla[h] = []
            for a in range(p):
                arco = {j for j in range(m)
                        if distancia(6*p*j - m*(6*a+u), 6*m*p) <= 6*p*h}
                exigir(len(arco) <= 2*h+1, "malla", m, p, u, a, h)
                tabla[h].append(arco)
                for j in arco:
                    pesos[j] += F(2, h)
            if h*p >= m:
                break
            h *= 2
        for j, peso in enumerate(pesos):
            r = distancia(6*p*j-u*m, 6*m)
            exigir(peso * max(6*p, r) >= 6*p, "cobertura", m, p, u, j)
        return tabla

    ensayos = 0
    for m, p, q in [(16, 5, 7), (35, 7, 11), (60, 11, 13), (143, 13, 17)]:
        for u, v in product((0, 1, -3), (0, 2, -5)):
            a, b = capas(m, p, u), capas(m, q, v)
            d = {(q*(6*i+u)-p*(6*j+v)) % (6*p*q)
                 for i in range(p) for j in range(q)}
            exigir(len(d) == p*q, "centros repetidos")
            for h, k in product(a, b):
                cruces = [len(x & y) for x, y in product(a[h], b[k]) if x & y]
                tocan = sum(m*distancia(z, 6*p*q) <= (h+k)*6*p*q for z in d)
                exigir(len(cruces) <= tocan <= 1+2*p*q*(h+k)//m, "arcos", m, h, k)
                exigir(max(cruces, default=0) <= 2*min(h, k)+1, "intersección")
                ensayos += 1
    return ensayos


def suma(terminos):
    """Suma de c T^i en Z[T]/(T^8+1), T de orden 16."""
    a = [0]*8
    for i, c in terminos:
        a[i % 8] += -c if i % 16 >= 8 else c
    return a


def fases():
    """Cuadrado en (7)–(9) con fases en el índice de la progresión."""
    h = [(x*x + 4*x + 1) % 11 for x in range(16)]
    h = [16*v-sum(h) for v in h]
    hh = [suma((-j*x, c) for x, c in enumerate(h)) for j in range(16)]
    exigir(not any(hh[0]), "media")
    total = variables = 0
    for q, signo, fase in product((7, 11, 13), (1, -1), (0, 4, 8)):
        y = clase(16, q, 2)
        b = [suma((i+j*signo*u+fase*t, c)
                  for i, c in enumerate(hh[j]) for t, u in enumerate(y))
             for j in range(16)]
        # Agrupar el producto B_j conjugado(B_k) por d=j-k.
        corr = [suma((i-l, a*c) for k in range(16)
                     for i, a in enumerate(b[(k+d) % 16]) for l, c in enumerate(b[k]))
                for d in range(16)]
        for origen, e in product((1, 3, 5), (1, -1)):
            x = clase(16, 5, origen)
            valores = set()
            for t in range(16):
                espectro = suma((i+d*(t+e*v), c) for d, fila in enumerate(corr)
                                for i, c in enumerate(fila) for v in x)
                directo = 0
                for v in x:
                    z = suma((fase*j, h[(t+e*v+signo*u) % 16])
                             for j, u in enumerate(y))
                    directo += z[0]**2 + z[4]**2
                exigir(espectro == [16**2*directo]+[0]*7, "fase", q, signo, fase, e, t)
                valores.add(directo)
                total += 1
            variables += len(valores) > 1
    exigir(variables > 0, "traslaciones indistinguibles")
    return total, variables


def diferencias():
    """Mayorante común y señales complejas distintas en (13) y (14)."""
    m = 16
    f = [1+(x*x+2*x) % 7 for x in range(m)]
    w = [sum(f[x]**2*f[(x+d) % m]**2 for x in range(m)) for d in range(m)]
    exigir(sum(w) == sum(v*v for v in f)**2, "masa de correlaciones")
    residuos = Counter()
    for p in (5, 7, 11, 13):
        fase = [4*((x*x+p*x) % 7) for x in range(m)]
        energia = 0
        for d in range(m):
            c = suma((fase[x]-fase[(x+d) % m], f[x]*f[(x+d) % m]) for x in range(m))
            cuadrado = c[0]**2+c[4]**2
            exigir(cuadrado <= m*w[d] and w[d] == w[-d], "correlación", p, d)
            energia += cuadrado
        potencias = []
        for j in range(m):
            a = suma((fase[x]-j*x, v) for x, v in enumerate(f))
            b = suma((r-s, u*v) for r, u in enumerate(a) for s, v in enumerate(a))
            potencias.extend((r+s, u*v) for r, u in enumerate(b) for s, v in enumerate(b))
        exigir(suma(potencias) == [m*energia]+[0]*7, "cuarta potencia", p)
        residuos.update(d % m for d in range(1-m, m) if d and d % p == 0)
    exigir(max(residuos.values()) == 2 and residuos[5] == 2, "doble representante")
    return sum(residuos.values()), sum(w[d]*n for d, n in residuos.items())


def rango(mutacion=False):
    """Caso de igualdad en (12), con cuatro filas ortogonales."""
    m = 45
    x, y = clase(m, 11, 2), clase(m, 13, 1)
    g = [[(-1)**((i & j).bit_count()) for j, _ in enumerate(y)]
         for i, _ in enumerate(x)]
    h = {(v+u) % m: g[i][j] for i, v in enumerate(x) for j, u in enumerate(y)}
    exigir(len(h) == len(x)*len(y), "colisión en la suma")
    exigir(all(sum(a*b for a, b in zip(s, t)) == 0 for s, t in combinations(g, 2)),
           "ortogonalidad")
    r = len(g)
    izq = sum(g[i][j]*h[(v+u) % m] for i, v in enumerate(x)
              for j, u in enumerate(y))**2
    der = len(y)*sum(abs(sum(h[(v+u) % m]*h[(w+u) % m] for u in y))
                     for v, w in product(x, repeat=2))
    factor = isqrt(r) if mutacion else r
    exigir(izq <= factor*der, "(12) rango", r, "factor", factor, izq, ">", factor*der)
    exigir(izq == r*der > 0, "no se alcanza la igualdad")
    return r, izq, der


def determinante(a):
    """Eliminación de Bareiss, con control de divisiones."""
    b = [fila[:] for fila in a]
    signo = anterior = 1
    for k in range(len(b)-1):
        p = next((i for i in range(k, len(b)) if b[i][k]), None)
        exigir(p is not None, "menor singular", k)
        if p != k:
            b[k], b[p] = b[p], b[k]
            signo *= -1
        for i in range(k+1, len(b)):
            for j in range(k+1, len(b)):
                t = b[i][j]*b[k][k] - b[i][k]*b[k][j]
                b[i][j], resto = divmod(t, anterior)
                exigir(resto == 0, "división no exacta")
        anterior = b[k][k]
    return signo*b[-1][-1]


def marcas():
    p0, m, r, k, l = 127, 254, 131, 2, 5
    # (primo, representante, copia). La marca 131 tiene prioridad.
    puntos = [(p, 195-p, j) for j in range(k)
              for p in (137, 139, 149, 151, 157, 163)[:6-j]]
    puntos += [(p, 195, 1) for p in (197, 199, 211, 223)]
    puntos += [(p, 64, j) for j in range(k) for p in (167, 173, 179)[:3-j]]
    puntos.append((181, 1, 0))
    a, signos = [], set()
    for p, z, j in puntos:
        exigir(primo(p) and p0 < p <= 2*p0 and 1 <= z <= p, "fila", p)
        y = z+j*p
        t = [i for i, v in enumerate(clase(m, p, z)) if (v-64) % r == 0]
        if t:
            tau = t[0]-j
            exigir(len(t) == 1 and (y+tau*p-64) % r == 0, "marca", p)
            signos.add(tau)
        else:
            exigir(p == 181, "marca ausente")
        a.append([p**i*y**j for i in range(l+1) for j in range(l+1-i)])
    exigir(signos == {-1, 0, 1} and len(a) == len(a[0]), "direcciones")
    base = {}
    for fila in a:
        for i, pivote in sorted(base.items()):
            fila = [(x-fila[i]*y) % r for x, y in zip(fila, pivote)]
        i = next((i for i, v in enumerate(fila) if v % r), None)
        if i is not None:
            base[i] = [v*pow(fila[i], -1, r) % r for v in fila]
    d, e = abs(determinante(a)), 0
    exigir(d > 0, "determinante cero")
    while d % r == 0:
        d //= r
        e += 1
    exigir(e >= len(a)-len(base) >= len(a)-1-(2*k-1)*(l+1) > 0, "defecto")

    def f(x, y):
        return (y-64)*(y-58)*(y-130*x+25218)

    casos = set()
    for p, y, tau in [(137, 58, 1), (167, 64, 0), (197, 392, -1)]:
        exigir(f(p, y) == 0 and (y+tau*p-64) % r == 0, "copia seleccionada")
        z = (-tau)**2*(-tau-130)
        casos.add(0 if not z else 1 if z % r == 0 else 2)
        if z % r:
            raices = {x for x in range(r) if f(x, 64-tau*x) % r == 0}
            exigir(p % r in raices and len(raices) <= 3, "raíces")
    exigir(len(casos) == 3, "excepciones")
    return len(a), len(base), e


def excepciones():
    """G como producto de X-53 y factores Y-(a+bX+cA(X))."""
    buenos = (37, 41, 43)
    origen = {37: 1, 41: 1, 43: 1, 47: 2, 53: 3}

    def anula(factores, p, y):
        a = prod(p-q for q in buenos)
        return any(y == u+v*p+w*a for u, v, w in factores)

    cuentas = []
    for k in range(3, 10):
        h = (k+1)//2
        g = {(1, j, 0) for j in range(1, k)} | {(1, 0, 1)}
        g.update((2+47*j, 0, 0) for j in range(k))
        comun = set.intersection(*({(u, v-j, w) for u, v, w in g} for j in range(h)))
        exigir(comun == {(1, j, 0) for j in range(1, k-h+1)}, "mcd", k)
        l = 1+sum(3 if w else 1 for _, _, w in g)
        orbitas = defaultdict(set)
        for u, v, w in g:
            orbitas[u, w].add(-v)
        elegidos = set()
        for (u, w), orbita in orbitas.items():
            grupo = min(({i for i in orbita if i % h == t} for t in range(h)), key=len)
            elegidos.update((u, -i, w) for i in grupo)
        exigir(h*sum(3 if w else 1 for _, _, w in elegidos) <= l, "grado")
        fuera = perdidos = 0
        for p, z in origen.items():
            exigir(all(p == 53 or anula(g, p, z+j*p) for j in range(k)), "copias")
            if p == 53:
                continue
            indices = [j for j in range(k-h+1) if anula(comun, p, z+j*p)]
            fuera += k-h+1-len(indices)
            perdidos += not indices
            exigir(bool(indices) == (p in buenos) and 0 not in indices, "primera copia")
            for j in indices:
                i = -j
                c = next(-v for u, v, w in elegidos if u == 1 and not w and i-h < -v <= i)
                s = j+i-c
                exigir(j <= s < k and anula(elegidos, p, z+s*p), "índice", k, p)
        exigir(perdidos*(k-h+1) <= fuera <= l*l, "puntos excepcionales")
        cuentas.append(fuera)
    return tuple(cuentas)


def bloques():
    p, q, techo = 2053, 2063, 8192
    m = 900*(p+q)
    exigir(techo**5 <= m**3 and m < (techo//4)**2 and primo(p) and primo(q), "escala")
    baja, alta = Counter(), Counter()
    for a, primos in [(2048, [2069]), (4096, [4099, 4111, 4127, 4129, 4133])]:
        d = Counter()
        for c in primos:
            exigir(primo(c) and a < c <= 2*a, "bloque")
            d.update(clase(m, c, 1))
        s, k = len(primos), (m+a-1)//a
        exigir(s <= k*k, "tope")
        for i, grado in d.items():
            (alta if grado**2 > 4*s else baja)[i] += grado
    exigir(alta == {1: 5} and baja[1] == 1, "borrado de otro bloque")
    # Se resuelve x+y-1=1 módulo m, con y determinado por x.
    origenes = [(x, 1+(1-x) % m) for x in clase(m, p, 1)
                if 1+(1-x) % m in clase(m, q, 1)]
    retirada = sum(alta[1+(x+y-2) % m] for x, y in origenes)
    exigir(retirada == 2*sum(alta.values()) == 10, "restitución")
    return baja[1], alta[1], retirada


def etiqueta():
    m, p, q = 257, 67, 71
    x, y = clase(m, p, 1), clase(m, q, 1)
    z = {(u, v): 1+(u+v-1) % m for u, v in product(x, y)}
    c = {}
    for w in z.values():
        r = next(r for r in range(isqrt(m)+1, m) if primo(r) and r not in (p, q)
                 and r not in c and sum((s-w) % r == 0 for s in z.values()) == 1)
        c[r] = w
    aciertos = {uv: [r for r in c if (w-c[r]) % r == 0] for uv, w in z.items()}
    exigir(all(len(a) == 1 for a in aciertos.values()), "leyes de sitios")
    marginal = Counter(a[0] for a in aciertos.values())
    exigir(len(marginal) == len(z) and max(marginal.values()) == 1, "marginal")
    signos = {u: (-1)**i for i, u in enumerate(x)}

    def acepta(u, v, r):
        lista = [t for t in x if r in aciertos[t, v]]
        g = F(sum(signos[t] for t in lista), max(1, len(lista)))
        return (1+signos[u]*g)/2

    real = sum(acepta(u, v, a[0]) for (u, v), a in aciertos.items())/len(z)
    libre = sum(acepta(u, v, r)*marginal[r] for u, v in z for r in c)/len(z)**2
    exigir(real == 1 and libre == F(1, 2), "etiqueta observada")
    return len(c), str(real-libre)


def experimento(m, j, p, q, c, e, f):
    """Enumeración independiente y recuento por congruencias en cada vuelta."""
    x, y = clase(m, p, j), clase(m, q, j)
    d = defaultdict(list)
    for r in c:
        for i in clase(m, r, j):
            d[i].append(r)
    hist = {}
    aceptadas = 0
    for u, v in product(x, y):
        z = 1+(j-1+e*(u-j)+f*(v-j)) % m
        if z in d:
            hist[u, v] = d[z]
        aceptadas += (u+v) % 2 == 0
    crt = defaultdict(list)
    for u, r in product(x, c):
        a = j+e*(u-j)-f*j
        k = (a+min(f, f*m)-1)//m
        for vuelta in (k, k+1):
            v = y.start + q*(((f*(j-a+vuelta*m)-y.start)*pow(q, -1, r)) % r)
            if v <= m and (a+f*v-1)//m == vuelta:
                crt[u, v].append(r)
    exigir(hist == crt, "representantes", m, p, q)
    n = len(x)*len(y)
    t = sum(map(len, hist.values()))
    s = sum(F(1, r) for r in c)
    a = sum(len(rs) for (u, v), rs in hist.items() if (u+v) % 2 == 0)
    exigir(F(t, n)*(F(a, t)-F(aceptadas, n)) ==
           F(a, n)-s*F(aceptadas, n)-F(aceptadas, n)*(F(t, n)-s), "normalización")
    # Tres grupos prescritos con p antes de q. Se permite ver el grupo verdadero.
    listas = defaultdict(set)
    for (u, v), rs in hist.items():
        for r in rs:
            listas[v, (r+p) % 3].add(u)
    masa = energia = suma = F(0)
    for (u, v), rs in hist.items():
        pesos = [F(1, len(listas[v, (r+p) % 3])) for r in rs]
        masa += sum(pesos)
        energia += max(pesos)**2
        if (u, v) != (j, j):
            exigir(len(rs) == 1, "otro centro")
            suma += max(pesos)
    exigir(energia <= 3*len(y) and masa <= suma+len(c), "listas por grupos")
    exigir(suma**2 <= (t-len(c))*energia, "correlación de listas")
    return n, t, len(hist)


def filas():
    n = 10**9
    centro = n//3+123
    ps = [p for p in range(2000, 2201) if primo(p) and
          p**125 > n**46 and p**100 <= n**37]
    f, a, b, c = ps[:2], ps[2:4], ps[4:6], ps[6:]
    exigir(len(c) == 7 and min(ps)**3 > n, "franja")

    def comunes(r):
        return (centro-1)//r + (n-centro)//r

    exceso = len(ps)-1+sum(comunes(p*q) for p, q in combinations(ps, 2))
    inc = len(f)+sum(comunes(p*r) for p, r in product(f, c))
    masa = sum(F(1, p) for p in f)
    ocupacion = F(0)
    union = pares = visitas = soporte = 0
    normalizadores = set()
    for p0 in f:
        z0 = 1+(centro-1) % p0
        m = 1+(n-z0)//p0
        j = 1+(centro-z0)//p0
        for r in a+b+c:
            exigir((j-1-(centro-z0)*pow(p0, -1, r)) % r == 0, "clase inducida")
        u = set().union(*(clase(m, r, j) for r in c))
        union += len(u)
        ocupacion += F(len(u), m*p0)/masa
        for (p, q), (e, g) in zip(product(a, b), product((1, -1), repeat=2)):
            k, t, l = experimento(m, j, p, q, c, e, g)
            pares += k
            visitas += t
            soporte += l
            normalizadores.add(F(t, k))
    exigir(len(normalizadores) == 8 and visitas-soporte == 8*(len(c)-1), "leyes")
    exigir(union == inc <= exceso, "incidencias")
    exigir(F(inc, n)/masa < ocupacion <= F(inc, n-max(f))/masa, "redondeo en (20)")
    return pares, visitas, soporte, inc, exceso


def escalas():
    for v in (F(46, 125), F(37, 100), F(3, 8)):
        m, q = 1-v, v
        k, r = m-q, 2*q-m
        exigir(q == r+k and k/2-r == (3-8*v)/2 >= 0, "rango original")
        exigir(k-r/2 == (3-7*v)/2 > 0 and 2*q < 5*m/4, "listas")
    for alto in (F(7, 12), F(59, 100), F(3, 5)):
        k, r = 1-alto, 2*alto-1
        exigir(r <= k/2 and r-k < 0 and r-3*k/2 < 0, "retirada")
        exigir(alto/2-k+r/4-(r-k/2) == -r/4 < 0, "media")
        exigir(r/2+(r-k)/2 == r-k/2, "centrado")
    return str((3-8*F(37, 100))/2), str((3-7*F(37, 100))/2)


def principal():
    if sys.argv[1:] == ["--self-test"]:
        rango(mutacion=True)
        return 1
    if sys.argv[1:]:
        return 2
    print("CONTROL_OK", arcos(), fases(), rango(), diferencias(), marcas(), excepciones(),
          bloques(), etiqueta(), filas(), escalas())
    return 0


if __name__ == "__main__":
    try:
        sys.exit(principal())
    except Fallo as error:
        print("VIOLATION:", error)
        sys.exit(10)
