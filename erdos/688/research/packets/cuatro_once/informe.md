# B-160 · Once primos, cuatro a cada lado y todos los cruces permitidos

**Propuesta de prueba escrita de cuatro_once.** Para todo $n$ suficientemente grande y toda elección de **una clase por primo** $n^{9/25}<p\le n$ que deje a lo sumo $n/50000$ huecos en los enteros $[1,n]$, hay un corte común

$$
 b\in\{0{,}4301,\ 0{,}445,\ 0{,}4599\}
$$

con **más de $n/7500$ conjuntos distintos de once primos**. En cada conjunto todos aciertan en una misma posición, hay al menos cuatro primos $\le n^b$ y al menos cuatro $>n^b$, y **cada producto entre ambos lados es $\le n$**. Un mismo $b$ sirve para todos los conjuntos de esta conclusión. Su elección puede depender de $n$ y de las clases.

La prueba da además las siguientes variantes. Escribimos $c=9/25$, $\alpha=4301/10000$, $\beta=4599/10000$ y $b_j=\alpha+j(\beta-\alpha)/N$ para $0\le j\le N$. En cada fila se obtiene algún $b_j$ con más de $n/D$ conjuntos cuyos productos cruzados son $\le n^z$. Las posiciones en que se encuentran son $\gg n^{1-z/2}$. La columna de margen se usa en (5).

| $N$ | $z$ | $D$ | $1-z/2$ | Margen inferior por $n$ |
|---:|---:|---:|---:|---:|
| 2 | 1 | 7500 | 0,5 | $1876/10^6$ |
| 3 | 1 | 5400 | 0,5 | $3373/10^6$ |
| 5 | $999/1000$ | 12000 | 0,5005 | $2321/10^6$ |
| 12 | $499/500$ | 50000 | 0,501 | $1117/10^6$ |
| 24 | $399/400$ | 300000 | 0,50125 | $364/10^6$ |

El §5 demuestra una barrera cuando se fija **de antemano un único corte** y se usan solo los momentos agregados allí indicados. Queda abierta la versión aritmética con ese orden de cuantificadores. Tampoco se obtiene masa lineal de posiciones ni se excluyen las coberturas del #688.

## 1. Qué falla con un recuento de impactos

La [segunda ronda](../../../concentracion/ronda2/union/global/sextetos.md) obtiene once primos con tres a cada lado en el corte $0{,}42$ mediante los rangos máximos de una arista. [Eleven](../../../Eleven.lean) controla un peso sobre posiciones de once incidencias. Para pasar a cuatro y conservar todos los productos cruzados es decisivo el diagrama de aristas entre los primos incidentes.

En una posición $x$, ordenar los primos de cada lado por tamaño creciente. El par de rangos $(i,j)$ es arista si su producto es $\le n^z$. Toda la submatriz de rangos menores o iguales es entonces de aristas. Llamaremos **esquina** a una arista con

$$
 i\ge4,\qquad j\ge4,\qquad i+j\ge11. \tag{1}
$$

Esta condición es equivalente a poder tomar once primos del tipo requerido con esos máximos. Se toman $r=\max(4,11-j)$ bajos consecutivos terminando en $i$, y $11-r$ altos consecutivos terminando en $j$. En efecto $4\le r\le\min(i,7)$ y $4\le 11-r\le j$.

El primer ensayo fue pesar el número de aristas $X$ y los pares formados con los $a$ bajos y los $t$ altos hasta la raíz. El rectángulo de seis por seis con alturas de columnas $(6,6,6,6,5,4)$ tiene 33 aristas, doce incidencias y un cuatro por cuatro completo. Carece de (1). Con $t=4$ da
$90X+16at-a(a-1)-10t(t-1)=3204>270\cdot11$.
La desigualdad ensayada con pérdida 11 falla. Este perfil reaparece en la barrera. El objetivo del nuevo certificado es cargar cada arista a un corte determinado por el primo menor y salvar una cantidad lineal de esquinas, incluso descontando los huecos.

## 2. Una desigualdad local para varias franjas

