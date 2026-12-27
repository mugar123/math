"""B-319. Lee las tablas de Lean, reconstruye una traslación por testigo
y calcula todas las cargas por sumas de progresiones aritméticas.
"""
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from struct import unpack
import json
import re
import sys
import tomllib

RAIZ = Path(__file__).resolve().parents[3]
B, G = 2**32, 2**31
TRAMOS = ((5, 683, 738), (7, 733, 734), (7, 739, 906))
VENTANAS = ((733, 838), (839, 886), (887, 906))
HUELLAS = {
    "SevenCovers.lean": "08fcb2377d296e126fa30f0aba74d0202383793b25f8c951696345ee2fe1fa20",
    "SevenPrices.lean": "79396f312fe6a07a0171a0c479f47d39dfb1972af43e64bf9466eff100cc8273",
    "SevenExact.lean": "ad49cb9df026e0773ec9c48508d292e4ccc5773909a751735132a74f6e49a3b3",
    "research/packets/intermedio_siete/734.json":
        "4fec26d71f062353307df892016dc87f653c942fcedd63622f6de412542f4dd0",
    "research/packets/intermedio_siete/cinco.json":
        "03aaf40130ff820a81d6dd9db7ee5621568f50c15fb431c97619bcb645b45a55",
    "research/packets/testigos_siete/testigos.json":
        "662b26a08d761f30bb4435fe4e0f67b21cd9589e3b7016e84ac3e1e2fd4229c4",
}


class ErrorDePrueba(ValueError):
    pass


def exigir(condicion, causa):
    if not condicion:
        raise ErrorDePrueba(causa)


def criba(tope):
    candidatos = set(range(2, tope + 1))
    for f in range(2, isqrt(tope) + 1):
        candidatos.difference_update(range(f * f, tope + 1, f))
    return sorted(candidatos)


PRIMOS = criba(929)


def leer(ruta):
    return (RAIZ / ruta).read_text(encoding="utf-8")


def originales():
    datos = {}
    for ruta in HUELLAS:
        if ruta.endswith(".json"):
            fuente = json.loads(leer(ruta))
            for fila in fuente if isinstance(fuente, list) else [fuente]:
                q, r, residuos = fila["q"], fila["n"], fila["residuos"]
                exigir(all(type(v) is int for v in [q, r, *residuos]), "tipo de dato")
                exigir((q, r) not in datos, "testigo repetido")
                datos[q, r] = residuos
    exigir(len(datos) == 45, "número de originales")
    return datos


def traslado(pares):
    """t ≡ -a_p módulo p para toda la lista."""
    t, periodo = 0, 1
    for p, a in pares:
        exigir(0 <= a < p, "representante")
        t += periodo * ((-a - t) * pow(periodo, -1, p) % p)
        periodo *= p
    exigir(all((t + a) % p == 0 for p, a in pares), "traslación")
    return t, periodo


def testigo(q, b, r, pares):
    modulos = [p for p, _ in pares]
    exigir(modulos == [p for p in PRIMOS if q <= p <= r], "lista de primos")
    exigir(modulos[-1] == b, "primo indisponible")
    t, periodo = traslado(pares)
    for x in range(1, r + 1):
        exigir(gcd(t + x, periodo) > 1, f"hueco {x}")


def bloques(texto, datos):
    listas = {}
    for q, r, cuerpo in re.findall(
            r"private def w(\d+)_(\d+) : List \(ℕ × ℕ\) :=\s*\[([^\]]*)\]", texto):
        clave = int(q), int(r)
        exigir(clave not in listas, "bloque repetido")
        exigir(re.fullmatch(r"\(\d+,\d+\)(?:,\s*\(\d+,\d+\))*", cuerpo), "par ilegible")
        listas[clave] = [(int(p), int(a)) for p, a in re.findall(r"\((\d+),(\d+)\)", cuerpo)]
    esperadas = set()
    sitios = {5: 0, 7: 0}
    compacto = " ".join(texto.split())
    for q, inicio, fin in TRAMOS:
        cortes = [p for p in PRIMOS if inicio <= p <= fin] + [fin + 1]
        exigir(cortes[0] == inicio, "extremo izquierdo")
        for b, siguiente in zip(cortes, cortes[1:]):
            r = siguiente - 1
            esperadas.add((q, r))
            pares = listas[q, r]
            testigo(q, b, r, pares)
            exigir([a for _, a in pares] == datos[q, r], "procedencia")
            aplicacion = (
                f"private theorem b{q}_{r} : ∀ n : ℕ, {b} ≤ n → n ≤ {r} → Feasible {q} n := "
                f"fun _ ha hb => check_ok (q := {q}) (b := {b}) (r := {r}) "
                f"(k := {isqrt(r)-1}) (ps := w{q}_{r}) (by decide +kernel) ha hb")
            exigir(compacto.count(aplicacion) == 1, "aplicación de check_ok")
            sitios[q] += sum(range(b, r + 1))
    exigir(set(listas) == esperadas and len(listas) == 32, "partición")
    exigir(sum(map(len, listas.values())) == 4350, "total de clases")
    exigir(sitios == {5: 39788, 7: 139647}, "sitios por corte")
    return listas


