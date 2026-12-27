"""Contraste independiente de B-54. Solo enteros de Python, sin módulos del paquete."""
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd
from functools import reduce

stats = Counter()

def require(condition, context):
    if not condition:
        raise ArithmeticError(context)

def graph(n, edges):
    adj = [set() for _ in range(n)]
    for i, j in edges:
        adj[i].add(j)
        adj[j].add(i)
    return adj

def all_nonempty(n):
    edges = list(combinations(range(n), 2))
    for k in range(1, len(edges)+1):
        for chosen in combinations(edges, k):
            yield graph(n, chosen)

def cuts(adj):
    n = len(adj)
    e = sum(map(len, adj)) // 2
    ell = n.bit_length()
    core = set(range(n))
    while True:
        keep = {v for v in core if 2*n*len(adj[v] & core) >= e}
        if keep == core:
            break
        core = keep
    deg = {v: len(adj[v] & core) for v in core}
    e1 = sum(deg.values())//2
    require(2*e1 > e, ("poda", adj))
    classes = defaultdict(set)
    for v in core:
        classes[deg[v].bit_length() - 1].add(v)
    checked = 0
    for i in classes:
        for j in classes:
            if j < i:
                continue
            U, V = classes[i], classes[j]
            m = sum(len(adj[u] & V) for u in U) // (1+(i==j))
            if m*ell**2 < e1:
                continue
            if i != j:
                sides = [(U, V)]
            else:
                first, *others = sorted(U)
                sides = (({first,*s},U-{first,*s}) for t in range(len(others))
                         for s in combinations(others,t))
            for X,Y in sides:
                left = [len(adj[x] & Y) for x in X]
                eb = sum(left)
                if 2*eb < m:
                    continue
                delta = max(left + [len(adj[y] & X) for y in Y])
                require(X.isdisjoint(Y) and 2**i*len(X)+2**j*len(Y) <= 2*e1, ("volumen", adj))
                require(2**(i+j)*len(X)*len(Y) <= e1**2, ("AM-GM",adj))
                require(eb*4*ell**2 >= e, ("aristas",adj))
                require(eb**2*64*ell**4*n > 2*e*delta*len(X)*len(Y), ("64", adj))
                checked += 1
                stats['cortes diagonales' if i==j else 'cortes cruzados'] += 1
    require(checked, ("sin corte", adj))
    stats['grafos reducción'] += 1

def product(A,B):
    cols = list(zip(*B))
    return [[sum(a*b for a,b in zip(row,col)) for col in cols] for row in A]

def trace(M):
    return sum(row[i] for i,row in enumerate(M))

