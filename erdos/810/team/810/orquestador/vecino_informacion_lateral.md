# Reconstrucción de una columna con información lateral

28 de diciembre de 2026. Argumento de investigación sobre la codificación de perfiles en el 810. El [lema del bosque](bosque_mascaras.md) requiere palabras de predicción fijas una vez dados el mensaje, la fila y el color. Aquí se permite que el decodificador consulte todos los bits de fuera de la columna elegida. La estimación que se obtiene depende del tamaño de los emparejamientos inducidos del soporte.

## Predicciones dependientes de otros bits

Sea $S\subseteq[n]$ de tamaño $m>0$. Para cada $x\in S$ sea $x\in U_x\subseteq[n]$. Sea $G$ el grafo en $S$ en el que $x\ne y$ son adyacentes si $y\in U_x$ o $x\in U_y$. Escribimos $a=\alpha(G)$.

Para cada $x\in S$ sea $r_x$ una función arbitraria de los bits de fuera de $U_x$ con salida una predicción de los bits de $U_x\setminus\{x\}$. En el cubo binario de dimensión $n$ marcamos la arista de dirección $x$ en $w$ si la predicción para $w$ es correcta en todos esos bits. El otro extremo da exactamente la misma prueba.

**Lema.** Todo subconjunto $B$ de vértices del cubo induce a lo sumo $K|B|$ aristas marcadas, donde $K=\sqrt{am/2}$.

**Prueba.** Supongamos $B$ no vacío. Sea $T(w)$ el conjunto de direcciones marcadas en $w$ con el otro extremo en $B$ y $d(w)=|T(w)|$, para $w\in B$. Contemos ternas $(w,x,y)$ con $x,y\in T(w)$ distintos e $y\in U_x$. Para cada $w$ hay al menos
$$
          e_G(T(w))\ge \tfrac12\left(d(w)^2/a-d(w)\right)
$$
ternas, por el teorema de Turán aplicado al complementario.

Para acotar por arriba fijamos $v=w\oplus e_y$ y $x$. Hay como máximo un valor de $y$. De haber dos distintos, las dos palabras $v\oplus e_y$ y $v\oplus e_{y'}$ coincidirían fuera de $U_x$, pero sus dos predicciones correctas en $U_x\setminus\{x\}$ tendrían que diferir. Además $x\notin T(v)$, pues la predicción en $v$ también usaría la misma entrada y la salida correcta debería cambiar en $y$. La cuenta superior es por tanto $\sum_{v\in B}(m-d(v))$. Así
$$
           \sum_{w\in B}(d(w)^2/a+d(w))\le 2m|B|.
$$
Cauchy y la suma de grados dan el lema.

El mismo argumento restringido a las direcciones de $S$ cumple la cota aun si $U_x$ incluye bits de fuera de $S$. Tampoco se requiere una exclusión de los dos arcos simultáneos de una pareja.

## Información sobre la dirección

Sean $X$ de ley cualquiera en $S$, $W$ una palabra binaria uniforme independiente de $X$, $V=W\oplus e_X$, y $D$ un mensaje finito posiblemente aleatorio. Supongamos que $D,X,W|_{[n]\setminus U_X}$ determinan $W|_{U_X\setminus\{X\}}$. Entonces
$$
\begin{aligned}
 H(D\mid W)+H(D\mid V)-H(D\mid X,W)&\ge H(X)-\tfrac12\log_2(2am),\\
 I(X;D\mid W)+I(X;D\mid V)&\ge H(X)-1-\tfrac12\log_2(2am).
\end{aligned}                                                    \tag{1}
$$

En efecto, para cada valor $d$ del mensaje el decodificador da las funciones $r_x$, rellenando con valores cualesquiera en entradas que nunca aparecen. Como en la [demostración de (5) para el bosque](bosque_mascaras.md), se toma el recubrimiento bipartito del cubo, que es la unión de dos copias por paridad. Se integran los conjuntos de nivel de $m_w(d)=\Pr(D=d\mid W=w)$ en la izquierda y $n_v(d)=\Pr(D=d\mid V=v)$ en la derecha. Por el lema, sumando en $d$,
$$
  \sum_{w,x,d:\,\text{predicción correcta}} 2^{-n}\min(m_w(d),n_{w\oplus e_x}(d))
       \le 2K.
$$
Para $p_x=\Pr(X=x)$ y $h_{wx}(d)=\Pr(D=d\mid W=w,X=x)$ la masa real es $2^{-n}p_x h_{wx}(d)$ y se concentra en las predicciones correctas. Al reemplazar el mínimo por el producto y aplicar Jensen al cociente con la masa real se obtiene la primera desigualdad. Con el mínimo se obtiene
$$
   \mathbb E\max\left(\log_2\frac{h_{WX}(D)}{m_W(D)},\log_2\frac{h_{WX}(D)}{n_V(D)}\right)
           \ge H(X)-\log_2(2K).
$$
El mínimo de los dos logaritmos tiene esperanza al menos $-1$ por Jensen, ya que el máximo de los dos cocientes inversos tiene esperanza a lo sumo dos. Sumando resulta la segunda desigualdad de (1).

## Aplicación

En una tabla propia con soporte $A$ sea $p_i$ el emparejamiento del color $i$ de dominio $S_i$ y tamaño $m_i$. Para cada $x\in S_i$ tomemos $U_{ix}=N_A(p_i x)$, la vecindad de su columna. Un conjunto independiente del grafo anterior corresponde exactamente a un subemparejamiento inducido en el soporte original. Sea $a_i$ el mayor tamaño de uno de ellos.

Elijamos una celda ocupada uniformemente, de fila $X$, columna $Y$ y color $I$. Dibujemos la palabra $W$ independientemente y pongamos $V=W\oplus e_X$. Supongamos que a partir de $I,X,D$ y de los bits de $W$ de fuera de $N_A(Y)$ se recuperan todos los bits de $W$ salvo quizá el de $X$. Sea $M=\sum_i m_i$. Aplicando (1) a cada color y promediando se tiene
$$
\begin{aligned}
 I(X;D\mid I,W)+I(X;D\mid I,V)
  &\ge \frac1{2M}\sum_{i:m_i>0} m_i\log_2(m_i/a_i)-\tfrac32\\
  &\ge \tfrac12\log_2\left(\frac M{\sum_i a_i}\right)-\tfrac32.  \tag{2}
\end{aligned}
$$
La última desigualdad es Jensen para $-\log_2$. En la primera cota de (1) se obtiene lo mismo con $-1/2$ en lugar de $-3/2$. Si las tres partes tienen tamaño $O(n)$ y $M=\Omega(n^2)$, las cotas divergen. En efecto al tomar un subemparejamiento inducido de tamaño $a_i$ en cada color se obtiene un grafo de Ruzsa–Szemerédi con $O(n)$ emparejamientos inducidos, y $\sum_i a_i=o(n^2)$ por eliminación de triángulos. La estimación (2) es cuantitativa en los $a_i$ reales, incluso para una sola tabla.

La [estimación del vecino](entropia_vecino.md) también implica divergencia con recuperación exacta, por ejemplo usando los mensajes $C=(Y,W|_{[n]\setminus N_A(Y)})$ y $D'=(I,D)$ en la proposición abstracta. Bajo costes acotados de información mutua de (2), para el término $I(C;D'\mid W)$ basta notar que $Y$ se determina por $X,I$. Se usa la variante de fila no necesariamente uniforme en la demostración. La presente cota da una dependencia explícita de los tamaños de las clases, y requiere recuperación exacta de los bits de la salida.

