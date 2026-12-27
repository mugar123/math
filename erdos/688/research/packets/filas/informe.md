# B-56 · Circuitos con ternas y restricciones locales en cada fila

Codex, filas, 26 de diciembre de 2026. Argumento escrito con controles finitos propios. OneEighth sigue abierto. No he ejecutado Lean ni se ha hecho revisión independiente.

## Resultado

Supongamos que para un L suficientemente grande hay una familia arbitraria de clases con unión V en [1,L] de tamaño menor que L/8, en la franja de FixedUnion.lean. En la franja completa, más de $0.0092 L$ ternas disjuntas en incidencias han de participar en circuitos de longitud 210 (§4). **Incluso retirando todos los primos por encima de $L^{0.97}$, se fuerzan circuitos de 66 filas con 66 terceros primos distintos y contactos muy separados.** Se pueden imponer pruebas locales de divisibilidad sin centro común, borrar incidencias y prohibir distancias. La conclusión vale en muchas clases de cada módulo pequeño.

Estas son las elecciones permitidas, hechas conociendo todos los residuos originales.

* Para cada primo $L^{3/4}<q\le L^{0.97}$ escribimos su fila como $x=x_q+qt$, $0\le t<M_q$, con $1\le x_q\le q$. Para cada primo auxiliar $M_q^{1/200}<p\le M_q^{49/100}$ elegimos libremente un residuo $c_{q,p}$ módulo p. Se pueden omitir primos con suma recíproca total a lo sumo $1/5$ en cada fila. Conservamos solo las incidencias que cumplen $t\equiv c_{q,p}\pmod p$ para **algún** p no omitido. Permitimos borrar además hasta $L/10000$ incidencias cualesquiera.
* Fijamos cualquier entero $1\le m\le L^{1/2000}$. Ponemos $\eta=59/2000$ y $H=\lfloor L^{1-\eta}\rfloor$. Para cada q podemos prohibir hasta $(M_q/m)L^{-\eta}$ valores enteros positivos del salto dividido $|x-y|/(mq)$ entre contactos consecutivos en esa fila. Las listas pueden depender de m.

En más de $m/100000$ clases a módulo m se obtienen, **en cada una**, al menos $\lfloor L/(6600000m)\rfloor$ circuitos disjuntos en incidencias. Un circuito consta de primos $q_i,r_i$ todos distintos, $0\le i<66$, y contactos $x_i\in[1,L]$, con índices cíclicos. Se exige lo siguiente.

1. En $x_i$ sobreviven las tres incidencias de $q_i,q_{i+1},r_i$. Los $x_i$ son congruentes con a módulo m y dos cualesquiera distan al menos H.
2. Los enteros $h_i=(x_i-x_{i-1})/(mq_i)$ cumplen
   $$
   \sum_i h_i q_i=0,\qquad H\le m|h_i|q_i<L,
   $$
   y $|h_i|$ evita la lista de $q_i$. En particular, ninguna suma sobre un tramo consecutivo no vacío y propio se anula.

La disjunción entre circuitos se refiere a las ternas de incidencias usadas. Un mismo primo puede reaparecer en otra posición de otro circuito. La conclusión se aplica por separado a cada elección de las pruebas, borrados, m y listas.

### Lectura en términos de centros locales

Para cada fila podemos elegir $F_q(t)=D_qt+E_q$ con $D_q\ne0$ de tamaño a lo sumo $L^C$ para cualquier C fijo, **sin cota sobre $E_q$**. Omitimos los p que dividen $D_q$ y prescribimos la raíz de $F_q$ para cada p restante. La suma recíproca omitida es $O_C(\log L/M_q^{1/200})=o(1)$ uniformemente, ya que $M_q\ge L^{0.03}-1$. Borramos los ceros enteros de las formas, a lo sumo $L^{0.97}=o(L)$ incidencias, con cargo al borrado adicional.

En cada terna, desde cualquiera de sus filas q, si los otros dos primos r,s dividen $F_q(t)$, entonces
$$
 |F_q(t)|/(rs)> M_q^{1/200}.
$$
En efecto, hay un divisor primo auxiliar mayor que ese umbral y menor que r y s. Se admite $F_q(t)=d_q(x_q+qt)-a_q$ con denominador polinómico y numerador arbitrario. Así, incluso si basta **una** de las tres filas para explicar una terna por divisibilidad por los otros dos primos y cofactor pequeño, dicha terna desaparece de los circuitos. En particular, si se logra explicar todas las ternas de ese modo salvo las que tocan un conjunto de $o(L)$ incidencias, se obtiene OneEighth para esa familia. El criterio general permite además raíces elegidas por separado para cada primo auxiliar.

