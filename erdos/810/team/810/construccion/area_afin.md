# Determinantes para filas afines sobre cualquier campo finito

28-XII-2026. Argumento de investigación sobre la [formulación por permutaciones](../../../notes/commutators.md). Trata una vía potencial de construcción por pendientes no constantes. En característica dos hay un resultado del agente principal considerablemente más general con [traslaciones bilineales](../../../notes/bilinear-crossings.md). En el caso de las pendientes escalares se obtiene aquí una prueba uniforme en la característica, usando la energía aditiva y los núcleos del determinante. No reduce las permutaciones generales a las afines.

## Resultado

Sea $\mathbb F_q$ un campo de característica $p$ y supongamos $q\to\infty$. Sean $P_i(x)=a_i x+b_i$ con $a_i\ne0$ y $D_i\subseteq\mathbb F_q$ sujetos a

$$
                P_i D_j\cap P_j D_i=\varnothing \qquad(i\ne j).
$$

Para todo $\delta>0$ el número de índices con $|D_i|\ge\delta q$ es $o_\delta(q)$. Así se excluye la densidad positiva bajo estas hipótesis cuando el número de filas es al menos una fracción fija del orden del campo.

## Cambio de coordenadas

Dos filas con la misma función tienen dominios disjuntos, así que entre las filas grandes se puede retener una por función perdiendo un factor a lo sumo $1/\delta$. Sea $z_i=(1/a_i,b_i/a_i)$ y $E_i=D_i/a_i$. La igualdad $P_i y=P_j x$, donde $x\in D_i$ e $y\in D_j$, equivale a

$$
            y/a_j = x/a_i+\det(z_i,z_j).
$$

Por tanto no hay parejas así para $i\ne j$. Identifiquemos las filas distintas restantes con $A=\{z_i\}\subseteq\mathbb F_q^2$. Toda recta afín contiene a lo sumo $1/\delta$ elementos de $A$. En efecto sobre $z_i=v+t_i w$ el determinante es $(t_j-t_i)\det(v,w)$, de modo que son disjuntos los conjuntos $E_i-t_i\det(v,w)$ de las filas de esa recta.

## Energía forzada por un carácter

Supongamos por contradicción que se pueden conservar $r=|A|\ge c q$ filas. Para todo carácter aditivo $\chi$ del campo sea $K_\chi$ el operador en $L^2(A)$ con la ley uniforme

$$
              (K_\chi u)(i)=\mathbb E_j \chi(\det(z_i,z_j))u(j).
$$

Al desarrollar $f_i=1_{E_i}$ en caracteres, con $\widehat f_i(\chi)=\mathbb E_x f_i(x)\overline{\chi(x)}$, el recuento normalizado de cruces es

$$
 \mathbb E_{i,j,x} f_i(x) f_j(x+\det(z_i,z_j))
  =\sum_\chi \langle\widehat f(\chi), K_\chi\widehat f(\chi)\rangle
  \le 1/r.
$$

La contribución trivial es al menos $\delta^2$, y por Parseval la suma de las normas al cuadrado de los vectores de coeficientes es a lo sumo uno. Algún carácter no trivial da $\|K_\chi\|\ge\delta^2/2$.

Para $d\in\mathbb F_q^2$ escribamos $r_A(d)=\#\{(i,i'):z_i-z_{i'}=d\}$ y $F(d)=\mathbb E_i\chi(\det(d,z_i))$. El emparejamiento es no degenerado para todo $\chi$ no trivial, incluso sobre campos no primos, ya que cada determinante con un vector no nulo recorre el campo. Por tanto $\sum_d|F(d)|^2=q^2/r$. El momento de orden cuatro satisface

$$
 (\delta^2/2)^4\le \operatorname{tr}((K_\chi K_\chi^*)^2)
   = r^{-2}\sum_d r_A(d)|F(d)|^2
   \le r^{-2}\left(\sum_d r_A(d)^2\right)^{1/2} (q^2/r)^{1/2}.
$$

La energía aditiva es al menos $(\delta^2/2)^8 r^5/q^2\ge c'_{\delta,c} r^3$.

## Una progresión con muchas filas

Por Balog–Szemerédi–Gowers hay $A'\subseteq A$ de tamaño al menos $c''r$ con $|A'+A'|\le C|A'|$. Usamos la forma cualitativa del teorema de Freiman–Green–Ruzsa en grupos abelianos arbitrarios. Se obtiene una progresión generalizada propia más un subgrupo que contiene $A'$, con rango $d=O_C(1)$ y tamaño a lo sumo $O_C(|A'|)$. La proporción de $A'$ en esta progresión es al menos una constante $\rho>0$.

Si $p\to\infty$, el siguiente argumento concluye la prueba. Si el subgrupo no es trivial, contiene una recta sobre $\mathbb F_p$ de tamaño $p$ y las clases de esa recta particionan la progresión. Alguna contiene al menos $\rho p$ puntos, todos en una recta afín sobre $\mathbb F_q$. Si el subgrupo es trivial, algún lado de la progresión propia tiene longitud tendiente a infinito, por la cota de rango y $|A'|\to\infty$. Fijando las demás coordenadas por promedio, una recta afín sobre $\mathbb F_q$ vuelve a contener una cantidad de filas que tiende a infinito. Ambos casos contradicen la cota $1/\delta$.

