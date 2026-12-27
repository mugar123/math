"""Contrasta el coste, la extracción por máximos y el margen racional de B-159."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from sys import argv


def check(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def corners(rows, limit):
    for i, size in enumerate(rows, 1):
        for h in range(4, size+1):
            if i >= 4 and i+h >= limit:
                yield i,h


def profile(rows, k, c, limit):
    j = len(rows)
    x = sum(rows)
    y = j*c
    small = (j+c)*(j+c-1)
    w = max(0, j+k-1)
    z = list(corners(rows, limit))
    check(30*x+8*y <= 90*w+small+56*len(z),
          "coste puntual", rows, "columnas", k, "medias", c, "suma mínima", limit)
    collected = set()
    for i,h in z:
        a = max(4,10-h)
        left = tuple(range(i-a+1,i+1))
        right = tuple(range(h-(10-a)+1,h+1))
        check(min(left+right) >= 1 and len(left) >= 4 and
              len(right) >= 4 and len(left)+len(right) == 10, "tamaño", i,h)
        check(all(rows[r-1] >= u for r in left for u in right),
              "producto no permitido", i,h)
        collected.add((left,right))
    check(len(collected)==len(z), "dos esquinas con idéntica elección")
    return len(z)


def certificates():
    check(F(170,805)>F(2111,10000) and F(110,945)>F(1164,10000), "logaritmos")
    lower = F(2111,10000)*F(1164,10000)-F(1,100000)
    check(lower>F(245,10000), "rectángulo")
    base = 30*F(622,10000)+8*F(245,10000)
    loss = 90*F(21651248,10**9)+F(108,1000)
    exceptions = F(30+3*8,10**6)
    margin = base-loss-exceptions
    check(margin>F(53,10000), "excepciones",margin)
    check((F(53,10000)-90*F(1,50000))/56==F(1,16000), "umbral y redondeo")
    return margin


def main():
    if argv[1:] not in ([],["--self-test"]):
        raise SystemExit(2)
    margin = certificates()
    # Cambiar solo el umbral de diez a once invalida este certificado.
    limit = 11 if len(argv)==2 else 10
    profile((5,)*5,5,5,limit)
    count = hits = 0
    for j in range(8):
        for k in range(8):
            for shape in combinations_with_replacement(range(k+1),j):
                rows=shape[::-1]
                for c in range(1+min(rows,default=k)):
                    hits += profile(rows,k,c,limit)
                    count += 1
    print(f"CONTROL_OK perfiles={count} grupos={hits} margen={margin} umbral=1/16000")


if __name__=="__main__":
    main()
