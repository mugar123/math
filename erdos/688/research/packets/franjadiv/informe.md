# B-140 · Uniformidad de sumas de divisores sin factores pequeños

Codex-Orca, franjadiv. Prueba escrita de autor, pendiente de revisión independiente. Fuente T en todo el informe es J. Teräväinen, arXiv:2610.03707v2, 22 de octubre de 2026, copia local /workspace/scratch/round3/global/uniform.txt (líneas 1–11). Las líneas se cuentan desde 1, incluidos los blancos. Se toman como teoremas externos los resultados de T detallados abajo, incluida la parte geométrica de una demostración. No se presupone ningún resultado de los borradores del proyecto.

## Enunciado y escala de pérdidas

Fijemos $s\ge2$ entero, $A>0$, $\delta>0$, $K\ge0$, $0<c\le C$. En cualquier intervalo entero $I\subset[1,CN]$ de longitud $H\ge cN$, supongamos que
$$
 f(m)=\sum_{d\mid m}c_d,\quad |f(m)|\le K\ (m\in I),\quad |c_d|\le1,\qquad
 c_d\ne0\ \Longrightarrow\ d\le N^{1-\delta},\quad p\mid d\Rightarrow p>N^\delta
$$
(donde la última condición se refiere a primos divisores de los índices con coeficiente no nulo). Entonces, uniformemente para $N$ suficientemente grande en función de los parámetros fijos,
$$
 \left\|f-\mu\right\|_{U^s(I)}\le(\log N)^{-A},\qquad \mu=\sum_d c_d/d .
$$
Se usa la extensión por cero y la raíz de orden $2^s$ de la suma de productos sobre cubos enteros, conjugando los vértices impares, dividida por la misma norma de $1_I$ (T 50–65). El caso $\delta\ge1/2$ solo admite a lo sumo $d=1$ y es inmediato. Supongamos $0<\delta<1/2$.

Escribo $Z$ para una cota que puede aumentar de una aparición a otra, de la forma $\exp((\log\log N)^B)$ con $B$ fijo suficientemente grande. Una cantidad de esta clase es $N^{o(1)}$. Las dimensiones estarán acotadas por $D\le(\log\log N)^{O(1)}$, $D\ge2$. Productos de hasta $D^{O_s(1)}$ cotas comunes $Z$, y potencias $Z^{(D+2)^{O_s(1)}}$, siguen en la clase. El número de rondas de aumento de $B$ estará acotado en función de $s$. En particular, cuando se trate una lista de hasta $D$ caracteres, las estimaciones se hacen en paralelo con una misma cota, sin iterar $D$ pérdidas sucesivas.

Si $P\subset I$ es una progresión de paso $q\le N^\delta$, cada $d$ del soporte es coprimo con $q$. En cada bloque de $d$ posiciones hay un múltiplo y en el resto a lo sumo uno. Así
$$
 \left|\sum_{m\in P}(f(m)-\mu)\right|\le N^{1-\delta}. \tag{1}
$$
Aplicándolo a $I$ obtenemos $|\mu|\le K+1$ eventualmente. El peso
$w=(f-\mu)/(2K+2)$ es 1-acotado y es en $I$ una suma de tipo I con coeficientes $b_d=(c_d-1_{d=1}\mu)/(2K+2)$ de módulo a lo sumo uno. Esta fórmula define su extensión aritmética para usar la convolución. En T, definición 4.1(i), líneas 737–752 y 321–341, se pide soporte hasta $A_I$, suma de cuadrados hasta $Y$ a lo sumo $\tau^{-1}Y$ para $Y\ge1$ y variación total del segundo factor por clases de algún módulo $\le\tau^{-1}$ a lo sumo $\tau^{-1}$. Aquí $A_I=N^{1-\delta}$, segundo factor constante 1, módulo 1, variación 1, para todo $0<\tau<1$.

## Entradas de T

