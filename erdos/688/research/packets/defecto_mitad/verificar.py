"""B-224. Verificación con enteros de un plan de defecto y precio simultáneos."""
from fractions import Fraction as Q
import json
import lzma
from pathlib import Path
import sys

W = 10**14
S = 10**24
CAPS = {"plan": (7680, 2, Q(1), Q(3781, 100000)),
        "trescuartos": (1920, 1, Q(3, 4), Q(417, 100000)),
        "libre": (1920, 1, Q(1418, 1920), -Q(14, 100000)),
        "masa": (1920, 1, Q(1423, 1920), -Q(4855, 100000)),
        "mas": (1920, 1, Q(1423, 1920), -Q(63, 10000)),
        "menos": (1920, 1, Q(1423, 1920), Q(233, 100000))}


def check(test, *words):
    if not test:
        print("VIOLATION:", *words)
        raise SystemExit(10)


def log_upper(x):
    def series(v):
        z = (v-1)/(v+1)
        return 2*(sum(z**i/i for i in range(1, 49, 2)) + z**49/(49*(1-z*z)))
    h = 0
    while x > 2:
        x /= 2
        h += 1
    return h*series(Q(2)) + series(x)


HLOG = 10**20


def log_bounds(p, q):
    # B-213, §7.2. K trozos log 2 y un logaritmo en [1,2].
    def step(v, w):
        a, b = v-w, v+w
        check(0 <= 3*a <= b, "serie")
        return sum((2*HLOG*a**i)//(i*b**i) for i in range(1, 49, 2))
    check(0 < q <= p, "logaritmo")
    k = (p//q).bit_length()-1
    v = step(p, q*2**k) + k*step(2, 1)
    return v, v+(k+1)*25


def scales(n, low, m, inv):
    # Peso 1+log(1/t)/inv. Densidades certificadas sobre las celdas
    # exteriores, mayorante de demanda y minorante de masa superior.
    check(49*8*3**49 > 2*9*HLOG and n%2 == 0 and n//2 < m <= n, "escalas")
    budget = [0]*n
    scalar = 0
    for i in list(range(low, n//2))+list(range(m, n)):
        if inv > 0:
            level = log_bounds(n, i+1)[0]
        else:
            level = log_bounds(n, i)[1]
        budget[i] = W + (level*W)//(inv*HLOG)
        check(budget[i] > 0, "peso")
        scalar += budget[i]*log_bounds(i+1, i)[1]
    u, v = (Q(z, HLOG) for z in log_bounds(2, 1))
    w, x = (Q(z, HLOG) for z in log_bounds(n, m))
    a = Q(m, n)
    if inv > 0:
        tail = (v**2-w**2)/(2*inv)
        delta = (a*(1+w)-(1+v)/2)/inv
    else:
        tail = (u**2-x**2)/(2*inv)
        delta = (a*(1+x)-(1+u)/2)/inv
    cap = Q(scalar, W*HLOG)+v-w+tail
    charge = a-Q(1, 2)+delta+Q(sum(budget[m:]), n*W)
    return budget, cap, charge


def read(tag):
    data = Path(__file__).with_name(tag+".json.xz").read_bytes()
    check(len(data) <= 1500000, "peso")
    dec = lzma.LZMADecompressor(format=lzma.FORMAT_XZ, memlimit=16*1024**2)
    raw = dec.decompress(data, max_length=4000000)
    check(dec.eof and len(raw) < 4000000 and not dec.unused_data, "envoltura")
    return json.loads(raw)


def check_plan(tag, mutate=False):
    N, L, paths, pairs = read(tag)
    n, low, beta, cap = CAPS[tag]
    check(type(N) is int and type(L) is int and N == n and L == low, "tamaño")
    H = N//2
    mass = [0]*N
    diff = [0]*(N+1)
    terms = [0, 0]
    inv = {"mas": 4, "menos": -22}.get(tag, 0)
    budget, c, base = ([W]*N, log_upper(Q(N, L)), Q(1, 2))
    if inv:
        budget, c, base = scales(N, L, int(N*beta), inv)
    q = (S*c.numerator+c.denominator-1)//c.denominator
    if tag == 'masa':
        q -= S*3//50
    costs = []
    for side, part in enumerate([paths, pairs]):
        for idx, row in enumerate(part):
            check(len(row) == 5 and all(type(i) is int for i in row), "recorrido")
            k, d, a, b, z = row
            check(0 < z <= 4*W and d > 0, "cantidad", idx)
            if mutate and not side and not idx:
                z = 4*W+1
            if side:
                check(H <= k and k+d <= beta*N and (k+d)*500 <= 269*N, "paso de pago", idx)
            elif k >= H:
                check(beta*N <= k and k+d <= N, "paso exterior", idx)
            else:
                check(L <= k and k+d <= H, "paso inferior", idx)
            if k >= H:
                check(a+k < N and a+b+k+d <= N, "pareja", idx)
            check(0 <= a <= k and 0 <= a+b <= k+d, "fase", idx)
            for i in range(k, k+d):
                mass[i] += z
            for j in range((N-1-a)//k+1):
                x = a+j*k
                v = b+j*d
                y = min(x+v, N)
                check(v != 0 and 0 <= y <= N, "velocidad", idx, j)
                u = (S*z*d)//(2*W*abs(v))
                l, r = sorted((x, y))
                diff[l] += u
                diff[r] -= u
                diff[N-r] += u
                diff[N-l] -= u
                terms[side] += 1
        check(all(x <= y for x, y in zip(mass, budget)), "presupuesto", max(mass))
        deposits = []
        u = 0
        for num in diff:
            u += num
            deposits.append(u)
        check(deposits[-1] == 0 and min(deposits) >= 0, "depósito")
        check(deposits[:-1] == deposits[-2::-1], "reflexión")
        costs.append(Q(sum(max(q-x, 0) for x in deposits[:-1]), N*S))
    check(terms[1] == 2*len(pairs), "dos por pareja")
    check((N*beta).denominator == 1, "borde")
    mid = int(N*beta)
    O = Q(sum(mass[mid:]), N*W)
    E = Q(sum(mass[H:mid]), N*W)
    A, B = costs
    check(A+O < base+cap, "defecto inicial", A, O)
    if cap > 0 and not inv:
        check(E < cap, "precio", E)
    else:
        check(E == 0 and not pairs, "sin reservas dobles", E)
    if not inv:
        check(B+E+O < Q(1, 2), "cierre", B, E, O)
    print(tag, "recorridos, términos y parejas:", len(paths), terms[0], len(pairs))
    print("defectos, masa exterior y precio:", A, B, O, E)
    print("holgura:", base-B-E-O)
    print("margen inicial por 10^9, al alza:", -((base-A-O)*10**9//1))


def threshold():
    # Nudos del perfil B de B-222 en la mitad izquierda.
    points = [[0,873109],[200,1144631],[400,1349417],[600,1520388],[800,1672366],
              [1000,1810238],[1500,2107433],[2000,2364871],[2500,2619073],
              [3000,2836756],[3500,3046605],[17000,8712542],[18000,9129522],
              [19500,9626013],[20000,9751754],[20500,9834503],[21500,10000000],
              [47500,10000000],[48000,9998640],[48500,9954288],[50000,9706042]]
    b = Q(8712542-3046605, 13500)
    a = 3046606-3500*b
    check(all(a+b*x >= y for x, y in points), "mayorante")
    def lower(t):
        m = Q(3, 4)
        return Q(35738426, 10**10)-(m-t)*((2*a+100000*b*(1-(m+t)/2))/10**7-1)
    lo = CAPS["libre"][2]
    hi = Q(74071, 100000)
    end = CAPS["masa"][2]
    check(Q(73854, 100000) < lo < hi < end < Q(3, 4), "intervalo")
    check(lower(hi) > Q(39, 10**7), "positivo")
    check(lower(lo) > -Q(9, 10000), "masa inferior")
    check(-Q(9, 10000)-CAPS["masa"][3] > Q(79, 100)*Q(3, 50), "área")
    check((Q(79, 100)-hi)/(1-hi) > Q(19, 100), "crecimiento")
    check((-CAPS["masa"][3]/Q(3, 50)-hi)/(1-hi) > Q(263, 1000), "pendiente")
    check(-4*CAPS["mas"][3] > Q(25, 1000), "desplazamiento inferior")
    fac, bound = 1, Q(1)
    for i in range(1, 36):
        fac *= i
        bound += Q(11**i, fac)
    check(bound > 59800, "exponencial")
    check(8*Q(664, 100)*Q(23, 22)/59800 < Q(94, 100000), "cola")
    check(22*CAPS["menos"][3]+Q(94, 100000) < Q(263, 5000), "desplazamiento superior")
    print("extremos, márgenes:", lo, hi, lower(lo), lower(hi))


if __name__ == "__main__":
    threshold()
    for key in CAPS:
        check_plan(key, "--self-test" in sys.argv)
    print("CONTROL_OK B-224")
