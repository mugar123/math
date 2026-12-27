"""Candidatos para B-213 sobre los recorridos de B-107.

Uso opcional sin intervenir en el control. Usar una ruta de salida nueva para cada ejecución.
Requiere Python, SciPy y NumPy, y para varias pasadas un compilador C++17. Los números de coma flotante guían la
búsqueda. El control de las tablas finales solo usa enteros y racionales.
"""
import ctypes
import subprocess
import tempfile
import json
import lzma
import math
import sys
import time
from pathlib import Path
from array import array

import numpy as np
from scipy.optimize._highspy._core import _Highs

INPUTS = Path(__file__).resolve().parents[3]/'research'/'packets'/'fraccional'
W = 10**14
S = 10**26


def columns():
    seed = INPUTS/"certificado.json.xz"
    n, low, paths, _ = json.loads(lzma.decompress(seed.read_bytes()))
    if n != 3840 or low != 2:
        raise ValueError('malla de entrada')
    for k, d, a, b, weight in paths:
        if weight >= 10**10:
            yield k, d, a, b
    for k in range(2, 128):
        for a in {0, 1, k//8, k//4, k//2, (k+1)//2, k-1}:
            yield k, 1, a, 1
            if a:
                yield k, 2, a, -1


def matrix(n, low, end, rows):
    # Se usa el plegado y las filas de B-107, con presupuestos temporales variables.
    h = n//2
    m = h+end-low+1
    ix = array('i')
    val = array('d')
    ptr = array('i', [0])
    ix.extend(range(h))
    val.extend([1.]*h)
    ptr.append(len(ix))
    for j in range(h):
        ix.extend([j, m-1])
        val.extend([-0.5, 1.])
        ptr.append(len(ix))
    for k in range(low, end):
        ix.extend([h+k-low, m-1])
        val.extend([1., -1.])
        ptr.append(len(ix))
    # Una traslación uniforme contribuye log(1+1/k) por unidad temporal.
    for k in range(low, end):
        ix.append(h+k-low)
        val.append(1.)
        ptr.append(len(ix))
    for k, d, a, b in rows:
        ix.extend(range(h+k-low, h+k+d-low))
        val.extend([1.]*d)
        x = np.arange(a, n, k)
        v = np.arange(len(x))*d+b
        y = np.minimum(n, x+v)
        dots = (-0.5*d)/v
        diff = np.bincount(x, dots, minlength=n+1) - np.bincount(y, dots, minlength=n+1)
        dens = np.cumsum(diff[:n])
        folded = dens[:h]+dens[:h-1:-1]
        ids = np.flatnonzero(abs(folded) > 1e-12)
        ix.extend(ids.tolist())
        val.extend(folded[ids].tolist())
        ptr.append(len(ix))
    return np.array(ptr), np.array(ix), np.array(val)


def reserve(n, low, paths, caps, uniform):
    unit = S//(2*W)
    spare = sum(caps[low:])-sum(uniform)
    delta = [0]*(n+1)
    for k, d, a, b, w in paths:
        spare -= w*d
        for j in range((n-1-a)//k+1):
            x = a+j*k
            v = b+j*d
            y = min(n, x+v)
            gain = S*w*d//(2*W*abs(v))
            delta[min(x, y)] += gain
            delta[max(x, y)] -= gain
    level = 0
    for i in range(n):
        level += delta[i]
        delta[i] = level
    load = [delta[i]+delta[n-1-i] for i in range(n//2)]
    def need(z):
        return [max(0, (z-x+unit-1)//unit) for x in load]
    lo = min(load)
    hi = lo+(spare+1)*unit
    while lo+1 < hi:
        mid = (lo+hi)//2
        if sum(need(mid)) <= spare:
            lo = mid
        else:
            hi = mid
    gain = sum(z/W*math.log1p(1/k) for k, z in enumerate(uniform, low))
    return [n, low, sorted(paths), need(lo), caps[low:], uniform], lo/S + gain


def more_columns(lib, n, low, end, rows, sol):
    h = n//2
    dual = -np.asarray(sol.row_dual)*n
    f = np.cumsum(np.r_[0., dual[:h], dual[:h][::-1]])
    g = np.cumsum(np.r_[np.zeros(low+1), dual[h:-1]])
    out = np.empty((2*n, 4), dtype=np.int32)
    count = lib.price(n, low, end,
                      *(ctypes.c_void_p(a.ctypes.data) for a in (f, g, out)), 2)
    if count < 0 or count > 2*n:
        raise ValueError("número de columnas")
    return list(dict.fromkeys(rows+[tuple(t) for t in out[:count].tolist()]))


def solve(scale, limit, output, iterations=1, lib=None):
    start = time.monotonic()
    n, low, end = 3840, 2, 2956
    h = n//2
    m = h+end-low+1
    caps = [0]*low + [int(W*(1+min(limit, math.log(n/(i+(scale>0))))/scale))-50 for i in range(low, n)]
    if min(caps[low:]) <= 0:
        raise ValueError('marginal no positiva')
    rows = list(dict.fromkeys(columns()))
    for it in range(iterations):
        rows = step(n, low, end, h, m, rows, caps, start, scale, output, it, iterations, lib)


def step(n, low, end, h, m, rows, caps, start, scale, output, it, iterations, lib):
    ptr, idx, vals = matrix(n, low, end, rows)
    b = np.r_[np.zeros(h), np.array(caps[low:end])/W, sum(caps[end:])/W]
    lp = _Highs()
    for key, value in [('threads', 1), ('output_flag', False), ('solver', 'ipm'),
                       ('primal_feasibility_tolerance', 1e-9), ('presolve', 'off'),
                       ('run_crossover', 'off'), ('ipm_optimality_tolerance', 1e-8)]:
        lp.setOptionValue(key, value)
    lp.addRows(m, np.full(m, -np.inf), b, 0, [], [], [])
    ncols = len(ptr)-1
    obj = np.zeros(ncols)
    obj[0] = -1
    obj[m:m+end-low] = -np.log1p(1/np.arange(low, end))
    lp.addCols(ncols, obj, np.zeros(ncols), np.full(ncols, np.inf),
               len(idx), ptr, idx, vals)
    print("inicio", scale, len(rows), len(idx), time.monotonic()-start, flush=True)
    lp.run()
    x = lp.getSolution().col_value
    paths = []
    left = caps.copy()
    for (k, d, a, b), z in zip(rows, x[m+end-low:]):
        weight = min(int(z*W), min(left[k:k+d]))
        if weight > 0:
            paths.append((k, d, a, b, weight))
            for i in range(k, k+d):
                left[i] -= weight
    uniform = [max(0, min(left[k], int(W*x[m+k-low]))) for k in range(low, end)]
    data, level = reserve(n, low, paths, caps, uniform)
    price = sum(caps[i]/W*math.log1p(1/i) for i in range(low, n))
    print("margen", level-price, "cociente", (level-price-.14923041)*scale,
          "tiempo", time.monotonic()-start, "estado", lp.modelStatusToString(lp.getModelStatus()))
    raw = json.dumps(data, separators=(',', ':')).encode('ascii')
    dest = output if it+1 == iterations else f"{output}.{it}"
    with Path(dest).open('xb') as f:
        f.write(lzma.compress(raw, preset=4))
    if it+1 < iterations:
        # Se retienen las columnas activas y se agregan las más caras por celda.
        active = [r for r, z in zip(rows, x[m+end-low:]) if z >= 1e-5]
        return more_columns(lib, n, low, end, active, lp.getSolution())


if __name__ == "__main__":
    args = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    iterations = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    if iterations == 1:
        solve(*args)
    else:
        with tempfile.TemporaryDirectory() as work:
            lib = Path(work)/"precio.so"
            source = INPUTS/"precio.cpp"
            subprocess.run(["g++", "-std=c++17", "-O3", "-fPIC", "-shared",
                            str(source), "-o", str(lib)], check=True)
            solve(*args, iterations, ctypes.CDLL(str(lib)))
