"""Control aritmético de B-310 sin Lean ni las rutinas de búsqueda."""
from pathlib import Path
import json
import sys


def require(ok, label):
    if not ok:
        raise ValueError(label)


def sieve(n):
    flags=[False,False]+[True]*(n-1)
    for k in range(2,n+1):
        if flags[k]:
            for i in range(k*k,n+1,k):
                flags[i]=False
    return {i for i in range(n+1) if flags[i]}


def inspect(q,b,r,classes):
    require(2<=q<=b<=r,"dominio")
    available=sieve(b)
    prev=q-1
    D=[0]*(r+1)
    for p,a in classes:
        require(type(p)==int and p in available,"compuesto")
        require(prev<p,"orden")
        require(type(a)==int and 0<=a<p,"clase")
        for i in range(a or p,r+1,p):
            D[i]+=1
        prev=p
    require(0 not in D[1:],"hueco")
    return len(classes),sum(D)-r,sum(d*(d-1)//2 for d in D),max(D)


def falsification():
    C=[(2,1),(3,2),(5,4)]
    require(inspect(2,5,5,C)==(3,1,1,2),"frontera buena")
    for r,A,label in [
        (5,[(2,0),(2,1)],"orden"),
        (5,[(2,1),(3,2),(4,0)],"compuesto"),
        (5,[(2,1),(3,2),(5,3)],"hueco"),
        (6,C,"hueco"),
        (5,[(2,1),(3,2),(5,5)],"clase")]:
        try:
            inspect(2,5,r,A)
        except ValueError as exc:
            require(str(exc)==label,"motivo de rechazo")
            continue
        raise RuntimeError("dato incorrecto aceptado")
    print("VIOLATION: se rechazaron primos repetidos, compuestos, huecos y una clase no canónica")
    return 10


def main():
    if "--self-test" in sys.argv:
        return falsification()
    folder=Path(__file__).resolve().parent
    table=json.loads((folder.parent/"tabla_fija"/"coberturas.json").read_text())
    rows=json.loads((folder/"ejemplos.json").read_text())
    require(len(table)==72 and len(rows)==2,"cantidad")
    seen=set()
    out=[]
    for row in table+rows:
        q,r,A=row["q"],row["n"],row["residuos"]
        P=sorted(p for p in sieve(r) if p>=q)
        require(len(P)==len(A),"residuos")
        result=inspect(q,P[-1],r,list(zip(P,A)))
        if q==5:
            seen.update(range(P[-1],r+1))
        else:
            out.append((q,r,result))
    require(seen==set(range(239,683)),"intervalo")
    require([(q,r) for q,r,_ in out]==[(7,733),(11,1879)],"ejemplos")
    print("CONTROL_OK",len(table),len(seen),out)
    return 0


if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError,TypeError,KeyError,IndexError) as err:
        print("VIOLATION:",str(err)[:160])
        sys.exit(10)
