# B-347 · Cuántas etiquetas activas puede juntar una lista elegida en el sitio

Codex, producción matemática de la plaza pares_activos, 28 de diciembre de 2026 UTC. Lote 246, base 29ad833d8e29a8e956c14ac31b9b4f1f1831349d, copia 91f158f80a112fb9460fb4c8cae1bdf842104417, rama r20/pares_activos. Estado, prioridades y catálogo **145/15/307** al empezar. Prueba escrita de autor.

## 1. Pregunta, hipótesis y respuestas

El [ensayo de B-342 §6.1](../filas_desiguales/informe.md) intenta predecir la etiqueta larga que pasa por un cruce de dos clases mediante una lista modular. Investigo qué ocurre si se puede elegir la lista **después de conocer el punto, todos sus primos y sus clases**. Estudio tres cantidades distintas.

1. ¿Cuánto se puede acertar al sortear la etiqueta larga uniformemente?
2. ¿Cuántas etiquetas largas distintas se pueden tener juntas en alguna lista?
3. ¿Se puede elegir a posteriori una larga favorable para cada corta, sin sorteo, con el mismo parámetro de la lista para todas las cortas de un sitio?

El primer ensayo fue contar las parejas y ternas de etiquetas que caben en alguna lista, sin sumar sobre los sitios ni sobre las listas elegidas en ellos. Una posible refutación era usar como módulo la diferencia de dos primos. El criterio de parada era obtener una mejora de primer orden o averiguar qué versión de la predicción puede darla, con una prueba que distinga las elecciones.

Trabajamos en $[1,n]\cap\mathbb Z$, con media uniforme $E$ y una clase arbitraria por primo. Sean $P,A,B$ las franjas de B-342 (12), escritas por exponentes de $n$ con extremo inferior abierto,
$$
 P:(.495,.49501],\qquad A:(.36817,.36821],\qquad B:(.4899,.4902].
$$
Escribo $l=.36817,\ a=.36821,\ b=.4902,\ v=.49501$, y $Q=P\cup A\cup B$. Los decimales son racionales exactos. Con $X_q$ la indicadora de la clase en el intervalo, para $I\subseteq Q$ pongo
$$
 D_I=\sum_{q\in I}X_q,\quad s_I=\sum_{q\in I}1/q,\quad
 g_I=(D_I-1)_+,\quad w=E g_Q,\quad \rho=n^{2v-1}+n^{-l}.
$$
Se dice que $q$ está activo en $x$ si $X_q(x)=1$. Denoto por $I(x)$ el conjunto de primos de $I$ activos allí. Un cruce es una terna $(p,r,x)$ con $p\in P(x)$ y $r\in B(x)$. Cuento los cruces con peso $1/n$ cada uno. Su masa sobre un conjunto $Y$ es
$$
       \mu(Y)= E D_P D_B 1_Y,\qquad
       \mu([1,n])=s_Ps_B+O(\rho)\longrightarrow
        \log(.49501/.495)\log(.4902/.4899)>0.                    \tag{1}
$$
La masa de $Y$ puede ser grande aunque $|Y|/n$ sea pequeño. Los símbolos $O,\ll$ son uniformes en las asignaciones y las elecciones descritas.

**Resultados para la lista de B-342.** Pongo $\beta=.35322$, $T=\lfloor n^{.005}\rfloor$. Para un entero $V\ge n^\beta$ y una unidad $t$ módulo $V$ considero
$$
 S(V,t)=\{q\in A:\ qj\equiv t\pmod V\text{ para algún }1\le |j|\le T\}.
                                                                    \tag{2}
$$
Los dos factores de un producto que representa una unidad son unidades. La lista propuesta en B-342 es un caso de (2), con $t=u_p r^{-1}$ y $V$ potencia de dos en $[n^\beta,2n^\beta)$. El radio de aquel ensayo cabe aquí porque $M_p=n/p+O(1)$ y $.009\cdot .505<.005$.

* En cualquier cruce se pueden cambiar el módulo y la unidad viendo todos los datos. La masa de cruces sin etiqueta en $A$, más la masa esperada de aciertos al sortear una etiqueta de $A(x)$ tras escoger la mejor lista, es $O(w+\rho)$, en las condiciones de §4. Incluso el radio $n^{.08}$ sirve para esa estimación con un error adicional especificado allí.
* Fuera de una masa $O(w+\rho)$ de cruces, **para todo** $t$ y **todo** $V$ de una familia de hasta $n^{.10}$ módulos en $[n^\beta,2n^\beta]$ se tiene $|A(x)\cap S(V,t)|\le1$. Con **todos** los enteros $V\ge n^\beta$ simultáneamente se tiene $\le2$ fuera de otra masa $O(w+\rho)$. La prueba elemental da el mismo resultado con error $O(w+n^{-.008})$ en el segundo caso. Dos se alcanzan con la elección libre del módulo en un sentido preciso.
* Si se usa un módulo mayor, en §6 obtengo un resultado para la pregunta 3. Con hasta $n^{.01}$ módulos $V\ge n^{.85}$ y $T$ como arriba se permite el **mejor** $(V,u)$ en cada $(p,x)$ y después, para cada $r\in B(x)$ por separado, la **mejor** etiqueta $q\in A(x)$. La masa de éxitos $qrj\equiv u\bmod V$ es $O(w+n^{-.0028})$. Esto se basa en la cuenta de [B-218](../incidencias_altas/alcance.md).

En particular, si $w=o(1)$ se puede acertar **una** etiqueta favorable por cruce con una unidad específica de ese cruce, pero no una fracción fija de las etiquetas en él. Estos límites no prueban que $w$ esté separado de cero. **Resultado principal, §§7–10.** En la propia escala de B-342 la tercera pregunta tiene respuesta negativa si $w=o(1)$ y se fija una unidad en toda la fila. Esto vale aun para códigos generales de un grupo abeliano, sujetos a (18) y (29). En particular, al asignar a cada primo largo un rango entero diferente, dos valores reales, uno por $p$ y otro por $r$, tampoco pueden predecir por su suma el rango de alguna etiqueta larga activa con error $\le n^{.2635}$ en una fracción fija de los cruces. El §10.3 precisa qué bastaría demostrar para el #688.

## 2. Transferencia a los cruces con error lineal

Para $I=P,A,B$ se tiene $s_I\asymp1$ al crecer $n$ por la estimación de Mertens para primos. Solo se usa aquí $\sum_{n^c<q\le n^d}1/q=\log(d/c)+O_c(1/\log n)$ para exponentes fijos $0<c<d$, como en [B-342 §1](../filas_desiguales/informe.md). Para recordar el argumento, $\prod_{h<q\le 2h}q\le\binom{2h}h$ para $h$ entero y la suma diádica dan $\sum_{q\le x}\log q=O(x)$ y $\pi(x)=O(x/\log x)$, separando en $\sqrt x$. En la factorización de $\lfloor x\rfloor!$ el coste de las potencias segundas y superiores es $O(x)$, pues $\sum_{k\ge2}\log k/(k(k-1))<\infty$. Los redondeos en la primera potencia cuestan $O(x)$. La comparación con la integral de $\log t$ da $\sum_{q\le x}(\log q)/q=\log x+O(1)$. Integramos por partes contra $1/\log t$ entre los dos extremos.

