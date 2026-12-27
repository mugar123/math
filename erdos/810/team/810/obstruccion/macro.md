# Acoplamiento de los dos bloques opuestos en la reducción por prefijos

27 de diciembre de 2026. La reducción a bloques triangulares procede del equipo principal. Se da una afirmación sobre leyes de bloques que evita un factor de frecuencia del tipo fijado, incluso si hay muchísimos tipos. No se ha deducido aún una contradicción en general.

## 1. Tipos y pares permitidos

Fijemos $K$. Un tablero de tamaño $NK$ tiene $N$ macrofilas y $N$ macrocolumnas. En cada posición macro se escribe un macrocolor, con $O(N)$ macrocolores, sin repetirlos en una macrofila ni en una macrocolumna. Una casilla a nivel micro tiene un par de índices $h\in\Omega=[K]^2$. Cada bloque tiene tipo $D$ en un conjunto finito $\mathcal D$. El tipo indica el conjunto activo $A_D\subset\Omega$, el de reservas $B_D\subset\Omega$ disjunto de él y un microcolor de cada posición activa. Denotaremos $U_D=A_D\cup B_D$. El color completo de una posición activa consta del macrocolor y su microcolor.

La hipótesis es que dos posiciones activas distintas del mismo color completo nunca tienen un cruce en $A$ y el otro en $U$, en ninguno de los dos órdenes. En el caso inicial $B$ es vacío. Dentro de un bloque la microcoloración activa es propia. Sólo al estudiar los niveles interiores se usará la hipótesis adicional de que los microcolores proceden de una tabla latina que preserva prefijos.

El grafo simétrico $L_D$ sobre $\Omega$ tiene una arista

$$
             ((a,b'),(a',b))
$$

