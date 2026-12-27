"""Revisión independiente B-322. Solo lee fuentes y datos locales."""
from functools import cache
from hashlib import sha256
from itertools import product
from math import isqrt, prod
from pathlib import Path
import json
import lzma
import re
import struct
import sys

ROOT = Path(__file__).resolve().parents[3]
PK = ROOT / 'research/packets'
FINES = (838, 886, 906, 936, 946, 952, 1008, 1062, 1116, 1180, 1228, 1258, 1276, 1282, 1290)


def check(ok, why):
    if not ok:
        raise ValueError(why)


def huellas():
    cat = json.loads((ROOT / 'docs/research/priority-state.json').read_bytes())
    ficha, = [e for e in cat['cards'] if e['id'] == 'B-322']
    relevo, = [e for e in cat['handoffs'] if e['id'] == 'B-322' and e['role'] == 'producer']
    datos = ficha['sources'] | relevo['evidence']
    for nombre in ('RealBridge', 'PricePack', 'PriceCyclic', 'PriceOrder', 'PricePrime',
                   'PriceLeaf', 'PriceWindow'):
        datos[nombre + '.lean'] = None
    lista = []
    for ruta, h in sorted(datos.items()):
        d = sha256((ROOT / ruta).read_bytes()).hexdigest()
        check(h is None or h == d, ruta)
        lista.append(f'{d}  {ruta}\n')
    check(sha256(''.join(lista).encode()).hexdigest() ==
          '0b7433b804b3f984925b3624143af9bbfab89ba8e460282b3c7260f60a42bbb5', 'manifiesto')


def criba(tope):
    fuera = {0, 1}
    for p in range(2, isqrt(tope) + 1):
        if p not in fuera:
            fuera.update(range(p*p, tope+1, p))
    return [p for p in range(tope+1) if p not in fuera]


PRIMOS = criba(2477)


def primos(lo, hi):
    return [p for p in PRIMOS if lo <= p <= hi]


def cubre(q, b, r, pares):
    check([p for p, _ in pares] == primos(q, r) and pares[-1][0] == b, 'primos del testigo')
    libres = set(range(1, r+1))
    for p, a in pares:
        check(0 <= a < p, 'residuo')
        libres.difference_update(range(a or p, r+1, p))
    check(not libres, 'sitio libre')


def unir(texto, q, tramos, inicio, fin):
    # Leer recursivamente el árbol real sin suponer que las mitades son iguales.
    tokens = iter(texto.replace(')', ' ) ').replace('(', ' ( ').split())

    def visitar(b, r):
        cabeza = next(tokens)
        if cabeza != '(':
            check(cabeza == f'b{q}_{r}' and tramos.get(r) == b, 'hoja de join')
            return
        check([next(tokens) for _ in range(4)] == ['join', '(', 'b', ':='], 'join')
        t = int(next(tokens))
        check(b <= t < r and next(tokens) == ')', 'división de join')
        visitar(b, t)
        visitar(t+1, r)
        check(next(tokens) == ')', 'cierre de join')

    visitar(inicio, fin)
    check(next(tokens, None) is None, 'sobrante de join')