def bordes(listas, datos):
    def toca(clave, x):
        return [p for p, a in listas[clave] if x % p == a]

    exigir(toca((7, 734), 734) == [7] and not toca((7, 734), 735), "salto 734")
    exigir(toca((5, 738), 31) == [5], "necesidad del 5 en esta lista")
    exigir(toca((7, 742), 450) == [739], "necesidad del nuevo primo")
    exigir(toca((7, 742), 739) == [41], "sitio 739")
    exigir(toca((5, 738), 735) == [19], "sitio 735")
    exigir(not toca((7, 906), 907) and not toca((7, 906), 908), "fin de la lista de 906")
    exigir([p for p in PRIMOS if 733 <= p <= 739] == [733, 739], "cambio de lista")
    for n, r in [(733, 734), (739, 742)]:
        exigir(datos[7, n] != [a for p, a in listas[7, r]], "distinción de testigos")


def triangular(b, d, x):
    """Suma sin retirar el 11, en la clase de x módulo d."""
    h = b // 3
    fin = b - (b - x) % d

    def rampa(t):
        k = max(0, (fin - t + d - 1) // d)
        return k * (fin - t) - d * k * (k - 1) // 2

    return rampa(0) - rampa(h) - rampa(b + 1 - h)


def cifras(z, m):
    exigir(z.bit_length() <= 32 * m, "cifra sobrante")
    return unpack(f"<{m}I", z.to_bytes(4 * m, "little"))


def margen(total, topes):
    diferencia = total - sum(topes)
    exigir(diferencia > 0, "margen insuficiente")
    return diferencia


def fila(b, a, z, c, cantidad):
    exigir(0 < b < 2048 and 0 <= a < 11, "índices de hoja")
    pesos = cifras(z, b)
    exigir(max(pesos) < 2**20, "máscara de pesos")
    exigir(all(v == 0 for x, v in enumerate(pesos, 1) if x % 11 == a), "fase del 11")
    h = b // 3
    total = h * (b + 1 - h) - triangular(b, 11, a)
    exigir(pesos == tuple(0 if x % 11 == a else min(h, x, b + 1 - x)
                          for x in range(1, b + 1)), "forma de los pesos")
    exigir(sum(pesos) == total == z % (B - 1) < G, "peso total")
    exigir(cifras(z % (B**11 - 1), 11)[(a - 1) % 11] == 0, "índice del 11")
    techos = cifras(c, cantidad)
    exigir(max(techos) < G, "guarda")
    return techos, margen(total, techos)


def cargas(p, z, tope, esperadas):
    modulo = (1 << (32 * p)) - 1
    residuo = z % modulo
    exigir(cifras(residuo, p) == esperadas, "cargas cíclicas")
    exigir(tope == max(esperadas), "máximo por primo")
    unidad = modulo // (B - 1)
    mascara = G * unidad

    def permite(t):
        return ((G + t) * unidad - residuo) & mascara == mascara

    exigir(permite(tope) and (tope == 0 or not permite(tope - 1)), "cota no ajustada")


def ventana(b, r, ps, entradas):
    exigir(ps == [p for p in PRIMOS if 11 < p <= r], "primos de la exclusión")
    exigir([a for _, _, a, _ in entradas] == list(range(11)), "anclas")
    filas, diferencias = [], []
    for m, z, a, c in entradas:
        exigir(m == b, "longitud de ventana")
        techos, diferencia = fila(b, a, z, c, len(ps))
        filas.append((a, z, techos))
        diferencias.append(diferencia)

    for i, p in enumerate(ps):
        # Cifra j = clase del sitio x=j+1, primero módulo p, luego módulo 11p.
        bruto = [triangular(b, p, x) for x in range(1, p + 1)]
        descuento = [0] * (11 * p)
        for x in range(1, min(11 * p, b) + 1):
            descuento[x - 1] = triangular(b, 11 * p, x)
        inv = pow(p, -1, 11)
        for a, z, techos in filas:
            neto = tuple(v - descuento[j + p * (((a - j - 1) * inv) % 11)]
                         for j, v in enumerate(bruto))
            cargas(p, z, techos[i], neto)
    return diferencias


def exclusiones(texto):
    cantidad = maximos = 0
    resultados = []
    for b, r in VENTANAS:
        lista = re.findall(rf"private def ps{r} : List ℕ := \[([0-9, ]+)\]", texto)
        tabla = re.findall(rf"private def rows{r} : List Ticket :=\s*\[([^\]]+)\]", texto)
        exigir(len(lista) == len(tabla) == 1, "tablas por bloque")
        ps = list(map(int, lista[0].split(",")))
        entradas = [tuple(int(campo, 0) for campo in registro) for registro in re.findall(
            r"⟨(\d+),(0x[0-9a-f]+),(\d+),(0x[0-9a-f]+)⟩", tabla[0])]
        paso = (f"theorem exclude_{b}_{r} (n : ℕ) (hb : {b} ≤ n) (hr : n ≤ {r}) : "
                f"¬Feasible 11 n := by apply exclude (S := 11) (front := [11]) "
                f"(rest := ps{r}) (vs := rows{r}) _ _ _ hb hr · unfold Prefix "
                f"decide +kernel · apply complete_of_check (k := {isqrt(r)}) "
                "decide +kernel · decide +kernel")
        exigir(" ".join(texto.split()).count(paso) == 1, "aplicación de exclude")
        diferencias = ventana(b, r, ps, entradas)
        resultados.append((min(diferencias), max(diferencias)))
        cantidad += len(entradas) * sum(ps)
        maximos += len(entradas) * len(ps)
    exigir(resultados == [(60, 63), (246, 247), (987, 992)], "márgenes por tramo")
    exigir((cantidad, maximos) == (1975831, 4807), "número de comparaciones")
    # Sensibilidad al extremo superior. Un módulo mayor que b cuesta el peso
    # máximo, alcanzado fuera de cualquier clase del 11 en la meseta central.
    for (b, r), (minimo, _), limite in zip(VENTANAS, resultados, (839, 887, 929)):
        exigir(b + 2 - 2 * (b // 3) > 11, "meseta")
        for p in PRIMOS:
            if p > r:
                minimo -= b // 3
                if minimo <= 0:
                    exigir(p == limite, "primer primo que agota el margen")
                    break
        else:
            raise ErrorDePrueba("sin frontera de precio")
    return cantidad, maximos, resultados


def tipos(texto):
    linea = " ".join(texto.split())
    exigir("def Domain (n : ℕ) : Prop := (733 ≤ n ∧ n ≤ 734) ∨ (739 ≤ n ∧ n ≤ 906) "
           "theorem seven {n : ℕ} (h : Domain n) : Feasible 7 n :=" in linea, "dominio")
    exigir("theorem no_eight {n : ℕ} (h : Domain n) : ¬Feasible 8 n :=" in linea, "corte 8")
    for etiqueta, n, premisa in [("seven", "n", "{n : ℕ} (h : Domain n) "), ("734", "734", "")]:
        valor = f"Real.log 7 / Real.log {n}"
        exigir(f"theorem exact_{etiqueta} {premisa}: epsilonFunction {n} = {valor} :="
               in linea, "supremo")
        exigir(f"theorem split_{etiqueta} {premisa}{{c : ℝ}} : Erdos688Prop {n} c ↔ c < {valor} :="
               in linea, "extremo estricto")


def fuentes():
    for ruta, firma in HUELLAS.items():
        exigir(sha256((RAIZ / ruta).read_bytes()).hexdigest() == firma, f"huella de {ruta}")
    previos = ("CoverData CoverMask CoverCut RealBridge PriceCover PriceWindow PriceLeaf "
               "PricePrime PriceOrder PriceCyclic PricePack").split()
    union = b"".join((RAIZ / (p + ".lean")).read_bytes() for p in previos)
    exigir(sha256(union).hexdigest() ==
           "e23a9f22e524652cb22ac677781c1ebdbfe2386b5866fd8b6af129c1a083bf5d", "premisas")
    lake = tomllib.loads(leer("lakefile.toml"))
    bibliotecas = [lib["name"] for lib in lake["lean_lib"]]
    compuerta = leer("research/lean/compuerta.sh").split()
    total = 0
    for modulo in ["SevenCovers", "SevenPrices", "SevenExact"]:
        exigir(bibliotecas.count(modulo) == lake["defaultTargets"].count(modulo) == 1, "Lake")
        for nombre in re.findall(r"^theorem (\w+)", leer(modulo + ".lean"), re.M):
            exigir(compuerta.count("Erdos688.Seven." + nombre) == 1, "compuerta")
            total += 1
    exigir(total == 17, "teoremas públicos")


def adversarios(cobertura, precios, exacto, listas, datos):
    def cambia(texto, antes, despues):
        exigir(antes in texto, "mutación sin objeto")
        return texto.replace(antes, despues, 1)

    muestra = listas[7, 734]
    anterior = list(zip((p for p, _ in muestra), datos[7, 733], strict=True))
    casos = [
        ("dominio", tipos, cambia(exacto, "739 ≤ n", "735 ≤ n")),
        ("extremo estricto", tipos, cambia(exacto, "734 c ↔ c <", "734 c ↔ c ≤")),
        ("corte 8", tipos, cambia(exacto, "¬Feasible 8 n", "¬Feasible 9 n")),
        ("supremo", tipos, cambia(exacto, "epsilonFunction 734 =", "epsilonFunction 733 =")),
        ("aplicación de check_ok", bloques,
         cambia(cobertura, "ps := w7_734", "ps := w7_742"), datos),
        ("procedencia", bloques, cobertura, {**datos, (7, 734): datos[7, 733]}),
        ("aplicación de exclude", exclusiones,
         cambia(precios, "vs := rows838", "vs := rows886")),
        ("primos de la exclusión", exclusiones, cambia(precios, "827, 829]", "827]")),
        ("anclas", exclusiones, cambia(precios, ",0,0x", ",1,0x")),
        ("longitud de ventana", exclusiones, cambia(precios, "⟨733,", "⟨734,")),
        ("lista de primos", testigo, 7, 733, 734, [*muestra, (733, 0)]),
        ("representante", testigo, 7, 733, 734, [(7, 7), *muestra[1:]]),
        ("primo indisponible", testigo, 7, 738, 742, listas[7, 742]),
        ("hueco 734", testigo, 7, 733, 734, anterior),
        ("hueco 735", testigo, 7, 733, 735, muestra),
        ("hueco 450", testigo, 7, 733, 738, listas[7, 742][:-1]),
        ("fase del 11", fila, 2, 1, 1, 0, 1),
        ("máscara de pesos", fila, 5, 0, 2**20, 0, 1),
        ("guarda", fila, 3, 0, B**2 + B + 1, G, 1),
        ("margen insuficiente", fila, 3, 0, B**2 + B + 1, 3, 1),
        ("máximo por primo", cargas, 2, 1 + B + B**2, 1, (2, 1)),
        ("cargas cíclicas", cargas, 2, 1 + B + B**2, 2, (1, 2)),
        ("cifra sobrante", cifras, B**2, 2),
    ]
    for motivo, prueba, *parametros in casos:
        try:
            prueba(*parametros)
        except ErrorDePrueba as error:
            if str(error) == motivo:
                continue
            raise RuntimeError(f"Se esperaba {motivo}, se obtuvo {error}") from error
        raise RuntimeError(f"Se aceptó el caso de {motivo}")
    print(f"VIOLATION: {len(casos)} alteraciones rechazadas por su causa")
    return 10


def main():
    cobertura, precios, exacto = (leer(f"Seven{p}.lean") for p in ["Covers", "Prices", "Exact"])
    datos = originales()
    tipos(exacto)
    listas = bloques(cobertura, datos)
    bordes(listas, datos)
    if sys.argv[1:] == ["--self-test"]:
        return adversarios(cobertura, precios, exacto, listas, datos)
    exigir(not sys.argv[1:], "opción desconocida")
    n, m, margenes = exclusiones(precios)
    fuentes()
    print("CONTROL_OK 32 listas, 4350 clases, 170 valores,", n, "cargas,", m, "máximos,", margenes)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, IndexError, OSError) as exc:
        print("VIOLATION:", str(exc)[:160])
        sys.exit(10)
