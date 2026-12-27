"""Aritmética de los ejemplos de cuarto, dispersión y bloques. Sin dependencias."""
from fractions import Fraction as Q


def margen(beta, x, b, h=0):
    return min(2 * beta - b - h, 4 * beta - 3 * x, 1 + 3 * beta - 4 * x - b - h)


def main():
    u = Q('0.3679')
    for beta, eta, gamma in [('.28', '.00015', '.0005'), ('.36', '.079', '.2405'),
                             ('.3678', '.087', '.2639')]:
        k, t, g = map(Q, (beta, eta, gamma))
        assert margen(k, u, u) == g and 3*t < g and t < k
    b, x = Q('.515'), Q('.36795')
    w = max(x/3, x-(1-b)/2)
    assert 6*(1-b-x) == Q('.7023') and 2*(1-b-w) == Q('.7191')
    b, k, h = Q('.505'), Q('.3678'), Q('.01')
    d = 3*x+2*b-2
    assert d == Q('.11385') < margen(k, x, b, h) == Q('.1166')
    for h in (h, Q('.12')):
        assert k+h+b < 1 and margen(k, x, b, h)+h > d
    assert 6*(1-Q('.367881')-Q('.500001')) == Q('.792708') > Q('.7927')
    print("Ventanas y dispersión · 3 márgenes, 2 recortes y 2 ejemplos ponderados verificados.")


if __name__ == '__main__':
    main()