Usaremos exponentes $u_p=\log p/\log n$. Dividimos $(c,1-c]$ en
$A=(c,\alpha]$, $M_j=(b_{j-1},b_j]$ para $1\le j\le N$ y $H=(\beta,1-c]$.
Sea $M$ la unión de las $M_j$. En cada posición $x$, sean $a,m_j,m,d$ los números de primos incidentes de $A,M_j,M,H$, respectivamente. Escribimos $w_x=(D_x-1)_+$, donde $D_x$ cuenta **todos** los primos permitidos que aciertan, incluidos los de exponente $>1-c$.

Para cada pareja incidente de producto $\le n^z$ entre franjas distintas de la partición, asignamos el corte que termina la franja del primo menor. En ese corte el rango $i$ del menor es su rango entre todos los incidentes desde $c$ hasta el corte. El rango $j$ del mayor cuenta a partir del corte y hasta $1-c$. Los pesos son los siguientes.

| Franjas de la pareja | Peso | Corte |
|---|---:|---|
| $A,H$ | 6 | $b_0$ |
| $A,M_k$ | 4 | $b_0$ |
| $M_j,H$ | 4 | $b_j$ |
| $M_j,M_k$ con $j<k$ | 2 | $b_j$ |

Sean $X_{AH},X_{MH}$ las cantidades de aristas indicadas en $x$. Como $2\beta<z$, todos los pares dentro de $A\cup M$ cumplen el límite de producto. La suma de los pesos, menos $\sum_j m_j(m_j-1)$, es

$$
 S_x=6X_{AH}+4X_{MH}+4am+m(m-1)-2\sum_j m_j(m_j-1).
$$

En efecto $2\sum_{j<k}m_jm_k=m(m-1)-\sum_jm_j(m_j-1)$. Si $Z_j(x)$ cuenta las esquinas de las aristas asignadas al corte $b_j$, afirmamos que

$$
 S_x\le 18w_x+6 Z_0(x)+4\sum_{j=1}^N Z_j(x). \tag{2}
$$

**Reducción a tamaños unitarios en el medio.** Quitamos las esquinas y para acotar las aristas restantes contamos todas las casillas que incumplen los rangos (1), aunque el producto exceda el límite. A rango inferior $i$ le corresponden los rangos superiores $1\le j\le f_i$, donde $f_i=\infty$ si $i\le3$ y $f_i=\max(3,10-i)$ en otro caso.

Para un primo de $M$ con $s$ primos intermedios en franjas posteriores, su contribución hacia arriba es a lo sumo

$$
 g_i(s)=2\min(s,f_i)+4\min(d,(f_i-s)_+).
$$

Al separar cada primo intermedio en una franja propia, $s$ aumenta en el número de compañeros posteriores en su franja original. El rango $i$ permanece. En cada aumento unitario $g_i$ disminuye a lo sumo en 2. Si $s<f_i$, el primer término gana 2 y el segundo pierde a lo sumo 4. Si $s\ge f_i$ nada cambia. La disminución total queda cubierta por $2\sum_j\binom{m_j}{2}$, precisamente la cantidad que se restó. Las filas de $A$ no cambian. Basta por tanto demostrar

$$
 \begin{split}
 L(a,m,d)&=\sum_{i=1}^{a}\bigl(4\min(m,f_i)+6\min(d,(f_i-m)_+)\bigr)\\
 &\quad+\sum_{\ell=1}^{m} g_{a+\ell}(m-\ell)
 \ \le\ 18(a+m+d-1)_+. \tag{3}
 \end{split}
$$

**Reducción a 539 casos.** Para aumentar $a$ en uno desde $a\ge6$, se inserta el último primo de $A$. Su rango es al menos 7 y aporta a lo sumo $3\cdot6$. Los rangos inferiores de $M$ aumentan, lo que solo puede disminuir sus contribuciones. Para aumentar $d$ desde $d\ge6$, el nuevo alto tiene rango superior al menos 7 para todos los cortes. Solo pueden contribuir los tres primeros rangos inferiores, con peso máximo 6 cada uno.

Para aumentar $m$ desde $m\ge10$, las filas de rangos $i\le3$ ganan a lo sumo 4 cada una. En los rangos $4\le i\le6$ ya hay al menos $10-i=f_i$ intermedios posteriores si la fila es intermedia, y al menos $m$ si es de $A$. Nada cambia allí ni en las filas de $A$ con $i\ge7$. Las filas intermedias de rango $i\ge7$ tienen todas $f_i=3$. En su suma $s$ recorre desde 0 hasta $m-\max(1,7-a)$. Al aumentar $m$ se añade un único valor $s\ge3$ que aporta 6. El incremento total es a lo sumo $3\cdot4+6=18$.

