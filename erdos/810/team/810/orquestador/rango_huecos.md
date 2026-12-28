# Rango de los cruces con dos huecos

28 de diciembre de 2026. Argumento candidato sobre la condición exacta de Erdős 810. Se combina [la prueba de entropía de intercambios](../../../notes/swap-entropy.md) con una transformación racional de matrices y una versión de las [firmas con errores](../../../notes/swap-lists.md) que admite grupos de filas cercanas. Se obtiene una condición necesaria en el régimen de colores casi perfectos y máscaras de rango aproximado lineal.

## Resultado

Para una matriz real $Z$ de orden $n$, sean $\sigma_j(Z)$ sus valores singulares con las convenciones euclídeas y
$$
     K(Z)=\sum_j \min(\sigma_j(Z)^2,n)
          =\min_{Z=U+V}\big(n\operatorname{rank} U+\|V\|_F^2\big).
$$
La igualdad se sigue del teorema de Eckart-Young, o truncando la descomposición singular en $\sqrt n$.

Sea $A$ la matriz binaria de una tabla propia con $m\le Cn$ colores, en la que todo rectángulo completo tiene cuatro colores distintos. Para el color $i$ escribimos $p_i$ para la biyección entre sus filas $D_i$ y sus columnas. Sea $H_i$ la matriz binaria sobre las filas que vale uno en $(x,u)\in D_i^2$ si
$$
            A(x,p_i u)=A(u,p_i x)=0
$$
y cero fuera de esas parejas. Si $K(A)\ge\rho n^2$ para $\rho>0$ fijo, se tiene
$$
   \frac1m\sum_i\left(1-\frac{|D_i|}{n}+\frac{K(H_i)}{n^2}\right)
           \ge \frac{c(C,\rho)}{(\log n)^2}                     \tag{1}
$$
para $n$ suficientemente grande. En particular, si la fracción media de filas ausentes por color es $o(1/(\log n)^2)$, el rango medio de $H_i$ es al menos $c'n/(\log n)^2$. El resultado sigue siendo útil para aproximaciones de rango bajo de $H_i$, con el coste de Frobenius que figura en $K$.

La hipótesis $K(A)\ge\rho n^2$ equivale, salvo cambios de constantes, a que hay constantes $a,b>0$ con $\sum_{j>an}\sigma_j(A)^2\ge bn^2$, en orden decreciente. Una implicación se obtiene descartando los $\lfloor\rho n/2\rfloor$ primeros términos del propio $K$. Para la otra, si $\sigma_{\lfloor an\rfloor+1}^2>n$ bastan los primeros valores, y en caso contrario la cola aporta toda su energía.

## Transformación racional

Usaremos
$$
      F(Z)=Z(1+Z^\top Z/n)^{-1}.
$$
Se cumple
$$
      \|F(Z)-F(W)\|_F^2\le K(Z-W).                              \tag{2}
$$
Para verlo ponemos $X=Z/\sqrt n$, $Y=W/\sqrt n$. Sea $P_X$ la proyección ortogonal sobre las columnas de la isometría $C_X=\begin{pmatrix}X\\ I\end{pmatrix}(1+X^\top X)^{-1/2}$, usando el bloque identidad en la parte inferior. Una isometría sobre el complemento ortogonal para $Y$ es $E_Y=\begin{pmatrix}I\\ -Y^\top\end{pmatrix}(1+YY^\top)^{-1/2}$. Se tiene
$$
 \|P_X-P_Y\|_F^2=2\|E_Y^\top C_X\|_F^2,\qquad
 E_Y^\top C_X=(1+YY^\top)^{-1/2}(X-Y)(1+X^\top X)^{-1/2}.
$$
El primer hecho sigue tomando trazas. Los valores singulares de la última expresión están acotados por uno y por los de $X-Y$ término a término. Los bloques no diagonales de $P_X$ son $F(Z)/\sqrt n$ y su traspuesta, lo que da (2).

Sea $B=F(A)$ y $f=\operatorname{clip}_{[-1,1]} B$ entrada a entrada. La norma de operador de $B$ es a lo sumo $\sqrt n/2$ y sus normas euclídeas por fila y por columna son a lo sumo $\sqrt n$, por las fórmulas a derecha e izquierda de la transformación. En las posiciones de $A$ se tiene
$$
   \langle A,f\rangle_F
      \ge \langle A,B\rangle_F-\tfrac14\|B\|_F^2
      \ge \tfrac34\langle A,B\rangle_F\ge\tfrac38K(A).         \tag{3}
$$
En efecto $t-\operatorname{clip}(t)\le t^2/4$ y la contribución a $\langle A,B\rangle_F$ de un valor singular $s$ es $s^2/(1+s^2/n)$.

## Un lema de entropía para matrices recortadas

