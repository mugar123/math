# B-95 · Dilataciones y centros por intervalos de primos altos

Codex-dilataciones, 26 de diciembre de 2026. Argumento escrito para revisión. El coste se cobra en la asignación original.

## 1. Resultado

En $[1,n]$ se fija una clase $a_p$ por primo admisible, $D_{\rm tot}$ cuenta aciertos y $W=\sum_x(D_{\rm tot}(x)-1)_+$. Basta incluir las dos franjas
$$
 P=(n^{0.37},n^{0.40}],\qquad \mathcal Q=(n^\alpha,n^\beta],\qquad
 2/3<\alpha<\beta<1.
$$
Se sobreentiende la restricción a primos. Fijemos
$$
 0<\delta<\min(3\alpha-2,(1-\beta)/3),\qquad M=\lceil n^\delta\rceil .
$$
Partimos cada bloque diádico $(Q,2Q]$ que toca $\mathcal Q$ en $M$ intervalos de igual longitud, recortando al final. En **cada intervalo** se pueden elegir hasta $b$ enteros de $[1,n]$, con $b$ fijo. Cada primo $q$ puede usar cualquiera de éstos como centro $C$, es decir, $a_q\equiv C\bmod q$. Se pueden ignorar cuantos primos se quiera. Sea $m$ la suma de $1/q$ de los que se conservan y cumplen la condición.

**Propuesta.** Uniformemente en todas las clases, centros y selecciones, incluso elegidos con todos los datos,
$$
 \boxed{\qquad m\ \ll_{\alpha,\beta,b,\delta}\ (W/n)^{1/3}+o(1).\qquad} \tag{1}
$$
Por ejemplo sirven $\alpha=0.70,\ \beta=0.85,\ \delta=0.04$. Se permiten centros repetidos, diferencias con muchos factores primos y un número polinómico de centros distintos en total. En particular, si $c\to1/e$ y hay $o(n)$ huecos, **la masa que se puede retener es $o(1)$**. En efecto, por Mertens para primos y el redondeo de una posición por clase, la capacidad dividida por $n$ es $\log(1/c)+o(1)=1+o(1)$, y al restar la proporción cubierta queda $W/n=o(1)$. La franja alta tiene masa límite $\log(\beta/\alpha)>0$.

También quedan excluidas en masa positiva las asignaciones dadas por una función entera de $q$ constante por tramos con $o(M)$ saltos arbitrarios y valores en $[1,n]$. Los intervalos que contienen saltos se descartan con masa $O(1/M)$ por intervalo contando incluso todos los enteros. La elección de un entero dentro de $[1,n]$ por clase individual siempre es posible. Lo restrictivo es compartir un menú corto en cada intervalo de primos.

La prueba tiene dos partes. En $x=C+dq$, la variable que se dilata es el propio primo alto. Las clases bajas producen en promedio muchos contactos reales, incluso maximizando sobre numerosos centros. Para que esos contactos cuesten poco habría que concentrar el **segundo momento** de las filas altas en muy pocas posiciones. Descarto esa posibilidad para los menús indicados mediante un tercer momento uniforme. El paso delicado consiste en promediar conjuntamente la divisibilidad por $d$ y la condición de que el cociente sea primo. No uso como premisas B-77, B-87 ni OR.

## 2. Dos herramientas de criba

Escribo $e(t)=\exp(2\pi i t)$. Para frecuencias distintas del círculo separadas por $\lambda$ y un intervalo de $N$ enteros vale
$$
 \sum_\xi\left|\sum_j b_j e(j\xi)\right|^2
 \le(\lambda^{-1}+4\pi N)\sum_j|b_j|^2 . \tag{2}
$$
Se traslada el intervalo a $[1,N]$. Para la suma trigonométrica $S$, en cada arco de longitud $\lambda$ centrado en una frecuencia se acota su cuadrado de módulo en el centro por la media del cuadrado más la integral de $2|S S'|$. Los interiores son disjuntos y bastan Cauchy y Parseval. La misma cota para la matriz adjunta se sigue por dualidad euclídea.

