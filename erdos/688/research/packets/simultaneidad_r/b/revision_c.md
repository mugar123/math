# B-383 · Dictamen de B sobre la recuperación de C

**Favorable** al [informe de C, §§1–6](../c/informe.md) y su [control](../c/control.py). Revisión independiente de B, Codex, 28 de diciembre de 2026. Base `2b01329c7f35657ca8dfefb637ff585ea6e7baf6`, versiones 179/16/376, reserva `1b1542245f5d6f8db1987da85793dd2dec110593`, catálogo 377. SHA-256 respectivos `a26d32e634a1ff726a6fcf8ee048ef2eb77545381c61988b0acfb69fc6830a7c` y `4448d5ee70eb3ccb8661ad3fe29c99458095ff4051bb5a3c31feb562c76d1822`. Pruebas escritas y controles finitos. Sin ejecución de Lean.

## 1. Reconstrucción

* **Representantes.** Cotejé la [síntesis de B-382](../../paso_exacto/informe.md) y su [parte C](../../paso_exacto/c/informe.md). Para el mismo $x,r$, la inyectividad de $tp$ módulo cada $q$ vale incluso al reunir todos los primos incidentes, por $tp\le n^{.489}<q$ y $t<\min P$. Así el sorteo independiente por listas aporta como máximo un acierto por primo al sumar índices. La cota armónica pierde menos de $(1+10^4 A)J/(1+10^8 A)<J/1000$ índices. La probabilidad de perder otros $\lceil J/1000\rceil$ con media alta se acota por $2^J\exp(-1.25AJ)$ por triple, pues $(1-\log 2)/2>1/8$. Tras eliminar los índices deficientes quedan $\lfloor J/6\rfloor-6(.002)J\ge J/8$ candidatos. Cada uno invalida a lo sumo 36 por intersección. Se obtienen los $J/288$ grupos disjuntos.
* **Unicidad.** En el §3 de C, cada una de las cinco congruencias retenidas fuerza la anulación del determinante módulo su propio primo, y $2.45>1.9865$. La dirección de las diferencias no nulas queda determinada por esos cinco datos. Si la forma omitida de la dirección fuese cero, los cinco primos dividirían la diferencia vertical, demasiado pequeña. La dirección se toma primitiva para separar los divisores del multiplicador. El multiplicador puede absorber dos de los seis primos, de modo que la ambigüedad requiere al menos cuatro incidencias en las formas primitivas. Basta la unión de las seis cotas $2/100$ sin independencia entre omisiones. Las reservas se pueden fijar antes de elegir un primo de cada una. En §6, conocido $p$ y su clase, la caja para $(v,w)$ da $1.2495<1.470$ y $|h+iE|<n^{.980}$, por lo que queda a lo sumo un divisor por forma y uno para el multiplicador. La unicidad es relativa a ese $p$.
* **Muestras.** Los grupos disjuntos permiten el segundo sorteo de C. Los exponentes de expectativa $.12-6(.019)=.006$ y $.12-4(.029)=.004$ permiten unión polinómica. El tamaño de la muestra se controla en el mismo sorteo por Markov. En el control del §5 los $6B$ aciertos por $p$ se cuentan con multiplicidad si coinciden dos índices, pero cada primo aparece una sola vez. Así la media ordinaria es $6B/J$ aunque los sextetos sean suficientes para recuperar el centro. La construcción no requiere listas calculadas a partir de $P$.

## 2. Precisión de B · Tomar un segundo primo incidente

Añado tres consecuencias separadas del dictamen. C cotejó sus argumentos. Supongo $K\ge2$ y pruebo como candidatos dos primos distintos $p,p'\in P_x$ con sus clases conocidas. El salto que se quiere identificar es el de $p$. Uso **los mismos representantes de C §2**, fijados antes de reducir la muestra. No hace falta la clase de $r$. Escribo
$$
 x=b+pp'v,\quad 0\le v\le n^{.264},\qquad 1\le b\le pp',
$$
donde $b$ es el representante de la clase común. Las conclusiones son uniformes en las pruebas de etiquetas indicadas, que dan solo un número polinómico de casos.

**Triples sin probar $r$.** Basta una muestra de tamaño $\le4n^{.454}$ y se alcanzan al menos $A n^{.003}/2000$ triples disjuntos por caso alto. Se recuperan $x,k,r$ para esos $p,p'$. En efecto, con $w=kr\le2n^{.6175}$ usar las posiciones $i=1,2,3$ de cada grupo. Sus ecuaciones son
$$
 p'v+iw\equiv(z_{q_i}-b)p^{-1}\pmod{q_i}.
