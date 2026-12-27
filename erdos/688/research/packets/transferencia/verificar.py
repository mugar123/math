"""Contrastes finitos de C-09. Python estándar, sin estimaciones flotantes."""
from collections import Counter,defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product,combinations
from math import gcd
from pathlib import Path
import hashlib,json,sys

def require(test,caso,**datos):
    if not test:
        print("VIOLATION:",json.dumps(dict(caso=caso,**datos),default=str,sort_keys=True))
        raise SystemExit(10)

N=120
K=Q("1.130516")
kappa=Q("1.13045")
c=kappa/K
epsilon=Q(1,10**13)
delta=Q(1,10**14)
J=10**30
anclas={"A3":-1,"A4":-2,"B5":-2,"B6":-3}
bordes={"P":(120,240),"I":(40,120),"A":(40,120),"B":(40,60)}

def par(tag):
    return tag=="B" or (type(tag)==tuple and tag[0]!=1)

@lru_cache(None)
def residuos(tag):
    if tag in bordes:
        return {r for r in range(30) if gcd(r,30)==1}
    d,a,b=tag
    return {r for r in range(30)
            if (r%2==0)==(d==0) and (r%3==0)==a and (r%5==0)==b}

def preparar(row):
    clave,*args,w=row
    if clave=="F":
        a,b,e,o=args
        e,o=(tuple(z) if type(z)==list else z for z in (e,o))
        require(par(e) and not par(o),"paridad_F")
        extremos=[((a+i)*(2 if e=="B" else 1),2*(b+i)) for i in (0,1)]
        return [(2,1,"P"),(1,0,e),(0,1,o)],extremos
    p,h,i,j,marcas=args
    marcas=[tuple(t) if type(t)==list else t for t in marcas]
    require(len(marcas)==int(clave[1]),"longitud")
    require((30<=p<p+i<=60) if clave[0]=="A" else (20<=p<p+i<=30),"intervalo_activo")
    require(0<=h<=p and 0<=h+j<=p+i,"fase")
    t0=anclas[clave]
    h0=int(not par(marcas[-t0]))
    extremos=[(2*q,r+h0*q) for q,r in ((p,h),(p+i,h+j))]
    formas=[(1,0,"I")]
    for t,tag in enumerate(marcas,t0):
        s=1 if t>=0 else -1
        d=1+int(par(tag))
        require((t-h0)%2==int(d==1),"paridad_cadena")
        A,B=s*(t-h0)//d,s*2//d
        for (x,y),(q,r) in zip(extremos,((p,h),(p+i,h+j))):
            require(d*(A*x+B*y)==2*abs(r+t*q),"semidistancia")
        formas.append((A,B,tag))
    return formas,extremos

@lru_cache(None)
def validar_fases(formas):
    vec=[(a,b) for a,b,t in formas]
    require({(1,0),(0,1)}<=set(vec) and all(gcd(a,b)==1 for a,b in vec),"coordenadas")
    for (a,b),(d,e) in combinations(vec,2):
        det=abs(a*e-b*d)
        require(det>0 and 30**3%det==0,"determinante",det=det)
    rs=[residuos(tag) for a,b,tag in formas]
    legales=[]
    for x,y in product(range(30),repeat=2):
        if all((a*x+b*y)%30 in R for (a,b),R in zip(vec,rs)):
            legales.append(tuple((a*x+b*y)%30 for a,b in vec))
    require(len(legales)>0,"sin_fases")
    for i,R in enumerate(rs):
        cnt=Counter(z[i] for z in legales)
        require(set(cnt)==R and len(set(cnt.values()))==1,"marginal",i=i)
    return len(legales)