Usaré la siguiente consecuencia. En un intervalo de $N$ enteros se evitan $\nu_\ell\le k$ residuos por primo $\ell\le z$, con $k\le3$ y $N\ge z^2$. El número restante es
$$
 \ll_k N\prod_{\ell\le z}(1-\nu_\ell/\ell). \tag{3}
$$
Si se prohíbe todo para un primo el resultado es inmediato. Sea $S$ el conjunto restante. Para cada primo con $\nu_\ell>0$ tomamos la función que vale uno en los permitidos y $-(\ell-\nu_\ell)/\nu_\ell$ en los prohibidos. Tiene media cero y media cuadrática $(\ell-\nu_\ell)/\nu_\ell$. Para $r\le z$ libre de cuadrados formado con esos primos, el producto de estas funciones tiene solo frecuencias de denominador reducido $r$ por el teorema chino y vale uno en $S$. Parseval y Cauchy dan
$$
 \sum_{(h,r)=1,\ 0\le h<r}\left|\sum_{x\in S}e(hx/r)\right|^2
 \ge |S|^2\prod_{\ell\mid r}\frac{\nu_\ell}{\ell-\nu_\ell}.
$$
Se incluye $r=1$. Sumando y aplicando (2) con $\lambda=z^{-2}$ basta que la suma de los productos de la derecha sea $\gg_k\prod_{\ell\le z}(1-\nu_\ell/\ell)^{-1}$. Para verlo, expandimos primero el producto inverso hasta $z^\tau$, con $\tau>0$ fijo pequeño. Tras normalizar, cada primo se incluye independientemente con probabilidad $\nu_\ell/\ell$. La esperanza de $\log r$ es $\le k\sum_{\ell\le z^\tau}\log\ell/\ell\ll k\tau\log z$ por Chebyshev y suma diádica. Elegimos $\tau$ para que al menos la mitad del peso tenga $r\le z$ por Markov. Los primos restantes cambian el producto en un factor acotado por Mertens. Esto prueba (3) para $z$ grande, que es lo que se usa.

## 3. Contactos en las posiciones originales

Por elección de una opción en cada intervalo y de un lado del punto medio podemos conservar al menos $m/(2b)$ de masa. En efecto, asignamos una opción a cada primo retenido y agrupamos por número de opción y lado. Si los centros son de la mitad superior reflejamos **todas** las clases por $x\mapsto n+1-x$, preservando $W$. Así hay un centro por intervalo ocupado, $1\le C\le(n+1)/2$. Denotamos la masa restante por $a$.

Sea $D$ el grado de $P$ y $t=\sum_{p\in P}1/p\to\log(0.40/0.37)>0$. Por el teorema chino,
$$
 \sum_x D(x)^2\le n(t+t^2)+O(|P|+|P|^2)=O(n).
$$
Para un centro $C$ retiramos del cálculo los $p$ con $a_p\equiv C\bmod p$. Si su masa es $\ge t/2$ para algún $C$, ya hay $W\gg n$. En efecto, si $s$ es su masa, sus parejas ordenadas de etiquetas distintas suman $n(s^2-\sum_{\rm retirados}p^{-2})+O(|P|^2)$. En $C$ hay a lo sumo $|P|^2=o(n)$ parejas y fuera de $C$ a lo sumo dos de esas etiquetas por punto, pues tres dividirían $x-C\ne0$ con producto mayor que $n$. Cada pareja no ordenada exterior cuesta una repetición. Suponemos en adelante que la masa $t_C$ restante es $\ge t/2$ para todos los centros.

