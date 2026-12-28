# Acoplar dos marcas del mismo color para localizar los errores de una máscara

28 de diciembre de 2026. Argumento de investigación sobre Erdős 810. El objetivo es controlar a la vez las proyecciones a parejas de filas y de columnas. La máscara auxiliar puede ser de rango bajo sobre cualquier cuerpo. Basta en realidad un control combinatorio de sus emparejamientos sin dos cruces.

## 1. Escalado de un grafo con lazos

Sea $G$ una relación simétrica sobre un conjunto finito $S$, que incluye todos los lazos. Denotamos por $\alpha(G)$ el tamaño máximo de un conjunto sin relaciones entre vértices distintos. Para pesos positivos $\mu_s$, hay números $d_s>0$ tales que
$$
          W_{st}=1_G(s,t)d_s d_t,\qquad
          \sum_t W_{st}=\sum_t W_{ts}=\mu_s.
$$
Además
$$
 \sum_s\frac{d_s^2}{\mu_s}\le\alpha(G),\qquad
 \sum_{s,t}\frac{W_{st}^2}{\mu_s\mu_t}\le\alpha(G).                 \tag{1}
$$

Para obtener los números se minimiza en $\mathbb R^S$
$$
    \frac12\sum_{s,t}1_G(s,t)\exp(v_s+v_t)-\sum_s\mu_s v_s .
$$
El término de los lazos da una cota inferior por una suma de funciones coercivas de una variable. En particular existe mínimo y las derivadas allí se anulan. Vale $d_s=\exp v_s$.

Para la primera cota en (1), se sortean relojes exponenciales independientes de tasas $d_s$. Se conserva cada vértice cuyo reloj sea el primero de su vecindario cerrado. Los conservados forman un conjunto independiente. La probabilidad de conservar $s$ vale
$$
                    \frac{d_s}{\sum_{t:\,sGt} d_t}
                          =\frac{d_s^2}{\mu_s}.
$$
Para la segunda se usa $2d_s d_t/(\mu_s\mu_t)\le d_s^2/\mu_s^2+d_t^2/\mu_t^2$, se multiplica por $W_{st}$ y se suman los dos índices.

En particular, con todas las $\mu_s=1$, la matriz $W$ es simétrica y doblemente estocástica, $\operatorname{tr}W\le\alpha(G)$ y $\|W\|_F^2\le\alpha(G)$. No hay condición de regularidad del grafo aparte de tener todos los lazos.

## 2. La relación sobre las marcas

Sea $A$ el soporte de una tabla propia sobre $X\times Y$ de orden $n$, con $m$ colores, en la que todo rectángulo completo es arcoíris. Los colores definen emparejamientos $M_i$ con biyecciones parciales $p_i$. Sea $B\subset X\times Y$ cualquier máscara auxiliar y definamos
$$
           L=|A\cap B|,\qquad H=B\setminus A,\qquad
           b=\max\{|P|:P\subset B\text{ es un emparejamiento sin dos cruces en }B\}.
$$
Se supone $L>0$. Si una matriz sobre cualquier cuerpo tiene soporte exactamente $B$ y rango $r$, vale $b\le r^2$. Basta restringir a las filas y columnas de $P$, reordenar para que $P$ sea la diagonal y multiplicar entrada a entrada por la traspuesta. La matriz resultante es diagonal invertible y su rango es a lo sumo $r^2$ por desarrollo en términos de rango uno.

En $S_i=M_i\cap B$ se toma el grafo con lazos donde $e=(x,y)$ y $f=(u,z)$ están relacionados si $(x,z)$ y $(u,y)$ pertenecen a $B$. Un conjunto independiente es justamente un emparejamiento del tipo de la definición de $b$, luego $\alpha(G_i)\le b$. Se aplica el apartado 1 con pesos uno y se pone $W_i=0$ sobre las partes vacías. Usaremos la abreviatura $d_e$ para el peso de la única clase de $e$.

Se muestrea $(e,f)$ con ley $W_i(e,f)/L$ sobre todos los colores. Escribamos $e=(X_0,Y_0)$ y $f=(X_1,Y_1)$. Entonces:

* Cada una de $e,f$ es uniforme en $A\cap B$, tienen igual color y su probabilidad de coincidir es a lo sumo $mb/L$.
* Para cualquier $x\ne u$, la probabilidad de $(X_0,X_1)=(x,u)$ es a lo sumo
$$
 \frac{|H_x|+|H_u|}{L},\qquad H_x=\{y:(x,y)\in H\}.
$$
La afirmación correspondiente vale para columnas con las secciones de $H$ por columnas.
* Las dos cruces tienen la misma ley $P$, soportada en $B$. Satisface
$$
        P(H)\ge \frac{1-mb/L}{2},
        \qquad
        \sum_{x,z}P(x,z)^2 \le \frac{m^2 b}{L^2}.                 \tag{2}