Uso las convenciones de T, definiciones 3.1–3.7 y 3.11 (354–428, 583–587). El grupo nilpotente $G$ es conexo y simplemente conexo, con red cocompacta $\Gamma$, filtración racional conexa $G_0=G_1=G,\ G_{r+1}=1$, $[G_i,G_j]\subset G_{i+j}$, donde $r=s-1$. Se usa la base de Mal’cev adaptada con constantes de estructura racionales de altura acotada por la complejidad, métrica invariante a derecha y norma Lipschitz que incluye el supremo. Un polinomio toma diferencias multiplicativas de orden $j$ en $G_j$. El paso $l$ corresponde a la serie central inferior $G^{(j)}$. Un carácter horizontal es un homomorfismo continuo real entero en la red, con altura máxima de sus coordenadas duales. Un nilcarácter vertical satisface $F(hx)=e(\xi(h))F(x)$ para $h\in G^{(l)}$, siendo $e(t)=\exp(2\pi i t)$ y $\xi$ un homomorfismo real entero en la red de ese grupo, con tamaño dado por la seminorma Lipschitz de su exponencial en el toro central, con distancia ambiente. Para una fase real $p$, la norma $C^\infty(J)$ es el máximo de $|J|^j\|\Delta^jp(n)\|_{\mathbb R/\mathbb Z}$ sobre $n\in J$, $0\le j\le r$ (T 274–290).

1. **Inversión, lema 3.9, 465–488.** Para orden $s\ge2$, intervalo finito no vacío y función 1-acotada de norma al menos $0<\lambda\le1/2$, existe un test $F(g(m)\Gamma)$ con $g$ polinómico, $|F|\le1$, grado y paso $\le r$, dimensión $\le D$, complejidad y norma Lipschitz $\le M$, correlación media en módulo $\ge\rho$. Para una constante $a_s$ valen $2\le D\le\log(2/\lambda)^{a_s}$ y $2\le M,\ \max(M,\rho^{-1})\le\exp(\log(2/\lambda)^{a_s})$.
2. **Reducción vertical, lema 3.10, 494–523.** En ese tipo de variedad de paso $1\le l\le r$, con $D,M\ge2$, test como arriba y correlación media $\ge\rho$, $0<\rho\le1/2$, con cualquier peso 1-acotado en un intervalo finito no vacío, hay un cociente de grado $\le r$, dimensión $\le D$, complejidad y nueva norma Lipschitz $\le Q\le(M/\rho)^{D^{O_s(1)}}$, test 1-acotado con polinomio proyectado y correlación $\ge\rho/Q$. O baja el paso, o se conserva el paso con $\dim G^{(l)}=1$ y el nuevo test es un nilcarácter vertical de frecuencia no nula de tamaño $\le Q$.
3. **Equidistribución, teorema 3.13 y conclusión intermedia de su prueba, 671–697, 700–730.** Para un polinomio en una variable, grado $\le r$, paso $l\ge1$, dimensión $\le D$, complejidad $\le M$, $D,M\ge2$, y nilcarácter vertical 1-acotado de norma Lipschitz $\le M$, frecuencia no nula de tamaño $\le M/\tau$, si la media del test en un intervalo $J$ de longitud $\ge2$ tiene módulo $\ge\tau$, $0<\tau<1/10$, entonces o $|J|\le Q=(M/\tau)^{D^{O_s(1)}}$ o hay una lista independiente no vacía de hasta $D$ caracteres horizontales $\eta$ con $|\eta|,\|\eta\circ g\|_{C^\infty(J)}\le Q$. La frecuencia anula los conmutadores de longitud $l$ del núcleo común. En dimensión central final uno ese núcleo tiene paso $\le l-1$, pues el carácter real vertical es inyectivo allí. La lista se lee antes de la factorización en 707–719.
4. **Factorización, lema 3.12, 588–612.** Para $g$ polinómico de grado filtrado $\le r$, dimensión $\le D$, complejidad $\le M$, $D,M,Q\ge2$, y una lista horizontal independiente no vacía de altura y norma de composición $\le Q$ como en 3 sobre un intervalo entero no vacío, el núcleo común $L$ es conexo y $R$-racional, $R=(MQ)^{D^{O_s(1)}}$. Hay $g=\epsilon h\gamma$ en el intervalo, con polinomios, $h$ en $L$ con filtración inducida, $\gamma(n)$ de alguna potencia positiva $\le R$ en $\Gamma$, $\gamma(n)\Gamma$ periódica de período $\le R$, y $d_G(\epsilon(n),1)\le R$, $d_G(\epsilon(n),\epsilon(n-1))\le R/|J|$. El cociente de $L$ por su intersección con la red tiene complejidad $\le R$, grado $\le r$ y dimensión $\le D$. Racionalidad del subgrupo significa una base de su álgebra de Lie de alturas racionales $\le R$ en la base ambiente.
5. **Restricción geométrica, T 2843–2902, en particular (7.13).** Usamos esta parte separable de la prueba de 7.1. Con los datos de 4, cota común $B_0\ge\max(2,M,R)$, $F$ 1-acotada de norma Lipschitz $\le B_0$, $u$ a distancia $\le B_0$ de la identidad y $v$ un elemento $B_0$-racional, el test $h\mapsto F(uhv\Gamma)$ sobre $L$ desciende a la red $L\cap v\Gamma v^{-1}$ con complejidad y norma Lipschitz $\le B_0^{(D+2)^{O_s(1)}}$, grado $\le r$, dimensión $\le D$ y filtración inducida. En efecto, T reduce $v$ por la derecha a un representante de coordenadas acotadas por uno con racionalidad controlada (2847–2852), sin cambiar la red conjugada. Transporta una base adaptada del subgrupo conjugado $v^{-1}Lv$ con su red ambiente (2865–2879), y controla la traslación izquierda por $uv$ y la restricción (2880–2899). Aquí incluso $v^{-1}Lv=L$ por ser núcleo común, y cada $G_i$ es normal. El test está bien definido porque $\lambda v\Gamma=v\Gamma$ para $\lambda$ de la nueva red. Estos son los únicos datos geométricos de ese argumento. No se aplica el enunciado aritmético de 7.1, que exige otros intervalos y pesos.

