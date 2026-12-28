# Picos inevitables en truncaciones singulares de máscaras binarias

28 de diciembre de 2026. Barrera para la [descomposición en norma de caja](../orquestador/descomposicion_caja.md) y para la [separación de covarianzas](capas_mascaras.md). No se emplean hipótesis sobre el número de octaedros.

## 1. Resultado

Sea $A_0$ cualquier matriz binaria de orden $n$, con $|A_0|\ge\delta n^2$ unos, donde $\delta>0$ es fija. Para todo $n$ suficientemente grande existe una submáscara $A\le A_0$ con al menos $|A_0|/2$ unos y un conjunto de posiciones $S$ de tamaño $o(n^2)$, tales que **toda** descomposición
$$
 A=G+M+R,\qquad
 \|G\|_*=o(n^{3/2}),\qquad \|M\|_F=o(n),\qquad
 \|R\|_{\rm op}\le n^{3/4-\epsilon}                             \tag{1}
$$
con cualquier $\epsilon>0$ fija satisface
$$
                  \sum_{(x,y)\in S} |G(x,y)|^2
                           \ \ge\ (\delta^2/64-o(1))n^2.         \tag{2}
$$
Aquí $\|\cdot\|_*$ denota la norma nuclear. Las estimaciones se entienden por sucesiones. El conjunto $S$ se elige antes de la descomposición. La retirada de celdas preserva una coloración propia y la condición del problema 810.

En particular, **si** existe una familia densa admisible en el problema 810, existe una tal familia en la que no se puede exigir que $G$ esté uniformemente acotada, ni siquiera que sus cuadrados sean uniformemente integrables, manteniendo (1). Esto abarca las truncaciones con $\operatorname{rank}G=o(n)$, $\|G\|_F=O(n)$ y $\|R\|_{\rm op}=n^{1/2+o(1)}$. Las dos primeras condiciones implican la cota nuclear de (1) por Cauchy–Schwarz. En particular recortar los picos a una constante y sumarlos al término pequeño en Frobenius no funciona en general.

El primer miembro de (2) puede concentrarse precisamente en las posiciones de tamaño divergente. Para cada $K$ fijo, la contribución de $|G|\le K$ en $S$ es $o(n^2)$.

## 2. Un signo con dos tramos singulares

Construimos primero matrices de orden $N=2^{2d+2m}$ con $m\ge1$ y $d$ múltiplo positivo de $2^m$. Trabajamos sobre el cuerpo binario para definir los índices. Todas las matrices de signos y sus normas son reales.

Pongamos $V=\mathbb F_2^m\times\mathbb F_2^m$ y $q(a,c)=a\cdot c$. Tomemos $W=\mathbb F_2^d$ como suma directa de copias de un espacio con base $(e_S)_{S\subseteq [m]}$. En cada copia $E_j$ añade $j$ al conjunto si no estaba y envía el vector a cero si ya estaba. Por su parte $F_j$ quita $j$ si estaba y envía el vector a cero si no. Estas operaciones con índices distintos conmutan. Además
$$
   E_j^2=F_j^2=0,\qquad E_j F_j+F_j E_j=I.
$$
Para $b=(a,c)$ definimos $L_b=\sum_j(a_jE_j+c_j F_j)$. En característica dos
$$
                          L_b^2=q(b)I.                             \tag{3}
$$
Por tanto $L_b$ es invertible para $q(b)=1$, mientras que para $q(b)=0$ la imagen está contenida en el núcleo y el rango es a lo sumo $d/2$.

Para $u,v\in W$ sea $P(u,v)\in V$ la lista de los $u^\top E_jv$ seguida de los $u^\top F_jv$. Así $b\cdot P(u,v)=u^\top L_bv$. En el grupo aditivo $W\times W\times V$ introducimos las funciones
$$
 f(u,v,y)=(-1)^{q(y+P(u,v))},\qquad
 g(u,v,y)=2^m1_{y=P(u,v)},\qquad
 D=(f+g)/2,\quad Q=(f-g)/2 .
$$
Se usan las mismas letras para sus matrices de convolución, es decir, la matriz de $f$ vale $f(s+t)$ en la posición $(s,t)$, y análogamente para las demás. El signo $f$ es positivo en todo el soporte de $g$. En particular $D\ge1/2$ donde $f=1$. La fracción de posiciones no nulas de $g$ es $2^{-2m}$ y $\|g\|_F=N$.

Usamos transformada de Fourier normalizada por la esperanza uniforme. Para $w\in V$ se tiene
$$
 (-1)^{q(w)}=2^{-m}\sum_b (-1)^{q(b)+b\cdot w}.
$$
En efecto, sumar primero en la segunda mitad de $b$ obliga a que la primera mitad sea la segunda de $w$. Análogamente $2^m1_{w=0}=2^{-m}\sum_b(-1)^{b\cdot w}$. Por ello la expansión parcial de $D$ en $y$ contiene sólo los términos con $q(b)=0$ y la de $Q$ sólo aquellos con $q(b)=1$. Cada término presente tiene por coeficiente, salvo signo, $2^{-m}(-1)^{u^\top L_bv}$.

