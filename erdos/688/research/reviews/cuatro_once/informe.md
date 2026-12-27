# B-160 · Revisión de once primos con cuatro a cada lado

**Dictamen favorable sobre la prueba escrita de cuatro_once y sus cinco variantes.** Para todo $n$ suficientemente grande, elegida una clase por primo $n^{9/25}<p\le n$, si en los enteros $[1,n]$ hay $h\le n/50000$ huecos, existe un corte de la lista $0{,}4301,0{,}445,0{,}4599$ con más de $n/7500$ conjuntos distintos de once primos. Cada conjunto acierta en alguna posición, incluye al menos cuatro primos a cada lado de $n^b$ (la igualdad va a la izquierda) y todos los productos entre lados son $\le n$. El corte es común a los conjuntos y puede depender de la asignación y de $n$. El número de posiciones de esta conclusión es $\gg\sqrt n$.

También se sostiene la barrera de §5 para las cinco primeras masas y las seis segundas masas agregadas allí precisadas. No hay una ley común demostrada para distintos cortes. La pregunta aritmética para un corte fijado de antemano sigue abierta. El resultado impone una condición necesaria en el ataque a $0{,}36$ del #688. La existencia o imposibilidad de las coberturas sigue pendiente.

## Fuentes y método

Revisión de dictamen_once, agente de IA distinto del autor, en la rama local **r20/dictamen_once**, lote 15. Base de reserva `edee018683b764aafafaba2953870fe2b7e4da85`, copia y referencia local **main** al iniciar `cf7ce4df27aeb087c823273ec67b9c8b793b4719`. Sin remoto configurado. La única diferencia entre ambas revisiones es la reserva del lote en el [catálogo](../../../docs/research/priority-state.json). En ambas se leen estado 13, prioridad 4 y catálogo 18. El productor trabajó con versiones 10/4/16 sobre la base `74628ede0a79514fd8e1bf6db46ef57be0a9fca2` y la copia `b61c9805a63a81cd91e72b5522eafed9f4eb200c`.

En el cotejo de entrega **main** había avanzado a `824d735248a274b955d353bf46f906bcfa902267` con los cambios de B-159. Se mantienen 13/4/18 y las ocho huellas de B-160 indicadas debajo. La revisión se conserva en su copia asignada.

Leí íntegramente el [informe](../../packets/cuatro_once/informe.md), el [programa](../../packets/cuatro_once/verificar.py) y las cinco fuentes de la ficha. Cotejé los siguientes SHA-256 con la ficha y el relevo de autoría.

| Fuente | SHA-256 |
|---|---|
| informe.md | `94d8a1d4659757f362681b28851821b36133eaa3f0efedc089984287c1c6e556` |
| verificar.py | `ee2a92cabf11b42046030146a394bda24ac1c7d383b596dff1128a3ea7fae78a` |
| [Recibo](../../packets/cuatro_once/gate0_receipt.json) | `e0d86e9673fe519e0f40ddfdbdfd32f9399ccb371c7dd7c9fa97298e9c7b695b` |
| [Sextetos](../../../concentracion/ronda2/union/global/sextetos.md) | `6046f7c434904546b5ea0ae9adb7c47a2609d9d4ab11ac4f8dba255de9a2c679` |
| [Tres altos](../../../concentracion/ronda6/r6_tres_altos.md) | `861621e409d89bc62b39a4af215e5ac3c45b736cc4ea795c6ab99543a2a22192` |
| [Eleven](../../../Eleven.lean) | `a96aef645742e5e1862d8708c3d2edae3ddb81d0e544c89d33420905f702e47f` |
| [StairNumbers](../../../StairNumbers.lean) | `152b116f5990bf86c79d300e08406f97fc3f6faf90f73b1a7aae29e28e76c305` |
| [Lectura de B-154](../../statement_checks/lectura19/contraste.md) | `5b57629041ce82ce7c96325ade9d6b002719d6fbef3407056b55bd90e50e065d` |

