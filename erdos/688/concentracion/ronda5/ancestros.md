# Residuos del primo siguiente módulo sus antecesores

Complemento de [rigidez](rigidez.md). Un recuento en segundo momento dentro de una fila simplifica los §§2–3 de aquella prueba y permite observar módulos que dependen del camino. La ganancia en el término no diagonal viene de sumar todas las clases de residuos antes de contar las frecuencias cercanas.

## 1. Estimación local, uniforme en cada fila y en todas las clases elegidas

Sean $K\le P\le L$ enteros, $S$ cualquier conjunto de primos entre $K$ y $P$, $b_q$ clases arbitrarias, $|w_q|\le1$ y $s=\sum_{q\in S}1/q$. Para $1\le A\le P$, definamos
$$
 E_A(i)=\sum_{a\bmod A}\left|
 \frac1K\sum_{j=1}^K \sum_{q\in S,\ q\equiv a\ (A)}
 w_q(1_{i+j\equiv b_q\ (q)}-1/q)\right|.
$$
En cualquier intervalo de $L$ enteros se tiene
$$
 \boxed{\frac1L\sum_i E_A(i)^2\ll
 \frac{As}K+\frac{P}{K^2}\left(1+\frac{P^2}{L}\right)\log^2(2P).} \tag{1}
$$
También se admite el signo opuesto para $j$.

Por Cauchy pagamos un factor $A$ y sumamos los cuadrados de cada clase. Las frecuencias de la media son $k/q$, con representantes no nulos en $(-q/2,q/2]$. El coeficiente tiene módulo $\le\min(1/q,1/(K|k|))$ por suma geométrica. Usando la mayorante de Fourier compacta de [cuarto momento](../ronda3/cuarto.md) con centro desplazado, solo cuentan pares tales que
$$
 q'=q+hA,\qquad |k/q-k'/q'|\le1/(4L).
$$
No hay vueltas en el círculo porque la distancia a uno de la diferencia absoluta es al menos $1/(2P)$ cuando los signos son opuestos. La diagonal $(q,k)=(q',k')$ cuesta $O(As/K)$ al sumar los cuadrados de coeficientes.