def listas(texto, q, inicio, fin, datos):
    bases = primos(inicio, fin)
    tramos = {sig-1: p for p, sig in zip(bases, bases[1:]+[fin+1])}
    origen = {d['n']: d for d in datos if d['n'] in tramos}
    check(len(origen) == len(tramos), 'extremos JSON')
    t = texto.split(f'private def w{q}_{min(tramos)} :', 1)[1]
    total = 0
    for r, b in tramos.items():
        literal, t = t.split(']', 1)
        check(literal.startswith(' List (ℕ × ℕ) :=\n  ['), 'tipo lista')
        pares = [tuple(map(int, x.strip()[1:-1].split(',')))
                 for x in re.split(r',\s+(?=\()', literal.split('[')[1])]
        cubre(q, b, r, pares)
        check(origen[r] == dict(n=r, q=q, residuos=[a for _, a in pares]), 'fuente del testigo')
        total += len(pares)
        aplicacion = f"""private theorem b{q}_{r} : ∀ n : ℕ, {b} ≤ n → n ≤ {r} → Feasible {q} n :=
  fun _ ha hb => check_ok (q := {q}) (b := {b}) (r := {r}) (k := {isqrt(r)-1}) (ps := w{q}_{r})
    (by decide +kernel) ha hb"""
        sig = (f'private def w{q}_{next(x for x in tramos if x > r)} :' if r < fin else
               f'theorem cover_{inicio}_{fin} : ∀ n : ℕ, {inicio} ≤ n → n ≤ {fin} → Feasible {q} n :=')
        check(t.startswith('\n\n'+aplicacion+'\n\n'+sig), 'aplicación de check_ok')
        t = t[len(aplicacion)+len(sig)+4:]
    unir(t.split('\n\n', 1)[0], q, tramos, inicio, fin)
    return len(tramos), total, sum(tramos)


def exacto(texto):
    check('def Domain (n : ℕ) : Prop :=\n  (733 ≤ n ∧ n ≤ 734) ∨ (739 ≤ n ∧ n ≤ 1290)' in texto,
          'dominio')
    check('theorem split_seven {n : ℕ} (h : Domain n) {c : ℝ} :\n'
          '    Erdos688Prop n c ↔ c < Real.log 7 / Real.log n := by' in texto, 'estricto')
    check('theorem exact_seven {n : ℕ} (h : Domain n) :\n'
          '    epsilonFunction n = Real.log 7 / Real.log n := by' in texto, 'supremo')
    for s in ('Seven.cover_739_906 n h hu', 'cover_907_1870 n (by omega) hr',
              'Seven.cover_lower (by decide : 7 ≤ 11) (cover_1871_2477 n (by omega) hr)',
              'Seven.no_eleven h hu', 'no_eleven_1290 (by omega) hr',
              'Seven.cover_733_734 n hl hr', 'cover_739_1870 hl (by omega)',
              'apply no_eleven_733_1290 (n := n)', '¬Feasible 8 n',
              'exact_at hn (by decide) (seven h) (no_eight h)',
              'Seven.split_at (c := c) hn (by decide) (seven h) (no_eight h)'):
        check(texto.count(s) == 1, 'empalme')


def casos(texto):
    _, t = texto.split('theorem no_eleven_1290 {n : ℕ} (h : 907 ≤ n) (hr : n ≤ 1290) :\n'
                       '    ¬Feasible 11 n := by\n')
    for ant, r in zip(FINES[2:], FINES[3:]):
        if r < 1290:
            s = (f'  by_cases h{r} : n ≤ {r}\n'
                 f'  · exact exclude_{ant+1}_{r} n (by omega) h{r}\n')
        else:
            s = f'  exact exclude_{ant+1}_{r} n (by omega) hr\n'
        check(t.startswith(s), 'casos de exclusión')
        t = t[len(s):]
    check(t.strip() == 'end Erdos688.Tables', 'fin de exclusión')


def cifras(h, m):
    check(h.startswith('0x') and 0 < len(h)-2 <= 8*m, 'longitud hexadecimal')
    return struct.unpack(f'<{m}I', int(h, 16).to_bytes(4*m, 'little'))