## Inicio del descenso

Un fallo del enunciado da por la entrada 1 con $\lambda=(\log N)^{-A}/(2K+2)$, aplicada a $w$ sobre $I$, una correlación
$$
 \left|\sum_{m\in P} w(m)F(g(m)\Gamma)\right|\ge N/Z, \qquad P\subset I\ \text{progresión}, \tag{2}
$$
inicialmente $P=I$, con los límites de dimensión indicados y $M\le Z$. En adelante se mantienen estos límites y $|F|\le1$. Si el paso es cero el test es constante. Toda progresión en (2) tiene longitud $\ge N/Z$ y por ello paso $\le CN/(|P|-1)\le Z<N^\delta$, de modo que (1) excluye ese caso.

Para paso positivo se aplica la entrada 2 al peso $w1_P$ sobre **todo** $I$, con $\rho$ igual al menor de $1/2$ y la cota inferior de (2) dividida por $H$. Es 1-acotado y $\rho^{-1}\le Z$. Si baja el paso se reinicia (2). En la otra rama renombramos los datos del cociente, manteniendo (2) con una cota $Z$ mayor. Ya tenemos $\dim G^{(l)}=1$ y frecuencia no nula de tamaño $\le Z$.

El argumento siguiente desarrolla el caso necesario de la proposición 4.3 de T (890–916). Esa proposición exige $2\le H\le X$ en $(X,X+H]$ y ofrece la alternativa $H\le (M\log X/\tau)^{D^{O_s(1)}}A_I$, imposible aquí cuando $X\asymp N$ y $\tau^{-1}\le Z$. Para cubrir también intervalos que empiezan cerca de uno, deducimos directamente la conclusión de los ingredientes anteriores. Esto explicita el paso de las dilataciones a los caracteres globales.

