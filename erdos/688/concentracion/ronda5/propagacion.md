# Propagación entre salidas y árboles de pares

Se cruzan las condiciones de divisibilidad para todas las salidas $r$ desde $x$ y después para centros distintos. La consecuencia más fuerte aquí es un árbol inducido de tamaño potencia bajo una hipótesis de concentración de energía en grados de tamaño potencia. La construcción cuida que cada par de primos del árbol conserve casi todos sus primos disponibles frente a los demás, incluso cuando se vuelve a un vértice antiguo. Es un resultado necesario en ese régimen y no demuestra por sí solo una contradicción.

## 1. Salida desde un centro frente a una lista arbitraria

Mantenemos la notación de [inversosPares](inversosPares.md). Para un par no ordenado $e=\{p,q\}\subset S$ ponemos $M_e=pq$ y $X_e=[1,n]\cap R_p\cap R_q$. Sean
$$
 K_-=\lfloor n^{1-2v}\rfloor,\qquad K=\lceil n^{1-2u}\rceil .
$$
Se tiene $K_-\le |X_e|\le K$. En un punto $x$ con $D=d(x)\ge2$ elegimos primero un par uniforme $e\subset S_x$, después un punto $y$ uniforme de $X_e$. Si $y\ne x$ y $d(y)\ge T\ge4$ elegimos un nuevo primo $r$ uniforme de $S_y\setminus e$. El evento de éxito de la lista $B$ exige precisamente esas condiciones y $r\in B$. Se permiten cualesquiera $B$ de cardinal $L$ escogidos antes de elegir $e$.

Para todo entero fijo $t\ge2$ y $1\le U<n^u$ entero, la probabilidad de éxito se acota por
$$
 \boxed{\ll_t \frac1{K_-T}\left[
 \frac LD+\frac{L(K/U^{t-1})^{1/t}}{D^2}
 + L^{1-1/(2t)}(UK)^{1/(2t)}
 \right].}\tag{1}
$$
También se permite restringir $y$ a un conjunto prescrito, manteniendo el denominador original. Las constantes pueden depender de $u,v$.

Para comprobarlo repetimos [la mejora de la diagonal](inversosPares_resena.md), que he verificado incluida la constante $240$ allí para $t=2$. Para cada $r\in B\setminus S_x$ sean $m_r$ las aristas $e$ del grafo sobre $S_x$ con una llegada $y\in X_e\cap R_r$. Tal $y$ es única por $3u>1$. Si $m_r\ge4tD$, hay al menos $(m_r/2)^t$ selecciones ordenadas de $t$ aristas disjuntas, pues cada arista ya usada excluye como máximo $2D$. Con coeficientes $1\le a_i\le U$, las sumas $\sum a_i/M_{e_i}$ módulo $r$, multiplicadas por $a_r-x$, tienen representantes de módulo a lo sumo $tUK$ por (2) de inversosPares. Cauchy da $\gg_t (m_r U)^{2t}/(UK)$ coincidencias. Las racionales son $O_t((m_r U)^t)$ dentro de ese grafo, porque los $2t$ primos distintos de cada tupla son el denominador reducido y sus coeficientes están determinados una vez reagrupados los primos. Estas se absorben si $m_r^t U^{t-1}\ge C_t K$ con $C_t$ suficientemente grande. Las no racionales se acotan al sumar sobre $r$ por $O_t(D^{4t}U^{2t})$, por divisores del numerador no nulo, de módulo a lo sumo $2tUP^{4t-2}$. Así
$$
 \sum_{r\in B\setminus S_x} m_r\ll_t
 LD+ L(K/U^{t-1})^{1/t}+ L^{1-1/(2t)}D^2(UK)^{1/(2t)}.
$$
Basta dividir por $\binom D2 K_- (T-2)$. No hay éxito con $r\in S_x$, porque tres primos no pueden acertar en dos puntos.

## 2. Régimen de potencias

Supongamos que en una subsucesión tenemos una franja $n^u\le p\le n^v$, con $1/3<u\le v<1/2$, y un conjunto $H$ de puntos con
$$ T\le d(x)\le2T,\qquad T\ge n^\delta,\qquad
 A_H=\sum_{x\in H}\binom{d(x)}2\ge n^{1-o(1)}.\tag{2}$$
