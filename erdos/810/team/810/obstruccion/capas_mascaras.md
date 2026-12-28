# Separación de tres escalas de la máscara y los dos sentidos de un color

28 de diciembre de 2026. Argumento de investigación para el problema 810. Complementa la [descomposición en norma de caja](../orquestador/descomposicion_caja.md) con una matriz de entradas en $[0,1]$. Se obtienen la ley de los tres estados de una pareja de filas y las dos matrices de covarianza que reparten su varianza, frente a pruebas de rango creciente. Los dos sentidos de un color se tratan juntos. El enunciado permite correlación negativa dentro de la parte dispersa del espectro.

## 1. Notación

Se trabaja en partes de tamaño $n$, completando con posiciones vacías. La matriz binaria $A$ indica el soporte de una tabla propia sobre $X\times Y$. Cada color $i$ define una biyección parcial $p_i$ de filas en columnas con dominio $S_i$. Los gráficos son disjuntos y los cruces de dos celdas distintas de un mismo color nunca están ambos ocupados.

Para cualquier matriz $F$ en $X\times Y$, se escribirá $F_i(x,u)=F(x,p_i u)$ sobre $S_i^2$ y cero fuera. Las medias sobre un color se normalizan por $n^2$, también si el dominio es pequeño. Sobre su dominio se cumple
$$
          A_i\circ A_i^\top=I,
          \qquad A_i+A_i^\top\le J+I
          \tag{1}
$$
con producto entrada a entrada y orden entrada a entrada. Para la descomposición que sigue, $U_i\simeq V_i$ significa
$$
 \sup_i\sup_W n^{-2}|\langle W,U_i-V_i\rangle|=o(1),
 \qquad |W|\le 1,\quad \operatorname{rank}W\le k^a,             \tag{2}
$$
para cada $a$ fijo, con $k=k_n$ precisado en cada resultado. No hay ninguna exigencia de independencia entre los pesos $W$, el color y la tabla. El producto escalar es el de Frobenius sin normalizar. La notación sin índice aplicada a matrices en $X\times Y$ tiene el mismo significado, sin supremo en $i$.

## 2. Aproximación acotada para las dos orientaciones

**Proposición.** Fijada cualquier sucesión $b=b_n\to\infty$ con $b=n^{o(1)}$, se pueden encontrar $k=n^{o(1)}$, $k\ge b$, y una matriz $B$ tales que
$$
     0\le B\le1,\qquad \operatorname{rank}B\le k,
     \qquad A\simeq B.                                           \tag{3}
$$
En particular, $A_i\simeq B_i$ y $A_i^\top\simeq B_i^\top$. Para todo color la ley de los tres estados de una pareja de filas distintas cumple, en el sentido de (2),
$$
 (1_{10},1_{01},1_{00})\simeq
 (B_i,B_i^\top,J_{S_i^2}-B_i-B_i^\top),                           \tag{4}
$$
donde los bits observados son $A_i(x,u),A_i(u,x)$. Se ponen a cero los tres indicadores fuera de $S_i^2$ y en la diagonal. El tercer término del segundo miembro tiene parte negativa de media absoluta $o(1)$ uniformemente en el color.

**Prueba de (3).** Sea $0<\epsilon<1$. Si una matriz actual $G$ con entradas en $[0,1]$ y rango a lo sumo $r$ presenta correlación normalizada mayor que $\epsilon$ en valor absoluto entre $A-G$ y una prueba de entradas en $[-1,1]$ de rango a lo sumo $r^{\lceil1/\epsilon\rceil}$, se cambia el signo de la prueba $W$ si hace falta. Se pasa a $G+\epsilon W$, cuya distancia cuadrática media a $A$ ha bajado en al menos $\epsilon^2$. Recortarla a $[0,1]$ no puede aumentar esa distancia.

Se realiza ese recorte aproximado mediante un polinomio de grado $d=d(\epsilon)$ con imagen en $[0,1]$ en $[-1,2]$ y error uniforme a lo sumo $\epsilon^2/8$. Por ejemplo, sirve un polinomio de Bernstein de la función de recorte, previa reparametrización afín del intervalo. El error en la distancia cuadrática media es a lo sumo $\epsilon^2/4$. Aplicar un polinomio de grado $d$ entrada a entrada aumenta el rango $t$ a lo sumo a $(1+t)^d$, desarrollando los productos de matrices de rango uno.

Empezamos con $G=0$, $r=\lceil b\rceil$, y tras cada paso sustituimos el tope de rango $r$ por $(1+r+r^{\lceil1/\epsilon\rceil})^d$. Hay a lo sumo $2/\epsilon^2$ pasos. Para $\epsilon$ fijo el tope final $k$ es $(2+b)^{O_\epsilon(1)}$, que es $n^{o(1)}$. Haciendo $\epsilon$ tender a cero bastante lentamente obtenemos (3), con $k$ igual al tope del paso donde se detiene el proceso.

La biyección permite convertir cualquier prueba de $A_i-B_i$ en otra del mismo rango y cota en las entradas para $A-B$, con ceros fuera de las filas y columnas correspondientes. La afirmación para la traspuesta se deduce igual. La fórmula (4) sale de (1) y del coste $O(1/n)$ de la diagonal. Finalmente, para $V_i=B_i+B_i^\top-J_{S_i^2}$ podemos probar la segunda desigualdad de (1) con $(V_i)_+$. En efecto es acotada y se aproxima uniformemente en cada precisión fija por un polinomio en $V_i$ de rango $k^{O(1)}$. Se obtiene $\mathbb E (V_i)_+^2=o(1)$ uniformemente en $i$. Esto prueba la afirmación sobre la parte negativa. $\square$