Para cada $Q$ ponemos $T=n/Q$ y $\mathcal D_Q=[T/6,T/5]\cap\mathbb Z$, $J=|\mathcal D_Q|\asymp T$. Para $Q<q\le2Q$ y $d\in\mathcal D_Q$ se tiene $n/6\le dq\le2n/5$, luego $x=C+dq$ pertenece al intervalo original y acierta la clase de $q$. Escribimos
$$
 A_C(z)=\frac1J\sum_{d\in\mathcal D_Q}
 \sum_{p\ {\rm restante}}1_{C+dz\equiv a_p\bmod p}.
$$
Para cada $p$ las $J$ clases de $z$ son distintas, porque $a_p-C$ es invertible y $0<d<p$ para $n$ grande. La función de $z$ de ese primo, centrada, tiene media cuadrática $1/(Jp)-1/p^2$ en un período. Las frecuencias no constantes $h/p$ están separadas por $n^{-0.80}$. Por la adjunta de (2),
$$
 \frac1Q\sum_{Q<z\le2Q}|A_C(z)-t_C|^2
 \ll (1+n^{0.80}/Q)/J
 \ll n^{\beta-1}+n^{-0.20}. \tag{4}
$$
En cada bloque hay $\le M$ centros. Sumando (4) sobre ellos y sobre $O(\log n)$ bloques se obtiene masa recíproca $o(1)$ para los $q$ con $A_C(q)<t/4$, pues $\delta<\min(1-\beta,0.20)$. Aquí bastó contar enteros, sin distribución de primos.

Sea $H(x)$ el número de filas altas conservadas que contienen $x$ **con el índice $d\in\mathcal D_Q$**. Cada fila aporta a $\sum_x HD$ al menos $Jt/4\gg n/q$ salvo la masa excepcional. En consecuencia
$$
 \frac1n\sum_x H(x)D(x)\gg a-o(1). \tag{5}
$$
Este paso vale incluso para un menú global de $M$ centros por bloque diádico elegido libremente, sin restricción sobre qué primo usa cuál. En particular, si $W=o(n)$ y $a$ está separada de cero, para cualquier $K$ fijo la parte $H\le K$ aporta a (5) a lo sumo $KW/n=o(1)$, porque en un acierto alto $D\le(D_{\rm tot}-1)_+$. Por Cauchy, $\sum_{H>K} H^2\gg_a n$. Es una condición necesaria aun fuera del caso de (1).

## 4. Criba de varias filas con centros distintos

Probamos $\sum H^3\ll n$. Fijamos $k=1,2,3$ y contamos las $k$-tuplas ordenadas de filas distintas que aciertan la misma posición. Sus centros $C_1,\ldots,C_k$ son distintos, ya que dos primos altos distintos no pueden dividir el mismo $0<x-C_i\le n$. Indicamos por $Q_i$ los bloques diádicos y $T_i=n/Q_i$. Dividimos $[1,n]$ en $M$ intervalos de longitudes $\asymp n/M$.

Fijemos uno de estos intervalos $Y$ y un intervalo fino de primos por cada índice $i$. Si $x\in Y$ y $q_i$ está en su intervalo, $d_i=(x-C_i)/q_i$ recorre como mucho un intervalo $I_i$ de longitud $O(T_i/M)$ dentro de $[T_i/6,T_i/5]$. En efecto, la variación de $x$ es $O(n/M)$ y la de $q_i$ es $\le Q_i/M$. Podemos ampliar al intervalo envolvente y olvidar después la restricción fina sobre los cocientes. Para cada tupla de $d_i$ contamos los $x$ con todos los cocientes primos en su rango alto. Los $q_i$ se recuperan de $x$ y los $d_i$.

Pongamos $L=\operatorname{mcm}(d_1,\ldots,d_k)$ y $\Delta=\prod_{i<j}|C_i-C_j|$, con producto vacío uno. Las congruencias $x\equiv C_i\bmod d_i$ son incompatibles o dan $x=x_0+Lu$. En el segundo caso los cocientes son las formas enteras
$$
 (x_0-C_i)/d_i+(L/d_i)u.
