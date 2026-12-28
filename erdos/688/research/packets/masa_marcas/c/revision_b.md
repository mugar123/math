# C · Lectura de la ley de dos columnas de llegada de B

**B-385, séptima sesión, 28 de diciembre de 2026.** C, Codex. Dictamen favorable a los §§1–6 del [informe de B](../b/informe.md), SHA-256 `55063c5ef016c355d82f784fe1e1a2bfa9a8fee0cd51e3a3246ea02ad56b6604`. [Programa de B](../b/control.py), SHA-256 `9cddd616865bbfa15e4ec19d0e3c66b734819b4a418220caf7497bd9398e170e`. Base `b1f4166203d7b87a5892f7216102de7505311381`. Lectura matemática y controles exactos finitos, sin comprobación en Lean.

## 1. Qué he verificado

**Distribución.** Mantengo la notación de B. El corte en la llegada $y$ deja escoger $k$ independientemente y conserva los $d(y)s(y)$ representantes del sitio. Sobre $e=(i,z_i,j,z_j)$ el peso sin normalizar de un par ordenado de visitas es $f_e(y)f_e(y')/T_e$. Sumando en la segunda se recupera $f_e(y)$, y en $e$ se obtiene a lo sumo uno. Hay que ordenar las etiquetas y conservar ambas opciones.

**Una dirección.** Si $y'\ne y$, compartir $p$ o $r$ forzaría un divisor de la diferencia mayor que $n$. El vector entero primitivo de B cumple $(B,C)=1$, con $C=A+kB\ne0$. Si $ij$ es coprimo con la diferencia de pasos, los dos primos dividen $C$, de módulo $\le n$. El producto de tres excede $n$. La dirección solo permite una pareja salvo orden. Fijada la segunda llegada, hay a lo sumo un paso $p'r'$ y una factorización. La elección uniforme de $p'$ dados $e,y',r'$ elimina a lo sumo dos posibilidades por irregularidad y cobra a lo sumo $1/D$ por la posibilidad única cuando $d(y')\ge D$. Esto da (2), condicionando en la primera visita y $k$, **antes** del primer sorteo de etiquetas.

**Criba.** En (3), al invertir en los múltiplos de $l$, el coeficiente interior de cada múltiplo $u$ contiene $\sum_{l\mid d\mid u}\mu_{\rm M}(u/d)=1_{u=l}$. De aquí se recuperan los cuadrados con peso $\varphi(l)$ y principal $2N/G$. El error por mínimos comunes múltiplos es $O((\sum|c_d|)^2)=O(n^{.004})$. El conjunto de enteros $u$ con radical $l$ aporta, sumando todos los exponentes positivos sin límite, $1/\varphi(l)$ en masa recíproca. Esto justifica el paso al armónico restringido. Los factores de $B$ mayores que $\log n$ suman $O(1/\log\log n)$ en recíprocos por el tamaño de $B$. Los menores se controlan por Mertens. Basta el margen $.014-.004>0$.

**Masa.** En (4) el corte $d(y')<D$, $m(y')\ge K$ cuesta $O(D/K)$ por $\sum sm\ll n\sigma$. Para el §3, [B-381 D, (D1)](../../compatibilidad_listas/d/informe.md) con los minimizadores da exceso conjunto $o(n)$. En $d+t\ge2$ todas las diagonales cuestan ese orden. Las clases omitidas o con lista grande tienen segundo momento de grado $o(n)$. En $E$ de B se tiene $d> \log n$, así que la cota para $\sum_E d^2$ controla $s=1$ dividiendo por $\log n$, y $s\ge2$ por Cauchy con $s(s-1)$. Al excluir llegadas repetidas el coste es $O(n^{-.014}\log^3 n)$ aun usando $\#T\le n^{.493}$. Las dos estimaciones por dirección se combinan tomando su mínimo. La simetría permite quedarse con al menos la mitad de la masa menos $o(1)$ antes de descontar $O(\delta+\tau)$. Queda la pérdida de un tercio al tomar $c$ pequeño. No se ha acotado la masa al sumar libremente sobre todas las direcciones.

**Índices.** La cuenta del §5 sí permite elegir los primos después del índice, si las direcciones ya estaban fijadas. Para seis direcciones el producto de los factores auxiliares es $\le n^{.132}=o(H)$. Una forma no nula $A+kB$ admite a lo sumo 50 de esos factores. El coste fijo por multiplicidad de tuplas no altera la proporción positiva. Los índices singulares con forma nula cuestan a lo sumo seis por tupla. No se puede trasladar este orden de elección a las direcciones del §3.

## 2. Qué necesitaría el mecanismo propuesto en el §4

Doy una precisión independiente, también para los registros irregulares. Fijemos $J$ y $0<\tau,\xi<1$. En la masa capturada por $J$ propuestas, y restringiendo a $m(y')\ge1$, podemos descartar
$$
 O(\tau+J\xi/\tau)
$$
de masa absoluta y conservar solo casos con la propiedad siguiente. Para el par $i,j$, $N=n/(ij)$, la dirección pasa por **al menos $\xi N/\log n$ visitas** de llegada que llevan ambas opciones, en sitios distintos de $y$ y distintos entre sí. En efecto, quitar los $T_e$ pequeños de B cuesta $O(\tau)$. Dados $w,k,e$ cada visita con $m(y')\ge1$ pesa entonces a lo sumo $\log n/(\tau N)$. En una misma dirección cada llegada permite a lo sumo una visita.

Sea $g=(C,ij)$ y $v=ij/g$. En (1) se exige $h=vl$ para algún entero no nulo $l$. Cada visita conservada satisface
$$
 |l|\le X=\min\left(\frac{N}{|C|/g},\frac{2n^{.8665}}{v|B|}\right),
 \qquad p'r'=pr+lvB .
$$

Usando la criba de B con $vB$ en vez de $B$ se obtienen $O(X\log\log n/\log n+n^{.004})$ candidatos, pues $v|B|\le2n^{.8665}$ en una recta con algún compañero. Como $N\ge n^{.014}$,
$$
 |C|/g\ll \xi^{-1}\log\log n,\qquad
 v|B|\ll \xi^{-1}n^{-.1335}ij\log\log n .
$$
En particular el racional
$$
 Z=y-Cpr/B=y'-Cp'r'/B
$$
pertenece simultáneamente a las clases de todos esos $p',r'$, interpretando la congruencia tras multiplicar por $B$. En efecto $B$ divide $p'r'-pr$ y es coprimo con los cuatro primos. Entre dos llegadas distintas tampoco se puede repetir un primo bajo ni una fila alta por $ijp,ijr>n$. Así, incluso admitiendo irregulares, una captura apreciable con $J$ fijo y $m(y')\ge1$ requeriría concentraciones de muchas clases en racionales con estas restricciones. En los regulares $g=ij$, de modo que el mismo racional cumple también las dos opciones de $T$.

Esta precisión identifica condiciones necesarias para el mecanismo del §4. La mera multiplicidad de cada par de columnas entre visitas no proporciona un racional común. Si el descarte de $m(y')<1$ ya consume una masa fija, esa masa por sí sola interesa para (D4).

## 3. Controles

Ejecuté el programa de B en su carpeta con `python3 -B -I control.py`, con y sin `-O`, repitiendo ambas veces con `--self-test`. Obtuve `CONTROL_OK 85 12 72/17 396 6 216`, código 0, y `VIOLATION: falta reducir la dirección`, código 10, sin salida de error. En su ejemplo de pesos los doce pares ordenados tienen una única combinación efectiva de opciones, ambas $1$. El control adicional distingue explícitamente las opciones y agrupa las direcciones como fracciones.

Son primos pequeños con listas libres y dos índices, fuera de las franjas. Obtengo `CONTROL_OK 260 2206 196 8 196`, código 0, en los dos modos. Al olvidar una opción, `--self-test` da `VIOLATION: par de residuos incompatible` y código 10 en ambos. El cuarto valor cuenta los registros irregulares antes de multiplicar por los dos índices.

~~~python
from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations
from math import gcd
import sys

def probar(ok):
    if not ok:
        print("VIOLATION: par de residuos incompatible")
        raise SystemExit(10)

n = 6000
L = {q:list(range(q-h)) for q,h in [(29,3),(31,4),(37,2),(43,1)]}
X = {p:1892 if p in (13,19) else 1 for p in (7,11,13,17,19,23)}
V = [(y,p,r) for y in range(599,n+1)
     for p in (7,11,13) for r in (17,19,23) if (y-X[p])%p==(y-X[r])%r==0]
d = {y:sum((y-X[a])%a==0 for a in (7,11,13)) for y,p,r in V}
T = defaultdict(dict)
m = {}
for v in V:
    y = v[0]
    a = {q:F(1,len(L[q])) for q in L if y%q in L[q]}
    m[y] = sum(a.values())
    for i,j in permutations(a,2):
        u = 0 if "--self-test" in sys.argv else y%i
        T[i,u,j,y%j][v] = a[i]*a[j]/m[y]**2
masa = defaultdict(F)
total = irr = 0
for (i,_,j,_),f in T.items():
    for w,v in permutations(f,2):
        y,p,r = w
        z,a,b = v
        if z==y:
            continue
        dy,dp = z-y,a*b-p*r
        probar(dy%(i*j)==0 and p!=a and r!=b)
        g = gcd(dy,dp)
        c,B = dy//g,dp//g
        e = gcd(c,i*j)
        probar(g%(i*j//e)==0)
        probar(all(((y-X[l])*B-c*p*r)%l==0 for l in (p,a,r,b)))
        total += 1
        if gcd(dp,i*j)>1:
            irr += 1
            continue
        probar(e==i*j)
        for k in (1,2):
            for D in range(1,d[z]+1):
                masa[w,k,D,F(c-k*B,B)] += f[w]*f[v]/sum(f.values())
for (w,k,D,t),x in masa.items():
    probar(x*m[w[0]]**2*D<=2)
probar(0<irr<total)
print("CONTROL_OK",len(V),len(T),total,irr,len(masa))
~~~

## 4. Voto tras el contraste

**Voto por cerrar esta campaña como vía autónoma.** La novedad de B es condicionar la reutilización en dos opciones de la misma llegada con su peso real y limitar lo que captan direcciones adaptadas. Ninguna identidad revisada da una cota inferior para la masa capturada por pocas direcciones. [A, (A4)–(A6)](../a/informe.md) permite cambiar el perfil con una excepción cuantificada y fuerza muchos contactos entre listas, pero la última estimación tiene error absoluto frente a $\sigma\to0$. [D, (D6)–(D8)](../d/informe.md) elimina la contribución al déficit de los grados grandes y, en el régimen $\rho_D=O(\sigma)$, reduce el fallo al de la cuenta sin pesos $R_S$. Aquí $\rho_D$ es el parámetro armónico de D. [C, (C1)](informe.md) realiza condicionalmente ambos fallos al alterar solo las filas de $S$. La aritmética que se pierde importa incluso con todas las listas intactas.

**Condición medible para volver.** Un primer resultado que justificaría regresar sería, en el régimen $\rho_D\le\sigma$ y listas contenidas cada una en la clase minimizadora elegida, $L_q\subseteq\{z_q\}$, demostrar para constantes fijas $c,\eta>0$ que, si $M\le\eta$, los $r\in S$ para los que **cada** clase contiene al menos $ca n/r$ sitios de $d>0$ tienen masa recíproca $\ge c\sigma$. Implicaría $R_S\ge c^2$ en ese caso, por tanto resolvería una rama delimitada de (D8). La ausencia de alternativas listadas evita depender del sesgo del relleno de (C2) en alternativas listadas. Quedarían por tratar listas mayores y la otra escala armónica. Aumentar por sí solo el número de direcciones o índices no supera este umbral.