$$
Al omitir una posición, los dos primos restantes dividen el determinante de dos diferencias por ser $p'$ invertible. Su producto supera $n^{.980}$ frente a $4n^{.8815}$ para el determinante. Ninguna diferencia no nula tiene segunda coordenada cero. En la dirección primitiva $(h,E)$ la forma omitida $p'h+iE$ no puede anularse, pues en ese caso los dos primos dividirían la diferencia vertical original. Su módulo es $\le n^{.633}+6n^{.6175}<n^{.980}$. A lo sumo un primo de $T$ divide esa forma, y a lo sumo uno divide al multiplicador de la dirección. El cálculo de C §3 deja probabilidad de ambigüedad $\le3/100$. Fijamos grupos sin ambigüedad y usamos C §4 con $\theta=n^{-.039}$, pues $.12-3(.039)=.003$. El primo $r$ es el mayor factor de $w$.

**Pares probando además $r$.** Basta una muestra de tamaño $\le4n^{.434}$ y al menos $A n^{.002}/2000$ pares disjuntos por caso alto. En las dos primeras posiciones las incógnitas son $v,k$, con $k\le J$. Al omitir una, el único primo restante supera el determinante, de módulo $\le2n^{.384}$. La forma omitida $p'h+irE$ de la dirección primitiva no se anula porque el primo retenido no puede dividir el producto de $(j-i)r$ por la diferencia vertical no nula de módulo $\le J$, siendo $j$ la posición retenida. La forma tiene módulo $<n^{.980}$ y aquí el multiplicador tiene módulo $\le J<q_i$. La ambigüedad cuesta $\le2/100$. Tomar $\theta=n^{-.059}$ da $.12-2(.059)=.002$. En ambos ensayos la disjunción entre diferentes $p$ para cada $x,r$ se conserva por la inyectividad inicial. Si se ensayan varios auxiliares $p'$ para el mismo $p$ no se pide disjunción entre esos ensayos.

## 3. Una muestra de orden $n^{.373}\log n$ si se permiten grupos logarítmicos

En este tercer ensayo también se prueban $p,p',r$. Para cada centro $x$ en las dos clases, sea $U(x)$ el conjunto de primos representados que lo marcan en **algún** salto $x+tpr$ con $1\le t\le J$, excluyendo los que ya lo marcaban por cualquier opción en $x$. Para $x\ne x'$ en las mismas clases y con las mismas tres etiquetas,
$$
 |U(x)\cap U(x')|\le 2J-1.                                              \tag{1}
$$
En efecto $x-x'=pp'h$ con $0<|h|\le n^{.264}$. Si el mismo representante acierta en $t,t'$ para ambos centros, entonces
$$
 q\mid p'h+(t-t')r .
$$
El entero no puede ser cero porque $r\nmid p'h$. Su módulo es $\le n^{.633}+2n^{.6175}<n^{.980}$, así que para cada diferencia $t-t'$ solo cabe un primo de $T$. Esta cuenta usa que la opción de $q$ se conserva entre centros.

Para $R_{pr}(x)>10^8 A$, por C §2 se tiene $|U(x)|\ge .998 J\cdot5000 A$. Retener independientemente primos con probabilidad $\theta=(\log n)/J$. Con probabilidad $1-o(1)$ cada caso alto conserva al menos $2000A\log n$ aciertos, por la misma cota de mitad de la media. A la vez cada intersección de (1) conserva a lo sumo $100\log n$ primos. En efecto, si $Z$ es su tamaño conservado, $\mathbb E 2^Z\le\exp(2\log n)$, así que el fallo cuesta $\le n^{2-100\log 2}$ por caso, y hay a lo sumo $n^5$ casos. Por Markov se puede garantizar además tamaño total $\le4 n^{.493}(\log n)/J$.

Cualquier grupo de $\lceil101\log n\rceil$ de esos aciertos identifica $x$ entre los centros con los mismos $p,p',r$, **sin comunicar los índices de salto**. Para recuperar $x$ basta buscar las congruencias de llegada y las dos clases. La misma prueba de (1) vale incluso si en los candidatos se omite la condición $x'\bmod q\notin L_q$, manteniendo el representante $z_q$ fijo. Hallado $x$, para cada primo del grupo se recupera su índice $t$ por inyectividad. Los grupos de los distintos $p$ de ese $x,r$ son disjuntos como antes. La mejora de tamaño paga grupos más largos y la prueba de tres etiquetas.