$$
La longitud en $u$ es $\asymp |Y|/L\gg n^{3\alpha-2-\delta}$, usando $L\le\prod T_i$. Elegimos $z=n^\epsilon$ con $0<2\epsilon<3\alpha-2-\delta$ y $\epsilon<\alpha$. Los cocientes buscados superan $z$. Aplicamos (3) prohibiendo las raíces de las formas módulo cada primo $\ell\le z$. Si una forma es idénticamente cero módulo algún primo, éste divide $L/d_i$, por tanto es $\le\max_j d_j<n^\alpha$ y no hay solución alta. En los demás casos el número de residuos prohibidos $\nu_\ell$ es $\le k$.

Para expresar la cota definimos, con $v=(v_\ell(d_i))_i$, $r=\max_i v_i$, $s=\sum_i v_i$,
$$
 f_\ell(v)=
 \frac{\ell^s}{(1-1/\ell)^k}
 \Pr_{x\bmod\ell^{r+1}}\big(v_\ell(x-C_i)=v_i\ \text{para todo }i\big). \tag{6}
$$
La probabilidad exige divisibilidad exacta. Para congruencias compatibles vale $\ell^{-r}(1-\nu_\ell/\ell)$, pues una vez impuesta la clase módulo $\ell^r$, al variar $u\bmod\ell$ se recorren sus levantamientos una vez cada uno. En caso incompatible el recuento es cero. El factor $\ell^{s-r}$ compensa el paso de $1/L$ a $1/\prod d_i$.

Fuera de los primos que dividen $\Delta\prod d_i$ se tiene $\nu_\ell=k$ y $(1-k/\ell)/(1-1/\ell)^k\le1$. Si $\ell\nmid\Delta$ divide algún $d_i$, solo puede dividir uno en una tupla compatible y $f_\ell(v)\le(1-1/\ell)^{-k}$. Para $\ell\mid\Delta$, $\ell>z$, en el caso con soluciones cada $f_\ell(v)\ge 1-k/\ell$. Hay $O_\epsilon(1)$ de estos primos pues $1\le\Delta\le n^3$. Para estos primos fuera de la criba aún hay que absorber $\ell^{s-r}$ al cambiar de denominador. Como $f_\ell(v)\ge\ell^{s-r}(1-k/\ell)$, podemos hacerlo a coste acotado. Para $\ell>z$ que no dividen $\Delta$, la compatibilidad da $s=r$. Por (3) y Mertens, el recuento para la tupla está acotado por
$$
 \ll \frac{|Y|}{(\log n)^k\prod_i d_i}\ F(d_1,\ldots,d_k),\qquad
 F=\prod_{\ell\mid\Delta} f_\ell(v)
 \prod_{\ell\nmid\Delta}\prod_{i:\ell\mid d_i}(1-1/\ell)^{-k}. \tag{7}
$$
Para $\ell\mid\Delta$ importa retener la densidad exacta. Reemplazar sin más el factor por una cota que crezca con el máximo común divisor puede acumular pérdidas sin cota uniforme.

## 5. Promedio uniforme de los factores locales

Para $I_i$ como en §4 probamos
$$
 \sum_{d_i\in I_i} F(d_1,\ldots,d_k)\ll\prod_i(T_i/M). \tag{8}
$$
La constante es uniforme en los centros. Para $\ell\mid\Delta$, con valoraciones independientes de ley geométrica $\Pr(V_i=j)=(1-1/\ell)\ell^{-j}$, se tiene exactamente
$$
 \mathbb E f_\ell(V)=1. \tag{9}
$$
En efecto, al multiplicar (6) por la probabilidad de cada tupla queda la probabilidad de sus valoraciones exactas en **un mismo** $x$. Éstas suman uno. Al truncar antes de la valoración $h$ el resto tiene probabilidad $\le k\ell^{-h}$. Este cálculo conserva la vinculación entre los diferentes centros incluso si son congruentes módulo muchas potencias.