En esta prueba, y en la siguiente, el significado de (2) permite multiplicar por un número fijo de copias de $B_i,B_i^\top$, o por cualquier función continua fija de esas entradas. Para la última afirmación basta aproximar por polinomios y acotar en media absoluta las matrices que se evalúan.

## 3. Compatibilidad con la norma de caja

Hay una elección simultánea de $k\to\infty$, $B$ como en (3), sin prescribir ahora el mínimo $b$, y de dos matrices $L,R$ tales que
$$
 A=B+L+R,\qquad \operatorname{rank}L=o(n),\qquad
 J(R)=o(1),                                                     \tag{5}
$$
con $J$ la octava potencia de la norma de caja definida en [descomposicion_caja.md](../orquestador/descomposicion_caja.md). Se tienen $L_i\simeq0$, $R_i\simeq0$ y, para $L_i^*$ igual a $L_i$ o a su traspuesta y $R_i^*$ cualquiera de las dos posibilidades independientemente,
$$
                   L_i^*\circ R_i^*\simeq0.                     \tag{6}
$$

Para verlo se usa en $A$ la truncación singular $A=D+M+Q$ de esa nota, con
$$
  \operatorname{rank}D=o(n),\qquad \|M\|_F=o(n),\qquad
  \|Q\|_{\mathrm{op}}\|D\|_*=o(n^2),\qquad J(M+Q)=o(1).
$$
También se puede pedir $\|Q\|_{\mathrm{op}}=o(n)$, ya que el umbral es $C\sqrt n$ y $C$ puede crecer arbitrariamente despacio en su prueba. Ponemos $R=M+Q$, $L=D-B$. Tomamos $k\to\infty$ bastante despacio para que cualquier potencia fija de $k$ por los cocientes $\|Q\|_{\mathrm{op}}/n$ y $\|Q\|_{\mathrm{op}}\|D\|_*/n^2$ tienda a cero. Esto es compatible con la prueba de (3), tomando por ejemplo $b=\lceil1/\epsilon\rceil$ y haciendo tender $\epsilon$ a cero por diagonalización. El término $M$ cuesta $o(1)$ en cualquier producto normalizado con una matriz de norma de Frobenius $O(n)$ y una prueba acotada.

La prueba para $Q_i$ con $W$ de (2) usa $\|W\|_*\le k^{a/2}n$ y la dualidad nuclear-operador. Para (6) se requiere
$$
    \|W\circ D_i^*\|_* \le \sqrt{\operatorname{rank} W}\,\|D\|_* .
$$
En efecto, se desarrolla $D_i^*$ por sus valores singulares. El producto de $W$ con cada término $uv^\top$ de vectores unitarios tiene rango a lo sumo el de $W$ y norma de Frobenius a lo sumo uno. Restringir y trasponer no aumenta la norma nuclear. Para $W\circ B_i^*$ basta la cota $n k^{(a+1)/2}$ por rango y entradas. Con esto queda probado (6). Como $A_i\simeq B_i$ y $R_i\simeq0$, queda también $L_i\simeq0$.

## 4. Las dos covarianzas

Para cada posición de $S_i^2$ escribimos los vectores columna $b=(B_i,B_i^\top)^\top$, $l=(L_i,L_i^\top)^\top$, $r=(R_i,R_i^\top)^\top$, evaluados en la posición. Se tiene, componente a componente,
$$
                 ll^\top+rr^\top \simeq
                 \operatorname{diag}(b)-bb^\top.                 \tag{7}
$$
La igualdad procede de (1) al desarrollar los dos productos de la ocupación, usando (3), (6), y el hecho de que los cuadrados de sus entradas son las propias entradas. De nuevo las excepciones de la diagonal tienen media $O(1/n)$. Las dos matrices del primer miembro son semidefinidas positivas punto por punto. Por tanto para toda prueba no negativa de (2) ambas contribuciones quedan dominadas en forma cuadrática por el segundo miembro, con error $o(1)$ en media. Se permite evaluar la forma en vectores acotados que dependan continuamente de $b$.

En particular, para $s=B_i+B_i^\top$, sobreviven las dos estimaciones
$$
\begin{aligned}
 (L_i+L_i^\top)^{\circ 2}+(R_i+R_i^\top)^{\circ 2}
          &\simeq s(1-s),\\
 (L_i-L_i^\top)^{\circ 2}+(R_i-R_i^\top)^{\circ 2}
          &\simeq s-(B_i-B_i^\top)^{\circ 2}.
\end{aligned}
$$
Todos los productos en estas dos líneas son escalares por posición. Cerca de saturación, donde $s$ se acerca a uno, las partes simétricas de **ambas** contribuciones son pequeñas en media cuadrática. Por ejemplo, para un $0<\delta<1$ fijo se acota la media de cada cuadrado simétrico restringida a $s\ge1-\delta$ por $2\delta+o(1)$, intercalando un peso continuo que es uno en esa región y cero cuando $s\le1-2\delta$.

## 5. Alcance

La primera parte vale con $k$ mayor que cualquier escala subpolinómica elegida de antemano. La separación adicional (5)–(7) sólo se ha probado para una escala divergente suficientemente lenta. A diferencia de la truncación singular sola, $B$ está acotada y permite condicionamiento por sus valores. A diferencia de $B+L$, no se sabe que $B$ baste para reproducir los patrones simultáneos de muchos colores.

La identidad (7) sigue permitiendo que una proporción positiva de la covarianza cruzada negativa proceda de $R$. Cuando las dos probabilidades se mantienen separadas de la saturación no obliga a que sus partes simétricas sean pequeñas. Por otro lado, (3) y (4) solas sólo usan la prohibición salvo conjuntos de $o(n^2)$ excepciones por color. La [barrera hereditaria](defecto_hereditario.md) muestra la relevancia de aprovechar los lazos y la prohibición exacta al intentar completar la prueba.