## Característica acotada

Resta excluir, pasando a otra subsucesión, una característica fija $p$. Escribimos $m=\log_p q$. La progresión anterior está contenida en una clase lateral de un subespacio $W$ sobre $\mathbb F_p$ de tamaño a lo sumo $p^d$ veces el tamaño de la progresión. Basta añadir al subgrupo los generadores de la progresión. Así $A'$ tiene densidad al menos $\rho'>0$ en $a+W$. Además $cq\ll |W|\ll q$, porque $r\le q/\delta$ contando rectas paralelas en una dirección. Todas las constantes pueden depender de $c,\delta,p$.

Para toda recta vectorial $L$ sobre $\mathbb F_q$ se tiene

$$
                  |W\cap L|\le 1/(\delta\rho').                 \tag{1}
$$

En efecto las clases de $W\cap L$ particionan $a+W$ en subconjuntos de rectas paralelas y cada una contiene a lo sumo $1/\delta$ puntos de $A'$. Si $w\in W$ no es nulo, el núcleo de $v\mapsto\det(w,v)$ en $W$ es $W\cap\mathbb F_q w$. De (1) y $\dim W=m+O(1)$ se sigue que el subespacio $\det(w,W)$ tiene codimensión en $\mathbb F_q$ acotada por una constante $b$ independiente de $w$ y $m$.

Identificamos los caracteres aditivos con los funcionales lineales $\ell:\mathbb F_q\to\mathbb F_p$, mediante $\chi_\ell(t)=\exp(2\pi i\ell(t)/p)$. Sea $B_\ell(u,v)=\ell(\det(u,v))$ sobre $W$. Para cada umbral fijo $M$, el subespacio generado por todos los $\ell$ tales que $\operatorname{rank} B_\ell\le M$ tiene dimensión a lo sumo $b$ si $m$ es suficientemente grande. En caso contrario habría $b+1$ funcionales independientes de ese rango máximo. Los radicales de sus formas tienen intersección de codimensión a lo sumo $(b+1)M$ en $W$. Contiene por tanto algún $w\ne0$. Todos los funcionales elegidos anulan $\det(w,W)$, contradicción con su codimensión.

Elijamos el mayor $j\le b$ para el cual, a lo largo de una subsucesión y con un umbral fijo, hay $j$ funcionales independientes de rango acotado por ese umbral. Se permite $j=0$. Sobre esta subsucesión sea $E$ el espacio generado por los elegidos. El rango mínimo fuera de $E$ tiende a infinito. De otro modo, pasando a una subsucesión y aumentando el umbral, se obtendría otra familia de tamaño $j+1$, contradiciendo la maximalidad o la cota $b$. Sea $W_0$ la intersección de los $j$ radicales, de codimensión $O(1)$ en $W$. Las formas de $E$ se anulan en $W_0\times W_0$. Las de fuera tienen rango tendiente a infinito, uniformemente, incluso al restringir a $W_0$, pues el rango sólo puede caer en el doble de la codimensión.

En alguna clase $t+W_0$ las filas de $A'$ tienen densidad al menos $\rho'$. Trasladarlas a $W_0$, sustituyendo el dominio de $t+u$ por $E_{t+u}-\det(t,u)$, mantiene la condición de cruces. Esto usa $\det(t+u,t+v)=\det(u,v)+\det(t,v)-\det(t,u)$. En la identidad de Fourier sobre las filas restantes, cada funcional de $E$ contribuye el módulo al cuadrado de una media, y el trivial al menos $\delta^2$.

Para cualquier otro funcional, la norma del operador de fases sobre todo $W_0$ con medida uniforme vale $p^{-r_0/2}$, donde $r_0$ es el rango de la forma restringida. En efecto el núcleo de $KK^*$ es el indicador de la coincidencia en el cociente por el radical, por ortogonalidad. El operador de ese núcleo es $p^{-r_0}$ veces la proyección de promediado en clases del radical. La norma sobre las filas seleccionadas, con medida uniforme propia, es por tanto a lo sumo $(\rho')^{-1} p^{-r_0/2}=o(1)$. Por Parseval todas estas contribuciones juntas son $o(1)$ en valor absoluto. La media de cruces es así $\ge\delta^2-o(1)$, imposible porque sólo aportan las parejas de una misma fila y tenemos $\rho'|W_0|\to\infty$ filas como mínimo. Esto completa la prueba.

Referencias para los dos teoremas de estructura usados en el paso final. Las formas cualitativas de Balog–Szemerédi–Gowers y del teorema de Freiman en grupos abelianos generales pueden consultarse en Tao y Vu, *Additive Combinatorics*, y en [Green y Ruzsa, Freiman's theorem in an arbitrary abelian group](https://arxiv.org/abs/math/0505198).
