# Dos acciones conjugadas y la dificultad con las tres direcciones

28-XII-2026. Investigación del problema 810. El [teorema 1.1 de Ziegler](https://arxiv.org/abs/2612.23315v2), segunda prueba de un resultado de Astra, da un inverso para la norma de caja en $V^2$ en las tres direcciones $(1,0),(0,1),(1,-1)$, con $V$ un espacio vectorial finito sobre un cuerpo primo fijo. También el resultado del [trabajo complementario](https://arxiv.org/abs/2612.22494) sobre dos acciones presupone conmutación. Aquí se precisa dónde falla el paso inmediato a esas herramientas y se calculan dos versiones finitas de la dificultad.

## 1. Equivalencia con una familia de involuciones

Partimos de la segunda formulación de [conmutadores](../../../notes/commutators.md). En $r$ filas hay dominios $D_i\subseteq Y$ y biyecciones $P_i:Y\to Z$, $|Y|=|Z|=N$, tales que
$$
             P_i D_j\cap P_j D_i=\varnothing \qquad(i\ne j).           \tag{1}
$$
Se puede recortar a un número $r$ de filas potencia de dos, con pérdida a lo sumo dos en su proporción, manteniendo las de mayor dominio. En los límites de densidad suponemos $r\to\infty$. Póngase $V=\mathbb F_2^m$, $r=2^m$ con $m\ge1$, identifíquense las filas con $V$ y escríbase $F(i,y)=1_{D_i}(y)$.

En $V\times Y$ actúan las traslaciones $T_h(i,y)=(i+h,y)$ y sus conjugadas $S_h=P^{-1}T_hP$, donde $P(i,y)=(i,P_i y)$ y en $V\times Z$ se usa la traslación en la primera variable. Por separado cada familia es una acción de $V$. Definamos $R_h=T_h S_h T_h$. Entonces
$$
          R_h(i,y)=(i+h,P_i^{-1}P_{i+h}y),\qquad R_h^2=1.
$$
Para $h\ne0$, la condición $F\cdot(F\circ R_h)=0$ equivale exactamente a (1) para las parejas $j=i+h$. En particular,
$$
   \mathbb E_h \langle F,F\circ R_h\rangle = \|F\|_2^2/r.              \tag{2}
$$
El producto escalar se normaliza en $V\times Y$.

Si $T_h$ y $S_h$ conmutan para todo $h$, ya se tiene $R_h=S_h$. El promedio sobre $S_h$ es una proyección ortogonal que fija las constantes, por lo que (2) es al menos $(\mathbb EF)^2$. Basta incluso que
$$
   \mathbb E_h\Pr_{i,y}[T_h S_h(i,y)\ne S_h T_h(i,y)]\to0
$$
para excluir densidad positiva. En general dicho promedio es la probabilidad, para $i,j,y$ uniformes, de que $(P_i^{-1}P_j)^2 y\ne y$. La relación (1) no exige que los cocientes sean involuciones. En particular las traslaciones $P_i y=y+i$ con los índices recorridos en un grupo cíclico de tamaño $2^m$ (reenumerados por $V$) tienen dicho promedio $1-2/r$. Pueden usarse con $D_i=\{0\}$ para satisfacer (1). Este ejemplo sólo explica la ausencia de una identidad automática, no es denso.

## 2. Cálculo espectral sin imponer conmutación

Para $\alpha\in V$ pongamos $\chi_\alpha(i)=(-1)^{\alpha\cdot i}$,
$$
  v_\alpha(y)=\mathbb E_i\chi_\alpha(i)F(i,y),\quad
  B_\alpha=\mathbb E_i\chi_\alpha(i)U_i,\qquad (U_i f)(z)=f(P_i^{-1}z).
$$
Los $U_i$ son isometrías entre los espacios de funciones de $Y$ y $Z$ con medida uniforme. Expandiendo por Fourier en $i,j$ la función $K(i,j,z)=F(i,P_j^{-1}z)$, su coeficiente en $(\alpha,\beta)$ es $B_\beta v_\alpha$. Por Parseval,
$$
 \sum_{\alpha,\beta}\langle B_\beta v_\alpha,B_\alpha v_\beta\rangle
       =\mathbb E_{i,j,z} K(i,j,z)K(j,i,z)=\|F\|_2^2/r.              \tag{3}
$$
El sumando $\alpha=\beta=0$ es al menos $(\mathbb EF)^2$, ya que $B_0$ conserva la media. En el régimen denso los términos con índices distintos tienen por tanto suma estrictamente negativa de magnitud acotada inferiormente. La suma de los cuadrados de las normas de $B_\beta v_\alpha$ es $\|F\|_2^2$. Esta identidad por sí sola alcanza la cota $\mathbb EF\le(1+1/r)/2$ al usar $2\langle a,b\rangle\ge-\|a\|^2-\|b\|^2$. Promediando la disjunción en (1) sólo sobre $i\ne j$ se obtiene la cota más fuerte $\mathbb EF\le 1/2$.

Es relevante que en (3) se compara una caja con la **traspuesta**, no con una traslación independiente en la tercera dirección. Para una matriz $K(i,j)$ la trasposición es la traslación en $(1,1)$ con parámetro $i+j$, que queda fijado una vez elegida la celda. La estimación de la norma de caja con parámetro uniforme independiente no sirve directamente para esta pareja de factores.

## 3. Una diferencia exacta con las traslaciones binarias

En el caso de las [transversales binarias](transversales.md) sean $S\subseteq V$, $s=a_s+b_s$ y $f=1_S$. Para $s$ fuera de $S$ fijemos $a_s$ arbitrariamente. Una codificación natural, acotada por uno, de los desplazamientos es
$$
                  L(s,t)= f(s)(-1)^{t\cdot a_s}.
$$
Se puede calcular su norma de caja en las tres direcciones de Astra y Ziegler sin aproximación. La diferencia vertical con paso $(0,v)$ da $f(s)(-1)^{v\cdot a_s}$, independiente de $t$. Las otras dos diferencias se vuelven horizontales. Promediando en $v$ resulta
$$
 \|L\|_\Box^8
 =\Pr_{s,u,w}\left[
 \begin{array}{c}
      s,s+u,s+w,s+u+w\in S,\\
      a_s+a_{s+u}+a_{s+w}+a_{s+u+w}=0
 \end{array}\right]
 = \frac{E_+(\{(s,a_s):s\in S\})}{r^3}.
$$
Por la [obstrucción de energía de Xiuzhi Yang](https://github.com/HandsomeSteven666/math-physics/blob/main/erdos-810-rainbow-c4/stage-report-2026-12-25/additive-energy-obstruction/proof.md) el último miembro tiende a cero si se cumple la condición de las transversales. Por el [lema 3.4(b) de Ziegler](https://arxiv.org/abs/2612.23315v2), la correlación de esta codificación con cualquier fase de caja está acotada en valor absoluto por $\|L\|_\Box$ y por tanto tiende uniformemente a cero. El inverso cualitativo no descubre una fase correlacionada en esta codificación. Para usarlo así habría que obtener antes una cota inferior de la norma a partir de la densidad, que por la misma identidad ya resolvería este caso.

La estimación sirve para distinguir la elección del observable y el control efectivo del recuento de cruces. Nada de lo anterior excluye una aplicación a otro observable con dos acciones conmutativas, ni establece la respuesta general de 810.
