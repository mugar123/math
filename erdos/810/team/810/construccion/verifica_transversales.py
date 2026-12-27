"""Reproduce los ensayos y verifica directamente cada tabla obtenida."""
import itertools
import pathlib
import subprocess
import os

ROOT = pathlib.Path(__file__).resolve().parent
SEED = 810

def comprobar(tipo, n, k, pares):
    sumar = (lambda x,y:x^y) if tipo=="xor" else (lambda x,y:(x+y)%n)
    restar = (lambda x,y:x^y) if tipo=="xor" else (lambda x,y:(x-y)%n)
    mapa = dict(tuple(map(int,p.split(":"))) for p in pares)
    assert len(mapa)==len(pares)==k
    assert all(0<=s<n and 0<=t<n for s,t in mapa.items())
    T = [[None]*n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            s = sumar(x,y)
            if s in mapa:
                T[x][y] = restar(x,mapa[s])
    assert sum(v is not None for fila in T for v in fila)==n*k
    for fila in T+list(zip(*T)):
        usados = [v for v in fila if v is not None]
        assert len(usados)==len(set(usados))==k
    for f,g in itertools.combinations(T,2):
        ambos = [z for a,b in zip(f,g) if a is not None and b is not None
                 for z in (a,b)]
        assert len(ambos)==len(set(ambos))

def ensayo(tipo,n,k,muestras=0,tope=10_000_000):
    salida = subprocess.check_output(
        [ROOT/"transversales",tipo,str(n),str(k),str(muestras),str(SEED),str(tope)],
        text=True).strip()
    encabezado = salida.split()
    if encabezado[5]=="testigo":
        comprobar(tipo,n,k,encabezado[6:])
    return salida,encabezado[5]

if __name__=="__main__":
    os.chdir(ROOT)
    subprocess.run(["g++","-O3","-std=c++20","-o","transversales","transversales.cpp"],
                   check=True,env={**os.environ,"TMPDIR":str(ROOT)})
    print(f"Semilla {SEED}. Exhaustivo a tamaño fijo, tope 10 000 000 de nodos.")
    for tipo,opciones in [("z",range(2,24)),("xor",(4,8,16))]:
        for n in opciones:
            for k in range(min(n,(2*n+1)//3+1),0,-1):
                salida,estado=ensayo(tipo,n,k)
                if estado=="testigo":
                    print(anterior)
                    print(salida)
                    break
                assert estado=="imposible"
                anterior=salida
    print("Muestreo de hasta 500 soportes, tope global 2 000 000 de nodos.")
    for n in [29,31,37,41,43,47,53,59,61]:
        print(ensayo("z",n,(2*n+4)//5,500,2_000_000)[0])
    print(ensayo("xor",32,16,500,2_000_000)[0])
    print("Verificadas todas las tablas con testigo.")
