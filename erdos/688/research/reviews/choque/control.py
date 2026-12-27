"""B-196. Aritmética finita independiente de los programas del productor."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, comb, factorial, gcd, isqrt, lcm, prod
import sys


def check(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def log_bounds(num, den):
    # Serie alternada de log(1+t), con t positivo menor que uno.
    t = F(num - den, den)
    check(0 < t < 1, "intervalo de Mercator", num, den)
    lo = -sum((-t)**k / k for k in range(1, 25))
    return lo, lo + t**25 / 25


def constants():
    e0 = sum(F((-1)**j, factorial(j)) for j in range(1, 10)) + 1
    check(F(4, 11) < e0 < e0 + F(1, factorial(9)) < F(368, 1000), "corte")
    s, S = log_bounds(390, 368)
    b, B = log_bounds(499, 390)
    check(2*S < b and 4*B < F(986, 1000), "razones")
    floor4 = s*(s+4*b-1)/8
    floor3 = b-(1-s)/(4*F(99, 100)**2)
    check(F("0.00031863401665") < floor4 < S*(S+4*B-1)/8 < F("0.00031863401666"),
          "cuarta", floor4)
    check(F("0.00619402680300") < floor3 < B-(1-S)/(4*F(99, 100)**2) < F("0.00619402680301"),
          "listas", floor3)
    # Variantes de la revisión. Acotar las raíces mediante cuadrados positivos.
    for j, target in [(0, F("0.00032226")), (1, F("0.00043134"))]:
        k = 4-j
        check(0 < 1-S-j*B <= 1-s-j*b < k*b, "peso")
        check(2*S*(S+4*B) < 1, "pendiente")
        check(b-target/s > 0 and k*(b-target/s)**2 > B*(1-s-j*b), "tangente", j)
    total = 0
    for a, D in product(map(F, ("0.368", "0.369", "0.390", "0.399999")), range(101)):
        zeta, L = 2-5*a, 1+D*(D+1)//2
        k = ceil(2*a*L/zeta)
        eta = zeta/(64*k)
        check(k >= 4*L and 1-2*a > a/k + 8*eta and 2*eta < a/2, "longitud", a, D)
        check(-zeta+a*L/k+(8*D+14)*eta < -16*k*eta, "momento", a, D)
        total += 1
    return total


def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p)+1))


def bands(n, u, a, v):
    bounds = [n**x for x in (u, a, v)]
    A, T = [], []
    for p in range(2, isqrt(n)+1):
        if prime(p):
            x = p**1000
            if bounds[0] < x <= bounds[2]:
                (A if x <= bounds[1] else T).append(p)
    return tuple(A), tuple(T)


def mass(primes):
    return sum((F(1, p) for p in primes), F(0))


def rows(n, primes, origins):
    return {p: set(range(b % p or p, n+1, p)) for p, b in zip(primes, origins)}


def pointwise():
    total = 0
    for x, y, r in product(range(10), range(11), map(F, (0, "1/5", 1, 2, "9/4", 7))):
        g, h = max(x-1, 0), max(y-1, 0)
        f = max(x+y-1, 0)-g
        mixed = y*(x > 0)
        common = int(x*y > 0)
        rest = y*(y-1)+r*r*x*(x-1)-2*r*x*y
        check((f-r*g)**2+h+r*r*g+common == 2*(1+r)*mixed+rest, "identidad", x, y, r)
        check(h+(r*r-2*r)*g <= 2*r*mixed+rest and mixed <= f+g, "ficha", x, y)
        total += 1
    return total


def repeated(mutate):
    # La menor clase puede coincidir en coste con la segunda. Ambas entran en B.
    n = 372
    A, T = bands(n, 380, 480, 499)
    q, = T
    s = mass(A)
    check(q == 19 and A == (11, 13, 17) and s < F(1, 4), "bandas del empate", A, T)
    example = (9, 12, 4)
    histogram = Counter()
    for origins in [example] + [v for v in product(*(range(p) for p in A)) if v != example]:
        low = rows(n, A, origins)
        d = Counter(x for line in low.values() for x in line)
        cnt = Counter(x % q for x in d)
        menu = [z for z in range(q) if 2*q*cnt[z]*s.denominator <= n*s.numerator]
        k = len(menu)
        histogram[k] += 1
        if not menu:
            continue
        if origins == example:
            check(menu == [3, 17] and cnt[3] == cnt[17] == 2, "empate", menu, cnt)
        db = Counter(x for z in menu for x in range(z or q, n+1, q))
        c = F(sum(v*(v-1) for v in db.values()), n)
        b = F(k, q)
        # Un solo primo en T. El resto de parejas de primos distintos es cero.
        diagonal = F(k if mutate else k*k, q*q)
        check(c == b*b-diagonal, "diagonal de (10a)", n, q, menu, c, b*b-diagonal)
        check(F(sum(db[x] for x in d), n) <= s*b/2, "masa de todas las opciones")
        # Computar la covarianza a partir del soporte, sin aproximar las clases.
        coeff = {z: 1-F(q*cnt[z], n)/s for z in menu}
        t = s+sum(w*w for w in coeff.values())/q
        ell = s+sum(coeff.values())/q
        d0 = (ell-s)**2
        g = {x:v-1 for x, v in d.items() if v > 1}
        w = F(sum(g.values()), n)
        V = s*s-w-w*w
        mean = (sum(d.values())+sum(coeff[x % q] for x in db))/n
        var = (sum(v*v for v in d.values())+sum(coeff[x % q]**2+2*d[x]*coeff[x % q]
                                                 for x in db))/n-mean**2
        cov = sum(v*(d[x]+coeff.get(x % q, F(0))) for x, v in g.items())/n-w*mean
        varg = F(sum(v*v for v in g.values()), n)-w*w
        errg = abs(varg-V)
        width = len(A)+sum(coeff.values())
        errv = width*(width+2*ell+1)/n
        errc = errg+(len(A)*(width-len(A))+w*width)/n
        check(var <= t-d0+errv and abs(cov-s*t+w*ell) <= errc, "pesos", origins)
        check(cov*cov <= varg*var and V > 0 and t >= 2*s*ell, "Cauchy", origins)
        extra = (t*t-2*s*t*ell)*w+(ell*ell+t*t)*w*w
        budget = errg*(t-d0)+varg*errv+errc*(2*abs(cov)+errc)
        check(V*(t*t+d0+extra/(s*s)-t) <= budget, "presupuesto (2)", origins)
    check(histogram[0] and histogram[1] and histogram[2], "multiplicidades", histogram)
    return dict(sorted(histogram.items()))


def projection(n, A, T, low):
    # Toda la energía de las frecuencias distintas de cero por Parseval finito.
    U = set().union(*low.values())
    mu = F(len(U), n)
    energy = {}
    for q in A+T:
        counts = Counter(x % q for x in U)
        energy[q] = F(q*sum(v*v for v in counts.values()), n*n) - mu*mu
    debit = sum((F(p*len(low[p]),n)-mu)**2/(p-1) for p in A)
    excess = sum(energy.values())-mu*(1-mu)
    check(debit <= sum(energy[p] for p in A), "coste inferior en la proyección")
    check(excess <= F(2*max(A+T)**2,n)*mu, "presupuesto de todos los residuos", n)
    return excess


def rounding():
    n = 506
    A, T = bands(n, 368, 390, 499)
    check(len(A)==1 and n % A[0] == 0, "fila exacta", A)
    extra = projection(n, A, T, rows(n,A,(1,)))
    check(extra > 0, "falta un testigo contra ortogonalidad exacta")
    return extra


def full_bands(n):
    A, T = bands(n, 368, 390, 499)
    s, b = mass(A), mass(T)
    check(b > 2*s and len(A) >= 3, "masa efectiva", n)
    total = 0
    for center, orig in [(1, [1]*len(A)), (n, [n]*len(A)), (0, [p//3+i*i for i,p in enumerate(A)])]:
        low = rows(n, A, orig)
        projection(n,A,T,low)
        da = Counter(x for line in low.values() for x in line)
        order = {}
        for q in T:
            cnt = Counter(x % q for x in da)
            order[q] = sorted((cnt[z], z) for z in range(q))
        check(sum(v-1 for v in da.values()) >= 0 and
              all(sum(c for c, z in order[q]) == len(da) for q in T), "medias")
        costs = [F(sum(order[q][j][0] for q in T), n) for j in range(4)]
        check(costs[0] < costs[3] and sum(costs) <= 4*costs[3], "mínimos", n)
        for indices in [(0,), (3,), (-1,), (0,1,2,3)]:
            high = [(q, order[q][i][1]) for q in T for i in indices]
            dt = Counter(x for q,z in high for x in range(z or q, n+1, q))
            paid = sum(dt[x] for x in da)
            if indices[0] >= 0:
                check(F(paid, n) == sum(costs[j] for j in indices), "multiplicidad")
            pair = sum(d*dt[x] for x,d in da.items())
            check(abs(pair-n*s*b*len(indices)) <= len(A)*len(high), "resto chino")
            if center:
                check(max(d for x,d in da.items() if x != center) <= 2, "centro")
                check(2*paid+da[center]*dt[center] >= pair, "coste del centro")
            used = set(da) | set(dt)
            loss = sum(da.values())+sum(dt.values())-len(used)
            check(paid <= loss, "coste sobre la unión")
            if len(indices) == 1:
                check(n-len(dt) >= int(n*s), "conjunto denso")
            total += 1
    return total


def stepanov():
    # Márgenes reales de la fórmula de dimensiones con k=16 y los peores grados.
    p, k = 998244353, 16
    check(prime(p), "primo para las dimensiones")
    for m in (2, 4, 7):
        h, a, b = (p-1)//m, p//(2*m), isqrt(p)//(16*k*m*m)
        r, d = m*b-1, k*m
        equations = sum(a+b-1+t*(d-1) for t in range(r))
        check(h*m == p-1 and a < h and 0 < r < p and equations < m*a*b, "dimensión", m)
        check((a+d*p+F(p,m))**2 <= (128*k*k*m*m*r)**2*p, "coste de grado", m)
    # En cuerpo pequeño se ensaya el álgebra, sin exigir el margen asintótico.
    # Base trasladada y f = y (y+3)^3, y = X-5. Identidad de Leibniz por
    # factorización frente a derivación de la expansión monomial completa.
    p, m, a, b = 41, 4, 4, 2
    h = (p-1)//m
    orders = set()
    bad = Counter()
    checks = 0
    for i, j, c in product(range(a), range(b), range(m)):
        u, v = i+j*p+h*c, (m-1)*h*c
        check(u not in orders and h*c <= u % p < h*c+a, "orden en la raíz", i,j,c)
        orders.add(u)
        bad[i+j*p+2*h*c] += 1
        for t in range(m*b-1):
            # f^t Phi^(t) = f^(hc) y^(jp) Q_t. Se compara y^j en los puntos.
            coeff = [factorial(t)*comb(u+r, t)*comb(v,r)*3**(v-r) % p for r in range(v+1)]
            for y in range(1,p):
                if y+3 == p:
                    continue
                f = y*(y+3)**(m-1) % p
                der = sum(z*pow(y,u+r-t,p) for r,z in enumerate(coeff) if z) % p
                aux = sum(factorial(t)*comb(i+h*c,r)*comb(v,t-r)
                          *pow(y,i+t-r,p)*pow(y+3,(m-2)*t+r,p) for r in range(t+1)) % p
                check(pow(f,t,p)*der % p == pow(f,h*c,p)*pow(y,j,p)*aux % p,
                      "Frobenius y derivadas", i,j,c,t,y)
                checks += 1
    # Para f=y², dos columnas son literalmente y^p.
    check(bad[p] >= 2 and len(bad) < len(orders), "raíz doble")
    return checks


def char(p, m):
    # Exponentes de i, -1 designa el cero del carácter.
    g = next(g for g in range(2,p) if len({pow(g,j,p) for j in range(p-1)}) == p-1)
    check(m in (2,4) and (p-1) % m == 0, "orden local", m)
    table = [-1]*p
    for j in range(p-1):
        table[pow(g,j,p)] = (4//m*j) % 4
    return table


def phase(a, b, d=0):
    return -1 if a < 0 or b < 0 else (a-b+d) % 4


def gaussian(exponents):
    c = Counter(exponents)
    return c[0]-c[2], c[1]-c[3]


def times(x, y):
    a,b = x
    c,d = y
    return a*c-b*d, a*d+b*c


def norm2(x):
    return x[0]**2+x[1]**2


def moment(p, h, k):
    left, right = char(p,2), char(h,4)
    modulus = p*h
    B = max(j for j in range(1,min(p,h)) if j**(2*k) <= modulus)
    check(B < p and B < h and B > 1, "longitud del momento", k)
    entries = range(1, B+1)
    weight = [j*j+j+1 for j in range(B+1)]
    direct = 0
    for y in range(modulus):
        z = gaussian(phase(left[(y+j)%p],right[(y+j)%h],weight[j]) for j in entries)
        direct += norm2(z)**k
    expansion = [0,0]
    exceptions = turned = 0
    for js in product(entries, repeat=2*k):
        singles = {j for j in js if js.count(j)==1}
        exceptions += not singles
        reverse = bool(singles and not singles.intersection(js[:k]))
        turned += reverse
        ts = js[k:]+js[:k] if reverse else js
        result = gaussian([(sum(weight[j] for j in ts[:k])-sum(weight[j] for j in ts[k:]))%4])
        for r,m,table,sgn in [(p,2,left,1),(h,4,right,-1)]:
            if singles:
                check(any(j in singles for j in ts[:k]), "raíz simple tras conjugar", js)
            local = []
            for x in range(r):
                num = prod(x+j for j in ts[:k]) % r
                den = prod(x+j for j in ts[k:]) % r
                f = num*pow(den,m-1,r) % r
                z = table[f]
                check(z == phase(table[num],table[den]), "polinomio y ceros", ts, x)
                local.append(-1 if z<0 else (sgn*z)%4)
            result = times(result, gaussian(local))
        expansion[0] += result[0]
        expansion[1] += -result[1] if reverse else result[1]
    check(expansion == [direct,0] and turned and exceptions, "momento complejo", p,h,k)
    return B**(2*k), exceptions, turned


def lifting():
    p, h, n = 113, 137, 350000
    left, right = char(p,4), char(h,4)
    mod = p*h
    total = missed = nonzero_multiple = 0
    for b,c,u,v in [(p,h,-2,7),(1,34,11,0),(22,18,0,1)]:
        base = next(x for x in range(1,mod+1) if (x-b)%p == (x-c)%h == 0)
        i,j = (base-b)//p, (base-c)//h
        shift = next(l for l in range(mod) if (h*l-i+u)%p == (p*l-j+v)%h == 0)
        factor = phase(left[h%p],right[p%h])
        N = len(range(base,n+1,mod))
        for t,x in enumerate(range(base,n+1,mod)):
            true = phase(left[((x-b)//p-u)%p],right[((x-c)//h-v)%h])
            lifted = phase(left[(t+shift)%p],right[(t+shift)%h],factor)
            check(true == lifted, "carácter de orden cuatro", x, t)
            missed += true != phase(left[(t+shift)%p],right[(t+shift)%h],(left[h%p]+right[p%h])%4)
            total += 1
        H, B = 4, 2
        check(H < N < min(p,h) and H*B <= N and 2*N*H < mod, "amplificación")
        chi = [phase(left[j%p],right[j%h]) for j in range(mod)]
        for start in (shift, shift-10001*mod, -mod, mod+1):
            numbers = range(start,start+N)
            count = defaultdict(list)
            pairs = defaultdict(set)
            raw = gaussian(phase(chi[x%mod],0,x*x+x) for x in numbers)
            for t in range(1,H+1):
                for x in numbers:
                    y = x*pow(t,-1,mod)%mod
                    for a,z in count[y]:
                        pairs[a,t].add(z*t-x*a)
                        pairs[t,a].add(x*a-z*t)
                    count[y].append((t,x))
                    for j in range(1,B+1):
                        z = x+t*j
                        direct = phase(chi[z%mod],0,z*z+z)
                        moved = phase(chi[(y+j)%mod],0,chi[t]+x*x+x+(2*x+1)*t*j+t*t*j*j)
                        check(direct == moved, "fase trasladada", x,t,j)
                for j in range(1,B+1):
                    moved = gaussian(phase(chi[(x+t*j)%mod],0,(x+t*j)**2+x+t*j) for x in numbers)
                    diff = tuple(a-b for a,b in zip(moved,raw))
                    check(norm2(diff) <= (2*t*j)**2, "extremos del intervalo")
            check(all(len(z)==1 for z in pairs.values()), "múltiplo no único")
            nonzero_multiple += sum(0 not in z for z in pairs.values())
            sizes = [len(z) for z in count.values()]
            bound = sum(1+F(N*gcd(a,t),max(a,t)) for a,t in product(range(1,H+1),repeat=2))
            check(sum(sizes) == N*H and sum(x*x for x in sizes) <= bound, "colisiones")
    check(missed and nonzero_multiple, "faltan conjugaciones o traslaciones adversarias")
    return total, missed, nonzero_multiple


def symbol(j, p):
    z = pow(j, (p-1)//2, p)
    return z-p if z > 1 else z


def signs():
    n = 64000
    A, T = bands(n, 368, 390, 499)
    R = min(T)
    nodes = (3,5,7,11,13,17,19,23,29)
    for group in combinations(nodes,8):
        check(prod(j-i for i,j in combinations(group,2)) % R, "Vandermonde", group)
    # P(las nueve son cero) = R^-8, ya que las ocho primeras fuerzan el nulo.
    check(F(1, R**8) > F(1, R**len(nodes)), "novena coordenada")
    origins = (1,3,7,9,11)
    check(len(A) == len(origins) and max(A) < R, "nodos activos", A)
    signals = defaultdict(dict)
    for i,(p,b) in enumerate(zip(A,origins)):
        for j,x in enumerate(range(b,n+1,p)):
            signals[x][i] = symbol(j,p)
    size = len(A)
    law = [(e, ((R-1)//2)**(size-e.count(0))) for e in product((-1,0,1), repeat=size)]
    W = R**size
    scale = lcm(*range(1,size+1))
    check(sum(w for e,w in law) == W, "probabilidad")
    gaps = []
    chosen = {}
    for q in (T[0], T[-1]):
        kernel = [Counter() for z in range(q)]
        counts = Counter(x % q for x in signals)
        chosen[q] = min(range(q), key=lambda z: counts[z])
        for x, row in signals.items():
            for i,j in product(row,repeat=2):
                kernel[x % q][i,j] += row[i]*row[j]*(scale//len(row))
        diag = [sum(a for (i,j),a in kz.items() if i == j) for kz in kernel]
        means = [0]*q
        fourth = [0]*q
        minimum = 0
        for e,w in law:
            scores = [sum(a*e[i]*e[j] for (i,j),a in kz.items()) for kz in kernel]
            minimum += w*min(scores)
            for z,t in enumerate(scores):
                means[z] += w*t
                fourth[z] += w*(R*t-(R-1)*diag[z])**4
        J = sum((8*F(1,p))**2 for p in A)
        for z,mu in enumerate(means):
            check(R*mu == W*(R-1)*diag[z], "promedio por carácter", q,z)
            err = F(q,n)*(counts[z]-F(mu, W*scale))
            check(0 <= err <= F(n+q, n*R)+F(q*size,n), "ceros", q,z)
            check(F(q**4*fourth[z], W*(n*R*scale)**4) <= J*J, "momento cuarto", q,z)
        gap = F(q*(min(means)-minimum), n*scale*W)
        check(0 < gap and gap**4 <= q*J*J, "orden de mínimo y media", q,gap)
        gaps.append(gap)
    # Verificación de (7)–(9) con el término fuera de la diagonal observado.
    dt = Counter(x for q,z in chosen.items() for x in range(z or q,n+1,q))
    r = mass(chosen)/mass(A)
    common = [x for x in dt if x in signals]
    multiple = [x for x,row in signals.items() if len(row)>1]
    paid = sum(dt[x] for x in common)
    w = sum(len(signals[x])-1 for x in multiple)
    residual = sum((dt[x]-r*(len(signals[x])-1))**2 for x in signals)
    residual += sum((d-1)**2 for x,d in dt.items() if x not in signals)
    for e,_ in law:
        def score(x):
            return sum(e[i]*a for i,a in signals[x].items())
        Q = sum(score(x)**2 for x in multiple)
        off = sum(2*e[i]*e[j]*signals[x][i]*signals[x][j]
                  for x in multiple for i,j in combinations(signals[x],2))
        strong = sum(F(dt[x]*score(x)**2,len(signals[x])) for x in common)
        weak = sum(dt[x]*abs(score(x)) for x in common)
        check(Q <= 2*w+off and strong <= weak, "diagonal y grado")
        check(max(0,weak-paid)**2 <= Q*sum(v*v for v in dt.values()), "primera de (8)")
        check(max(0,strong-paid-r*Q)**2 <= residual*Q, "segunda de (8)")
        xy = r*r*(2*w+abs(off))/2+residual
        check(max(0,r*(strong-paid)-xy)**2 <= F(3,2)*xy**2, "autovalor de (9)")
    return len(law), gaps


def finite_model():
    # Versión de dimensión dos. N=q^7 y P=q^3, con q sitios por pareja.
    q, ell = 5, 127
    N, P = q**7, q**3
    L = N//P
    check(prime(ell) and P < ell and ell**100 <= P**101, "período auxiliar")
    pools = {v: [j for j in range(L) if symbol(j,ell)==v] for v in (-1,1)}
    used = Counter()
    pairs = Counter()
    triples = Counter()
    signed = Counter()
    central = score = 0
    for u,v,w,r,s in product(range(q),repeat=5):
        Y,Z = u*s, v*s-w*r
        labels = [(t,(u+t*v+t*t*r)%q,(t*w+t*t*s)%q) for t in range(1,q)]
        check(all((Y+t*Z-a*s+b*r)%q == 0 for t,a,b in labels), "alternancia")
        central += 1
        mark = 1 if r < (q+1)//2 else -1
        low = 0
        for i in labels:
            j = pools[mark][used[i,mark]]
            used[i,mark] += 1
            if i[0] <= 2:
                low += symbol(j,ell)
        score += 2*low**2//2
        for i,j in combinations(labels,2):
            pairs[i,j] += 1
            if i[0] <= 2 < j[0]:
                signed[i,j] += mark
        triples.update(combinations(labels,3))
    check(central == N//(q*q) and max(triples.values()) == 1, "ternas")
    check(set(pairs.values()) == {N//P**2} and len(signed) == 4*q**4, "parejas mixtas")
    check(max(map(abs,signed.values())) == 1 and F(score,N) == F(4,q*q), "signo común")
    holes = 2*(q-1)*central
    repairs = 0
    labels = sorted({i for i,z in used})
    for i in labels:
        check(used[i,-1]+used[i,1] == L//q, "longitud de fila")
        check((q*q-1)*q <= L-L//q, "sitios propios")
    for i,j in combinations(labels,2):
        if i[0] == j[0]:
            repairs += q
            pairs[i,j] += q
    check(repairs <= holes and set(pairs.values()) == {q}, "reparación")
    check(len(pairs) == comb((q-1)*q*q,2), "todas las parejas")
    return central, len(pairs), len(triples)


def main():
    check(sys.argv[1:] in ([],["--self-test"]), "argumentos")
    hist = repeated(bool(sys.argv[1:]))
    margins = constants()
    degrees = pointwise()
    extra = rounding()
    profiles = sum(full_bands(n) for n in (16000,64000))
    deriv = stepanov()
    moments = [moment(13,17,2),moment(37,41,5)]
    shifts = lifting()
    vectors, gaps = signs()
    model = finite_model()
    print("CONTROL_OK", "listas", hist, "márgenes", margins, "grados", degrees,
          "perfiles", profiles, "exceso", extra, "derivadas", deriv, "momentos", moments,
          "índices", shifts, "signos", vectors, "brechas", *(str(x) for x in gaps), "modelo", model)


if __name__ == "__main__":
    main()
