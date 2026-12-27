# B-304 · Colisiones de recorridos con multiplicadores independientes

Codex, producción cuatro_saltos, lote 181, 27 de diciembre de 2026 UTC. Base de reserva 9aaa50268a3f877daafbc3fbabf3666041c59f04, copia 9b8889f41f779301418936d5dffe06eda15c4da8 en r20/cuatro_saltos, versiones 113/13/231.

**Resultado de autor.** Si $w\to0$, dos recorridos de cuatro y tres saltos que parten del **mismo estado** tienen que coincidir en la posición final con probabilidad $\gg 1/(nw^2)$ incluso al exigir que los contactos formen un hexágono. Los únicos primos comunes a las dos historias entre los utilizados para saltar son los dos de partida. En los vértices no contiguos del hexágono son disjuntas las listas **completas** de aciertos. Para cuatro contra cuatro obtengo la alternativa (5), con un segundo término que solo admite compartir además la última pareja. En cada trayectoria individual se prohíbe usar un primo para dos saltos. En (6) se consiguen dos longitudes iguales a tres sin compartir etiquetas de salto, prefijando en un mismo sitio las dos parejas iniciales disjuntas.

Se conservan los órdenes de estas cotas al exigir divisores primos en listas prescritas para **cada** lado, y al seleccionar una masa fija de estados. El §5.2 da recorridos paralelos de longitud cuatro desde casi todo estado en el sentido de cuantiles, incluso prescribiendo un divisor para cada multiplicador según la pareja. Los §§6.1–6.2 sitúan la obstrucción antes de las dos llegadas y separan exactamente las frecuencias coprimas a los cuatro primos de dos pruebas de solo tres primos. El §7 separa los enteros de una familia de modelos sobre cuerpos finitos por la posibilidad de reconocer la pareja a partir de una diferencia. **Sigue abierta la cota superior incompatible con estas colisiones y la mejora de $1/e$.**

## 1. Ley del paseo, objetivo y primer intento de falsación

Sea $n\to\infty$ entero. En $I=[1,n]\cap\mathbb Z$ se elige exactamente una clase $a_p\bmod p$ para cada primo de
$$
 \mathcal P=(n^u,n^v]\cap\mathbb P,\qquad
 u=0{,}368,\qquad v=0{,}369.
$$
Sean $S_x$ los primos que aciertan en $x$, $D_x=|S_x|$, $w=n^{-1}\sum_{x\in I}(D_x-1)_+$. Para cada pareja no ordenada $e=\{p,q\}$ de primos distintos ponemos $m_e=pq$, $X_e=\{x:e\subset S_x\}$, $N_e=|X_e|$. Los estados $(x,e)$ con $x\in X_e$ son equiprobables. Su número es
$$
 M=\sum_e N_e=\sum_x\binom{D_x}2
   =(\sigma^2/2+o(1))n,\qquad \sigma=\log(v/u).
 \tag{1}
$$
Por el resto chino $X_e$ es la progresión completa de diferencia $m_e$ en $I$, con $|N_e-n/m_e|\le1$. Los errores de redondeo en (1) cuestan $O(n^{2v})$, y la diagonal de la suma recíproca cuesta $o(1)$. Para recordar la estimación de primos utilizada aquí y más adelante, el binomial central da $\sum_{j<p\le 2j}\log p\le 2j\log2$ para $j$ entero positivo. Sumando por escalas diádicas se tiene $\sum_{p\le t}\log p=O(t)$ y, separando en $\sqrt t$, $\pi(t)=O(t/\log t)$. En el desarrollo de $\log(\lfloor t\rfloor!)$ por factores primos, las potencias de orden $\ge2$ cuestan $O(t)$ porque $\sum_{j\ge2}\log(j)/(j(j-1))<\infty$. El error al quitar los pisos en las primeras potencias cuesta $O(t)$. La comparación de la suma de logaritmos con la integral da entonces $\sum_{p\le t}(\log p)/p=\log t+O(1)$. Por sumación parcial, $\sum_{n^a<p\le n^b}1/p=\log(b/a)+o(1)$ para $0<a<b$ fijos.

Desde $(s,e)$ se elige $x$ uniforme en $X_e\setminus\{s\}$. Si $D_x\ge4$, se cambia uniformemente a una de las $h_x=\binom{D_x-2}2$ parejas de $S_x$ disjuntas de $e$. En grados dos y tres se conserva $e$. Para la posición final se omite el último cambio. En cada fase la matriz es simétrica y estocástica sobre los estados, luego la ley uniforme se conserva. Dos recorridos hacen **todos** sus sorteos independientemente dado el estado de partida. Cada multiplicador es el entero con signo $(x-s)/m_e$ del salto respectivo. Los resultados sirven también incluyendo el sitio de partida en cada sorteo uniforme. El caso de omitirlo requiere $N_e>1$, que se cumple uniformemente para $n$ grande.

Partí de la pregunta de la ficha sobre una submedida de la llegada con energía $O(1/n)$. Si $\nu$ es cualquier submedida de masa $\delta$ de la distribución de posiciones al terminar un paseo, para cualquier estado inicial,
$$
  \sum_x\nu(x)^2\ \ge\ \frac{\delta^2}{|\{D\ge2\}|}
  \ \ge\ \frac{\delta^2}{nw}.
 \tag{2}
$$
La existencia de tal submedida con $\delta$ fijo excluiría $w\to0$. Tras cuatro saltos cada historia pesa $\ll n^{-4(1-2v)}=o(1/n)$ incluso sin cobrar los cambios. Pero en el último salto dos parejas distintas solo dan la cota $O(n^{-2(1-2v)})$ de coincidencia condicional, pues se cortan a lo sumo en un punto por $3u>1$. La identidad de las dos últimas parejas supone otro caso. La estacionariedad únicamente da peso $\binom{D_x}2/M$ a $x$.

El primer ensayo fue cerrar dos ramas de cuatro saltos separando sus etiquetas. La matriz sobre parejas puede tener autovalores negativos. Descartarlos al minorar su séptima traza es inválido, como muestra el control del §8. Usé como criterio de cierre obtener una estimación de primer orden que siguiera exigiendo muchas colisiones después de excluir retornos y reutilizaciones, o aislar una obstrucción. La sexta potencia permite mantener la longitud fija y precisar cuánto cuesta la posible cancelación en la séptima.

## 2. Qué colisiones se cuentan

Un ciclo dirigido de $k=6$ o $7$ lados tiene parejas $e_0,\ldots,e_{k-1}$ y contactos $z_1,\ldots,z_k$ en $I$, con índices cíclicos, $z_0=z_k$. En $z_i$ concurren $e_{i-1}$ y $e_i$. La pareja $e_i$ une $z_i$ con $z_{i+1}$. Lo llamo limpio si

* los $z_i$ son distintos y las $e_i$ son disjuntas dos a dos en primos,
* $S_{z_i}\cap S_{z_{i+1}}=e_i$ y las listas en dos contactos no contiguos son disjuntas.

La igualdad para los contiguos se sigue de $3u>1$. En particular, en el intervalo se cumplen las identidades enteras
$$
 b_i=(z_{i+1}-z_i)/m_{e_i}\ne0,\qquad
 \sum_{i=0}^{k-1}b_i m_{e_i}=0,\qquad |b_i|\le n^{1-2u}.
 \tag{3}
$$

**Filtro aritmético opcional.** Se fijan $0<a<b\le1/2000$ y $\beta>0$. Para cada pareja $e$ y $j=1,\ldots,7$ se permiten listas de primos $\mathcal R_{e,j}\subset(n^a,n^b]$ de suma recíproca $\ge\beta$, disjuntas para $j$ distintos a $e$ fijo. Pueden depender de todas las clases y de la selección de estados. Se pide
$$
 \text{para cada $i$ y cada $j$ existe $r\in\mathcal R_{e_i,j}$ con $r\mid b_i$.}
 \tag{4}
$$
Por ejemplo se pueden elegir siete subbandas fijas disjuntas, comunes a todas las parejas. En ese caso cabe señalar un divisor distinto por lado eligiendo un índice distinto para cada uno. La prueba admite que se prescinda del filtro. Las listas se fijan antes de sortear los estados y las trayectorias.