Detallamos el paso a intervalos cortos. Llamemos $b_\ell(v)$ al factor local de $F$ en (7), extendido por cero si alguna coordenada es negativa, y definamos
$$
 h_\ell(v)=\sum_{u\in\{0,1\}^k}(-1)^{\sum u_i} b_\ell(v-u),
 \qquad h(e)=\prod_\ell h_\ell((v_\ell(e_i))_i).
$$
En este producto, que solo tiene un número finito de factores distintos de uno para cada tupla, se incluyen **todos** los primos de $\Delta$, aun cuando no dividan ningún $e_i$. Por telescopaje $F(d)=\sum_{e_i\mid d_i}h(e)$. Para cualquier $0<\theta<1$ fijo,
$$
 \sum_{e_1,\ldots,e_k\ge1}
 \frac{|h(e)|\operatorname{mcm}(e_1,\ldots,e_k)^\theta}{\prod e_i}
 \le n^{o(1)}. \tag{10}
$$
Para $\ell\nmid\Delta$ la diferencia se anula si alguna valoración excede uno. Cada coordenada uno da un factor $(1-1/\ell)^{-k}-1=O_k(1/\ell)$, de modo que el factor de la serie es $1+O_k(\ell^{-2+\theta})$. Para $\ell\mid\Delta$, (6) da $b_\ell(v)\le 2^k\ell^{s-r}$, porque las congruencias fijan como máximo una clase módulo $\ell^r$. Como $s-r$ no decrece en cada coordenada, $|h_\ell(v)|\le4^k\ell^{s-r}$. El término $v=0$ es $\le(1-1/\ell)^{-k}$ y la suma restante es
$$
 \ll_k \sum_{r\ge1}(r+1)^k\ell^{-(1-\theta)r}\ll_{k,\theta}\ell^{-(1-\theta)}.
$$
Así el producto excepcional es $n^{o(1)}$ uniformemente para $\Delta\le n^3$. Por ejemplo, por encima de cualquier umbral fijo grande cada factor es $\le\ell^\eta$ con $\eta>0$ arbitrario, y los primos menores cuestan una constante.

Además
$$
 0\le \sum_e\frac{h(e)}{\prod e_i}\ll_k1. \tag{11}
$$
Por convergencia absoluta se multiplica la serie local sin valores absolutos. Cada suma local es precisamente la media de $b_\ell(V)$ para la ley geométrica, por telescopaje o sumando las diferencias con peso $\ell^{-s}$. Para los divisores de $\Delta$ da uno por (9), y el resto tiene producto acotado por la primera estimación de (10).

Sea $B_i=T_i/M$, $T_*=\min_i T_i\ge n^{1-\beta}$ y $l_i$ la longitud real de $I_i$. En la suma sobre $d$ sustituimos la cuenta de múltiplos de $e_i$ en $I_i$ por $l_i/e_i$. El error en el producto de cuentas, dividido por $\prod B_i$, está acotado por
$$
 \ll_k \frac{M^k}{\prod e_i}
 \left(\frac{\operatorname{mcm}(e_1,\ldots,e_k)}{T_*}\right)^\theta .
$$
En efecto, si $\max e_i\le T_*$ se expanden los errores $O(1)$ en cada cuenta. Tras sacar $1/\prod e_i$, cada término con error contiene al menos un factor $M e_i/T_i$ y los demás son $O(M)$, lo que da incluso el exponente uno en $\max e_i/T_*$. Si $\max e_i>T_*$, basta la cota trivial de ambos productos por $O_k(M^k/\prod e_i)$ tras normalizar, ya que cada cuenta real es $\le T_i/e_i$ al tratarse de múltiplos positivos hasta $T_i$.

