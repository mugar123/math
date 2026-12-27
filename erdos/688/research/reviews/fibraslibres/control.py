"""Comprobaciones exactas e independientes para la revisión de B-146."""
from fractions import Fraction
from itertools import product
from math import factorial, lcm


def exigir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def distancia(x):
    return abs(x - round(x))


def diferencias(valores):
    """Primera columna de la tabla de diferencias, incluido el orden cero."""
    while valores:
        yield valores[0]
        valores = [b - a for a, b in zip(valores, valores[1:])]


def traslaciones():
    n = 32768
    casos = 0
    for r in range(1, 7):
        den = (1, 2, 3, 5, 7, 11, 13)
        coef = [Fraction((-1)**i * (den[i] + 1), den[i]) +
                Fraction((-1)**(r+i), 103*n**i) for i in range(r+1)]
        for d, q in product((1, 5, 7, 11, 25, 35, 49, 55, 77), (1, 2, 3, 4, 6)):
            h = d*q
            for origen in (1-h, 2-h, 3, 7, n-(r+1)*h):
                xs = [origen + m*h for m in range(1, r+2)]
                exigir(1 <= xs[0] <= xs[-1] <= n, "fuera del intervalo")
                vs = [sum(a*x**i for i, a in enumerate(coef)) for x in xs]
                tabla = list(diferencias(vs))
                for j in range(1, r+1):
                    b = lcm(*den[j+1:r+1])
                    principal = distancia(b*factorial(j)*h**j*coef[j])
                    error = sum(factorial(i)//factorial(i-j) * n**(i-j)
                                * distancia(b*coef[i]) for i in range(j+1, r+1))
                    exigir(principal <= distancia(b*tabla[j]) + h**j*error,
                           f"desplazamiento {d=} {q=} {origen=} {j=}")
                    casos += 1
    # P(x)=(x-1)^2/25 es entero en 1+5m. El término lineal solo no lo es.
    delta = list(diferencias([Fraction((x-1)**2, 25) for x in (6, 11)]))[1]
    exigir(distancia(delta) == 0 < distancia(Fraction(-2, 5)), "negativo racional")
    return casos


def filas():
    # Escalas enteras. Las pruebas tienen denominador 12 y s_B = 18/77.
    a, b = (3, 5), (7, 11)
    perfiles = inversiones = presupuestos = 0
    omitir_r = perder_uno = perder_multiplicidad = False
    for n in (109, 110, 111, 1155, 1156):
        for ra in product(*(range(1, p+1) for p in a)):
            da = [0]*(n+1)
            for p, ap in zip(a, ra):
                for x in range(ap, n+1, p):
                    da[x] += 1
            for rb in product(*(range(1, q+1) for q in b)):
                perfiles += 1
                db = [0]*(n+1)
                for q, aq in zip(b, rb):
                    for x in range(aq, n+1, q):
                        db[x] += 1
                w = sum(max(0, u+v-1) for u, v in zip(da, db))
                cruces = sum(u*v for u, v in zip(da, db))
                soporte = sum(bool(u*v) for u, v in zip(da, db))
                coste_exacto = sum(u for u, v in zip(da, db) if v)
                exigir(soporte <= coste_exacto <= w, "soporte, coste, exceso")
                perder_multiplicidad |= cruces > soporte
                redondeo = abs(15*77*cruces - n*8*18)
                exigir(redondeo < 4*15*77, "redondeo de cuatro productos")

                # Pruebas que dependen de la fila y de los residuos ya elegidos.
                coste = diferencia = error = 0
                resto = [0]*5
                for p, ap in zip(a, ra):
                    xs = range(ap, n+1, p)
                    np = (n-ap)//p+1
                    exigir(len(xs) == np, "longitud de fila")
                    test = [(t*t + p*t + ap + sum(rb)) % 13 for t in range(1, np+1)]
                    cp = sum(test)
                    coste += cp
                    for q, aq in zip(b, rb):
                        u = (1 + (aq-ap)*pow(p, -1, q)) % q
                        ind = list(range(1 + (u-1) % q, np+1, q))
                        directo = [t for t, x in enumerate(xs, 1) if (x-aq) % q == 0]
                        exigir(ind == directo, "índices empezando en 1")
                        perder_uno |= ind != list(range(1 + (u-2) % q, np+1, q))
                        det = 77*sum(test[t-1] for t in ind) - (77//q)*cp
                        diferencia += det
                        error += abs(det)
                        inversiones += 1
                    for x, valor in zip(xs, test):
                        resto[da[x]+db[x]] += db[x]*(12-valor)

                for t in (2, 3, 4):
                    alta = sum(resto[t+1:])
                    baja = sum(resto[:t+1])
                    exigir(12*77*cruces == 18*coste + diferencia + 77*(alta+baja),
                           "partición de cruces con signo")
                    exigir(2*baja <= 12*t*w, "cota por el exceso")
                    exigir(15*(6*77*t*w + 18*coste + 77*alta + error)
                           + 12*redondeo >= 12*n*8*18, "presupuesto con error explícito")
                    omitir_r |= alta > 0
                    presupuestos += 1
    exigir(omitir_r and perder_uno and perder_multiplicidad, "controles negativos")
    return perfiles, inversiones, presupuestos


if __name__ == "__main__":
    d = traslaciones()
    p, i, c = filas()
    print(f"CONTROL_OK diferencias={d} perfiles={p} cambios={i} presupuestos={c}")