La segunda ronda extraía once con tres por lado en $0{,}42$ a partir de los máximos. Eleven controla peso sobre posiciones de once impactos. La sexta ronda inspira el recorte, allí con altos por encima de la raíz. La lectura de B-154 distingue una condición sobre coberturas de una cota cuantitativa con huecos. Son antecedentes. Reconstruyo aquí los pasos que necesita B-160 sin importar teoremas de concentración.

La primera falsación buscaba una partición intermedia que venciera a la separación en franjas unitarias. Exigí además una comprobación de los tamaños sin cota, márgenes estrictos tras los huecos, inyectividad, control de posiciones y una ley positiva sobre diagramas realizables para todo el intervalo de §5. El [control independiente](control.py) usa programación dinámica, cuadratura racional e inversión de la matriz completa de momentos. No importa ni ejecuta código de autoría.

## 1. Máximos y descomposición local

Escribo $c=9/25$, $\alpha=4301/10000$, $\beta=4599/10000$, $b_j=\alpha+j(\beta-\alpha)/N$. Los exponentes $\log_n p$ hasta $1-c$ se reparten en $A=(c,\alpha]$, $M_j=(b_{j-1},b_j]$ y $H=(\beta,1-c]$. Los mayores que $1-c$ cuentan para la pérdida y no pueden participar en un producto permitido. En un corte, la monotonía de los primos en ambos órdenes hace que una arista $(i,j)$ de producto $\le n^z$ implique todo el rectángulo de rangos anteriores. Para que una arista dé los dos máximos de un conjunto de once se necesitan y bastan $i,j\ge4$ e $i+j\ge11$. En efecto $r=\max(4,11-j)$ está entre 4 y $\min(i,7)$. Los últimos $r$ y $11-r$ rangos hasta $i,j$ producen el conjunto. El control compara el criterio con la enumeración de subconjuntos en los 3432 diagramas de Ferrers de un cuadrado de lado siete, incluidos los degenerados.

El ensayo fallido del autor es genuino. Con alturas $6,6,6,6,5,4$ ninguna arista supera la suma de rangos 10 con ambos rangos al menos cuatro. Hay 33 cruces y el coste ensayado con $a=6,t=4$ da $3204>2970$. La realización de este perfil se detalla en §4.

Sean $a,m_j,m=\sum_j m_j,d$ las cantidades incidentes en $A,M_j,M,H$. Se asigna cada pareja admisible de franjas diferentes al corte que termina la franja del menor. Los pesos de $AH,AM,MH$ y de dos intermedias distintas son $6,4,4,2$. Los dos tipos que solo involucran $A,M$ están completos porque $2\beta<z$. Si $P=\sum_jm_j(m_j-1)$, la suma de pesos menos $P$ es
$$
S=6X_{AH}+4X_{MH}+4am+m(m-1)-2P.
$$
Un factor $-P$ procede de omitir las parejas interiores y el otro es la penalización. Retirar las esquinas cuesta a lo sumo $6Z_0+4\sum_{j>0}Z_j$ con las $Z_j$ de (2), pues cada pareja tiene un único corte asignado.

Para las otras aristas permito todas las casillas que fallen por rango, aunque el producto sea demasiado grande. Sea $p_i(k)$ el número de estas entre los primeros $k$ rangos superiores. Vale $k$ si $i\le3$ y $\min(k,10-\min(i,7))$ en otro caso. Una fila inferior de rango $i$ aporta a lo sumo
$$
6p_i(m+d)-2p_i(m)\quad(A),\qquad
4p_i(s+d)-2p_i(s)\quad(M),
$$
donde $s$ cuenta los intermedios de franjas posteriores. La separación unitaria preserva $i$, y pasar de $s$ a $s+1$ disminuye la segunda expresión a lo sumo en 2 por monotonía y por incrementos de $p_i$ de tamaño cero o uno. Los aumentos suman $P/2$ al recorrer las filas porque cada pareja de la misma franja contribuye una vez. Así la suma original, descontado $P$, queda acotada por la suma unitaria $L$.

Para el paso a tamaños arbitrarios hay tres reducciones, válidas con las otras dos variables libres.

