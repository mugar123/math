"""B-88. Comprobaciones finitas exactas, sin dependencias externas."""
from fractions import Fraction as Q
from itertools import product, permutations
from argparse import ArgumentParser


def need(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def w(j, k):
    a = min(j, k)
    return (j + 2 - a) * 2**a


def d(j, k):
    return w(j, k+1)-w(j, k)


def cap(j, k):
    return 2**min(j, k)


def local(j, k, price):
    need(w(j,k)-d(j,k) == price*cap(j,k), "precio", j, k, price)
    need(0 <= d(j,k) <= 2**j and w(j,k) <= 2**(j+1), "topes", j, k)


def game(parts, order, choices, J=4):
    X = set().union(*parts[0])
    n = len(X)
    cells = {(p,i): T for p,P in enumerate(parts) for i,T in enumerate(P)}
    r = max(map(len,cells.values()))
    m = {p: max([1]+[len(T & R) for T in P for (q,i),R in cells.items() if q!=p])
         for p,P in enumerate(parts)}
    F = {t:Q(1,n*n) for t in cells}
    js = range(1,J+1)
    G = {j:Q(1,J) for j in js}
    delta = Q(1,3)
    V = X.copy()
    k = [0]*n
    E = S = 0
    diff = dict.fromkeys(js,0)
    excess = dict.fromkeys(js,0)
    def mass(T, f, j):
        return sum(f(j,k[x]) for x in V & T)
    for p,i in zip(order,choices):
        F = {t:f for t,f in F.items() if t[0]!=p}
        before = sum(F.values())+sum(G.values())
        # El valor de la diferencia se calcula antes de modificar los pesos.
        def score(T):
            return sum(f*mass(T & cells[t],cap,J)/(m[t[0]]*2**J) for t,f in F.items()) - sum(
                G[j]*mass(T,d,j)/(r*2**j) for j in js)
        P = min(parts[p],key=score)
        R = parts[p][i]
        fail = P != R
        change = delta*(score(P)-score(R))
        S += len(R)
        E += fail*len(R)
        A,B = (P & V,R & V) if fail else (set(),set())
        for j in js:
            diff[j] += mass(B,d,j)-mass(A,d,j)
            excess[j] += (2 if fail else j+2)*(mass(R,cap,J)-len(R))
        old = {t:mass(cells[t],cap,J) for t in F}
        inc = {}
        for t in F:
            u = mass(A & cells[t],cap,J)-mass(B & cells[t],cap,J)
            inc[t] = u
            F[t] *= 1+delta*u/(m[t[0]]*2**J)
        for j in js:
            G[j] *= 1+delta*(mass(B,d,j)-mass(A,d,j))/(r*2**j)
        after = sum(F.values())+sum(G.values())
        need(after <= before <= 2 and after == before+change, "potencial",order,choices)
        for x in A:
            k[x] += 1
        V -= R
        for t in F:
            need(mass(cells[t],cap,J) <= old[t]+inc[t], "fila",t)
        for j in js:
            need((j+2)*n-mass(X,w,j) <= (j+2)*S-j*E+diff[j]+excess[j],
                 "prefijo",order,choices,j)
    # Cota superior racional de log(2 max(n²,J)) por longitud binaria.
    C = (2*max(n*n,J)).bit_length()
    def cost(a,b):
        return (a*C/delta+2*delta*b)/(1-delta)
    W = S-n+len(V)
    for j in js:
        err = 2**j*cost(r,n)+(j+2)*2**J*sum(cost(m[p],max(map(len,P))) for p,P in enumerate(parts))
        need(j*E <= (j+2)*W+(2**(j+1)-j-2)*len(V)+err, "final",j)


def layers(N,b):
    # Dos coordenadas de relleno se omiten, pues duplican cada recuento por N².
    coords = list(product(range(2*N),repeat=b))
    for bits in product(range(2),repeat=b*N):
        hits = [sum(bits[j*N+x[j]//2] == x[j]%2 for j in range(b)) for x in coords]
        need(hits.count(0)*2**b == len(coords) and 2*sum(hits)==b*len(coords),
             "capas",N,b,bits)
        need(sum(max(0,h-1) for h in hits)==sum(hits)-len(coords)+hits.count(0),"W")
    return 2**(N*b)


def mix(s,z):
    W = s-1+z
    def t(j):
        return 1+(j-2)*2**(j-1)
    j = 1
    while W > z*t(j+1):
        j += 1
    b = (W-z*t(j))/(j*2**(j-1)*z)
    u,v = z*(1-b)*2**j,z*b*2**(j+1)
    need(min(u,v)>=0 and u/2**j+v/2**(j+1)==z,"pesos",s,z)
    bound = min([s]+[((i+2)*(s-1)+2**(i+1)*z)/i for i in range(1,j+8)])
    total = u+v
    need(bound==min(s,s-1+total),"envolvente",s,z)
    if total<=1:
        need(1-total+(j*u+(j+1)*v)/2==s,"masa",s,z)
    else:
        z0 = z/total
        a = (1-z)/(1-z0)
        low = a*(j*u+(j+1)*v)/(2*total)
        N = 1
        while Q(N,2)*(1-z)<s:
            N += 1
        c = (1-z)/(1-Q(1,2**N))
        need(0<=a<=1 and 0<=c<=1 and low<=s<=c*N/2,"intervalo",s,z)
    return bound


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test",action="store_true")
    args = parser.parse_args()
    local(3,1,1 if args.self_test else 2)
    for j in range(1,65):
        for k in range(100):
            local(j,k,2)
    parts = [[{0,1,2},{3,4,5}], [{0,3},{1,4},{2,5}], [{0,4},{1,2,3,5}]]
    cases = 0
    for order in permutations(range(3)):
        for choices in product(*(range(len(parts[p])) for p in order)):
            game(parts,order,choices)
            cases += 1
    primes = (2,3,5)
    prime_parts = [[{x for x in range(13) if (x+1)%p==a} for a in range(p)]
                   for p in primes]
    prime_cases = 0
    for order in permutations(range(3)):
        for choices in product(*(range(primes[p]) for p in order)):
            game(prime_parts,order,choices)
            prime_cases += 1
    x = Q(8,17)
    upper = 2*sum(x**(2*k+1)/(2*k+1) for k in range(10))+2*x**21/21/(1-x*x)
    need(upper<Q(1021652,10**6) and 1/upper>Q(9788,10000),"9/25",upper)
    print("partidas modulares",prime_cases,"fracción inferior",float(1/upper),
          "margen",float(1/upper-Q(9788,10000)))
    count = sum(layers(N,b) for N in (1,2,3) for b in range(1,4))
    pairs = 0
    for a in range(1,33):
        for q in range(65):
            mix(1-Q(a,33)+Q(q,32),Q(a,33))
            pairs += 1
    for j in range(1,51):
        need(mix(Q(j,2),Q(1,2**j))==Q(j,2),"vértice",j)
    for N in (16,256,65536,2**32):
        n = 3*N*N*(2*N)**4
        need(n%N**2==0 and 12*N<=n and n//N**2>=1,"escala",N)
    print("partidas",cases,"ramas",count,"mezclas",pairs)
    print("ejemplo s=11/10 z=1/100 E=",float(mix(Q(11,10),Q(1,100))))
    print("CONTROL_OK")


if __name__=="__main__":
    main()
