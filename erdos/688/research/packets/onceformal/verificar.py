"""B-165. Grupos sin etiquetas, coste por columnas y dos certificados racionales."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from sys import argv


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def prefixes(limit):
    equality = []
    total = 0
    for d in range(limit+1):
        for j in range(d+1):
            k = d-j
            cost = j*(j-1)+10*j*k+10*max(j-6, 0)
            right = 30*max(0,d-1)
            check(cost <= right,"prefijo",j,k,cost,">",right)
            total += 1
            if j*k and cost == right:
                equality.append((j,k))
    check(equality == [(5,5),(6,4)],"igualdad",equality)
    return total


def shapes():
    cases = groups = 0
    for earlier in range(10,16):
        for degree in range(earlier+1):
            neighbours = set(range(degree))
            count = sum(1 for P in combinations(range(earlier),10)
                        if len(neighbours.intersection(P)) >= 4)
            exact = sum(comb(degree,t)*comb(earlier-degree,10-t) for t in range(4,11))
            check(count == exact,"conteo",earlier,degree)
            if degree>=4:
                check(count>=comb(earlier-4,6),"seis libres",earlier,degree)
            corr = max(0,degree-6) if earlier==10 else 0
            check(degree<=3+3*count+corr,"capacidad",earlier,degree)
            cases += 1
            groups += count
    return cases,groups


def sharp():
    # Optimizar de forma independiente cada columna alta sin presuponer monotonía.
    # Hay j primos bajos que ven a todos los demás bajos. El máximo de los
    # altos es el único máximo de cada grupo que los incluye.
    cases = 0
    equal = []
    for d in range(32):
        for j in range(d+1):
            k = d-j
            upper = j*(j-1)-30*comb(j,11)
            for i in range(k):
                prev = j+i
                def score(t):
                    g = sum(comb(t,r)*comb(prev-t,10-r) for r in range(4,11))
                    return 10*t-30*g
                upper += max(score(t) for t in range(j+1))
            right = 30*max(d-1,0)
            check(upper<=right,"pérdida",d,j)
            if d==11 and upper==right:
                equal.append((j,k))
            cases += 1
    check((6,5) in equal and 6*5+10*6*5==30*10+30,"caso extremo")
    return cases


def rel(x,y):
    check(x>=y>0,"logaritmo",x,y)
    z = (x-y)/(x+y)
    return 2*z+F(2,3)*z**3


def arithmetic(b,m,l,d):
    a = F(9,25)
    check(rel(b,a)>F(m,100000),"masa baja",b)
    edge = [b+(1-a-b)*i/128 for i in range(129)]
    cert = sum(rel(min(b,1-y),a)*rel(y,x) for x,y in zip(edge,edge[1:128]))
    check(cert>F(l,10**6),"escalera",b)
    pair_error = F(2,100000)
    withdrawn = F(3+10,10**6)
    excess = F(21651248,10**9)
    margin = F(m,100000)**2+10*F(l,10**6)-30*excess-pair_error-withdrawn
    net = margin-30*F(1,50000)
    check(net*10**10==m*m+100000*l-6501704400,"unidades")
    check(net*d>=30,"umbral",b,d)
    return net


def main():
    if argv[1:] not in ([],["--self-test"]):
        raise SystemExit(2)
    total = prefixes(11 if argv[1:] else 10)
    cases,groups = shapes()
    profiles = sharp()
    narrow = arithmetic(F(89,200),21196,62544,1500)
    wide = arithmetic(F(227,500),23198,62144,1200)
    print("CONTROL_OK",total,"prefijos",cases,"columnas",groups,"grupos",
          profiles,"perfiles","netos",narrow,wide)


if __name__=="__main__":
    main()