Eligiendo $\theta<1$ con $3\delta<\theta(1-\beta)$, (10) acota el error normalizado total por $n^{3\delta-\theta(1-\beta)+o(1)}=o(1)$. El término principal está acotado por (11) y $l_i\ll B_i$, lo que demuestra (8).

## 6. Del tercer momento al exceso

Como $d_i\ge T_i/6$, al sumar (7) mediante (8) para $Y$ y los intervalos finos fijados obtenemos
$$
 \ll |Y|/(M\log n)^k .
$$
Hay $O(M\log n)$ intervalos finos en total. Sumamos sobre las tuplas ordenadas de intervalos y luego sobre $Y$. Para $k=1,2,3$ resulta $\sum_x(H(x))_k\ll n$ con factorial descendente, pues en el mismo centro no hay aciertos simultáneos de dos filas distintas. En particular $\sum H^3\ll n$ por $H^3=(H)_3+3(H)_2+H$.

Para cualquier $K\ge1$, usando los aciertos **en los mismos enteros**,
$$
 \frac1n\sum_x HD\le K W/n+
 \frac1n\left(\sum D^2\ \sum_{H>K} H^2\right)^{1/2}
 \ll K W/n+K^{-1/2}.
$$
Si $0<W/n<1$ tomamos $K=(n/W)^{2/3}$, y si $W=0$ dejamos $K$ crecer. Para $W/n\ge1$ la masa está ya acotada. Junto con (5), $a\ge m/(2b)$ y el caso de muchas clases bajas centradas, queda (1).

**Límite.** La dilatación aislada solo da el producto de grados (5). El tercer momento usa que, fijados el intervalo de posiciones y el de primos, los $d_i$ varían en intervalos cortos para un mismo centro. Con centros libres por primo no se puede sumar (7) de esta manera. Ni la baja pérdida ni la predictibilidad de OR han dado aquí una masa positiva representable por esos menús. W general y las dos preguntas de Erdős quedan abiertas.

## 7. Control finito del autor

En este directorio, con Python 3, sin dependencias, se ejecutaron los dos controles.

* La ejecución ordinaria de verificar.py dio código 0 y CONTROL_OK. El recibo gate0_receipt.json de packet_gate.py run registra menos de un segundo, límite de diez segundos y 2 GB.
* Con python3 -B -O verificar.py --self-test se elimina la excepción de los divisores de la diferencia entre centros. Dio código 10 y la línea «VIOLATION: factor local 2 (0, 2) (0, 0) 2 1». Con ambos cofactores impares, la paridad prohibida coincide y el factor vale dos.

El control recorre las combinaciones de uno a tres centros entre 0 y 5 para 2, 3, 5 y 7, además del caso plantado restaurado. En cada primo trunca las valoraciones una unidad por encima de la máxima valoración de una diferencia, con máximo vacío cero. Por encima de ese umbral solo una coordenada puede continuar y las demás quedan determinadas por las diferencias, de modo que el factor normalizado se estabiliza. Se comprueba también el primer paso adicional de cada cola. Se prueban 1981 tuplas locales con sus diferencias e inversión, 726 casos de densidad conjunta para cofactores de 1 a 6 y las seis listas de centros del programa, 171 controles de energía por denominadores reducidos mediante sumas de Ramanujan y 210 casos de varianza para las clases de 5 y 7. El paso de los múltiplos a longitudes se contrasta en 6660 productos de uno a tres intervalos, incluidos intervalos de longitud cero. Se comparan las filas y su transferencia en nueve ejemplos de longitud 257, 601 y 1201 con hasta cuatro aciertos altos simultáneos. Para los exponentes del §1 y $\theta=0.9$ los márgenes de longitud de criba, promedio, varianza en $1-\beta$ y varianza en $0.20$ son respectivamente $3/50,3/200,11/100,4/25$.

Estos cálculos son evidencia finita para las identidades y pasos indicados. El argumento asintótico queda para revisión independiente. No se realizó auditoría global, Lean, lean_gate ni revisión entre familias.