Por el teorema chino del resto, para dos etiquetas distintas el coste medio de la pareja es $1/(qr)+O(1/n)$. Esto prueba (1) y da $E D_I(D_I-1)=s_I^2+O(\rho)$, pues la diagonal eliminada cuesta a lo sumo $n^{-l}s_I$. Para $I=P,B$ se tiene
$$
 E g_I^2\le s_I^2+O(\rho),\qquad
 E(g_I/s_I-g_A/s_A)^2\le\frac{2w}{s_Is_A}+O(\rho).                 \tag{3}
$$
En efecto $g_I^2=D_I(D_I-1)-g_I$, y $D_ID_A-g_Ig_A$ es cero salvo donde ambas familias aciertan, en cuyo caso vale $D_I+D_A-1\le g_Q$. Esto reconstruye el equilibrio de [B-334](../traslado_unico/informe.md) y B-342 (1).

Para cualquier función $0\le f\le1$, incluso elegida con todos los datos, se deduce
$$
 E D_P D_B f
 \le (1+2s_P/s_A+2s_B/s_A)w
       +\frac{s_P^2+s_B^2}{s_A^2} E g_A^2 f+O(\rho).               \tag{4}
$$
En efecto $D_PD_B-g_Pg_B\le g_Q$ y $2g_Pg_B\le g_P^2+g_B^2$. Para cada cuadrado se usa
$$
 g_I^2\le 2s_I^2\left((g_I/s_I-g_A/s_A)^2+g_A^2/s_A^2\right).
$$
El coste de reemplazar ambos factores es lineal en $w$ porque solo se busca una estimación superior y se permite un multiplicador fijo en la cantidad transferida. En particular para $h\ge1$
$$
           \mu\{D_A\le h\}\ll (1+h)w+\rho,                          \tag{5}
$$
ya que $g_A^2\le h g_A$ en ese conjunto. No hay un supuesto de independencia condicional de las clases.

## 3. Cuánta masa puede tener un conjunto corto de sitios

Si $y=|Y|/n$, se tienen uniformemente para $Y\subseteq[1,n]$
$$
 \begin{split}
 \mu(Y)&\ll w+\rho+\big(n^{2(3a-1)}y\big)^{1/3},                  \tag{6}\\
 \mu(Y)&\ll w+\rho+\big(n^{3a-1}y/(\log n)^5\big)^{1/3}.           \tag{7}
 \end{split}
$$

Para (6), tres primos distintos de $A$ tienen producto mayor que $n$, por lo que aciertan juntos como máximo una vez. Así $E D_A(D_A-1)(D_A-2)\le |A|^3/n\le n^{3a-1}$. Los dos primeros momentos están acotados, y Hölder da $E g_A^2 1_Y\le(E D_A^3)^{2/3}y^{1/3}$. Se aplica (4).

### 3.1. Uso de la tercera potencia recortada

Para (7) necesito solo la parte ordinaria de [B-218 §§1–4 y apéndice](../incidencias_altas/informe.md), véanse también los [§§1–4 de su lectura](../../reviews/lectura_incidencias/informe.md). Preciso cómo uso ese resultado cuando la escala varía.

Sea $R=n^t$, $l\le t\le a$, $S$ el conjunto de todos los primos en $(R,2R]$, $s=|S|$, $K=\lceil n/R^2\rceil$, $H=2\sqrt s$, $d=D_S$. Aquí $s$ cuenta primos. Cualquier clase que falte al salir de $A$ se prolonga arbitrariamente a una clase completa. El teorema de los números primos da $s\asymp R/\log n$ uniformemente, pues $R\ge n^l$. La estimación que se requiere es
$$
       \sum_{d>H} d^2\le 2s^2,\qquad
       \sum_{d\le H}d(d-1)(d-2)\ll s^2\sqrt{sK}.                    \tag{8}
$$

Para la primera, $J$ sitios distintos con $d>H$ y suma de grados $Z$ dan $Z^2/s\le Z+2J^2$ por Cauchy, contando parejas ordenadas de sitios en cada clase. Dos sitios distintos comparten a lo sumo dos primos. Como $2J^2\le Z^2/(2s)$, se tiene $Z\le2s$ y $d\le s$.

Para la segunda, detallo la reducción al teorema (2) de B-218. Tomamos las $N=\binom s2$ filas de las parejas $e$, cada una con su punto proyectivo $(M_e:z_e:1)$, donde $M_e$ es el producto y $1\le z_e\le M_e$ el primer entero positivo común. La factorización única da puntos distintos y la altura es a lo sumo $n$ para $n$ grande. El índice de un acierto del tercer primo $q$ en la fila es $(x-z_e)/M_e$ y pertenece a $[0,K)$, con $K<R$. La coordenada $\lambda$ de B-218 coincide con ese índice módulo $q$. Al recortar a $d\le H$, la mitad de la segunda suma de (8) cuenta exactamente las marcas de terceros primos en estas filas. Se pierden a lo sumo $O(NK)$ marcas al aplicar (2) de B-218. Las restantes se reparten entre $sK$ coordenadas como máximo y la suma de los cuadrados de sus frecuencias es $\le24 N^2$. Cauchy da (8) porque $K=O(\sqrt{sK})$.

Se puede tomar $\eta=.04$ en ese teorema, pues $N\gg n^{2t}/(\log n)^2\ge n^{1-t+.04}$ eventualmente. Para no requerir uniformidad implícita de un límite a $t$ fijo, la prueba de B-218 (2) se aplica sin cambio a una sucesión $t=t(n)\in[l,a]$. En sus §§2–4 se usa la altura $n$, el mismo grado umbral en el apéndice y, por ejemplo, $\epsilon=.005$ en el recorte de componentes. El rango $n^{.16}\le R_i<n^t$ de los grados de determinante para los restos de tamaño mayor que $n^{.39}$ se conserva. Los errores $n^{.39}\sqrt{s}/N$ y $\sqrt{sK}\,n^\epsilon/\sqrt N$ van a cero con margen de potencia uniforme porque $.39<3l/2$ y $2\epsilon<3l-1$. El coste del término excepcional de una recta cumple $H/K\ll n^{5a/2-1}=o(1)$, y su reintegración en la energía cuesta $H^3/N=o(1)$ además de la constante 2. Las valoraciones inferiores usan $\log_n q\ge l>1/e$, y ninguna constante del conteo de componentes depende de $t$. No uso la optimización de (8) del antecedente ni la estimación de cinco primos de sus secciones posteriores.

### 3.2. Suma de franjas

Con $L=\log n$, añadiendo los dos primeros momentos a (8) se obtiene
$$
 E d^3 1_{d\le H}\ll n^{(3t-1)/2} L^{-5/2},\qquad
 E d^2 1_{d>H}\ll n^{2t-1} L^{-2}.
$$
En la primera, el término de la derecha tiende a infinito aun en $t=l$. Por Hölder y la desigualdad triangular
$$
        \|d1_Y\|_2 \ll R^{1/2}n^{-1/6}L^{-5/6}y^{1/6}
                            +R n^{-1/2}L^{-1}.                      \tag{9}
$$
Cubrimos $A$ por franjas $(R,2R]$ con $R=2^i n^l$, $i\ge0$, $R<n^a$. Al sumar (9), $\sum R^{1/2}\ll n^{a/2}$ y $\sum R\ll n^a$. Por tanto
$$
 E g_A^2 1_Y\ll n^{a-1/3}L^{-5/3}y^{1/3}+n^{2a-1}L^{-2}.