Sea $A$ cualquier subconjunto de estados de tamaño $\ge\eta M$, con $\eta>0$ fija. Se exige pertenencia a $A$ en la partida, a ambos lados de cada cambio y en la llegada con la pareja entrante. Se usa el peso original sin renormalizar ni la partida ni las transiciones. Estos son los tres sucesos, con el primer recorrido de longitud cuatro, desde el mismo $(s,e_0)$.

| Probabilidad | Posiciones visitadas sin la partida | Condición de cierre |
|---|---|---|
| $C_{43}$ | $z_1,z_2,z_3,z_4$ y $z_6,z_5,z_4$ | Ciclo limpio de seis lados |
| $C_{44}^{(1)}$ | $z_1,z_2,z_3,z_4$ y $z_7,z_6,z_5,z_4$ | Ciclo limpio de siete lados |
| $C_{44}^{(2)}$ | $z_1,z_2,z_3,y$ y $z_6,z_5,z_4,y$ | Ciclo limpio de seis lados, último salto en ambos por $e_3$ |

En todos los casos se usan las parejas del ciclo en el orden indicado por los contactos. Se aplica (4) si se ha pedido. El sitio $s$ es un tercer punto de $X_{e_0}$, distinto de todos los $z_i$, y su lista solo se corta con las de los dos contactos de ese lado, en $e_0$. Análogamente para $y$ y $e_3$ en la última fila, con $y\ne s$, $S_y\cap S_s=\varnothing$. Los únicos sitios comunes a las dos ramas son la partida y la llegada. En el lado $e_0$, $b_0$ es la diferencia de los dos primeros multiplicadores. En la última fila $b_3$ es, salvo signo, la diferencia de los dos últimos. Los restantes $b_i$ son los multiplicadores efectivos salvo signo.

**Teorema.** Hay constantes $c,w_0>0$ tales que, para $n$ suficientemente grande y $w\le w_0$, uniformemente en todas las clases, $A$ y las listas,
$$
 \boxed{\quad nw^2 C_{43}\ge c,\qquad
             n\big(w^2 C_{44}^{(1)}+w C_{44}^{(2)}\big)\ge c.\quad}
 \tag{5}
$$
Las constantes pueden depender de $\eta$ y de los tres parámetros fijos del filtro. Basta contar sucesos en los que todos los sitios visitados, incluida la partida, tienen grado al menos $\kappa_\eta/w$ para cierta $\kappa_\eta>0$. Así, o se tiene $C_{44}^{(1)}\ge c/(2nw^2)$ o se tiene $C_{44}^{(2)}\ge c/(2nw)$. No elimino la segunda posibilidad.

También hay una versión con los **tres saltos por rama y ninguna etiqueta de salto común**. Aquí se fija un contacto $z$ con dos parejas iniciales disjuntas $f,g\subset S_z$. A cada terna ordenada de este tipo le corresponde peso $1/(M h_z)$, la ley del cambio en equilibrio restringida a $D_z\ge4$. Para toda familia $B$ de esas ternas, simétrica en $f,g$ y de peso $\ge\eta$, se parte de $(z,f)$ y $(z,g)$. Se cuentan las dos ramas de tres saltos que cierran un ciclo limpio de seis lados, con $z$ y la llegada como contactos opuestos. Se exige (4) si se pidió y que **las seis ternas de contacto** estén en $B$, incluida la que se formaría al cambiar entre las dos parejas finales. La probabilidad sumada con los pesos originales verifica
$$
                         nw^2 C_{33}(B)\ge c .
 \tag{6}
$$
En particular, fijadas las listas, salvo peso $\le\eta$ de ternas, la probabilidad condicional de la colisión limpia desde esa terna, ya sin exigir $B$, es $\gg_\eta 1/(nw^2)$. De lo contrario se aplicaría (6) a la familia simétrica de las ternas malas con umbral $c/(2nw^2)$. Lo mismo vale en (5) para las respectivas cantidades condicionales al estado inicial, tomando como $A$ el conjunto de estados malos y después olvidando las restricciones en los estados siguientes. El cambio inicial de (6) distingue este experimento del de dos recorridos con la misma pareja de partida.

## 3. Selección de contactos y separación por restos

Para probar (5) y (6) adapto la [traza de la ronda 7, §§2–3](../../../concentracion/ronda7/traza.md), con las normalizaciones de los pasos originales. Hay que contar también los aciertos comunes de un primo **ausente de las parejas elegidas**. Para esto se usa el segundo momento de la matriz, además de su dimensión.

Sea $\tau=\kappa_\eta/w$ con $\kappa_\eta$ suficientemente pequeño. Por (1) se tiene $w>0$ para $n$ grande. El peso de estados en $D_x<\tau$ es a lo sumo $n\tau w/(2M)$. Además la unicidad de la intersección triple da
$$
 \sum_x D_x(D_x-1)(D_x-2)\le |\mathcal P|^3\le n^{1{,}107}.
$$
Así, por encima de $n^{0{,}108}$ el peso es $o(1)$. Estas dos estimaciones valen asimismo para el peso de las ternas de (6), cuya proyección al estado entrante está dominada por el uniforme. Al elegir $\kappa_\eta$ pequeño conservamos al menos la mitad de la masa exigida. Se toma $w_0$ tan pequeño que $\tau$ supere cualquier constante necesaria en función de $\eta$. Cubriendo los grados restantes con a lo sumo 23 intervalos de razón $\le n^{0{,}005}$, se obtiene un intervalo
$$
                \tau\le T\le D_x\le U\le n^{0{,}108},
       \qquad U/T\le n^{0{,}005}
 \tag{7}
$$
con masa $\gg_\eta1$. Los extremos pueden ser reales.

En (5) se conservan los estados de $A$ en este intervalo. Descarto por completo cada pareja que conserve menos de $\delta N_e$ estados, con $\delta>0$ suficientemente pequeña en función de $\eta$. Se pierden a lo sumo $\delta M$ estados. Guardo esta selección $A'$ para elegir $s$ e $y$ al final. Para (6) se conservan las ternas de $B$ que cumplen (7).

En cada $X_e$ se fija un entero $1\le d_e\le n^{0{,}004}$ y se separan los índices consecutivos $0,\ldots,N_e-1$ por resto módulo $d_e$. Llamo $V$ a cada celda, de pareja $e(V)$ y tamaño original $l_V$. Se tiene
$$
 l_V=N_e/d_e+O(1)\gg n^{0{,}258},\qquad b_*=\max_V l_V^{-1}\ll n^{-0{,}258}.
 \tag{8}
$$
El tamaño en el denominador incluye los sitios que no se usarán. En (5) se admite una transición $V\to W$ por $x$ cuando $x$ está en ambas celdas, sus parejas son disjuntas y ambos estados en $x$ están en $A'$. En (6) se pide en cambio que la terna esté entre las conservadas. Pongo
$$
 B_x(V,W)=\frac{\mathbf1_{\{\text{transición admitida por }x\}}}{l_V h_x},
 \qquad P=\sum_x B_x
 \tag{9}
$$
y $B_x=0$ fuera de los contactos admitidos. Aquí se promedia sobre la celda completa, permitiendo provisionalmente volver al mismo punto. La limpieza quitará esas repeticiones. La suma de cada fila de $P$ es $\le1$. Las matrices $B_x$ y $P$ son autoadjuntas con los pesos $l_V$, pues la admisibilidad es simétrica.

El mayor autovalor de $P$ supera una constante positiva independiente de las celdas. El cociente de Rayleigh del vector constante es el número de transiciones dirigidas ponderadas por $1/h_x$, dividido por $M$. En (6) basta la selección de ternas. Para (5), sean $t_x=\binom{D_x}2$ y $a_x$ el número de estados retenidos en $x$. El número de elecciones dirigidas disjuntas allí es al menos $a_x(a_x-2D_x)$, pues una pareja excluye a lo sumo $2D_x$ parejas. Usando $h_x\le t_x$ en la parte positiva y $h_x\gg D_x^2$ en el error,
$$
 \sum_{x\ \mathrm{retenido}}\frac{a_x(a_x-2D_x)}{h_x}
 \ge \frac{(\sum_x a_x)^2}{M}-O(M/T)\gg_\eta M.
 \tag{10}