def tabla(texto, b, r, F, R):
    if r < 907:
        front, rest, vs = '[11]', f'ps{r}', f'rows{r}'
    else:
        front, rest, vs = f'front{r}', f'rest{r}', f'table{r}'
        check(f'private def {front} : List ℕ := {F}\n' in texto, 'prefijo')
    check(f'private def {rest} : List ℕ := {R}\n' in texto, 'cola de primos')
    _, t = texto.split(f'private def {vs} : List Ticket :=\n  [')
    lit, t = t.split(']', 1)
    check(t.startswith(f"""

theorem exclude_{b}_{r} (n : ℕ) (hb : {b} ≤ n) (hr : n ≤ {r}) :
    ¬Feasible 11 n := by
  apply exclude (S := {prod(F)}) (front := {front}) (rest := {rest}) (vs := {vs}) _ _ _ hb hr
  · unfold Prefix
    decide +kernel
  · apply complete_of_check (k := {isqrt(r)})
    decide +kernel
  · decide +kernel
"""), 'aplicación de exclude')
    filas = []
    for ticket in lit.split(',\n   '):
        check(ticket[0] == '⟨' and ticket[-1] == '⟩', 'literal')
        m, z, a, c = ticket[1:-1].split(',')
        check(0 < int(m) <= b < 2048 and 0 <= int(a) < prod(F), 'ventana')
        filas.append((int(a), cifras(z, int(m)), cifras(c, len(R))))
    return filas


def cargas(w, p):
    s = [0]*p
    for i, v in enumerate(w):
        s[i % p] += v
    return s


@cache
def unos(p, bits):
    return ((1 << (bits*p))-1)//((1 << bits)-1)