La prueba funciona ya para cualquier tabla propia. En particular no se puede invocar por sí sola para excluir una tabla arcoíris densa. Para el problema completo falta explotar una consecuencia adicional de la exclusión exacta entre posiciones de dos colores o establecer una construcción.

## Mejora cuando todas las parejas tienen al menos un arco

Si $G$ es completo, la cota del lema se mejora a $K=(2048m)^{1/3}$ mediante caminos de dos pasos. Se escribe $x\to y$ si $x\ne y$ e $y\in U_x$. Se pueden tener ambos arcos.

En un conjunto no vacío $B$ con grado marcado mínimo $d\ge8$, para cada arista de dirección $y$ y extremos $w,v$ tomemos
$$
      L=\{x\in T(w):x\to y\},\qquad R=\{z\in T(v):z\to y\}.
$$
Se tiene $L\cap R=\varnothing$ por la primera prueba. Para cada $x\in L,z\in R$, si $x\to z$ cobramos el par a $(v\oplus e_z,x)$. En el otro caso $z\to x$ y se cobra a $(w\oplus e_x,z)$. Cada par receptor $(u,x)$ tiene a lo sumo dos cobros. En efecto el punto de partida $w$, a distancia dos de $u$ y obtenido por dos cambios en $U_x\setminus\{x\}$, está fijado por la predicción correcta y el hecho de que $w_x=u_x$. Sólo queda elegir el orden de los dos cambios. Por ello, sumando sobre aristas no orientadas,
$$
             \sum |L||R|\le 2m|B|.
$$
En cada vértice hay a lo sumo $2h+1$ direcciones de su conjunto $T$ con menos de $h$ predecesores en $T$, por la cuenta de parejas aplicada al conjunto de esas direcciones. Con $h=d/16$ hay a lo sumo $d/4$ de ellas. Al menos $d|B|/4$ aristas tienen $|L|,|R|\ge d/16$, luego $d^3\le2048m$. La misma cota para $d$ es inmediata cuando $d<8$. Al eliminar sucesivamente un vértice de grado mínimo se obtiene la afirmación para todo $B$.

Cuando $X$ es uniforme en $S$, esta mejora da en la segunda cota de (1) un lado derecho de $\tfrac23\log_2 m-O(1)$. Si se permiten parejas sin arcos no se justifica usar $x\to z$ o $z\to x$, y la estimación general de (1) permanece separada.

## Verificación

El [programa](verifica_lateral.py) comprueba las cuentas locales con enteros en 331 776 casos exhaustivos para tres símbolos y con al menos un arco por pareja. Incluye todos los predictores y subconjuntos de vértices. Después prueba 600 casos aleatorios de dimensiones cuatro a ocho, algunos con parejas sin arcos. Para estos últimos no se aplica el conteo reforzado de caminos salvo que el grafo resulte completo. La [salida](verifica_lateral.out) se obtiene ejecutando `python3 -B verifica_lateral.py`.