$$
Esto justifica la elección de $w_0$.

En (5) también se tiene $\lambda_{\min}(P)\ge-C/T$. En la forma de (9) con pesos $l_V$, el bloque de $x$ es la matriz de unos sobre sus parejas conservadas menos la matriz de incompatibilidad, dividido por $h_x$. La primera es semidefinida positiva y la segunda tiene norma $\le2D_x$ antes de dividir, por la cota de filas y la simetría. Se suman los bloques, contando cada celda a lo sumo $l_V$ veces. Una máscara arbitraria de ternas puede romper esta estimación, por eso en (6) solo usaré la potencia par.

Denoto por $\Theta_j=\sum_\lambda |\lambda|^j$ los momentos espectrales, con multiplicidad. Como cada par de celdas que se comunica tiene un único contacto,
$$
 \Theta_6\gg_\eta1,\qquad
 \Theta_2=\sum_{V,W}P(V,W)P(W,V)
 \le b_*^2 \sum_{x\ \mathrm{retenido}} \frac{t_x}{h_x}
 \ll b_*^2 n/T^2\ll n^{0{,}484}/T^2 .
 \tag{11}
$$
En efecto en cada $x$ hay a lo sumo $t_x h_x$ transiciones, $t_x/h_x=O(1)$ desde grado cuatro y hay $O(n/T^2)$ contactos por (1). El factor $T^{-2}$ será decisivo.

## 4. Retirar todas las repeticiones a longitud seis y siete

Para $k=6,7$, el peso de una trayectoria cerrada es el producto de las entradas de (9), sin factor inicial. Se cuenta cada sucesión con su inicio y orientación. El total es $\operatorname{tr}P^k$. Sea $G_k$ el peso de las limpias. Probaré
$$
             0\le \operatorname{tr}P^k-G_k
                    \ll b_* U \Theta_{k-2}.
 \tag{12}
$$

Para cada primo $r$ sea $D_r^*$ la proyección diagonal sobre las celdas cuya pareja contiene $r$. Escribo
$$
 F_r=(1-D_r^*)\left(\sum_{x:\,r\in S_x} B_x\right)(1-D_r^*),
$$
con $1$ la identidad matricial. Marca el contacto que recibe $r$ sin usarlo en las parejas a ninguno de sus lados. Con los pesos $l_V$ se tienen las siguientes cotas de norma de operador.
$$
 \left\|\sum_x B_x^2\right\|\le b_*,
 \qquad
 \left\|\sum_r F_r^2\right\|\le b_* U,
 \qquad
 \left\|\sum_r D_r^*P^2D_r^*\right\|\ll b_*/T.
 \tag{13}
$$
Basta acotar las sumas de filas por autoadjunción y no negatividad de las entradas. Cada $B_x$ tiene suma de filas $\le b_*$ y $\sum_x B_x=P$. Cada $F_r$ tiene la misma cota, pues $r$ ajeno a la pareja de la celda solo acierta a lo sumo en un sitio de ella. La suma sobre $r$ cuenta cada transición a lo sumo $U$ veces. Finalmente, tras salir de una celda con $r$ se llega a una sin él. Para recuperarlo se necesita un único contacto posible, y a lo sumo $D_x-1$ parejas que lo lleven entre las $h_x$ elecciones antes del recorte. En la primera celda hay solo dos elecciones de $r$. Esto da la última cota.

Explico las comparaciones de trazas para incluir exponentes impares. Para matrices autoadjuntas $C_j$ y $0\le i\le a$,
$$
 \sum_j \operatorname{tr}(C_j P^i C_j P^{a-i})
       \le \operatorname{tr}\left(\left(\sum_j C_j^2\right)|P|^a\right)
       \le \left\|\sum_j C_j^2\right\| \Theta_a .
 \tag{14}
$$
En una base real ortonormal de vectores propios se mayoran los factores $|\lambda_s|^i|\lambda_t|^{a-i}$ por la media aritmética ponderada de los dos exponentes extremos. Al sumar, la simetría de $|(C_j)_{st}|^2$ identifica ambos extremos. La segunda desigualdad se lee en la diagonal de esa base. Para marcar dos contactos iguales se toma $C_j=B_x$, $a=k-2$. Para dos parejas con el mismo primo, la distancia es de dos a $k-2$, porque las consecutivas son disjuntas. Se usa el mismo desarrollo con $C_j=D_r^*$ y exponentes extremos $(2,k-2)$ y $(k-2,2)$. Resulta la traza de $\sum_r D_r^*P^2D_r^*$ contra $|P|^{k-2}$.

Si no hay primo repetido en las parejas y una etiqueta elegida aparece en otro contacto, se marca este último por $F_r$. Los exponentes en $\sum_r\operatorname{tr}(D_r^* P^i F_r P^{k-1-i})$ están entre uno y $k-2$. Por valores absolutos, la misma convexidad y simetría, el coste es a lo sumo
$$
 \sum_{r,s,t}|(D_r^*)_{st}(F_r)_{st}|\,|\lambda_s|\,|\lambda_t|^{k-2}
 \ll b_*\sqrt{U/T}\,\Theta_{k-2}.
$$
Aquí Cauchy usa las dos últimas matrices de (13) contra $|P|^{k-2}$. Si aún hay un primo común a dos contactos no contiguos, debe estar marcado en ambos por $F_r$. Se aplica (14) con $C_j=F_r$. Sumando sobre las posiciones, en número acotado, se obtiene (12).

Por Hölder, $\Theta_4\le \Theta_2^{1/2}\Theta_6^{1/2}$ y $\Theta_5\le \Theta_2^{1/4}\Theta_6^{3/4}$. Usando (7), (8) y (11) se obtiene
$$
 \begin{aligned}
 \Theta_6-G_6 &\ll n^{-0{,}016}(U/T) \Theta_6^{1/2}
                  \ll n^{-0{,}011}\Theta_6^{1/2},\\
 \operatorname{tr}P^7-G_7 &\ll n^{-0{,}137}U T^{1/4}(\Theta_6/T)^{3/4}
                  \ll n^{-0{,}002}(\Theta_6/T)^{3/4}.
 \end{aligned}
 \tag{15}
$$
La segunda usa $U,T\le n^{0{,}108}$. En particular $G_6=(1-o(1))\Theta_6\gg_\eta1$. En (5) la contribución negativa de la séptima potencia tiene módulo $\le (C/T)\Theta_6$. La positiva supera una constante por (10). Como $r^{3/4}\le1+r$ para $r\ge0$, queda, aumentando una constante absoluta $C_1$,
$$
                 G_6\gg_\eta1,\qquad
                 G_7+(C_1/T)G_6\gg_\eta1
                  \quad\text{en el caso de (5)} .
 \tag{16}
$$
La primera cota vale también en (6). Se han usado todos los grados del intervalo (7) simultáneamente. Separarlos en niveles de razón dos y pagar una pérdida logarítmica en cada cota inferior no bastaría con $w\to0$ arbitrariamente lento.

## 5. Divisibilidad de los lados y vuelta a la ley original

Sea $L_k$ la suma sobre los ciclos limpios con las restricciones de la selección de §3 y el filtro (4), ahora sin separar celdas, del peso
$$
                   \omega=\prod_{i=0}^{k-1} \frac1{N_{e_i} h_{z_i}} .
 \tag{17}
$$
La transición por $z_i$ sale de $e_{i-1}$, así que las longitudes del producto se han reordenado cíclicamente. No se cuenta el número de elecciones de divisores.

