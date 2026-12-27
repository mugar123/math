#!/usr/bin/env python3
"""B-259. Comprobaciones independientes con enteros y racionales."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, floor, gcd, isqrt, lcm, prod


class ErrorDeControl(Exception):
    pass


def check(condicion, *datos):
    if not condicion:
        raise ErrorDeControl(" ".join(map(str, datos)))


def primos(hasta):
    return [p for p in range(2, hasta + 1)
            if all(p % a for a in range(2, isqrt(p) + 1))]


def resuelve(matriz):
    """Eliminación exacta de la matriz ampliada, definida positiva a la izquierda."""
    for i, fila in enumerate(matriz):
        pivote = fila[i]
        check(pivote > 0, "pivote de la criba", i)
        fila[:] = [x / pivote for x in fila]
        for j, otra in enumerate(matriz):
            if i != j:
                otra[:] = [x - otra[i] * y for x, y in zip(otra, fila)]
    return [fila[-1] for fila in matriz]


def criba():
    # Calcular los coeficientes sin la fórmula de inversión del autor.
    casos = restos = 0
    for d in (1, 4, 6, 25, 30, 42, 210, 2310):
        fac = [p for p in primos(d) if d % p == 0]
        divisores = [prod(ls) for j in range(len(fac) + 1)
                     for ls in combinations(fac, j)]
        peso = {m: F(1, prod(p - 1 for p in fac if m % p == 0)) for m in divisores}
        total = sum(peso.values())
        check(total == F(d, sum(gcd(i, d) == 1 for i in range(d))), "masa", d)
        for p in fac:
            check(sum(y for m, y in peso.items() if not m % p) * p == total,
                    "marginal del logaritmo", d, p)
        for k, paso_primo in product((7, 11, 16), (False, True)):
            familia = [m for m in range(1, k + 1)
                       if not any(m % (j*j) == 0 for j in range(2, isqrt(m) + 1))
                       and (gcd(m, d) == 1 if paso_primo else d % m == 0)]
            phi = {m: sum(gcd(m, i) == 1 for i in range(m)) for m in familia}
            g = sum(F(1, v) for v in phi.values())
            matriz = [[F(1, lcm(a, b)) for b in familia] + [F(int(a == 1))]
                      for a in familia]
            sol = resuelve(matriz)
            check(sol[0] == g, "mínimo inverso", d, k, paso_primo)
            coef = {a: x/g for a, x in zip(familia, sol)}
            for r in familia:
                y = sum(x/a for a, x in coef.items() if a % r == 0)
                signo = (-1)**sum(r % p == 0 for p in primos(r))
                check(y*g*phi[r] == signo and abs(coef[r]) <= r, "peso", d, k, r)
            paso = d if paso_primo else 1
            for origen, n in ((-1 - 58*paso, 113), (3*paso + 1, 79), (1, 9)):
                datos = range(origen, origen + n*paso, paso)
                for c in {lcm(a, b) for a in familia for b in familia}:
                    cuenta = sum(x % c == 0 for x in datos)
                    check(abs(c*cuenta - n) < c, "redondeo", d, paso, origen, n, c)
                    restos += 1
                suma = sum(sum(t for a, t in coef.items() if x % a == 0)**2
                           for x in datos)
                if paso_primo:
                    cribados = sum(x > k and all(x % a for a in range(2, isqrt(x)+1))
                                   for x in datos)
                else:
                    cribados = sum(gcd(x, d) == 1 for x in datos)
                check(cribados <= suma and abs(suma - n/g) <= sum(map(abs, sol))**2/g**2,
                        "progresión", paso, origen, n)
                casos += 1
    return casos, restos


def piso(a, b, d):
    """Piso de (a + b raíz(2))/d, incluso para b negativo."""
    r = isqrt(2*b*b)
    return (a + (r if b >= 0 else -r - 1)) // d


def arcos():
    # xi=(a+b raíz(2))/d. Se cuentan todas las clases por numerador más próximo
    # y se contrasta el intervalo completo de k, sin muestrear con decimales.
    casos = total = irracionales = 0
    for p, q, e in product((3, 11, 53), primos(71), (8, 19, 97)):
        if p == q:
            continue
        puntos = [(3, -5, 11), (-8, 3, 5), (11, 7, 13), (0, 0, 1), (-3, 0, 7)]
        # Los dos extremos exactos del arco con a de fila p-1 y b de columna 1.
        for t in (-1, 1):
            puntos.append((e*q*p - (p-1)*e*q*q + p*t, 0, e*q*q*p))
        for a, b, d in puntos:
            def contar(A, B, D):
                # Enteros no divisibles por q en el intervalo cerrado.
                r = piso(A + D*p, B, D*q*e)
                l = -piso(-A + D*p, -B, D*q*e)
                return r-l+1 - (r//q - (l-1)//q)

            directo = 0
            for h in range(p):
                x, y, z = q*(p*a+h*d), q*p*b, p*d
                j = piso(2*x+z, 2*y, 2*z)
                if j % q:
                    # ceil((x-jz+y raíz(2))*e*q) <= z y lo mismo al negar.
                    directo += all(piso((j*z-x)*s*e*q, -s*y*e*q, 1) >= -z
                                   for s in (-1, 1))
            calculo = contar(a*p*q*q*e, b*p*q*q*e, d)
            check(directo == calculo, "xi", a, b, d, p, q, e, directo, calculo)
            check(contar((a*p+d)*q*q*e, b*p*q*q*e, d) == directo,
                    "período de traslación", p, q)
            casos += 1
            total += directo
            if b:
                irracionales += directo
    check(total > irracionales > 0, "traslaciones sin aciertos")
    return casos, total, irracionales


def excepciones():
    # Umbrales de ensayo, no se interpreta T=8 como (log n)^64.
    M, T = 2**22, 8
    escalas = [2**i for i in range(18, 32)]
    check(2*T*T*escalas[-1] < M*escalas[0], "separación por determinante")
    casos = pocas = vacias = 0
    tipos = set()
    for c, d in ((0, 1), (2, 3), (-7, 5), (17, 7)):
        for signo in (-1, 0, 1):
            alpha = (F(c)+F(signo, 2**28))/d
            fracciones = set()
            for Q in escalas:
                # Enumerar toda fracción reducida que pueda dar R<T.
                for den in range(1, (T*Q-1)//M + 1):
                    num = round(alpha*den)
                    if gcd(num, den) != 1:
                        continue
                    a, b = F(M*den, Q), abs(den*alpha-num)*Q
                    r = max(a, b)
                    if r >= T:
                        continue
                    fracciones.add((num, den))
                    if 3*r < 1:
                        vacias += 1
                    else:
                        tipos.add((a >= b, signo))
                        pocas += 1
            check(fracciones == {(c, d)}, "dos aproximaciones", alpha, fracciones)
            casos += 1
    check(vacias and {(True, 0), (False, 1), (False, -1)} <= tipos,
            "escalas sin distinguir")
    return casos, pocas, vacias


def contraescala():
    # Sin la cota pequeña del determinante, dos escalas sí pueden discrepar.
    M, T, p = 64, 8, 521
    alpha = F(1, 1024)
    check(8*M <= p and all(p % j for j in range(2, isqrt(p)+1)), "primo de prueba")
    datos = ((p, 1021, 1, 0, 1), (64*p, 40961, 40, 1, 1024))
    radios = []
    for Q, q, k, c, d in datos:
        eps = d*alpha-c
        radio = max(F(M*d, Q), abs(eps)*Q)
        check(Q < q <= 2*Q and all(q % j for j in range(2, isqrt(q)+1)), "primo ajeno")
        check(q*abs(q*alpha-k) <= M and k % q, "arco ausente", q)
        check(gcd(c, d) == 1 and d*isqrt(M) <= Q and abs(eps)*Q <= 2*isqrt(M),
              "aproximación no admisible")
        check(1 <= 3*radio and radio < T, "escala no excepcional")
        radios.append(str(radio))
    x, y = datos
    check(abs(x[4]*y[3]-x[3]*y[4]) == 1, "el determinante no distingue las escalas")
    return tuple(radios)


def progresiones():
    # Reconstruir todos los q y k por z, incluidos ambos sentidos del intervalo.
    p, M = 137, 16
    lista = primos(1024)
    registros = Counter()
    for Q, (c, d), t in product((32, 64, 128, 256, 512),
                                ((0, 1), (-1, 2), (5, 3), (2, 5), (11, 6), (8, 19), (7, 23)),
                                (-4, -1, 0, 1, 4)):
        if d*isqrt(M) > Q:
            continue
        eps = F(t, Q)
        alpha = (c + eps)/d
        A = F(M*d, Q)
        r = max(A, F(abs(t)))
        check(r <= 2*isqrt(M) and d*isqrt(M) <= Q, "rama de Dirichlet")
        directo = {(q, k) for q in lista if Q < q <= 2*Q and q != p
                   for k in range(ceil(alpha*q-F(M, q)), floor(alpha*q+F(M, q))+1)
                   if k % q}
        filas = set()
        for z in range(-floor(3*r), floor(3*r)+1):
            if not z or gcd(z, d) != 1:
                continue
            lo, hi = Q+1, 2*Q
            if eps:
                u, v = sorted(((z-A)/eps, (z+A)/eps))
                lo, hi = max(lo, ceil(u)), min(hi, floor(v))
            elif abs(z) > A:
                continue
            clase = (-z*pow(c, -1, d)) % d if d > 1 else 0
            terminos = range(lo + (clase-lo) % d, hi+1, d)
            check(len(terminos) <= 1+2*M/r, "longitud", Q, c, d, t, z)
            for q in terminos:
                k = (z + c*q)//d
                if q in lista and q != p and k % q and q*abs(z-eps*q) <= M*d:
                    filas.add((q, k))
                    registros[q < p, z < 0, r == A] += 1
        check(filas == directo, "congruencia de z", Q, c, d, t, filas ^ directo)
    check(len(registros) == 8, "casos vacíos en z", registros)
    return sum(registros.values()), min(registros.values())


def armonicos(den):
    # Perfiles rectangulares de transformada p y ±q, clase 0 en ambos.
    # Se integra por tramos exactos, sin discretizar la frecuencia.
    p, q = 3, 29
    r, t = F(1, 8*p*p), F(1, den*q*q)
    check(t < r and r-t > F(1, p*q) and r+t < F(2, p*q), "radios")
    trozos = []
    for a, radio in ((p, r), (q, t)):
        for i in range(-(a//2), a//2+1):
            trozos.append((F(i, a)-radio, F(i, a)+radio, a, i))
    extremos = sorted({x for l, h, _, _ in trozos for x in (l, h)})
    for signo in (-1, 1):
        energia = centro = diagonal = comun = 0
        for l, h in zip(extremos, extremos[1:]):
            activos = [(1 if a == p else signo, i)
                       for iz, de, a, i in trozos if iz <= l and h <= de]
            energia += (h-l)*sum(b for b, _ in activos)**2
            centro += (h-l)*sum(b for b, i in activos if i == 0)**2
            diagonal += (h-l)*sum(b*b for b, i in activos if i)
            if len(activos) == 2 and all(i for _, i in activos):
                comun += h-l
        check(centro == 2*r + 2*t + 4*signo*t, "centro omitido")
        check(diagonal == 2*r*(p-1) + 2*t*(q-1), "diagonal")
        check(energia-centro-diagonal == 2*signo*comun and comun == 4*t,
                "intersección de las réplicas")
        check(energia != centro+diagonal, "no hubo solapamiento")
    if den != 8:
        # El arco de p se perdería si se escogiese el radio de q en ambos.
        check(F(1, den*p*p)+t < F(1, p*q) and comun > 0, "radios cruzados")
    return str(comun)


N = 4096
BLOQUES = ((17, 19), (23,), (29, 31), (37, 41))
ETIQUETAS = sum(BLOQUES, ())
CORTES = {17: (1, 2, 33), 19: (1, 121, N), 23: (1, 756, 757),
          29: (1, 2, 259, N), 31: (1, 3, N-35, N),
          37: (1, N//2), 41: (1, N)}
I = range(1, N+1)


def clase_de_tramo(p, x):
    return sum(c <= x for c in CORTES[p])-1


def valor(p, x):
    return (-1)**clase_de_tramo(p, x) if 1 <= x <= N else 0


def bordes():
    casos = saltos = 0
    A, B = BLOQUES[:2]
    sA, sB = (sum(F(1, p) for p in grupo) for grupo in (A, B))
    for p in BLOQUES[2]+BLOQUES[3]:
        fronteras = CORTES[p] + (N+1,)
        for h in (-N-1, -N, -p*p, -2, -1, 0, 1, 2, p*p, N, N+1):
            cubierto = set()
            for f in fronteras:
                cubierto.update(range(min(f, f+h), max(f, f+h)))
            cambio = {x: abs(valor(p, x-h)-valor(p, x)) for x in I}
            check(all(not y or x in cubierto for x, y in cambio.items()),
                    "frontera omitida", p, h)
            for origen in (0, 1, N, -p-3):
                def suma(grupo):
                    return sum(cambio[x] for a in grupo for b in B
                               for x in range(1+(origen-1) % (a*b), N+1, a*b))

                for grupo, masa in (((p,), F(1, p)), (A, sA)):
                    cota = 2*len(fronteras)*(abs(h)*masa*sB+len(grupo)*len(B))
                    check(suma(grupo) <= cota, "variación al desplazar", p, h)
                    casos += 1
            saltos += sum(cambio.values())
    return casos, saltos


def etiquetas(mutante):
    # La mutación preserva ambas masas totales, pero altera el sorteo independiente.
    check(all(p**3 > N and len(CORTES[p])*p*p <= N for p in ETIQUETAS),
            "rango de los cortes")
    s = sum(F(1, p) for p in ETIQUETAS)
    pesos = [sum(F(1, p) for p in g) for g in BLOQUES]
    b = prod(ETIQUETAS)
    S = sum(b//p for p in ETIQUETAS)
    ensayos = energia = 0
    vectores = [(z,)*len(ETIQUETAS) for z in (0, 1, N, -17)]
    vectores.extend(tuple(j*p + j*j + a*(j+1) for j, p in enumerate(ETIQUETAS))
                    for a in range(8))
    ejemplo = None
    ventaja = F(0)
    for residuos in vectores:
        toca = {x: {p for p, r in zip(ETIQUETAS, residuos) if (x-r) % p == 0}
                for x in I}
        H = {x for x in I if len(toca[x]) >= 2}
        D = {x: len(toca[x]) for x in H}
        Z = sum(d*d for d in D.values())
        pares = sum(d*(d-1) for d in D.values())
        check(Z == pares+sum(d-1 for d in D.values())+len(H) and Z,
                "normalización en H")
        if not any(residuos):
            erronea = pares+2*sum(d-1 for d in D.values())-len(H)
            check(Z == 4*len(H) and erronea == 3*len(H), "ejemplo de clase cero")
            ejemplo = (len(H), Z, erronea)
        for t in range(2, len(ETIQUETAS)+1):
            puntos = [x for x in H if D[x] >= t]
            check(all(len(toca[x] & toca[y]) <= 2 for x, y in combinations(puntos, 2)),
                    "triple repetida")
            l = sum(D[x] for x in puntos)
            h = len(puntos)
            check(l*l <= len(ETIQUETAS)*(l+2*h*(h-1)), "cola del grado", t)
        energia += Z
        for x in H:
            # Compensar cada bloque con el precedente y conservar el primer bloque.
            c = [sum(F(valor(p, x), p) for p in g) for g in BLOQUES]
            d = [sum(p in toca[x] for p in g) for g in BLOQUES]
            f = [sum(valor(p, x) for p in g if p in toca[x]) for g in BLOQUES]
            z = sum(f[j]-d[j-1]*c[j]/pesos[j-1] for j in range(1, len(f)))
            ajuste = sum(c[j]*(d[j-1]/pesos[j-1]-D[x]/s) for j in range(1, len(f)))
            check(sum(f)-D[x]*sum(c)/s == z + ajuste + f[0]-D[x]*c[0]/s,
                    "compensación por bloques", x)
        for marca in (H, {x for x in H if x % 2}, {x for x in H if D[x] == 2},
                      {x for x in H if (x*x + D[x]) % 7 < 2}):
            real, independiente = Counter(), Counter()
            for x in H:
                masa = F(D[x]**2, Z)
                for p in ETIQUETAS:
                    clave = (x in marca, p, clase_de_tramo(p, x))
                    if p in toca[x]:
                        real[clave] += masa/D[x]
                    ley = F(1, len(ETIQUETAS)) if mutante else 1/(p*s)
                    independiente[clave] += masa*ley
            check(sum(real.values()) == sum(independiente.values()) == 1, "masa")
            tv = sum((real-independiente).values())
            norma = 0
            for parte in (0, 1):
                for p in ETIQUETAS:
                    for j, ini in enumerate(CORTES[p]):
                        fin = (CORTES[p]+(N+1,))[j+1]
                        neto = sum(D[x]*(S*(p in toca[x])-D[x]*(b//p))
                                   for x in H if ini <= x < fin and (x in marca) == parte)
                        clave = (parte, p, j)
                        observado = real[clave]-independiente[clave]
                        check(observado == F(neto, Z*S), "ley (4)", clave,
                                "observado", observado, "esperado", F(neto, Z*S))
                        norma += abs(neto)
            check(norma == 2*tv*Z*S and 0 <= tv <= 1, "variación total")
            ventaja = max(ventaja, tv)
            ensayos += 1
    check(ventaja > 0 and ejemplo is not None, "ensayo sin contraste")
    return ensayos, energia, str(ventaja), ejemplo


def perturbacion():
    # Promedio de f(d+Y) al cambiar dos clases por todos sus residuos.
    p, q = BLOQUES[0]
    a = F(1, p) + F(1, q)
    medias = []
    for d in range(6):
        total = 0
        for rp, rq in product(range(p), range(q)):
            grado = d + (rp == 1) + (rq == 1)
            total += max(grado-1, 0) - 2*(grado >= 2)
        medias.append(F(total, p*q))
    check(medias[:2] == [-F(1, p*q), -a+F(2, p*q)], "pérdida de un sitio")
    check(all(medias[d] == d-3+a for d in range(2, 6)), "varias incidencias")
    return p*q, len(medias)


def compensacion():
    # Solo se comprueba la vuelta a la máscara y la matriz del anexo.
    # El núcleo finito tiene primer momento p²/2 y carece de banda compacta pequeña.
    ps = ETIQUETAS
    s = sum(F(1, p) for p in ps)
    matriz = {}
    for i, g in enumerate(BLOQUES[1:]):
        anterior = BLOQUES[i]
        masa = sum(F(1, p) for p in anterior)
        for p in g:
            matriz[p, p] = F(1)
            for l in anterior:
                matriz[l, p] = -1/(p*masa)
    check(all(l <= p for l, p in matriz), "orden de las máscaras")
    c = max(F(2), *(sum(abs(v) for (r, p), v in matriz.items() if r == l)
                    for l in ps))
    for p in ps:
        columna = [v/l for (l, q), v in matriz.items() if q == p]
        check(sum(columna) == 0 and sum(map(abs, columna)) <= c/p, "columna", p)
    casos = comparaciones = 0
    for centro in (1, N, -11):
        for recorte in (False, True):
            def mascara(p, x):
                if recorte and p == 41 and x == 3:
                    return -valor(p, x)
                return valor(p, x)

            k = {p: len(CORTES[p])+2*int(recorte and p == 41) for p in ps}
            deltas = {p: min(F(1), F(k[p]*p*p, N)) for p in ps}
            check((deltas[41] == 1) == recorte, "presupuesto truncado")
            costes = Counter()
            for x in I:
                activos = [l for l in ps if (x-centro) % l == 0]
                if not activos:
                    continue
                izq = der = 0
                for p in ps:
                    e4 = abs(2*mascara(p, x)-mascara(p, x-p*p)-mascara(p, x+p*p))
                    menores = [l for l in activos if l <= p]
                    m = sum(abs(matriz.get((l, p), 0)) for l in menores)
                    izq += e4*m
                    der += e4*m*len(menores)
                    for l in menores:
                        costes[l, p] += e4*len(menores)
                check(izq**2 <= 16*c*der, "orden de los productos", centro, x)
                casos += 1
            for p in ps:
                cuenta = sum(l <= p for l in ps)
                for l in ps:
                    if l <= p:
                        borde = 2*(k[p]+1)*(F(p*p, 2*l)*(1+s) + cuenta)/N
                        directo = (1+s)/l + F(cuenta, N)
                        check(F(costes[l, p], 4*N) <= min(borde, directo) <= 8*deltas[p]/l,
                              "borde con compensación", p, l, centro, recorte)
                        comparaciones += 1
    return casos, comparaciones


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        ley = etiquetas(args.self_test)
        if args.self_test:
            print("Mutación no detectada")
            return 1
        resultados = (criba(), arcos(), excepciones(), contraescala(), progresiones(),
                      (armonicos(8), armonicos(128)),
                      bordes(), perturbacion(), compensacion())
    except ErrorDeControl as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK etiquetas", ley, "criba, arcos, escalas, contraste, progresiones, "
          "intersección, bordes, cambios y matriz", *resultados)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