Si una matriz binaria $L$ tiene rango $r$, la función $(-1)^{u^\top Lv}$ tiene $2^{2r}$ coeficientes de Fourier no nulos, todos de módulo $2^{-r}$. Para la frecuencia $(\alpha,\beta)$, promediar en $u$ impone $Lv=\alpha$. De haber soluciones, queda la proporción $2^{-r}$ multiplicada por el promedio de $(-1)^{\beta\cdot v}$ sobre una clase del núcleo. Este promedio vale $\pm1$ si $\beta$ anula el núcleo y cero en otro caso.

Los caracteres del grupo diagonalizan las matrices de convolución, con autovalores $N$ veces los respectivos coeficientes de Fourier. Por (3) obtenemos
$$
 \|Q\|_{\rm op}=\sqrt N,\qquad
 \operatorname{rank}D\le 2^{2m+d}=N2^{-d},\qquad
 \|D\|_F\le N.                                                   \tag{4}
$$
Todos los valores singulares no nulos de $D$ son al menos $2^{d/2}\sqrt N$ y los soportes de frecuencia de $D$ y $Q$ son disjuntos. Así $f=D+Q$ es una separación exacta por umbral singular. El tramo de rango pequeño $D$ tiene al menos $N^2/4$ de energía en el soporte de $g=D-Q$. La matriz inicial $f$ sólo tiene entradas $\pm1$.

## 3. Ajuste de órdenes y transferencia a una máscara cualquiera

Para $n$ grande, sea $h=\lceil\log_2 n\rceil$. Escogemos $m=\lfloor(\log_2 h)/2\rfloor$ y tomamos $d$ como el mayor múltiplo de $2^m$ con $2d+2m\le h$. Entonces $m\to\infty$ y $d=h/2-o(h)$. Para pasar de $N=2^{2d+2m}$ a $N'=2^h$ multiplicamos tensorialmente las cuatro matrices $f,g,D,Q$ por la misma matriz de Hadamard $H(s,t)=(-1)^{s\cdot t}$ sobre $h-2d-2m$ bits. Las nuevas matrices se designan de nuevo con las mismas letras. Se conservan las igualdades $f=D+Q$, $g=D-Q$, y $D\ge1/2$ en las entradas donde $f=1$. En efecto, en el soporte de $g$ el signo nuevo de $f$ coincide con el de $g$ y fuera de él $D=f/2$.

Se tiene $\|g\|_F=N'<2n$ y su soporte sigue teniendo fracción $2^{-2m}$. La norma de operador de $Q$ es $\sqrt{N'}$. El rango de $D$ es a lo sumo $N'2^{-d}=n^{1/2+o(1)}$. Por Cauchy–Schwarz,
$$
                        \|D\|_*\le n^{5/4+o(1)}.                  \tag{5}
$$
La media del signo $f$ es no negativa, ya que el signo anterior a la tensorización tiene media $2^{-m}$ y $H$ también tiene media positiva.

Tomamos dos inyecciones uniformes e independientes de $[n]$ a las filas y columnas de estas matrices. Restringimos las cuatro matrices del mismo modo a las posiciones indicadas. Dejamos en $A_0$ los unos donde el signo restringido $f$ es positivo. El número esperado de unos restantes es al menos $|A_0|/2$. Se fija una elección que lo logra y se llama $A$ a esta máscara. La restricción no aumenta ninguna de las normas usadas. El soporte $S$ de $g$ tiene a lo sumo $4\,2^{-2m} n^2$ posiciones.

Para cualquier descomposición (1), la dualidad entre las normas nuclear y de operador, junto con (5), da
$$
\begin{aligned}
 \langle G,g\rangle
 &=\langle A,D\rangle-\langle M,D\rangle-\langle R,D\rangle-\langle G,Q\rangle\\
 &\ge |A|/2-\|M\|_F\|D\|_F-\|R\|_{\rm op}\|D\|_*-\|G\|_*\|Q\|_{\rm op}\\
 &\ge (\delta/4-o(1))n^2 .
\end{aligned}
$$
El producto escalar es el de Frobenius. Por Cauchy–Schwarz y $\|g\|_F<2n$ se obtiene (2). $\square$

## 4. Qué pregunta sigue abierta

Una aproximación acotada que sólo exija pequeñez en norma de caja puede tener un residuo de norma de operador mucho mayor que el de (1). De hecho la construcción de las funciones $f,g$ es independiente de las permutaciones de un supuesto ejemplo. La prueba no acredita que el tramo de estas frecuencias sea necesario para representar los patrones de las orientaciones. Tampoco impide elegir una subtabla más conveniente al empezar una reducción por contradicción. El resultado sí descarta deducir acotación uniforme de la truncación singular manteniendo el control de operador en todas las tablas admisibles, salvo que se pruebe la inexistencia de la propia familia.

## 5. Control finito

En esta carpeta, el comando *python3 -B verifica_picos_singulares.py* usa la semilla 81028141 y sólo la biblioteca estándar. Comprueba (3) sobre la base en seis juegos de parámetros, diagonaliza exactamente por Walsh las funciones para órdenes hasta 4096 y verifica las cotas espectrales y la identidad del producto escalar al tensorizar y restringir. [Salida](verificacion_picos_singulares.txt). Las restricciones se muestrean sin selección por densidad, para probar las identidades en cualquier restricción. Los cálculos finitos son una comprobación separada de la prueba asintótica.