## 1. Coste de las pruebas locales

Damos el argumento para no presuponer los resultados de CRIBA.md ni de simultanea/prueba.md. Usamos las fórmulas clásicas de Mertens para suma recíproca y producto de primos. Escribimos $M=M_q$, $z=M^{49/100}$, $Y=M^{1/200}$. Sea S el conjunto de índices que evitan todos los residuos prescritos. Por el resto chino existe c que coincide con ellos. No importa su altura.

Para d libre de cuadrados hasta z formado por primos no omitidos de $(Y,z]$, incluyendo $d=1$, cada $t\in S$ satisface $(t-c,d)=1$. La suma de $e(a(t-c)/d)$ sobre numeradores reducidos vale $\mu(d)$, por multiplicatividad y la suma geométrica, con $e(u)=\exp(2\pi i u)$. Cauchy da
$$
 |S|^2 G\le \sum_{d}\sum_{a\bmod d}^{*}\left|\sum_{t\in S}e(at/d)\right|^2,
 \qquad G=\sum_d 1/\varphi(d).
$$
Las frecuencias reducidas tienen separación circular al menos $z^{-2}$. La matriz de Gram de sus exponenciales en $[0,M)$ tiene diagonal M y suma absoluta fuera de diagonal por fila $O(z^2\log(2z))$, ordenando por distancia en cada sentido y usando la cota geométrica $1/(2\|u\|)$. Por la norma de Gram la derecha es a lo sumo $(M+o(M))|S|$.

Para acotar G, agrupamos los enteros $j\le z$ por el radical d de su parte formada por primos permitidos. La suma recíproca sobre las potencias positivas de los primos de d da $1/\varphi(d)$. Al liberar los exponentes de los excluidos resulta
$$
 \log z\le\sum_{j\le z}1/j\le G
 \prod_{p\le Y}(1-1/p)^{-1}
 \prod_{p\text{ omitido}}(1-1/p)^{-1}.
$$
El primer producto es $(e^\gamma+o(1))\log Y$ y $e^\gamma<2$ por $\gamma\le\sum_{j=1}^5 1/j-\log5<\log2$. El segundo es a lo sumo $\exp(1/5+o(1))\le5/4+o(1)$, pues los recíprocos cuadrados suman $o(1)$. Así
$$
 |S|/M\le (2\cdot(5/4)/200)/(49/100)+o(1)=5/196+o(1).
$$
La uniformidad proviene del mínimo de M y de que ninguna cota depende de c. En particular el criterio permite cambiar incluso la raíz de una fila a otra según la colisión observada, siempre que se fije una sola raíz por par $(q,p)$.

Por Mertens y redondeo, $\sum_q M_q=(\log(97/75)+o(1))L$. Tras las pruebas y el borrado adicional quedan más de $(1/4+1/2000)L$ incidencias. En efecto
$$
 (1-5/196)\log(97/75)-1/10000>1/4+1/2000.
$$
Para el control racional se usan tres términos de $2\sum_{j\ge0}y^{2j+1}/(2j+1)$ con $y=11/86$.

## 2. De la pérdida de unión al grafo

En cada x con b incidencias restantes hacemos $\lfloor b/3\rfloor$ ternas disjuntas. Como $3\lfloor b/3\rfloor\ge b-2$ en V, hay más de $L/6000$ ternas. Coloreamos los primos al azar e independientemente con tres colores A,B,C equiprobables. La esperanza da una partición con más de $L/27000$ ternas tricolores, por el factor $2/9$.

Representamos cada una por una arista de A a B marcada con el primo de C y la posición x. El grafo es simple porque el producto de dos primos de la franja supera L, luego su intersección tiene una sola posición posible, y en ella no se reutilizan incidencias. Por igual motivo la marca C es una coloración propia. En cada vértice los contactos son distintos.

Agrupamos aristas por $x\bmod m$. Cada grupo tiene a lo sumo $\sum_q(L/(mq)+1)<L/m$ aristas por coprimalidad y Mertens. Los grupos con menos de $L/(50000m)$ aristas suman a lo sumo $L/50000$. Quedan más de $L/100000$ aristas en grupos densos, luego más de $m/100000$ grupos densos.