## Dos estimaciones escalares

Aquí y en adelante $\|x\|$ indica distancia al entero más próximo. Sea $Y\ge N^\kappa$ con $\kappa>0$ fijo y $Y\ll N$. Para $0<E\le N^{-\kappa'}$ con $\kappa'>0$ fijo, si $\|h\alpha\|\le E$ para al menos $Y/Z$ enteros $1\le h\le Y$, existe $1\le b\le Z$ con $\|b\alpha\|\le ZE/Y$. En efecto, dos soluciones consecutivas tienen diferencia $b\le 2Z$ para $N$ grande. Sea $\beta=\|b\alpha\|\le2E$. Si es positiva, en cada clase módulo $b$ los valores levantados forman una progresión de paso absoluto $\beta$, que toca $O(1+Y\beta/b)$ intervalos de radio $E$ alrededor de enteros, con $O(1+E/\beta)$ visitas por intervalo. Sumando, $O(b+Y\beta+YE)=o(Y/Z)$ y queda $O(bE/\beta)$, lo que prueba la cota. Para $\beta=0$ es inmediata.

Para $j\ge1$ fijo y un polinomio real $p$ de grado $\le j$ con coeficiente $\theta$ en grado $j$ se siguen dos consecuencias, con multiplicador entero positivo $b\le Z$ en cada una.

* Si $\|p(n)\|\le E$ para al menos $Y/Z$ enteros de un intervalo de longitud $\le Y$, entonces $\|b\theta\|\le ZE/Y^j$.
* Si en un intervalo de longitud $\le Y$ se tiene $|\sum e(p(n))|\ge Y/Z$, entonces $\|b\theta\|\le Z/Y^j$.

Para la primera con $j=1$ réstese la primera solución a las demás y úsese el recuento anterior con $2E$. Para la segunda con $j=1$, la suma geométrica tiene módulo $\le1/(2\|\theta\|)$ salvo frecuencia entera, que ya sirve. Para $j>1$, en la primera afirmación las parejas ordenadas con diferencia positiva son $\gg Y^2/Z^2$. Hay por tanto $\ge Y/Z'$ diferencias positivas $h$ con $\ge Y/Z'$ parejas cada una, para $Z'$ suficientemente grande en la clase (cada diferencia admite a lo sumo $Y$ parejas). En la segunda, al cuadrar el módulo, la diagonal es $\le Y$ y los demás términos se agrupan como dos veces la parte real de las sumas de $e(p(n+h)-p(n))$ sobre las intersecciones, para $h>0$. Por el mismo argumento hay $\ge Y/Z'$ diferencias con suma de módulo $\ge Y/Z'$. En ambos casos se aplica la inducción a $p(n+h)-p(n)$, de coeficiente superior $jh\theta$, con error $2E$ en el primer caso. Por palomar se fija un mismo multiplicador $b_0\le Z$ para $\ge Y/Z$ diferencias, con
$$
 \|h b_0 j\theta\|\le Z E_*/Y^{j-1},
 \qquad E_*=E\ \text{o}\ 1
$$
respectivamente. El lado derecho es menor que una potencia negativa fija de $N$, así que el recuento inicial da el factor adicional $1/Y$ y se absorben $b_0,j$ en el multiplicador. En todas estas inducciones se permite disminuir los exponentes positivos fijos de los márgenes de potencia.

## Extracción de las progresiones dilatadas

Por la convolución y (2), particionando $d$ en $O(\log N)$ bloques $(U,2U]$ con $U=1/2,1,2,\ldots$ diádico, hay un bloque con
$$
 \sum_{U<d\le2U,\ b_d\ne0}
 \left|\sum_{b\in P_d} F(g(db)\Gamma)\right|\ge N/Z,
 \qquad P_d=\{b\in\mathbb N:db\in P\}.
$$
Aquí $U\le N^{1-\delta}$. Cada $P_d$ es vacío o una progresión, por resolución de una congruencia lineal en un intervalo, y tiene a lo sumo $CN/U+1$ puntos. Hay a lo sumo $2U$ índices. Descartando las sumas de módulo menor que $N/(4UZ)$ perdemos a lo sumo la mitad. Quedan $\ge U/Z$ índices y para cada uno, con $Y=N/U$, se tiene
$$
 P_d=t_d+q_d[L_d],\qquad Y/Z\le L_d\ll Y,\quad
 1\le q_d\le Z,\quad |t_d|\le ZY,\quad
 \left|\mathbb E_{n\in[L_d]} F(g(d(t_d+q_dn))\Gamma)\right|\ge1/Z. \tag{3}
$$
En efecto $Y\ge N^\delta$, por lo que $L_d\ge2$ y el paso está acotado por $CN/(d(L_d-1))$. Si el bloque contiene un índice $d>1$ del soporte, entonces $U>N^\delta/2$. La única otra posibilidad es el bloque de $d=1$. Este detalle permite aplicar las estimaciones escalares en la variable $d$ sin un régimen intermedio.

## Paso no abeliano y caracteres horizontales

Sea $l\ge2$. En (3) la composición afín de $g$ es polinómica porque las diferencias de incremento $h$ se convierten en diferencias de incremento $dq_d h$. Aplicamos la entrada 3 con $J=[L_d]$, $M\le Z$ ampliado para cubrir la frecuencia, y $\tau\le1/20$ igual a la mitad de una cota inferior común de (3), reduciéndola si hace falta. Se cumple $\tau^{-1}\le Z$, por lo que $L_d>Q$. Para cada $d$ obtenemos una lista independiente con núcleo común de paso menor. Las coordenadas duales son enteras ya que $\exp X_i\in\Gamma$. Hay como máximo $(2\lfloor Q\rfloor+2)^{D^2+D}\le Z$ listas ordenadas posibles. Fijamos una que ocurra para $\ge U/Z$ índices, todos en el mismo bloque.

Para cada $\eta$ de esta lista escribamos $p(m)=\eta(g(m))=\sum_{j=0}^r\theta_jm^j$. Es polinomio real porque la diferencia de orden $r+1$ es cero, y la expansión en binomiales por diferencias sucesivas vale en todos los enteros por la recurrencia. Sea $p_d(n)=p(d(t_d+q_dn))$. La cota $C^\infty$ da
$$
 p_d(n)=\sum_{i=0}^r (z_i+e_i)\binom{n-1}{i},\qquad
 z_i\in\mathbb Z,\quad |e_i|\le Z/Y^i,
$$
tomando las diferencias en $1$. Sustituimos $n=(x-t_d)/q_d$. Al multiplicar por $a_d=r!\,q_d^r$ la parte con $z_i$ tiene coeficientes enteros. En grado $j\ge1$ la parte de error tiene coeficiente de módulo $\le Z/Y^j$, porque cada término $i\ge j$ aporta a lo sumo $O_r(a_d |e_i|(1+|t_d|+r)^{i-j})$. El polinomio de la izquierda es ahora $p(dx)$ antes de multiplicar. Por tanto
$$
 \|a_d d^j\theta_j\|\le Z/Y^j,\qquad 1\le j\le r.
$$
Fijamos $a_d=a\le Z$ para $\ge U/Z$ índices por palomar. Si $d=1$ es el único índice del bloque, ya tenemos $\|a\theta_j\|\le Z/N^j$. En otro caso aplicamos la primera estimación escalar al polinomio $a\theta_j x^j$ en la variable $d$, longitud de referencia $2U$, error $Z/Y^j\le N^{-\delta/2}$. Se obtiene para cada $j$ un multiplicador $\le Z$ que, incorporando $a$, deja error $\le Z/(UY)^j=Z/N^j$ (absorbiendo constantes). Multiplicando los $r$ multiplicadores obtenemos un solo $b_\eta\le Z$ con
$$
 \|b_\eta\theta_j\|\le Z/N^j\qquad(1\le j\le r).
$$
Restar los monomios de coeficientes enteros no cambia las diferencias módulo uno. Para $m\in I$, la diferencia de orden $i\ge1$ de $m^j$ es cero si $j<i$ y $O_{r,C}(N^{j-i})$ en otro caso. Así $\|b_\eta\eta\circ g\|_{C^\infty(I)}\le Z$ (orden cero trivial), y $|b_\eta\eta|\le Z$. Las multiplicaciones conservan independencia y núcleos **reales**. Esto prueba directamente la conclusión horizontal usada en T (4.15), líneas 868–886, sin invocar la concatenación escalar citada allí.

Aplicamos la entrada 4 sobre $I$ a la lista escalada. Su núcleo $L$ tiene paso $\le l-1$. Tomemos $B_0\le Z$ mayor o igual que $2,M,R$ y que $H$ dividido por el módulo de la suma en (2). Retomamos (2) con el peso completo. Dividimos $I$ en intervalos consecutivos de longitud $\lfloor H/(100B_0^4)\rfloor$ salvo el último y cortamos $P$ por ellos y por las clases del período de $\gamma\Gamma$. Son $O(B_0^5)$ progresiones, pues $H/B_0^4\to\infty$. En cada pieza no vacía fijamos $m_0$ y sustituimos el test por
$$
 F(\epsilon(m_0)h(m)\gamma(m_0)\Gamma).
$$
La clase derecha de $\gamma$ es constante y la invariancia a derecha da un error puntual $\le M R/(100B_0^4)\le1/(100B_0^2)$. El peso está acotado por uno. Una pieza conserva por tanto módulo $\gg H/B_0^6$. En la entrada 5, $u=\epsilon(m_0)$ y $v=\gamma(m_0)$ cumplen las cotas por 4, el polinomio $h$ lleva la filtración inducida y la norma Lipschitz y complejidad resultantes son $\le Z$. Se ha recuperado (2) con paso estrictamente menor.

## El toro y el orden dos

Si $l=1$, la rama no nula de 2 deja $G=G^{(1)}$ de dimensión uno. En coordenadas de su base de Mal’cev, $G/\Gamma=\mathbb R/\mathbb Z$ y $\xi(x)=kx$ con $k\in\mathbb Z\setminus\{0\}$. Tomando el punto base en la identidad de la relación vertical se obtiene $F(g(m)\Gamma)=F(\Gamma)e(p(m))$, $p=\xi\circ g$ polinomio real de grado $\le r$, por el mismo argumento de diferencias (véase también T 2732–2741). El factor constante tiene módulo en $(0,1]$ por (2) y puede suprimirse. El carácter vertical ya es horizontal. Damos un cierre elemental para esta rama.

Supongamos que en una progresión $P\subset I$ se cumple $|\sum_P w(m)e(p(m))|\ge N/Z$. Si el grado es cero contradice (1) como antes. Si es $j\ge1$ con coeficiente superior $\theta$, repetimos (3) con el test $e(p)$, sin necesitar ahora ninguna variedad. En la variable $n$ el coeficiente superior es $\theta d^j q_d^j$. La segunda estimación escalar con longitud $L_d\ge Y/Z$ da
$$
 \|b_d' q_d^j d^j\theta\|\le Z/Y^j,\qquad 1\le b_d'\le Z .
$$
Por palomar fijamos $b_d'q_d^j$ en al menos $U/Z$ índices. La primera estimación escalar en $d$, o la lectura directa si $d=1$, da $\|b\theta\|\le Z/N^j$ para algún $1\le b\le Z$ exactamente como en el paso anterior.

Escribimos $\theta=a/b+\sigma$, $a$ entero, $|\sigma|\le Z/N^j$. Cortamos $P$ por clases módulo $b$, donde $e(am^j/b)$ es constante. Sobre $[1,CN]$ la fase $e(\sigma m^j)$ tiene variación total $\le 2\pi|\sigma|(CN)^j\le Z$, por monotonía de $m^j$ y la desigualdad $|e(x)-e(y)|\le2\pi|x-y|$. En cada clase, si $S_i$ son las sumas parciales del peso por $e(p(m)-\theta m^j)$ y $v_i$ los valores del factor de variación acotada, la suma con ese factor es $S_t v_t+\sum_{i<t}S_i(v_i-v_{i+1})$. Así alguna clase y algún prefijo conservan módulo $\ge N/Z$ para el polinomio sin su término superior. Ese prefijo es otra progresión dentro de $I$. En a lo sumo $r$ pasos se llega al grado cero, imposible.

En particular para $s=2$ la inversión tiene paso a lo sumo uno. O el test es constante, o la reducción vertical baja a constante o deja precisamente el toro anterior, con grado a lo sumo uno. En este último caso la estimación local es solo la suma geométrica, y tras eliminar la frecuencia lineal queda (1). En órdenes mayores el descenso no abeliano se repite a lo sumo $s-2$ veces antes de llegar al paso uno o cero. Todas las pérdidas caben en la clase $Z$, y $N/Z>N^{1-\delta}$ eventualmente. Queda demostrado el enunciado.

## Aplicación y alcance

En la banda de control-0837, sea $N=\lfloor n^{C_0}\rfloor$, $0<u<v$, $(k-1)v<C_0<ku$ con $k\ge2$ fijo. Para todo $m\in[1,CN]$ no pueden dividirlo $k$ primos distintos de $(n^u,n^v]$ pues su producto excede $n^{ku}>CN$ eventualmente. El indicador de evitación tiene por tanto $c_1=1$ y $c_d=(-1)^j$ para productos de $1\le j<k$ primos distintos de la banda, cero en los demás casos. Es exactamente la expansión del producto de los factores $1-1_{p\mid m}$ en ese intervalo. Basta
$$
 0<\delta<\min\{u/C_0,\ 1-(k-1)v/C_0\}
$$
para cumplir las dos condiciones de soporte incluso con el redondeo de $N$, y $K=1$. La paridad de $k$ no interviene en la uniformidad. El centro es la suma truncada exacta de recíprocos con signo. Si se usa la media empírica en $I$, (1) da una diferencia $O(N^{-\delta})$ y basta aplicar el resultado con $A+1$ y la desigualdad triangular de la norma (T 60–65, $s\ge2$). No se sustituye el centro por un límite con error logarítmico no controlado. La transferencia multilineal, la optimización y las preguntas originales de Erdős quedan fuera de esta prueba.

## Control reproducible

Desde esta carpeta, ejecutar `python3 verificar.py`. Para $N=4^7$, $\delta=1/7$, $k=4$ y primos $7,11,13,17$, se compara la expansión por múltiplos con el indicador directo en cada entero de $[1,N]$. Para cada paso $q=1,\ldots,4$, origen $a=1,\ldots,32$ y longitud $1,2,3,7,31,99,511,L_{\max}-1,L_{\max}$ con $L_{\max}=1+\lfloor(N-a)/q\rfloor$, se comprueban el error estricto menor que uno para cada divisor y la cota agregada con el número de términos. Se agotaron 17 280 recuentos con margen mínimo $1/17$, salida CONTROL_OK y código 0. El control de referencia usa $d=7,a=q=2,L=40$. Con `python3 verificar.py --self-test` se cambia a $d=2$ en el mismo comprobador, retirando deliberadamente la coprimalidad. Se obtienen 40 múltiplos frente a 20 esperados, VIOLATION: y código 10. Ambas modalidades se ejecutaron también con las comprobaciones implícitas de Python desactivadas mediante la opción -O. El control finito solo comprueba la descomposición y los recuentos, sin certificar estimaciones asintóticas, teoremas externos ni resultados en Lean.
