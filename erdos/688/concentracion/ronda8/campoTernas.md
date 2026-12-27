# La separación de rangos con unicidad de todas las ternas

Nueva construcción para distinguir los requisitos aritméticos del problema. Se conserva la diferencia de exponentes de [campo](campo.md), pero ahora cada terna de etiquetas tiene a lo sumo un encuentro. Hay dos variantes.

* La primera usa exclusivamente clases afines de codimensión siete. Para una fracción $1-O(1/q)$ de las parejas distintas el recuento es exactamente el producto de densidades y para las demás es cero.
* La segunda repara estos últimos recuentos sin modificar los demás, ni el tamaño de ninguna clase, ni las intersecciones de orden superior. Conserva la aproximación en norma dos y la separación de rangos. Las clases reparadas ya no son literalmente afines.

Se puede trabajar en ambas con un grupo de tamaño $n=q^{19}$ para cualquier primo impar grande $q$. La segunda variante tiene clases de tamaño $n/P$, parejas de tamaño $n/P^2$ con $P=q^7$, ternas únicas, redundancia $O(n/q)$ y cobertura de una fracción $1-O(1/q)$. Cada clase está a distancia relativa $O(1/q)$ de una clase afín. Ninguna construcción da clases de enteros con módulos primos distintos.

## 1. Etiquetas y posiciones

Sea $E=\mathbb F_q^6$ y sea $A$ una matriz alternante invertible de tamaño seis sobre $\mathbb F_q$, por ejemplo tres bloques diagonales de filas $(0,1)$ y $(-1,0)$. Usamos notación $u\cdot Aw=u^tAw$. Ponemos
$$
 G=\{(U,V,W,Y,Z)\in E^3\times\mathbb F_q^2:U_6=0\},
 \qquad \mathcal S=\{(t,u):t\in\mathbb F_q^*,\ u\in E\}.
$$
Para cada etiqueta definimos la clase
$$
 R_{t,u}=\{U+tV+t^2W=u,\qquad Y+tZ=u\cdot AW\}.\tag{1}
$$
Es afín, de cardinal $q^{12}=n/P$. En efecto se pueden elegir libremente $V_1,\ldots,V_5$, $W$ y $Z$. Entonces $V_6=u_6/t-tW_6$ y se determinan $U,Y$.

Dos etiquetas con el mismo $t$ y distinto $u$ no se encuentran. Para $t\ne r$, dos valores prescritos $u,v$ en los parámetros $t,r$ fijan
$$
 V=(v-u)/(r-t)-(r+t)W,\qquad
 U=u-t(v-u)/(r-t)+trW.
$$
Se fija $W_6$ por $U_6=0$ y, para cada una de las $q^5$ elecciones restantes de $W$, se determinan $Y,Z$ por un sistema invertible de dos ecuaciones. Así las intersecciones de dos etiquetas de grupos distintos tienen el tamaño exacto $q^5=n/P^2$. Tres etiquetas que coinciden deben tener parámetros $t$ distintos. Sus primeras ecuaciones determinan $U,V,W$ por interpolación cuadrática y dos de sus segundas ecuaciones determinan $Y,Z$. La unicidad de ternas es exacta.

En cada posición la primera ecuación fija $u$ dado $t$. Al sustituirlo en la segunda, por alternancia se obtiene
$$
 (Y-U\cdot AW)+t(Z-V\cdot AW)=0.
$$
Por tanto el grado $d$ vale $q-1$ en
$$
 H=\{Y=U\cdot AW,\quad Z=V\cdot AW\},
$$
y fuera de $H$ vale cero o uno. Los dos residuos de esa ecuación son uniformes independientes porque lo son $Y,Z$. En particular,
$$
 |H|=n/q^2,\qquad
 |\{d=0\}|=2(q-1)n/q^2,\qquad
 |\{d=1\}|=(q-1)^2 n/q^2.
$$
La redundancia es $(q-2)n/q^2$. En cada fila el contacto con $H$ ocupa exactamente la fracción $1/q$, pues en sus parámetros libres se exige $Z=V\cdot AW$. Dos posiciones tampoco pueden tener en común tres etiquetas, por la unicidad ya probada.

## 2. Restaurar los pares restantes

Faltan $(q-1)\binom{q^6}{2}q^5$ encuentros para tener $q^5$ en cada par de grupos iguales. Es menos de $n/(2q)$, inferior al número de huecos iniciales. Reservamos posiciones vacías distintas para todas estas obligaciones, cada una con exactamente las dos etiquetas necesarias. Cada etiqueta recibe $(q^6-1)q^5<q^{11}$ incidencias nuevas. Se le retira ese mismo número de plazas donde inicialmente era la única etiqueta, lo cual es posible porque hay $(1-1/q)q^{12}$ por etiqueta. No se toca ningún encuentro anterior. Esto demuestra todas las afirmaciones de recuento. La redundancia sube en menos de $n/(2q)$ y los huecos aumentan en esa misma cantidad. La diferencia simétrica entre cada clase y su versión original tiene tamaño $<2q^{11}$.

Con signos arbitrarios en las etiquetas, la suma firmada de indicadores cambia en norma dos por $O(q^{-1/2})$, ya que se afectan $O(n/q)$ lugares de grado original o nuevo a lo sumo dos. También cambia en $O(q^{-1/2})$ la función que registra el signo de la etiqueta única y pone cero en los demás casos. Por tanto las condiciones que se refieran a aproximación de esta última en norma dos o a correlación con matrices de entradas acotadas se transfieren al perfil reparado.

## 3. Cálculo de Fourier en la versión afín

Escribimos $I_{t,u}=1_{R_{t,u}}$ y
$$
 G_{t,u}= I_{t,u}(q1_H-1).