En cualquiera de ellos se pueden borrar hasta $L/(100000m)$ aristas. Después podar vértices de grado inferior a $M_q/(200000m)$ cuesta como máximo $\sum_q M_q/(200000m)<L/(200000m)$ aristas. Queda un grafo no vacío. En él, con grados $d_q$, se tiene
$$
 N\le L^{0.97},\qquad d_q\ge M_q/(200000m),\qquad
 1/\min_q d_q\ll L^{-\eta}.
$$
La última desigualdad usa $0.03-1/2000=\eta$.

Además del color C, usamos dos coloraciones $\lfloor (x+t)/(2H)\rfloor$ con $t=0,H$. Dos posiciones a distancia menor que H coinciden en al menos una. En q cada color de estas particiones aparece a lo sumo $1+2H/(mq)$ veces, porque las posiciones están en una sola clase módulo mq. Dividiendo por $d_q$ la proporción es $O(L^{-\eta})$. Para una arista entrante en q hay a lo sumo dos salidas por salto absoluto prohibido, luego también la proporción de salidas prohibidas es $O(L^{-\eta})$.

## 3. Traza normalizada sin regularidad de grados

Sea $P=D^{-1/2}AD^{-1/2}$ para la matriz de adyacencia A y la diagonal D de grados del grafo podado. Usamos $k=33$, $T_j=\operatorname{tr}(P^j)$ para j par. El vector de raíces de grados tiene autovalor 1, por lo que $T_{2k}\ge1$. Hölder sobre los autovalores da
$$
 T_{2k-2}\le N^{1/k}T_{2k}^{1-1/k}\le N^{1/k}T_{2k}.
$$
La traza cuenta paseos cerrados con peso positivo igual al producto de las entradas recorridas. Acotamos para cada par de lugares la contribución con repetición.

**Color de arista.** Sea $B_c$ la restricción de P al color c, y $R=\max_{v,c}d_c(v)/d_v$. Se cumple $\sum_c B_c^2\preceq RI$. En efecto, por Cauchy
$$
 \sum_{v,c}|(B_c f)_v|^2\le
 \sum_{v,c}\frac{d_c(v)}{d_v}\sum_{u\sim_c v}\frac{|f_u|^2}{d_u}\le R\|f\|^2.
$$
Para $i+j=2k-2$, $i,j\ge0$, la contribución es
$$
 \sum_c\operatorname{tr}(B_cP^iB_cP^j)\le
 \sum_c\operatorname{tr}(B_c^2P^{2k-2})\le R T_{2k-2}.
$$
En una base ortonormal de P se mayoran los productos de potencias en valor absoluto mediante la media aritmética ponderada con pesos $i/(i+j),j/(i+j)$. La simetría de los cuadrados de entradas de $B_c$ reúne los dos términos. Esto incluye aristas consecutivas.

**Vértice.** Una repetición a distancia uno es imposible. A distancias $i,j\ge2$, $i+j=2k$, la contribución es
$$
 \sum_v (P^i)_{vv}(P^j)_{vv}
 \le\sum_v(P^2)_{vv}(P^{2k-2})_{vv}
 \le (\min d_v)^{-1} T_{2k-2}.
$$
En la medida espectral de cada v tomamos dos variables independientes, extraemos el cuadrado de cada una y aplicamos la misma media ponderada a los exponentes $i-2,j-2$. Además $(P^2)_{vv}=\sum_{u\sim v}1/(d_vd_u)$.

**Transición.** Sea $W_{uw}=\sum_v P_{uv}P_{vw}1_{\{u,v,w\text{ prohibida}\}}$. La prohibición es simétrica en u,w. Si para cada entrada en v hay a lo sumo $R'd_v$ salidas prohibidas, entonces $W\preceq R'I$. En la forma cuadrática se aplica $2|f_u f_w|/\sqrt{d_ud_w}\le f_u^2/d_u+f_w^2/d_w$ a cada término con factor $1/d_v$, y se suma primero sobre w y luego sobre v. Luego $\operatorname{tr}(WP^{2k-2})\le R'T_{2k-2}$.

Al sumar sobre los lugares, los tres tipos de fallo cuestan en conjunto
$$
 O_k(L^{-\eta}N^{1/k})T_{2k}\ll_k L^{-7/66000}T_{2k}.
