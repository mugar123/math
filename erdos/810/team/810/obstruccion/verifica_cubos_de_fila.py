"""Cuentas finitas de las caras y de los bloques de cubos_de_fila.md."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

SEED = 81028307
rng = Random(SEED)
n = 7
X = range(n)
H = [(x,y,(y-2*x)%n) for x,y in product(X, repeat=2) if (y-x)%n in (0,1,2,4)]
A = {(x,y) for x,y,i in H}


def check(t, centre, keep, oriented=False):
    # Centre is 0 for a row or 2 for a colour.
    rows = defaultdict(list)
    table = []
    at = {}
    maps = {}
    for x,y,i in H:
        r,d = (x,(y,i)) if centre==0 else (i,(x,y))
        rows[r].append(d)
        table.append((r,d))
        assert d not in at
        at[d] = r
        for bit in (0,1):
            key = r,bit,d[bit]
            assert key not in maps
            maps[key] = d

    specs = []
    for b in range(t):
        for bits in product((0,1), repeat=t-1):
            index = bits[:b]+(-1,)+bits[b:]
            specs.append((b,index))

    def face(D,index):
        return tuple(d if k==-1 else d[k] for d,k in zip(D,index))

    E = set()
    for r, edges in rows.items():
        for D in product(edges, repeat=t):
            if oriented and any(((D[a][0],D[c][1]) in A)!=(a<c)
                                for a,c in product(range(t),repeat=2) if a!=c):
                continue
            if rng.random() < keep:
                E.add((r,D))

    traces = {}
    for spec in specs:
        b,index = spec
        projections = {face(D,index):(r,D) for r,D in E}
        assert len(projections)==len(E)
        traces[spec] = projections

    counts = Counter()
    cubes = mixed = 0
    for tup in product(table,repeat=t):
        rs,D = zip(*tup)
        good = True
        for spec in specs:
            b,index = spec
            f = face(D,index)
            r = rs[b]
            recover = tuple(d if k==-1 else maps.get((r,k,d[k]))
                            for d,k in zip(D,index))
            assert (f in traces[spec]) == ((r,recover) in E)
            if (r,recover) not in E:
                good = False
                break
            assert traces[spec][f]==(r,recover)
        if not good:
            continue
        cubes += 1
        if any(len(set(z))<t for z in (rs,*zip(*D))):
            continue
        mixed += 1
        for spec in specs:
            counts[spec,face(D,spec[1])] += 1
        if oriented:
            for b,i in enumerate(rs):
                for a,(x,y) in enumerate(D):
                    u = maps[i,1,y][0]
                    v = maps[i,0,x][1]
                    assert ((u,v) in A) == (a==b)
                    assert (u,y) in A and (x,v) in A and (x,y) in A
                    for c,(z,w) in enumerate(D):
                        if a==c:
                            continue
                        for q,s in product((x,u),(w,maps[i,0,z][1])):
                            assert ((q,s) in A)==(a<c)
        if centre==0:
            for b,x in enumerate(rs):
                for a,(y,i) in enumerate(D):
                    assert (x,y) in A
                    assert ((rs[a],maps[x,1,i][0]) in A)==(a==b)
    assert cubes>=len(E)
    assert sum(counts.values())==len(specs)*mixed
    assert max(counts.values(),default=0)<=n**(t-1)
    return len(E),cubes,mixed


if __name__=="__main__":
    print(f"Semilla {SEED}. Orden {n}.")
    for t in (2,3):
        for centre,orient in ((0,False),(2,False),(2,True)):
            for keep in (1,.84):
                print("t",t,"centro",centre,"torneo",orient,"fracción",keep,
                      "estrellas, copias, mixtas",check(t,centre,keep,orient))
    print("Proyecciones inyectivas, reconstrucciones y bloques verificados.")


def explicit(t):
    # Witness satisfying the block conditions with distinct central colours.
    labels = {}
    prescribed = {}
    for b,a in product(range(t),repeat=2):
        v = a if a==b else t+t*b+a
        labels[a,v] = b
        labels[v,a] = b
        for c in range(t):
            w = c if c==b else t+t*b+c
            for q,s in product((a,v),(c,w)):
                val = a<c if a!=c else (q==a or s==a)
                assert prescribed.setdefault((q,s),val)==val
    for d,val in prescribed.items():
        if val and d not in labels:
            labels[d] = len(labels)+t
    assert {d for d in prescribed if prescribed[d]}==set(labels)
    for (x,y),(u,z) in product(labels,repeat=2):
        if (x,y)!=(u,z) and labels[x,y]==labels[u,z]:
            assert x!=u and y!=z and not ((x,z) in labels and (u,y) in labels)
    for b in range(t):
        R = [(a,a if a==b else t+t*b+a) for a in range(t)]
        for D in product(*[[(q,s),(s,q)] for q,s in R]):
            assert all(labels[d]==b for d in D)
            for a,c in product(range(t),repeat=2):
                if a!=c:
                    assert ((D[a][0],D[c][1]) in labels)==(a<c)
    return len(labels)


if __name__=="__main__":
    for t in (2,3,4,5):
        print("Testigo con colores distintos y torneo transitivo, t",t,
              "celdas ocupadas",explicit(t))