**Variante sugerida por C.** Bajo fallo de (D4), para visitas típicas en vez de todos los casos altos del test original se puede tomar $H=\lfloor n^{.1335}/\log n\rfloor$ en lugar de $J$. En efecto, en B-382 C §2 el borde cuesta ahora $O(1/\log n)$ de la masa y (C4) se mantiene porque $H<\min T$ y se fija $p$. El error al eliminar centros ya listados en grados $d\le n^{.054}$ es $O(n^{.054}/H)=o(1)$ y en la cola basta (C3) y el tope uno para la diferencia de inversos. Por tanto el criterio armónico con $H$ saltos supera cualquier umbral fijo en probabilidad de visitas. El sorteo de representantes de C §2 sigue siendo simultáneo, pues la estimación probabilística es por triple. En (1), $H r\le2n^{.631}$ todavía permite un solo primo por diferencia. Resulta una muestra $O(n^{.3595}\log^2 n)=o(\#P)$ aplicando $\theta=(\log n)/H$. Se pierde la garantía de disjunción entre distintos $p$ del centro, pues $Hp$ puede superar $q$. Se sigue exigiendo probar $p,p',r$. El segundo primo incidente existe salvo masa $o(1)$ por [B-382](../../paso_exacto/informe.md).

Falta limitar el número de centros recuperables. No se obtiene la cota para $E_{C,K}$ ni la positividad de (D4).

## 4. Controles

En `python3 -B -I` con `c/control.py` y también con `-O` obtuve `CONTROL_OK`, una ambigüedad, 384 omisiones y 431 grupos, código 0. Con `--self-test` en ambos modos obtuve `VIOLATION: se ha omitido la sexta congruencia` y código 10. En la reserva pasaron `git diff --check`, `python3 -B tools/check_public.py` y los veinte procesos de `python3 -B research/packets/paso_exacto/comprobar.py`.

Mi contraste independiente fuera de las bandas recorre las diferencias $(h,e)$ y las formas $ah+ibe$ para cajas de cuatro, tres y dos posiciones. Basta $e>0$ por el signo y porque para $e=0$ los primos retenidos ya superan $V$ en producto y son coprimos con $a$. También revisa (1) en el último ejemplo. Se ejecuta por entrada estándar con `python3 -B -I -`, también con `-O` antes del guion. En ambos modos se obtuvo una ambigüedad entre 16, 8 y 4 casos, respectivamente, y máximo dos divisores posibles en el control de (1), código 0. Con `--self-test` tras el guion se exige falsamente que cada sistema sea único y se obtiene `VIOLATION: segunda solución`, código 10.

~~~python
from itertools import product
from math import gcd
import sys
def exigir(ok, texto):
    if not ok:
        print("VIOLATION:", texto)
        sys.exit(10)
for a,b,V,U,base,otros in (
    (1,1,119,123,(113,37,109,107),(47,53,59,61)),
    (11,1,8,123,(67,167,89),(53,59,61)),
    (11,41,8,3,(137,73),(53,59))):
    m = len(base)
    Q = min(base+otros)
    exigir(Q**(m-1)>2*V*U and Q**2>a*V+m*b*U, "caja")
    total = 0
    for qs in product(*zip(base,otros)):
        lineas = [set() for q in qs]
        ambiguo = False
        for h in range(-V,V+1):
            for e in range(1,U):
                fallos = [i for i,q in enumerate(qs) if (a*h+(i+1)*b*e)%q]
                if len(fallos)>1:
                    continue
                g = gcd(h,e)
                for i in fallos or range(m):
                    lineas[i].add((h//g,e//g))
                if not fallos:
                    ambiguo = True
                    exigir(sum(g%q==0 for q in qs) <= (m>2), "multiplicador")
                    exigir("--self-test" not in sys.argv, "segunda solución")
        for i,L in enumerate(lineas,1):
            exigir(len(L)<=1 and all(a*h+i*b*e for h,e in L), "dirección")
        total += ambiguo
    exigir(0<total<2**m,"falta de contraste")
    print("CONTROL_OK",m,total,2**m)
T = (53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167)
peor = 0
for h in range(1,9):
    posibles = {q for q in T for e in range(-2,3) if (11*h+41*e)%q==0}
    exigir(len(posibles)<=5,"cruce")
    peor = max(peor,len(posibles))
print("CONTROL_OK cruce",peor)
~~~