$$
Hay cotas simultáneas más locales. Para $x,z$ fijos pongamos
$$
 R_x=\sum_{e:\,X(e)=x} d_e^2,\qquad C_z=\sum_{f:\,Y(f)=z}d_f^2,\qquad
 k_{xz}=\#\{i:\text{hay }e,f\in S_i,\ X(e)=x,\ Y(f)=z,\ eG_i f\}.
$$
Aquí $X(e)$ e $Y(e)$ son la fila y la columna de una celda. Se cumple
$$
 \begin{split}
 &\sum_x R_x=\sum_z C_z\le mb,\qquad
 P(x,z)\le \frac{\sqrt{R_x C_z}}L,\\
 &\sum_{x,z:\,k_{xz}>0}\frac{P(x,z)^2}{k_{xz}}\le \frac{mb}{L^2}.  \tag{3}
 \end{split}
$$

**Demostración.** Las marginales y la coincidencia se obtienen por las sumas por filas y la traza de $W_i$. Para dos filas distintas, una de las dos cruces debe estar en $H$ por la prohibición exacta del tablero original. Al variar el color con ambas filas fijadas las columnas $p_i u$ son distintas, y lo mismo vale para las $p_i x$. Cada posibilidad tiene peso como máximo $1/L$, lo que prueba la cota por las secciones de $H$. Intercambiar las partes da la cota para columnas.

La simetría de $W_i$ da la misma ley para ambas cruces. Siempre que $e\ne f$ alguna está en $H$, lo que da la primera cota de (2). Fijado $(x,z)$, cada color determina a lo sumo una pareja $(e,f)$ que contribuye a $P(x,z)$. Cauchy-Schwarz en los pesos $d_e d_f$ da la primera línea de (3), usando también la traza. La desigualdad de Cauchy-Schwarz sobre los $k_{xz}$ sumandos da la segunda por las normas de Frobenius de los $W_i$. Como $k_{xz}\le m$, se deduce la cota restante de (2). $\square$

## 3. Consecuencias para errores concentrados

Para todo $D\subset X\times Y$ las cotas anteriores dan
$$
     P(D)\le \frac{\sqrt{mb\sum_{(x,z)\in D} k_{xz}}}{L}.
$$
Si $\Gamma\subseteq X$ y $\Delta\subseteq Y$, las marginales de las marcas dan además
$$
     P((\Gamma\times Y)\cup(X\times\Delta))
                \le n(|\Gamma|+|\Delta|)/L .
$$
En particular, si $L\ge\delta n^2$, $m\le Cn$ y $b=o(n)$, retirar de $H$ hasta $\delta n/16$ filas y columnas en total deja, para $n$ grande, una suma de $k_{xz}$ de orden al menos $n^3/b$. En los huecos supervivientes se tienen al menos $\Omega_{\delta,C}(n^2/b)$ posiciones. También se puede restringir a $k_{xz}\ge c_{\delta,C} n/b$ y conservar esas dos cotas, escogiendo $c_{\delta,C}$ suficientemente pequeño.

Hay una versión de entropía. El valor $H_{\rm ent}(f\mid e)$ en logaritmos naturales es al menos
$$
             \log\frac{L}{mb}.
$$
En efecto la probabilidad media de coincidencia de dos extracciones independientes de $f$ dado $e$ es $\sum_i\|W_i\|_F^2/L\le mb/L$. Se usa Jensen en la información propia $-\log W_i(e,f)$. La misma cota vale para la entropía de $X_1$ o $Y_1$ dado $e$, pues cualquiera de ellos recupera $f$ en su color.

Para $B$ de rango de soporte $r=n^{o(1)}$, la pérdida de entropía frente a $\log n$ es $o(\log n)$. Si además $|H|=o(n^2)$, las cruces caen con probabilidad acotada inferiormente en ese conjunto pequeño, a pesar de que las marginales de las marcas son uniformes. Las cotas (2) y (3) sólo lo hacen imposible cuando el conjunto de huecos o el número de colores que lo presencian son suficientemente pequeños comparados con $b$. Una aproximación arbitraria con $|H|/n^2\to0$ podría converger más lentamente. El argumento no demuestra la inexistencia de las tablas densas de 810.

## 4. Control finito

[verifica_acoplamiento_huecos.py](verifica_acoplamiento_huecos.py) aproxima los escalados de 440 grafos aleatorios con pesos y de 400 máscaras auxiliares sobre el ejemplo cíclico de orden siete. La comprobación de las proyecciones usa como cota el máximo de los números de independencia de los $G_i$, que puede ser menor que $b$ y basta en la prueba. Se reproducen las [cuentas](verificacion_acoplamiento_huecos.txt) con *python3 -B verifica_acoplamiento_huecos.py*. La semilla es 8102853 y la tolerancia de las desigualdades es $2\cdot10^{-10}$. La demostración del escalado y sus propiedades no depende de la convergencia numérica.