Queda verificar $0\le a,d\le6$ y $0\le m\le10$. [verificar.py](verificar.py) enumera las casillas directamente por (1) y sus pesos. También contrasta 2401 refinamientos con dos franjas intermedias. Hay igualdad en $(6,0,6)$. Esto prueba (3) y, al devolver las esquinas con sus pesos máximos y usar $a+m+d\le D_x$, prueba (2).

## 3. Suma uniforme y constantes

Incluimos el argumento de los términos asintóticos. La función $\theta(y)=\sum_{p\le y}\log p$ es $O(y)$ por la divisibilidad de $\binom{2k}{k}$ por los primos de $(k,2k]$ y la suma sobre potencias de dos. Separando en $\sqrt y$ se sigue $\pi(y)\ll y/\log y$. En la factorización de $k!$, las potencias de exponente al menos dos aportan $O(k)$ al logaritmo, pues $\sum_p\log p/(p(p-1))<\infty$. El error al cambiar $\lfloor k/p\rfloor$ por $k/p$ es $O(\theta(k))$. Comparando $\log(k!)$ con la integral de $\log t$ se obtiene $\sum_{p\le y}(\log p)/p=\log y+O(1)$. Por sumación parcial contra $1/\log y$,

$$
 \sum_{n^u<p\le n^v}\frac1p=\log(v/u)+O(1/\log n)
 \qquad(0<u<v\le1\text{ fijos}).
$$

Cada clase acierta $n/p+O(1)$ veces. Con $h$ huecos,
$\sum_x w_x=\sum_x D_x-n+h=n(\log(1/c)-1+o(1))+h$.
Para dos primos distintos el resto chino da $n/(pq)+O(1)$ posiciones comunes. Entre los pares $pq\le n^z$ el error total es $O(n^z/\log n)$, sumando $\pi(n^z/p)\ll n^z/(p\log n)$ para los $p$ que admiten algún $q>n^c$. En segundos momentos factoriales dentro de una franja se cuentan los dos órdenes y se omite una diagonal de masa normalizada $\le\sum_{p>n^c}p^{-2}=o(1)$.

Para $c\le u<v\le\beta$, la cuenta por $n$ de cruces de $(u,v]$ con $H$ de producto $\le n^z$ tiende a

$$
 I_z(u,v;\beta)=\int_u^v \log((z-t)/\beta)\,\frac{dt}{t}. \tag{4}
$$

En una partición fija del intervalo de los bajos, usamos para el extremo superior de los altos $z-t$ primero el extremo derecho de cada parte y luego el izquierdo. Ambos recuentos rectangulares de recíprocos encierran la suma buscada, pues $z-c\le1-c$ y $z-\beta>\beta$. Por continuidad dan la misma integral al refinar. Los errores son uniformes en todas las clases, también en las elegidas para los primos mayores que la raíz.

Sean $A_0=\log(\alpha/c)$, $M_0=\log(\beta/\alpha)$ y $\mu_j=\log(b_j/b_{j-1})$. Al sumar (2), para $h\le n/50000$ resulta

$$
 \begin{split}
 6\sum_x Z_0(x)+4\sum_{j=1}^N\sum_x Z_j(x)
 &\ge n(F_N(z)+o(1)),\\
 F_N(z)&=6I_z(c,\alpha;\beta)+4I_z(\alpha,\beta;\beta)
      +4 A_0 M_0+M_0^2-2\sum_j\mu_j^2\\
 &\quad-18\bigl(\log(1/c)-1+1/50000\bigr). \tag{5}
 \end{split}
$$

El control racional comprueba que $F_N(z)$ supera el margen de la tabla y que este margen supera $(6+4N)/D$. Para ello usa

$$
 I_z(u,v;\beta)=\log(z/\beta)\log(v/u)-\operatorname{Li}_2(v/z)+\operatorname{Li}_2(u/z),
 \qquad \operatorname{Li}_2(x)=\sum_{k\ge1}x^k/k^2,
$$