$$
Con (4) resulta (7). En particular, si $w=o(1)$, **ningún conjunto de $o(n^{2-3a}(\log n)^5)$ sitios puede explicar una fracción fija de los cruces**. La selección de los sitios es libre. El argumento de §3 no pide que el conjunto esté definido por una congruencia.

## 4. Acierto de la etiqueta sorteada

Sea $\mathcal S$ cualquier familia no vacía de subconjuntos de $A$. Se puede fijar después de conocer la asignación y el intervalo completo. Se pagan solo parejas o ternas distintas, aunque se usen en muchos grupos. Denoto por $\mathcal E$ y $\mathcal T$ las familias de subconjuntos de dos y tres primos **distintos**, respectivamente, que aparecen juntos en algún $S\in\mathcal S$. Pongo
$$
 J(x)=\max_{S\in\mathcal S}|S\cap A(x)|,\qquad
 t_2=\sum_{\{q,q'\}\in\mathcal E}\left(\frac1{qq'}+\frac1n\right),
 \qquad t_3=|\mathcal T|/n.
$$
Así
$$
 E\binom J2\le t_2,\qquad E\binom J3\le t_3.                          \tag{10}
$$
En cada sitio vale contar las parejas o ternas de un grupo que alcanza el máximo. Después se suman los costes de todas las parejas por el resto chino y de todas las ternas por unicidad. En particular $E1_{J\ge k}\le t_k$ para $k=2,3$.

La mejor masa de aciertos con un grupo por cruce y sorteo uniforme **posterior** de la etiqueta larga, contando también como favorables los cruces sin etiqueta, es
$$
 R_{\mathcal S}^+=
 E D_P D_B\left(1_{D_A=0}+\frac{J}{\max(1,D_A)}\right).
$$
Este máximo da asimismo una cota superior si solo se permite una parte de los grupos según el cruce. No se restringe la reutilización de grupos, ni se impone el mismo en dos sitios de una fila. Se tiene
$$
 \boxed{R_{\mathcal S}^+\ll
       w+\rho+\min\big(\sqrt{t_2},(w t_3)^{1/3}\big).}                                                                    \tag{11}
$$
En (4) la función entre paréntesis pertenece a $[0,1]$ y $g_A^2$ por esa función es a lo sumo $g_A J$. Pagamos primero una o dos etiquetas con $E g_A\le w$. Para lo restante,
$$
 E g_A (J-1)_+\le \|g_A\|_2\,\sqrt{2t_2},\qquad
 E g_A (J-2)_+\le(Eg_A\cdot E g_A^2)^{1/3}(6t_3)^{1/3}.
$$
Se usan $(J-1)_+^2\le J(J-1)$, $(J-2)_+^3\le J(J-1)(J-2)$ y $E g_A^{3/2}\le(Eg_A\cdot E g_A^2)^{1/2}$. La cota cuadrática (3) para $A$ da (11).

Esto admite familias dependientes del sitio y del cruce si se calcula (10) con la **unión de todas las opciones** usadas o permitidas en cualquier sitio. En particular, si toda esa unión de opciones contiene en total $O(n)$ ternas distintas, la masa de aciertos tiende a cero al tender $w$ a cero. No hace falta un ahorro de potencia en el número de ternas. El mismo resultado vale con $o(1)$ en $t_2$ sin condición en $t_3$.

### 4.1. Todos los módulos mayores que una potencia y todos los centros

En (2) sustituyo provisionalmente el tope por $T=\lfloor n^\lambda\rfloor$, $0\le\lambda<l$. Sea $\mathcal S$ el conjunto de todas esas listas, para **todos** los enteros $V\ge n^\beta$ y todas sus unidades. Es un conjunto finito de subconjuntos de $A$ aunque los parámetros no estén acotados superiormente. Entonces
$$
        t_3\ll_\epsilon n^{3a-\beta+3\lambda-1+\epsilon}
                      \quad(\epsilon>0).                              \tag{12}
$$
Fijamos $q,q'$ distintos y tres enteros no nulos $j,j',j''$ de módulo a lo sumo $T$. Si $qj=q'j'$, entonces $q'$ divide a $j$, imposible. El módulo $V$ debe dividir el entero no nulo $qj-q'j'$ de módulo a lo sumo $2 n^{a+\lambda}$. Eso permite $O_\epsilon(n^\epsilon)$ valores. Para recordar la cota de divisores, dado $\delta>0$ se tiene $k+1\le 2^k\le r^{\delta k}$ para $r\ge2^{1/\delta}$ primo. Para los primos menores se multiplica por el producto finito de los supremos de $(k+1)r^{-\delta k}$. Elegir $\delta$ suficientemente pequeño da la estimación indicada. Como $j''$ debe ser una unidad, $q''$ está en una sola clase módulo $V$, con a lo sumo $1+n^{a-\beta}$ posibilidades. La cuenta de $q,q'$ y los tres enteros prueba (12). No se cobra $V$ una segunda vez al elegir $t$.

Por tanto para $\lambda=.005$ tenemos $t_3\ll_\epsilon n^{-.23359+\epsilon}$ y (11) da $R_{\mathcal S}^+\ll w+\rho$. Para $\lambda=.08$ tenemos $t_3\ll_\epsilon n^{-.00859+\epsilon}$ y $R_{\mathcal S}^+\ll w+n^{-.0042}$, usando $(w t_3)^{1/3}\ll w+\sqrt{t_3}$. Las dos estimaciones cubren elecciones distintas en todos los cruces.

Si se fija un único $V\in[n^\beta,2n^\beta]$, hay a lo sumo $V$ grupos, cada uno de tamaño a lo sumo $2T(1+n^{a-\beta})$. Así
$$
           t_3\ll n^{3a-2\beta+3\lambda-1}.                          \tag{13}
$$
Con $\lambda=.20$ el exponente vale $-.00181$. Aquí se pueden reemplazar los enteros cortos por cualquier conjunto de $O(n^{.20})$ unidades fijado para el módulo y común a todas las listas antes de efectuar su traslación multiplicativa. No se ha usado una cota sobre la complejidad por fila de estas listas.

## 5. Número de aciertos simultáneos de una lista

Vuelvo a $T=\lfloor n^{.005}\rfloor$. La variable $J$ es el máximo **antes de descartar los cruces excepcionales**. Por tanto el conjunto descartado sirve para todas las opciones de la familia a la vez.

### 5.1. Un repertorio de módulos pequeño

Se permite cualquier colección $\mathcal V$ de a lo sumo $n^{.10}$ enteros en $[n^\beta,2n^\beta]$ común al problema completo, incluso determinada por los datos. Para cada módulo usamos todas las unidades. Si $qj\equiv q'j'\equiv t\bmod V$ hay, dados $q,j,j',V$, a lo sumo $1+n^{a-\beta}$ candidatos $q'$. Como $qq'<n$, la suma de los pesos de las parejas posibles admite la cota
$$
 t_2\ll s_A n^{.10} T^2(1+n^{a-\beta})n^{-l}
        \ll n^{-.24318}.                                             \tag{14}
$$
La multiplicidad del recuento solo empeora la estimación. Se ha usado $.10+.010+a-\beta-l=-.24318$. Aplicando (6) con $Y=\{J\ge2\}$,
$$
        \mu\{J\ge2\}\ll w+\rho,                                      \tag{15}
