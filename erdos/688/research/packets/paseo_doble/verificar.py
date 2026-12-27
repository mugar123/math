"""B-258. Controles exactos de las leyes, cuentas de rivales y aritmética."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, isqrt
import sys


def check(ok, *args):
    if not ok:
        print("VIOLATION:", *args)
        raise SystemExit(10)


def perfil(n, primos, centros, escala, giro):
    inc = defaultdict(list)
    celdas = {}
    for p, centro in zip(primos, centros):
        check(p**3 > n > p**2 and all(p % h for h in range(2, isqrt(p) + 1)),
              "hipótesis del perfil", p, n)
        k = isqrt(escala**2 * n) // p
        a = 1 + (centro-1) % p
        anchos = Counter(t*k//p for t in range(p))
        check(len(anchos) == k and max(anchos.values())-min(anchos.values()) <= 1,
              "redondeo", n, p, k)
        for t, ancho in anchos.items():
            celdas[p, t] = ancho
        for j, x in enumerate(range(a, n+1, p)):
            inc[x].append((p, ((j-giro) % p)*k//p))
    e = {x: inc[x] for x in sorted(inc) if len(inc[x]) >= 2}
    for x, z in combinations(e, 2):
        check(len({i[0] for i in e[x]} & {i[0] for i in e[z]}) <= 2,
              "terna repetida", x, z)
    return e, celdas


def filas_de(e, h):
    filas = defaultdict(list)
    for x in h:
        for i in e[x]:
            filas[i].append(x)
    return filas


def encuentros(e, h, aux):
    return Counter((i, j) for x in h for i, j in product(e[x], repeat=2)
                   if not aux or i[0] != j[0])


def leyes(e, h, aux, mutar, cuenta):
    """Recursión por sitios frente a productos de matrices sobre etiquetas."""
    filas = filas_de(e, h)
    w = {x: len(e[x])-int(aux) for x in h}
    z = sum(len(e[x])*w[x] for x in h)
    s = {i: sum(w[x] for x in fila) for i, fila in filas.items()}
    mu = {x: Q(len(e[x])*w[x], z) for x in h}
    a = encuentros(e, h, aux)
    check(sum(a.values()) == z and all(sum(a[i, j] for j in filas) == s[i]
                                        for i in filas), "normalización", z)
    estado = Counter()
    for x in h:
        for i in e[x]:
            for y in filas[i]:
                estado[x, y, i] += Q(w[x]*w[y], z*s[i])
    for paso in (2, 3):
        siguiente = Counter()
        for (x, y, i), masa in estado.items():
            # El mutante admite otra vez el primo de llegada. Conserva masa
            # y marginales, pero ya no cancela el mismo factor en el centro.
            opciones = [j for j in e[y]
                        if not aux or i != j or (mutar and paso == 2)]
            for j in opciones:
                for u in filas[j]:
                    siguiente[x, u, j] += masa * Q(w[u], len(opciones)*s[j])
        estado = siguiente
        marg_x, marg_u, pares = Counter(), Counter(), Counter()
        for (x, u, j), masa in estado.items():
            marg_x[x] += masa
            marg_u[u] += masa
            pares[x, u] += masa
        check(sum(pares.values()) == 1, "masa", paso)
        check(marg_x == marg_u == mu, "marginales", paso, aux)
        if paso == 2:
            b = {(i, j): Q(v, s[i]*s[j]) for (i, j), v in a.items()}
        else:
            b = Counter()
            for (i, j), v in a.items():
                for k in filas:
                    if a[j, k]:
                        b[i, k] += Q(v*a[j, k], s[i]*s[j]*s[k])
        for x, u in product(h, repeat=2):
            pred = Q(w[x]*w[u], z)*sum(b.get((i, j), 0)
                                        for i in e[x] for j in e[u])
            check(pred == pares[x, u], "ley conjunta", paso, x, u,
                  "esperado", pred, "observado", pares[x, u])
        cuenta["pares_ley"] += len(h)**2
        if paso == 2:
            cuenta["diagonales"] += sum(bool(pares[x, x]) for x in h)
            for x, u in product(h, repeat=2):
                check(pares[x, u] == pares[u, x], "reversión", x, u)


def matmul(a, b, indices):
    return {(i, j): sum(a[i, k]*b[k, j] for k in indices)
            for i, j in product(indices, repeat=2)}


def colores(e, h, cuenta):
    """Cuenta con colores por composición de núcleos y por parejas de etiquetas."""
    filas = filas_de(e, h)
    w = {x: len(e[x])-1 for x in h}
    z = sum(len(e[x])*w[x] for x in h)
    s = {i: sum(w[x] for x in filas[i]) for i in filas}
    a = encuentros(e, h, True)
    resultados = {}
    for orden in ((0, 1), (1, 0), (0, 1, 0), (1, 0, 1)):
        bloques = [[i for i in filas if int(i[0] > 20) == color] for color in orden]
        estado = Counter()
        for i in bloques[0]:
            for x, y in product(filas[i], repeat=2):
                estado[x, y, i] += Q(w[x]*w[y], z*s[i])
        for bloque in bloques[1:]:
            nuevo = Counter()
            for (x, y, i), masa in estado.items():
                for j in e[y]:
                    if j == i or j not in bloque:
                        continue
                    for u in filas[j]:
                        nuevo[x, u, j] += masa * Q(w[u], w[y]*s[j])
            estado = nuevo
        real = Counter()
        for (x, u, j), masa in estado.items():
            real[x, u] += masa
        por_etiquetas = Counter()
        for ids in product(*bloques):
            peso = Q(1, z*s[ids[0]])
            for i, j in zip(ids, ids[1:]):
                peso *= Q(a[i, j], s[j])
            if peso:
                for x, u in product(filas[ids[0]], filas[ids[-1]]):
                    por_etiquetas[x, u] += peso*w[x]*w[u]
        check(real == por_etiquetas and 0 < sum(real.values()) < 1,
              "masa no condicionada por colores", orden)
        resultados[orden] = real
        cuenta["ordenes"] += 1
    ida, vuelta = resultados[0, 1], resultados[1, 0]
    check(all(ida[x, u] == vuelta[u, x] for x, u in product(h, repeat=2)),
          "orden contrario")
    cuenta["ordenes_distintos"] += int(ida != vuelta)


def rivales(e, celdas, cuenta):
    """Cuenta directa por extremos, independiente de las trazas."""
    m = len(celdas)
    d = {x: len(ids) for x, ids in e.items()}
    z = sum(v*(v-1) for v in d.values())
    filas = filas_de(e, e)
    a = encuentros(e, e, True)
    rutas = defaultdict(Counter)
    for y, ids in e.items():
        for i, j in product(ids, repeat=2):
            if i == j:
                continue
            for x, u in product(filas[i], filas[j]):
                rutas[x, u][i, j] += 1
    n0 = n1 = n2 = izq = soporte = 0
    for x, u in product(e, repeat=2):
        lista = rutas[x, u]
        n = sum(lista.values())
        r, s = Counter(), Counter()
        for (i, j), v in lista.items():
            r[i] += v
            s[j] += v
        iguales = sum(v*(v-1) for v in lista.values())
        una = sum(v*(v-1) for c in (r, s) for v in c.values()) - 2*iguales
        ambas = n*(n-1)-iguales-una
        n0 += iguales
        n1 += una
        n2 += ambas
        peso = (d[x]-1)*(d[u]-1)
        izq += peso*(m*m*n-z*d[x]*d[u])**2
        soporte += peso*n
    a2 = matmul(a, a, celdas)
    cuenta["celdas_vacias"] += len(celdas)-len(filas)
    directo0 = sum(v*(v-1)*len(filas[i])*len(filas[j])
                   for (i, j), v in a.items())
    directo1 = 2*sum(v*a2[i, j]*len(filas[i]) for (i, j), v in a.items())
    directo2 = sum(v*v for v in a2.values())
    check((n0, n1, n2) == (directo0, directo1, directo2), "trazas de rivales",
          n0, n1, n2, directo0, directo1, directo2)
    s = {i: sum(d[x]-1 for x in filas[i]) for i in celdas}
    check(soporte == sum(s[i]*s[j]*v for (i, j), v in a.items()),
          "masa de soporte sin recortar")
    gram = Counter()
    for x, ids in e.items():
        for i, j in product(ids, repeat=2):
            gram[i, j] += d[x]-1
    resto = {(i, j): m*m*a[i, j]-z for i, j in product(celdas, repeat=2)}
    rg = matmul(resto, gram, celdas)
    der = sum(v*rg[j, i] for (i, j), v in rg.items())
    check(izq == der and der > 0, "segundo momento ponderado", izq, der)
    cuenta.update(rivales_centro=n0, rivales_una=n1, rivales_dos=n2)


def desplazamientos(n, e, h, celdas, cuenta):
    primos = {x: {i[0] for i in ids} for x, ids in e.items()}
    filas = filas_de(e, h)
    for y in h:
        for i, j in combinations(e[y], 2):
            p, q = i[0], j[0]
            centros = {x for x in e if p in primos[x] and q in primos[x]}
            crt = set(range((y-1) % (p*q)+1, n+1, p*q))
            check(centros == crt, "fila de pareja", y, p, q)
            for yp in sorted(crt - {y}):
                t = (yp-y)//(p*q)
                if i in e[yp] and j in e[yp]:
                    for r, s, k in ((p, q, i), (q, p, j)):
                        resto = (t*s) % r
                        check(min(resto, r-resto) < celdas[k],
                              "ventana de razón", p, q, y, yp)
                    cuenta["centros_misma_celda"] += 1
                cuenta["centros_fuera_H"] += int(yp not in h)
                for x, u in product(filas[i], filas[j]):
                    check((yp-x) % p == (u-yp) % q == 0
                          and (yp-x)+(u-yp) == u-x, "desplazamiento", x, yp, u)
                    cambios = (len(primos[x] & primos[yp])-1
                               + len(primos[u] & primos[yp])-1)
                    cuenta["sin_cambio" if cambios == 0 else "con_cambio"] += 1
                    cuenta["orden_inverso_imposible"] += int(
                        q not in primos[x] or p not in primos[u])


def enteros(cuenta, mutar):
    n = 2401
    primos = (17, 19, 23, 29, 31)
    for cen, escala, giro in [((1,)*5, 1, 0), ((1,)*5, 2, 9),
                               ((1, 5, 9, 14, 21), 1, 3),
                               ((107, 107, 107, 300, 300), 5, 5)]:
        e, celdas = perfil(n, primos, cen, escala, giro)
        h = [x for x in e if x % 3 or len(e[x]) >= 3]
        check(1 < len(h) < len(e), "recorte propio", n, h)
        for sitios, aux in [(list(e), True), (h, True), (h, False)]:
            leyes(e, sitios, aux, mutar, cuenta)
        colores(e, h, cuenta)
        rivales(e, celdas, cuenta)
        desplazamientos(n, e, h, celdas, cuenta)
        cuenta["perfiles"] += 1
    for clave in ["rivales_centro", "rivales_una", "rivales_dos", "celdas_vacias",
                  "centros_misma_celda", "centros_fuera_H", "con_cambio",
                  "sin_cambio", "orden_inverso_imposible", "ordenes_distintos"]:
        check(cuenta[clave] > 0, "control no discriminante", clave)


def caracteres(z, b):
    """Símbolo de Jacobi por factorización y enumeración en módulos pequeños."""
    valor = 1
    for p in range(3, b+1, 2):
        while b % p == 0:
            b //= p
            if z % p == 0:
                return 0
            if all((t*t-z) % p for t in range(1, p)):
                valor = -valor
    return valor


def raiz_cono(cuenta):
    for a in range(1, 73):
        raices = Counter((x*x) % a for x in range(a))
        for r in range(-80, 81):
            if r == 0:
                cota = sum(d for d in range(1, isqrt(a)+1) if a % (d*d) == 0)
            else:
                cota = 0
                for d in range(1, isqrt(a)+1):
                    if a % (d*d) or r % (d*d):
                        continue
                    ap = a//(d*d)
                    suma = sum(caracteres(r//(d*d), b)
                               for b in range(1, ap+1, 2) if ap % b == 0)
                    check(suma >= 0, "suma local negativa", a, r, d)
                    cota += 4*d*suma
            check(raices[r % a] <= cota, "raíces del cono", a, r, cota)
            cuenta["congruencias_cono"] += 1


def criba(cuenta):
    # La cuenta en una pareja de clases de la ventana de §2.2 se contrasta
    # con la parametrización mediante j y el paso k*h/g, incluidos g>1.
    for h, b, q0, f in [(4, 6, 21, 17), (7, 9, 31, 23), (12, 8, 41, 32)]:
        g = gcd(h, b)
        parejas = [(p, q) for q in range(q0+1, 2*q0+1)
                   for p in range((b*q-f)//h, (b*q+f)//h+1) if abs(h*p-b*q) <= f]
        for k in range(1, 8):
            por_clase = Counter((p % k, q % k) for p, q in parejas)
            for p0, r0 in product(range(k), repeat=2):
                total = 0
                for j in range(-(f//g), f//g+1):
                    dif = j - (h*p0-b*r0)//g
                    if dif % k:
                        continue
                    paso = k*h//g
                    w = (-dif//k * pow(b//g, -1, h//g)) % (h//g)
                    inicio = r0 + k*w
                    total += (2*q0-inicio)//paso - (q0-inicio)//paso
                check(total == por_clase[p0, r0], "clase en ventana",
                      h, b, k, p0, r0, total)
                cuenta["clases_ventana"] += 1
    for z in range(1, 40):
        ids = range(1, z+1)
        mu, phi = {}, {}
        for j in ids:
            mu[j] = 1 if j == 1 else -sum(mu[i] for i in range(1, j) if j % i == 0)
            phi[j] = sum(gcd(i, j) == 1 for i in range(1, j+1))
        g = sum(Q(mu[j]**2, phi[j]) for j in ids)
        b = {d: d*sum(Q(mu[l//d]*mu[l], phi[l]) for l in ids if l % d == 0)/g
             for d in ids}
        val = sum(b[d]*b[e]*Q(gcd(d, e), d*e) for d, e in product(ids, repeat=2))
        check(val*g == 1 and b[1] == 1 and all(abs(b[d]) <= d for d in ids),
              "identidad de criba", z, val, g)
        cuenta["pesos_criba"] += 1


def fase(cuenta):
    signos = set()
    for p in (11, 13, 17, 19):
        for a, b, t in product(range(1, p), range(3), range(p)):
            r, z = divmod(a*t, p)
            if 2*z > p:
                z -= p
                r += 1
            q = b*p + t
            inv = pow(p, -1, a)
            check((r+inv*z) % a == 0 and
                  ((0 <= r < a) if z >= 0 else (1 <= r <= a)),
                  "representante de r", p, a, r, z)
            signos.add((z > 0) - (z < 0))
            for h in (-5, -2, 1, 4):
                # Igualdad (13) multiplicada por a*p^2.
                izq = a*a*q*((h*q) % p)
                der = (h*inv*inv*z*z*p*p + h*z*p*(a*b+r)
                       + a*z*((h*q) % p))
                check((izq-der) % (a*p*p) == 0, "fase", p, h, a, b, t, z)
                cuenta["fases"] += 1
                cuenta["ultimo_termino_necesario"] += int(
                    (izq-der + a*z*((h*q) % p)) % (a*p*p) != 0)
    check(len(signos) == 3 and cuenta["ultimo_termino_necesario"] > 0,
          "faltan fases sensibles", signos)


def campo(cuenta):
    """Análogo de §8 en dimensión dos, solo los sitios de grado alto."""
    q = 5
    h = {}
    parejas = defaultdict(list)
    filas = defaultdict(list)
    for x in product(range(q), repeat=5):
        u, v, v2, w, w2 = x
        ids = {(t, (u+t*v+t*t*w) % q, (t*v2+t*t*w2) % q)
               for t in range(1, q)}
        h[x] = ids
        for i in sorted(ids):
            filas[i].append(x)
        for par in combinations(sorted(ids), 2):
            parejas[par].append(x)
    check(len(parejas) == (q-1)*(q-2)*q**4//2, "pares del campo", len(parejas))
    for (i, j), sitios in parejas.items():
        check(len(sitios) == q and len({x[-1] for x in sitios}) == 1,
              "última coordenada", i, j)
        for x, z in combinations(sitios, 2):
            check(h[x] & h[z] == {i, j}, "ternas en el campo", x, z)
        vecinos = set().union(*(h[z] for z in sitios))
        for x in filas[i]:
            if x[-1] != sitios[0][-1]:
                check(h[x] & vecinos == {i}, "primo alternativo en el campo", x, i, j)
                cuenta["exclusiones_campo"] += 1
        cuenta["pares_campo"] += 1
    check(cuenta["exclusiones_campo"] == len(parejas)*q*q*(q-1),
          "peso de la exclusión en el campo", cuenta["exclusiones_campo"])


def cuarto_momento(cuenta):
    """Tres sitios con etiquetas binarias independientes. Se evalúan todos."""
    sitios = [(0, 1, 2), (0, 1), (0, 2)]
    etiquetas = list(product(range(3), range(2)))
    pares = list(product(etiquetas, repeat=2))
    opciones = []
    for sitio in sitios:
        elecciones = []
        for bits in product(range(2), repeat=len(sitio)):
            ids = set(zip(sitio, bits))
            matriz = {}
            for i, j in pares:
                distintos = i[0] != j[0] and i[0] in sitio and j[0] in sitio
                matriz[i, j] = 4*int(distintos and i in ids and j in ids) - int(distintos)
            elecciones.append(matriz)
        check(all(sum(m[ij] for m in elecciones) == 0 for ij in pares),
              "centrado", sitio)
        opciones.append(elecciones)
    traza = diagonales = 0
    cuadrados = [Counter() for _ in sitios]
    casos = 0
    for ms in product(*opciones):
        total = {ij: sum(m[ij] for m in ms) for ij in pares}
        traza += sum(a*a for a in matmul(total, total, etiquetas).values())
        for u, m in enumerate(ms):
            m2 = matmul(m, m, etiquetas)
            cuadrados[u].update(m2)
            diagonales += sum(a*a for a in m2.values())
        casos += 1
    cruzados = sum(a[ij]*b[ij] for a, b in combinations(cuadrados, 2)
                   for ij in pares)
    check(0 < diagonales < traza and (traza-diagonales)*casos < 6*cruzados,
          "cuarto momento y términos alternados", traza, diagonales, cruzados)
    v = {ij: sum(c[ij] for c in cuadrados) for ij in pares}
    z = sum(len(s)*(len(s)-1) for s in sitios)
    maximo = max(map(len, sitios))
    check(traza*casos <= 4**4 * 4*maximo**2*z*casos**2
          + 3*sum(a*a for a in v.values()), "cuarto momento del ejemplo")
    cuenta["numeraciones"] += casos


def margenes(cuenta):
    u, v, d, l = map(Q, ("0.368", "0.3685", "0.053", "0.06"))
    check(1/u < sum(Q(1, k) for k in (1, 1, 2, 6, 24, 120, 720)),
          "banda por encima del corte")
    for j in range(121):
        escala = l*j/120
        # e_n es suma de dos monomios. Para cada uno se cotejan los tres
        # márgenes y el corte de grados contra los exponentes sin redondear.
        for ex in (escala-Q("0.126"), escala/2-Q("0.114")):
            check(ex+escala < 0 and ex+d < 0 and ex+2*d-escala < 0
                  and (3*v-1)/2 < d and 2*(v-Q(".19")) < u and d+v < Q(".44"),
                  "márgenes", escala, ex)
            cuenta["margenes"] += 1
    for k in range(1, 501):
        a = isqrt(k*k//2)
        for b in (a, a+1):
            # |k/sqrt(2)-b| >= 1/(4k), por |k²-2b²| y factorización.
            check(abs(k*k-2*b*b) >= 1 and 2*b*b <= 4*k*k,
                  "separación por irracionalidad", k, b)
        cuenta["espaciados"] += 1


def ejecutar(argv):
    if argv not in ([], ["--self-test"]):
        raise SystemExit("Uso: verificar.py [--self-test]")
    cuenta = Counter()
    enteros(cuenta, bool(argv))
    raiz_cono(cuenta)
    criba(cuenta)
    fase(cuenta)
    campo(cuenta)
    cuarto_momento(cuenta)
    margenes(cuenta)
    for k, v in sorted(cuenta.items()):
        print(f"{k}={v}")
    print("CONTROL_OK")


if __name__ == "__main__":
    ejecutar(sys.argv[1:])