por integración de la serie absolutamente convergente de $\log(1-t/z)$. Tras 40 términos la cola de $\operatorname{Li}_2$ es a lo sumo $x^{41}/(41^2(1-x))$. Para $\log y$ con $y\ge1$ se toman los primeros 24 términos de $2\sum_{k\ge0}q^{2k+1}/(2k+1)$ con $q=(y-1)/(y+1)$ y cola a lo sumo $2q^{49}/(49(1-q^2))$. Los redondeos a múltiplos de $10^{-15}$ se hacen hacia fuera con fracciones.

Por (5), para algún $j$, $\sum_x Z_j(x)>(1/D+\eta)n$ con $\eta>0$ fijo por fila. Conservamos ese corte. Para cada esquina se hace la selección consecutiva de once primos del §1. El conjunto recupera sus dos máximos en el corte elegido, así que las esquinas de una misma posición dan conjuntos distintos. Tres primos admisibles distintos ya tienen producto $>n^{3c}>n$. Si aciertan conjuntamente en dos posiciones, su producto divide la diferencia, imposible. Tampoco hay repeticiones entre posiciones. No sumamos configuraciones de cortes distintos.

## 4. Posiciones distintas y selección sin repetir cruces

Para cualquier conjunto $E$ de posiciones, el número de aristas con posición en $E$ que se usaron en (2) es

$$
 \ll n^z/\log n + |E| n^{z/2}. \tag{6}
$$

En efecto, para una familia de $L>0$ primos permitidos con grados $u_x$, sea $B=\{x:u_x>2\sqrt L\}$ y $R=\sum_{x\in B}u_x$. Si $r_p$ cuenta los aciertos del primo $p$ en $B$, dos posiciones distintas comparten a lo sumo dos primos. Por tanto
$R^2\le L\sum_p r_p^2\le L(R+2|B|^2)\le LR+R^2/2$,
luego $R\le2L$. Para dos familias de tamaños $L,K$ y grados $u_x,v_x$, las dos colas cuestan a lo sumo $4LK$ en la suma de $u_xv_x$, usando en cada una la cota trivial del otro grado. Fuera de ellas cada posición aporta $\le4\sqrt{LK}$. Si una familia es vacía la estimación es inmediata.

Partimos el primo menor en $(P,2P]$ con $P=2^i n^c<n^\beta$ y tomamos para el otro primo todos los permitidos hasta $n^z/P$. Por las cotas de $\pi$ anteriores $LK\ll n^z/\log^2 n$. Sumando en $O(\log n)$ franjas se obtiene (6). Esta cota permite retirar cualquier conjunto de $\le c_0 n^{1-z/2}$ posiciones con $c_0>0$ suficientemente pequeño, conservando más de $n/D$ conjuntos para el mismo corte, gracias al margen $\eta$. En particular se prueba la cota de posiciones anunciada.

Una selección adicional evita que se reutilicen cruces en la misma posición. Conservamos la clase más numerosa de $(i\bmod 7,j\bmod 7)$. Dos esquinas distintas de esa clase en la misma posición difieren al menos en 7 en alguna coordenada y sus bloques consecutivos de longitud $\le7$ son disjuntos en ella. Quedan más de $n/(49D)$ grupos. Cada primo $p$ participa en a lo sumo $2n/p$ de ellos, pues cada participación consume al menos un cruce propio con posición, la cuenta por pareja es $\le2n/(pq)$ y la masa recíproca hasta $n^{1-c}$ tiende a $\log((1-c)/c)<1$.

Incluso se pueden elegir $\gg n^c$ grupos sin repetir primos ni posiciones. Antes de tomar los rangos módulo 7 se retiran las posiciones con más de $n^{1-c}$ esquinas. Son $O(n^c)$ por la cuenta global de parejas, así que (6) permite la retirada. Elegir un grupo y borrar los que compartan posición o primo cuesta a lo sumo $23n^{1-c}$ grupos por paso. El argumento de selección se inspira en la [sexta ronda](../../../concentracion/ronda6/r6_tres_altos.md). Aquí no se exige que todos los altos superen la raíz.

## 5. Qué permiten los momentos de un solo corte

Fijemos ahora **cualquier** $b\in[0{,}43,0{,}46]$ y $z=1$. Consideramos diagramas finitos de etiquetas con exponentes reales distintos en cada posición. Los productos permitidos se reconocen por suma de exponentes $\le1$. Daremos una ley de probabilidad sobre esos diagramas, dependiente de $b$, con las siguientes propiedades simultáneas.