Aquí $\delta>0$ es fijo y la anchura $v-u$ es suficientemente pequeña en función de $\delta$. Por ejemplo fijando $t\ge2$ con $1/t<\delta/2$, basta $2(v-u)<\delta/(8t)$. Con $U=1$, $L\le n^\zeta KT$, $\zeta=\delta/(8t)$, los tres términos de (1) se acotan, para $x\in H$, por una constante por
$$
 (K/K_-)n^\zeta
 \left(T^{-1}+K^{1/t}T^{-2}+T^{-1/(2t)}\right).
$$
Por tanto el éxito de cualquier lista de ese tamaño cuesta $O(n^{-\kappa})$ con $\kappa=\delta/(5t)$, uniformemente en el centro y la historia previa. La misma conclusión se obtiene para todo $D\ge T$ en los orígenes, sin cota superior.

La hipótesis (2) se deriva por selección diádica si una masa $n^{1-o(1)}$ de pares está en grados entre $n^\delta$ y el máximo. Se puede ajustar $\delta$ a la baja para absorber los extremos. En una cobertura cerca de $1/e$ basta que la energía común tenga masa separada de cero sobre grados de tamaño potencia en una familia de masa separada de cero hasta $\sqrt n$. La concordancia en norma cuadrática transfiere entonces masa positiva a los grados comparables de cualquier franja fija de masa positiva, por recorte de las excepciones relativas. Sin esa hipótesis, el grado podría crecer más despacio que toda potencia.

## 3. Poda para la iteración

Escribimos $w(x)=\binom{d(x)}2$ y $W=\sum w(x)$. Suponemos $S$ de masa recíproca $O(1)$, como es automático por Mertens. Por el resto chino $W=\sum_e |X_e|=O(n)$. El núcleo $P(x,y)$ de los dos primeros sorteos de §1 es reversible con medida $w$ por la identidad
$$ w(x)P(x,y)=\sum_{e:x,y\in X_e}|X_e|^{-1}.$$
Si $w(x)=0$ omitimos el estado. Para $H$ de masa relativa $\alpha=A_H/W$, Cauchy en los pares da
$$
 \sum_{x,y\in H}w(x)P(x,y)=
 \sum_e |H\cap X_e|^2/|X_e|\ge\alpha A_H.
$$
Eliminamos sucesivamente del conjunto corriente los puntos cuya probabilidad de permanecer en él al dar un paso es menor que $\alpha/4$. Por simetría se pierde a lo sumo $2(\alpha/4) A_H$ en total. Queda un conjunto $H'\subset H$ no vacío con probabilidad de permanencia al menos $\alpha/4$ en cada punto. En particular bajo (2), $\alpha\ge n^{-o(1)}$. En cada $x\in H'$ al menos una fracción $\alpha/8$ de los pares disponibles son buenos en el sentido
$$ |X_e\cap H'|\ge (\alpha/8)|X_e|.$$
Sin la hipótesis (2), para masa relativa fija $\alpha$ este argumento ya permite iterar saltos dentro de los centros de grado creciente, pues la probabilidad de bucle $P(x,x)\le1/K_-$ es despreciable.

## 4. Árbol inducido de tamaño potencia

Bajo (2) existe $\xi>0$ tal que **cualquier árbol con a lo sumo $n^\xi$ vértices** se realiza por pares buenos distintos $e$ de primos de $S$ de la forma siguiente.

