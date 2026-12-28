#!/usr/bin/env python3
"""B-341. Lectura independiente, extremos enteros y márgenes racionales."""

from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import cache
from hashlib import sha256
from itertools import combinations, product
from math import isqrt, prod
from pathlib import Path
import re


class Fallo(Exception):
    """Falsación de una comprobación."""


def exigir(condicion, razon):
    if not condicion:
        raise Fallo(razon)


def fuentes():
    raiz = Path(__file__).resolve().parents[3]
    recortes = raiz / "research/statement_checks/lectura30"
    for nombre, huella in (
        ("fuentes", "b5b7129742d5b66f9f1a7d480e9873d427c6dcd92f9d251cf5a5aec3ce5a9105"),
        ("premisas", "99c7e809b51bfb2d721d388b3d12e70bf555f140eea52260585fa61f34a0c661"),
    ):
        datos = (recortes / (nombre + ".sha256")).read_bytes()
        exigir(sha256(datos).hexdigest() == huella, "manifiesto de " + nombre)
        for linea in datos.decode().splitlines():
            firma, archivo = linea.split("  ")
            ruta = (raiz if archivo.endswith(".lean") else recortes) / archivo
            exigir(sha256(ruta.read_bytes()).hexdigest() == firma, "cambio en " + archivo)
    # Contrastar los tipos completos, incluidos binders e hipótesis, antes del término.
    for archivo, cantidad in (("tipos.txt", 18), ("premisas.txt", 22)):
        recorte = (recortes / archivo).read_text()
        firmas = re.findall(r"^theorem (\w+)\b(.*?)(?=^\S|\Z)", recorte, re.M | re.S)
        exigir(len(firmas) == cantidad, "número de firmas en " + archivo)
        for nombre, resto in firmas:
            candidatos = [linea.split(" · ")[0] for linea in recorte.split("\n\n")[0].splitlines()
                          if " · " in linea and nombre in linea.split(" · ")[-1].split()]
            exigir(len(candidatos) == 1, "módulo de " + nombre)
            texto = (raiz / candidatos[0]).read_text()
            original = re.search(r"^theorem " + nombre + r"\b(.*?) :=", texto, re.M | re.S)
            exigir(original and original[1].rstrip() == resto.rstrip(), "firma de " + nombre)
            if archivo == "tipos.txt":
                exigir("namespace Erdos688.Seventh\n" in texto, "espacio de nombres")
                exigir("#print axioms " + nombre in texto, "auditoría de " + nombre)


@cache
def primos(m):
    return tuple(p for p in range(2, m + 1) if all(p % i for i in range(2, isqrt(p) + 1)))


@cache
def uniones(m, modulos):
    """Todas las uniones posibles, con el bit i-1 para el entero i."""
    salidas = {0}
    for q in modulos:
        clases = [0] * q
        for i in range(1, m + 1):
            clases[i % q] |= 1 << (i - 1)
        salidas = {u | c for u in salidas for c in clases}
    return salidas


def minimo(m, k):
    return min(u.bit_count() for u in uniones(m, tuple(q for q in primos(m) if q > k)))


def completar():
    # Módulos incluso compuestos. El máximo existe por enumeración de todas las clases.
    for longitud in range(6):
        for modulos in combinations(range(2, 7), longitud):
            posibles = uniones(7, modulos)
            for x in range(128):
                libres = max((x & ~u).bit_count() for u in posibles)
                exigir(libres * prod(modulos) >= x.bit_count() * prod(q - 1 for q in modulos),
                       "conservación de un subconjunto")
    casos = 0
    for m in range(11):
        for k, p in product(range(m + 3), repeat=2):
            nuevos = [q for q in primos(p) if k < q]
            exigir((m - minimo(m, p)) * prod(q - 1 for q in nuevos)
                   <= (m - minimo(m, k)) * prod(nuevos), "completado uniforme")
            casos += 1
        for p, v in product(range(m + 2), range(5)):
            if m * v <= 10:
                exigir(v * minimo(m, p) <= minimo(v * m, p), "bloques consecutivos")
    exigir((minimo(6, 2), minimo(6, 3)) == (2, 1), "coste de incluir el 3")
    cubo = uniones(8, (5, 7))
    exigir((minimo(8, 4), max(x.bit_count() for x in cubo)) == (1, 4),
           "mínimo frente a una sola elección favorable")
    exigir(casos == 814, "malla del completado")


def filas():
    # Para cada pareja de clases se contrasta la congruencia índice por índice.
    casos = 0
    for n in range(2, 161):
        for p in primos(isqrt(n)):
            if p**25 <= n**9:
                continue
            m = n // p
            exigir(m**9 < p**16 and p <= m and isqrt(n) <= m, "longitud de fila")
            for q in primos(m):
                if q <= p:
                    continue
                inv = pow(p, -1, q)
                for rp, rq in product(range(p), range(q)):
                    r = rp or p
                    b = (1 + (rq - r) * inv) % q
                    imagen = {r + p * (i - 1) for i in range(1, m + 1) if i % q == b}
                    directos = {i for i in range(r, n + 1, p) if i % q == rq}
                    exigir(imagen == {i for i in directos if i < r + p*m}, "índice trasladado")
                    casos += 1
    exigir(casos == 29686, "malla de filas")