* Desde $a\ge6$ la nueva fila de $A$ tiene a lo sumo tres plazas. Las filas intermedias se desplazan a rangos mayores y pierden o conservan plazas iniciales de peso positivo.
* Desde $d\ge6$ el nuevo último alto queda fuera de las plazas de todas las filas salvo las tres primeras. Cada una aporta a lo sumo 6 adicionales.
* Desde $m\ge10$ las filas de rango hasta tres ganan a lo sumo 4 cada una. En los rangos 4 a 6 las plazas ya están ocupadas por intermedios, pues hasta para una fila intermedia hay $m+a-i\ge10-i$ posteriores. Las filas de $A$ restantes también están saturadas. En la cola de $M$ de rango al menos siete, el número de posteriores recorre $0,\ldots,m-\max(1,7-a)$. Todos usan el mismo límite de tres plazas. El nuevo valor al final de este recorrido es al menos tres y añade 6.

En todos los casos el incremento de $L$ es $\le18$, mientras $18(a+m+d-1)_+$ crece en 18. Para $0\le a,d\le6$, $0\le m\le10$ hice una prueba adicional sin suponer de antemano la partición óptima. Fijado el total $m$, sea $Q_t$ el máximo sobre las particiones en bloques consecutivos de los primeros $t$ intermedios, contando en sus filas todas las columnas posteriores. Con $Q_0=0$ se obtiene
$$
Q_t=\max_{0\le l<t}\left[Q_l-(t-l)(t-l-1)+
\sum_{i=a+l+1}^{a+t}\left(4p_i(m-t+d)-2p_i(m-t)\right)\right].
$$
El último bloque acaba en $t$ y no altera los términos anteriores. Las franjas vacías se pueden borrar. La recurrencia permite cualquier número de bloques, incluso más de $N$. El máximo coincide con las unitarias en las 539 ternas, correspondientes a 50 176 composiciones contando $a,d$. Sumadas las filas de $A$, hay 26 igualdades con $18(a+m+d-1)_+$, entre ellas $(6,0,6)$. Devolver las esquinas y usar $D_x\ge a+m+d$ demuestra (2).

**Prueba de fallo deliberado.** Al quitar la penalización, la primera infracción por tamaño total y después orden lexicográfico es $(3,3,5)$ con una sola franja intermedia ocupada. Las tres filas de $A$ dan $126$ y las de $M$ dan $20+20+16$. Resulta $182>180$. Se puede tomar el diagrama completo con los altos cerca de $\beta$ porque $2\beta<z$. Esta infracción corresponde a la alteración del control.

## 2. Del recuento de clases a los márgenes

La divisibilidad de $\binom{2k}{k}\le4^k$ por los primos de $(k,2k]$ da $\theta(y)=\sum_{p\le y}\log p\ll y$ sumando en intervalos diádicos hasta la potencia de dos inmediatamente superior. Separar en $\sqrt y$ da $\pi(y)\ll y/\log y$. En $\log(k!)$ la suma de las potencias de orden al menos dos es $\le k\sum_p\log p/(p(p-1))=O(k)$, y la de los errores de redondeo de los primeros términos es $O(\theta(k))$. La comparación con la integral de $\log t$ da $\sum_{p\le y}(\log p)/p=\log y+O(1)$. Por sumación parcial, uniformemente para $c\le u\le v\le1$,
$$
\sum_{n^u<p\le n^v}\frac1p=\log(v/u)+O(1/\log n).
$$

Una clase por primo da $n/p+O(1)$ impactos y, por el teorema chino del resto, para dos primos **distintos** hay $n/(pq)+O(1)$ simultáneos. Los errores totales de primer orden son $O(\pi(n))$. En las parejas con $pq\le n^z$ suman $O(n^z/\log n)$, pues para cada $p$ con algún compañero, $n^z/p>n^c$ y la suma de $1/p$ es acotada. Las diagonales omitidas en segundos momentos factoriales pesan a lo sumo $\sum_{k>n^c}k^{-2}=o(1)$ tras normalizar. Dentro de una franja se cuentan los dos órdenes. Con $w_x=(D_x-1)_+$ vale $\sum_x w_x=\sum_xD_x-n+h$ incluso si el exterior aporta impactos.