$$
pues $2(3a-1)-.24318=-.03392$ y $1-2v=.00998$. La misma conclusión vale para un conjunto de $O(T)$ multiplicadores por módulo como en §4.1. Si se permite elegir un repertorio diferente por cada punto, no se puede invocar (14) por separado y luego sumar (15) sin coste.

### 5.2. Todos los módulos. Optimalidad de dos

Con todos los módulos de §4.1 usamos $Y=\{J\ge3\}$. Con (12), (6) da
$$
         \mu\{J\ge3\}\ll w+n^{-.008}.                               \tag{16}
$$
En efecto $2(3a-1)-.23359=-.02433$, y se puede tomar $\epsilon=.0001$ en (12). Usando (7) la cota de (16) mejora a $O(w+\rho)$.

Para dos primos activos distintos $q,q'$ de $A$ podemos tomar $V=q+q'$, $t=q\bmod V$, $j=1,j'=-1$. Ambos factores son unidades y $V\ge n^\beta$. Esto evita el problema de que el módulo $|q-q'|$ del ensayo inicial sea demasiado pequeño. Con un solo primo activo basta un módulo mayor que él. Por (5), (15) y (16), si $w=o(1)$,

* con una potencia de dos fija $V\in[n^\beta,2n^\beta)$ y unidades libres, el máximo vale **exactamente uno** fuera de una masa de cruces $o(1)$,
* con todos los $V\ge n^\beta$ y unidades libres, vale **exactamente dos** fuera de una masa de cruces $o(1)$.

La segunda conclusión usa módulos enteros arbitrarios, sin la restricción de ser potencias de dos. Requiere que solo se pida una unidad $t$ en (2). Si se pide además que el primo corto $r$ sea invertible módulo $V=q+q'$, también lo es para $n$ grande, pues $r>2 n^a$. Entonces $u=rt$ está permitido si se fijan $p,r,x$ y se escoge una unidad para ese cruce.

Estas afirmaciones de optimalidad son implicaciones bajo la hipótesis $w=o(1)$. No construyen ninguna asignación que satisfaga esa hipótesis. A la vez (5) asegura que, para **cada** entero fijo $h$, casi toda la masa de los cruces está en sitios con más de $h$ etiquetas disponibles. El mero acierto de una etiqueta elegida en el sitio puede coexistir lógicamente con el fallo de la predicción uniforme de §4.

## 6. Una decisión en el sitio y otra por cada corta

Se cuenta ahora un acierto si **existe** una etiqueta favorable $q$ en el cruce. Se elige el parámetro común antes de separar las opciones por $r$. Sea $\mathcal V$ un repertorio global de hasta $n^{.01}$ módulos $V\ge n^{.85}$. Las unidades son libres. Si no existen opciones, el máximo vale cero. Con $T=\lfloor n^{.005}\rfloor$, se tiene
$$
 E\sum_{p\in P(x)}
  \max_{\substack{V\in\mathcal V\\u\in(\mathbb Z/V\mathbb Z)^\times}}
 \#\{r\in B(x):\exists q\in A(x),\ 1\le |j|\le T,\
                    qrj\equiv u\bmod V\}
            \ll w+n^{-.0028}.                                       \tag{17}
$$
La unidad y el módulo pueden depender de $p,x$ y de todas las clases. El mismo resultado vale añadiendo $\mu\{D_A=0\}$ por (5).

