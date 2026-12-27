"""B-141. Aritmética entera para las convoluciones y racional para las series."""
from fractions import Fraction as F
from math import factorial, log
from sys import argv

S = 10**22


def check(ok, name):
    if not ok:
        print("VIOLATION:", name)
        raise SystemExit(10)


def logs(x):
    z = (x-1)/(x+1)
    check(0 <= z < 1, "dominio de log")
    l = 2*sum(z**j/j for j in range(1, 41, 2))
    return l, l+2*z**41/(41*(1-z*z))


def upper_even(t, k, ratio):
    return ratio*t**k/factorial(k)/(1-t*t/((k+1)*(k+2)))


def masses(u, d, upper, requests):
    # requests son ternas (nivel, inicio, fin). Medidas divididas por j!
    a, b = u*d + int(not upper), 360*d - int(upper)
    prev = [S]
    result = {}
    for j in range(1, 1+max(key[0] for key in requests)):
        row = []
        w = b-a+1
        total = 0
        for i in range(j*(w-1)+1):
            if i < len(prev):
                total += prev[i]
            if i >= w:
                total -= prev[i-w]
            x = j*a+i
            row.append((total + (x-1 if upper else 0))//x)
        for key in requests:
            level, start, end = key
            if level != j:
                continue
            left = max(0, d*start - (j-1 if upper else -j) - j*a)
            right = max(0, d*end + (0 if upper else 1) - j*a)
            result[key] = F(sum(row[left:right]), S)
        prev = row
    return result


def phi(s):
    l, h = logs(1/s)
    return 1/s-1-h, 1/s-1-l


def main(planted):
    for x, bound in [(F(195,180),81), (F(220,180),201),
                     (F(360,220),493), (F(360,195),614), (F(2),694)]:
        check(logs(x)[1] < F(bound,1000), "masa " + str(x))
    tiny = upper_even(F(81,1000),4,F(195,180))
    small = upper_even(F(201,1000),4,F(220,180))
    narrow = upper_even(F(493,1000),4,F(360,220))*694/493
    hi = masses(180, 10, True, [(2,640,720),(2,660,720),(4,0,880),
                                (4,0,1000),(4,1060,1440)])
    lo = masses(195, 10, False, [(3,660,805),(3,700,825),(3,820,1000)])
    for c, e, f in [(640,660,805),(660,700,825)]:
        margin = lo[3,e,f]-hi[2,c,720]-hi[4,0,880]
        print("margen altura", c, float(margin))
        check(margin > 0, "monotonía en altura")
    slope = lo[3,820,1000]-hi[4,0,1000]
    check(slope > F(1,100), "derivada en masa")
    large = 2*hi[4,1060,1440]+upper_even(F(694,1000),6,2)+tiny
    medium = F(360,195)*(masses(195,10,True,[(4,1000,1440)])[4,1000,1440]
                         + upper_even(F(614,1000),6,1))+small
    print("pendiente mínima",float(slope),"cotas",*map(float,(large,medium,narrow)))
    check(max(large,medium,narrow) < F(9,1000), "otras franjas")
    check(tiny < F(81,1000)/100, "resto pequeño")
    # D = 1 - lambda + lambda²/2 - lambda³/6 + cola3 + nivel4 - nivel5
    keys = [(3,1000,1080),(4,0,1000),(5,0,1000)]
    low, high = (masses(180,400,z,keys) for z in [False, True])
    l,h = logs(F(2))
    def poly(t):
        return 1-t+t*t/2-t**3/6
    lower = poly(h)+low[keys[0]]+low[keys[1]]-high[keys[2]]
    upper = poly(l)+high[keys[0]]+high[keys[1]]-low[keys[2]]
    print("D",float(lower),float(upper),"Phi",float(phi(upper)[0]),float(phi(lower)[1]))
    check(1-2*upper > F(9,1000), "ganancia total")
    t,w = logs(F(4,3))
    baseline = phi(F(2,3)*poly(w))[1]
    print("referencia", float(baseline), "UR", 1-log(2))
    check(baseline < F("0.30723"), "referencia")
    check(phi(upper)[0] > F("0.317" if planted else "0.316060"), "umbral Phi")
    check(F("0.4954583") < lower <= upper < F("0.4954589"), "intervalo D")
    check(phi(lower)[1] < F("0.316062"), "extremo superior de Phi")
    check(phi(F(2,3)*poly(t))[0] > F("0.30721"), "extremo inferior de referencia")
    # Diferencia finita de la identidad de convolución, por enumeración directa.
    from itertools import product
    for u in [180,195,220,359]:
        for d in [1,2,7]:
            for j in [1,2,3]:
                # Cinco nodos o menos en un intervalo junto al extremo inferior.
                a = u*d
                nodes = range(a, min(a+5,360*d))
                def exact(k):
                    counts = {}
                    for row in product(nodes,repeat=k):
                        weight = F(1,factorial(k))
                        for v in row:
                            weight /= v
                        key = sum(row)
                        counts[key] = counts.get(key,0)+weight
                    return counts
                prev = exact(j-1)
                for x,y in exact(j).items():
                    check(x*y == sum(prev.get(x-v,0) for v in nodes), "recurrencia")
    for m in [3,4,5,10,31,100,999,10000]:
        k = 2*(m//2+1)
        check(k-2 <= m < k and F(1,k) < logs(F(k,k-1))[0]
              and logs(F(k,k-1))[1] < F(1,k-1), "paridad y masa")
    print("CONTROL_OK")


if __name__ == "__main__":
    main("--self-test" in argv)
