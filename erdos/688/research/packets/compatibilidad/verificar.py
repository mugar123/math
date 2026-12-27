"""B-128. Aritmética exacta, sin librerías externas."""
import sys
from fractions import Fraction as F
from itertools import product


def exigir(ok, motivo):
    if not ok:
        print("VIOLATION:", motivo)
        raise SystemExit(10)


def clase(n, p, a):
    return set(range(a, n+1, p))


def celdas(n, m, h):
    return [set(range(i, min(n+1, i+m*h), m))
            for i in range(1, n+1) if (i-1) % (m*h) < m]


def defecto(z):
    return sum(max(0, v) for v in z)


def ejemplo(mutar):
    n = 19
    ps = [3, 5, 7, 11, 13, 17, 19]
    capas = {0}
    for p in ps:
        filas = [sum(1 << (x-1) for x in clase(n, p, a)) for a in range(1, p+1)]
        capas = {s | f for s in capas for f in filas}
    mejor = max(s.bit_count() for s in capas)
    exigir(mejor == n-1, ('óptimo real', mejor))
    origen = [1, 1, 1, 1, 5, 2, 9]
    filas = [clase(n, p, a) for p, a in zip(ps, origen)]
    altas = set.union(*filas[1:])
    bajas = filas[0]
    bloques = celdas(n, 2, 2)
    movidas = set()
    for b in bloques:
        libres = b - altas
        marcas = b & bajas
        exigir(len(libres) <= len(marcas), ('capacidad', b))
        movidas.update(libres or marcas)
    exigir(len(altas | movidas) == n, 'cobertura incompleta')
    limite = 1 if mutar else 2
    for x, y in zip(sorted(bajas), sorted(movidas)):
        exigir(abs(x-y) <= limite and (x-y) % 2 == 0,
               f'n={n}, marca {x} trasladada a {y}, máximo {limite}')
    exigir(len(movidas) == len(bajas), 'tamaño')
    casos = 0
    for d in (1, 2):
        for a in range(1, n+1):
            for m in range(1, (n-a)//d+2):
                w = set(range(a, a+m*d, d))
                real = filas
                modelo = [movidas] + filas[1:]
                cub = set()
                for p, r, s in zip(ps, real, modelo):
                    exigir(abs(len(w & r)-len(w & s)) <= 2, ('borde', w, p))
                    if p <= m:
                        cub.update(s)
                if m >= 3:
                    exigir(len(w-cub) <= sum(p > m for p in ps), ('huecos', w))
                casos += 1
    print('n=19 óptimo real', mejor, 'modelo', len(altas | movidas), 'ventanas', casos)


def potencial(n, m, h, bajos, altos):
    # Recorre todas las ramas, incluso las que no escogería el algoritmo.
    bs = celdas(n, m, h)
    puntos = set(range(1, n+1))
    pasos = []
    for p in altos + bajos:
        opciones = [(clase(n, p, a), F(1, p)) for a in range(1, p+1)]
        if p == altos[-1]:
            opciones = [(s, w*F(2, 3)) for s, w in opciones] + [(set(), F(1, 3))]
        pasos.append((p, opciones))
    pesos = [{x: sum((w for s, w in op if x in s), F()) for x in puntos}
             for p, op in pasos]
    def prevision(i, libres, marcas):
        u = {x: F(int(x in libres)) for x in puntos}
        for j in range(i, len(pasos)):
            for x in puntos:
                if pasos[j][0] in altos:
                    u[x] *= 1-pesos[j][x]
                else:
                    u[x] -= pesos[j][x]
        return [sum(u[x]-marcas.count(x) for x in b) for b in bs]
    inicial = prevision(0, puntos, [])
    def recorrer(i, libres, marcas):
        z = prevision(i, libres, marcas)
        if i == len(pasos):
            exigir(defecto(z) == sum(max(0, len(b & libres) -
                    sum(x in b for x in marcas)) for b in bs), 'defecto')
            for celda, saldo in zip(bs, z):
                huecos = len((celda & libres) - set(marcas))
                exceso_movil = sum(max(0, marcas.count(x)-int(x in libres))
                                    for x in celda)
                exigir(saldo == huecos-exceso_movil and
                       huecos == max(0, saldo)+min(huecos, exceso_movil),
                       ('cancelación', celda, saldo))
            return 1
        p, op = pasos[i]
        media = [F() for b in bs]
        var = F()
        hojas = 0
        for s, w in op:
            u, v = (libres-s, marcas) if p in altos else (libres, marcas+list(s))
            y = prevision(i+1, u, v)
            for k, valor in enumerate(y):
                media[k] += w*valor
                var += w*(valor-z[k])**2
            hojas += recorrer(i+1, u, v)
        exigir(media == z and var <= (n+p-1)//p, ('previsión', i, z, media, var))
        return hojas
    exigir(len(inicial) == len(bs), 'partición')
    return recorrer(0, puntos, [])


def main():
    if sys.argv[1:] not in ([], ['--self-test']):
        raise SystemExit(2)
    ejemplo(bool(sys.argv[1:]))
    hojas = sum(potencial(n, m, h, [3], [5, 7])
                for n in (7, 11, 19, 31) for m in (1, 2) for h in (1, 2))
    for a, b in product(range(-20, 21), repeat=2):
        exigir(defecto([a, b])-defecto([a+b]) ==
               min(defecto([a, b]), defecto([-a, -b])), ('fusión', a, b))
    print('CONTROL_OK hojas', hojas)


if __name__ == '__main__':
    main()
