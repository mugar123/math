"""B-107. Comprobación entera independiente del generador."""
from fractions import Fraction as Q
import argparse
import json
import hashlib
import lzma
from pathlib import Path

W = 10**14
S = 10**26
TARGET = Q(148821703710, 10**12)

def check(test, why):
    if not test:
        print("VIOLATION:", why)
        raise SystemExit(10)

def log_upper(x):
    def series(y):
        z = (y-1)/(y+1)
        return 2*(sum(z**j/j for j in range(1, 49, 2)) + z**49/(49*(1-z*z)))
    h = 0
    while x > 2:
        x /= 2
        h += 1
    return series(x) + h*series(Q(2))

def verify(data, target):
    N, L, paths, single = data
    check(type(N) is int and type(L) is int and 0 < L < N <= 100000 and N%2 == 0, 'malla')
    check(len(single) == N//2 and all(type(w) is int and w >= 0 for w in single), 'reserva')
    mass = [0]*N
    diff = [0]*(N+1)
    terms = 0
    for row in paths:
        check(len(row)==5 and all(type(v) is int for v in row), 'fila')
        k,d,a,b,w = row
        check(L <= k < k+d <= N and 0 < w <= W, 'intervalo o peso')
        check(0 <= a <= k and 0 <= a+b <= k+d, 'fase')
        for i in range(k,k+d):
            mass[i] += w
        for x in range(a,N,k):
            slope = b + ((x-a)//k)*d
            check(slope != 0, 'término estacionario')
            y = min(N,x+slope)
            check(0 <= y <= N, 'extremo')
            q = S*w*d//(2*W*abs(slope))
            lo,hi = sorted((x,y))
            diff[lo] += q
            diff[hi] -= q
            diff[N-hi] += q
            diff[N-lo] -= q
            terms += 1
    check(max(mass) <= W, 'exceso de marginal')
    slack = W*(N-L)-sum(mass)-sum(single)
    check(slack >= 0, 'reserva insuficiente')
    total = 0
    load = []
    for i in range(N):
        total += diff[i]
        load.append(total + S*single[min(i,N-1-i)]//(2*W))
    B = Q(min(load),S)
    upper = log_upper(Q(N,L))
    margin = B-upper
    print('N', N, 'L', L, 'filas', len(paths), 'términos', terms, 'holgura entera', slack)
    print('B ≥', B, 'log ≤', -(-upper*S//1), '/', S)
    print('margen ≥', margin*S//1, '/', S, '≈', float(margin), 'exceso ≈', float(margin-target))
    check(margin > target, f'margen exigido > {target}')

    return {"malla": str(N), "corte": str(Q(L,N)), "filas": str(len(paths)),
            "terminos": str(terms), "margen": "0,"+str(margin*10**12//1).zfill(12),
            "densidad": str(B)}

def transfer_test():
    for n in (11, 31, 127):
        for p in (5,7,11):
            for H in range((p+1)//2):
                for z in (-1,0,1,n//2,n-1):
                    for m in range(1,n+1):
                        hits = sum((m-z-s)%p==0 for s in range(-H,H+1))
                        counted = sum(abs(m-z-j*p)<=H for j in range(1+n//p))
                        check(counted <= hits, 'traslación')
                        edge = sum((m-r)%p==0 for r in (*range(1,H+1),*range(n-H+1,n+1)))
                        check(edge >= int(m<=H or m>n-H), 'borde')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--self-test',action='store_true')
    parser.add_argument('--constants', action='store_true')
    args = parser.parse_args()
    file = Path(__file__).with_name('certificado.json.xz')
    check(file.stat().st_size < 8000000, 'tamaño')
    encoded = file.read_bytes()
    decoder = lzma.LZMADecompressor(format=lzma.FORMAT_XZ, memlimit=16*1024**2)
    raw = decoder.decompress(encoded, max_length=8000000)
    check(decoder.eof and not decoder.unused_data and len(raw)<8000000, 'archivo XZ')
    data = json.loads(raw)
    transfer_test()
    constants = verify(data, Q(1) if args.self_test else TARGET)
    digest = hashlib.sha256(encoded).hexdigest()
    print("SHA256", digest)
    if args.constants:
        script = Path(__file__)
        record = {"constants": constants, "script": script.name,
                  "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest()}
        file.with_name("constants.json").write_text(json.dumps(record, indent=2)+"\n")
    print('CONTROL_OK')