Para cruzar $(u,v]$ con altos de exponentes mayores que $q$, donde $c\le u<v\le q$, $z-v\ge q$ y $z\le1$, se puede sumar primero sobre los altos de cada primo inferior. Hasta $z-\log_n p$ la masa recíproca es $\log((z-\log_n p)/q)+O(1/\log n)$. La cota superior nunca rebasa $1-c$. Una nueva sumación parcial, o sumas de Darboux en intervalos fijos, da
$$
I_z(u,v;q)=\int_u^v\frac{\log((z-t)/q)}{t}\,dt
$$
como límite por $n$. Se admite $z-v=q$, necesario en $J,Y$ de §5, pues el integrando se anula en el extremo. Los errores son uniformes en las clases, incluso por encima de la raíz.

Escribiendo $A_0=\log(\alpha/c)$ y $\mu_j=\log(b_j/b_{j-1})$, la cota inferior de $\sum_x(6Z_0+4\sum_{j>0}Z_j)/n$ es $F_N(z)+o(1)$, donde por suma directa de rectángulos
$$
\begin{split}
F_N(z)={}&6I_z(c,\alpha;\beta)+4I_z(\alpha,\beta;\beta)
+4A_0\sum_j\mu_j+2\sum_{j<k}\mu_j\mu_k-\sum_j\mu_j^2\\
&-18\bigl(\log(1/c)-1+1/50000\bigr).
\end{split}
$$
La última fracción descuenta los huecos en la dirección desfavorable. Expandir el cuadrado de $\sum_j\mu_j$ recupera (5).

### Control numérico independiente

Para $1\le x\le1/c$ uso $q=1-1/x\le16/25$ y $\log x=\sum_{i\ge1}q^i/i$. Evalúo 80 términos por Horner truncando hacia abajo cada paso a unidades de $10^{-16}$. La suma de los errores en esas unidades es menor que $1/(1-q)<3$ y la cola $q^{81}/(81(1-q))$ es menor que una unidad. Añadir cuatro unidades da una cota superior.