def globales(n, a, propia=False):
    ps = [p for p in primos(n) if p**25 > n**9]
    activas = perdida = huecos = 0
    for x in range(1, n + 1):
        aciertos = [p for p in ps if (a(p) - x) % p == 0]
        huecos += not aciertos
        perdida += max(0, len(aciertos) - 1)
        activas += sum(any(p - int(propia) < q <= n//p for q in aciertos)
                       for p in aciertos if p*p <= n)
    exigir(activas <= perdida,
           f"n={n}, contar la propia fila da {activas} activaciones y pérdida {perdida}")
    longitudes = sum(len(range(a(p) % p or p, n + 1, p)) for p in ps)
    techo = sum((n + p - 1)//p for p in ps)
    exigir(n + perdida == longitudes + huecos <= techo + huecos, "huecos y techos")
    return activas, perdida


def extremos():
    for n in range(1, 161):
        for a in (lambda p: 0, lambda p: 1, lambda p: p*p+3, lambda p: p//2):
            globales(n, a)
    exigir(globales(35, lambda p: 0) == (1, 1), "el socio q=n/p entra en la fila")
    # En n=3 el umbral log_3(2) excluye al 2. El 3 sigue disponible.
    exigir(7 in uniones(3, (2, 3)) and 7 not in uniones(3, (3,)), "supremo no alcanzado")
    exigir(3 not in uniones(2, (2,)), "conjunto vacío de exponentes en n=2")
    # El desplazamiento puede superar tanto a b como al módulo.
    for q in primos(37):
        for a, b in product((0, 1, q - 1, 2*q + 3, 10**8), range(q)):
            g = b + q - a % q
            exigir(0 <= g and (a + g) % q == b, "resta truncada del bloque")


def log_intervalo(x, pasos=88):
    """Serie positiva de -log(1-r), con el resto acotado por una geométrica."""
    exigir(x >= 1, "dominio de la serie")
    r = 1 - 1 / Q(x)
    termino = r
    suma = Q(0)
    for k in range(1, pasos + 1):
        suma += termino / k
        termino *= r
    return suma, suma + termino / ((pasos + 1) * (1 - r))


def nucleo():
    # n=2^20. Se decide la banda por potencias enteras. Los logaritmos se
    # encierran en unidades de 10^-14 con redondeos dirigidos.
    n, escala = 2**20, 10**14
    banda = [p for p in primos(isqrt(n)) if n**2 < p**5 and p**16 <= n**7]
    lo2, hi2 = log_intervalo(2)
    inferior = (Q(45, 4)*lo2 - 7) * escala
    superior = (Q(45, 4)*hi2 - 7) * escala
    a, b = int(inferior), int(superior) + 1
    exigir(0 < a <= b and banda, "origen del telescopio")
    for p in reversed(banda):
        h = p.bit_length() - 1
        li, ls = log_intervalo(Q(p, 2**h), 56)
        li = int((li + h*lo2) * escala)
        ls = int((ls + h*hi2) * escala) + 1
        d, e = li//p, ls//p + 1
        exigir(b + e <= 20*lo2*escala - ls, "denominador del núcleo")
        bajo = log_intervalo(1 + Q(d, b), 12)[0]
        alto = log_intervalo(1 + Q(e, a), 12)[1]
        exigir(Q(e, a+d) <= bajo <= alto < Q(d, b), "peso propio de la suma")
        a += d
        b += e
    exigir(b <= 12 * lo2 * escala, "cierre de la suma variable")
    exigir(len(banda) == 28, "extremos de la banda")


def margenes():
    ancho = 10**7
    eta = Q(1, ancho)
    c = Q(6, 7) + Q(1, 10**6)
    f = (Q(6, 7) + eta) * (1 + eta)**2
    exigir((c-f)*ancho >= 1 and c*Q(7, 6) > 1, "precio de bloques y signo")
    for j in (0, 1, 7, 31):
        m = 8**j
        for v in (ancho, 8*ancho-1):
            for r in (v*m, (v+1)*m-Q(1, 13)):
                indice = ((int(r)//ancho).bit_length()-1)//3
                exigir(j == indice and ancho*m <= r < 8*ancho*m, "salto de cubo")
                for t in (1, Q(7, 6), Q(3, 2)):
                    exigir((1-c*t)*r <= v*(1-f*t)*m, "descartar la cola")
    u, v, k, h = map(Q, ("0.10536050", "0.08961214", "0.06453853", "1.02167904"))
    exigir(log_intervalo(Q(10, 9))[0] > u and log_intervalo(Q(35, 32))[0] > v,
           "masas inferiores")
    exigir(log_intervalo(Q(16, 15))[1] < k and log_intervalo(Q(100000, 35999))[1] < h,
           "núcleo y techos")
    w = Q("0.02168530")
    g = (1-c)*u + v - 3*c*(k + Q(1, 10**8))/2
    exigir(g == Q(15179720482183, 700000000000000) and g > w, "margen de pérdida")
    exigir((1+w-h)*10**6 == Q(313, 50) > 6, "margen de huecos")
    exigir((1+w-log_intervalo(Q(10**7, 3599899))[0])*10**6 < 6,
           "sensibilidad del margen redondeado al corte")


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        fuentes()
        globales(25, lambda p: 0, propia=args.self_test)
        if args.self_test:
            raise RuntimeError("se aceptó la mutación")
        completar()
        extremos()
        filas()
        nucleo()
        margenes()
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