por cada par de posiciones $(a,b),(a',b')$ de $A_D$ con idéntico microcolor. Admitimos que el par sea una misma posición dos veces, por lo que todas las posiciones de $A_D$ tienen bucle. Escribimos $N_D(h)$ para el conjunto de vecinos de $h$. Es un emparejamiento parcial entre filas y columnas micro. En efecto, para $h=(a,b')$ cada vecino corresponde a un microcolor presente a la vez en la fila $a$ y la columna $b'$ de $A_D$. Los microcolores distintos dan filas y columnas distintas por ser la tabla propia.

Decimos que $P,Q$ son permitidos para $D$ cuando

$$
 L_D\cap (A_P\times U_Q)=\varnothing,
 \qquad L_D\cap (U_P\times A_Q)=\varnothing.             \tag{1}
$$

Si dos bloques distintos del mismo macrocolor son de tipo $D$, los dos bloques opuestos del rectángulo macro tienen tipos $P,Q$ permitidos. Incluso si en la definición de $L_D$ se emplea un bucle, se usan dos casillas globales distintas, en los dos bloques diagonales.

## 2. Lema de acoplamiento local

Tomemos una sucesión con $K$ fijo y $N\to\infty$. Sean $W_D$ los límites conjuntos en norma de corte de las matrices indicadoras de los tipos, después de relabelar las dos orillas en una misma subsucesión. Se puede usar la compacidad de los graphons con un número finito de colores. Para casi todo punto $(s,t)$, la ley $\mu=(W_P(s,t))_{P\in\mathcal D}$ satisface la propiedad siguiente.

**Para cada $D$ con $\mu(D)>0$ hay un acoplamiento simétrico de $P,Q$, ambos de ley $\mu$, soportado en los pares permitidos para $D$.** El acoplamiento puede depender de $D$.

En particular,

$$
 \Pr_{Q\sim\mu}(U_Q\cap N_D(h)=\varnothing)
       \ \ge\ \Pr_{P\sim\mu}(h\in A_P)                  \tag{2}
$$

para todo $h$, sin el factor $\mu(D)$. También se puede reemplazar la izquierda por la probabilidad de que $A_Q$ evite $N_D(h)$ y la derecha por la probabilidad de $h\in U_P$.

**Prueba.** Se usa el acoplamiento ponderado de [graphon.md](../orquestador/graphon.md) con una prueba de separación convexa. Definamos

$$
   C_D=\operatorname{conv}
     \{(e_P+e_Q)/2:(P,Q)\text{ permitidos para }D\}.
$$

Una ley admite el acoplamiento buscado si y sólo si pertenece a $C_D$. Si no existe par permitido para $D$, cada macrocolor puede aparecer en un solo bloque de ese tipo y $W_D=0$. En el resto del argumento fijamos un funcional con coeficientes reales $a(P)\in[0,1]$ y escribimos $\beta=\max_{P,Q}(a(P)+a(Q))/2$ sobre los pares permitidos para $D$.

Sea $H_N$ la matriz indicadora de $D$, sea $F_N$ la matriz de $a(\text{tipo})$ y sea $F=\sum_P a(P)W_P$. Fijamos un rectángulo diádico $R=S\times T$ y una partición diádica finita $\mathcal P$ de $S$ en intervalos $I$. Para cada macrocolor $z$ y parte $I$, designamos por $\sigma_{Iz}$ la medida de densidad $N$ en las celdas de tipo $D$ y macrocolor $z$, restringida a $I\times T$. Cada celda es un producto de dos partes medibles de medida $1/N$ después del relabelado. Denotamos por $m_{Iz}$ su masa y por $f_{Iz},g_{Iz}$ las densidades de sus marginales. Como es un emparejamiento, $0\le f_{Iz},g_{Iz}\le 1$. Se cumple

$$
 \frac1N\sum_{I,z} d\sigma_{Iz}=1_R H_N\,ds\,dt,
 \qquad \frac1N\sum_z g_{Iz}(t)\le |I|.
$$

Para $0<\tau<1$ se retienen los pares $(I,z)$ con $m_{Iz}\ge\tau |I|$. En lo sucesivo las sumas con prima usan sólo esos pares. Sea $G$ la densidad de $N^{-1}\sum'\sigma_{Iz}$ y

$$
                  J(s,t)=\frac1N\sum'_{I,z}
                       \frac{f_{Iz}(s)g_{Iz}(t)}{m_{Iz}}.
$$

Entonces $0\le G\le 1_R H_N$, $\int(1_R H_N-G)\le C\tau$ si hay a lo sumo $CN$ macrocolores, y $0\le J\le1/\tau$. Además $\int_I G(s,t)\,ds=\int_I J(s,t)\,ds$ para casi todo $t$. El último hecho permite sustituir $J$ por $G$ al integrar contra $F_{\mathcal P}$, el promedio de $F$ en la primera variable por cada $I$.

Para dos muestras independientes de $\sigma_{Iz}/m_{Iz}$ los tipos de los dos cruces son permitidos salvo si las muestras pertenecen a la misma celda. La probabilidad de esto último es a lo sumo $1/(Nm_{Iz})$. El promedio de los dos valores de $a$ está acotado por $\beta$ si los tipos son permitidos y por uno siempre. Al integrar y sumar se obtiene

$$
   \int F_N J\le \beta\int G+C|\mathcal P|/N.
$$

El coste de reemplazar $F_N$ por $F$ en la izquierda no supera $C\|F_N-F\|_\square \sum_{I\in\mathcal P}1/(\tau |I|)$, pues cada factor $f,g$ está entre cero y uno. Por las cotas sobre $J,G$ y su igualdad de marginales en las partes, el coste posterior de reemplazar $J$ por $G$ no supera $(1+1/\tau)\|F-F_{\mathcal P}\|_{L^1(R)}$. La sustitución de $G$ por $1_R H_N$ cuesta $O(C\tau)$.

Se pasa primero al límite en $N$ con $\tau,\mathcal P$ fijos. En particular $\int_R F H_N\to\int_R F W_D$ por aproximación de $1_R F$ en $L^1$ por funciones escalonadas rectangulares. Luego se refina $\mathcal P$ y finalmente se hace $\tau\downarrow0$. Esto da

$$
                      \int_R (F-\beta)W_D\le 0 .
$$

Aplicando diferenciación diádica, $F\le\beta$ casi en todas partes donde $W_D>0$. Basta usar un conjunto numerable denso de funcionales, pues todos los puntos relevantes están en el símplex y todo funcional no constante se puede reescalar y trasladar para tener coeficientes en $[0,1]$. La separación convexa prueba la pertenencia a $C_D$. El argumento funciona simultáneamente para el número finito de $D$.

## 3. Reservas parciales sin igualdad de tipo

Para todo par permitido $P,Q$ se puede modificar un solo bloque $D$, conservando su microcoloración en las aristas que queden, mediante

$$
                  A'=A_D\cap A_P,\qquad B'=B_D\cup U_Q .
$$

En efecto, $A'$ es disjunto de $B'$ por los bucles de $L_D$ y (1). Dos microaristas del nuevo tablero con igual color son microaristas de $D$. Si un cruce está en $A'$, por la hipótesis en $D$ el otro no está en $U_D$ y por (1) tampoco en $U_Q$. Si $P=D$ se recupera la transferencia completa sin pérdida de aristas activas.

Cuando los marginales de las posiciones bajo $\mu$ son constantes $a=\Pr(h\in A_P)$ y $b=\Pr(h\in B_P)$, al promediar en $P,Q$ para $D$ fijo se tiene

$$
 \mathbb E|A'|=a|A_D|,
 \qquad \mathbb E|B'|=|B_D|+(a+b)(K^2-|B_D|).
$$

Si se sortea también $D\sim\mu$, las nuevas medias de densidad son $a'=a^2$ y $b'=b+(1-b)(a+b)$. Así $r=a/(1-b)$ pasa a $r'=r^2/(1-r)$ cuando $a+b<1$. Esta operación sola no vence la barrera $r\le1/2$. Es un cálculo de medias de una etapa y no afirma que la ley resultante siga teniendo las propiedades de acoplamiento para iterar.

## 4. Una condición necesaria de correlación

Supongamos para simplificar que $\Pr(h\in A_Q)=a>0$ en todas las posiciones. Sea $K\to\infty$ en una secuencia de leyes que satisfagan el lema. Para $D$ con masa positiva, $h$ fijo y $T=N_D(h)$, escribamos $X=|A_Q\cap T|$. Cuando $a<1$, (2) y Cauchy–Schwarz implican

$$
  (a |T|)^2\le (1-a)\,\mathbb E X^2,
  \qquad
  \sum_{u,v\in T}\operatorname{Cov}(1_{u\in A_Q},1_{v\in A_Q})
       \ge \frac{a^3}{1-a}|T|^2 .
$$

En particular si $a$ se mantiene separado de cero y $|T|\to\infty$, los indicadores de posiciones en filas y columnas distintas **no** pueden tener covarianza uniformemente $o(1)$ a lo largo de ese emparejamiento. Existen grandes emparejamientos de este tipo porque la suma de los grados de $L_D$ es la suma de los cuadrados de los tamaños de las clases de microcolor, que es $\Omega(K^3)$ para $|A_D|=\Omega(K^2)$ y $O(K)$ microcolores. Aquí se cuenta cada bucle una vez.

No se puede deducir decorrelación mediante un simple sorteo de relabelados de microfilas y microcolumnas. Al condicionar las diagonales por su tipo, se pueden fijar precisamente las permutaciones con que se reordenan los dos cruces.