Para $f(t)=\log((z-t)/q)/t$ en las integrales anteriores, $t,z-t\ge c$ y $0\le\log((z-t)/q)\le\log((1-c)/c)<1$. La regla del producto da $|f^{(4)}|\le5\cdot24/c^5<20000$. Divido cada intervalo en 32 partes de longitud $h'$. Integro el polinomio de Taylor cúbico en torno al centro $s$ de cada una. El aporte es
$$
h'f(s)+\frac{(h')^3}{24}\left(\frac{2\log((z-s)/q)}{s^3}
+\frac{2}{s^2(z-s)}-\frac1{s(z-s)^2}\right).
$$
La integral del error absoluto queda acotada por $20000(h')^5/1920$ por parte. Redondeo cada aporte hacia fuera y sumo los errores. El control de autoría usa en cambio la primitiva con dilogaritmo. Su signo se comprueba por derivación y sus dos colas se acotan por sendas series geométricas con el primer denominador omitido.

| $N$ | $z$ | Intervalo certificado para $10^9F_N$ | $D$ | $1-z/2$ |
|---:|---:|---:|---:|---:|
| 2 | 1 | $[1876838,1876839]$ | 7500 | $0{,}5$ |
| 3 | 1 | $[3373048,3373050]$ | 5400 | $0{,}5$ |
| 5 | $999/1000$ | $[2321942,2321943]$ | 12000 | $0{,}5005$ |
| 12 | $499/500$ | $[1117459,1117460]$ | 50000 | $0{,}501$ |
| 24 | $399/400$ | $[364148,364149]$ | 300000 | $0{,}50125$ |

Si $m_N$ es el margen inferior de la tabla de autoría en unidades ordinarias, en las cinco filas $F_N>m_N>(6+4N)/D$. Se puede tomar $\eta=(m_N/(6+4N)-1/D)/2>0$. Para cada fila algún corte cumple $\sum_x Z_j>(1/D+\eta)n$ por la media ponderada. Al haber cinco filas basta un mismo umbral de $n$ para todas. Puede variar el índice $j$ de una a otra. En cada una se conserva un solo corte, sin sumar conjuntos de distintos cortes.

## 3. Inyectividad, posiciones y selección

En el corte elegido, cada conjunto recupera sus dos máximos y con ellos los rangos de la esquina en su posición. En dos posiciones distintas tres primos comunes dividirían su diferencia porque se eligió una sola clase de cada uno. Su producto excede $n^{3c}>n$, imposible en $[1,n]$. Esto da la inyectividad global y limita a dos los primos comunes.

Para $L>0$ primos con grados $u_x$, sea $B=\{x:u_x>2\sqrt L\}$, $R=\sum_{x\in B}u_x$ y $r_p$ el número de aciertos de $p$ en $B$. Al contar pares ordenados de posiciones,
$$
R^2\le L\sum_p r_p^2\le LR+2L|B|(|B|-1)\le LR+R^2/2.
$$
Así $R\le2L$. Para dos familias de tamaños $L,K$ el producto de grados cuesta en ambas colas a lo sumo $4LK$ en total y fuera de ellas a lo sumo $4\sqrt{LK}$ por posición. Esto sirve aunque se solapen las familias. En un tramo $P<p\le2P$ del menor, con $n^c\le P<n^\beta$, basta tomar para el otro los permitidos hasta $n^z/P$. Por la cota sobre $\pi$, $LK\ll n^z/\log^2 n$. Sumando en $O(\log n)$ tramos diádicos, cualquier conjunto $E$ de posiciones aloja a lo sumo
$$
O\bigl(n^z/\log n+|E|n^{z/2}\bigr)
$$
aristas de las asignadas. Esta estimación se aplica después de elegir el corte. Si $|E|\le c_0n^{1-z/2}$ con $c_0$ fijo suficientemente pequeño, el margen $\eta n$ absorbe la retirada y quedan más de $n/D$ conjuntos en ese mismo corte. Se deduce la cota de posiciones de la tabla.

Al conservar la clase más numerosa de $(i\bmod7,j\bmod7)$ quedan más de $n/(49D)$ grupos. Dos bloques en la misma posición y clase difieren al menos en siete en algún extremo y son disjuntos en ese lado. Cada aparición de un primo $p$ consume un cruce propio con posición. Su número de grupos es a lo sumo
$$
\sum_{q\ne p,\ pq\le n^z}\frac{2n}{pq}\le\frac{2n}p,
$$
sumando solo primos permitidos, pues $n/(pq)\ge1$ y la masa recíproca hasta $n^{1-c}$ tiende a $\log(16/9)<1$. Antes de colorear se pueden eliminar las posiciones con más de $n^{1-c}$ esquinas. Son $O(n^c)$ por la suma global $O(n)$ de parejas admisibles con posición, y $c<1-z/2$. En la selección voraz cada grupo cuesta a lo sumo $n^{1-c}+11\cdot2n^{1-c}$ grupos al prohibir su posición y sus primos. Quedan $\gg n^c$ elecciones disjuntas.

**Observación adicional del revisor, separada del resultado auditado.** Para esos mismos bloques propongo usar 34 colores. Si $k=j\bmod7$, tomar $(k,i\bmod w_k)$ con $(w_0,\ldots,w_6)=(4,4,4,4,7,6,5)$. Dos rangos altos distintos del mismo color se separan en al menos siete. Si coinciden, $r=\max(4,11-j)\le w_k$ y los bloques bajos son disjuntos. Esto sustituiría $49D$ por $34D$. En un rectángulo completo de 13 por 10 hay 34 bloques canónicos que contienen el cruce $(7,4)$, los de $4\le j\le10$ y $7\le i\le6+r$. Por ello hacen falta al menos 34 colores para separar **todos** estos bloques. No se afirma que la fracción conservada sea óptima para selecciones arbitrarias.

## 4. La barrera de un único corte

Fijar $b\in[0{,}43,0{,}46]$ y $z=1$. En esta sección $A,T,U,V,O$ son las franjas consecutivas delimitadas por $c,b,1/2,1-b,1-c,1$, abiertas por abajo. Escribo $A_*,\ldots,O_*$ para sus primeras masas, logaritmos del cociente de extremos. Con productos permitidos, $AA,AT,AU,TT$ son completos para etiquetas distintas. Solo $AV,TU$ admiten fronteras interiores. Todas las demás parejas exceden el límite, también $TV$ por la apertura de los extremos inferiores. Los seis objetivos en el orden $AA,AT,AU,AV,TT,TU$ son
$$
(A_*^2,A_*T_*,A_*U_*,J,T_*^2,Y),\qquad
J=I_1(c,b;1-b),\quad Y=I_1(b,1/2;1/2).
$$
Aquí $AA,TT$ cuentan pares ordenados de etiquetas distintas.

### Realización local

Para cada perfil $(a,t)$ del informe tomo $a$ bajos $x_i=c+i(b-c)/(a+1)$. Con $g=1/2-b$, los $t$ de $T$ son $1/2-gi/(4(t+1))$ para $1\le i\le t$. Si hace falta un $U$ (nunca más de uno), uso $1/2+g/2$. Así ningún $TU$ está permitido en el perfil principal. Los $V$ son $1-(x_k+x_{k+1})/2$ para $k=a-1,\ldots,4$. Las seis columnas tienen grados $\min(a,10-j)$, por lo que faltan esquinas. Las desigualdades estrictas entre los exponentes y sus sumas son afines en $b$ y se comprobaron en $0{,}43$ y $0{,}46$.

En el resto de los tipos basta usar etiquetas distintas en el primer cuarto abierto de cada franja presente. Para $AV$ la suma máxima queda por debajo de $1$ en al menos $(b-c)/2$ y para $TU$ en al menos $g/2$. Es posible incluso con $B^2=10^8$ etiquetas de una franja. Estos tipos tienen menos de cuatro bajos o menos de cuatro altos.

### Sistema completo

Con $B=10000$ construí una columna por tipo. Las coordenadas son los seis segundos momentos, la pérdida $D-1$ y las cinco multiplicidades. Las doce columnas corresponden al principal, a $3A+BU$, $3A+BV$, $BT+B^2U$, $BA$, $BT$, $2O$ y a los cinco tipos unitarios. Invertí las tres matrices por Gauss-Jordan sobre los racionales y comprobé el producto con cada columna. El vector objetivo añade a los seis momentos $W_0=\log(1/c)-1$ y las cinco primeras masas. La suma de las filas de cada inversa tiene coeficientes nulos en los seis momentos, $-1$ en $W_0$ y unos en las primeras masas. Por tanto las probabilidades suman uno exactamente. Todos los tipos son no vacíos.

La solución coincide con las fórmulas del autor. Solo el principal aporta $AT$, lo que fija su masa en $A_*T_* /(at)$. Tras él, los residuos $K,R$ de $AU,AV$ se dividen por $3B$ y $Y$ se divide por $B^3$. Los dos primeros consumen $2(K+R)/B$ en $AA$ y el tercero $Y(B-1)/B^2$ en $TT$. Los restos $L_A,L_T$ se dividen por $B(B-1)$. El coste $E$ de estos seis tipos es la suma de sus masas por los factores $a+5,B+2,B+2,B^2+B-1,B-1,B-1$. El tipo $2O$ recibe $W_0-E$ y los unitarios completan las cinco primeras masas. Esto también explica por qué la cota alternativa del autor funciona. Cada tipo múltiple satisface $D\le2(D-1)$ y por tanto todos juntos consumen a lo sumo $2W_0<0{,}044$, mientras cada primera masa supera $0{,}07$.

Para comprobar la positividad usé intervalos cerrados por bisección. Crecen $A_*,V_*,J$, decrecen $T_*,U_*,Y$ y son constantes $O_*,W_0$. Para $J$ crecen el dominio y el integrando, y para $Y$ decrece el dominio de un integrando no negativo. Evalué los extremos con la cuadratura de §2, formé intervalos para los objetivos y apliqué las filas de la inversa según el signo de cada coeficiente. Se subdivide hasta certificar todas las masas positivas, $\rho=\min(K,R,L_A,L_T)>10^{-4}$ y $E<0{,}0215$. El coste se acota restando de $W_0$ la cota inferior de la masa de $2O$. La última columna usa las doce probabilidades $\lambda_i$.

| Intervalo de $b$ | Perfil | Tramos cerrados | Cota inferior de $10^9\rho$ | Cota superior de $10^6 E$ | Cota inferior de $10^{15}\min_i \lambda_i$ |
|---|---|---:|---:|---:|---:|
| $[0{,}430,0{,}441]$ | $5,4$ | 12 | 286260 | 21497 | 7 |
| $[0{,}441,0{,}446]$ | $6,4$ | 4 | 519541 | 21309 | 6 |
| $[0{,}446,0{,}460]$ | $6,3$ | 11 | 100393 | 21458 | 3 |

Los extremos compartidos están cubiertos por ambos perfiles. Esta ley prueba que para cada corte prefijado los datos límite anteriores y las restricciones locales que respeta son compatibles con cero huecos y cero esquinas. Faltan la identidad global de las etiquetas y la estructura de congruencias en distintas posiciones. Tampoco se imponen los momentos de subdivisiones ni la compatibilidad simultánea al variar $b$.

## 5. Reproducción y siguiente ensayo

Usé Python 3.12.14 desde la raíz de la copia. El SHA-256 de [control.py](control.py) es `2290e1bca9af64f48f4e1cff04a9858721961b1ee5386109d5bf0ab56ffb8828`. El [certificado anterior](../../../concentracion/ronda2/union/global/certificado.py), SHA-256 `b1aa7548eb40e4a0a4817267b32f11ed81bc67d3fe94299f1783742988880caf`, dio $104465451/406250000$ y el decimal $0{,}0004390595899324258$.

```sh
python3 -B concentracion/ronda2/union/global/certificado.py
python3 -B research/packets/cuatro_once/verificar.py
python3 -B research/packets/cuatro_once/verificar.py --self-test
python3 -O -B research/packets/cuatro_once/verificar.py
python3 -O -B research/packets/cuatro_once/verificar.py --self-test
python3 -B research/reviews/cuatro_once/control.py
python3 -B research/reviews/cuatro_once/control.py --self-test
python3 -O -B research/reviews/cuatro_once/control.py
python3 -O -B research/reviews/cuatro_once/control.py --self-test
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
```

Los dos programas de B-160 acabaron en `CONTROL_OK` con código 0, tanto con optimización como sin ella. Los SHA-256 respectivos de la salida estándar fueron `a4215104e5159ccc90cef175bd35b550fab2d18270edb185e1a93c86eaeab207` y `065f86435f8a0ef6ea344546318d5c4b1cda6e894c8ba3dbc2a2aca956cf2a24`. Las cuatro pruebas negativas dieron `VIOLATION:` y código 10. En la del autor falló $156>153$ en $(2,4,4)$ al sustituir 18 por 17. El control de revisión detectó la alteración de §1. Pasaron `git diff --check` y el control público con 1590 archivos, 314 módulos, 151 lemas y objetivos, 19 investigaciones y 3 reservas. La entrega comprende solo este dictamen y su control. No se modificaron las fuentes ni se ejecutó Lean. La integración y cualquier promoción del resultado corresponden al orquestador.

**Siguiente ensayo.** Fijar $b=0{,}445$ y partir $A$ por $(c+b)/2$ y $V$ por el exponente reflejado $1-(c+b)/2$. Exigir por separado los tres segundos momentos de las dos subfranjas bajas y cada masa permitida entre ellas y las dos altas reflejadas. Probar primero si los perfiles principales pueden repartirse junto con los otros tipos entre esas celdas, respetando los órdenes. Una obstrucción de esos doce tipos por sí sola dejaría abierta la imposibilidad para todos los diagramas.
