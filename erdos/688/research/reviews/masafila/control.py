"""Revisión de B-150. Cálculo finito independiente con fracciones exactas."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product


def exigir(ok, motivo):
    if not ok:
        print("VIOLATION:", motivo)
        raise SystemExit(10)


def coef(t):
    return F(t*t, 4*(t-1))


def grados():
    total = 0
    for r in range(4, 129):
        t = F(r, 2)
        m = int(t)
        maximo = F(0)
        for d in range(m+1):
            for j in range(d+1):
                k = d-j
                exigir(j*k <= coef(t)*max(d-1, 0), (t, j, k))
                if d >= 2:
                    maximo = max(maximo, F(j*k, d-1))
                total += 1
        exigir(maximo == F(m*m//4, m-1) <= coef(t) <= t/2, "óptimo entero")
        exigir((maximo == coef(t)) == (r % 4 == 0), "paridad")
    return total


def perfil(n, A, B, a, pesos, umbrales, alterar=False):
    filas = {p: set(range(1+(a[p]-1) % p, n+1, p)) for p in A+B}
    sa, sb = (sum((F(1,p) for p in grupo), F(0)) for grupo in (A, B))
    h = len(A)*len(B)
    largo = sum(len(filas[p]) for p in A)
    W = J = indicador = 0
    datos = []
    for x in range(1, n+1):
        ps = [p for p in A if (a[p]-x) % p == 0]
        k = sum((a[q]-x) % q == 0 for q in B)
        j = len(ps)
        W += max(0, j+k-1)
        J += j*k
        indicador += j*bool(k)
        datos.extend((p, x, j+k, k) for p in ps)
    exigir(len(datos) == largo and abs(largo-n*sa) <= len(A)-sa, "longitud")
    exigir(abs(J-n*sa*sb) <= h-sa*sb and indicador <= W, "pares e indicador")
    exigir(abs(J-sb*largo) <= h-len(A)*sb, "redondeo por fila")
    for peso in pesos:
        u = {(p,x): peso(p,x) for p in A for x in filas[p]}
        C = sum(u.values(), F(0))
        U = sum(k*u[p,x] for p,x,d,k in datos)
        errores = [sum(u[p,x] for x in filas[p] & filas[q])
                   - F(sum(u[p,x] for x in filas[p]), q) for p in A for q in B]
        E = sum(map(abs, errores))
        exigir(sum(errores) == U-sb*C, "suma con signo")
        ahorro = 1-C/largo if largo else F(1)
        for t in umbrales:
            R = sum((bool(k) if alterar else k)*(1-u[p,x])
                    for p,x,d,k in datos if d > t)
            exigir(J <= coef(t)*W + U + R, f"truncación J={J} W={W} U={U} R={R}")
            alta = sum(k for p,x,d,k in datos if d > t)
            baja_recogida = sum(k*u[p,x] for p,x,d,k in datos if d <= t)
            exigir(0 <= sb*C+E+R-alta == baja_recogida+E-sum(errores),
                   "mínimo con prueba cero")
            exigir(n*sa*sb <= coef(t)*W + sb*C + R + E + h, "sharp_bound")
            red = h-(1-ahorro)*len(A)*sb-ahorro*sa*sb
            exigir(ahorro*n*sa*sb <= coef(t)*W + R + E + red, "pérdida y redondeo")
            yield C, U, R, E, W, J


def fronteras(alterar):
    A, B = (3, 5, 7), (11, 13, 17)
    exigir(2**25 <= 17**9 < 3**25, "corte")
    casos = list(perfil(17, A, B, dict.fromkeys(A+B, 9), [lambda p,x: F(1,8)],
                        [2, F(11,2), 6], alterar))
    c, u, r, _, w, j = casos[0]
    exigir((c,u,r,w,j) == (F(11,8), F(9,8), F(63,8), 5, 9), "seis aciertos")
    exigir(w+u+r/3 < j and casos[1][2] == r and casos[2][2] == 0, "umbral estricto")
    ejemplo = list(perfil(1, (2,3), (5,7), dict.fromkeys((2,3,5,7), 1),
                          [lambda p,x: F(1,2) if p == 2 else F(1,4)], [3,4]))
    exigir(ejemplo[0][:3] == (F(3,4), F(3,2), F(5,2)) and ejemplo[1][2] == 0, "Lean")
    for p,q in ((2,3), (11,13), (31,37)):
        for signo in (-1, 1):
            a = int(signo > 0)
            _,_,_,_,w,j = next(perfil(p*q+signo, (p,), (q,), {p:a, q:a},
                                       [lambda p,x: 0], [2]))
            exigir(j == w == 1+signo, "extremos del redondeo")
    for A,B in (((), (2,)), ((2,), ()), ((), ())):
        exigir(next(perfil(10, A, B, {2:0}, [lambda p,x: 0], [2])) == (0,)*6,
               "familia vacía")
    c,u,r,e,w,j = next(perfil(12, (2,), (3,), {2:0,3:0},
                              [lambda p,x: int(x % 3 == 0)], [2]))
    exigir((c,u,r,e,w,j) == (2,2,0,F(4,3),2,2) and w*F(1,3)+1 < j,
           "discrepancia del indicador")
    seleccion = {3,6,9,12,18,21,5,10,1,2,4,7,8,11,13}
    c,u,_,e,_,_ = next(perfil(60, (2,), (3,5), {2:0,3:0,5:0},
                             [lambda p,x: int(x//2 in seleccion)], [2]))
    exigir((c,u,e) == (15,8,2) and u == F(8,15)*c, "cancelación entre módulos")
    z = F(8,17)
    inferior = 2*sum(z**i/i for i in (1,3,5,7))-1
    superior = inferior + 2*z**9/(9*(1-z*z))
    exigir(F(5,252) < F(1,50) < inferior < superior < F(217,10000)
           < F(10,429)-F(3,2000), "margen condicional en 9/25")


if __name__ == "__main__":
    cli = ArgumentParser()
    cli.add_argument("--self-test", action="store_true", help="olvidar la multiplicidad de B")
    fronteras(cli.parse_args().self_test)
    ternas = grados()
    pesos = [lambda p,x: 0, lambda p,x: 1, lambda p,x: F((p+2*x) % 5,4)]
    umbrales = [F(i,2) for i in range(4,10)]
    primos = (2,3,5,7)
    pruebas = sum(1 for n in (0,1,25,210,211) for a in product(*map(range, primos))
                  for _ in perfil(n, primos[:2], primos[2:], dict(zip(primos,a)), pesos, umbrales))
    print(f"CONTROL_OK ternas={ternas} presupuestos={pruebas} fronteras=OK")
