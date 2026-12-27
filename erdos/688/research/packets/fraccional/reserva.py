"""Optimización entera de la reserva y empaquetado. Uso: python3 reserva.py ip2.json"""
import json
import lzma
from pathlib import Path
import sys

W = 10**14
S = 10**26

def rebalance(data):
    n, low, paths, _ = data
    # Trabajamos en unidades de 1/S de densidad. Una unidad de reserva
    # añade exactamente unit de esas unidades a una celda y su reflejo.
    unit = S//(2*W)
    spare = (n-low)*W
    delta = [0]*(n+1)
    for k,d,a,b,w in paths:
        spare -= w*d
        for j in range((n-1-a)//k+1):
            x = a+j*k
            v = b+j*d
            y = min(n, x+v)
            gain = S*w*d//(2*W*abs(v))
            delta[min(x,y)] += gain
            delta[max(x,y)] -= gain
    level = 0
    for i in range(n):
        level += delta[i]
        delta[i] = level
    load = [delta[i]+delta[n-1-i] for i in range(n//2)]
    def need(z):
        return [max(0,(z-x+unit-1)//unit) for x in load]
    lo = min(load)
    hi = lo+(spare+1)*unit
    while lo+1<hi:
        mid = (lo+hi)//2
        if sum(need(mid))<=spare:
            lo = mid
        else:
            hi = mid
    return [n,low,sorted(paths),need(lo)]

if __name__ == '__main__':
    data = json.loads(Path(sys.argv[1]).read_bytes())
    raw = json.dumps(rebalance(data),separators=(',',':')).encode('ascii')
    Path('certificado.json.xz').write_bytes(lzma.compress(raw,preset=4))