* Hay cero huecos, pérdida media $\log(1/c)-1$ y ninguna esquina (1) en el corte $b$.
* Para las franjas $A=(c,b]$, $T=(b,1/2]$, $U=(1/2,1-b]$, $V=(1-b,1-c]$ y exterior $(1-c,1]$ se cumplen todas las primeras masas límite del §3.
* También se cumplen las seis segundas masas de productos permitidos en estas franjas. Escribiendo $A_*,T_*,U_*$ para sus primeras masas logarítmicas, son

| Pareja | $AA$ | $AT$ | $AU$ | $AV$ | $TT$ | $TU$ |
|---|---:|---:|---:|---:|---:|---:|
| Masa | $A_*^2$ | $A_*T_*$ | $A_*U_*$ | $J$ | $T_*^2$ | $Y$ |

Aquí se cuentan pares ordenados dentro de una franja y una sola orientación entre franjas. En la notación de (4), $J=I_1(c,b;1-b)$ y $Y=I_1(b,1/2;1/2)$, con $0\le Y\le T_*U_*$. Las otras parejas son imposibles por los extremos de las franjas. En particular el modelo incluye el total de cruces y ambos segundos momentos bajo la raíz.

**Bloque principal.** Elegimos $(a,t)$ según el cuadro. En un extremo compartido funciona cualquiera de los dos perfiles.

| Intervalo de $b$ | $a$ | $t$ |
|---|---:|---:|
| $[0{,}430,0{,}441]$ | 5 | 4 |
| $[0{,}441,0{,}446]$ | 6 | 4 |
| $[0{,}446,0{,}460]$ | 6 | 3 |

Sea $v=10-a$. En la posición principal ponemos $a,t,v-t,6-v$ etiquetas respectivamente en $A,T,U,V$. Las seis columnas altas tienen grados $k_h=\min(a,10-h)$ para $1\le h\le6$. Las primeras $v$ son completas. Para realizar los demás grados, elegir $a$ exponentes crecientes $x_i$ en $(c,b)$ y para cada $h>v$ un exponente alto en $(1-x_{k_h+1},1-x_{k_h})\subset V$. Los de $T$ pueden elegirse tan cerca de $1/2$ que no haya ningún producto permitido $TU$ con los de $U$ ya elegidos. El diagrama no tiene esquina por (1).

La masa de este bloque será $\lambda=A_*T_* /(at)$. Agota $AT$. Los residuos de $AU$ y $AV$ son

$$
 K=A_*U_*-\lambda a(v-t),\qquad R=J-\lambda\sum_{h>v}k_h
$$

donde la suma termina en 6. Tomamos $B=10000$ y definimos

$$
 L_A=A_*^2-\lambda a(a-1)-2(K+R)/B,\qquad
 L_T=T_*^2-\lambda t(t-1)-Y(B-1)/B^2.
$$

**Bloques restantes.** Cada fila indica la masa de una posición con las cantidades especificadas. Todas las parejas entre franjas presentes en cada una de estas filas cumplen la condición de producto. Para $A,V$ basta tomar los exponentes respectivos cerca de $c$ y de $1-b$, y para $T,U$ cerca de $b$ y de $1/2$.

| Masa | $A$ | $T$ | $U$ | $V$ |
|---|---:|---:|---:|---:|
| $K/(3B)$ | 3 | 0 | $B$ | 0 |
| $R/(3B)$ | 3 | 0 | 0 | $B$ |
| $Y/B^3$ | 0 | $B$ | $B^2$ | 0 |
| $L_A/(B(B-1))$ | $B$ | 0 | 0 | 0 |
| $L_T/(B(B-1))$ | 0 | $B$ | 0 | 0 |

Todas estas posiciones carecen de cuatro etiquetas en alguno de los lados. Las dos primeras filas completan $AU,AV$ y usan $2(K+R)/B$ en $AA$. La tercera completa $TU$ y usa $Y(B-1)/B^2$ en $TT$. Las dos últimas completan exactamente los momentos factoriales. La pérdida de los seis tipos hasta aquí es

$$
 E=\lambda(a+5)+\frac{(K+R)(B+2)}{3B}
 +\frac{Y(B^2+B-1)}{B^3}+\frac{L_A+L_T}{B}.
$$