def certificado(filas):
    probabilidades=Counter()
    ocupacion=defaultdict(Q)
    carga=Q()
    reserva=Q()
    ganancia=Q()
    perdida=Q()
    sistemas=set()
    cifras=Counter()
    limites=Counter()
    for row in filas:
        clave,w=row[0],row[-1]
        require(type(w)==int and w>0,"peso")
        m=Q(w,10**10)
        if clave=="a":
            i=row[1]
            require(20<=i<60,"celda_retiro")
            probabilidades[i]+=m
            reserva+=m/N
            carga+=m*(2 if i>=30 else 4)/N
            continue
        if clave!="F":
            reserva-=m/N
        forms,[(x,y),(z,w)]=preparar(row)
        fases=validar_fases(tuple(forms))
        cifras["segmentos"]+=1
        cifras["pares_legales"]+=fases
        sistemas.add(tuple((a,b,t in bordes) for a,b,t in forms))
        A=max(abs(a)+abs(b) for a,b,t in forms)
        D=max(abs(x-z),abs(y-w))
        limites["A"]=max(limites["A"],A)
        limites["D"]=max(limites["D"],D)
        require(A*delta<epsilon and D<2*J*delta,"radio")
        for a,b,t in forms:
            l,r=sorted((a*x+b*y,a*z+b*w))
            u,v=bordes.get(t,(0,60 if par(t) else 120))
            require(u<=l<r<=v,"bordes",t=t)
            R=residuos(t)
            signos=[0] if t in ("I","P") else [-1,1]
            valor=m/((r-l)*len(R)*len(signos))
            for idx in product([t],range(l,r),signos,R):
                ocupacion[idx]+=valor
        g=(1 if clave=="F" else len(forms)-1)*m/N
        ganancia+=g
        perdida+=g*(1-(1-2*epsilon*len(forms))*(1-D/(2*J*delta))**2)
    require(max(probabilidades.values())<=1,"probabilidad")
    for (t,i,s,r),valor in ocupacion.items():
        capacidad=Q(1,16) if t=="P" else probabilidades[i//2]/16 if t in bordes else K/60
        require(valor<=capacidad,"exceso",tipo=t,celda=i,signo=s,residuo=r)
        cifras["saturadas"]+=int(valor==capacidad)
    cifras["cargas"]=len(ocupacion)
    margen=Q(1,2)-c*(K+carga-ganancia)
    require(c*perdida<Q(1,50000)<margen,"saldo",margen=margen,perdida=c*perdida)
    print("registros",len(filas),"sistemas",len(sistemas),dict(cifras),dict(limites))
    print("G",ganancia,float(ganancia),"margen",margen,float(margen))
    print("perdida_max",c*perdida,float(c*perdida),"saldo_min",margen-c*perdida,float(margen-c*perdida))
    require(reserva>=0,"reserva")
    constantes={"G":str(ganancia),"perdida":str(perdida),"reserva":str(reserva),"margen":str(margen),
                "A":str(limites["A"]),"D":str(limites["D"])}
    for etiqueta,extra,meta in [("base",0,Q("1.1305137")),("total",reserva,Q("1.130513712"))]:
        coste=(K+carga-ganancia-extra)/K
        ideal=Q(1,2)/coste
        require(0<meta<ideal<K,"umbral",caso_plan=etiqueta)
        saldo=Q(1,2)-meta*(coste+perdida/K)
        require(saldo>0,"saldo_mejorado",caso_plan=etiqueta)
        print(etiqueta,"coste",coste,"umbral",ideal,float(ideal),"meta",meta,float(meta),"saldo_min",saldo,float(saldo))
        constantes.update({etiqueta+"_coste":str(coste),etiqueta+"_ideal":str(ideal),
                           etiqueta+"_meta":str(meta),etiqueta+"_saldo":str(saldo)})
    return sorted(sistemas),constantes

def medias(sistemas,mutacion):
    casos=0
    for p in (7,11,13,17,31):
        for forms in sistemas:
            m=len(forms)
            k=sum(pr for a,b,pr in forms)
            s=m-k
            U=p-s
            V=p-m+1
            require(0<V<=U,"factor_local")
            # Una raíz lisa añade V/U, el factor constante es U/V.
            # Se multiplica la suma por V U^s (p-1).
            escala=V*U**s*(p-1)
            cuentas=[[0]*p for _ in forms]
            for x,y in product(range(p),repeat=2):
                vals=[(a*x+b*y)%p for a,b,_ in forms]
                if any(v==0 and pr for v,(_,_,pr) in zip(vals,forms)):
                    continue
                ceros=vals.count(0)
                for i,(v,(_,_,pr)) in enumerate(zip(vals,forms)):
                    h=ceros-int(mutacion and v==0 and not pr)
                    cuentas[i][v]+=U*V**h*U**(s-h)*(p-1 if pr else p)
            for i,(_,_,pr) in enumerate(forms):
                for v in range(int(pr),p):
                    require(cuentas[i][v]==p*escala,"media_condicionada",p=p,m=m,k=k,i=i,v=v,
                            media=Q(cuentas[i][v],p*escala))
                    casos+=1
    print("medias condicionadas",casos)

def sondas_modelo():
    """Medias periódicas, con conductores que incluyen potencias de dos."""
    from math import lcm
    def chi(q,z):
        if q==1:
            return 1
        if gcd(q,z)!=1:
            return 0
        if q in (3,4):
            return 1 if z%q==1 else -1
        if q in (5,8):
            return 1 if z%q in (1,q-1) else -1
        if q in (12,24):
            return chi(3,z)*chi(q//3,z)
        if q in (20,40):
            return chi(5,z)*chi(q//5,z)
        raise ValueError(q)
    casos=0
    for q,r in product((1,3,4,5,8,12,20,24,40),[i for i in range(1,361) if 360%i==0]):
        periodo=lcm(30,q,r)
        phi=sum(gcd(r,z)==1 for z in range(r))
        cuenta=Counter()
        for z in range(periodo):
            if gcd(30,z)==1:
                cuenta[z%r]+=chi(q,z)
        for a in range(r):
            esperado=Q(chi(q,a),phi) if r%q==0 and gcd(a,r)==1 else Q()
            promedio=Q(30*cuenta[a],8*periodo)
            require(promedio==esperado,"media_caracter",q=q,r=r,a=a)
            casos+=1
    print("medias de caracteres",casos)
    # Tipo II de lisosU3. Comparación exacta con el primer prefijo decreciente.
    recuento=0
    for n,y in ((100,5),(1000,7),(10000,11),(100000,13)):
        P=[p for p in (2,3,5,7,11,13) if p<=y]
        lisos={1:()}
        for p in P:
            for a,l in list(lisos.items()):
                b=a
                while b*p<=n:
                    b*=p
                    l=(p,)+l
                    lisos[b]=l
        partes={}
        for m,l in lisos.items():
            if m**5>=n**2:
                p=1
                for d in l:
                    p*=d
                    if p**5>=n**2:
                        partes[m]=p
                        break
        hallados=Counter()
        for a,l in lisos.items():
            if a**5<n**2 or (a//l[-1])**5>=n**2:
                continue
            for b,h in lisos.items():
                if a*b<=n and (not h or h[0]<=l[-1]):
                    require(partes.get(a*b)==a,"prefijo",a=a,b=b,n=n)
                    hallados[a*b]+=1
        require(set(hallados)==set(partes) and all(v==1 for v in hallados.values()),"unicidad",n=n)
        recuento+=len(partes)
    print("prefijos",recuento)

def regularizar():
    from itertools import combinations
    for r in range(3,8):
        for P in (11,13):
            for h in range(P):
                grado=Counter()
                cod=Counter()
                for s,u in product(range(P),range(h)):
                    e=[(j,(s+j*u)%P) for j in range(r)]
                    grado.update(e)
                    cod.update(combinations(e,2))
                require(all(grado[j,s]==h for j,s in product(range(r),range(P))),"grado")
                require(max(cod.values(),default=0)<=1,"codegrado")
    print("regularización en copias para r de 3 a 7 y P=11,13")

def main():
    datos=Path(__file__).with_name("dobles120.json").read_bytes()
    require(hashlib.sha256(datos).hexdigest()=="f8e45742309ae5d58aeb57646749f76a4225a3d5a90326e554f60f3d3d89b77c","datos")
    sondas_modelo()
    regularizar()
    sistemas,constantes=certificado(json.loads(datos))
    medias(sistemas,"--self-test" in sys.argv)
    if "--emitir" in sys.argv:
        Path(__file__).with_name("constants.json").write_text(json.dumps({
            "script":"verificar.py","script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "constants":constantes},indent=2)+"\n")
    print("CONTROL_OK")

if __name__=="__main__":
    main()