* Todos los primos de esos pares son distintos. Los conjuntos $X_e\cap H'$ y $X_f\cap H'$ de dos pares vecinos se cortan en un único punto. Los puntos asignados a las aristas del árbol son todos distintos.
* Para pares no vecinos, si $f$ se añadió después de $e$, ningún primo de $f$ acierta en $X_e\cap H'$. En particular los conjuntos no se cortan.
* Con $B_e=\bigcup_{x\in X_e\cap H'} S_x$, cada par tiene $|B_e|\gg \alpha K_- T$ y $|B_e|\le 2 KT$. Para dos pares distintos construidos, $|B_e\cap B_f|\le 2+n^{-3\xi}K_-T$. Por tanto la unión de las listas de todos los pares ocupa al menos $(1-o(1))$ de la suma de sus tamaños.

En efecto, un primo fuera de $e$ acierta a lo sumo una vez en $X_e$. Así la lista $B_e$ consta de los dos primos de $e$ y de al menos $(T-2)|X_e\cap H'|$ primos distintos adicionales. Fijemos $0<\xi<\min(\zeta/2,\kappa/8,(1-2v)/4,\delta/4)$. Si se han realizado menos de $n^\xi$ vértices y $B$ es la unión de sus listas, su tamaño entra en §2. Para cualquier $x\in H'$ y par $f\subset S_x$ pongamos
$$
 M_B(f)=\sum_{y\in X_f\cap H'} |(S_y\setminus f)\cap B|.
$$
La media uniforme sobre $f\subset S_x$ de $M_B(f)/(|X_f| T)$ es $O(n^{-\kappa}+1/K_-)$ por (1), usando $d(y)\le2T$ y sumando aparte $y=x$. Para obtener el umbral $n^{-3\xi} K_-T$ sin perder $K/K_-$, se puede aplicar directamente la prueba de (1), que limita **el recuento** medio con denominador $K_-T$ en lugar de $|X_f|T$. El término $y=x$ cuesta igualmente $O(1/K_-)$. Por Markov la fracción de $f$ con $M_B(f)>n^{-3\xi}K_-T$ es $o(\alpha)$. Para cualquier otro $f$ se cumple $|B_f\cap B|\le 2+M_B(f)$.

Se elige como raíz cualquier par bueno incidente en $H'$. Al añadir un hijo de un par $e$, elegimos primero $x\in X_e\cap H'$ libre de conexiones previas en el sentido siguiente. Si $B'$ es la unión de las listas salvo la del padre, entonces
$$
 \sum_{x\in X_e\cap H'} |(S_x\setminus e)\cap B'|
 \le \sum_{g\ne e}|B_e\cap B_g|\le n^\xi(2+n^{-3\xi}K_-T).
$$
El primer paso usa la unicidad para primos ajenos a $e$. Dividiendo por $|X_e\cap H'|\gg\alpha K_-$, queda una media $o(\alpha T)$. Por tanto se puede elegir $x$ con $|(S_x\setminus e)\cap B'|=o(\alpha T)$ evitando además los $\le n^\xi$ puntos ya usados en las aristas del árbol.

Para elegir el nuevo par $f\subset S_x$ descartamos los que contienen un primo de $e$ o de $B'$ y los que tienen $M_B(f)$ demasiado grande. La fracción descartada es $o(\alpha)$ porque la primera restricción excluye a lo sumo $2(2+o(\alpha T))/T$ de la masa y la segunda se acaba de estimar. Queda algún par bueno. Sus dos primos están fuera de todos los pares anteriores, y fuera de la lista de todo par anterior salvo el padre. Luego no puede intersectar en $H'$ a ningún par anterior salvo el padre, al que encuentra en $x$ y en ningún otro punto por unicidad. Esto cierra la inducción. Obsérvese que la exclusión de primos individuales en las listas de los no vecinos se ha probado del par nuevo hacia las listas antiguas. La disjunción de los conjuntos de puntos es simétrica.

## 5. Alcance y barrera

Para una franja muy estrecha y $K\asymp K_-$, la lista de una sola pareja de primos puede tener tamaño del orden de $KT$. La cota elemental que únicamente cuenta a lo sumo una llegada por cada $r$ y $e$ solo excluye predicciones en $o(KT)$ primos. El ahorro de §2 es el que permite excluir simultáneamente las listas de muchos pares anteriores al elegir el siguiente.

El criterio falsable resultante es que una franja estrecha con energía sustancial en grados de tamaño potencia debe soportar todos estos árboles dentro de una misma escala de grados. La estimación no excluye árboles pequeños en relación con el número de primos. Para grados de crecimiento subpolinómico se conserva (1) y la poda, sin el margen de potencia de §§2 y 4. La prueba no justifica suponer ese margen en todo contraejemplo a la frontera $1/e$.
