"""B-318. Verificación de ventanas recortadas en forma de árbol de fases.
Adaptación del control de B-312. Modo ordinario de integridad y muestra.
El modo --completo comprueba todas las exclusiones.
"""
from argparse import ArgumentParser
from array import array
from bisect import bisect_left, bisect_right
from functools import lru_cache
from hashlib import sha256
from itertools import accumulate
from math import isqrt, prod
from pathlib import Path
import lzma
import json
import sys


HERE = Path(__file__).resolve().parent
DATA=[
    (1291,1458,"a.xz","4f63149ec24f00f0d62e6639c52038b0409f0d5aae665dc5c5c0e74e13a7653a"),
    (1459,1558,"b.xz","10a97ff55b38ef034d86a18f37e04f1350061b6669acdd9e07518a60c105de13"),
    (1559,1600,"c.xz","80b46947b504afdb5626df9600fdc12d38e18bef9b2ef9784a4d635ef0449d37"),
]

def require(condition, label, *context):
    if not condition:
        raise ValueError((label, *context))


def primes(a, b):
    return [p for p in range(a, b + 1)
            if p >= 2 and all(p % j for j in range(2, isqrt(p) + 1))]


def get_unsigned(stream, length, size):
    require(size in (1, 2, 4), "ancho")
    raw = stream.read(length * size)
    require(len(raw) == length * size, "truncado")
    values = array({1: "B", 2: "H", 4: "I"}[size])
    if values.itemsize != size:
        return [int.from_bytes(raw[i:i + size], "little") for i in range(0, len(raw), size)]
    values.frombytes(raw)
    if sys.byteorder != "little":
        values.byteswap()
    return values


def read_row(stream, prefix, Q, modulus, sizes):
    a, m, dw, dc = map(int, stream.readline().split())
    require(0 <= a < modulus and m in sizes, "ancla", a, m)
    # Los sitios forzosamente nulos se omiten en disco.
    mask = bytearray([1]) * m
    for p in prefix:
        start = (a - 1) % p
        mask[start::p] = bytes(len(mask[start::p]))
    prices = iter(get_unsigned(stream, sum(mask), dw))
    w = [next(prices) if flag else 0 for flag in mask]
    # Si q >= m, ninguna clase puede contener más de un sitio.
    C = list(get_unsigned(stream, bisect_left(Q, m), dc))
    C.extend([max(w)] * (len(Q) - len(C)))
    return a, w, C


@lru_cache(4)
def tables(m, width, Q):
    """Máscaras para plegar y comparar las sumas por clases sin acarreos."""
    plan = []
    for p in Q:
        if p >= m:
            break
        s = p * width
        mask = (1 << s) - 1
        ones = mask // ((1 << width) - 1)
        guard = ones << (width - 1)
        folds = []
        step = 2 * p
        while step < m:
            folds.append((width * step, (1 << (width * step)) - 1))
            step *= 2
        plan.append((s, mask, ones, guard, folds[::-1]))
    return plan


def packed(w, width):
    digits = array("H" if width == 16 else "I", w)
    if digits.itemsize * 8 != width:
        return sum(x << (width * i) for i, x in enumerate(w))
    if sys.byteorder != "little":
        digits.byteswap()
    return int.from_bytes(digits, "little")


