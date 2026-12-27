"""Recuento separado de B-213. Depósitos exactos sobre un denominador común."""
from decimal import Decimal as D, localcontext
from itertools import accumulate
from math import lcm
from pathlib import Path
import lzma
import json
import sys


def require(condition, *why):
    if not condition:
        print("VIOLATION:", *why)
        raise SystemExit(10)


def compare(file, sign, mutate):
    folder = Path(__file__).resolve().parents[2]/"packets"/"capacidad_fina"
    packed = (folder/(file+".json.xz")).read_bytes()
    require(len(packed) < 1500000, "volumen")
    reader = lzma.LZMADecompressor(memlimit=2**24)
    content = reader.decompress(packed, max_length=4000000)
    require(reader.eof and not reader.unused_data and len(content) < 4000000, "xz")
    N, start, rows, reserve, caps, flat = json.loads(content)
    require((N, start, len(reserve), len(caps)) == (3840, 2, 1920, 3838), "dimensiones")
    require(len(flat) <= len(caps), "tamaño de la fase uniforme")
    require(all(type(z) is int and z >= 0 for z in reserve+caps+flat), "entradas")
    W = 10**14
    # ln es correctamente redondeado en decimal. Con precisión 55 todos
    # sus argumentos aquí son enteros entre 1 y 3840. Se amplían a ambos
    # lados las diferencias de logaritmos en más de 10^10 veces la ulp.
    log = [None]+[D(k).ln() for k in range(1, N+1)]
    error = D("1e-40")
    usage = [0]*(N+1)
    events = []
    for k, d, a, b, weight in rows:
        require(all(type(z) is int for z in (k, d, a, b, weight)), "datos")
        require(k >= 2 and d > 0 and k+d <= N and weight > 0, "tiempo")
        require(a in range(k+1) and a+b in range(k+d+1), "fase")
        usage[k] += weight
        usage[k+d] -= weight
        left, right = a, a+b
        while left < N:
            require(right >= 0 and left != right, "término", left, right)
            begin, end = sorted([left, min(N, right)])
            events.append((begin, end, weight*d, abs(left-right)))
            left, right = left+k, right+k+d
    spent = list(accumulate(usage))
    if mutate:
        # La reserva es un presupuesto global, nunca se puede gastar dos veces.
        reserve[0] += 1+sum(caps)-sum(spent)-sum(flat)-sum(reserve)
    require(sum(caps) >= sum(spent)+sum(flat)+sum(reserve), "reserva global")
    expense = D(0)
    for i, budget in enumerate(caps, 2):
        background = flat[i-2] if i-2 < len(flat) else 0
        require(budget >= spent[i]+background, "sobregiro local", i)
        if sign == 1:
            ok = D(11*(budget-W)) <= W*(log[N]-log[i+1]-error) if i+1 < N else budget <= W
        else:
            ok = D(14*(W-budget)) >= W*(log[N]-log[i]+error)
        require(ok, "peso temporal", i)
        expense += (budget-background)*(log[i+1]-log[i]+error)
    # Primero se deposita en la recta original. Reflejar al final evita
    # contar dos veces o perder los cruces de la mitad.
    den = lcm(*(set(v for _, _, _, v in events)))
    prices = {}
    delta = [0]*(N+1)
    for i, j, numerator, v in events:
        if v not in prices:
            prices[v] = den//v
        value = numerator*prices[v]
        delta[i] += value
        delta[j] -= value
    profile = list(accumulate(delta))
    require(profile[-1] == 0 and min(profile) >= 0, "masa espacial")
    m = min(profile[i]+profile[N-1-i]+r*den for i, r in enumerate(reserve))
    # Se resta 10^-32 para absorber redondeos decimales. Se hacen menos
    # de 10^5 operaciones en cantidades de módulo inferior a 10^19
    # después de los logaritmos y del cociente de enteros exactos.
    lower = D(m)/D(2*den*W)-expense/W-D("1e-32")
    print(file, "recorridos", len(rows), "términos", len(events), "bits", den.bit_length(),
          "margen x 10^15", int(lower*10**15))
    return lower


def main():
    with localcontext() as ctx:
        ctx.prec = 55
        plus = compare("aumento", 1, "--self-test" in sys.argv)
        minus = compare("descenso", -1, False)
        require(plus > D(".156935076817") and minus > D(".140340899297"), "márgenes")
        bottom, top = D(".148821703710"), D(".14923041")
        gap = top-bottom
        # Comparaciones enteras estrictas, 2 < e < 3.
        require(8*10**12 > 3*3**7*408706290 and 1920 < 2**14, "cruce exacto")
        require(gap*10**12 == 408706290, "unidades")
        crossing = 2*(D(8).ln()-D(3).ln()-gap.ln())
        require(D(1920).ln() < D(13) and crossing > D(15), "límites")
        tail = gap*(crossing-12)+D("1e-35")
        left = 11*(plus-top)-D("1e-34")
        right = 14*(top-minus)+tail+D("1e-34")
        require(tail < D(".002275140"), "cola")
        require(left > D(".0847513") and right < D(".1267283"), "momento")
        require((left+bottom**2/2)/D(1).exp() > D(".0352521")+D("1e-30"), "inferior")
        require((right+top**2/2)/D(1).exp() < D(".0507171")-D("1e-30"), "superior")
        print("CONTROL_OK", "extremos internos x 10^12", int(left*10**12), int(right*10**12)+1)


if __name__ == "__main__":
    main()