El control racional prueba en todo el rango $K,R,L_A,L_T>10^{-4}$ y $E<0{,}0215$. Cubre el intervalo con 300 subintervalos cerrados de longitud $10^{-4}$. En cada uno, $A_*$ y $J$ se acotan de menor a mayor por sus extremos, y $T_*,U_*$ de mayor a menor. La monotonía de $J$ se ve en (4) porque crece el intervalo y decrece el denominador $1-b$. Para acotar $E$ por arriba basta usar $Y\le T_*U_*$ y $L_A+L_T\le A_*^2+T_*^2$. El verificador también reconstruye las identidades de las seis masas y del coste en una base de $\mathbb Q^6$ por cada perfil.

Finalmente $0{,}0215<W_0=\log(1/c)-1<0{,}022$. Completamos la pérdida con una masa $W_0-E$ de posiciones de dos etiquetas exteriores. No hay productos permitidos nuevos. Como todas las posiciones añadidas hasta ahora tienen al menos dos etiquetas, han consumido a lo sumo $2W_0<0{,}044$ de primeras masas en total. Cada franja exige más de $0{,}07$ por sí sola. Completamos cada primera masa con posiciones de una etiqueta. La masa de posiciones resultante es $\log(1/c)-W_0=1$, como se quería.

Esto excluye deducir una esquina en un corte prefijado usando solamente esos datos límite y las restricciones locales respetadas por la ley. La ley no impone que una misma etiqueta a lo largo de las posiciones forme una clase de congruencia ni respeta necesariamente las masas de franjas más finas. Tampoco ofrece una ley común para los distintos $b$. La comparación simultánea en (2) sí utiliza datos de varias franjas.

## 6. Procedencia, controles y relevo

* Autoría de cuatro_once, B-160, lote 13, rama **r19/cuatro_once**. Base de reserva 74628ede0a79514fd8e1bf6db46ef57be0a9fca2, copia de trabajo b61c9805a63a81cd91e72b5522eafed9f4eb200c, estado 10, prioridad 4 y catálogo 16. Sin remoto configurado. El orquestador sugirió el primer ensayo de §1. El contraste con la [lectura de B-154](../../statement_checks/lectura19/contraste.md) motiva mantener el término de huecos.
* Se cotejaron las cinco huellas SHA-256 de la ficha B-160 en [el catálogo de la copia](../../../docs/research/priority-state.json), incluida la de [StairNumbers](../../../StairNumbers.lean). Se cotejó también la referencia local **main** en 563649a694e3d706fa170dd3f6c844f5d3dcc95c, versiones 13/4/16, sin cambios en esas cinco fuentes. La prueba anterior reproduce las estimaciones que necesita. No depende de teoremas de concentración pendientes de revisión.
* En Python 3.12.14, la reproducción con **python3 -B concentracion/ronda2/union/global/certificado.py** dio $104465451/406250000$ para sextetos y $0{,}0004390595899324258$ como decimal de la cota de once con tres por lado. El programa lineal preliminar fue exploratorio. Las comprobaciones de la entrega solo usan la biblioteca estándar.
* El control propio es [verificar.py](verificar.py), SHA-256 ee2a92cabf11b42046030146a394bda24ac1c7d383b596dff1128a3ea7fae78a. Desde la raíz ejecutar **python3 -B research/packets/cuatro_once/verificar.py** y repetir con **python3 -O -B**. Ambos terminaron en CONTROL_OK con código 0. Al añadir **--self-test** a cada comando se sustituye 18 por 17 en (3). Ambos dieron VIOLATION en $(2,4,4)$ por $156>153$, con código 10. Pasaron **git diff --check** y **python3 tools/check_public.py** en la copia asignada, con 1570 archivos y 307 módulos en el control público. La revisión matemática independiente y la integración corresponden al orquestador. No se modificó ni se ejecutó Lean.
* Primer ensayo siguiente. Para intentar fijar un único $b$ desde el principio, dividir $A$ en dos partes y $V$ en sus reflejos por $u\mapsto1-u$. Imponer las masas de cada casilla de productos permitidos y del segundo momento cruzado de las dos partes bajas. El bloque de seis por seis necesita dos umbrales distintos entre los tres últimos bajos. Un ensayo numérico inicial con subdivisiones no encontró una desigualdad decisiva. El paso verificable sería construir una ley que respete las dos separaciones y todas las nuevas masas, o certificar una desigualdad que lo impida. El presente certificado de barrera no cubre esa pregunta.
