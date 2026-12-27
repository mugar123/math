# Variante elemental de la obstrucción multiplicativa

Se usa el mismo $Q$, $K=L/Q$ y las mismas dos franjas que en [RESULTADOS.md](RESULTADOS.md). Aquí no se usan las cotas de Iwaniec o Buchstab. El corte en las valuaciones es más bajo, pero la regla puede cometer errores y la estimación vale en cada progresión por separado.

Fijamos $a\in\mathbb Z$ arbitrario, $M\le K^{1/10}$ entero positivo e $y=K^{1/40}$. Una regla define $A\subset[1,L]$ en función de

$$m\bmod M,\qquad (v_\ell(|m-a|))_{\ell\text{ primo},\ \ell\le y}.$$

Las dependencias son arbitrarias. En $m=a$ se permite una decisión aparte. Para cada primo $Q<q\le 2Q$ y cada clase de ese paso, escribiendo $S=\{1\le m\le L:m\equiv b_q\pmod q\}$, se tiene uniformemente para $K$ suficientemente grande

$$\left|\frac{|A\cap S|}{|S|}-\frac{|A|}L\right|<10^{-6}. \tag{1}$$

Por tanto una regla de densidad a lo sumo $0.13$ deja fuera más del $86\%$ de cada progresión. Sumando las incidencias y aplicando Cauchy como en la sección 3 del informe, quedan fuera $\gg K^2$ puntos distintos de $V$. La sección 3.1 da además $\gg K(Q/\log Q)^{0.59696}$ puntos omitidos si se usan los teoremas de combinatoria aditiva allí indicados. En OneEighth, $y=L^{1/160}$, $M\le L^{1/40}$ y la última cota es $\gg L^{0.69772}/(\log L)^{0.59696}$.

## 1. Sustituir exponentes por indicadores

Sea $H=(\log K)^{1/2}$. Para cada primo $\ell\le H$ tomamos el mínimo exponente positivo $b_\ell$ con $\ell^{b_\ell}>H$. El producto

$$M_0=M\prod_{\ell\le H}\ell^{b_\ell}\le K^{1/10+o(1)}$$

es múltiplo de $M$. Para estos primos, la clase módulo $M_0$ determina las valuaciones salvo cuando $\ell^{b_\ell}\mid m-a$. Para $H<\ell\le y$ basta saber si $\ell\mid m-a$ salvo cuando $\ell^2\mid m-a$.

En lo que sigue la esperanza se toma uniformemente en $[1,L]$ o en $S$. Ambos recorridos son progresiones de longitud $N\gg K$, con paso 1 o $q$. Como $q>y$ y $q>M$, cada condición de congruencia en los módulos utilizados tiene la probabilidad recíproca correspondiente con error a lo sumo $1/N$. Las excepciones anteriores tienen probabilidad total

$$\le\frac{\pi(H)}{H}+\sum_{\ell>H}\ell^{-2}+O(y/K)=o(1).$$

Basta la cota elemental $\pi(H)\ll H/\log H$. Esto incluye la posible posición $m=a$. Podemos así sustituir la regla original, con error $o(1)$ en cada esperanza, por una función $f$ con valores en $[0,1]$ de $m\bmod M_0$ y del subconjunto de primos de $(H,y]$ que dividen $m-a$.

## 2. Franjas y truncación

Sea $y_i=y^{2^{-i}}$, y dividamos los primos restantes en los bloques no vacíos

$$B_i=\{\ell:\max(H,\sqrt{y_i})<\ell\le y_i\},\qquad J_i=16+i.$$

Hay $O(\log\log K)$ índices. Para todo $K$ suficientemente grande,

$$\sum_{\ell\in B_i}1/\ell\le 7/10.$$

Esto sigue de la suma de Mertens entre $\sqrt{y_i}$ e $y_i$, que tiende a $\log2<7/10$ uniformemente para $y_i>H\to\infty$.

Fijada una posición, sea $T_i\subset B_i$ el conjunto de divisores presentes y sea $w_i=|T_i|$. La evaluación de $f$ en la coordenada $T_i$ equivale, por inclusión-exclusión, al operador

$$\sum_{S_i\subseteq T_i}\ \sum_{U_i\subseteq S_i}(-1)^{|S_i|-|U_i|}\operatorname{ev}_{U_i}.$$

En esta fórmula $\operatorname{ev}_{U_i}$ significa evaluar en el conjunto $U_i$ sustituyendo solo la coordenada $i$. Conservamos los sumandos con $|S_i|\le J_i$. Si $w_i\le J_i$ no hay error. Para $w_i>J_i$ el operador truncado difiere de la evaluación, en norma de funciones acotadas, a lo sumo en

$$1+\sum_{r=0}^{J_i}\binom{w_i}r2^r\le 2\cdot3^{J_i}\binom{w_i}{J_i}=:E_i.$$

Se usa $\binom wr\le\binom wJ\binom Jr$ para $r\le J\le w$. Esta cota $E_i$ también sirve si $w_i\le J_i$, tomando cero para el binomial cuando $w_i<J_i$. Los operadores de coordenadas diferentes conmutan. Al expandir el producto de las evaluaciones más sus diferencias, el error absoluto total queda acotado por

$$\prod_i(1+E_i)-1.$$

## 3. Control simultáneo de los términos

Todas las expansiones que se necesitan tienen $K^{34/40+o(1)}$ como cota superior para su número de términos, incluidos los factores absolutos $2^{J_i}$ o $2\cdot3^{J_i}$. En efecto, cada bloque da a lo sumo $(J_i+1)y_i^{J_i}$ subconjuntos, y

$$\prod_i y_i^{J_i}\le y^{\sum_{i\ge0}(16+i)/2^i}=y^{34}.$$

Los demás factores cuestan $\exp(O((\log\log K)^2))=K^{o(1)}$.

Para acotar la esperanza del error, cada $\binom{w_i}{J_i}$ se expande como suma de indicadores de divisibilidad simultánea. El producto de los primos elegidos, $d$, impone la única congruencia $m\equiv a\pmod d$. Sustituir su probabilidad por $1/d$ cuesta en total $O(K^{34/40+o(1)}/N)=o(1)$. La suma principal sobre subconjuntos de tamaño $J_i$ de los productos recíprocos es a lo sumo $(7/10)^{J_i}/J_i!$. Por ello

$$\mathbb E\left(\prod_i(1+E_i)-1\right)
\le\exp\left(2\sum_{j\ge16}\frac{(21/10)^j}{j!}\right)-1+o(1)
<10^{-7}+o(1).$$

Para verificar la última desigualdad basta acotar la serie por su primer término dividido por $1-21/170$ y usar $\exp(t)\le1/(1-t)$ para $0\le t<1$.

Finalmente, cada término de la función truncada es el producto de un indicador de congruencia $m\equiv a\pmod d$ y una función acotada de $m\bmod M_0$, contando aparte los signos. Por el teorema chino del resto hay a lo sumo $M_0$ clases compatibles módulo $\operatorname{mcm}(d,M_0)$ por término. El paso $q$ es coprimo con este módulo. Al pasar a la media en un periodo completo, el coste por término es a lo sumo $M_0/N$. El coste agregado es

$$O(K^{34/40+1/10-1+o(1)})=o(1).$$

La media periódica es la misma en ambos recorridos. Al comparar ambas esperanzas se cometen dos errores inferiores a $10^{-7}+o(1)$, además de los términos $o(1)$ anteriores. Esto demuestra (1).
