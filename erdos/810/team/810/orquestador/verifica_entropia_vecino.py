"""Comprobaciones finitas de entropia_vecino.md. No se usa redondeo en las cotas."""
from collections import Counter, defaultdict, deque
from fractions import Fraction as Q
from itertools import product
from math import log2
from random import Random


def values(law):
    """Entropías de la ley con átomos (w,x,c,d) y multiplicidades enteras."""
    n0 = sum(law.values())
    def h(indices):
        count = Counter()
        for (w, x, c, d), z in law.items():
            abcd = (w, w ^ (1 << x), c, d)
            count[tuple(abcd[i] for i in indices)] += z
        return sum(k/n0 * log2(n0/k) for k in count.values())
    def cmi(x, y, z):
        return h((x,z)) + h((y,z)) - h((x,y,z)) - h((z,))
    terms = [cmi(x,y,z) for x,y,z in [(2,3,0),(1,2,0),(1,3,0),(0,2,1),(0,3,1)]]
    hidden = h((0,2,3))-h((2,3))
    lhs = (h((0,))+h((1,))-h((0,1))-cmi(0,1,2)-cmi(0,1,3)
           -h((2,))-h((3,))+h((2,3)))
    rhs = h((0,1))-h((1,))-hidden-terms[0]-terms[3]-terms[4]
    assert abs(lhs-rhs) < 1e-10
    return tuple(round(t,6) for t in terms),round(hidden,6)


def check(n, law, L, h):
    # La ley tiene el mismo peso en todos los pares w,x.
    n0 = sum(law.values())
    nw = n0 >> n
    assert nw * 2**n == n0 and nw % n == 0
    by_wx = Counter()
    xy = Counter()
    joint = Counter()
    sides = Counter()
    triple = Counter()
    for (w,x,c,d),a in law.items():
        by_wx[w,x] += a
        xy[c,d] += a
        joint[w,c,d] += a
        for j,k in enumerate((c,d)):
            sides[0,w,j,k] += a
            sides[1,w^(1<<x),j,k] += a
            triple[w,x,j,k] += a
    assert len(by_wx) == n*2**n and set(by_wx.values()) == {nw//n}
    pairs = defaultdict(set)
    possible = defaultdict(set)
    for (w,x,c,d),a in law.items():
        if (joint[w,c,d]<<h)<xy[c,d]:
            continue
        v = w^(1<<x)
        if all(z <= L*n*triple[w,x,j,k] and n*triple[w,x,j,k] <= L*z
               for j,k in enumerate((c,d))
               for z in (sides[0,w,j,k],sides[1,v,j,k])):
            pairs[w].add((c,d))
            possible[w,0,c].add(x)
            possible[w,1,d].add(x)
    weight = 0
    adj = defaultdict(set)
    for w in pairs:
        for c,d in pairs[w]:
            assert (joint[w,c,d]<<h)>=xy[c,d]
            for u in possible[w,0,c] & possible[w,1,d]:
                v = w^(1<<u)
                left = sides[0,w,0,c]*sides[0,w,1,d]
                right = sides[1,v,0,c]*sides[1,v,1,d]
                assert left <= L**4*right
                weight += left
                a,b=(0,w,c,d),(1,v,c,d)
                adj[a].add(b)
                adj[b].add(a)
    agenda = deque(z for z in adj if len(adj[z])<=h+1)
    while agenda:
        z = agenda.popleft()
        for t in adj.pop(z):
            adj[t].remove(z)
            if len(adj[t]) == h+1:
                agenda.append(t)
    assert not adj
    measure = Q(weight,2**n*n*nw*nw)
    assert measure <= Q((1+L**4)*(h+1),n)
    return measure


def cyclic(n, shifts, mode):
    # Fila x, columna y, color i=y-2x. Todos los pares determinan la terna.
    table = [(x,(x+s)%n,(s-x)%n) for x in range(n) for s in shifts]
    mask = {(x,y) for x,y,i in table}
    nb = {y:sum(1<<x for x,v,i in table if y==v) for y in range(n)}
    law = Counter()
    for x,y,i in table:
        hidden = sum(1<<u for u,v,j in table if j==i and
                     (mode=='domains' or (x,v) in mask))
        if mode=='private':
            assert (nb[y] & hidden) == 1<<x
        for w in range(2**n):
            c = (y,w & ~nb[y])
            d = (i,w & ~hidden)
            law[w,x,c,d] += 1
    return law


def run():
    rng = Random(8100328)
    for n,shifts,mode in [(7,(0,1,2,4),'domains'),(7,(0,1,2,4),'private'),
                          (7,(0,1,3),'domains'),(5,range(5),'domains')]:
        law = cyclic(n,shifts,mode)
        print(n,tuple(shifts),mode,values(law))
        for L in (1,2,8):
            print('  L',L,'  medidas para h=0,...,n',
                  ', '.join(str(check(n,law,L,h)) for h in range(n+1)))
    tests = 0
    for n in range(2,7):
        for trial in range(8):
            law = Counter()
            for w,x in product(range(2**n),range(n)):
                for _ in range(5):
                    law[w,x,rng.randrange(1+trial),rng.randrange(n+1)] += 1
            values(law)
            for L,h in product((1,2,3,8),range(n+1)):
                check(n,law,L,h)
                tests += 1
    print('Leyes aleatorias, comprobaciones de (5), (6), poda y (6a)',tests)


if __name__ == '__main__':
    run()