Sin filtro basta tomar $d_e=1$. Con filtro, para cada pareja elijo un primo de cada lista $\mathcal R_{e,j}$, con probabilidad proporcional a su recíproco y de manera independiente para cada $e,j$. El entero $d_e$ es el producto de los siete elegidos, $\le n^{7b}\le n^{0{,}004}$. Un ciclo contribuye a $G_k$ precisamente cuando $d_{e_i}\mid b_i$ para todo $i$, y en ese caso la celda para cada pareja es única. Su peso allí es a lo sumo $\omega\prod_i(2d_{e_i})$ por (8). Para todo entero no nulo $|m|\le n$ se tiene
$$
 \mathbf E\,[d_e\mathbf1_{\{d_e\mid m\}}]
   =\prod_{j=1}^7
      \frac{\#\{r\in\mathcal R_{e,j}:r\mid m\}}
           {\sum_{r\in\mathcal R_{e,j}}1/r}
   \le (1/(a\beta))^7.
 \tag{18}
$$
Se usó que las listas de una pareja son disjuntas y que hay a lo sumo $1/a$ divisores primos distintos mayores que $n^a$. La independencia se aplica en los distintos lados precisamente porque se retiraron las parejas repetidas. La esperanza del peso es cero si no se cumple (4). De (16) se deduce
$$
 L_6\gg1,\qquad L_7+(C_2/T)L_6\gg1\quad\text{en (5)},
 \qquad L_6\gg1\quad\text{en (6)} .
 \tag{19}
$$
Así queda un requisito sobre los multiplicadores verdaderos, con las constantes independientes de $n$. El sorteo de los divisores ha desaparecido.

En (5) para cada ciclo hay $\gg_\eta N_{e_0}$ elecciones de $s$ con $(s,e_0)\in A'$ y las exclusiones de §2. En efecto hay al menos $\delta N_{e_0}$ antes de excluir. Se retiran los contactos y los sitios con algún primo de sus listas ajeno a $e_0$. Cada uno de esos $O(U)$ primos acierta en a lo sumo un punto de $X_{e_0}$, y $U=o(N_{e_0})$. En la tercera fila de la tabla, después de elegir $s$, se elige análogamente $y$ entre $\gg_\eta N_{e_3}$ opciones, incluyendo $S_s$ entre las listas que evitar. Ningún primo de $e_3$ pertenece a $S_s$, por las exclusiones anteriores. Todos estos sitios tienen grado en (7).

Para comprobar los pesos, uso primero denominador $N_e$ en cada salto. El cambio a $N_e-1$ solo aumenta el peso de los caminos contados, cuyos saltos no son nulos. Para cada elección de ciclo y de los sitios adicionales, las probabilidades, incluida la partida, son
$$
 \begin{array}{c|c}
 C_{43},\ C_{44}^{(1)} & \omega\, h_{z_4}/(M N_{e_0})\\
 C_{44}^{(2)}          & \omega/(M N_{e_0}N_{e_3})\\
 C_{33}(B)             & \omega\, h_{z_4}/M \quad (z=z_1).
 \end{array}
 \tag{20}
$$
En la última fila las ramas recorren sucesivamente los lados $e_1,e_2,e_3$ y $e_0,e_5,e_4$. El cambio de salida en $z_1$ ya viene con el peso de la terna. En la primera fila hay dos saltos por $e_0$ y ningún sorteo de pareja en $z_4$. En la segunda hay dos saltos por cada una de $e_0,e_3$ y se hacen los seis cambios del ciclo. El orden de las ramas y los contactos determina el ciclo con inicio dado, sin multiplicidad adicional. Sumando (20) y usando $h_{z_4}\gg T^2$ en las filas que lo llevan,
$$
 nC_{43}\gg T^2 L_6,\quad nC_{44}^{(1)}\gg T^2 L_7,\quad
 nC_{44}^{(2)}\gg L_6,\qquad nC_{33}(B)\gg T^2L_6
 \tag{21}
$$
con la respectiva selección. Puesto que $T\ge\kappa_\eta/w$, (19) prueba (5) y (6).

### 5.1. Marcas elegibles y alcance del filtro

Se puede incluso imponer (4) sustituyendo $b_i$ en la lista $j$ por
$$
                     g_{e_i,j}(z_{i+1})-g_{e_i,j}(z_i)
 \tag{22}
$$
donde cada $g_{e,j}$ es una inyección de $X_e$ en $[-n^C,n^C]\cap\mathbb Z$, $C\ge1$ fijo. Todas se eligen con las listas. Para conservar la divisibilidad del propio multiplicador en una de las listas basta usar como $g$ el índice en la progresión. Por ejemplo otra lista permite usar dos veces el índice más un bit arbitrario por incidencia.

En la prueba se separa cada $X_e$ por los siete restos de las funciones en sus primos sorteados. Hay a lo sumo $d_e$ celdas. Se retiran las de tamaño menor que $\gamma N_e/d_e$, a coste total $\le\gamma M$ en estados. En (6) se retiran las ternas incidentes a una celda retirada, a coste de peso $\le2\gamma$ por las dos marginales. Se elige $\gamma>0$ fijo en función de $\eta$ bastante pequeño para mantener (10) o la masa de ternas. Para la extensión final se sigue usando $A'$ de antes de este retiro. Se pueden dejar las celdas pequeñas como filas y columnas nulas, usando $b_*$ solo para las demás. Sigue (8) en su cota inferior con otra constante. Cada ciclo que contribuye determina sus celdas, ahora con peso $\le\omega\prod_i(d_{e_i}/\gamma)$. La esperanza se mayora como en (18), con el numerador de cada factor calculado en su propia diferencia no nula de módulo $\le2n^C$. El límite de cada factor pasa de $1/(a\beta)$ a $(C+1)/(a\beta)$. No se condiciona la ley de los primos por la supervivencia de las celdas. Esto prueba la variante.

El argumento con celdas sirve por tanto para diferencias de numeraciones arbitrarias de altura controlada. Su uso aritmético en (3)–(4) requiere la numeración por el índice real y la misma clase por primo para todas las incidencias. No hay conclusión de independencia entre los $b_i$ tras condicionar por un cierre.

### 5.2. Muchos recorridos simultáneos de cuatro saltos

Hay otra consecuencia para la última fila de la tabla de §2. Aquí el recuento es de recorridos distintos, sin cota inferior para su probabilidad conjunta. Se puede partir **cada** $X_e$ arbitrariamente en a lo sumo $n^{0{,}004}$ celdas, antes de elegir el estado inicial. Se exige que cada salto de cada rama se mantenga en una celda de su propia pareja. En particular, si se elige con antelación **cualquier** entero $1\le d_e\le n^{0{,}004}$ por pareja y se usan los restos del índice, **cada multiplicador efectivo** de cualquier rama será divisible por su $d_e$. Se pueden fijar así todos los divisores de (4) en vez de promediarlos.

Para cada $\eta>0$ fija, $n$ grande y $w\le w_0(\eta)$, salvo una fracción $\le\eta$ de estados $(s,e)$, existe una pareja $f$ disjunta de $e$ con la siguiente propiedad. Para al menos $c_\eta n^{0{,}258}$ sitios $y\in X_f$ existen
$$
                          \lfloor n^{0{,}010}\rfloor
$$
recorridos de cuatro saltos de $(s,e)$ a $(y,f)$, sin cambio final, que cumplen la restricción de las celdas y tales que **dos cualesquiera** forman la configuración limpia de $C_{44}^{(2)}$. Se prescinde aquí de (4) si las celdas no se han elegido para imponerlo. Todos los sitios tienen grado al menos $\kappa_\eta/w$. Los contactos intermedios de los recorridos se pueden fijar para todos esos $y$ a la vez.

Para demostrarlo se toma cualquier $A$ de masa $\ge\eta$ y se busca al menos una partida así en $A$. Conservo los estados de $A$ en (7). Elimino las celdas $V$ de tamaño menor que $\gamma N_e/n^{0{,}004}$ y las que tengan menos de $\gamma l_V$ estados conservados. La pérdida total es a lo sumo $2\gamma M$. Tomo $\gamma=\gamma(\eta)$ positivo bastante pequeño. Las cuentas (8)–(15) para la sexta traza solo requieren la cota inferior de tamaños en (8) para las celdas restantes y (10). Se mantienen por la misma prueba.

Como en [traza, §4](../../../concentracion/ronda7/traza.md), separo el ciclo en dos caminos de tres transiciones entre celdas $V,W$. La suma de los pesos de los ciclos con estos extremos es $P^3(V,W)P^3(W,V)$. Condicionando por ellos y revirtiendo la segunda mitad, las dos mitades tienen leyes independientes e idénticas. La razón de los pesos de un camino y de su reverso solo depende de $l_V,l_W$. Por (11) y (15), tras dividir por $\Theta_6$, hay dos extremos para los que la probabilidad condicional de un ciclo que incumple la limpieza es $\ll_\eta n^{-0{,}011}$. En particular las parejas de esos extremos son disjuntas.

Se toman $2m$ caminos con esta ley de forma independiente, $m=\lfloor n^{0{,}010}\rfloor$. La esperanza del número de pares que no dan ciclos limpios es $O_\eta(m^2 n^{-0{,}011})<m$. En una realización con menos de $m$ pares malos se retira un camino por cada par malo y se conservan $m$ compatibles. Cada camino registra tres contactos y dos parejas intermedias. Al añadir $s\in V$ e $y\in W$ se obtiene la longitud cuatro. Para $s$ se dispone de al menos $\gamma l_V$ opciones conservadas antes de excluir los contactos y los demás aciertos indebidos. Como en §5, se excluyen a lo sumo $O(mU)=o(n^{0{,}258})$ opciones, por unicidad triple. Fijada una elección válida, lo mismo da $\gg_\eta n^{0{,}258}$ opciones simultáneas para $y$, evitando además los aciertos de $s$. Todas las incidencias están incluso en $A$. Tomando como $A$ el conjunto de los estados que no tienen la propiedad sin la restricción a $A$, se obtiene el cuantil anunciado.

En particular, pedir muchos recorridos sin reutilización interna, con extremos comunes y con divisores prefijados por pareja, sigue siendo necesario a longitud cuatro. La prueba antigua producía caminos paralelos de longitud logarítmica con multiplicadores pequeños. Aquí la progresión completa permite una longitud fija. No se piden multiplicadores iguales entre recorridos.

## 6. Consecuencia de primer orden y límite de la deducción

Bastaría probar, para cada asignación y $n$ grande, que se puede elegir una máscara de masa $\eta$ y, si conviene, listas de parámetros fijos, de modo que $C_{43}\le K/n$ con $K$ fijo positivo. Lo mismo bastaría para $C_{33}(B)$ o para $C_{44}^{(1)}+C_{44}^{(2)}$. En el primer caso, por (5) se tendría $w\ge\epsilon=\min(w_0,\sqrt{c/K})$. En el de cuatro contra cuatro se tendría $w\ge\min(w_0,1,c/K)$, pues para $w\le1$ ambos pesos de (5) son a lo sumo $w$. También basta excluir una sucesión $w\to0$, por extracción. En particular, solo acotar el primer término de cuatro contra cuatro deja pendiente el segundo, en el que una pareja de llegada se habría concentrado.

Para cualquier $\epsilon>0$ uniforme así obtenido se elige $\xi=\exp(-1-\epsilon/2)$. El corte $(n^\xi,n]$ contiene la franja porque $\xi<1/e<u$, como se comprueba con $\sum_{j=0}^6 1/j!=1957/720>125/46=1/u$. Sumando longitudes y el redondeo de a lo sumo $\pi(n)=o(n)$ se dispone de $(1+\epsilon/2+o(1))n$ incidencias por §1. El exceso es monótono al incorporar clases, así que se pierden al menos $\epsilon n$. Quedarían al menos $(\epsilon/2-o(1))n$ huecos y $\limsup\varepsilon_n\le \xi<1/e$. La deducción conserva el extremo inferior estricto. No se da el antecedente ni se alcanza $0{,}36$.

En (6) todos los multiplicadores son efectivos. Además, para casi todo cambio en el sentido de los cuantiles después de (6), las dos ramas con sus dos direcciones iniciales **ya fijadas** deben tener muchas coincidencias con las cuatro etiquetas finales nuevas respecto de las iniciales. La mera conservación de la distribución por un salto o el recuento de historias no da esta conclusión para dos direcciones prescritas. Tampoco se exige que toda submedida arbitraria de historias conserve las cotas. La poda es común en las incidencias o, en (6), en las ternas de contacto.

### 6.1. Una condición en frecuencias antes de los dos sorteos finales

Se puede quitar del ensayo tanto la reunión exacta como la elección de las dos posiciones finales. Fijada la terna inicial $(z,f,g)$ de (6), se hacen **dos** saltos independientes por rama, con sus cambios. Sean $x,x'$ las posiciones después de esos saltos, $i,i'$ las parejas entrantes y $e,e'$ las parejas salientes. Se guarda el indicador $J$ de las siguientes condiciones previas.

* Los cinco contactos ya conocidos, ordenados desde $x$ hasta $x'$ pasando por $z$, son distintos. Las listas no contiguas son disjuntas y las contiguas comparten solo la pareja de su lado.
* Los cuatro lados ya recorridos satisfacen (4) si se utiliza el filtro. Se han hecho cambios a parejas disjuntas, también en $x,x'$. Las seis parejas son disjuntas dos a dos.

Así, antes de elegir $e,e'$, si las listas satisfacen las condiciones y hay cambios posibles, se promedian de forma independiente los productos de dos primos de $S_x\setminus i$ y los de $S_{x'}\setminus i'$. En el suceso $J=1$ pongo
$$
 m=m_e,\quad m'=m_{e'},\quad D=mm',\quad
 K=\left\lfloor D/(8n)\right\rfloor,\quad
 \theta=(x'-x)\overline m/m',\qquad m\overline m\equiv1\bmod m'.
$$
Escribo $\mathrm e(t)=\exp(2\pi\mathrm i t)$. Defino
$$
 \mathcal H_D=\{h\in[K,2K)\cap\mathbb Z:\gcd(h,D)=1\},\qquad
 V(z,f,g)=\mathbf E\!\left[
 J\,\frac1K\left|\sum_{h\in\mathcal H_D}\mathrm e(h\theta)\right|^2
 \ \middle|\ z,f,g\right].
 \tag{22a}
$$
La expresión se toma cero fuera de $J$. Se tienen $K\asymp D/n$, $n^{0{,}472}\ll K\ll n^{0{,}476}$ y $|\mathcal H_D|\ge K/2$ para $n$ grande, pues se quitan a lo sumo $4(Kn^{-u}+1)$ índices. Para $m,m'$ fijos, si $x'-x$ se reemplazara por un residuo uniforme módulo $m'$, la media del cuadrado normalizado sería $|\mathcal H_D|/K\le1$ por ortogonalidad, dado que $K<m'$. Esto solo calcula la escala de referencia.

**Consecuencia.** Si $w\to0$, salvo peso $\le\eta$ de ternas,
$$
                        V(z,f,g)\gg_\eta w^{-2}.
 \tag{22b}
$$
En efecto, para poder cerrar en un mismo $y$ es necesario $J=1$ y
$$
       \theta\equiv \frac{y-x}{D}\pmod 1.
$$
Esto se sigue de $m\mid y-x$ y $m'\mid y-x'$. Para tal cierre los argumentos de cualesquiera dos sumandos difieren módulo $2\pi$ en a lo sumo $2\pi K n/D\le\pi/4$. Al desarrollar el cuadrado, cada parte real es al menos $1/2$, así que el cuadrado normalizado es al menos $K/8$. La probabilidad condicional de la reunión multiplicada por $n$ es a lo sumo
$$
           \frac{n}{(N_e-1)(N_{e'}-1)}\le4D/n\le64 K
$$
por la unicidad del punto y el redondeo. Si no puede haber cierre su probabilidad es cero. Por tanto $512V$ mayora la probabilidad condicional de (6) sin máscara, multiplicada por $n$. El cuantil de (6) prueba (22b). Este ensayo no exige comprobar las listas ni los divisores en un punto de llegada. Incluso se puede sustituir $\mathcal H_D$ por cualquier conjunto de al menos $K/2$ enteros en $[H,H+K)$ para un entero $H$, fijados en función de $D$.

La restricción de coprimalidad dentro del cuadrado **no** se extiende a las diferencias de frecuencias al desarrollarlo. Hay una obstrucción exacta. Si una función real no negativa sobre $\mathbb Z/m'\mathbb Z$ solo tiene frecuencia cero y frecuencias coprimas a $m'$, al promediar en cada clase lateral del subgrupo de orden $p\mid m'$ primo se obtiene su media global $\mu$. Por positividad su máximo es a lo sumo $p\mu$. Así una mayorante no negativa de media acotada con esa restricción no puede dar altura $\gg K$, pues $p\le n^{0{,}369}=o(K)$. Esta prueba usa únicamente la suma de las raíces de la unidad. Si se busca cancelar las frecuencias tras desarrollar (22a), hará falta tratar también las diferencias divisibles por un factor de $m'$.

### 6.2. Separación exacta de los cuatro factores de cierre

Se puede efectuar por completo la media sobre el primo que desaparece de la fase. Es importante no redondear la longitud antes de tomarla. Para $L>0$ real y $t\in\mathbb R/\mathbb Z$ escribo
$$
 \Phi_L(t)=\sum_{|h|<L}\left(1-\frac{|h|}L\right)\mathrm e(ht),
 \qquad h\in\mathbb Z.
$$
Esta expresión es no negativa. Si $L=k+\alpha$ con $k=\lfloor L\rfloor$, $0\le\alpha<1$, entonces $L\Phi_L$ es la suma de los cuadrados de los módulos de las sumas geométricas de longitudes $k$ y $k+1$, con pesos $1-\alpha$ y $\alpha$. Basta comparar los coeficientes. En particular $\Phi_L(0)\ge L$.

Mantengo el experimento de §6.1 hasta justo **antes** de sortear $e,e'$. El indicador $J$ no depende de la elección de las parejas salientes. En efecto, se comprueban las condiciones para los cinco contactos y los cuatro primeros lados, incluidas las elecciones disjuntas en los cambios, y se exige $D_x,D_{x'}\ge4$. Los primos restantes en los dos extremos son ajenos a todos los otros contactos por las condiciones sobre las listas. Cuando $J=1$, para $a,b\in\{1,2\}$ se eligen independientemente $a$ primos distintos de $S_x\setminus i$ y $b$ de $S_{x'}\setminus i'$ de manera uniforme. Sean $M_1,M_2$ sus respectivos productos, $Q=M_1M_2$ y $A_Q$ el único residuo módulo $Q$ que cumple las clases de todos los primos elegidos. Es decir, $A_Q\equiv x\bmod M_1$ y $A_Q\equiv x'\bmod M_2$. Ahora centro el intervalo de llegada en $n/2$ y tomo
$$
   L=\frac{Q}{8n},\qquad
   t=\frac{A_Q-n/2}{Q}\pmod1 .
$$
La fase solo depende del conjunto de primos de salida y de las clases, sin otra información sobre los contactos. Por el resto chino
$$
   \mathrm e(ht)=\mathrm e(-hn/(2Q))\prod_{p\mid Q}
   \mathrm e\!\left(\frac{h a_p\overline{(Q/p)}}p\right)
$$
donde cada inverso se toma módulo su propio primo.
Sea $V_{ab}$ la esperanza de $J\Phi_L(t)$ dada la terna inicial, usando cero si $J=0$. En el caso $a=b=2$, sea $R_{22}$ la misma esperanza con la suma restringida a $h\ne0$, $\gcd(h,M_1M_2)=1$. Este último promedio es real con signo. Para $n$ grande, con $\mathbf E$ condicionada a la misma terna, se tiene exactamente
$$
                V_{22}=R_{22}+2V_{12}+2V_{21}-3\mathbf E J.
 \tag{22c}
$$

En efecto, para $a=b=2$ ningún entero $0<|h|<L$ puede tener dos factores primos distintos de $M_1M_2$, pues $L\le n^{4v-1}/8<n^{2u}$. Para cada primo $r\mid M_1M_2$, la parte de los múltiplos de $r$, **incluido el cero**, es $\Phi_{L/r}(rt)$. Al borrar $r$ del producto que lo lleva, la longitud nueva es $L/r$ y la fase nueva es $rt$ módulo uno. Basta reducir $A_Q$ módulo $Q/r$ para obtener $A_{Q/r}$. Al borrar un elemento al azar de una pareja uniforme queda un primo uniforme. Las dos opciones por pareja dan los factores dos de (22c). Solo el cero se ha contado cuatro veces.

En caso de cierre, $\|t\|_{\mathbb R/\mathbb Z}\le n/(M_1M_2)$ para $a=b=2$, luego cada coseno de la suma vale al menos $1/2$. Se obtiene $\Phi_L(t)\ge L/2$. Como en §6.1, la probabilidad condicional de la reunión multiplicada por $n$ es a lo sumo $32L$. Es decir, $64V_{22}$ mayora la probabilidad del suceso limpio de (6) sin máscara multiplicada por $n$. Así, bajo $w\to0$, salvo un peso $\le\eta$ de ternas,
$$
             \max\{R_{22},V_{12},V_{21}\}\gg_\eta w^{-2}.
 \tag{22d}
$$
La escala de la suma con tres factores es $n^{0{,}104}\ll L\ll n^{0{,}107}$ frente a $n^{0{,}472}\ll L\ll n^{0{,}476}$ con cuatro. Como $L<Q$, el promedio de $\Phi_L$ al sustituir $A_Q$ por un residuo uniforme es exactamente uno y el de la suma restringida es cero. En los casos con tres factores solo se sortea un primo en uno de los extremos. Estas medias no exigen que ese primo se pueda completar a una pareja que permita la reunión. Además $V_{12}(z,f,g)=V_{21}(z,g,f)$ por simetría.

El contraste con tres factores admite una condición en intervalos. Para $j=0,1,\ldots$ defino en el experimento de $V_{21}$
$$
   B_j(z,f,g)=2^{-j}\,\mathbf E\!\left[J L\,\mathbf1_{\{\exists y\equiv A_Q\bmod Q:\ |y-n/2|\le 2^j n\}}\right].
$$
Entonces
$$
      V_{21}\ll\sum_{j\ge0}2^{-j}B_j\ll\sup_j B_j.
      \tag{22e}
$$
En efecto, para $L\ge1$ las dos sumas geométricas dan
$\Phi_L(t)\ll L\min(1,(L\|t\|_{\mathbb R/\mathbb Z})^{-2})$, con el primer término si $t=0$. Para el primer índice $j$ en que se cumple la condición del indicador, esto es $O(2^{-2j}L)$, usando $Q=8nL$. En la escala de referencia de residuo uniforme se tiene $B_j=O(1)$ para todo $j$ por conteo de los enteros del intervalo. En (22e) los sitios mayores que $n$ o menores que uno se permiten solo para la prueba de tres clases. La ley del paseo sigue usando exclusivamente $I$.

## 7. Una obstrucción para imitar los saltos mediante cuerpos finitos

Una segunda prueba examina la información de un solo multiplicador independiente. En los enteros, si se observa únicamente $Y-X\ne0$ de un salto de $X$ a $Y$, la pareja se recupera con probabilidad uno. En efecto dos parejas distintas darían tres divisores primos distintos $>n^u$ de un mismo entero no nulo de módulo $<n$. La misma observación vale tomando dos puntos distintos de una progresión uniformemente. Impongo esta prueba de reconocimiento a modelos que intenten imitar el transporte de las parejas sin fijar cómo se codifican los multiplicadores.

### 7.1. Reconocimiento y cartas polinómicas

Ahora $q$ es primo, $d\ge2$ fijo, $I=\mathbb F_q^d$, $n=q^d$. Hay una familia finita de subconjuntos, uno por etiqueta. Se mantienen los significados de $S_x,D_x,w,X_e,N_e,M$ de §1 para sus incidencias, salvo la descripción por congruencias. Supongo $M\ge c_0 n$ y $N_e=0$ o $N_e\ge2$ para cada pareja. Se elige $e$ con peso $N_e/M$ y $(X,Y)$ uniforme entre los pares **ordenados distintos** de $X_e$. Se permite devolver una lista de hasta $R\ge1$ parejas al ver $\Delta=Y-X$. Sea $p$ su probabilidad de contener la verdadera.

Para cada pareja con $N_e>0$ permito un conjunto $A_e\subset I$ con $|A_e|\le B N_e$, $B\ge1$. Puede ser vacío. Para toda carta no vacía se exige la siguiente propiedad, con $L\ge1$ común. Todo polinomio de grado total $D$ que no se anule idénticamente sobre $A_e$ tiene a lo sumo $(LD/q)|A_e|$ ceros en $A_e$. Sea
$$
                 \delta=M^{-1}\sum_e |X_e\setminus A_e|.
$$
Sirve, por ejemplo, la imagen de una aplicación polinómica desde un espacio $\mathbb F_q^{k_e}$, de grado a lo sumo $L$, si el argumento uniforme da la medida uniforme de la imagen. Se compone el polinomio con la carta. La cota de ceros usada aquí se prueba por inducción en el número de variables. Si el grado en la última es $j$, el coeficiente principal tiene grado a lo sumo $D-j$ en las anteriores. Fuera de sus ceros hay a lo sumo $j$ raíces en la última variable. Junto al caso univariado esto da la fracción $D/q$ para cualquier polinomio no nulo de grado $D$.

**Lema.** Para $0<w\le1$,
$$
            p\le 2\delta+C_{d,c_0}(RBL)^{d/(d+1)}w^{2/(d+1)} .
 \tag{23}
$$
La estimación es uniforme en las cartas y en la regla que propone la lista. No se suponen direcciones lineales para las intersecciones. La idea de anular un polinomio en el conjunto pequeño y mirar su parte homogénea es la del método de [Z. Dvir para Kakeya en cuerpos finitos](https://arxiv.org/abs/0803.2336). Aquí se propaga la anulación a partir de **solapamientos con trasladados**.

Para la prueba fijemos $2w\le t\le1$ y $H=\{D_x\ge t/w\}$. Se tiene
$$
 |H|/n\le 2w^2/t,\qquad
 \frac1M\sum_{x\notin H}\binom{D_x}2\le t/(2c_0).
$$
Hay un polinomio formal no nulo $F$ que se anula en $H$ de grado $D\le d |H|^{1/d}$. Basta admitir los monomios de grado a lo sumo $\lfloor |H|^{1/d}\rfloor$ en cada variable y resolver las ecuaciones homogéneas. Si $H$ es vacío se toma la constante uno. Sea $F_D$ la parte homogénea superior.

Descarto las muestras con alguno de $X,Y$ fuera de $A_e$ o $X$ fuera de $H$, a coste $\le2\delta+t/(2c_0)$. Para las cartas en que $F$ no se anula idénticamente, el suceso restante requiere $X\in H\cap A_e$ y cuesta en total $\le BL D/q$. Las demás cartas satisfacen $F|_{A_e}=0$.

Sea $h$ un desplazamiento con $F_D(h)\ne0$. Probaré que para cualquiera de estas últimas cartas se cumple
$$
                 |\{x\in A_e:x+h\in A_e\}|\le (LD/q)|A_e| .
 \tag{24}
$$
Si la desigualdad fallase, $F(x+h)$ se anularía en toda la carta. Inductivamente, sabiendo que $F(x+(i-1)h)$ se anula allí, los mismos $x$ del solapamiento son ceros de $F(x+i h)$ y se obtiene de nuevo la anulación en toda la carta. Como $q$ es primo, esto produce todos los valores de la recta $x+\lambda h$, $\lambda\in\mathbb F_q$, para cualquier $x$ de la carta. Al fallar (24) se tiene $D<q$. El coeficiente de $\lambda^D$ en $F(x+\lambda h)$ es $F_D(h)$, imposible por el número de raíces. La hipótesis de cuerpo primo se usa aquí. Los múltiplos enteros de $h$ en una extensión propia pueden no recorrer esa recta.

Para un desplazamiento prescrito $h\ne0$, la masa de una pareja propuesta por la lista con $X,Y\in A_e$ es el número de representaciones permitidas dividido por $M(N_e-1)$. Si $F_D(h)\ne0$, (24) lo acota por $2BLD/(Mq)$. Para los desplazamientos excepcionales usamos la cota $2/M$, y hay a lo sumo $Dq^{d-1}$ por la cota de ceros. Se sigue
$$
 p\le2\delta+O_{d,c_0}\left(t+RBL(w^2/t)^{1/d}\right).
$$
Tomando $t=(RBL)^{d/(d+1)}w^{2/(d+1)}$ se obtiene (23) cuando $2w\le t\le1$. Si $t>1$ basta $p\le1$ y si $t<2w$, como $d\ge2$ y $RBL\ge1$, resulta $w$ separado de cero en función de $d$. Esto termina la prueba.

Así, para $w\to0$, $\delta\to0$ y $RBL=o(w^{-2/d})$, el reconocimiento tiene probabilidad $o(1)$. La obstrucción permite una carta distinta por pareja, errores en las incidencias y una lista que crece. En particular impide reproducir a la vez la pérdida pequeña y el reconocimiento exacto, incluso si se tolera una fracción decreciente de fallos. Para aplicar (23) a enteros faltaría una representación común que llevara las diferencias a desplazamientos reconocibles en el campo y las progresiones a tales cartas. El paso a cifras no da automáticamente esa representación.

### 7.2. Cálculo exacto en el contraste de la ronda 8

Para el modelo afín de [campoTernas, §1](../../../concentracion/ronda8/campoTernas.md) la probabilidad óptima de acertar con una sola propuesta es exactamente $q^{-10}$. Rehago la cuenta. Las posiciones son $(U,V,W,Y,Z)$ con tres vectores de dimensión seis, $U_6=0$ y dos escalares en $\mathbb F_q$, $q$ primo impar. La etiqueta $(t,u')$, $t\ne0$, impone
$$
 U+tV+t^2W=u',\qquad Y+tZ=(u')^t J W
$$
para $J$ alternante invertible, donde el superíndice sobre el vector indica traspuesta. Para dos parámetros distintos $t,r$ y vectores $u',v'$ se despejan $U,V$ en función de $W$ y se fija $W_6$ porque $tr\ne0$. Se determinan $Y,Z$ por las dos ecuaciones escalares. Así hay $q^5$ posiciones por pareja admisible. Para parámetros iguales y vectores distintos no hay posiciones.

Dado un desplazamiento no nulo entre dos puntos de una intersección se cumple
$$
 \Delta V=-(t+r)\Delta W,\qquad
 \Delta U=tr\,\Delta W,\qquad \Delta W_6=0 .
$$
El vector $\Delta W$ no puede ser cero, pues entonces se anulan también las otras dos diferencias escalares. Una coordenada no nula recupera $t+r$ y $tr$, luego el par no ordenado de parámetros. Fijado su orden, los vectores $u'$ y $v'$ han de satisfacer respectivamente
$$
 (u')^t J\Delta W=\Delta Y+t\Delta Z,\qquad
 (v')^t J\Delta W=\Delta Y+r\Delta Z .
$$
Hay exactamente $q^5$ elecciones independientes en cada ecuación. Para cada pareja resultante la traslación preserva toda su intersección por las ecuaciones anteriores. Así el desplazamiento tiene $q^{10}$ explicaciones equiprobables. La reparación del §2 del modelo añade $q^5$ encuentros solo en cada pareja antes vacía. Estas parejas, con el mismo parámetro, representan $(q^6-1)/((q-1)q^6-1)=O(1/q)$ de la masa final. El éxito con una propuesta sigue siendo $o(1)$. El contraste prueba una diferencia de orden uno con los enteros, incluso conservando los tamaños y la unicidad de ternas. No usa una ley de mezcla de varios pasos.

## 8. Falsaciones y comprobación finita

El [programa](verificar.py) usa enteros y fracciones de la biblioteca estándar. Se eligió $n=2^{40}$ para que los extremos de la banda se comprueben por $2^{368}<p^{25}\le2^{369}$. Hay 66 primos. Construí dos ciclos por búsqueda de sumas iguales de productos, uno de cada longitud. Los testigos se guardan en la constante EDGES. A partir de $z_0=2^{39}$ los multiplicadores son
$$
       (1,1,1,-1,-1,-1),\qquad (2,1,1,-1,-1,-1,-1).
$$
El segundo requiere la paridad adecuada. Cada ejemplo se comprueba también multiplicando la lista por dos y por seis. Para cada lado se toman como puntos adicionales $z_i+13m_{e_i}$ y $z_i+17m_{e_i}$. Se asigna una clase a **cada** primo, con al menos cuatro aciertos en todos los puntos señalados y con grado cinco en algunos contactos para variar $h_x$. Se comprueban las listas exactas en esos sitios. Las asignaciones son independientes entre ejemplos. La máscara retiene en cada lado sus extremos y los dos puntos adicionales, con esa pareja. No se asigna a estas instancias la hipótesis asintótica de pequeña pérdida.

* La enumeración de las dos ramas con sus sorteos independientes, por separado del recuento por ciclos, contrasta (20) usando $N_e-1$ en los saltos y $M$ calculado por el resto chino. Se inician en los puntos adicionales y se requieren esos puntos para el último sitio compartido en la tercera fila de la tabla de §2. A esas 300 parejas de historias se añaden 36 de tres contra tres con las ternas iniciales de (6). Para estas últimas se comprueban también la congruencia del ángulo y las desigualdades racionales usadas en (22a)–(22b). Para (22c) se contrastan la reducción de las fases y la descomposición de los pesos de las frecuencias, sin aproximar exponenciales.
* En las máscaras hexagonales hay traza sexta positiva y traza séptima cero. Esto detecta el error de minorar una traza impar solo por el mayor autovalor. No refuta una cota para todas las máscaras de masa fija bajo $w\to0$.
* Para cada anillo se prueban todas las asignaciones de $d_e\in\{2,3\}$, además del caso sin partir. Se calcula la traza por multiplicación de matrices y se enumeran los cierres limpios. En los hexágonos que sobreviven se recupera su peso también por la ley de los dos caminos de tres cambios condicionados a celdas opuestas, como en §5.2. Se verifica la esperanza al elegir el divisor con probabilidad proporcional al recíproco y mantener el tamaño exacto de cada celda. Dos listas de multiplicadores no sobreviven a ninguna elección y cuatro tienen promedio positivo. Los números dos y tres son un ensayo finito de una lista. En el primer ensayo para (11) faltaba el factor $t_x/h_x$ al acotar la segunda traza. La desigualdad escrita y el programa lo conservan.
* Para (24) se prueban en $\mathbb F_{11}^3$ las once rectas $(t,c,ct)$ y la parábola $(t,t,t^2)$ sobre la cuádrica $xy-z=0$. Se recorren todos los desplazamientos. En 122 pares de carta y desplazamiento el solapamiento supera el umbral y se comprueba la propagación a todos los múltiplos y la anulación de la parte superior.
* Para §7.2 se reduce la dimensión de los tres vectores de seis a dos y se enumeran todos los puntos y las parejas con $q=3,5$. Cada desplazamiento admite entonces $q^2$ explicaciones con el mismo peso. Se comprueba que la fracción óptima de aciertos sea $1/q^2$.
* El caso negativo cambia el primer multiplicador del heptágono de dos a uno sin alterar los demás. La suma entera ya no se cierra. Los cálculos comprueban identidades y distinguen simplificaciones falsas, sin certificar las estimaciones asintóticas.

## 9. Procedencia, reproducción y relevo

La [ficha B-304](../../../docs/research/priority-state.json), con clave de reserva 0bfc25f2fd2e684cb7e3563740aef799ea045cbe0158d09adff48680024cdf57, atribuye al orquestador la propuesta de dos recorridos con multiplicadores independientes. Las nueve fuentes de la ficha coinciden byte a byte con sus SHA-256. La copia de trabajo se mantuvo en la revisión indicada al principio. No hay remoto configurado. En el cotejo con la referencia local 20e0fc8009755811397975fe2df5c5df410ee0b7, versiones 115/14/235, seguían idénticas la ficha, su reserva, las fuentes y los cinco controles de partida. La actualización del estado sobre B-302 y B-303 no interviene en la prueba.

**Lecturas.** Se leyó la ficha, el estado, el [resumen del obstáculo](../../../docs/research/bottleneck-brief.md) y los relevos pertinentes. La lectura de los informes extensos de antecedentes fue parcial. Los pasos matemáticos empleados se reconstruyen en este informe.

* De [B-299, §§7.5–7.6](../mezcla_planos/informe.md) proceden los estados y la alternativa de cambiar uniformemente a una pareja disjunta. Se cotejaron también su [alcance](../mezcla_planos/alcance.md) y el [dictamen, §§5–6 y anexos B y C](../../reviews/lectura_mezcla/informe.md). En (30) de aquel informe los multiplicadores se prescriben en común a longitud logarítmica. Aquí las posiciones siguientes se sortean independientemente en la progresión completa, sin consulta exterior.
* El [paseo doble B-258, §§7–9](../paseo_doble/informe.md) distingue la mezcla de los órdenes y la conservación de dos clases en cada paso. Aquí se conservan ambas en el salto y se cuentan coincidencias **de posición**, incluso si se exige que las parejas al llegar sean disjuntas. Se consultaron además los alcances de [B-253](../copias_filas/alcance.md), [B-292](../entropia_p/alcance.md) y [B-298](../fases_por_pareja/alcance.md).
* La [traza de la ronda 7](../../../concentracion/ronda7/traza.md), SHA-256 04744d70777ef0dd12902d9427a0428531d9b35c15ffd45c471666ed01d5178e, aporta las matrices marcadas y la selección de caminos condicionados. (11) y (15) evitan aquí elevar a una potencia creciente. En (12) se incluye la repetición de primos ausentes de las parejas del ciclo. El [modelo de la ronda 8](../../../concentracion/ronda8/campoTernas.md) sirve de contraste directo en §7.2.

**Controles del autor.** Se ejecutaron en Python 3.12.14 los cuatro comandos siguientes desde cada una de las seis carpetas de la tabla. En una pasada con límite de espacio de direcciones de 2 000 000 000 bytes y tiempo máximo de ocho segundos por ejecución, ninguna llegó a tres segundos. En cada pareja de modos las salidas estándar fueron idénticas por bytes y no hubo salida de error. Los casos normales terminaron en código 0 con CONTROL_OK y los de falsación en código 10 con VIOLATION.

~~~sh
python3 verificar.py
python3 -O verificar.py
python3 verificar.py --self-test
python3 -O verificar.py --self-test
~~~

| Carpeta en research/packets | SHA-256 de verificar.py |
|---|---|
| cuatro_saltos | 77ab16d7c1474980fb384acde0ab639f290c20a81a152d2ecf31b260984fa1f6 |
| mezcla_planos | b8ad3d18cb07cdaca45d8ab6f8eb58b0e91cba6116e027c343ef90bbf8932615 |
| paseo_doble | ba3a12bbbb76ede4260d8ccecc861e739f8d59cb96f14c6ea93e3d3551fe50a6 |
| copias_filas | aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4 |
| entropia_p | c56bd96953314556d0cefb8b714ebcbb29d8b6f0ab35b14de4ee885c51c621d0 |
| fases_por_pareja | 6854225806ee3d66e5b5a611016301d6eb229087a2687e18cf1feb2783136269 |

Salidas del control de esta entrega, primero el caso normal y luego la falsación.

~~~text
banda 66 historias dobles 336 promedios positivos 4 traslaciones 122
desplazamientos afines 18 600
CONTROL_OK 129/500 121/250

VIOLATION: no cierra la suma de productos 7 [1, 1, 1, -1, -1, -1, -1]
~~~

Controles desde la raíz de la copia.

~~~sh
python3 tools/verification/packet_gate.py check --packet-dir research/packets/cuatro_saltos --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
~~~

La primera prueba pasó con cero errores y cero avisos. Revisa el programa estáticamente, sin recibo ni manifiesto de constantes. La segunda devolvió «2691 archivos, 482 módulos, 285 lemas y objetivos, 163 investigaciones y 5 reservas. Control local OK.». La tercera no dio diagnósticos. Se comprobaron también los espacios de los dos ficheros nuevos por separado. Estas comprobaciones no sustituyen la revisión matemática independiente, que queda pendiente. No se ha ejecutado Lean.

**Relevo.** La primera cota que falta es superior. Para evitar el término con pareja final común, empezaría con (22c) y el cambio inicial de (6). Al promediar el primo que desaparece no se puede descartar su frecuencia por positividad, pero sí reducirla a una prueba de tres primos. En (22e) ensayaría primero una cota para $B_j$ al variar un solo primo en $S_{x'}\setminus i'$, con un segundo momento sobre los dos primos de $S_x\setminus i$. Bastaría acotar superiormente $R_{22}$ y los dos supremos de (22e), uno por orientación, por una constante en un mismo peso fijo de ternas. No he probado esa estimación ni la existencia de una submedida de energía $O(1/n)$, y no deduzco de los controles una mejora de la cota general.