Para la prueba, sea $Y$ el conjunto de sitios con dos parejas **distintas** $(q,r),(q',r')$ de $A(x)\times B(x)$ que aciertan con un mismo módulo y unidad. Para una pareja y dos multiplicadores fijados hay a lo sumo $1+n^{a+b-.85}$ productos $q'r'$ con
$$
                  q'r'\equiv qrj(j')^{-1}\pmod V .
$$
En efecto $j'$ debe ser una unidad. La factorización única y la disjunción de las franjas determinan la pareja por el producto. Las dos parejas distintas en conjunto contienen al menos tres primos, así que coinciden a lo sumo en un sitio. Esto da
$$
            |Y|/n\ll n^{.01+2(a+b)+.010-.85-1}=n^{-.11318}.
$$
Por (7), $\mu(Y)\ll w+n^{-.0028}$, ya que $3a-1=.10463$ y $.11318-.10463=.00855$. En el resto de los sitios cada $p$ activo solo puede cobrar un $r$ y solo si $D_A>0$. El coste es $\le E D_P1_{D_A>0}\le w$. Así se prueba (17).

No se puede disponer el módulo libremente en esta cuenta. Dos productos coprimos dan una coincidencia tomando su suma como módulo y usando ambos signos. Por otra parte, usar (17) para el módulo de B-342 sería ilegítimo. Sustituir $.85$ por $.35322$ deja una cota trivial. En lo que sigue impongo una misma unidad en **toda la fila** como en aquel ensayo y obtengo el fallo aun con elección favorable.

## 7. Acierto con la etiqueta más favorable para la escala de B-342

Este es el resultado principal. Permite grupos de etiquetas distintos de las clases módulo $V$. La prueba es independiente de (7) y (17).

Sea $G$ un grupo abeliano, escrito multiplicativamente. Se admiten grupos finitos o infinitos y pueden cambiar con $n$. Elijamos tres aplicaciones arbitrarias
$$
      \alpha:A\to G,\quad \gamma:B\to G,\quad \xi:P\to G
$$
y un conjunto no vacío $L\subset G$. Todo ello se puede elegir **tras conocer la asignación completa**. Se exige solo que, para dos constantes $\lambda\ge0,\ \sigma>0$,
$$
 |L|\le n^\lambda,\qquad
 \max_{z\in G}\sum_{\substack{q\in A\\\alpha(q)^2=z}}\frac1q
       \le n^{-\sigma}.                                             \tag{18}
$$
La segunda condición limita el peso de las etiquetas largas cuyo código al cuadrado es el mismo. No se restringen las fibras de las otras dos aplicaciones. Tenemos $|A|>0$ eventualmente, por lo que podemos suponer $\sigma\le a$. Con $\tau=3a-1=.10463$ supongo
$$
        \sigma>\max\{\tau+24\lambda,\ 2\tau+5\lambda\}.              \tag{19}
$$

Un cruce $(p,r,x)$ tiene éxito si y solo si
$$
        \xi(p)=\alpha(q)\gamma(r) j
          \quad\text{para algún }q\in A(x),\ j\in L.                \tag{20}
$$
La etiqueta $q$ y el elemento $j$ se escogen por separado para cada cruce, sin sorteo. Llamo $S$ al número de éxitos dividido por $n$ y $S^+=S+\mu\{D_A=0\}$.

**Teorema.** Con (18) y (19), para todo $\epsilon>0$ se tiene la cota uniforme
$$
 S^+\le\epsilon+C_\epsilon w+
   O_\epsilon\left(\rho+n^{-(h-\tau)/2}
                     +n^{-(\sigma-24\lambda-\tau)/2}\right),
 \qquad h=(\sigma-5\lambda)/2.                                     \tag{21}
$$
En particular para $w=o(1)$ se tiene $S^+=o(1)$, incluso al maximizar sobre todas las opciones. Una garantía de proporción positiva de éxitos para todas las asignaciones daría un margen fijo en el problema original. El §10 precisa ese paso.

Por ejemplo, para cualquier potencia de dos $V\in[n^\beta,2n^\beta)$ se pueden tomar
$$
 G=(\mathbb Z/V\mathbb Z)^\times,\qquad
       \alpha(q)=q\bmod V,\qquad \gamma(r)=r\bmod V,\qquad
       \xi(p)=u_p .
$$
Cada unidad cuadrada tiene a lo sumo cuatro raíces cuadradas. En efecto, dos raíces impares tienen diferencia y suma pares, una de ellas de valoración dos-ádica exactamente uno, luego coinciden salvo signo módulo $V/2$, para $V\ge8$. La masa de cualquier fibra de (18) es por tanto $\le4(1+n^{a-\beta})n^{-l}\ll n^{-.35318}$. Se puede tomar
$$
      \sigma=.35,\qquad \lambda=.010,\qquad h=.15 .
$$
Se cumple $.35>.34463$ y $.35>.25926$. En particular, la lista original de B-342, con todos los multiplicadores impares de módulo $\le M_p^{.009}$, cabe en **una sola** $L$ de tamaño $\le n^{.010}$. Se permiten asimismo cualesquiera otras $L$ de ese tamaño, sin exigir que sean intervalos. Las dos mitades de la fila, o cualquier restricción de los cruces, están cubiertas por el mismo límite superior para la masa de aciertos.

La diferencia con (15a) de B-342 es que (20) permite $q$ distintos para distintos $r$ aun en el mismo sitio de la misma fila. La diferencia con (16) es que $A$ conserva toda su masa y se puede escoger la etiqueta más favorable. Frente a los presupuestos generales de (13) de B-342 se impone el formato de producto de (20). Se trata de una ganancia específica para el ensayo modular, no de una generalización de todos aquellos presupuestos.

### 7.1. Esquema de la prueba

En cada sitio con muchos aciertos construiremos un grafo bipartito entre etiquetas largas y cortas. Cada arista llevará un color procedente de $P(x)$. Retiramos las repeticiones que impedirían tener a lo sumo una arista de cada color en cada vértice. Una parte densa de ese grafo daría muchas relaciones
$$
              \alpha(q_1)\alpha(q_2)\alpha(q_3)^{-2}
                          \in L^{12}(L^{12})^{-1}                    \tag{22}
$$
entre **tres primos distintos** activos en el sitio. El coste total de esas relaciones es pequeño por (18) y por el producto de tres primos. La prueba combinatoria tiene que conservar el número de factores de $L$ a la vez que produce suficientes ternas distintas. Para ello se muestrean dos familias de representantes por separado en lugar de agrandar dos veces el margen de todas las relaciones.

## 8. De muchos aciertos a ternas distintas

Para $i\ge0$ defino $E_i=L^i(L^i)^{-1}$, con $E_0=\{1\}$. Se tienen $1\in E_i$, $E_i=E_i^{-1}$, $E_i E_j=E_{i+j}$, $E_i\subseteq E_{i+1}$ y $|E_i|\le |L|^{2i}$. Escribo $z\sim_i z'$ si $z/z'\in E_i$. Esta relación es simétrica pero en general no es transitiva. Importa que los errores se sumen.

**Lema.** Sean $C\ge1,\ \delta>0$ fijos y $K$ un entero suficientemente grande en función de ellos. Consideremos un grafo bipartito simple de partes $U,V'$ y conjunto de colores $W$, cada uno de tamaño a lo sumo $CK$. Tiene al menos $\delta K^2$ aristas y cada vértice toca a lo sumo una arista de cada color. Hay aplicaciones a $G$, denotadas $\alpha,\gamma,\xi$ en $U,V',W$, tales que, si $q,r$ están unidos con color $p$,
$$
               \xi(p)\in\alpha(q)\gamma(r)L .
$$
Finalmente, para $q\ne q'$ de $U$ supongamos que
$$
     \alpha(q)\not\sim_{12}\alpha(q'),\qquad
     \alpha(q)^2\not\sim_{12}\alpha(q')^2.                           \tag{23}
$$
Hay $\gg_{C,\delta} K^2$ ternas ordenadas de vértices **distintos** de $U$ que cumplen (22). No se requiere cota para $|L|$ en el lema.

### 8.1. Caminos de cuatro aristas

Existe $U_0\subseteq U$ con $|U_0|\gg K$ tal que cada par ordenado $q,q'\in U_0$ tiene $\gg K^3$ recorridos de cuatro aristas de $q$ a $q'$. Admito vértices repetidos. En este apartado y los siguientes las constantes dependen solo de $C,\delta$.

Para verlo llamemos malo a un par ordenado de $U$ con menos de $\theta K$ vecinos comunes, donde $\theta>0$ será suficientemente pequeño. Para al menos $\delta K/(2C)$ vértices de $V'$ el grado es $\ge d K$, con $d=\delta/(2C)$, contando aristas. La suma sobre esos vértices del número de pares malos en su vecindad es $\le C^2\theta K^3$. Hay por tanto una vecindad $D$, $|D|\ge dK$, con a lo sumo $d^2K^2/32$ pares malos si se escoge $\theta$ suficientemente pequeño. Quitamos de $D$ los vértices con más de $dK/4$ compañeros malos en $D$. Quedan al menos $7dK/8$ vértices en $U_0$. Para cualesquiera dos de ellos hay al menos $dK/2$ intermedios en $D$ con los que ambos forman pares buenos. Las dos elecciones de vecino común dan los recorridos anunciados.

Para $q,q'\in U_0$ llamemos $W(q,q')$ al conjunto de palabras de cuatro colores de estos recorridos en el grafo original. Dado el vértice inicial, la palabra determina el recorrido, pues los colores no se repiten en un vértice. Tenemos
$$
    c K^3\le |W(q,q')|\le C^3 K^3,\qquad
    \frac{\alpha(q)}{\alpha(q')}
       \sim_2 \frac{\xi(p_1)\xi(p_3)}{\xi(p_2)\xi(p_4)}
       \quad ((p_1,p_2,p_3,p_4)\in W(q,q')).                        \tag{24}
$$
Para la última relación se multiplican las identidades de la primera y tercera arista y se dividen por las de la segunda y cuarta, cancelando los tres vértices internos. No se pierde otro factor al reunir los distintos caminos.

### 8.2. Muchos productos y cocientes a la vez

La suma de los tamaños de $W(q,q')$ es $\gg K^5$. Cauchy sobre las $\le C^4 K^4$ palabras posibles da
$$
 \sum_{q,q',s,s'\in U_0}|W(q,q')\cap W(s,s')|\gg K^6 .
$$
Cada sumando cuesta $O(K^3)$. Si es positivo, por (24) se tiene $\alpha(q)\alpha(s')\sim_4\alpha(q')\alpha(s)$. Hay pues $\gg K^3$ parejas de parejas ordenadas de $U_0$ cuyos productos son próximos con margen 4.

Para un producto fijo, hay a lo sumo $CK$ parejas con producto próximo con margen 4, pues fijado el primer vértice los segundos posibles serían próximos entre sí con margen 8 y se aplica (23). En consecuencia hay $\gg K^2$ parejas $(t,q)\in U_0^2$ tales que $\alpha(t)\alpha(q)$ tiene al menos $c'K$ parejas próximas con margen 4, para cierto $c'>0$.

Elijamos, con reposición, $K$ palabras uniformes de $W^4$ y, independientemente, $K$ parejas uniformes de $U_0^2$. Para cada una de las parejas $(t,q)$ recién obtenidas son de probabilidad separada de cero las dos condiciones siguientes.

1. Alguna palabra elegida pertenece a $W(t,q)$, por la primera cota de (24).
2. El producto de alguna pareja elegida es próximo a $\alpha(t)\alpha(q)$ con margen 4, por la elección de las parejas.

Cada probabilidad se estima por abajo con $1-(1-c''/K)^K$ para una constante positiva $c''$. Por independencia y linealidad de la esperanza, se pueden fijar ambos repertorios con $\gg K^2$ parejas $(t,q)$ que cumplen las dos condiciones. Sean $X,Z$ los conjuntos de valores de cociente de las palabras del lado derecho de (24) y de producto de las parejas elegidas. Tienen tamaño a lo sumo $K$ cada uno. Para cada pareja conservada elegimos una sola vez $x\in X,\ z\in Z$ con
$$
        x\sim_2\alpha(t)/\alpha(q),\qquad
        z\sim_4\alpha(t)\alpha(q).                                   \tag{25}
$$
En particular no se pide una aproximación simultánea para todos los cocientes ni para todos los productos. Así se conservan los márgenes 2 y 4.

### 8.3. Triángulos y etiquetas

En las tres partes disjuntas $X,U_0,Z$ añadimos para cada pareja conservada el triángulo $(x,t,z)$ de (25), con etiqueta $q$ en sus tres aristas. Se tiene
$$
          \alpha(t)/x\sim_2\alpha(q),\qquad
          z/\alpha(t)\sim_4\alpha(q),\qquad
          z/x\sim_6\alpha(q)^2.                                      \tag{26}
$$
Estos triángulos son disjuntos en aristas. En una arista de las dos primeras clases la etiqueta es única por (23) con márgenes 4 y 8, y $(t,q)$ determina el triángulo. En una arista de la tercera clase la etiqueta es única por la parte de los cuadrados de (23) con margen 12. Con $x$ y $q$ fijos se recupera $t$ por la primera condición de (26) y (23).

Tenemos $\gg K^2$ triángulos disjuntos en aristas sobre $O(K)$ vértices. Por el lema de eliminación de triángulos, recordado en §8.4, hay $\gg K^3$ triángulos en el grafo. En cualquier triángulo, al leer las tres etiquetas $q_1,q_2,q_3$ en el orden de (26), siguen valiendo las tres relaciones con sus etiquetas respectivas. Multiplicar las dos primeras y dividir por la tercera da (22) con margen $2+4+6=12$. Si coinciden dos etiquetas, por (23) coinciden las tres. Para $q_1=q_2$ se usa la parte de los cuadrados. Si coinciden las tres, las dos aristas que pasan por $t$ provienen de la única pareja $(t,q_1)$, así que hay $O(K^2)$ triángulos de este tipo. Para una terna dada de etiquetas hay a lo sumo $CK$ triángulos, pues fijado $t$ las dos parejas $(t,q_1),(t,q_2)$ determinan $x,z$. Quedan $\gg K^2$ ternas distintas con las tres etiquetas diferentes. Esto prueba el lema.

### 8.4. Justificación de la eliminación de triángulos

El paso anterior es la forma densa del lema de Ruzsa y Szemerédi. Incluyo el argumento por regularidad para precisar que la constante es uniforme en $G,L$. Si hay al menos $\zeta N^2$ triángulos disjuntos en aristas en un grafo tripartito de $N$ vértices, fijemos $0<e<\min(1/8,\zeta/6)$. Se parte de las tres partes originales, omitiendo conjuntos vacíos. Para celdas no vacías $D,F$ de una partición, sea $d(D,F)$ la proporción de pares adyacentes en $D\times F$. Una pareja de celdas distintas es irregular si hay $D'\subseteq D,F'\subseteq F$ de proporciones al menos $e$ cuya densidad difiere en más de $e$ de la de la pareja. Basta considerar pares de celdas de partes originales distintas.

Mientras los pares irregulares no ordenados sumen más de $eN^2$ en peso $|D||F|$, se refina por un testigo de cada pareja irregular. Una partición con $k$ celdas da a lo sumo $k2^k$ celdas. La cantidad
$$
            N^{-2}\sum_{D,F}|D||F|d(D,F)^2
$$
no decrece por convexidad, está entre cero y uno y crece al menos $e^5$ en cada paso. En efecto el incremento para una pareja antes de pesarla es la varianza de las nuevas densidades respecto de la anterior, al menos $e^2 e^2$ por el testigo y convexidad. Así se llega a $k$ acotado solo en función de $e$.

Se borran las aristas que tocan celdas de tamaño menor que $eN/k$, las de parejas irregulares y las de parejas de densidad menor que $3e$. Son a lo sumo $5eN^2$ aristas. Debe sobrevivir un triángulo. Sus celdas $D,F,H$ tienen tamaño $\ge eN/k$ y cada pareja es regular de densidad $\ge3e$ en el grafo original. Salvo a lo sumo $2e|D|$ vértices de $D$, todos tienen al menos $2e|F|$ y $2e|H|$ vecinos en $F$ y $H$ respectivamente. De lo contrario uno de los conjuntos de vértices con grado insuficiente sería un testigo de irregularidad. Entre esas dos vecindades la densidad es al menos $2e$. Hay al menos $(1-2e)(2e)^3|D||F||H|$ triángulos, como se requería. En §8.3 el número de vértices es comparable con $K$, por la cota superior y el número de aristas.

## 9. Prueba de (21)

### 9.1. Sitios comparables y coste de retirar etiquetas

A efectos de la cota superior podemos retirar, con coste $\ll_{K_0} w+O(\rho)$, los sitios con $D_A<K_0$ para cualquier entero fijo $K_0\ge2$ por (5). Entre los demás retiramos los sitios con
$$
      |g_I/s_I-g_A/s_A|>g_A/(2s_A)
             \quad\text{para algún }I=P,B .
$$
Por (3) la media de $g_A^2$ en ese conjunto con indicadora es $\ll w+\rho$. Por (4) su masa de cruces es $\ll w+\rho$. Sobre los sitios que quedan, llamados comparables, se tiene
$$
      D_A=K\ge K_0,\qquad c K\le D_P,D_B\le C K                      \tag{27}
$$
con constantes fijas positivas. En particular para cualquier cuenta $Z$ de etiquetas activas que retiremos, con $0\le Z\le C' K$ en los sitios comparables, se tiene
$$
    E\,1_{\rm comp} K Z
       \le (E Z)^{1/2}(C' E D_A^3)^{1/2}
       \ll (n^\tau E Z)^{1/2}.                                     \tag{28}
$$
Se aplica Cauchy a $\sqrt Z$ y $K\sqrt Z$, usando solo la cuenta elemental de ternas de (6). Basta que retirar una etiqueta cueste $O(K)$ cruces. Para las largas se justificará ese coste después de limpiar las cortas.

### 9.2. Códigos con mucha masa y con poca masa

Para las etiquetas de $P$ llamo pesada a una etiqueta $p$ si
$$
       \sum_{p':\,\xi(p')\sim_1\xi(p)}1/p'> n^{-h}.
$$
Se aplica la misma definición con $\gamma$ en $B$. En cada familia escojo un conjunto maximal de pesadas con vecindades de margen 1 disjuntas **en la propia familia de etiquetas**. Por la cota de masa total hay $O(n^h)$ centros escogidos. El código de cualquier pesada es próximo con margen 2 a alguno de esos centros, porque sus vecindades comparten una etiqueta.

Primero controlemos los éxitos que usan un $p$ pesado. Para un $r$ fijado, el código $\alpha(q)$ de cualquier testigo en (20) pertenece a la unión de los conjuntos
$$
        \xi(p_0)\gamma(r)^{-1} E_2 L^{-1}
$$
sobre los centros $p_0$. Hay $O(n^{h+5\lambda})$ valores posibles y por (18) la suma de $1/q$ en esas fibras es $O(n^{h+5\lambda-\sigma})=O(n^{-h})$. Cuento en $Z$ cada $r\in B(x)$ que tiene algún $q\in A(x)$ de esas fibras. Al sumar primero por parejas $(r,q)$ se obtiene $E Z\ll n^{-h}$, ya que las dos etiquetas son distintas y $E X_rX_q\le 2/(rq)$ por $rq<n$. En cada sitio comparable el número de éxitos con $p$ pesado es a lo sumo $D_P Z$. (28) da coste $O(n^{-(h-\tau)/2})$. Si es $r$ el pesado, para cada $p$ fijo los códigos largos están en
$$
        \bigcup_{r_0}\xi(p)\gamma(r_0)^{-1}E_2 L^{-1}.
$$
Ahora $Z$ cuenta $p$ con algún $q$ correspondiente y el coste es el mismo.

En las etiquetas no pesadas de $P(x)$ quitamos las que tengan otra etiqueta no pesada de $P(x)$ con código próximo con margen 1. Para el número $Z$ de etiquetas así retiradas se tiene $E Z\le 2s_P n^{-h}$, contando parejas ordenadas de etiquetas distintas con peso a lo sumo $2/(pp')$. Lo mismo vale en $B(x)$. El coste es otra vez $O(n^{-(h-\tau)/2})$. Por tanto podemos seguir con las dos familias separadas dentro de cada sitio, con margen 1.

### 9.3. Limpieza de las largas y formación del grafo

En $A(x)$ retiro toda etiqueta $q$ para la que falle (23) con alguna otra etiqueta activa $q'$ de $A(x)$. Para cada $q$ hay a lo sumo $|E_{12}|$ códigos o cuadrados candidatos en cada una de las dos condiciones. En ambas la masa de una fibra es a lo sumo $n^{-\sigma}$. Así $E Z\ll n^{24\lambda-\sigma}$ para el número $Z$ de retiradas, de nuevo por el recuento de parejas. Fijados $p$ y $q$ en el sitio, un éxito (20) solo puede darse con un $r$ de los que quedan, por la separación de $\gamma$ con margen 1. El coste por $q$ retirado está acotado por $D_P$, aunque se permitan elecciones diferentes en cada cruce. Por (28) se pierden $O(n^{-(\sigma-24\lambda-\tau)/2})$ en masa.

Ahora un éxito en $(p,r,x)$ tiene un único $q$ posible, por (23). Cada pareja $(q,r)$ admite a lo sumo un $p$ por la separación de $\xi$ con margen 1. Y cada $(p,q)$ admite a lo sumo un $r$ como ya se vio. Por tanto, en cada sitio comparable, los éxitos restantes dan exactamente las aristas de un grafo bipartito simple entre las largas y las cortas conservadas, con color $p$ en la arista $(q,r)$. Es una coloración propia, es decir, dos aristas en un mismo vértice tienen colores distintos.

### 9.4. Suma de los sitios densos

Tomemos $\delta>0$ fijo. Si en un sitio comparable el número de aristas es menor que $\delta K^2$, se cobra como máximo $\delta D_A^2$. La media total es $O(\delta)$, con constante independiente de $\delta$. En el resto, para $K_0$ suficientemente grande en función de $\delta$ y (27), el lema del §8 da $\gg_\delta K^2$ ternas distintas con (22). Cada una de esas ternas puede aparecer en un solo sitio. Para $q_1,q_2$ fijados, el cuadrado de $\alpha(q_3)$ debe estar en un conjunto de tamaño $\le n^{24\lambda}$. En cada fibra caben a lo sumo $n^{a-\sigma}$ etiquetas por (18). Luego el número de ternas en todo el intervalo es
$$
               \le n^{3a+24\lambda-\sigma}.
$$
Como cada sitio denso tiene a lo sumo $C^2 K^2$ cruces, su masa total es
$$
            O_\delta(n^{\tau+24\lambda-\sigma}).
$$
Esta cantidad se absorbe en el último término de (21). Eligiendo primero $\delta$ para que la parte de los sitios poco densos sea $\le\epsilon$ y después $K_0$, resulta (21), incluidos los cruces sin etiqueta por (5). No se divide por una cantidad que dependa de la pérdida y todas las cotas sobreviven a la elección final de los códigos.

## 10. Códigos más gruesos y aplicación al #688

### 10.1. Segunda versión de (21)

Si se usa (8) se puede debilitar (19) a
$$
                         \sigma>\tau+24\lambda .                      \tag{29}
$$
La conclusión es la misma que en (21) con $\tau$ reemplazado por $\tau/2$ **solo en los dos exponentes que tienen denominador 2**, y añadiendo el término $O_\epsilon(n^{\tau+24\lambda-\sigma})$ del último paso del §9.4. Las constantes y los límites son uniformes como antes.

En efecto en (9) se puede conservar por separado la suma $d_-$ de las funciones $d1_{d\le H}$ de las franjas diádicas y la suma $d_+$ de las funciones $d1_{d>H}$. Tenemos
$$
 D_A\le d_-+d_+,\quad
 E d_+^2\ll n^{2a-1}(\log n)^{-2},\qquad
 E d_-^3\ll n^{\tau/2}(\log n)^{-5/2}.
$$
Para la última se aplica la desigualdad triangular de la norma de orden tres, pues la suma de los $R^{1/2}$ es $O(n^{a/2})$. En los sitios comparables con $K\le2d_+$ todos los cruces suman $O(E d_+^2)=O(\rho)$. En el resto $K\le2d_-$ y por tanto en (28) podemos emplear la cota cúbica recortada. Los dos exponentes de retirada son estrictamente negativos, ya que $h=(\sigma-5\lambda)/2>\tau/2$. Se sigue exigiendo $\tau+24\lambda-\sigma<0$ para sumar los sitios densos.

### 10.2. Intervalos elegidos por suma de dos valores

Para cada $p\in P$ y $r\in B$ sean $u_p,v_r$ números reales cualesquiera. También se pueden asignar **rangos enteros distintos** $b_q$ a los primos $q\in A$ como se desee. Todo ello se elige con los datos completos. Si $w=o(1)$ entonces
$$
 \frac1n\#\{(p,r,x)\text{ cruce}:
        \exists q\in A(x),\ |b_q-u_p-v_r|\le n^{.2635}\}=o(1)          \tag{30}
$$
uniformemente. En particular se admite $b_q=q$ o bien el índice de $q$ en cualquier ordenación propia de la franja. El intervalo puede contener muchas más etiquetas que el número de sitios de la pareja $p,r$, que es $O(n^{.0151})$. Por ello la estimación no se deduce de la unicidad de la intersección de tres primos aplicada por separado en cada pareja.

En el grupo aditivo de los enteros, con $J=n^{.2635}$, tomamos
$$
 \alpha(q)=\lfloor b_q/J\rfloor,\quad
 \xi(p)=\lfloor u_p/J\rfloor,\quad
 \gamma(r)=-\lfloor v_r/J\rfloor,\quad L=\{-3,-2,-1,0,1,2,3\}.
$$
La desigualdad dentro de (30) implica la versión aditiva de (20), pues las partes fraccionarias están en $[0,1)$. Elevar al cuadrado es aquí duplicar. Cada fibra cuesta a lo sumo $(1+J)n^{-l}=O(n^{-.10467})$. Se usan $\sigma=.10466$ y $\lambda=.000001$ en (29), con $.10463+24\lambda=.104654<.10466$. El mismo argumento funciona con cualquier potencia fija estrictamente inferior a $l-(3a-1)=.26354$, ajustando las constantes.

### 10.3. La condición suficiente y el primer paso que falta

Sea $w_*(n)$ el mínimo de la pérdida de $Q$ sobre todas las clases. Por ejemplo, cualquiera de las siguientes afirmaciones, exigida para todo $n$ suficientemente grande y toda asignación de $Q$ con una misma $\eta>0$, daría $\liminf w_*(n)>0$.

* En (20) existe alguna elección de grupo, códigos y lista sujeta a (18), (29), con $\sigma,\lambda$ fijos de antemano y $S^+\ge\eta$.
* Existe alguna elección en (30) tal que el lado izquierdo más la masa de los cruces sin etiqueta es $\ge\eta$.
* Para alguno de los repertorios de §5.1 hay masa $\ge\eta$ de cruces sin etiqueta o con **dos** etiquetas largas en un mismo grupo. En §5.2 se puede pedir lo mismo con **tres** etiquetas y todos los módulos.

En todos los casos una subsucesión con $w_*(n)\to0$ contradiría las cotas demostradas al tomar asignaciones minimizantes. Para (21) se toma primero $\epsilon<\eta/2$. Si $w_*(n)\ge d>0$ eventualmente y $0<c\le l$, el número de huecos por sitio con todas las clases de los primos en $(n^c,n]$ sería al menos
$$
                    1+\log c + d-O_c(1/\log n).
$$
Se usa la monotonía de la pérdida al añadir etiquetas, la estimación de §2 y un error de redondeo por primo. Como $l>1/e$, se excluiría todo corte fijo estrictamente entre $\exp(-1-d)$ y $l$. Por monotonía de la cobertura en el corte, aun si el supremo no se alcanza,
$$
                  \limsup \varepsilon_n\le \exp(-1-d)<1/e .
$$

Es importante mantener la alternativa de los cruces sin etiqueta. Si todas las clases son cero, cada cruce necesita $pr\mid x$ y $qpr>n$, por lo que ningún $q\in A$ acierta allí. La suma adicional en $S^+$ detecta este caso. En cambio, prescindir de la cota de las fibras en (18) permitiría códigos constantes triviales. Si se permite un $u_{p,r,x}$ nuevo para cada cruce con $G$ modular, basta tomar $u_{p,r,x}=qr$ para acertar siempre que exista una larga. El ensayo (20) exige una misma elección por etiqueta.

**Lo que sigue sin demostrarse.** La condición de (20) con elección favorable amplía sustancialmente la prueba de predicción del §6.1 de B-342, pero no se ha deducido de las clases libres ni de la semejanza de las distribuciones de visitas. Todavía no hay una mejora de primer orden.

## 11. Procedencia, contraste y relevo

El punto de partida es el [informe de B-342](../filas_desiguales/informe.md), SHA-256 c7dd1c713f0f8d1df3308ee5283a77c9daa33a00d8ead0dff81294edb6cc0db8. Para (7), (17) y §10.1 uso la [prueba de B-218](../incidencias_altas/informe.md), SHA-256 f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d. El recorte de grados se usa también en [B-229](../brecha_parejas/alcance.md). Las restantes fuentes locales se fijaron en la ficha B-347. Leí las partes necesarias de los antecedentes, no se ha hecho una segunda auditoría completa de B-229, [B-334](../traslado_unico/alcance.md) o [B-344](../ternas_bidireccionales/informe.md). El §8 adapta la cuenta de caminos del método de Balog y Szemerédi y la conversión de Ruzsa y Szemerédi de progresiones en triángulos. Incluí las pruebas usadas, en particular los márgenes de los tres lados y la eliminación. En el argumento de [B-333](../rectas_digitos/informe.md) se trabaja con conjuntos de sumas exactas en otra escala.

El [programa de contraste](verificar.py), SHA-256 ea4a566d74b8311528a47a8f65ca35b7675d15718e303dd51a15e92adb85a40c, usa Python 3.12.14 y aritmética exacta. Los márgenes se expresan en cienmilésimos. El control de módulos compara la enumeración directa con la cuenta por divisores y comprueba la necesidad de admitir dos etiquetas. El de clases usa $n=1175$ y 42 asignaciones, con productos de dos primos menores que $n$ y de tres mayores. El de grafos recorre 23.328 caminos de cuatro aristas en tres ejemplos aditivos y cuenta los 168 triángulos adicionales. El último control distingue las dos retiradas de §9.2. Estos ejemplos aritméticos comprueban identidades y elecciones finitas. No certifican por cálculo las estimaciones asintóticas.

Como contraste negativo elimino en (23) la condición de los cuadrados. En el grupo aditivo de vectores binarios de dimensión tres, con código identidad, $L=\{0\}$ y color suma de los dos extremos, todos los pares son aristas y cada vértice tiene los ocho colores. Los códigos son distintos. Sin embargo duplicarlos da siempre cero, y en (25) se tiene $x=z$ para todos los triángulos generadores. Hay aristas repetidas y ninguna solución de (22) con tres etiquetas distintas. La misma construcción vale en dimensión arbitraria. El fallo provocado exige que no se repita la arista y detecta la primera repetición.

Comandos utilizados desde la copia de trabajo, con y sin la opción de optimización para las ejecuciones del verificador,

~~~sh
for d in filas_desiguales incidencias_altas brecha_parejas
do
  python3 research/packets/$d/verificar.py
  python3 research/packets/$d/verificar.py --self-test
done
f=research/packets/pares_activos
python3 "$f/verificar.py"
python3 -O "$f/verificar.py"
python3 "$f/verificar.py" --self-test
python3 -O "$f/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$f" --allow-no-receipt --strict-warnings
git diff --cached --check
python3 tools/check_public.py
~~~

El código esperado y observado de los controles ordinarios es 0, el de las negativas es 10. Los tres antecedentes dieron CONTROL_OK y se rechazaron las tres modificaciones. Para el programa nuevo las dos salidas son, respectivamente,

~~~text
CONTROL_OK (10463, 998, 24318, 23359, 11318, 855) (21, 35, 31) (126, 313, 100) (23328, 49878, 168) (3, 1, 2048)
VIOLATION: omitir los cuadrados repite la arista 1 1 en el grupo de exponente dos
~~~

**Primer paso pendiente.** En (30) la banda de rangos de radio $n^{.2635}$ puede contener todos los testigos de muchos recorridos de una misma pareja $p,r$. El primer ensayo sería comparar la elección independiente de un intervalo por pareja con una elección por sumas de dos valores, aprovechando los mismos rangos para todas las parejas. Para un solo recorrido y sin exigir compatibilidad, se puede reunir un testigo por cada sitio que disponga de uno, ya que el número de sitios es $O(n^{.0151})$. Hacerlo simultáneamente para una fracción positiva de los cruces requiere compatibilidad en los dos extremos y en las etiquetas largas. También se puede intentar obtener esa compatibilidad a partir de las progresiones aritméticas de los sitios en cada pareja. El §10.3 prueba la implicación, no su hipótesis. No se usó Lean en esta producción.