Tomemos permutaciones $p_i$ entre dos conjuntos de tamaño $n$, con una ley finita, y subconjuntos marcados $M_i$ de sus gráficos tales que $\Pr(e\in M_i)\le C_1/n$. Sea $R_i(x,y)=(p_i^{-1}y,p_i x)$. Supongamos que $f=\operatorname{clip}_{[-1,1]} B$ donde $\|B\|_{\rm op}\le\sqrt n$, y que
$$
            \gamma=\mathbb E_i n^{-1}\sum_{e\in M_i}f(e)\ge\gamma_0>0.
$$
Entonces
$$
     s^2=\mathbb E_i\|f+f\circ R_i\|_2^2
          \ge c(C_1,\gamma_0)/(\log n)^2,                       \tag{4}
$$
donde $\|\cdot\|_2$ usa la probabilidad uniforme en el tablero. La ganancia frente a la [estimación para funciones arbitrarias](../../../notes/swap-entropy.md) proviene de que las filas de energía apreciable tienen un número acotado de vecinas próximas.

**Vecindades.** Fijemos $0<\theta<1/4$ y una precisión $\epsilon>0$ con $\sqrt{2\epsilon}\le\theta^2/2$. Llamemos próximas a dos filas de $f$ a distancia media absoluta a lo sumo $\epsilon$. Para cada fila $a$, hay a lo sumo $J=4/\theta^4$ filas próximas $a'$ con $\|f(a',\cdot)\|_2\ge\theta$. En efecto, para cada una
$$
   n^{-1}\langle f(a,\cdot),B(a',\cdot)\rangle
       \ge\theta^2-\sqrt{2\epsilon}\ge\theta^2/2.
$$
Aquí usamos que $f(a',y)B(a',y)\ge f(a',y)^2$ y la cota euclídea $\sqrt n$ de las filas de $B$. Las sumas de cuadrados de esos productos normalizados sobre $a'$ no exceden uno por la cota de operador. El mismo argumento funciona para columnas.

Dado un punto verdadero $(a,b)$ y una predicción $(a',b')$ con ambas coordenadas próximas, usemos el valor $f(a',b')$ si las dos coordenadas predichas tienen norma al menos $2\theta$ en $f$ y cero en otro caso. Hay una cota $G(a,b)$ para el error respecto de $f(a,b)$, válida **a la vez** para todas esas predicciones, con
$$
                       \|G\|_1\le 6\theta+(J+J^2)\epsilon.       \tag{5}
$$
Si se devuelve cero, al menos una coordenada verdadera tiene norma menor que $3\theta$, y la integral de $|f|$ en la unión de esas filas y columnas es a lo sumo $6\theta$. En otro caso las cuatro coordenadas tienen normas al menos $\theta$. Se suman como mayorante los errores $|f(a,b)-f(a',b)|$ sobre todas las filas próximas de norma al menos $\theta$, con coste medio a lo sumo $J\epsilon$. Para el segundo cambio se suman los errores $|f(a',b)-f(a',b')|$ sobre ambas listas. Cada $a'$ aparece en la lista de a lo sumo $J$ filas verdaderas con norma al menos $\theta$, por simetría de la proximidad. Para cada $b$ hay a lo sumo $J$ opciones de $b'$, y la suma normalizada en $a'$ para una de ellas cuesta a lo sumo $\epsilon$. Esto da el último término de (5).

**Descripción del producto.** Supongamos por contradicción que $s\log n\to0$. Tomemos $L$ par de orden $M(\log n)^2$, para una constante grande $M$ que se fijará después, e índices independientes $i_1,\ldots,i_L$. Para cualquier producto $P$ de $t$ pasos consecutivos se tiene
$$
       \mathbb E\|f\circ P-(-1)^t f\|_1\le\sqrt t\,s=o(1).
$$
En efecto con $T=\mathbb E_i R_i$ se obtiene para el cuadrado de la norma $L^2$ en esperanza $2\langle f,(1-(-T)^t)f\rangle\le t s^2$ por autoadjunción y $1-u^t\le t(1-u)$ en $[-1,1]$.

Escribamos $U=R_{i_L}\cdots R_{i_1}$, de modo que $U(x,y)=(u(x),v(y))$. Se muestrean independientemente $k=\lceil K\log n\rceil$ filas y $k$ columnas con reemplazo. Sea $S$ el muestreo y $Z$ la lista de las imágenes por $u$ y $v$. Entonces $H(Z\mid S)\le2k\log n$. Para cada fila $x$ se predice $u(x)$ tomando la fila $a'$ que minimiza la media sobre las columnas muestreadas $y$ de
$$
                         |f(a',v(y))-f(x,y)|.
$$
Los empates se resuelven de modo fijo. Análogamente se predice $v(y)$. Condicionadas al producto, las columnas imagen son uniformes e independientes, y lo mismo vale para las filas imagen. Por Hoeffding y una unión sobre parejas, si $K$ es suficientemente grande en función de $\epsilon$, todas las distancias empíricas de filas y de columnas de $f$ en las listas imagen están a distancia a lo sumo $\epsilon/4$ de las verdaderas salvo con probabilidad $o(1)$. La fracción esperada de filas cuya discrepancia en la prueba de la imagen verdadera supera $\epsilon/4$ es $o(1)$ por la cota para $U$. En las restantes la imagen predicha tiene distancia verdadera a la imagen correcta a lo sumo $3\epsilon/4$ por la desigualdad triangular. Lo mismo vale para las columnas. La suma de los números de coordenadas mal aproximadas es por tanto $o(n)$ en esperanza.

**Índice oculto.** Por la regla de la cadena hay un $j$ con
$$
 I(i_j;Z\mid S,i_1,\ldots,i_{j-1})\le2k\log n/L .
$$
Sea $Q=R_{i_{j-1}}\cdots R_{i_1}$ y $V=UQ^{-1}$. Para un índice de prueba $i$ usemos la media $n^{-1}\sum_{e\in M_i} f(Ve)$. Su versión calculable aplica la predicción de $U$ a $Q^{-1}e$ y la regla de (5). Los errores de coordenadas de $U$ cuestan $o(1)$ en esperanza, porque $Q^{-1}M_i$ siempre es un emparejamiento, aun con elección dependiente de la palabra.

Si $i=i_j$ entonces $Ve$ sobre $M_i$ coincide con la acción de la subpalabra posterior a $j$, independiente de $i$. Si $i$ es fresco e independiente, $V$ mismo es independiente de $i$. En los dos casos (5) cuesta en esperanza a lo sumo $C_1\|G\|_1$ por dispersión de las marcas y por ser estos productos biyecciones. También las esperanzas de las dos medias verdaderas difieren respectivamente de $(-1)^{L-j}\gamma$ y $(-1)^{L-j+1}\gamma$ en $o(1)$, por la misma dispersión y la cota de las subpalabras. Así, por Pinsker aplicado al test calculable, de valor absoluto a lo sumo uno,
$$
            2\gamma_0\le2C_1\|G\|_1+2\sqrt{k\log n/L}+o(1).
$$
Fijamos $\theta$ y luego $\epsilon$ para que el primer término sea menor que $\gamma_0/2$, después $K$ para el muestreo y por último $M$ grande para que el segundo sea menor que $\gamma_0/2$. La contradicción demuestra (4).

## Aplicación

Volvemos al tablero y completamos arbitrariamente cada $p_i$ a una permutación. Para $i$ uniforme y las marcas originales se tiene $C_1=1/\rho$ como cota en la hipótesis, pues $mn\ge\|A\|_F^2\ge K(A)$. Por (3) se puede tomar $\gamma_0=3\rho/(8C)$. La transformación $F$ conmuta con las permutaciones de filas y columnas y con la trasposición, y es impar. El recorte es impar y de Lipschitz uno. Aplicando (2) a $A$ y $-A\circ R_i$ se obtiene
$$
      n^2 s^2\le \mathbb E_i K(A+A\circ R_i).
$$
Tras reordenar las columnas mediante $p_i$, en la región $D_i^2$ la suma $A+A\circ R_i$ coincide con $\mathbf 1-H_i$ salvo la diagonal marcada donde excede en uno. Aquí se usa que ningún cruce distinto puede estar ocupado en ambos sentidos. Fuera de la región, la diferencia respecto de $\mathbf 1-H_i$ tiene valor absoluto a lo sumo uno. Por tanto
$$
    K(A+A\circ R_i)\le n+2K(H_i)+2n+4n^2(1-|D_i|/n).
$$
En efecto se incluye la matriz de unos en la parte de rango bajo y se usa la desigualdad del cuadrado de una suma en el resto. Junto con (4) esto da (1).

La estimación permite una fracción constante de filas ausentes y también huecos de rango aproximado grande. Tampoco fuerza por sí sola el rango aproximado lineal de $A$. Esas dificultades quedan para el enunciado general.

## Comprobaciones finitas

Con Python 3, `python3 -B verifica_rango_huecos.py` reproduce la [salida racional](verifica_rango_huecos.out). El [programa](verifica_rango_huecos.py) enumera máscaras binarias y permutaciones de órdenes uno, dos y tres. Comprueba los dos primeros pasos de (3), las dos consecuencias de (2) obtenidas usando por separado rango y Frobenius, y el mayorante final con esos costes separados para $H_i$. No calcula los valores singulares ni sustituye la demostración del lema de entropía.
