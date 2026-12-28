"""B-380. Prueba independiente de los dos factores de dos en D."""
from argparse import ArgumentParser
from fractions import Fraction as F


def check(ok, err):
    if not ok:
        print("VIOLATION", err)
        raise SystemExit(10)


def test(n, mutate):
    P, T, S, K = (7, 11), (13, 17, 19), (23,), 2
    X = {p: set(range(1, n+1, p)) for p in P+T+S}
    pairs = [(p,q,x) for p,q in (P,P[::-1]) for x in X[p]&X[q]]
    V = [(p,r,x) for p in P for r in S for x in X[p]&X[r]]
    score = sum(1 for p,r,x in V if any(x in X[q] and p!=q for q in P))
    y = sum(len(X[t]&X[r]) for t in T for r in S)
    lost = sum(1 for p,r,x in V if sum(x in X[t] for t in T)<=K)
    J = len((X[7]|X[11]) & X[23])
    charge = lost + F(y,K+1)
    check((len(V),J,score,lost,y)==(2,1,2,0,3),"carga del centro")
    check(all(1<=x<=n for p,q,x in pairs),"intervalo")
    if n==76:
        # Cada pieza es la fila entera. Se anuncia el otro primo.
        check(score**2 == 2*len(pairs)*charge,"igualdad D2")
        check(score**2 > len(pairs)*charge,"factor D2 prescindible")
    else:
        # Las piezas son las clases de x mod 77 dentro de cada fila.
        # Solo la pieza {1,78} anuncia al otro primo.
        check(X[7]&X[11]=={1,78},"paso 77")
        budget = sum(1 + F(2,q) for q in P)
        check(budget<len(pairs),"presupuesto no discriminante")
        check(score == 2*J,"igualdad excepcional")
        coefficient=1 if mutate else 2
        check(score <= coefficient*J,"factor excepcional insuficiente")
    return n,len(pairs),len(V),score,J

if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args=parser.parse_args()
    print("CONTROL_OK",test(76,args.self_test),test(78,args.self_test))
