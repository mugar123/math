# Estrellas de pares sin intersecciones globales entre las hojas

En [capas](capas.md) las intersecciones entre no vecinos se prohibían en un subconjunto de centros altos. Para estrellas se puede eliminar esta restricción a costa de reducir el exponente. La prueba es independiente de los argumentos de momentos altos.

## 1. Resultado

En una cobertura salvo $o(n)$ en la frontera $c=1/e$, para todo
$$
 \boxed{0<\xi<3/4-2/e=0.0142411\ldots}
$$
y para $n$ suficientemente grande en la sucesión hay una pareja raíz $e$ y al menos $n^\xi$ parejas hoja $g_i$ de primos admisibles hasta $\sqrt n$, con todos los primos distintos. Como en capas $X_f$ es el conjunto de puntos en $[1,n]$ donde aciertan ambos primos de $f$.

* Cada $X_{g_i}$ encuentra a $X_e$ en un punto de grado creciente y concordancia simultánea para cualquier lista fija de familias admisibles de masa separada de cero hasta $\sqrt n$. Estos puntos son distintos.
* Ningún primo de $g_i$ acierta en $X_{g_j}$ para $i\ne j$, en todo $[1,n]$. En particular las hojas tienen conjuntos de puntos disjuntos.
* Cada $X_{g_i}$ y $X_e$ tienen proporción $1-o(1)$ de centros de grados crecientes y concordantes. Se puede tomar como raíz casi cualquier pareja de una franja fija cercana a $c$, ponderando las parejas por el tamaño de su clase común.

## 2. Eliminar parejas con centros excepcionales

Fijemos una franja alta $I$ de exponentes $[u,v]$ con $c<u<v<1/2$. Sea $P=n^v$ y $d$ el grado de esa franja. Elegimos $\epsilon>0$ con $v-u<2\epsilon$ y definimos
$$
 Z=\{z:d(z)>n^{v/2+\epsilon}\}.
$$
Se tiene $|Z|\ll n^{v/2-\epsilon}$. En efecto, sea $m_p$ el número de puntos de $Z$ en la clase del primo $p\in I$ y $A=\sum m_p$. Dos puntos distintos comparten a lo sumo dos primos, de modo que
$$
 A^2/P\le\sum m_p^2\le A+2|Z|^2\le A+2 A^2 n^{-v-2\epsilon}.
$$
Esto implica $A\le2P$ para $n$ grande y la afirmación sobre $|Z|$.

Para cada $z\in Z$ sea $s_z=\sum_{p\in I:z\in R_p}1/p$. Entonces
$$
 \sum_{z\in Z}s_z\le \sum_{p\in I}1/p+2\binom{|Z|}2 n^{-u}=O(1).
$$
Basta usar $m_p\le 1+\binom{m_p}2$. Además $\max_z s_z=o(1)$ uniformemente, incluso si se admiten todos los $z$. En efecto, para la familia de primos que aciertan en $z$ su grado $d_z$ es a lo sumo dos en los demás puntos. El resto chino y la redundancia global $W=o(n)$ dan
$$
 ns_z^2-o(n)\le\sum_x d_z(x)(d_z(x)-1)\le P^2+2W=o(n).
$$
El error del lado izquierdo es uniforme por $P^2=o(n)$ y $\sum_{p\in I}p^{-2}=o(1)$. Así $\sum_{z\in Z}s_z^2=o(1)$.

Por tanto las parejas $g\subset I$ con $X_g\cap Z\ne\varnothing$ tienen peso total $o(n)$ para el peso $|X_g|$, pues $|X_{\{p,q\}}|\le2n/(pq)$ uniformemente para $n$ grande. En todas las demás parejas el conjunto **global**
$$ B_g=\bigcup_{z\in X_g}\{p\in I:z\in R_p\}$$
tiene cardinal $O(n^{1-2u+v/2+\epsilon})$.

## 3. Selección de la estrella

Sea $I_0$ una franja inferior de exponentes $[u_0,v_0]\subset(c,u)$. Tomamos el conjunto $G$ de concordancia de [capas, §2](capas.md), para ambas franjas y la lista adicional prescrita, de modo que $G$ tiene masa $1-o(1)$ para la medida de parejas de cada franja. Por Markov se pueden descartar adicionalmente parejas $g\subset I$ de peso total $o(n)$ para que cada una de las restantes tenga proporción $1-o(1)$ de $G$ en $X_g$, uniformemente. Llamemos buenas a las parejas que sobreviven también a §2.

En $G$ los puntos sin ninguna pareja buena de la franja alta tienen masa $o(1)$ para la medida de parejas altas, pues todas sus incidencias se han descartado. Por (1) de capas tienen masa $o(1)$ también para la medida de parejas bajas. Así, salvo por parejas raíz de peso total $o(n)$, cada raíz $e\subset I_0$ tiene $(1-o(1))|X_e|$ puntos $x\in X_e\cap G$ con alguna pareja buena $g_x$ que acierta allí. Elegimos una cualquiera para cada uno. Sus primos son todos distintos entre sí, porque un primo alto acierta en a lo sumo un punto de $X_e$. Cada $X_{g_x}$ encuentra a $X_e$ únicamente en $x$.

Entre esas parejas se dibuja un arco de $g_x$ hacia $g_y$ si $x\ne y$ y algún primo de $g_y$ pertenece a $B_{g_x}$. El grado de salida es $O(n^{1-2u+v/2+\epsilon})$ por la disjunción de las etiquetas. El grafo subyacente no dirigido tiene grado medio a lo sumo el doble de esa cota. Por Turán existe un conjunto independiente de tamaño
$$
 \gg n^{2u-2v_0-v/2-\epsilon}.
$$
Se eligen $v_0$ cerca de $c$, $u,v$ cerca de $1/2$ y $\epsilon$ pequeño manteniendo $v-u<2\epsilon$. El exponente puede hacerse mayor que cualquier $\xi$ del enunciado. La independencia es precisamente la exclusión global requerida.

El umbral positivo proviene de $1-2/e>1/4$. La cota elemental de grado de §2 solo descarta centros de grado superior a la raíz del extremo superior de la franja alta, con holgura de potencia. El argumento no excluye que los conjuntos de hojas permitidos existan.