$$
Tomamos caracteres de $G$ con coeficientes $\lambda=(\lambda_U,\lambda_V,\lambda_W,\lambda_Y,\lambda_Z)$, con $\lambda_{U,6}=0$, y la convención $\widehat g(\lambda)=\mathbb E_x g(x)e_q(-\lambda\cdot x)$, $e_q(y)=\exp(2\pi i y/q)$.

Sobre la fila de (1) el coeficiente de $Z$ en la fase lineal es $\nu=\lambda_Z-t\lambda_Y$. Si $\nu=0$, el promedio en $Z$ de $q1_{Z=V\cdot AW}-1$ se anula. Si $\nu\ne0$, queda la media, multiplicada por $1/P$, de una fase con argumento de signo negativo
$$
 \lambda_U\cdot U+\lambda_V\cdot V+\lambda_W\cdot W
 +\lambda_Y u\cdot AW+\nu V\cdot AW,\tag{2}
$$
en las cinco coordenadas libres de $V$ y las seis de $W$. Fijando $W$, la media en esas cinco coordenadas obliga a cinco ecuaciones independientes en $W$, pues los cinco primeros renglones de $A$ son independientes y $\nu\ne0$. En particular
$$
 |\widehat G_{t,u}(\lambda)|\le P^{-1}q^{-5}=q^{-12}.\tag{3}
$$

Hay una restricción adicional. Definamos $b_0=A^{-1}e_6$, con $e_6$ el último vector coordenado. Se cumple $(b_0)_6=b_0\cdot A b_0=0$. En los parámetros libres, el cambio
$$
 W\mapsto W+b_0,\qquad V\mapsto V-t b_0
$$
deja $U$ fijo y conserva $V_6=u_6/t-tW_6$. El cambio de $V\cdot AW$ es $V_6+tW_6=u_6/t$. Para que la media de la fase no se anule, el cambio en (2) ha de ser cero. Esto exige
$$
 (\lambda_W-t\lambda_V)\cdot b_0+\lambda_Zu_6/t=0.\tag{4}
$$
Si $\lambda_Z\ne0$ esta ecuación deja a lo sumo $q^5$ elecciones de $u$ para cada $t$. Si $\lambda_Z=0$ permite a lo sumo un $t$ salvo si $\lambda_W\cdot b_0=\lambda_V\cdot b_0=0$. Luego, para
$$
 v_\lambda=\sum_{t,u}|\widehat G_{t,u}(\lambda)|^2,
$$
se tiene
$$
 \boxed{v_\lambda\le q^{-18}\text{ fuera de }q^{16}\text{ frecuencias},
 \qquad v_\lambda\le q^{-17}\text{ siempre}.}\tag{5}
$$
En particular la masa total de las excepciones es $O(1/q)$.

## 4. Separación de rango

Con signos independientes $\epsilon_{t,u}$ pongamos
$$
 f=\sum_{t,u}\epsilon_{t,u} I_{t,u},\qquad
 b=f1_{d=1},\qquad
 T=\sum_{t,u}\epsilon_{t,u}G_{t,u}=f(q1_H-1).
$$
La esperanza de $\|f-b\|_2^2$ es $(q-1)/q^2$. Por (5) y Hoeffding, se pueden fijar signos tales que a la vez
$$
 \|f-b\|_2^2\ll1/q,\qquad
 |\widehat T(\lambda)|^2\ll v_\lambda\log q\quad\text{para todo }\lambda.
$$
Basta Markov para la primera y la unión sobre $q^{19}$ frecuencias para la segunda. Así $\|T+f\|_1=q\mathbb E_x |f|1_H\le\|f-b\|_2\ll q^{-1/2}$ y la suma de las $m$ mayores energías de Fourier de $T$ es $O((m q^{-18}+q^{-1})\log q)$.

La matriz de $f(x+y)$ tiene rango a lo sumo $P^2=q^{14}$ ya que cada clase tiene $P$ frecuencias. Es una aproximación entera de error cuadrático medio $O(1/q)$ de la matriz de $b(x+y)$, de entradas $0,1,-1$ y energía $1-O(1/q)$. Sin embargo, para toda matriz $B$ de entradas acotadas por uno y rango $m$, usando la proyección sobre sus columnas como en [rango](rango.md),
$$
 |\langle (b(x+y))_{x,y\in G}, B\rangle_n|
 \ll q^{-1/2}+\sqrt{(m q^{-18}+q^{-1})\log q}.
$$
Así, para correlación separada de cero hace falta rango $\gg q^{18}/\log q$. Se conserva este resultado para la matriz de la función trivaluada del perfil reparado por §2. También vale la misma brecha de exponentes con la codificación en el ciclo ordinario de [campo §6](campo.md), pues los costes de esta transferencia son polilogarítmicos.

## 5. Alcance

Se puede restringir la construcción a una subfamilia de masa positiva separada de cero, usando $d,H$ de la familia completa en el testigo y tomando $b$ como el signo de la etiqueta seleccionada solo cuando es única en la familia completa. Sustituir ese criterio por unicidad en la subfamilia cambia la función acotada solo en $H$ y, si se repara, en las posiciones modificadas, de fracción $O(1/q)$.

El ejemplo muestra que incluso la unicidad exacta de ternas, unida a la aproximación de Fourier y a los recuentos por parejas, no descarta la brecha de rango en el nivel cuantitativo de [rango](rango.md). El caso entero sigue teniendo propiedades ausentes aquí. En particular las intersecciones de dos etiquetas deben ser progresiones enteras con diferencia precisamente igual al producto de ambas etiquetas, y sus caracteres individuales tienen denominadores primos coprimos. La reparación de §2 solo conserva la forma afín original en aproximación y no como identidad exacta.