Si $k\ne k'$, fijamos $h,k,k'$. La relación
$$|(k-k')q+khA|\le P^2/(4L)$$
admite $O(1+P^2/L)$ enteros $q$. Hay $O(P/A)$ elecciones de $h$, y el producto de pesos está acotado por $1/(K^2|kk'|)$. Al sumar y multiplicar por $A$ resulta el segundo término de (1). Si $k=k'$ pero $h\ne0$, hay a lo sumo $P^2/(2LA|k|)$ opciones de $h$ y a lo sumo $P$ de $q$. Tras sumar con el mismo mayorante y multiplicar por $A$ resulta $O(P^3/(LK^2))$. Esto concluye la demostración.

Con $L\asymp n/r$ e $i$ el índice de una fila de primo $r$, toda clase de otro primo $q$ se convierte en una clase $b_q$ por invertibilidad. La estimación permite elegir un módulo distinto para cada fila, incluido $A=r$ si $r=o(K)$. También se pueden elegir clases y pesos distintos para cada fila, sin promediar en $r$.

## 2. Un módulo adaptado al estado de partida

Sean $B,C,D$ tres franjas de primos admisibles de exponentes fijos entre $1/e$ y $1/2$, de masas respectivas $s_B,s_C,s_D$ separadas de cero. Pueden coincidir. Usamos estados $(p,x,r)$ de $B,C$ y pasamos a $(r,y,q)$ de $C,D$ con $y=x+jr$, $1\le j\le K$, como en rigidez. Los dos primos de cada estado se exigen distintos. Escribamos $P=\lfloor n^u\rfloor$ para el extremo superior de $D$, $r\le n^v$, $K=\lfloor n^b\rfloor$ menor que todos los primos de $D$. Suponemos
$$2b>u,\qquad 2b>3u+v-1.\tag{2}$$
Sea $H=\lfloor n^{b-\rho}\rfloor$ con $\rho>0$ tan pequeño que (2) se mantenga al sustituir $b$ por $b-\rho$. Si $\max B\le H$, se pueden elegir para cada pareja $(p,r)$ **un módulo arbitrario $A_{p,r}\le n^{b-\rho}$ y pesos arbitrarios $w_{p,r}(q)$** de módulo a lo sumo uno. La ley de la etiqueta de salida tiene el siguiente error, sumando sobre todos los estados de partida,
$$
 \frac1n\sum_{(p,x,r)}
 \sum_{a\bmod A_{p,r}}\left|
 \frac1K\sum_{\substack{1\le j\le K,\ y=x+jr\in[1,n]}}
 \sum_{\substack{q\in D\setminus\{r\},\ y\in R_q\\ q\equiv a\ (A_{p,r})}} w_{p,r}(q)
 -\sum_{\substack{q\in D\\ q\equiv a\ (A_{p,r})}}\frac{w_{p,r}(q)}q\right|=o(1).\tag{3}
$$
Para comprobarlo, a $p,r$ fijos numeramos la fila de $r$. Los orígenes que inciden también en $p$ son una clase $i\equiv i_p\pmod p$. La media teórica con $q=r$ se elimina con coste $O(1/r)$ por estado. Para ventanas prolongadas sin extremos la discrepancia es $E_A(i)$ de (1). Si $U(i)$ es la media en $1\le j\le H$ del grado de $D\setminus\{r\}$ en el índice $i+j$, entonces
$$E_A(i)\le \frac1H\sum_{j=1}^H E_A(i+j)+\frac HK(U(i)+U(i+K)).$$
El primer término, sumado sobre los orígenes en la clase de $p$, es $o(L/p)$ uniformemente por (1), pues cada índice interviene con peso a lo sumo $(H/p+1)/H\le2/p$. Para los bordes, al sumar cada $U$ sobre esa clase se obtiene $O(L/p)$ por el mismo recuento y la media global acotada del grado en la fila ampliada, que se deduce directamente de $P=o(L)$. Se suma sobre $p,r$ usando $\sum_{p,r} L/p=O(n)$. El recorte de $y$ a $[1,n]$ se hace por (3) sin extremos y por el resto chino como en rigidez, pues $K n^v+n^{1/2+v}=o(n)$.

Si $B$ no es más pequeña que $H$, se mantiene la conclusión cuando el módulo y los pesos dependen solo de $r$. En tal caso se aplica el suavizado de rigidez §3 al peso de orígenes dado por el grado de $B\setminus\{r\}$, siempre que los exponentes para este grado permitan aplicar (1) a escala $H$ con $A=1$. En particular ese argumento y (1) demuestran la conclusión original de rigidez usando solo segundos momentos.

## 3. Dependencia de cualquier generación anterior

Consideremos una cadena de franjas $B_0,\ldots,B_{l+1}$ de exponentes estrictamente crecientes, todas de masa separada de cero. Para $i=0,\ldots,l-1$ aplicamos §2 a $B_i,B_{i+1},B_{i+2}$, exigiendo
$$\max B_{i+1}\le n^{b_i-\rho_i},\qquad \min B_{i+2}>K_i=\lfloor n^{b_i}\rfloor.$$
Para cada longitud fija se pueden escoger intervalos suficientemente estrechos en cualquier intervalo abierto de exponentes entre $1/e$ y $1/2$. Basta que todos los exponentes estén cerca de un punto $z$ interior, pues en el límite (2) exige $2z>z$ y $2z>4z-1$. Sean $s_i$ las masas de las franjas. Se parte de un estado uniforme $(p_0,x_0,p_1)$ de las dos primeras franjas. En cada transición se da peso $1/(K_i s_{i+2})$ por flecha. Se puede exigir grado creciente y concordancia simultánea en todos los centros como en rigidez bajo la misma hipótesis de cobertura.

Precisamos la poda. En el nivel $i$ el número de estados es $N_i=(s_i s_{i+1}+o(1))n$. Por (3) las sumas por filas de la matriz de transición son $1+o(1)$ en media absoluta. Para las columnas, con el estado $(r,y,q)$ fijado, por cada $p\in B_i$ los posibles $j$ con $y-jr\in R_p$ forman una clase módulo $p$. El número de antecesores antes de truncar los extremos es $K_i s_i+O(|B_i|)=(s_i+o(1))K_i$ uniformemente, de modo que las sumas por columnas son a lo sumo $(1+o(1))N_i/N_{i+1}$. Se recortan los excesos sobre uno en las filas y sobre $N_i/N_{i+1}$ en las columnas, con coste total $o(nK_i)$ flechas. Los estados de grado insuficiente o sin concordancia son $o(n)$ en cada nivel, pues $d_{B_i}d_{B_{i+1}}$ está acotado por el número de pares distintos en la unión de las franjas. Se borran también sus flechas con el mismo coste. El argumento de dominación marginal de rigidez da masa $1-o(1)$ a los caminos podados, antes de normalizar.

Para cualquier $h\le i+1$ se puede observar en la transición $i$ el residuo del primo nuevo $p_{i+2}$ módulo $p_h$. De hecho se admite un módulo $A=A(p_h,p_{i+1})\le n^{b_i-\rho_i}$ y pesos $w(q)$ dependientes de esos dos primos. El índice $h$ se puede escoger utilizando toda la historia, pues el número de opciones está acotado. La afirmación es que **en media sobre las historias previas, aun con los estados completos visibles, la discrepancia absoluta sumada sobre las clases tiende a cero**, comparando con un primo independiente de ley $1/(s_{i+2}q)$ en la franja nueva. La misma conclusión vale para cualquier colección fija de tales pruebas. Esto es un enunciado condicional en media. Cuando el módulo se elige con la historia, la propia etiqueta incluye esa dependencia.

Para $h=i,i+1$ basta (3) y la dominación marginal. Para $h<i$ fijamos $p_h=p$. Tras la transición $h$, cada estado de llegada tiene a lo sumo $K_h/p+1$ antecesores que usaron ese $p$. Por tanto la medida de historias con ese valor y un estado de llegada prescrito es $O(1/(pN_{h+1}))$. Esta cota se propaga a todo nivel $i>h$ con $N_i$ en el denominador, por las sumas por columnas. A $p$ fijo, la estimación (3) en el nivel $i$ es uniforme para el módulo y pesos escogidos en función de $p,r$, y también después de la poda. Se suma con el factor $O(1/p)$ sobre $p\in B_h$. Esto da la afirmación para el proceso de masa decreciente. Para la ley uniforme de caminos completos, el sesgo producido por los pasos futuros tiene coste total $o(1)$, ya que las sumas por filas son a lo sumo uno y la masa final es $1-o(1)$. En detalle, las leyes conjuntas de historia y siguiente estado antes y después de esos borrados difieren en $\ell^1$ en $o(1)$, y por consiguiente también sus marginales de historia multiplicadas por la ley armónica de referencia.

## 4. Qué predicción se excluye

A partir de todo el camino anterior, incluido el último centro, no se puede predecir el siguiente primo en una lista de clases módulo un primo anterior que tenga masa armónica $o(1)$ y lograr éxito separado de cero. Para un solo residuo la masa es $O((\log n)/p_h)$ por el recuento en intervalos diádicos. Incluso una lista de $o(p_h/\log n)$ residuos tiene probabilidad de éxito $o(1)$. La conclusión se aplica asimismo a cualquier test binario del primo nuevo prefijado en función de la pareja de primos indicada en §3, pues se puede tomar su indicador como peso y también el indicador del complemento.

La limitación actual es que al observar dos primos anteriores de tamaño superior a $n^{1/e}$ mediante el producto de sus módulos se recuperaría el primo nuevo completo, pues es menor que $\sqrt n$. La ley de ese primo sobre una sola ventana está soportada en $O(K_i)$ valores en promedio, frente a una franja con extremo inferior mucho mayor que $K_i$. Por tanto la conclusión en variación total no puede extenderse en bloque a esa pareja de residuos. Para deducir una contradicción haría falta una regla de predicción de un solo residuo o algún test de baja complejidad que explote las coincidencias exigidas por la cobertura.

## 5. Todos los primos anteriores y parte de los pasos

Tras la revisión de Intervalos se puede permitir que el módulo y los pesos de §3 dependan simultáneamente de **todos los primos anteriores** $p_0,\ldots,p_{i+1}$. Incluso se permite usar los residuos de los pasos previos $j_h\bmod t_h$ para todo $h<i$, con módulos $t_h$ fijados por esa tupla de primos, coprimos a $p_h$ y tales que $p_h t_h\le K_h$.

En efecto, fijada la tupla de primos, esos residuos y el estado en el nivel $i$, remontamos los pasos en orden inverso. En el paso $h$ la exigencia $x_{h+1}-j_h p_{h+1}\in R_{p_h}$ determina una clase módulo $p_h$ y el otro residuo fija por el resto chino una clase módulo $p_h t_h$. Cada $j_h$ determina unívocamente $x_h$. Resultan a lo sumo
$$ \prod_{h<i}\left(\frac{K_h}{p_h t_h}+1\right)$$
historias. Su masa total es a lo sumo $O_l(N_i^{-1}\prod_{h<i}(p_h t_h)^{-1})$. Al sumar las discrepancias en el nivel $i$ fijamos los primos hasta $p_{i-1}$ y los parámetros de las clases previas. Si $t_h$ depende de $p_i,p_{i+1}$, se pueden promediar esas clases con parámetros independientes $z_h\in[0,1)$, tomando el residuo $\lfloor z_h t_h\rfloor$. Para cada vector de parámetros la cota (3) permite toda la dependencia restante en $p_i,p_{i+1}$. Se integra y se suma en los primos anteriores con los pesos recíprocos. Así se conserva el error $o(1)$.

La misma cuenta permite guardar en lugar de cada residuo el índice de un intervalo entre $t_h$ intervalos consecutivos de longitudes casi iguales de $[1,K_h]$. En particular se puede usar a la vez todo el historial de primos y las primeras cifras de cada paso hasta la resolución indicada. La restricción sobre el tamaño de los registros solo afecta a la elección de las funciones $w$ y de los módulos, y se mantiene la libertad de escoger las listas de clases observadas con la historia exacta.

## 6. Ventanas mucho más cortas y etiquetas sin estructura

Se puede mejorar (1) hasta la escala natural de la gran criba. Si $D=P^2/L$, la nueva cota es
$$
 \frac1L\sum_i E_A(i)^2\ll
 \frac{As}K+
 \left(\frac{AD}{K^2}\log^2(2P)+
 \frac{D}{K}\tau(A)\log^4(2P)\right),\tag{4}
$$
con $\tau(A)$ el número de divisores positivos. En particular para parámetros de escala polinómica basta $K\gg n^\epsilon\max(A,D)$. Si se reemplazan las clases $q\bmod A$ por una partición **arbitraria** de los primos en $A$ grupos se obtiene
$$
 \frac1L\sum_i E_A(i)^2\ll
 \frac{As}K+\frac{AD}{K}\log^4(2P). \tag{5}
$$
De hecho (5) se deduce aplicando Cauchy con factor $A$ y en cada grupo la gran criba dual por separación de las frecuencias $k/q$, con coste $O((1+D)\sum_{q\text{ del grupo}}1/(qK))$.

Para (4), retengamos la demostración de (1) y mejoremos el recuento no diagonal. Tomemos $g=\gcd(|k|,|k'|)$, $m=\max(|k|,|k'|)$ y $k\ne k'$. El entero $d=kq'-k'q$ no se anula por reducción de las fracciones y ha de ser múltiplo de $g$ con $|d|\le D/4$. Hay $O(D/g)$ opciones. Fijada una, las parejas $(q,q')$ son parte de una progresión de paso $(k/g,k'/g)$, de longitud en el parámetro $O(Pg/m)$. La condición $q-q'\equiv0\ (A)$ fija a lo sumo una clase del parámetro módulo $A/\gcd(A,(k-k')/g)$. Por tanto hay a lo sumo
$$
 O\left(D+\frac{DP}{Am}\gcd(A,k-k')\right)
$$
parejas. El primer término da $O(AD\log^2(2P)/K^2)$ por suma de pesos. Para el segundo separamos $q$ y $q'$ en intervalos diádicos $[Q,2Q)$ y $[Q',2Q')$. En esta cuenta se puede reemplazar $P/m$ por $\min(Q/|k|,Q'/|k'|)$, y $D$ por $O(QQ'/L)$. Separamos también $|k|\asymp J$, $|k'|\asymp J'$. Entonces
$$\sum_{k\ne k'}\gcd(A,k-k')\ll JJ'\tau(A)$$
en las cajas indicadas, pues cada diferencia no nula tiene $O(\min(J,J'))$ representaciones y entre las de tamaño $O(\max(J,J'))$ hay $O(\max(J,J')/d)$ múltiplos de cada $d\mid A$. Con $z=J/Q$, $z'=J'/Q'$, la contribución de la caja después del factor $A$ se acota por
$$
 \ll D\tau(A)\min(z,1/K)\min(z',1/K)\min(1/z,1/z')\le D\tau(A)/K.
$$
Para $k=k'$ y $q'\ne q$, la cercanía implica $q'\asymp q$, pues $1/q\ge1/P\ge1/L$. Si $q\asymp Q$ el número de $q'$ por cada $q$ es $O(Q^2/(LA|k|))$ por congruencia. Al pagar $A$ y usar el peso cuadrático $O(1/Q^2)$ resulta $O((Q/L)\log(2P))$ por banda, absorbible puesto que $Q/L\le D/K$. Esto prueba (4).

En el caso local de OneEighth, $L^{3/4}\le q\le 2L^{3/4}$, se pueden tomar ventanas de $L^{1/2+\epsilon}$ posiciones y módulos de etiquetas de hasta $L^{1/2}$. La masa de la banda es de orden $1/\log L$ y el error de potencia sobrevive incluso al normalizar por esa masa. La ley de etiquetas así obtenida no fuerza una densidad lineal de la unión.