def psd(M):
    # Eliminación simétrica. Si el pivote vale cero, una fila no nula
    # produciría un menor principal 2 por 2 negativo. Escalados positivos.
    while M:
        a = M[0][0]
        if a < 0:
            return False
        rest = [r[1:] for r in M[1:]]
        row = M[0][1:]
        if not a:
            if any(row):
                return False
            M = rest
            continue
        M = [[a*z-x*y for z,y in zip(r,row)] for r,x in zip(rest,row)]
        t = reduce(gcd,(x for row in M for x in row),0)
        if t > 1:
            M = [[x//t for x in row] for row in M]
    return True

def lower_ratio(adj):
    # Cota inferior de Lambda^2 = sup ||Ax||^2/||x||^2.
    top,bot = max(map(len,adj)),1
    for root in range(len(adj)):
        comp = {root}
        while (new := comp.union(*(adj[v] for v in comp))) != comp:
            comp = new
        if root != min(comp) or len(comp) == 1:
            continue
        x = [int(i in comp) for i in range(len(adj))]
        for t in range(6):
            y = [sum(x[j] for j in a) for a in adj]
            num,den = sum(i*i for i in y),sum(i*i for i in x)
            if num*bot > den*top:
                top,bot = num,den
            x = y
    d = gcd(top,bot)
    return top//d,bot//d

def test_labels(adj):
    # Solo se prohíbe compartir un vecino. Se permite compartir con el vecino.
    lab = [set() for _ in adj]
    for layer,seq in enumerate((range(len(adj)),reversed(range(len(adj))))):
        for x in seq:
            if x%4 == 3 or (x%4 == 2 and layer == 0):
                continue
            used = set().union(*(lab[v] for u in adj[x] for v in adj[u]))
            s = layer*len(adj)
            while s in used:
                s += 1
            lab[x].add(s)
    return lab

def walks(adj,k,mode):
    n = len(adj)
    L,m = 2*k,(k-1)//2
    rg = range(n)
    if mode == 'disjunto':
        labels = [{2*i,2*i+1} for i in rg]
        color = lambda i,j: (min(i,j),max(i,j))
    elif mode == 'vacio':
        labels = [set() for i in rg]
        color = lambda i,j: (i+j)%n
    else:
        labels = test_labels(adj)
        color = lambda i,j: (i+j)%n
    delta = max(map(len,adj))
    require(all(len(s)<=2 for s in labels), "tamaño")
    for x in rg:
        require(all(not(labels[u]&labels[v]) for u,v in combinations(adj[x],2)), "H'")
        require(len({color(x,y) for y in adj[x]}) == len(adj[x]), "colores")
    if any(labels[x]&labels[y] for x in rg for y in adj[x]):
        stats["casos H' sin H"] += 1
    if any(not s for s in labels):
        stats["casos con vacíos"] += 1
    A = [[int(v in adj[u]) for v in rg] for u in rg]
    pw = [[[int(i==j) for j in rg] for i in rg]]
    for _ in range(L):
        pw.append(product(pw[-1],A))
    num,den = lower_ratio(adj)
    pairs = [[len(labels[i]&labels[j]) for j in rg] for i in rg]
    edges = [(i,j,color(i,j)) for i in rg for j in adj[i]]
    equalcolor = [(i,j,u,v) for i,j,c in edges for u,v,d in edges if c==d]
    cnt = [[0]*4 for _ in range(L)]
    total,bad = 0,0
    cycles = set()
    def visit(path):
        nonlocal total,bad
        if len(path)<L:
            for v in adj[path[-1]]:
                visit(path+(v,))
            return
        if path[0] not in adj[path[-1]]:
            return
        total += 1
        cols = [color(path[i],path[(i+1)%L]) for i in range(L)]
        used = set().union(*(labels[v] for v in path))
        if (len(set(path)) < L or len(set(cols)) < L or
                len(used) < sum(len(labels[v]) for v in path)):
            bad += 1
        else:
            cycles.add(frozenset(frozenset((path[i],path[(i+1)%L])) for i in range(L)))
        for g in range(1,L):
            d = pairs[path[0]][path[g]]
            cnt[g][0] += d>0
            cnt[g][1] += d
            cnt[g][2] += path[0]==path[g]
            cnt[g][3] += cols[0]==cols[g]
    for v in rg:
        visit((v,))
    require(total == trace(pw[L]) and total-bad==4*k*len(cycles), ("paseos",adj))
    stats["paseos"] += total
    stats["ciclos (por caso)"] += len(cycles)
    for g in range(1,L):
        z = [0]*4
        for i in rg:
            for j in rg:
                w = pw[g][i][j]*pw[L-g][j][i]
                z[0] += (pairs[i][j]>0)*w
                z[1] += pairs[i][j]*w
                z[2] += (i==j)*w
        z[3] = sum(pw[g-1][j][u]*pw[L-g-1][v][i] for i,j,u,v in equalcolor)
        require(z==cnt[g]==cnt[L-g], ("conteos",g,z,cnt[g],adj))
        stats["separaciones"] += 1
        # Contraste adicional del argumento de interpolación de la revisión.
        tm = trace(pw[L-2])
        require(z[1]**2 <= 4*delta*total*tm and z[2]**2 <= delta*total*tm
                and z[3] <= delta*tm, ("interpolación", k,g,z,adj))
        stats["cotas nuevas"] += 3
        if g>k:
            continue
        Me = [[pw[g][i][j]*(i==j) for j in rg] for i in rg]
        Ml = [[pw[g][i][j]*pairs[i][j] for j in rg] for i in rg]
        Mc = [[0]*n for _ in rg]
        for i,j,u,v in equalcolor:
            Mc[i][v] += pw[g-1][j][u]
        for M,factor in ((Me,delta),(Ml,4*delta),(Mc,delta**2)):
            M2 = product(M,M)
            require(psd([[int(i==j)*factor*num**(g-1)-M2[i][j]*den**(g-1)
                          for j in rg] for i in rg]), ("norma",adj,g,factor))
            stats["normas exactas"] += 1
    ub = k*sum(sum(c[1:]) for c in cnt)
    q = 2*k-2*m-1
    require(bad<=ub and ub**2*den**q <= (4*k*(2*k-1)*trace(pw[2*m]))**2*delta*num**q,
            ("unión",adj))
    stats[f"casos 2k={L}"] += 1
    if mode=='disjunto':
        print(f"distintos 2k={L} n={n} total={total} malos={bad} ciclos={len(cycles)}")

for n in range(2,7):
    for adj in all_nonempty(n):
        cuts(adj)
        if n <= 5:
            walks(adj,2,'reuso')
            walks(adj,3,'reuso')

for n,k in [(4,2),(6,3),(8,4),(10,5),(6,7),(14,7)]:
    adj = graph(n,((i,(i+1)%n) for i in range(n)))
    for mode in ('disjunto','reuso','vacio'):
        walks(adj,k,mode)
for a,b in [(3,3),(4,4),(2,5)]:
    adj = graph(a+b,((i,j) for i in range(a) for j in range(a,a+b)))
    for mode in ('disjunto','reuso','vacio'):
        walks(adj,3,mode)
for q,x in [(2,337),(4,978)]:
    j=4*q
    def enough(u):
        return 2**u >= 2**(2*q*(4*j+18)) * (u+1)**(8*q)
    require(enough(x) and 2*(x+1)**(8*q) > (x+2)**(8*q),"umbral")
    print(f"eta=1/{q} dato={x} menor exponente entero suficiente={next(i for i in range(1,x+1) if enough(i))}")
for t,v in sorted(stats.items()):
    print(t,v)
print("CONTRASTE_OK")
