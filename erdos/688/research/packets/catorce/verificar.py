"""B-59. Controles finitos enteros de trazas, conflictos y multiplicidad."""
import argparse
import sys
from itertools import combinations, product
from math import lcm, prod
from fractions import Fraction


def require(ok, detail):
    if not ok:
        print("VIOLATION:", detail, file=sys.stderr)
        raise SystemExit(10)


def test_graph(n, edges, k, case, cap=1, enumerate_walks=False):
    m = 2*k
    adj = [set() for _ in range(n)]
    for x, y in edges:
        adj[x].add(y)
        adj[y].add(x)
    deg = list(map(len, adj))
    delta = min(deg)
    require(delta > 0, (case, "aislado"))
    scale = lcm(*deg)
    weight = [scale//d for d in deg]
    # R = scale D^{-1} A es similar a scale B por conjugación diagonal.
    powers = [[[int(i == j) for j in range(n)] for i in range(n)]]
    for _ in range(m):
        prev = powers[-1]
        powers.append([[weight[i]*sum(prev[h][j] for h in adj[i])
                        for j in range(n)] for i in range(n)])
    def trace(r):
        return sum(powers[r][i][i] for i in range(n))
    t, s = trace(m), trace(m-2)
    require(t >= scale**m and s**k <= n*t**(k-1), (case, "momentos"))
    endpoint = sum(powers[2][i][i]*powers[m-2][i][i] for i in range(n))
    require(delta*endpoint <= cap*scale**2*s, (case, "extremo", delta*endpoint, cap*scale**2*s))
    # Una etiqueta compartible por clase y otra privada, o dos compartibles.
    groups = []
    for i in range(n):
        for group in groups:
            if all(j not in adj[i] and not adj[i] & adj[j] for j in group):
                group.append(i)
                break
        else:
            groups.append([i])
    labels = [set() for _ in range(n)]
    for a, group in enumerate(groups):
        for i in group:
            labels[i] = {a, n+(a if i % 2 == 0 else n+i)}
    for group in groups:
        require(sum(1+deg[i] for i in group) <= n, (case,"coste del símbolo"))
    colors, matchings = {}, []
    for i, j in edges:
        for c, matching in enumerate(matchings):
            if all(u != i and u != j for u, v in matching):
                break
        else:
            c = len(matchings)
            matchings.append([])
        matchings[c].extend([(i,j),(j,i)])
        colors[i,j] = colors[j,i] = c
    pairs = [(i,j,len(labels[i] & labels[j])) for i in range(n)
             for j in range(n) if labels[i] & labels[j]]
    same = [(i,j,u,v,weight[i]*weight[u]) for matching in matchings
            for i,j in matching for u,v in matching]
    union2 = 0
    for g in range(1,m):
        a,b = powers[g],powers[m-g]
        symbols = sum(r*a[i][j]*b[j][i] for i,j,r in pairs)
        vertices = sum(a[i][i]*b[i][i] for i in range(n))
        a,b = powers[g-1],powers[m-g-1]
        repeats = sum(w*a[j][u]*b[v][i] for i,j,u,v,w in same)
        require(repeats <= endpoint and vertices <= endpoint and symbols <= 2*endpoint,
                (case, g, "interpolación"))
        if min(g,m-g) == 1:
            require(symbols == 0 and repeats == endpoint, (case,g,"adyacentes"))
        if min(g,m-g) == 2:
            require(symbols == 2*endpoint, (case,g,"distancia dos"))
        union2 += m*(repeats + (symbols if min(g,m-g) >= 3 else 0))
    constant = m*(m-1)//2 + m*max(0,m-5)
    require(union2 <= 2*constant*endpoint, (case,"pares"))
    if enumerate_walks:
        total = good = count = 0
        cycles = set()
        def visit(path,w):
            nonlocal total,good,count
            i = path[-1]
            if len(path) < m:
                for j in adj[i]:
                    visit(path+(j,),w*weight[i])
                return
            if path[0] not in adj[i]:
                return
            total += w*weight[i]
            if len(set().union(*(labels[x] for x in path))) != 2*m:
                return
            if len({colors[path[j-1],path[j]] for j in range(m)}) != m:
                return
            good += w*weight[i]
            count += 1
            cycles.add(min(p[j:]+p[:j] for p in (path,path[::-1]) for j in range(m)))
        for start in range(n):
            visit((start,),1)
        require(total == t and 2*(t-good) <= union2, (case,"paseos"))
        require(count == 2*m*len(cycles) and good*delta**m <= count*scale**m,
                (case,"multiplicidad"))
    return len(pairs) > n, len(matchings) < len(edges)


def simple_cycle(m):
    # C_m con colores y etiquetas privados. Exactamente dos sentidos por raíz.
    adj = [{(i-1)%m,(i+1)%m} for i in range(m)]
    def walk(path):
        if len(path) == m:
            return int(path[0] in adj[path[-1]])
        return sum(walk(path+(j,)) for j in adj[path[-1]] if j not in path)
    require(sum(walk((i,)) for i in range(m)) == 2*m, ("ciclo",m))


def test_lists():
    # Cuatro aristas de C4 con colores privados. A lo sumo un veto por arista.
    choices = [[None]+[j for j in range(4) if j != i] for i in range(4)]
    for veto in product(*choices):
        total = 0
        for mask in range(16):
            selected = {i for i in range(4) if mask >> i & 1}
            kept = {i for i in selected if veto[i] not in selected}
            require(all(veto[i] not in kept for i in kept), ("veto",veto,mask))
            total += len(kept)
        require(total >= 16, ("esperanza",veto,total))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    test_graph(2, [(0,1)], 2, "K2, k=2", cap=0 if args.self_test else 1)
    test_lists()
    cases = shared = reused = 0
    for n in range(2,6):
        possible = list(combinations(range(n),2))
        for mask in range(1 << len(possible)):
            edges = [e for j,e in enumerate(possible) if mask >> j & 1]
            if len(set().union(*edges)) < n:
                continue
            for k in (2,3,7):
                a,b = test_graph(n,edges,k,(n,mask,k),enumerate_walks=(k==2))
                cases += 1
                shared += a
                reused += b
    for m in (4,6,14):
        simple_cycle(m)
        test_graph(m,[(i,(i+1)%m) for i in range(m)],m//2,("C",m),enumerate_walks=True)
    # K_64, etiquetas y colores privados, grado mínimo 63, k=2.
    n = 64
    exact = prod(range(n-3,n+1))//8
    lower = Fraction((n-1)**3*(n-1-6*8),8)
    require(exact >= lower > 0, ("K64",exact,lower))
    exponent = Fraction(13,100)-Fraction(87,700)
    constant = 14*13//2 + 14*9
    require(exponent == Fraction(1,175) and constant == 217, ("14",exponent,constant))
    for j in (1,5,8,9,10,20,100):
        ratio = Fraction(2*constant*10**6,10**j)
        require((ratio < 1) == (j >= 9), ("n=10^(175j)",j,ratio))
    print(f"casos={cases} con_símbolos_compartidos={shared} con_colores_reusados={reused}")
    print(f"K64 ciclos={exact} cota={lower} margen={float(exact-lower):.3f}")
    print(f"k=7 C={constant} exponente={exponent} error_en_10^1575={2*constant/1000:.3f}")
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