$$
Sobrevive un ciclo simple de longitud exactamente 66 sin repeticiones en ninguna coloración y sin saltos prohibidos. Las tres partes A,B,C son disjuntas, lo que da los 132 primos diferentes. La congruencia y la suma telescópica dan las relaciones enteras anunciadas. Para empaquetar los ciclos, borramos solo sus 66 aristas del grupo original y repetimos la poda desde cero. El presupuesto de borrado garantiza el número indicado, y las ternas originales ya eran disjuntas en incidencias.

## 4. Descomposición de casi todas las ternas

El método de la traza permite aprovechar más ternas si se rehace la partición de primos. Fijada **cualquier** agrupación de ternas disjuntas en incidencias, se pueden organizar todas salvo $o(L)$ de sus ternas en circuitos del tipo anterior. Se mantiene la misma elección de m y de listas en toda la descomposición. Los papeles de primo principal o tercero pueden cambiar entre circuitos.

En efecto, mientras en alguna clase módulo m queden al menos $L/(m\log L)$ ternas, se elige de nuevo una partición A,B,C en esa clase que retenga al menos $2/9$ de ellas. Se poda con umbral $M_q/(10m\log L)$, de coste total menor que $L/(10m\log L)$. La cota relativa de los fallos en la traza se multiplica a lo sumo por un factor $O(\log L)$, absorbido por la potencia estricta. Retiramos solo las ternas del circuito encontrado y repetimos. Al terminar quedan menos de $L/\log L$ ternas en total. Esta parte no requiere la hipótesis sobre V.

**Consecuencia sin criba en la franja completa.** Si se conservan todos los primos hasta $L^{0.99}$, la misma descomposición vale con $\eta=19/2000$, $k=105$ y longitud 210, pues $0.99/105<19/2000=1-0.99-1/2000$. Se modifica H y el tamaño de las listas según esa nueva $\eta$. Si falla OneEighth, formando en cada posición tantas ternas disjuntas como sea posible, el número de ternas que participan en estos circuitos supera
$$
 0.0092 L,\qquad
 \frac{\log(33/25)-1/4}{3}>0.0092.
$$
Se aplica la cuenta de §2 antes de la partición aleatoria y se absorbe el resto $o(L)$. En comparación, para residuos uniformes independientes el número esperado de **todas** las ternas, incluso solapadas, es
$$
 L\sum_{q<r<s}\frac1{qrs}
 \le \frac L6\left(\sum_q\frac1q\right)^3
 <0.0036 L
$$
para L grande. El primer umbral excede en más de un factor 2,5 esta última cota. Es una comparación con la esperanza, sin afirmación de concentración para residuos aleatorios ni cota superior para elecciones adversarias.

## 5. Comprobación y límite

El programa verificar.py usa aritmética entera o racional en las decisiones. La ejecución normal dio CONTROL_OK y código 0, también con Python optimizado. El modo --self-test endurece a la mitad la cota de color propio en la misma rutina. En la estrella de cuatro vértices da VIOLATION con cociente 2/3 frente a 1/2 y código 10. La ejecución normal mediante packet_gate run tardó menos de un segundo con límite de 2 GB.

* Se recorrieron los 41 grafos simples etiquetados sin aislados de cuatro vértices para longitudes 4, 6 y 8, enumerando paseos. Se probaron un color propio, otro con repeticiones y una transición dirigida por entrada. Para la transición dirigida del control también hay una sola entrada por salida, de modo que la misma cota cuadrática vale por simetrización.
* Se comprobaron los 210 sistemas de residuos para 2,3,5,7 en seis longitudes, la identidad de Ramanujan y la cota finita de separación. Se probaron 7064 combinaciones de filas, clases y anchos para las dos particiones desplazadas.
* Para $L=10^8$ se construyó un ciclo con 132 primos de la franja, 32 pares gemelos y un par de diferencia 64 en las filas principales. Los saltos alternan signos y se cierran. Este ejemplo solo comprueba las ternas y la relación entera. No cumple la separación asintótica ni refuta OneEighth.

La prueba no excluye los circuitos exigidos. La identidad telescópica sola permite ejemplos y aún falta aprovechar que las mismas clases deben realizar muchos circuitos simultáneamente. No se obtiene una cota nueva del límite superior, ni la anulación o el orden de εₙ. El control de ejecución es local, sin auditoría del proyecto, lean_gate ni revisión entre familias.