def check_prices(prefix, Q, a, w, C, direct):
    for p in prefix:
        require(not any(w[(a - 1) % p::p]), "prefijo", p, a)
    m = len(w)
    require(len(C) == len(Q) and Q, "cola")
    if direct:
        for q, cost in zip(Q, C):
            classes = [0] * q
            for i, v in enumerate(w):
                classes[i % q] += v
            require(max(classes) == cost, "máximo", q)
        return
    high = max(w)
    require(all(c == high for c in C[bisect_left(Q, m):]), "clases unitarias")
    bound = high * ((m - 1) // Q[0] + 1)
    width = 16 if bound < 1 << 15 else 32
    require(max(bound, max(C)) < 1 << (width - 1), "acarreo")
    W = packed(w, width)
    for c, (s, mask, ones, guard, folds) in zip(C, tables(m, width, Q)):
        z = W
        for shift, limit in folds:
            z = (z & limit) + (z >> shift)
        z = (z & mask) + (z >> s)
        if (guard + c * ones - z) & guard != guard:
            raise ValueError(("máximo", s // width))


def lift(active, S, p, direct):
    # En el modo directo son fases absolutas. En el otro son distancias al centro.
    if direct:
        return {x + j * S for x in active for j in range(p)}
    M = S * p
    return {min(v, M - v) for x in active for v in range(x, M, S)}


def intervals(pre, b, cost):
    """Traslaciones cuyo peso útil supera cost, incluidos los dos recortes."""
    m = len(pre) - 1
    if cost>=pre[-1]: return
    start = 1 - bisect_left(pre, pre[-1] - cost)
    stop = b + 1 - bisect_right(pre, cost)
    for h in range(start, stop):
        if h < 0 and b - h < m and pre[b - h] - pre[-h] <= cost:
            continue
        yield h


def direct_intervals(pre, b, cost):
    """Recuento alternativo. Descarta a uno y otro lado por separado."""
    m = len(pre) - 1
    left = right = 0
    while left < m and pre[m] - pre[left + 1] > cost:
        left += 1
    while right < m and pre[m - right - 1] > cost:
        right += 1
    for h in range(-left, b - m + right + 1):
        if pre[min(m, b - h)] - pre[max(0, -h)] > cost:
            yield h


def erase(active, S, p, family, a, w, C, domains, direct):
    """Excluye solo los hijos que satisfacen la desigualdad estricta."""
    M = S * p
    pre = list(accumulate(w, initial=0))
    labels = [(0, a)]
    if family:
        labels = sorted((sum(w[(c - 1) % p::p]), c) for c in range(a, a + M, S))
    removed = 0
    for b, stop in domains:
        need = active[b]
        if not need:
            continue
        paid = sum(C[:stop])
        before = len(need)
        for value, anchor in labels:
            target = paid + value
            if target >= pre[-1]:
                break
            if direct:
                for h in direct_intervals(pre, b, target):
                    need.discard((anchor + h) % M)
                    need.discard((b + 1 - anchor - h) % M)
            else:
                center = ((b + 1) * ((M + 1) // 2)) % M
                u = anchor - center
                for h in intervals(pre, b, target):
                    t = (u + h) % M
                    need.discard(t if 2 * t <= M else M - t)
        removed += before - len(need)
    return removed


def strict(w, Q, C):
    gap = sum(w) - sum(C[:bisect_right(Q, len(w))])
    require(gap > 0, "margen")
    return gap


def done(active):
    require(not any(active.values()), "fases pendientes", [len(t) for t in active.values()])


def block(stream, expected, sample, direct, detail):
    low, high, nlevels, family_from, sparse = map(int, stream.readline().split())
    require((low, high) == expected and family_from >= 19 and sparse == 1, "bloque")
    sizes = [low] + primes(low + 1, high)
    targets = [sample] if sample else sizes
    require(all(b in sizes for b in targets), "muestra")
    fixed = primes(11, 17)
    S = prod(fixed)
    active = {b: set(range(S if direct else S // 2 + 1)) for b in targets}
    order = primes(19,low)
    require(0 < nlevels < len(order), "niveles")
    if low==1559:require(nlevels==5 and family_from>37,"profundidad")
    checked = 0
    num_caps = 0
    for expected_p in order[:nlevels]:
        p, count = map(int, stream.readline().split())
        require(p == expected_p and count > 0, "primo nuevo", p)
        family = p >= family_from
        fixed.append(p)
        prefix = fixed[:-1] if family else fixed
        Q = tuple(primes(p + 1, high))
        M = S * p
        for b in targets:
            active[b] = lift(active[b], S, p, direct)
        initial = sum(map(len, active.values()))
        domains = [(b, bisect_right(Q, b)) for b in targets]
        folds = 0
        margins = []
        for _ in range(count):
            a, w, C = read_row(stream, prefix, Q, M, sizes)
            delta = erase(active, S, p, family, a, w, C, domains, direct)
            # En la prueba corta se pueden ignorar las filas que no borran nada.
            if delta or not sample:
                check_prices(prefix, Q, a, w, C, direct)
                margins.append(strict(w, Q, C))
                checked += 1
                num_caps += len(Q)
            if delta:
                folds += 1
        if low==1559 and p==31:
            for b in targets:
                exact=set()
                if b==1583:
                    exact=(set(range(833,840))|set(range(745,752))) if direct else set(range(41,48))
                require(active[b]==exact,"frontera al 31",b)
        S = M
        if detail:
            print("NIVEL", low, high, p, initial, count, folds, min(margins or [0]),
                  [len(active[b]) for b in targets], flush=True)
        if sample and not any(active.values()):
            break
    done(active)
    return checked,num_caps


def mixture(item,spec,detail=False):
    q,b,a,k,d,rows=item
    require((q,b,a,k)==spec and type(d)==int and d>0,"caso fraccionario")
    fixed=primes(q,k)
    remaining={p:d for p in primes(k+1,b)}
    credit={x:0 for x in range(1,b+1) if all((x-a)%p for p in fixed)}
    for p,r,h in rows:
        require(all(type(t)==int for t in (p,r,h)) and p in remaining and 0<=r<p and h>0,"contabilidad")
        remaining[p]-=h
        require(remaining[p]>=0,"gasto excesivo")
        for x in range(r or p,b+1,p):
            if x in credit: credit[x]+=h
    demand=sum(max(0,d-u) for u in credit.values())
    spare=sum(remaining.values())
    require(demand<=spare,"créditos insuficientes")
    if detail:print("MEZCLA",spec,d,len(rows),len(credit),len(remaining),spare,demand,spare-demand,flush=True)
    return spare-demand

def trim_price(item,spec):
    q,b,a,k,d,w,C=item
    require((q,b,a,k)==spec and type(d)==int and d>0,"precio del borde")
    require(len(w)==b and all(type(x)==int and 0<=x<=d for x in w),"peso del borde")
    Q=tuple(primes(k+1,b))
    require(all(type(x)==int and x>=0 for x in C),"tope del borde")
    check_prices(primes(q,k),Q,a,w,C,True)
    return strict(w,Q,C)


def seven(rows):
    b=1291
    total=0
    for z in rows:
        n=z["n"]
        require(z["q"]==7 and type(n)==int and b<=n<=1600,"bloque 7")
        P=primes(7,n)
        V=z["residuos"]
        require(P[-1]==b and len(V)==len(P),"primos del 7")
        U=set(range(1,n+1))
        for p,a in zip(P,V):
            require(type(a)==int and 0<=a<p,"residuo del 7")
            U.difference_update(range(a or p,n+1,p))
        require(not U,"hueco en 7")
        b=n+1
        total+=len(P)
    require(b==1601,"tabla del 7")
    return total


SPECS=[(11,1585,835,31),(11,1585,839,31),(11,1587,838,31),
       (11,1596,843,29),(11,1600,800,29)]


def frontier(items,weights,detail):
    require(len(items)==5 and len(weights)==2,"datos de la frontera")
    for item,spec in zip(items,SPECS):
        mixture(item,spec,detail)
    for row,a in zip(weights,(836,839)):
        margin=trim_price(row,(11,1586,a,31))
        if detail:print("BORDE",a,margin)
    require(primes(1583,1600)==[1583,1597],"tramos de frontera")
    # El árbol suministra la primera cota superior. Para n>1583 se aplican
    # la primera y la última subventana, que quitan un solo sitio.
    S=prod(primes(11,31))
    live=set(range(833,840))|set(range(745,752))
    counts=[]
    for n in range(1583,1597):
        if n>1583:
            live={a for a in live if (a-1)%S in live}
        if n==1586:
            for a in (836,839):
                live.discard(a)
                live.discard(n+1-a)
        feasible=set()
        for _,m,a,k in SPECS[:3]:
            for t in range(m-n+1):
                feasible.add((a-t)%S)
                feasible.add((n+1-a+t)%S)
        require(live==feasible,"proyección",n,sorted(live),sorted(feasible))
        counts.append(len(live))
    require(counts==[14,12,10,4,2]+[0]*9,"recuento de fases")
    if detail:print("FASES 1583–1596",counts)


def data():
    sevenrows=json.loads((HERE/"siete.json").read_bytes())
    mixes,limits=json.loads((HERE/"fichas.json").read_bytes())
    return sevenrows,mixes,limits


def reject(action, expected):
    try:
        action()
    except ValueError as error:
        require(error.args[0][0] == expected, "causa distinta", expected, error.args[0])
        return
    raise RuntimeError(("se aceptó la alteración", expected))


def adverse():
    from io import BytesIO
    rows,mix,lim=data()
    reject(lambda:seven(rows[1:]),"primos del 7")
    reject(lambda:mixture(mix[0][:-1]+[[]],SPECS[0]),"créditos insuficientes")
    q,b,a,k,d,L=mix[0]
    reject(lambda:mixture([q,b,a,k,d,[[41,0,d+1]]],SPECS[0]),"gasto excesivo")
    reject(lambda:trim_price(lim[1],(11,1586,836,31)),"precio del borde")
    reject(lambda:trim_price(lim[1][:-1]+[[0]*len(lim[1][-1])],(11,1586,839,31)),"máximo")
    reject(lambda:get_unsigned(BytesIO(b"\x01"),2,1),"truncado")
    reject(lambda:get_unsigned(BytesIO(b"\x00"),1,3),"ancho")
    reject(lambda:read_row(BytesIO(b"11 22 1 1\n"),[11],(13,),11,[22]),"ancla")
    W=[1,1,1,0]*8
    for direct in (False,True):
        reject(lambda:check_prices([11],(19,),1,W,[2],direct),"prefijo")
        reject(lambda:check_prices([],(19,),1,W,[1],direct),"máximo")
        check_prices([],(19,),1,W,[2],direct)
        reject(lambda:strict(W,(19,),[sum(W)]),"margen")
        require(lift({1},3,5,direct)==({1,4,7,10,13}if direct else {1,2,4,5,7}),"hijos")
    reject(lambda:done({1291:{0}}),"fases pendientes")
    reject(lambda:block(BytesIO(b"1291 1459 1 47 1\n"),(1291,1458),1291,False,False),"bloque")
    reject(lambda:block(BytesIO(b"1291 1458 1 47 1\n23 1\n"),(1291,1458),1291,False,False),"primo nuevo")
    w=[1,4,1,3,7,2,0,1,5,2]
    pre=list(accumulate(w,initial=0))
    for b in [6,10,13]:
        for cost in range(1,sum(w)+2):
            slow=[h for h in range(1-len(w),b) if sum(v for i,v in enumerate(w,1) if 1<=h+i<=b)>cost]
            require(list(intervals(pre,b,cost))==slow==list(direct_intervals(pre,b,cost)),"recorte")
    print("VIOLATION: se rechazaron alteraciones de listas, mezclas, precios, máximos, fases y márgenes")
    return 10

def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--self-test",action="store_true")
    parser.add_argument("--completo",action="store_true",help="todas las fases y hojas")
    parser.add_argument("--detalle",action="store_true",help="mostrar cifras por nivel")
    parser.add_argument("--directo",action="store_true",help="usar sumas sin empaquetar")
    parser.add_argument("--muestra",type=int,help="una sola longitud inicial de bloque, prima")
    args=parser.parse_args()
    if args.self_test:
        return adverse()
    rows,mix,lim=data()
    require(seven(rows)==9555,"listas del 7")
    frontier(mix,lim,args.detalle)
    sample=args.muestra or (0 if args.completo else DATA[0][0])
    start=1291
    counts=[]
    for b,r,name,digest in DATA:
        require(start==b and primes(b,b)==[b]and primes(r+1,r+1)==[r+1],"frontera")
        start=r+1
        path=HERE/name
        require(sha256(path.read_bytes()).hexdigest()==digest,"huella",name)
        if sample and not b<=sample<=r:continue
        with lzma.open(path)as src:
            counts.append(block(src,(b,r),sample,args.directo,args.detalle))
            if not sample:require(not src.read(1),"sobrante")
    require(counts,"muestra")
    print("CONTROL_OK",("muestra",sample)if sample else ("todo",1291,start-1),
          "hojas y listas de cotas",counts)
    return 0
if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError,TypeError,KeyError,IndexError,EOFError) as err:
        print("VIOLATION:",str(err)[:160])
        sys.exit(10)
