"""Control por residuos y pesos enteros de los fuentes de B-319."""
from math import isqrt
from pathlib import Path
import sys,json,re

HERE=Path(__file__).resolve().parent
def check(ok,why):
    if not ok:
        raise ValueError(why)
def primes(q,n):
    return [p for p in range(q,n+1) if all(p%d for d in range(2,isqrt(p)+1))]

def witness(q,r,classes):
    P=primes(q,r)
    check(P==[p for p,_ in classes],"primos")
    hits=[0]*(r+1)
    for p,a in classes:
        check(0<=a<p,"residuo")
        for j in range(a or p,r+1,p):
            hits[j]+=1
    check(0 not in hits[1:],"hueco")
    return P[-1]

def covers(code):
    rows=re.findall(r"private def w(\d+)_(\d+) : List \(ℕ × ℕ\) :=\s+\[([^\]]*)\]",code)
    pk=HERE.parent
    data=[*json.loads((pk/'intermedio_siete'/'cinco.json').read_bytes()),
          json.loads((pk/'intermedio_siete'/'734.json').read_bytes()),
          *json.loads((pk/'testigos_siete'/'testigos.json').read_bytes())]
    source={(v["q"],v["n"]):v["residuos"] for v in data}
    done={5:set(),7:set()}
    count=0
    for qs,rs,t in rows:
        q,r=int(qs),int(rs)
        L=[(int(p),int(a))for p,a in re.findall(r"\((\d+),(\d+)\)",t)]
        b=witness(q,r,L)
        check(source[q,r]==[a for _,a in L],"testigo")
        done[q].update(range(b,r+1))
        count+=len(L)
    check(done[5]==set(range(683,739)),"tamaños de 5")
    check(done[7]=={733,734}|set(range(739,907)),"tamaños de 7")
    return len(rows),count

def pack(v):
    return int.from_bytes(b"".join(x.to_bytes(4,"little")for x in v),"little")

def prices(b,a,w,C,R):
    check(0<=a<11 and len(w)==b and all(0<=x<2**20 for x in w),"peso")
    check(not any(w[(a-1)%11::11]),"prefijo")
    D=[]
    for p in R:
        s=[0]*p
        for i,v in enumerate(w):
            s[i%p]+=v
        D.append(max(s))
    check(D==C,"máximos")
    margin=sum(w)-sum(D)
    check(margin>0,"margen")
    return margin

def exclusion(code):
    ids=set()
    counts=0
    margins=[]
    for b,r in [(733,838),(839,886),(887,906)]:
        R=primes(12,r)
        text='private def ps'+str(r)+' : List ℕ := ['+', '.join(map(str,R))+']\n'
        check(code.count(text)==1,"resto")
        ts=code.split('private def rows'+str(r)+' : List Ticket :=')[1].split(']')[0]
        vals=[tuple(int(z,0) for z in t)for t in re.findall(
            r"⟨(\d+),(0x[0-9a-f]+),(\d+),(0x[0-9a-f]+)⟩",ts)]
        check([t[2] for t in vals]==list(range(11)),"anclas")
        for m,z,a,t in vals:
            w=[0 if x%11==a else min(x,b+1-x,b//3) for x in range(1,b+1)]
            check(m==b and z==pack(w),"precios")
            C=[int.from_bytes(s,'little') for s in unpack(t,len(R))]
            margins.append(prices(b,a,w,C,R))
            counts+=len(R)
        ids.update(range(b,r+1))
    check(ids==set(range(733,907)),"exclusiones")
    return len(margins),counts,min(margins)

def unpack(t,d):
    check(t<1<<(32*d),"cotas")
    data=t.to_bytes(4*d,'little')
    return [data[j:j+4] for j in range(0,len(data),4)]

def negative():
    def reject(f,why):
        try:
            f()
        except ValueError as err:
            check(str(err)==why,"otro motivo")
            return
        raise RuntimeError("no rechazado")
    reject(lambda:witness(7,11,[(11,3)]),"primos")
    reject(lambda:witness(7,11,[(7,8),(11,3)]),"residuo")
    reject(lambda:witness(7,11,[(7,1),(11,3)]),"hueco")
    check(prices(2,0,[1,1],[1],[13])==1,"bueno")
    reject(lambda:prices(2,0,[1,2**20],[2**20],[13]),"peso")
    reject(lambda:prices(2,1,[1,1],[1],[13]),"prefijo")
    reject(lambda:prices(2,0,[1,1],[0],[13]),"máximos")
    reject(lambda:prices(2,0,[0,1],[1],[13]),"margen")
    reject(lambda:unpack(2**32,1),"cotas")
    print("VIOLATION: ocho alteraciones rechazadas por su causa")
    return 10

def main():
    if "--self-test" in sys.argv:
        return negative()
    root=HERE.parents[2]
    A=covers((root/"SevenCovers.lean").read_text())
    B=exclusion((root/"SevenPrices.lean").read_text())
    print("CONTROL_OK",*A,*B,"733..734 + 739..906")
    return 0
if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError,TypeError,KeyError,IndexError) as err:
        print("VIOLATION:",str(err)[:160])
        sys.exit(10)