def maximos(w, R, caps, directo):
    check(len(caps) == len(R), 'número de máximos')
    if directo:
        check(tuple(max(cargas(w, p)) for p in R) == caps, 'máximos')
        return
    # Sumar trozos consecutivos de p palabras, sin reducción cíclica.
    tope = max(w)*((len(w)+R[0]-1)//R[0])
    ancho, fmt = (2, 'H') if tope < 32768 else (4, 'I')
    G = 1 << (8*ancho-1)
    check(tope < G and max(caps) < G, 'acarreo')
    raw = struct.pack(f'<{len(w)}{fmt}', *w)
    for p, c in zip(R, caps):
        k = ancho*p
        suma = sum(int.from_bytes(raw[i:i+k], 'little') for i in range(0, len(raw), k))
        uno = unos(p, 8*ancho)
        # s + G - 1 - c está en [0,2G-2]. Verificar a la vez todo s ≤ c y algún s ≥ c.
        alto = G*uno
        z = suma + (G-1-c)*uno
        check((z & alto) == 0 and ((z+uno) & alto) != 0, 'máximos')


def hoja(F, R, fila, directo=False):
    a, w, c = fila
    check(max(w) < 1 << 20 and sum(w) < 1 << 31, 'peso')
    check(all(v == 0 or all((x-a) % p for p in F) for x, v in enumerate(w, 1)), 'clase inicial')
    maximos(w, R, c, directo)
    delta = sum(w)-sum(c)
    check(delta > 0, 'margen')
    return delta


def fases(b, F, filas):
    vistos = set()
    for a, w, _ in filas:
        for t in range(b-len(w)+1):
            for j in (a+t, len(w)+1-a+t):
                vistos.add(tuple(j % p for p in F))
    check(vistos == set(product(*(range(p) for p in F))), 'fases')


def frontera(filas):
    # Todas las ventanas de la última tabla compatibles con la fase central en 1291.
    par = []
    directas, recortadas, holgadas = set(), set(), set()
    saldos = []
    for a, w, c in filas:
        m = len(w)
        delta = sum(w)-sum(c)
        saldos.append(delta-max(w))
        for p in (11, 13, 17):
            ceros = [j for j, v in enumerate(cargas(w, p)) if not v]
            check(ceros == [(a-1) % p], 'ancla única')
        for t in range(1284-m):
            js = ((a+t) % 2431, (m+1-a+t) % 2431)
            directas.add(js[0])
            if t < 1283-m:
                recortadas.update(js)
            if delta > 1:
                holgadas.update(js)
        for t in range(1292-m):
            for j, v in ((a+t, w), (m+1-a+t, w[::-1])):
                if (j-646) % 2431 == 0:
                    par.append((a, t, (0,)*t + v + (0,)*(1291-m-t)))
    check([(a, t) for a, t, _ in par] == [(641, 5), (641, 10)], 'fase central')
    check(max(saldos) == -109, 'entrada de 1291')
    check(tuple(map(len, (directas, recortadas, holgadas))) == (1220, 2387, 2247), 'traslados')
    A, B = [v for _, _, v in par]
    check(A == B[::-1] and sum(A) == 343452, 'reflejo')
    D = [0]*1291
    suma = tuple(x+y for x, y in zip(A, B))
    for p in primos(19, 1290):
        s = cargas(suma, p)
        for i in range(s.index(max(s)), 1291, p):
            D[i] += 1
    a, b = [sum(d*v for d, v in zip(D, w)) for w in (A, B)]
    check((a, b) == (343351, 343363), 'cobro común')
    sitios = [i+1 for i, d in enumerate(D)
              if d == 0 and a+A[i] > 343452 and b+B[i] > 343452]
    check(len(sitios) == 261 and 499 in sitios and A[498] == B[498] == 512, 'sitio 499')


def precios(nuevo, viejo, directo):
    casos(nuevo)
    origen = {}
    if directo:
        bloques, _ = json.loads(lzma.decompress((PK / 'once_trece/datos.json.xz').read_bytes()))
        origen = {r: (b, k, W) for q, b, r, k, W in bloques if q == 11}
        check(sorted(origen) == list(FINES[6:]), 'bloques B-313')
    resumen = []
    for ant, r in zip((732,)+FINES, FINES):
        b = ant+1
        k = 11 if r <= 952 else 13 if r <= 1062 else 17
        F, R = primos(11, k), primos(k+1, r)
        filas = tabla(viejo if r <= 906 else nuevo, b, r, F, R)
        if k == 11:
            triangulo = [(a, tuple(min(x, b+1-x, b//3) if x % 11 != a else 0
                                   for x in range(1, b+1))) for a in range(11)]
            check([(a, w) for a, w, _ in filas] == triangulo, 'triángulo')
        elif directo:
            check(origen[r] == (b, k, [[a, list(w), list(c)] for a, w, c in filas]), 'origen B-313')
        fases(b, F, filas)
        margenes = [hoja(F, R, f, directo) for f in filas]
        if r == 1290:
            frontera(filas)
        if r > 906:
            resumen.append((len(filas), sum(len(w) for _, w, _ in filas), len(filas)*len(R),
                            len(filas)*sum(R), prod(F), margenes.count(1)))
        if directo:
            print(b, r, len(filas), len(R), min(margenes), max(margenes), margenes.count(1))
    return tuple(map(sum, zip(*resumen)))


def negativas(s7, s11, nuevo, ex, datos):
    causas = []

    def rechazar(motivo, prueba, *args):
        try:
            prueba(*args)
        except ValueError as e:
            if str(e) != motivo:
                raise RuntimeError(f'{motivo} falló por {e}') from e
            causas.append(motivo)
            return
        raise RuntimeError('mutación aceptada en '+motivo)

    for antes, despues, causa in [('(907,622)', '(907,621)', 'sitio libre'),
                                  ('(907,622)', '(907,907)', 'residuo'),
                                  ('(11,5)', '(7,5)', 'primos del testigo'),
                                  ('(907,622)', '(905,622)', 'primos del testigo'),
                                  ('ps := w7_910', 'ps := w7_918', 'aplicación de check_ok'),
                                  ('b := 907', 'b := 906', 'aplicación de check_ok'),
                                  ('join (b := 1372)', 'join (b := 1373)', 'hoja de join')]:
        rechazar(causa, listas, s7.replace(antes, despues, 1), 7, 907, 1870, datos[0])
    rechazar('aplicación de check_ok', listas, s11.replace('ps := w11_1872', 'ps := w11_1876'),
             11, 1871, 2477, datos[1])
    rechazar('sitio libre', listas, s11.replace('(2477,2476)', '(2477,2475)'),
             11, 1871, 2477, datos[1])
    for antes, despues, causa in [('vs := table936', 'vs := table946', 'aplicación de exclude'),
                                  ('S := 11', 'S := 13', 'aplicación de exclude'),
                                  ('front936 : List ℕ := [11]', 'front936 : List ℕ := [13]', 'prefijo'),
                                  ('919, 929]', '919]', 'cola de primos'),
                                  ('⟨907,', '⟨908,', 'ventana')]:
        rechazar(causa, tabla, nuevo.replace(antes, despues, 1), 907, 936, [11], primos(13, 936))
    rechazar('casos de exclusión', casos, nuevo.replace('h936 : n ≤ 936', 'h936 : n ≤ 937'))
    for antes, despues, causa in [('739 ≤ n', '735 ≤ n', 'dominio'), ('c < Real', 'c ≤ Real', 'estricto'),
                                  ('= Real.log 7', '= Real.log 11', 'supremo'),
                                  ('7 ≤ 11', '11 ≤ 7', 'empalme')]:
        rechazar(causa, exacto, ex.replace(antes, despues, 1))
    F, R = [11, 13, 17], primos(19, 1290)
    filas = tabla(nuevo, 1283, 1290, F, R)
    a, w, c = filas[0]
    rechazar('fase central', frontera, filas[1:])
    rechazar('fases', fases, 1283, F, filas[1:])
    rechazar('fases', fases, 1282, F, filas)
    rechazar('peso', hoja, F, R, (a, (1 << 20,)+w[1:], c))
    rechazar('clase inicial', hoja, F, R, (a+1, w, c))
    for d in (1, -1):
        rechazar('máximos', hoja, F, R, (a, w, (c[0]+d,)+c[1:]))
    rechazar('margen', hoja, F, R+[1291], (a, w, c+(max(w),)))
    a, w, c = filas[22]
    check(a == 802 and w[0] == 20 and sum(w) == sum(c)+1, 'ejemplo de margen uno')
    rechazar('margen', hoja, F, R, (a, (19,)+w[1:], c), True)
    print('VIOLATION:', len(causas), 'alteraciones rechazadas por su causa')
    return 10


def main():
    args = sys.argv[1:]
    check(args in ([], ['--self-test'], ['--completo']), 'argumentos')
    textos = [(ROOT / (s+'.lean')).read_text(encoding='utf-8')
              for s in ('TableSeven', 'TableEleven', 'TablePrices', 'TableExact')]
    s7, s11, nuevo, ex = textos
    datos = [json.loads((PK / s / 'testigos.json').read_bytes()) for s in ('puente_siete', 'testigos_once')]
    if args == ['--self-test']:
        return negativas(*textos, datos)
    exacto(ex)
    a = listas(s7, 7, 907, 1870, datos[0])
    b = listas(s11, 11, 1871, 2477, datos[1])
    check(a == (131, 28427, 180284) and b == (82, 26445, 179089), 'totales de cobertura')
    viejo = (ROOT / 'SevenCovers.lean').read_text(encoding='utf-8')
    listas(viejo, 7, 733, 734, [json.loads((PK / 'intermedio_siete/734.json').read_bytes())])
    listas(viejo, 7, 739, 906, json.loads((PK / 'testigos_siete/testigos.json').read_bytes()))
    info = precios(nuevo, (ROOT / 'SevenPrices.lean').read_text(encoding='utf-8'), bool(args))
    check(info == (449, 538952, 87316, 51087696, 17336, 56), 'totales de precios')
    huellas()
    print('CONTROL_OK', a, b, info)
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, IndexError, StopIteration, OSError, lzma.LZMAError) as e:
        print('VIOLATION:', str(e)[:160])
        sys.exit(10)
