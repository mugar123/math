"""B-164. Certificado racional para los rangos de dos primos incidentes."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import comb
from sys import argv

c = Q(9, 25)
beta = Q("0.5969682832")
# Tamaño, bajos, b, z, coeficientes de parejas, cortes, divisor, exponentes.
data = [
    (11,4,"0.45153","0.9928","1/15","1/3",50000,10**11,"0.59987","0.81801"),
    (11,3,"0.43595","0.98976","-1/10","2/5",100000,4*10**11,"0.60109","0.82429"),
    (10,5,"0.48517","0.99148","3/14","1/4",120000,5*10**11,"0.60040","0.80446"),
    (10,4,"0.45527","0.97942","2/15","1/3",65536,2*10**11,"0.60526","0.81651"),
    (11,4,"0.4538","1","1/15","1/3",128,700000,"0.59696","0.81710"),
]


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


@lru_cache(None)
def log_interval(y):
    check(y >= 1, "dominio de log")
    x = (y-1)/(y+1)
    lead = 2*sum(x**i/i for i in range(1,41,2))
    return lead, lead+2*x**41/(41*(1-x*x))


@lru_cache(None)
def li2(x):
    check(0 < x < 1, "dominio de Li2")
    lead = sum(x**i/(i*i) for i in range(1,49))
    return lead, lead+x**49/(49*49*(1-x))


def local(m, r, a, h):
    t = m-r
    check(0 < h and h*(r-1) <= 1, "frontera")
    tests = 0
    tight = []
    for j in range(m):
        for k in range(m-j):
            left = a*comb(j,2)+h*j*k
            right = max(0,j+k-1)
            check(left <= right, "tamaño",m,"rectángulo",j,k,left,">",right)
            tests += 1
            if left == right and j*k:
                tight.append((j,k))
    return tests,tight


def counts(m,r):
    # l es el rango mayor. v es el último rango menor con producto permitido.
    # Se agrupan las pérdidas de los rangos terminales de una misma franja.
    cases = 0
    positions = 0
    for l in range(m,21):
        for v in range(r,l):
            big = set(range(r,v+1))
            possible = {i for i in big if l-i >= m-r}
            check(len(big) <= (m-r)*len(possible), "retirada",l,v)
            cases += 1
    for j in range(r,12):
        # Todas las particiones en bloques consecutivos de los primeros j.
        for mask in range(1 << (j-1)):
            ends = [i for i in range(1,j) if mask & (1 << (i-1))]+[j]
            b = {i:min(e for e in ends if e>=i) for i in range(1,j+1)}
            cost = sum(1 for i,k in combinations(range(1,j+1),2) if b[i] == b[k])
            removed = 0
            found = set()
            for i in range(r,j+1):
                for l in range(i+m-r,j+m+1):
                    if l-b[i] < m-r:
                        removed += 1
                        continue
                    left = tuple(range(i-r+1,i+1))
                    right = tuple(range(l-(m-r)+1,l+1))
                    check(max(left) <= b[i] < min(right), "corte")
                    check((left,right) not in found, "inyección")
                    found.add((left,right))
                    positions += 1
            check(removed <= cost, "penalización",j,mask)
    return cases,positions


def certify(record):
    m,r,sb,sz,sa,sh,N,D,gamma,omega = record
    b,z,a,h = map(Q,(sb,sz,sa,sh))
    check(3*c>1 and 2*c<2*b<=z<=1 and r<m, "potencias")
    k,tight = local(m,r,a,h)
    ncases,blocks = counts(m,r)
    slo,shi = log_interval(b/c)
    X = slo*log_interval(z/b)[0]-li2(b/z)[1]+li2(c/z)[0]
    W = log_interval(1/c)[1]-1+Q(1,50000)
    margin = a*(slo if a>=0 else shi)**2/2 + h*X-W
    groups = margin/max((m-r)*h,(m-1)*a)-shi**2/(2*N)
    delta = groups-Q(N,D)
    check(delta > Q(1,10**9), "margen insuficiente",m,r)
    check(1-(1-beta)*z > Q(gamma), "posiciones")
    check(1-(1-beta)*b > Q(omega), "pérdida")
    print(f"{r}+{m-r} b={sb} z={sz} delta*10^9>{int(delta*10**9)}",
          f"rectángulos={k} igualdades={tight} columnas={ncases} bloques={blocks}")


def main():
    if argv[1:] not in ([],["--self-test"]):
        raise SystemExit(2)
    check(Q(1,2)<beta<Q(3,5) and 1-4*beta**2+2*beta**3>0, "raíz")
    if len(argv)>1:
        local(12,4,Q(1,15),Q(1,3))
        check(False, "se aceptó la extensión a doce")
    for row in data:
        certify(row)
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
