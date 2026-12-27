"""Revisión B-298. Aritmética entera, con las escalas explicadas en el informe."""
from collections import Counter
from itertools import combinations, product
from math import isqrt, prod
import sys


def check(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def conditioning(mutant):
    # En K=[M-1,2M-2], V_t=e_t e y_t=e_(t-1) si t>0, y_0=0.
    # Son traslados de dos impulsos. ||hat y||_inf=1.
    checked = 0
    for m in range(4, 8):
        for size in range(1, 4):
            for left in product(range(m), repeat=size):
                counts = [left.count(i) for i in range(m)]
                limit = max(counts)
                # En el mutante se condiciona TAMBIÉN a la norma de las
                # columnas de E y la de F juntas, en lugar de solo a E.
                right = [t for t in range(m) if not mutant or counts[t] < limit]
                check(right, "condicionamiento vacío", m, left)
                for k, count in enumerate(counts):
                    # X_j es diagonal. Basta comparar todos los coeficientes.
                    total = sum(count for t in right if k + 1 == t)
                    check(m * total <= len(right) * count,
                          "(16) esperanza condicional", m, left, k,
                          f"{total}/{len(right)} > {count}/{m}")
                    checked += 1
    return checked


def triangles():
    # Calcular la integral de solapamiento de dos segmentos por celdas
    # de longitud 1/(nqr). Las fases viven en Z/(2pqr), también si n es impar.
    p, q, r = 3, 5, 7
    h0, d = q * r, p * q * r
    segment = set(range(d))
    stats = Counter()
    for x in range(1, d + 1):
        a = (x - 1) % p + 1
        cq = next(k for k in range(q) if (a + p * k - x) % q == 0)
        cr = next(k for k in range(r) if (a + p * k - x) % r == 0)
        for h, j in product(range(1, q), range(1, r)):
            base = h * r * cq - j * q * cr
            raw = j * q - h * r
            b = (raw + h0 // 2) % h0 - h0 // 2
            for n in (7, 8, 25, 30, 35, 57, 105, 121):
                terms = []
                for alias in (-1, 0, 1):
                    f = raw + alias * h0
                    length = len(segment.intersection(range(n*f, n*f + d)))
                    if length:
                        phase = (2 * p * base + f * (n - 2*a)) % (2*d)
                        terms.append((length, phase))
                expected = []
                if n * abs(b) < d:
                    expected.append((d - n*abs(b), b * (n - 2*x) % (2*d)))
                    stats["interior"] += 1
                    stats["cambio activo"] += (b != raw)
                    stats["signo visible"] += (expected[0][1] % d != 0)
                elif n * abs(b) == d:
                    stats["borde"] += 1
                else:
                    stats["exterior"] += 1
                check(terms == expected, "solapamiento (21)", n, x, h, j, terms)
    check(all(stats[k] for k in ("borde", "cambio activo", "signo visible")),
          "faltan fases discriminantes", stats)
    return dict(stats)


def common_centre():
    n, upper = 28001, 181
    ps, qs = (41, 43, 47), (53, 59, 61)
    m, x0, d = n // upper, n // 2, prod(qs)
    s = sum(d // q for q in qs)
    check(min(ps + qs)**3 > 2*n, "tres divisores")
    positions = {p: range((x0-1) % p+1, n+1, p) for p in ps + qs}
    degree = Counter(x for p in positions for x in positions[p])
    loss = sum(a - 1 for a in degree.values())
    # Una sola máscara de incidencias para U e Y, incluyendo el corte K_p.
    rows = [(p, (x-x0)//p) for p in ps for k, x in enumerate(positions[p])
            if k >= m-1 and not 0 <= (x-x0)//p < m]
    # En estos l, Phi Phi* = sum(q) I - |Q| 11*. El bloque da
    # min(q)-1 direcciones. El peso total por l es >= 3*4/pi^2 > 1.
    levels = range(m, m + min(qs))
    check(set(product(ps, levels)) <= set(rows), "faltan filas de U")
    check(all(sum(q * ((i-j) % q == 0) - 1 for q in qs)
              == (i == j)*sum(qs) - len(qs) for i, j in product(levels, repeat=2)),
          "Gram de los niveles")
    index = len(levels) - 1
    # Gram G de Y por intersección exacta de bits. Escala n*d^2.
    hits = []
    for t in range(m):
        values = [sum((l-t) % q == 0 for q in qs) for p, l in rows]
        check(max(values) <= 1, "centro retenido", t)
        hits.append(sum(b << i for i, b in enumerate(values)))
    counts = [h.bit_count() for h in hits]
    check(max(counts) <= loss, "soporte por columna", loss, max(counts))
    energy = sum(h * (d-s)**2 + (len(rows)-h)*s*s for h in counts)
    # cota superior por la traza para el mismo índice que en U
    check(energy < index * sum(qs) * d*d, "separación U e Y", energy)
    gram = [[d*d*(x & y).bit_count() - d*s*(counts[i]+counts[j]) + len(rows)*s*s
             for j, y in enumerate(hits)] for i, x in enumerate(hits)]
    check(sum(row[i] for i, row in enumerate(gram)) == energy, "traza")
    gamma = max(sum(map(abs, row)) for row in gram)
    # Eliminar dos autovalores, incluso pagando dos veces la mayor suma
    # de fila absoluta. La minoración con el testigo todavía es positiva.
    pairing = sum(counts) * (d-s)
    lower = sum(m//q for q in qs) * len(rows) * (d-s)
    check(pairing >= lower and energy*m*loss >= pairing**2 > 0,
          "prueba de traza de (4)", pairing, lower)
    check(lower**2 > 2*gamma*m*loss, "cola en (4)", gamma, lower)
    return m, len(rows), loss, index, lower**2 // (gamma*m*loss)


def projections():
    # C = b Pi, Pi de rango uno o dos. Solo se usa una orientación de h.
    ix = range(3)
    for h in product((-1, 0, 1), repeat=3):
        if next((a for a in h if a), 0) != 1:
            continue
        b = sum(a*a for a in h)
        for dual in (False, True):
            c = [[(b*(i == j) - h[i]*h[j]) if dual else h[i]*h[j]
                  for j in ix] for i in ix]
            check(all(sum(c[i][l]*c[l][j] for l in ix) == b*c[i][j]
                      for i, j in product(ix, repeat=2)), "proyección", h)
            yield b, c


def restore():
    # Caso de recorte no vacío en clases genuinas. Se retira solo la
    # frecuencia cero de v, máxima por positividad, para calcular en Q.
    n, p, upper = 4229, 53, 359
    qs = [q for q in range(23, upper+1) if p != q
          and all(q % j for j in range(2, isqrt(q)+1))]
    d = prod(qs)
    s = sum(d // q for q in qs)
    m = (n+p-1)//p
    cycle = 16*m
    x0 = n//2
    a = (x0-1) % p+1
    centre = (x0-a)//p
    origins = [x0 + (5*p if i < 2 else 0) for i, q in enumerate(qs)]
    deg = {l: sum((a+p*l-x) % q == 0 for q, x in zip(qs, origins))
           for l in range(-3*m, 3*m+1)}
    high = {l for l in deg if deg[l]**2 > 9*upper}
    check(high == {centre} and deg[centre+5] >= 2 and 6*m < min(qs)**2,
          "recorte sin contraste", high)
    interval = range((n-a)//p+1)
    count = sum(deg[l] > 0 for l in interval)
    shifts = (7, 0, 10, 3, 7, 5)
    rows = range(n//upper-1, len(interval))
    # v está en escala cycle. Y e Y' están en escala d.
    v, y, cut, remainder = {}, {}, {}, {}
    for k in rows:
        v[k], y[k], cut[k], remainder[k] = [], [], [], []
        for t in shifts:
            l = k-t
            check(l in interval, "índice exterior", k, t)
            u = deg[l]
            z = u if l not in high else 0
            v[k].append(cycle*(u > 0)-count)
            y[k].append(d*u-s)
            cut[k].append((d*u-s)*(l not in high))
            g = cycle*(d*z-s) - count*cut[k][-1]
            check(v[k][-1]*cut[k][-1] == cycle*s*(z == 0) + g,
                  "identidad diagonal (15)", k, t)
            # Versión unilateral del anexo, con escala extra d.
            g1 = cycle*(d-s)*(d*z-s) - d*count*cut[k][-1]
            rem = cycle*s*d*(z-(z > 0))
            check(d*v[k][-1]*cut[k][-1] == cycle*s*(d-s) + g1 + rem >=
                  cycle*s*(d-s) + g1, "diagonal unilateral", k, t)
            remainder[k].append(rem)

    ix = range(3)
    directions = list(projections())
    tests = pos = neg = 0
    for sub in combinations(range(len(shifts)), 3):
        if len({shifts[i] for i in sub}) != 3:
            continue
        changed = [centre + shifts[i] for i in sub]
        check(set(changed) <= set(rows), "filas perdidas", sub)
        cap = max(sum(v[k][i]**2 for i in sub) for k in rows)
        for weights in product((0, 1, 2), repeat=3):
            alpha = {k: (k*5+sub[1]) % 3 for k in rows}
            alpha.update(zip(changed, weights))

            def cross(signal, indices):
                return [[sum(alpha[k]*v[k][i]*signal[k][j] for k in rows)
                         for j in indices] for i in indices]

            h, h1 = cross(y, sub), cross(cut, sub)
            # La máscara depende de sub. Al volver al bloque grande,
            # hay que usar esa misma máscara y los índices de ambos lados.
            full = cross(cut, range(len(shifts)))
            check(h1 == [[full[i][j] for j in sub] for i in sub],
                  "extracción principal", sub, weights)
            target = sum(alpha.values())*cycle*s
            original = sum((x-target*(i == j))**2 for i, row in enumerate(full)
                           for j, x in enumerate(row))
            selected = sum((h1[i][j]-target*(i == j))**2
                           for i, j in product(ix, repeat=2))
            check(selected <= original, "error de la submatriz", sub, weights)
            c0 = sum(alpha.values())*cycle*s*(d-s)
            rem = [sum(alpha[k]*remainder[k][i] for k in rows) for i in sub]
            err = sum((d*h1[i][j] - (c0+rem[i])*(i == j))**2
                      for i, j in product(ix, repeat=2))
            for b, c in directions:
                tr = sum(c[i][i] for i in ix)
                tested = sum(c[j][i]*h1[i][j] for i, j in product(ix, repeat=2))
                check(max(0, c0*tr - d*tested)**2 <= err*b*tr,
                      "minoración por proyección", sub, weights)
                diff = sum(c[j][i]*(h[i][j]-h1[i][j]) for i, j in product(ix, repeat=2))
                delta = d*deg[centre]-s
                direct = sum(alpha[k]*delta*sum(v[k][sub[i]]*c[i][j] for i in ix)
                             for j, k in enumerate(changed))
                check(diff == direct and diff**2 <= (3*2*delta*b)**2*cap,
                      "reposición (17)", sub, weights, diff)
                pos += (diff > 0)
                neg += (diff < 0)
                tests += 1
    check(pos and neg and tests > pos+neg, "falta un signo", pos, neg, tests)
    return tests, pos, neg


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    print("CONTROL_OK", conditioning(bool(sys.argv[1:])), triangles(),
          common_centre(), restore())


if __name__ == "__main__":
    main()
