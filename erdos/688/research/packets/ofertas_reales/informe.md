# B-280 · Muestreo directo en las listas y el coste del máximo

Codex, producción `ofertas_reales`, lote 145, 27 de diciembre de 2026 UTC. Base `82ab22bf1a261b7344055173e77035e2e7d82d4e`, copia `cb4b2541e3895b175c7da7ce35a044f4deb80366`, versiones 97/13/188. Prueba escrita de autor, pendiente de revisión independiente.

**Bandas plenas.** En §1.1 obtengo una condición necesaria que elimina el máximo de [B-276 (24a)](../muestra_comun/informe.md) al consultar también $S$. Basta una ley explícita. Se usan los primeros primos con opciones hasta masa $\sqrt{\rho s}$, con clases independientes uniformes en las listas genuinas $\mathcal B_q$, o incluso con cualquier distribución fijada en cada lista. Con probabilidad $1-o(1)$ la palabra tiene longitud $n^{0{,}252+o(1)}$, masa $(1+o(1))\gamma$ y al menos $(1/2-o(1))n\gamma^2$ sitios de grado exacto dos. En ellos alcanzan al menos $\rho^{-9}$ tanto el grado de $S$ como una suma de probabilidades **solo en las opciones del prefijo**. La cuenta sobrevive a $n^{0{,}499-\delta}$ prohibiciones polinómicas posteriores sobre las dos clases, para cada $\delta>0$ fijo. No se piden precios ni equilibrio. El §7.2 da, usando solo $P$, un déficit fijo de clases aceptadas para elecciones por tramos y congruencias en una familia de centros de complejidad acotada como en (20).

**Todas las opciones a la vez.** En §§1.2–1.3, un intercambio entero con umbrales por sitio da otra palabra. Las filas de los compañeros captan casi toda la masa de $D_S$ de cada opción antes del muestreo. Después, salvo primos de masa $o(1)$, **cada opción** visita al menos $(s_S-o(1))n^b/(2q\rho^9\log(1/\rho))$ sitios de dos compañeros. Esta cuota supera incluso el orden $n^b/(q\rho^7)$ de B-276. Las dos construcciones de §1 funcionan también usando $S$ como única banda baja, recalculando las listas y $M$.

**Falsación del paso de la media al máximo.** En la prueba de contraste de §§2–6 adelgazo las bandas bajas, de masas $\sim\rho$ y $\sim\rho^{12}$. Construyo las listas de **todos los residuos** que pasan los dos umbrales, con una única clase baja por primo. En todos los sitios se cumplen los dos cortes de $M$. Aun después de los borrados adversos se alcanzan $n^{0{,}506-o(1)}$ sitios dobles con masa $o(\gamma)$ de la palabra. En la nueva muestra roja del final de B-276 §7.3, el recuento de primos azules por la existencia de una opción en la lista supera al recuento por media uniforme en un factor al menos $n^{0{,}249-o(1)}$ en (19) y $n^{0{,}004-o(1)}$ en (19b), donde el conjunto de prueba se fija antes de la palabra. Una segunda palabra alcanza la constante $1/2$ incluso tras las prohibiciones de parejas de B-276.

**Límite esencial.** En ese contraste la pérdida en $P_0$ tiende a cero pero es $\sim\rho^2/2$. En (24a) se pide la banda entera y $o(\rho^{10})$. El ejemplo refuta una extensión de (33) de B-276 usando solo las condiciones especificadas en §§2–6. Quedan abiertos (24a) en su dominio, la imposibilidad del pago simultáneo para las bandas plenas y la mejora de $1/e$.

## 1. Pregunta, hipótesis y prueba de contraste

Escribo $I=[1,n]\cap\mathbb Z$, $\mathbb E$ para la media en $I$, $\ell=\log n$ y
$$
 S=(n^{0{,}368},n^{0{,}369}],\qquad
 P=(n^{0{,}4992},n^{0{,}4998}],\qquad
 Q=(n^a,n^b],\quad a=0{,}501,\quad b=0{,}502
$$
para los primos en esos intervalos. Pongo $s_F=\sum_{p\in F}1/p$, $s=s_Q$, $N=|Q|$, $K_q=n/q$, $K_0=n^{1-b}$, $\alpha=n^{-(1-b)/2}$, $\gamma=\alpha\sqrt{\rho s}$, $L=n^{0{,}064}$. Para $1\le z\le q$ uso $X_{qz}=I\cap(z+q\mathbb Z)$ y $T_q f(z)=K_q^{-1}\sum_{x\in X_{qz}} f(x)$. El representante de cero es $q$. Una clase por primo de $F$ produce el grado $D_F$, la indicadora $U_F=1_{D_F>0}$ y la pérdida $w_F=\mathbb E(D_F-1)_+$.

Para $P_0\subseteq P$, $S_0\subseteq S$ defino las listas sin quitar opciones
$$
 \mathcal A_q=\{z:T_qU_{P_0}(z)\le\rho\},\qquad
 \mathcal B_q=\{z\in\mathcal A_q:T_qU_{S_0}(z)\le\rho^{10}\},\qquad
 M(x)=\sum_{q\in Q}1_{\{x\bmod q\in\mathcal A_q\}}.
 \tag{1}
$$
La elección de una opción siempre se refiere a la clase entera, con las pruebas de (1) **antes** de los borrados. En la pregunta principal $P_0=P$ y $S_0=S$. Si $w_{P\cup S\cup Q}\to0$, cabe tomar $\rho=\max(w_{P\cup S\cup Q}^{1/11},\ell^{-1/100})$. La suma de $1/q$ en las clases altas originales que faltan en (1) es $o(1)$ por Markov, ya que cada una de $\mathbb E U_S D_Q,\mathbb E U_P D_Q$ es a lo sumo la pérdida conjunta.

**Reconstrucción del antecedente.** En esa situación el cálculo de B-276 no necesita una tasa para la pérdida. Repaso la cadena que conecta (33) y (24a) con el objetivo. La construcción posterior es independiente de los pasos de B-276 pendientes de revisión.

* Por el resto chino $T_qD_S=s_S+O(|S|/K_q)$ en toda clase y $\mathbb E D_S(D_S-1)=s_S^2+o(1)$. Un grado alto $Y$ de clases elegidas tiene $\mathbb E Y^2\ll n^{0{,}004}$ por $qr>n$ para etiquetas distintas. También vale para mezclas convexas, con opción de no elegir. La criba aditiva usada abajo en (18), seguida de su dual para las frecuencias no nulas de las listas, da $\mathbb EM^2\ll n^{0{,}008}$. En efecto $\mathbb E U_P\ge s_P-s_P^2+o(1)$ separa las opciones de la media. La criba da $v=\sum|\mathcal A_q|/q\ll n^{0{,}004}$ y la suma de cuadrados de los coeficientes de $M-v$ en esas frecuencias es $\le v$ por Parseval en cada módulo. La cota dual se obtiene tomando producto escalar con cualquier función de norma cuadrática uno.
* Para $m$ primos en $(R,2R]$, $R\ge2$, $n<R^3$, una clase por primo y grado $d_x$, la cota truncada de [B-253 (1)](../copias_filas/alcance.md) es $\sum d_x(d_x-1)\min((d_x-2)_+,2k)\le24m^2\sqrt{mk}$, con $k=\lceil n/R^2\rceil$. En cada franja diádica de $S$ comenzando en $n^{0{,}368}$ se cumple $k\ge n^{0{,}262}$ y el segundo miembro es $O(n^{1/2}R^{3/2})\ll n^{1{,}0535}$. Al cortar $D_S$ en $n^{0{,}0576}$, la parte baja tiene tercer momento $\le n^{0{,}0535+o(1)}$ por la desigualdad del cubo de una suma de $O(\ell)$ términos. En cada franja basta sumar al término truncado el grado, salvo una constante. Para $D_S>n^{0{,}0576}$ la franja de mayor grado tiene $d_x\gg D_S/\ell$ y su término truncado es $\gg D_S^2 n^{0{,}0576}/\ell^3$. Así la parte alta tiene segundo momento $\le n^{-0{,}0041+o(1)}$. Cruzar la alta con $Y$ cuesta $n^{-0{,}00005+o(1)}$. Sobre $O(n^{0{,}880})$ sitios, incluidos $M>L$, el exponente de Hölder para la baja es $(2\cdot0{,}0535+3\cdot0{,}004-0{,}120)/6<0$. Los borrados por fila cuestan $O(n^{0{,}0576-0{,}061})$. Para opciones de $\mathcal B_q$ y $M<1/\rho$, $\mathbb E U_SY^2 1_{M<1/\rho}\le s\rho^9$, por lo que también vale la retirada en (12) de B-276.
* En (13)–(18) de B-276 la variación positiva en **toda** opción de un primo de masa asignada $u_q<1$ da $u_qP_{qz}\ge\rho$. Solo se necesita la variación negativa en las coordenadas positivas para la cota superior de $B$. Sustraer $U_S$ en (12) cuesta $\le s\rho^{10}$. Cauchy con $(D_S-U_S)^2\le D_S(D_S-1)$ hasta la carga $R_*=n^{0{,}05775}$, y el resto $n^{0{,}0576}B/R_*$ tras retirar la cola del grado, dan $\sum u_q/q\le(1+o(1))\sqrt{\rho s}$. Los saturados tienen por tanto masa $o(1)$. Al redondear una sola vez, los primos ajenos aportan a cada prueba sumandos independientes en $[0,1]$ por el producto de los módulos. El error propio es $\le\rho^{10}K_q$. La unión de las colas exponenciales es admisible por $K_q^2/N\ge n^{0{,}494}$. Para el máximo tras los borrados se puede tomar una opción por primo y aplicar la cota de $\mathbb EY^2$ a esa elección. El primer término de (17) de B-276 tiene exponente $0{,}05775-0{,}060+0{,}002=-0{,}00025$.
* Para el criterio de una palabra se puede detener la prueba tras (22) de B-276 sin prohibiciones polinómicas. Con probabilidades $\alpha u_q$, el coste de la diagonal en (19) antes de multiplicar por $\alpha^2/2$ es $\le s\rho^{10} n$. Dos parejas de etiquetas disjuntas son independientes antes de las monedas de sitio, las que comparten una cuestan en la varianza $O((\alpha N)^3)=o((\rho n^b)^2)$. El coste relativo medio de una tercera fila es $\le\alpha L$. Al consultar un primo condicionado a estar ausente, los demás primos incidentes en dos sitios diferentes de su fila forman conjuntos disjuntos. El corte en $\rho^{-8}$ de la carga omite a lo sumo $\rho^2K_q$ en el numerador del precio por (1). La cota por sumando $\rho^8$ y la media inferior $(1-o(1))\alpha^2 K_q\rho/2$ dan error relativo $\rho$ salvo probabilidad $\le\exp(-c_0\rho^{-5} n^b/q)$ con una constante $c_0>0$. Se suman los fallos conjuntos con la ausencia de ese primo para $q\le n^b/\ell^3$ y todas sus opciones, omitiendo masa $o(1)$ en el extremo. No se condiciona a que falten todos los primos de prueba. Los sitios no aceptados por las monedas se pueden retirar quitando a cada fila de la palabra a lo sumo $|T|-1$ incidencias.
* Para ver la constante $1/2$ basta sumar (6) de B-276 **en la opción elegida** para los primos buenos. El pago es al menos $(1-o(1))|V|$, con $|V|=(1+o(1))n\gamma^2/2$. Por (5) de B-276 cada sitio paga a lo sumo uno y los de $M<\rho^{-8}$ pagan cero. Quedan al menos $(1/2-o(1))n\gamma^2$ sitios distintos, también antes del suplemento de borrados. El límite de masa de la palabra usa la estimación anterior de $\sum u_q/q$. La sola existencia de muchas incidencias por (7) de B-276 no asegura la ocupación de los sitios.

La exclusión de esa posibilidad para las franjas plenas daría, por extracción, $w_{P\cup S\cup Q}\ge\eta>0$ uniformemente para todo $n$ grande. En $\tau=\exp(-1-\eta/2)<1/e<0{,}368$ están incluidas las tres bandas. Para los primos $n^\tau<p\le n$ hay $(1+\eta/2+o(1))n$ incidencias contando un error de a lo sumo uno por primo. Quedarían al menos $(\eta/2-o(1))n$ huecos. Por monotonía se obtendría $\limsup\varepsilon_n\le\tau$. Esta conclusión es condicional.

**Primer ensayo y parada.** Intenté transferir (33) de B-276 tras reducir las filas rojas de una palabra en un conjunto común de sitios de la unión baja. La criba cuenta una fracción entre todos los residuos, mientras que en la lista genuina un único acierto admite al primo. El contraste consiste en comprobar si esa diferencia se puede cobrar con los cortes de $M$, las pocas visitas de las dos filas y el límite de masa. Una obstrucción concluyente a esta inferencia debe satisfacer simultáneamente esas restricciones. Distingo las dos hipótesis de masa baja que esta prueba de contraste cambia.

### 1.1. El máximo se puede sustituir por una ley predeterminada si se consulta también $S$

Aquí **las dos bandas están completas**. Supongo solo $\rho\to0$, $\rho\ge\ell^{-1/100}$ y $s_G=s-o(1)$ para $G=\{q\in Q:\mathcal B_q\ne\varnothing\}$. Tomo los primeros primos de $G$ en orden creciente hasta alcanzar masa $\sigma=\sqrt{\rho s}$ y llamo $F$ al prefijo resultante. Se tiene $s_F=\sigma+O(n^{-a})$, $\max F=n^{a+o(1)}$, $|F|=n^{a+o(1)}$. En efecto, por la masa de una banda fija, para cada $\theta\in(0,b-a)$ los primos de $G$ hasta $n^{a+\theta}$ tienen masa separada de cero. Para la cota inferior del cardinal se usa $s_F n^a$. No hace falta ninguna tasa para la masa ausente en $G$.

Admito $|H|\le n^{0{,}880}$ y $|E_{qz}|\le n^{-0{,}061}K_q$. Fijo para cada $q\in F$ probabilidades cualesquiera $\pi_{qz}$ de suma uno sobre $\mathcal B_q$. Escribo
$$
 I_{qz}=1_{X_{qz}\setminus E_{qz}},\qquad
 Z_q=\sum_{z\in\mathcal B_q}\pi_{qz} I_{qz},\qquad
 Z=\sum_{q\in F}Z_q,\qquad
 W=\{x\notin H:\ M(x)\le L,\ \min(D_S(x),Z(x))\ge\rho^{-9}\}.
 \tag{1a}
$$
En particular $Z\le M$. Las leyes, los borrados y $W$ se fijan **antes del sorteo**. En la ley uniforme, $Z_q(x)$ vale $1/|\mathcal B_q|$ si $x$ conserva una opción del primo y cero si no. También se permiten masas puntuales, una por primo, con $Z$ el grado de esas filas en el prefijo.

**Necesidad.** Elijo las clases $y_q$ de $F$ independientemente según sus leyes. Incluyo cada primo de $F$ en $T$ independientemente con probabilidad $\alpha$, con independencia también de las clases. Para cualquier $\delta>0$ fijo y $d_0,h_0$ fijos, con probabilidad $1-o(1)$ se cumplen simultáneamente
$$
 \begin{split}
 |T| &=(1+o(1))\alpha |F|=n^{0{,}252+o(1)},\qquad
 s_T=(1+o(1))\gamma,\\
 \#\{x\in W:\ \sum_{q\in T} I_{q y_q}(x)=2,\
          \text{la pareja de }x\text{ está permitida}\}
     &\ge (1/2-o(1)) n\gamma^2 .
 \end{split}
 \tag{1b}
$$
La lista prohibida se puede elegir **tras ver la palabra**, de hasta $n^{1-a-\delta}$ polinomios primitivos irreducibles distintos salvo signo, de grado positivo $\le d_0$ y altura $\le n^{h_0}$. Una pareja $q,r$ en $x$ se prohíbe si $qr\mid f(x)$ para alguno de la lista. Vale en particular para $n^{1-b}$ polinomios. Los errores de probabilidad son uniformes en las leyes y borrados dados los parámetros y la masa ausente del enunciado. La afirmación no intercambia el orden de elección de la ley y el sorteo.

**Prueba del recuento previo.** Los momentos de §1 para $Y$ se aplican a $Z$ por convexidad, y $0\le Z_q\le1$. Se tiene
$$
 \mathbb E U_S Z\le\rho^{10}s_F,\qquad
 \mathbb E 1_W D_S Z=(1+o(1))s_S\sigma .
 \tag{1c}
$$
La primera cota es la definición de las opciones. Para la segunda, antes de los recortes vale el recuento de $T_qD_S$ de §1 y los costes de los borrados y $M>L$ ahorran una potencia, por las dos primeras viñetas de §1. Quitar $D_S<\rho^{-9}$ cuesta $\le\rho s_F$. En $Z<\rho^{-9}$ se tiene $\mathbb E U_S Z^2 1_{Z<\rho^{-9}}\le\rho s_F$ y el coste por Cauchy es $O(\sqrt{\rho s_F})=o(\sigma)$, pues $\sigma\asymp\sqrt\rho$. Así (1c) vale incluso sin ninguna hipótesis de pérdida pequeña dentro de las dos bandas.

Sustraer $U_S$ de $D_S$ en (1c) cuesta $\le\rho^{10}s_F$. Por $\mathbb E(D_S-U_S)^2\le s_S^2+o(1)$ y Cauchy, se sigue $\mathbb E1_W Z^2\ge(1-o(1))\sigma^2$. La diagonal por primo se acota por $\mathbb E1_W\sum_q Z_q^2\le\mathbb E U_S Z=o(\sigma^2)$. En particular se ha probado determinísticamente que
$$
          \mathbb E1_W\sum_{q\ne r} Z_q Z_r
                  \ge(1-o(1))\rho s .
 \tag{1d}
$$
Esto controla el **promedio sobre las listas genuinas**, con las mismas probabilidades en las dos apariciones de cada primo. La criba aditiva de (18), que promedia sobre clases ajenas a las listas, no proporciona esta conclusión.

**Del promedio a la ley.** La masa tiene media $\alpha s_F\sim\gamma$ y varianza $\le n^{-a}\alpha s_F=o(\gamma^2)$. El cardinal es binomial de media divergente. El número de parejas no ordenadas en $W$ tiene media $m_0\ge (1-o(1))n\gamma^2/2$ por (1d) e independencia. Cada pareja de etiquetas solo aporta cero o uno. Pares disjuntos son independientes y dos parejas distintas con una etiqueta común necesitan tres etiquetas en $T$. Así la varianza es $\le m_0+O((\alpha|F|)^3)=o(m_0^2)$, pues $3(a-0{,}249)=0{,}756<2b$. Condicionadas las opciones y elecciones de los dos extremos de una pareja en $x$, el coste de una tercera fila allí en probabilidad es $\le \alpha Z(x)\le\alpha L=o(1)$ en $W$. Por Markov se pierden $o(m_0)$ parejas con probabilidad $1-o(1)$. Todas las parejas restantes representan sitios distintos de grado exacto dos.

**Prohibiciones posteriores.** Repaso la cuenta de B-276 §5 ajustando el número de polinomios al prefijo y prescindiendo de los terceros primos. Condiciono a todas las clases ya elegidas en $F$ antes de seleccionar $T$. Hay $n^{O_{d_0,h_0}(1)}$ polinomios admisibles y los conjuntos $F_f=\{q\in F:q\mid f(y_q)\}$ se intersectan dos a dos en a lo sumo $C$ primos, con $C\ge1$ fijo. En efecto, para $f\ne\pm g$, el determinante de $(U,V)\mapsto Uf+Vg$ en grados $\deg U<\deg g$, $\deg V<\deg f$, con salida de grado $<\deg f+\deg g$, es no nulo por coprimalidad y de altura $\le(2d_0)!\, n^{2d_0h_0}$. Cada primo de la intersección lo divide al anularse la imagen bajo evaluación en $y_q$ módulo $q$, que es una forma no nula en la salida. Esta prueba admite descenso del grado módulo $q$.

Divido $F$ en $O(\ell)$ bloques diádicos y, en cada bloque $J$, marco como grandes las incidencias $(q,f)$ con $q\in J\cap F_f$ si $|J\cap F_f|>2\sqrt{C|J|}$. Si hay $k$ polinomios grandes en el bloque y cada $q\in J$ pertenece a $m_q$ de esos conjuntos, entonces
$$
 2k\sqrt{C|J|}\le\sum_{q\in J}m_q
   \le |J|+\sqrt{|J|\sum_{q\in J} m_q(m_q-1)}
   \le |J|+k\sqrt{C|J|}.
$$
Así $k\ll\sqrt{|J|}$ y $\sum_{q\in J}m_q\le2|J|$. Resultan $\sum_{q\in F}m_q/q\le4s_F$ y a lo sumo $\ll\sum_J\sqrt{|J|}=n^{a/2+o(1)}$ polinomios con alguna incidencia grande. Cada polinomio tiene a lo sumo $n^{a/2+o(1)}$ incidencias pequeñas en total, por la misma suma sobre los bloques.

Descuento todos los sitios que son raíces enteras de polinomios con marcas grandes, a coste $n^{a/2+o(1)}=o(n\gamma^2)$. En cualquier otro $x$, para cada tal polinomio que no se anula en $x$, hay $O_{d_0,h_0}(1)$ primos incidentes de $F_f$, por la altura de $f(x)$. Por tanto el número de parejas de $F$ en $W$ que comparten un polinomio con una incidencia grande en uno de los extremos es
$$
       \ll\sum_q m_q \rho^{10} K_q\ll n\rho^{10}s_F
$$
fuera de los sitios descontados, usando $W\subseteq\{U_S=1\}$. Cada una pasa a $T$ con probabilidad $\alpha^2$, por lo que su coste esperado es $o(n\gamma^2)$. Markov vale para todo el universo de incidencias grandes.

Basta considerar $0<\delta\le0{,}001$. Para cada polinomio quedan a lo sumo $D_*=n^{a/2+\delta/4}$ incidencias pequeñas. Con probabilidad $1-o(1)$ llegan a $T$ a lo sumo $3\alpha D_*$ de ellas, simultáneamente para cada polinomio. Se aplica el momento exponencial de §4, pues $\alpha D_*=n^{0{,}0015+\delta/4}$ y solo hay un número polinómico de pruebas. Toda lista posterior prohíbe por estos extremos pequeños a lo sumo
$$
         n^{1-a-\delta}(3\alpha D_*)^2
             \ll n^{b-\delta/2}=o(n\gamma^2)
$$
parejas. Se obtiene (1b) quitando el condicionamiento, ya que las estimaciones eran uniformes en las clases.

**Una sola banda baja.** Se puede prescindir por entero de $P$ en (1a)–(1d). Tómense en todas partes las listas $\mathcal A_q=\mathcal B_q=\{z:T_qU_S(z)\le\rho^{10}\}$ y calcúlese de nuevo $M$ con ellas. La hipótesis es $s_G=s-o(1)$ para estas listas. En la primera viñeta del §1 se usa $\mathbb E U_S\ge s_S-s_S^2+o(1)$ en lugar de la cota para $U_P$, lo que da exactamente el mismo control de $\{M>L\}$. Las demás pruebas no usaron $P$. Una elección original con $w_{S\cup Q}\to0$ daría la hipótesis tomando $\rho=\max(w_{S\cup Q}^{1/11},\ell^{-1/100})$. El argumento del margen del §1 funcionaría con esas dos bandas solamente.

**Si se conservan las dos bandas bajas.** Con $w_{P\cup S}=o(\rho^{10})$, en (1b) y (1d) se puede contar cada sitio con peso uno si $D_P\ge\rho^{-9}$ y solo $\rho$ si $D_P<\rho^{-9}$. Para justificarlo, denoto ese peso por $\omega$ y escribo $g_C=(D_C-U_C)/s_C$ para $C=P,S$. Como en B-271 §3.1,
$$
 \mathbb E g_S^2\le1+o(1),\qquad
 \mathbb E(g_P-g_S)^2\ll w_{P\cup S}+n^{-0{,}0004}.
$$
En efecto, la media de $D_CD_{C'}$ para bandas distintas vale $s_Cs_{C'}+O(n^{-0{,}0004})$ por el resto chino. Quitar el primer acierto en ambas cambia el producto solo donde aciertan las dos y allí cuesta $D_C+D_{C'}-1$. En una misma banda, $(D_C-U_C)^2=D_C(D_C-1)-(D_C-1)_+$. Al calcular los segundos factoriales se repone la diagonal de las masas recíprocas con error menor. Así
$$
 \mathbb E g_S^2 1_{D_P<\rho^{-9}}
 \le 2\mathbb E(g_P-g_S)^2+2\rho^{-9}w_P/s_P^2=o(\rho).
$$
Se deduce $\mathbb E(g_S^2/\omega)\le1+o(1)$, donde la media recae sobre todo el cociente. En el Cauchy posterior a (1c) se usan $g_S/\sqrt\omega$ y $1_W Z\sqrt\omega$. Las varianzas, el coste de triples y las prohibiciones de parejas siguen con las mismas cotas, usando en la varianza la media ponderada y que los pesos son $\le 1$. No se concluye que se pueda poner peso cero donde $D_P<\rho^{-9}$.

**Efecto exacto.** Una probabilidad de fracaso separada de cero para (1b) en la ley uniforme de las opciones, con un déficit fijo en la segunda línea y para datos bajos arbitrarios con $w_{P\cup S}=o(\rho^{10})$, bastaría para la contradicción de §1 siempre que $s_G=s-o(1)$. Se puede elegir otra ley en función de las listas, o probar directamente un déficit fijo en (1d). Se eliminan el máximo sobre todas las palabras y la elección de las clases azules en función de la realización roja. Se incorpora el cálculo de las opciones usando $S$. La prueba prolonga la desigualdad cuadrática de B-271 y la estimación de (12) de B-276 a una muestra con una ley dada, con dos cortes más fuertes, casi todos los primos de $Q$ sin consultar en el sorteo y sin exigir la existencia de una elección previa de pérdida pequeña. Las pruebas (1b) y (1d) son necesarias, y no he conseguido el déficit. En §7.1 se verá por qué conviene retener la exigencia sobre **cada** opción de B-276 para los ensayos de contraste.

### 1.2. Una familia de masa pequeña que capta la mayor parte del grado en todas las opciones

Hay otra forma de elegir la familia antes de muestrear, ahora por intercambio **entero**. Mantengo las bandas plenas, los borrados y la hipótesis $s_G=s-o(1)$ de §1.1. Existe $F_*\subset G$ con
$$
      s_{F_*}=(1+o(1))\sigma,\qquad
      |F_*|\le (\sigma/s_G)N,
$$
una clase $y_r\in\mathcal B_r$ por cada $r\in F_*$ y, escribiendo
$$
 Y=\sum_{r\in F_*} I_{r y_r},\quad
 R_0=\log(1/\rho),\quad
 c_D=\rho^{-10}/R_0,\quad c_Y=\rho^{-9}/R_0,
$$

$$
 k(x)=\left\lceil\max(\rho^{-9},\sqrt{c_Y D_S(x)})\right\rceil,\qquad
 W_*=\{x\notin H:\ M(x)\le L,\ c_D\le D_S(x)\le n^{0{,}0576},\ Y(x)\ge k(x)\},
$$
se cumple, salvo primos $q\in G$ de masa $o(1)$, **en toda opción** $z\in\mathcal B_q$ simultáneamente
$$
        K_q^{-1}\sum_{x\in W_*} I_{qz}(x)D_S(x)
                       =s_S+o(1).
 \tag{1e}
$$
En particular cada una de esas opciones pasa por al menos $(s_S-o(1))K_q n^{-0{,}0576}$ sitios distintos de $W_*$. Cada sitio tiene al menos $\lceil\rho^{-9}\rceil$ compañeros elegidos si $q\notin F_*$. La misma familia de compañeros sirve para todas las opciones de todos esos primos.

**Prueba.** Parto $Q$ en intervalos de razón $1+\rho$, a coste $O(\ell/\rho)$ bloques. En cada bloque $J$ tomo exactamente $m_J=\lfloor\beta |J\cap G|\rfloor$ primos, con $\beta=\sigma/s_G$. Cualquier elección así tiene las dos cotas anunciadas. En efecto, comparando los pesos extremos por bloque, la masa está entre $\beta s_G/(1+\rho)-O(n^{-a}\ell/\rho)$ y $(1+\rho)\beta s_G$. Se pueden ignorar para las pruebas los bloques con $m_J=0$, de masa en $G$ a lo sumo $O(n^{-a}\ell/(\rho\beta))=o(1)$.

Pongo $V=\{x\notin H:M\le L,\ c_D\le D_S\le n^{0{,}0576}\}$. Entre las elecciones indicadas de primos y clases tomo una que maximiza
$$
                        \sum_{x\in V}D_S(x)\min(Y(x),k(x)).
 \tag{1f}
$$
Solo hace falta que no haya ningún intercambio individual que lo aumente. Para $q\in (J\cap G)\setminus F_*$ puedo cambiar cualquiera de los $r\in J\cap F_*$ por $q$ en una opción arbitraria. Se sigue
$$
 \max_{z\in\mathcal B_q}\sum_{\substack{x\in V\\Y(x)<k(x)}}I_{qz}(x)D_S(x)
        \le \sum_{\substack{x\in V\\Y(x)\le k(x)}} I_{r y_r}(x)D_S(x).
 \tag{1g}
$$
En efecto, quitar $r$ pierde exactamente el lado derecho. Añadir $q$ después de quitarlo gana al menos lo contado en la izquierda, usando la opción que da el máximo. El argumento incluye los sitios donde coinciden ambas filas. Si $q\in F_*$ se puede hacer el mismo cambio usando $r=q$.

Promedio (1g) sobre los $m_J$ posibles $r$ para cada $q$ no elegido, y para los elegidos uso su propio $r$. El factor total por $r$ es $1+(|J\cap G|-m_J)/m_J\le 2/\beta$. Así, al sumar en $q$ y dividir por $n$ la cota superior es
$$
 \frac{2}{\beta}\mathbb E 1_{V\cap\{Y\le k\}} D_S Y .
$$
Se tiene $\mathbb E U_S Y\le\rho^{10}s_{F_*}$ por las opciones de los **propios compañeros**. En $Y\le 2\rho^{-9}$, por Cauchy la esperanza sin el factor $2/\beta$ cuesta $O(\sqrt{\rho s_{F_*}})=O(\rho^{3/4})$. En $Y\le 2\sqrt{c_Y D_S}$ se cumple
$$
 D_S Y\le (4c_Y)^{1/3}(D_S^2)^{2/3}(U_S Y)^{1/3}.
$$
Hölder da coste $O((c_Y\rho^{10}s_{F_*})^{1/3})=O(\rho^{1/2}R_0^{-1/3})$. Estos casos cubren el techo entero. Tras multiplicar por $2/\beta$ la suma sigue siendo $o(1)$. El coste de $D_S<c_D$ en cada opción es $\le c_D\rho^{10}K_q=K_q/R_0$. Los demás costes fuera de $V$ y los borrados locales son $o(1)$ en la misma suma normalizada de máximos, por las dos primeras viñetas del §1 eligiendo una opción de coste máximo por primo. Finalmente Markov en la medida $1/q$ y $T_q D_S=s_S+o(1)$ dan (1e).

### 1.3. Una cuota simultánea más fuerte que (7) para una palabra

Con los mismos datos, se consigue una sola palabra $T\subset F_*$ de masa $(1+o(1))\gamma$ y longitud $\le (1+o(1))\alpha\beta N$, y un conjunto $V_T\subset W_*$ de tamaño $(1+o(1))n\gamma^2/2$ de sitios de exactamente dos filas de $T$ tras los borrados. Para alguna excepción de masa $o(1)$ en $G$, fuera de ella se cumple $q\notin F_*$ y en **toda** opción $z\in\mathcal B_q$
$$
    \sum_{x\in V_T} I_{qz}(x)
       \ge (s_S-o(1))\frac{n^b}{2q\,\rho^9\log(1/\rho)}.
 \tag{1h}
$$
La mejora sobre la cota de sitios que sigue a (6) de B-276 es de un factor divergente. También se consigue que las prohibiciones de parejas de la palabra por hasta $n^{1-b}$ polinomios posteriores solo afecten a $o(|V_T|)$ sitios. La cota (1h) se pide **antes** de las exclusiones polinómicas.

**Prueba.** Los costes anteriores para las propias filas seleccionadas dan
$$
       \mathbb E 1_{W_*} D_S Y=(s_S+o(1))\sigma.
$$
Para aclarar la escala, en el coste de $Y<k$ se usan las dos cotas **sin** el factor $2/\beta$, ambas $o(\sigma)$. En $D_S<c_D$ el coste es $\le s_{F_*}/R_0$. Las potencias ahorradas en los demás recortes son $o(\sigma)$. Por el Cauchy de (1c)–(1d), retirando $U_S$ y la diagonal,
$$
            B_1=\mathbb E1_{W_*}Y(Y-1)\ge(1-o(1))\sigma^2.
$$
En $W_*$ puedo reservar probabilidad $a_0(x)=c_Y D_S(x)/Y(x)^2\le1$ y fuera de él pongo cero. Su coste es
$$
 \mathbb E a_0 Y(Y-1)\le \frac{c_Y}{c_D-1}\mathbb E D_S(D_S-1)
                  \le(s_S^2+o(1))\rho<\rho s/2.
$$
La última desigualdad se sigue de $s_S\to\log(369/368)\le1/368$, $s\to\log(502/501)\ge1/502$. Por interpolación lineal de $a_0$ y $1_{W_*}$ tomo $a_0\le a_*\le1_{W_*}$ con
$$
                \mathbb E a_* Y(Y-1)=\min(B_1,\sigma^2)
                                  =(1+o(1))\sigma^2 .
$$

Muestreo cada $r\in F_*$ con probabilidad $\alpha$ y acepto cada sitio de grado exacto dos mediante una moneda de probabilidad $a_*(x)$, todas las decisiones independientes. El tamaño de la palabra es $(1+o(1))\alpha|F_*|$ y la masa $(1+o(1))\gamma$ con probabilidad $1-o(1)$, pues $|F_*|\ge n^{0{,}501}s_{F_*}$. La cuenta ponderada de parejas antes de las monedas tiene media $(1+o(1))n\gamma^2/2$ y varianza acotada por la media más $O((\alpha N)^3)$, como en §1.1. El coste relativo esperado de triples sigue siendo $\le\alpha L$. Dado el muestreo de filas, la varianza por las monedas de sitio es a lo sumo la media condicional de la cuenta de sitios. Por Chebyshev y Markov, el conjunto $V_T$ de sitios aceptados tiene el tamaño anunciado con probabilidad $1-o(1)$.

Para cada $q\in G\setminus F_*$ que cumple (1e) y cualquier opción, el número de sitios de $V_T$ en la fila borrada tiene media al menos
$$
 \frac{\alpha^2}2(1-\alpha)^L
        \sum_{x\in W_*} I_{qz}(x)a_0(x)Y(x)(Y(x)-1)
 \ \ge\ (s_S-o(1))\,\frac{\alpha^2 K_q c_Y}{2}
$$
por $Y\ge\rho^{-9}$ y (1e). Los distintos sitios de una fila de prueba usan primos de $F_*$ disjuntos, por el producto de los módulos, y monedas de sitio distintas. Tras omitir $q>n^b/\ell^3$ de masa $o(1)$, la media es $\gg c_Y \ell^3$. La cota exponencial de §4 para una pérdida relativa $\ell^{-1/2}$ permite sumar sobre todas las opciones. Como $s_{F_*}=o(1)$, se obtiene (1h).

En las prohibiciones de §1.1 se usa ahora $\sum_J \sqrt{|J|}\ll n^{b/2}/\sqrt\ell$ para **bloques diádicos**, por $\pi(X)\ll X/\log X$ y una suma geométrica. Basta tomar $D_*=C_3 n^{b/2}/\sqrt\ell$ con $C_3$ suficientemente grande en la cota de incidencias pequeñas. Así $\alpha D_*=C_3 n^{0{,}002}/\sqrt\ell$ y $n^{1-b}(3\alpha D_*)^2=O(n^b/\ell)=o(n\gamma^2)$. Para las grandes se usa de nuevo $W_*\subseteq\{U_S=1\}$. Se han comprobado las prohibiciones sobre las dos filas de $T$, sin intervención de una tercera.

Para presentar $V_T$ como el conjunto exacto de (3) de B-276, si hay presupuesto de suplemento, basta eliminar de las dos filas correspondientes cada sitio doble rechazado fuera de $H$ que pasaba los cortes de $M$. Esto no convierte en dobles sitios de grado mayor. El coste por fila de $T$ es $\le |T|-1=o(n^{-0{,}100}K_q)$ por la unicidad del encuentro. Ninguna de las filas consultadas en (1h) pierde sitios en esa operación. Con los borrados ya al tope, $V_T$ solo se postula como subconjunto de sitios dobles.

También (1e)–(1h) funcionan con las listas de $S$ solo. No he obtenido con estos cupos los precios (5)–(6), el reparto (8)–(9) ni una familia de palabras disjuntas con los mismos borrados suplementarios. (1h) usa la suma de aciertos de cada opción y no controla cómo se reparten entre las distintas posiciones de $V_T$. La ganancia en la cuota da un ensayo más exigente para la imposibilidad de una sola palabra con las dos condiciones bajas.

## 2. Enunciado que se refuta al adelgazar las franjas

Hay una sucesión $n\to\infty$, $\rho\to0$, $\rho\ge\ell^{-1/100}$, subconjuntos $P_0\subset P$, $S_0\subset S$ y una clase por cada uno de sus primos, con
$$
 s_{P_0}\sim\rho,\qquad s_{S_0}\sim\rho^{12},\qquad
 w_{P_0\cup S_0}\sim w_{P_0}\sim \rho^2/2,\qquad
 \mathcal B_q=\mathcal A_q\quad(q\in Q).
 \tag{2}
$$
Para todo $H\subset I$, $|H|\le n^{0{,}880}$, y todos los $E_{qz}\subset X_{qz}$, $|E_{qz}|\le n^{-0{,}061}K_q$, elegidos incluso después de ver las listas, hay una palabra $T\subset Q$, una opción $y_r\in\mathcal B_r$ por cada $r\in T$, con
$$
 |T|\le\lceil4\alpha N\rceil,\qquad s_T=o(\gamma).
 \tag{3}
$$
Si $D_{T,E}=\sum_{r\in T}1_{X_{r y_r}\setminus E_{r y_r}}$, entonces
$$
 \#\{x\notin H:\ \rho^{-8}\le M(x)\le L,\quad
      D_{T,E}(x)=2,\quad \min(D_{S_0}(x),D_{P_0}(x))\ge\rho^{-8}\}
       \ \ge\ n^{0{,}506-o(1)} .
 \tag{4}
$$
El exponente es máximo hasta $o(1)$ por $\binom{|T|}{2}$ y la unicidad del encuentro. En §6 se cuentan además las desviaciones de la muestra reducida. No se prescriben sublistas ni se calcula $M$ solo con las clases escogidas. Se consigue que **cada primo de $Q$ tenga opciones**, y hasta que $\rho^{-8}\le M(x)\le L$ en **todo** $I$.

**Segunda palabra con las mismas listas.** Los encuentros de (4) proceden de una sola condición lineal. Para poner a prueba la libertad de prohibir condiciones en B-276, exhibo además una palabra distinta $T'$ con los mismos $H,E$, de masa $s_{T'}=(1+o(1))\gamma$, longitud $\le\lceil4\alpha N\rceil$ y una opción de $\mathcal B_q$ por etiqueta. Tras ver la palabra se pueden prohibir hasta $n^{1-b}$ polinomios primitivos irreducibles distintos salvo signo, de grado positivo $\le d_0$ y altura $\le n^{h_0}$, con $d_0,h_0$ fijos de antemano. Siguen quedando al menos
$$
      (1/2-o(1))n\gamma^2
      \tag{4b}
$$
sitios fuera de $H$ de grado exactamente dos en $D_{T',E}$ y con $\rho^{-8}\le M\le L$, sin que en su pareja $q,r$ ocurra $qr\mid f(x)$ para ninguno de los polinomios prohibidos. En (4b) no impongo las cotas inferiores sobre $D_{S_0}$ ni $D_{P_0}$ de (4). Las pruebas de pocas visitas de las dos clases permanecen. La estimación (4b) refuta (24a) al cambiar las hipótesis bajas como en (2), incluso con esta prohibición adicional sobre las parejas.

La primera idea es hacer que muchas parejas se encuentren en productos de primos próximos entre sí, como en B-276 §7.1. La parte nueva es producir las listas **íntegras** mediante muchos centros, garantizando que las opciones adicionales ni falten ni saturen el corte superior en esos productos. Cada centro emplea muy poca masa del total de $P_0$. Las visitas a las demás clases superan el umbral gracias a una pequeña diferencia entre las medias. Se usa una franja aleatoria separada para que esa diferencia decida la prueba de la unión. Los centros adicionales también dan la segunda palabra.

## 3. Separación de una clase por una franja de primos centrados

Presento el argumento para una franja fija $C\subset P$ de exponentes entre $0{,}4995$ y $0{,}4997$, con extremos abiertos a izquierda y cerrados a derecha. En la aplicación tomaré los dos extremos indicados. Sea $A$ un entero con $|A|\le 2n^{1{,}004}$. Para todo $q\in Q$ y todo $z+A\not\equiv0\bmod q$ se cumple
$$
 \#\{p\in C:\ \exists x\in X_{qz},\ p\mid x+A\}
       = (s_C+o(1))K_q.
 \tag{5}
$$
También se cumple después de excluir
$$
 C_{\rm exc}=\{p\in C:\ |jp-X|\le 3K_0
                          \text{ para algún entero }j\ge1\},
          \qquad 0<X\le n^b .
 \tag{6}
$$
Los errores son uniformes en los datos permitidos. El hecho de que $p$ sea primo en (5) requiere una estimación de distribución. La incluyo para no suponer una versión para primos de la cota para enteros.

### 3.1. Inversos de primos

Escribo $e_q(t)=\exp(2\pi i t/q)$ y $\bar m$ para el inverso de $m$ módulo $q$. Para todo primo $q$ grande, $h\not\equiv0\bmod q$ y todo intervalo $J$ de enteros en $[1,q-1]$ se tiene
$$
 \left|\sum_{p\in J,\ p\ {\rm primo}}e_q(h\bar p)\right|\ll q^{0{,}975}.
 \tag{7}
$$

Primero, $\sum_{x\ne0} e_q(u x+v\bar x)\ll q^{3/4}$ para $v\ne0$ en el cuerpo de $q$ elementos. Para $u=0$ la suma vale $-1$. Para $uv\ne0$ depende solo del producto $uv$ por cambio de variable, así que cada valor aparece al menos $q-1$ veces entre las parejas de coeficientes. El cuarto momento sumado en todos los $u,v$ es $q^2$ veces el número de cuaternas de entradas no nulas con la misma suma y la misma suma de inversos por parejas. Con suma no nula queda fijado el producto y hay a lo sumo dos órdenes para la segunda pareja. Si la suma es cero hay $(q-1)^2$ elecciones entre ambas parejas. En total el cuarto momento es $\le 3q^4$. La expansión de la indicadora de un intervalo módulo $q$ tiene suma de módulos de los coeficientes $O(\log q)$, por la suma geométrica y la serie armónica. Se sigue la cota $O(q^{3/4}\log q)$ para la suma de $e_q(v\bar x)$ sobre cualquier intervalo en $[1,q-1]$.

Para el paso bilineal sea $1\le D\le\sqrt q$, y sean $d$ enteros positivos $\le 2D$. El número de cuaternas ordenadas con
$\bar d_1+\bar d_2=\bar d_3+\bar d_4\bmod q$ es
$$
 \ll q^{o(1)}D^2(1+D^{3/2}/\sqrt q).
 \tag{8}
$$
La suma cero no aparece para $q$ grande. Para un valor no nulo de la suma, sea $c$ su inverso. La ecuación para una pareja es $d_1d_2\equiv c(d_1+d_2)\bmod q$. Hay enteros $1\le v\le\lfloor\sqrt{q/D}\rfloor$, $u\equiv vc\bmod q$, $0<|u|\ll\sqrt{qD}$ por el principio del palomar aplicado a los múltiplos de $c$ módulo $q$. Luego
$$
 (v d_1-u)(v d_2-u)=u^2+v j q,\qquad
 |j|\ll D^{3/2}/\sqrt q
$$
por la ecuación $v d_1d_2-u(d_1+d_2)=jq$. La derecha del producto no se anula módulo $q$ y tiene altura polinómica en $q$. Para cada $j$ hay $q^{o(1)}$ posibilidades por divisores, incluyendo los signos. Aquí se usa que $\prod_{p^\nu\parallel m}(\nu+1)\ll_\epsilon m^\epsilon$ para todo $\epsilon>0$. Para $p$ grandes basta $\nu+1\le2^\nu\le p^{\epsilon\nu}$ y cada uno de los demás primos tiene supremo finito del cociente. Contadas las parejas para una suma, (8) resulta fijando la primera pareja libremente.

Para $m\in[M,2M)$ y $d\in[D,2D)$ restringidos a $[1,q-1]$, $D\le M$, $MD\le q$, y coeficientes de módulo $\le q^{o(1)}$, se deduce
$$
 \left|\sum_{m,d} a_m b_d e_q(h\bar m\bar d)\right|
 \le q^{o(1)} M^{3/4}\big(qD^2(1+D^{3/2}/\sqrt q)\big)^{1/4}.
 \tag{9}
$$
Se aplica Hölder en $m$, se completa el cuarto momento a todas las frecuencias $h\bar m$ y se usa (8) por ortogonalidad. Una condición adicional $md\in J$ cuesta solo $O(\log q)$ en la cota. Para un prefijo $md\le Y$ expándase en $d$ la indicadora de $d\le\lfloor Y/m\rfloor$ dentro de $[1,q-1]$. Los coeficientes pueden depender de $m$, pero en cada frecuencia $j$ los domina $O(1/(1+\min(j,q-j)))$. Se absorbe esa frecuencia en $b_d$ y se suman los mayorantes uniformes. Se restan dos prefijos.

Doy los detalles del paso de los enteros a los primos. Uso la identidad de Vaughan bajo la forma siguiente, con $U=V=q^{0{,}110}$, $*$ la convolución de divisores, $\mathbf1$ la función constante uno, $\mu$ la de Möbius, $\Lambda(p^j)=\log p$ en potencias de primos y cero en los demás enteros, y subíndices de restricción del argumento.
$$
 \Lambda=\Lambda_{\le V}
    +\mu_{\le U}*\log
    -\mu_{\le U}*\Lambda_{\le V}*\mathbf1
    +(\mu_{>U}*\mathbf1)*\Lambda_{>V}.
 \tag{10}
$$
Se verifica expandiendo los últimos dos cortes y usando $\mu*\mathbf1=1_{\{1\}}$, $\Lambda*\mathbf1=\log$, ambas identidades por factorización. La primera parte cuesta $O(V\log q)$. En la segunda y la tercera se fija el primer factor o el producto de los dos primeros, de tamaño $\le UV$. El factor restante recorre un intervalo y se usa la suma incompleta anterior, con suma parcial para el logaritmo. El coste es $\le q^{0{,}970+o(1)}$ por divisores. En la última parte se separan ambos factores en intervalos diádicos y se designa $D$ al extremo inferior del más corto en escala. En todo bloque con términos, $D\gg q^{0{,}110}$, $D\le\sqrt q$, $MD\le q$ y los coeficientes cuestan $q^{o(1)}$ por divisores. La cuarta potencia del lado derecho de (9) es
$$
 \ll q^{4+o(1)}(D^{-1}+D^{1/2}/\sqrt q)
    \ll q^{3{,}890+o(1)}.
$$
En total se obtiene $q^{0{,}9725+o(1)}$. Las potencias con $j\ge2$ cuestan $O(\sqrt q\log^2 q)$ y se quita el peso $\log p$ por suma parcial, lo que prueba (7).

Será útil la extensión con módulo primo $p$, $h\not\equiv0\bmod p$ e intervalo $J$ en $[1,p^{1{,}006}]$.
$$
 \left|\sum_{q\in J,\ q\ {\rm primo},\ q\ne p}
                     e_p(h\bar q)\right|\ll p^{0{,}980}.
 \tag{10b}
$$
Se excluyen los múltiplos de $p$ al aplicar (10). En las sumas incompletas de tipo I hay a lo sumo $p^{0{,}006}$ periodos completos de suma $-1$ y dos restos con coste $O(p^{3/4}\log p)$ cada uno. En tipo II, cada variable es $\le p^{1{,}006-0{,}110}<p$, y la menor escala cumple $D\le p^{0{,}503}$. La prueba de (8) sigue siendo válida, pues $4D<p$ y las mismas cotas para $v,u,j$ aún rigen. Para (9) basta $M D\le p^{1{,}006}$, ya que el producto solo interviene al final en la cota. La cuarta potencia es a lo sumo
$$
 p^{4{,}018+o(1)}(D^{-1}+D^{1/2}/\sqrt p)
                \le p^{3{,}908+o(1)} .
$$
Al cuarto de este exponente le sobra un margen fijo respecto a $0{,}980$. Las potencias de orden $\ge2$ y la retirada del logaritmo se tratan como antes.

### 3.2. Contar las clases que dan la separación

La condición de (5) equivale a
$$
 \frac{A+1}{p}\le l\le\frac{A+n}{p},\qquad
 l\equiv(z+A)\bar p\bmod q .
$$
Hay a lo sumo un $l$ por $p$ por $pq>n$. La longitud real del intervalo es $\asymp n/p=o(q)$. Parto $C$ por intervalos de razón $1+n^{-0{,}005}$, a coste $O(n^{0{,}005}\ell)$. Puedo cortar también en los extremos de todos los intervalos de (6), pues $j\ll n^{0{,}0025}$ allí. Su longitud total, contando un entero de margen por intervalo, es $O(K_0\ell)$ y $s_{C_{\rm exc}}\ll n^{-0{,}0015}\ell$.

En cada parte con extremo inferior $R$, cada extremo del intervalo de $l$ varía en $O(n^{0{,}999}/R)$. Tomo intervalos enteros comunes por dentro y por fuera, usando el mínimo y el máximo de cada extremo y redondeando. Sus cardinales son $n/p+O(1+n^{0{,}999}/R)$ para cada $p$ de la parte. La clase de $l$ se prueba mediante Fourier módulo $q$. El término constante da ese cardinal dividido por $q$ por primo y los demás términos cuestan $O(q^{0{,}975}\ell)$ por parte, por (7) y la cota geométrica de §3.1. Los intervalos pueden atravesar el cero módulo $q$. El error total de las frecuencias no constantes es
$$
 O(n^{0{,}005+0{,}502\cdot0{,}975}\ell^2)
      = O(n^{0{,}49445}\ell^2)=o(K_0).
$$
El redondeo y la oscilación de los extremos tienen error relativo $o(1)$ en el término principal. Esto demuestra (5) también con la exclusión (6).

**Consecuencia en las franjas plenas.** Si todos los primos de $C$ menos $o(K_0)$ de ellos toman la clase $-A$, cada opción no centrada visita la unión de $P$ en al menos $(s_C/2-o(1))K_q$ sitios, uniformemente en todas las clases de los demás primos. En efecto $x+A$ no se anula en ella y tiene módulo $\le 3 n^{1{,}004}$, con a lo sumo dos factores de $C$. Quitar un primo pierde a lo sumo un sitio. Así $\mathcal A_q\subseteq\{-A\bmod q\}$ para $n$ grande, $M\le2$ fuera de un posible sitio $-A$, y (24a) se cumple allí incluso sin borrados. En el posible sitio excepcional basta incluirlo en $H$. Esta propiedad también vale si se tolera la excepción estructurada (6). Es una clasificación de todas las opciones. Por sí sola no ataca la pérdida pequeña de $P$, ya que una masa fija de clases con ese centro implica pérdida positiva por la misma cota de dos factores y el recuento de parejas de $C$ fuera del centro.

### 3.3. Qué masa de la franja baja se necesita para sobrevivir al corte de $M$

Para **toda** elección de $P_0\subseteq P$ y sus residuos, en **cada** $x\in I$, se tiene
$$
 \frac{M(x)}N\ge
    1-\frac{(1+O(n^{-0{,}005}))s_{P_0}+n^{-0{,}498}}{\rho}.
 \tag{10c}
$$
En particular, si $s_{P_0}\le (1-\delta)\rho$ para alguna constante $\delta>0$, ningún sitio cumple $M\le L$ para $n$ suficientemente grande. Lo mismo si $s_{P_0}\le\rho(1-n^{-0{,}004})$. La masa $\sim\rho$ de (2) alcanza el primer orden necesario para que (4) pueda siquiera tener un sitio. No se requiere hipótesis sobre $w_{P_0}$ para (10c).

En efecto, sea $a_p$ el residuo de $p\in P_0$. Si $x\equiv a_p\bmod p$, la clase de $x$ en $q$ no toca ese residuo salvo en $x$, por $pq>n$. Si $x\not\equiv a_p\bmod p$, toca el residuo cuando hay un entero $j$ con
$$
     (1-x)/q\le j\le(n-x)/q,\qquad
     j\equiv (a_p-x)\bar q\bmod p.
$$
Hay a lo sumo uno. Afirmo que, **para cada** $p,x,a_p$ de este segundo caso, la suma sobre $q\in Q$ de los indicadores de acierto con pesos $q/n$ vale
$$
                       (1+O(n^{-0{,}005}))N/p .
 \tag{10d}
$$
La estimación (10b) se aplica porque $0{,}4992\cdot1{,}006> b$. Parto $Q$ en intervalos de razón $1+n^{-0{,}005}$. En cada uno sustituyo el peso por sendos extremos y acoto los intervalos de $j$ por dentro y por fuera como en §3.2. Sus longitudes enteras dan el término constante $(1+O(n^{-0{,}005}))/p$ por cada $q$ tras aplicar el peso, pues $n/q\ge K_0$. Para las demás frecuencias, (10b) y la cota geométrica dan un error total
$$
 O(n^{0{,}005+b-1}p^{0{,}980}\ell^2)
  \ll n^{-0{,}003196}\ell^2=o(n^{-0{,}005}N/p)
$$
por $N/p\gg n^{0{,}0022}/\ell$. Se obtiene (10d). Sumando sobre los $p$ y acotando el sitio $x$ por una visita **en la unión** por $q$, la media de $T_q U_{P_0}(x\bmod q)$ es a lo sumo el numerador de (10c). Markov da (10c).

## 4. Fijar una diferencia entre los niveles medios de visitas

Uso $\sum_{n^u<p\le n^v}1/p=\log(v/u)+O(1/\ell)$ para $0<u<v\le1$ fijos y $\#\{p:Y/C_1<p\le Y\}\asymp Y/\log Y$ para alguna constante $C_1>1$. Se pueden obtener como en B-276 §2. La valuación del binomial central da $\sum_{m<p^j\le2m}\log p\le m\log4$, de donde por intervalos diádicos $\sum_{p^j\le t}\log p=O(t)$ y $\pi(t)\ll t/\log t$ separando en $\sqrt t$. En $\log(\lfloor t\rfloor!)$ se cambian los suelos a coste $O(t)$ y las potencias de orden $\ge2$ cuestan $O(t)$ por la convergencia de $\sum_{m\ge2}\log(m)/(m(m-1))$. Por comparación con la integral de $\log x$ se sigue $\sum_{p\le t}\log(p)/p=\log t+O(1)$. La suma parcial da la primera fórmula y la resta en $Y,Y/C_1$ con $C_1$ suficientemente grande da la segunda.

Tomo una sucesión de $n$ en la que
$$
 J=Q\cap[0{,}99n^b,n^b],\qquad |J|\gg n^b/\ell.
$$
Para ello parto $(Y/C_1,Y]$ en un número acotado de intervalos de razón a lo sumo $1{,}005$ y elijo uno de extremo superior $Z$ con $\gg Y/\log Y$ primos. Tomo $n=\lceil Z^{1/b}\rceil$, con $Y\to\infty$ suficientemente separado entre pasos. Por partición de $J$ hay un entero $X\ge0{,}98 n^b$ con
$$
 \mathcal U=J\cap[X,X+K_0/100],\qquad |\mathcal U|\gg K_0/\ell.
$$
Basta usar intervalos enteros de longitud $\lfloor K_0/100\rfloor$. Pongo $A=X^2-\lfloor n/4\rfloor$. Para $u,v\in\mathcal U$ distintos los sitios
$$
 x_{uv}=uv-A\quad\text{pertenecen a } I
 \tag{11}
$$
y son distintos por pareja sin ordenar. En efecto están entre $\lfloor n/4\rfloor$ y $\lfloor n/4\rfloor+2n^b K_0/100+K_0^2/10^4$. Las clases $-A$ de $u,v$ solo se encuentran allí y ninguna otra clase $-A$ de $Q$ contiene ese sitio. Para $q\in\mathcal U$ **toda** su clase centrada satisface $x+A=jq$ con $|j-X|\le3K_0$, por $|x+A-Xq|\le n+XK_0/100$. Por eso ningún primo de $C'=C\setminus C_{\rm exc}$ centrado en $-A$ acierta en la fila. Sigue siendo $s_{C'}$ separado de cero.

Elijo $F\subset(n^{0{,}4992},n^{0{,}4994}]\cap\mathbb P$ como prefijo hasta alcanzar masa $2\ell^{-1/100}$. Por la masa de una franja fija existe eventualmente y el exceso es a lo sumo $n^{-0{,}4992}$. Defino
$$
 \lambda=1-\prod_{p\in F}(1-1/p),\quad
 R=\lceil 2000\ell\rceil,\quad d=n^{-0{,}010},\quad
 \rho=\lambda+(1-\lambda)(R+1/2)d .
 \tag{12}
$$
Así $\rho\sim\lambda\sim s_F\sim2\ell^{-1/100}$. Escribo $A_0=A$ y tomo otros centros enteros $1\le A_i\le n$, $1\le i\le R$, que se fijarán en §5. La clase que representa un centro $A_i$ es siempre $-A_i$.

Parto $C'$ en $R+1$ conjuntos de primos consecutivos dentro de $C'$, $C_0,\ldots,C_R$, cada uno de masa $s_i\sim s_{C'}/(R+1)$, cortando en los umbrales de masa acumulada. El coste de aproximar un umbral es $\le n^{-0{,}4995}$. En cada $C_i$, en una fila con $z+A_i\not\equiv0\bmod q$, la cuenta (5) es $(s_i+o(\ell^{-4}))K_q$, uniformemente. En efecto en §3.2 cada intersección con otra franja solo añade dos extremos al recuento de partes y todos los restos ahorran una potencia, incluido el coste relativo $O(n^{-0{,}001})$ de la oscilación de los extremos reales de $l$. En una fila con $z+A_i\equiv0\bmod q$ y $i\ge1$ no hay ningún acierto de los candidatos $p$ del centro, pues $0<x+A_i\le2n<pq$. Para $i=0$ esa afirmación solo se usará en $q\in\mathcal U$, como se probó tras (11).

Incluyo cada $p\in C_i$ independientemente con probabilidad $\vartheta_i=d/s_i\ll R d$ y uso en él la clase $-A_i$. Sea $C_*$ el conjunto seleccionado. Puedo fijarlo con $s_{C_*}\le4(R+1)d$ y las siguientes cotas para $h_{qz}=|X_{qz}\cap\{U_{C_*}=1\}|$.
$$
 \begin{array}{ll}
 h_{qz}=((R+1)d+o(d))K_q
       &\text{si }z\not\equiv -A_i\bmod q\text{ para todo }0\le i\le R,\\
 h_{qz}\le(R d+o(d))K_q
       &\text{si }z\equiv-A_i\not\equiv-A_0\bmod q\text{ para algún }i\ge1,\\
 h_{qz}\le(R d+o(d))K_q
       &\text{si }z\equiv-A_0\bmod q,\quad q\in\mathcal U.
 \end{array}
 \tag{13}
$$
La cota de masa tiene probabilidad al menos $3/4$ por Markov. En cada caso de (13) el número esperado de **incidencias** tiene el valor o el tope indicado por (5) aplicado por grupo. El error acumulado es $O(R^2d)o(\ell^{-4})=o(d)$ tras dividir por $K_q$. Para pasar a sitios, en un sitio de la fila hay a lo sumo dos candidatos por grupo, por la altura de $x+A_i>0$. Así, al contar como máximo una ocupación por sitio, el coste esperado por sitio es a lo sumo $O(R^4d^2)=o(d)$ por las parejas de candidatos. Además cada primo afecta a un solo sitio a lo sumo. Las indicadoras de ocupación son independientes dentro de esa fila.

Para sumandos independientes en $[0,1]$ de media total $m$ el logaritmo del momento exponencial centrado es $\le m t^2$ para $|t|\le1$, por convexidad, $e^t\le1+t+t^2$ y $\log(1+t')\le t'$ para $t'>-1$. Como $m\le 2(R+1)dK_q$, Markov con $t=\pm1/(4(R+1)\ell)$ da para el error $dK_q/\ell$ una probabilidad a lo sumo $2\exp(-dK_q/(8(R+1)\ell^2))$. Se suma sobre todas las clases. Por eso existe $C_*$ como se afirma, para cualquier elección previa de los centros.

Tomo $P_0=F\cup C_*$. Las clases de $F$ serán independientes y uniformes. En $S$ tomo un prefijo $S_0$ hasta masa $\rho^{12}$, con clases independientes uniformes también. Por el recuento en cada progresión,
$$
 T_q U_{S_0}\le s_{S_0}+|S_0|/K_q=o(\rho^{10})
$$
en todas las clases, por lo que $\mathcal B_q=\mathcal A_q$. Con probabilidad $1-O(n^{-5})$ se tienen simultáneamente las inclusiones
$$
 \begin{split}
 \{-A_i\bmod q:1\le i\le R,\ q\nmid A_i-A_0\}
 &\subseteq\mathcal A_q\subseteq\{-A_i\bmod q:0\le i\le R\}
                                  \quad(q\in Q),\\
 -A_0\bmod q&\in\mathcal A_q \quad(q\in\mathcal U).
 \end{split}
 \tag{14}
$$
En una fila de $K_q+O(1)$ sitios, la media de la ocupación final es $\lambda(K_q+O(1))+(1-\lambda)h_{qz}$. En cada uno de los tres casos de (13) dista del umbral al menos $dK_q/3$ hacia el lado necesario para (14). Al revelar los residuos de $F$ en orden, el incremento de la esperanza condicional es $V-\mathbb E(V\mid\text{pasado})$, donde $0\le V\le1$ mide el aumento frente a omitir el primo actual $p$ y promediar el futuro. La variable $V$ vale cero salvo cuando ese primo toca la fila, de probabilidad $\le(K_q+1)/p$. El incremento tiene valor absoluto $\le1$ y varianza condicional $\le(K_q+1)/p$. Usando $e^t\le1+t+t^2$ para $|t|\le1$ e iterando, el logaritmo del momento centrado se acota por $t^2(K_q+1)s_F$. Con $t=\pm d/10$ las colas por fila son $\le 2\exp(-c_1 d^2 K_0)$ para una constante $c_1>0$. Esto basta para la unión porque $d^2K_0=n^{0{,}478}$.

Con probabilidad $1-O(n^{-0{,}48})$ vale además
$$
                   w_{P_0\cup S_0}\sim w_{P_0}\sim \rho^2/2
 \tag{15}
$$
en el sentido de poder fijar errores relativos deterministas que tienden a cero. La esperanza de $w_F$ es $s_F-\lambda\sim s_F^2/2$ desarrollando el logaritmo del producto y usando $\sum_{p\in F}1/p^2\ll n^{-0{,}4992}$. Cambiar una clase de $F$ altera $w_F$ en $O(1/p)$, por la longitud de las filas. Los incrementos de sus esperanzas condicionales sucesivas están acotados por esas oscilaciones y son ortogonales dos a dos por condicionamiento. La varianza es $O(n^{-0{,}4992})$. Se aplica Chebyshev con error absoluto $\rho^3$. Añadir $C_*$ y $S_0$ aumenta la pérdida en a lo sumo $4(R+1)d+s_{S_0}+(|P|+|S|)/n=o(\rho^2)$. La elección de $\rho$ en (12) fija la construcción de contraste. No representa una tasa para una hipotética casi cobertura.

**Un conjunto de prueba fijado solo por las listas y las bandas bajas.** Defino
$$
 D_{\rm nat}=\{x:\rho^{-8}\le M(x)\le L,\
                         \min(D_{S_0}(x),D_{P_0}(x))\ge\rho^{-8}\},
        \qquad \eta=\ell^{-100}.
$$
Con coste de probabilidad $O(n^{-5})$ adicional en la fijación de las clases, se tiene
$$
        |X_{qz}\cap D_{\rm nat}|\le\eta K_q
                       \qquad(q\in Q,\ 1\le z\le q).
 \tag{15b}
$$
Para ello basta la condición de $S_0$. Con $k=\lceil\rho^{-8}\rceil$ la probabilidad en cada sitio de $D_{S_0}\ge k$ es $\le s_{S_0}^k/k!=o(\eta)$ por las $k$ etiquetas distintas necesarias. Para una fila fija, cambiar una clase de $p\in S_0$ cambia la fracción medida con $K_q$ en a lo sumo $2(1/p+1/K_q)\le4/p$. Por tanto los incrementos de la esperanza condicional al revelar esas clases tienen esas mismas cotas en módulo. Su suma de cotas cuadradas es $\le16n^{-0{,}368}s_{S_0}$. Como en la prueba de (14), por iteración del momento exponencial con parámetro $t=\eta n^{0{,}368}/100$ la probabilidad de superar la media en $\eta/2$ es $\le\exp(-c_2\eta^2 n^{0{,}368})$ para un $c_2>0$. En efecto $4t/p\le 1$. Se suma sobre todas las filas. Así (30) de B-276 vale antes de elegir los borrados y antes de ver ninguna palabra para este conjunto de prueba.

## 5. Multiplicidad en todos los sitios y una reserva para las prohibiciones

Elijo $A_i$, $1\le i\le R$, independientes uniformes en $[1,n]\cap\mathbb Z$. Con probabilidad $1-O(n^{-0{,}45})$ son distintos, no hay tres de ellos congruentes en ningún $q\in Q$ y, simultáneamente para todo $x\in I$,
$$
 \#\{1\le i\le R:\exists q\in Q\setminus J,\ q\mid x+A_i\}
                      \ge 2\lceil\rho^{-8}\rceil+4 .
 \tag{16}
$$
La probabilidad de una igualdad es $O(R^2/n)$ y la de una coincidencia triple es $O(R^3\sum_q q^{-2})\ll R^3 n^{-a}$. Fijado $x$, un índice $i$ contribuye mediante a lo sumo un $q$ porque $x+A_i\le 2n<q r$ para primos altos distintos. Su probabilidad de contribuir es $s+o(1)$ al usar solo $Q\setminus J$, ya que $s_J=O(1/\ell)$ y el redondeo cuesta $O(N/n)$. Se suman $R$ indicadoras independientes. Para un total $Z$, aplicando Markov a $e^{-Z}$ el coste de no llegar al umbral es
$$
 \le \exp\big(2\lceil\rho^{-8}\rceil+4
                   -(1-e^{-1})R(s+o(1))\big)\le n^{-1{,}9}
$$
para $n$ grande, pues $\log(b/a)\ge1/502$, $1-e^{-1}>1/2$ y $\rho^{-8}=o(\ell)$. Esto basta incluso tras la unión en $x$.

**Lectura de (14).** Para cada $q$ se omiten de la lista inferior de (14) como máximo dos índices por $q\mid A_i-A_0$. De modo que $G=Q$. En un sitio $x$, a lo sumo dos primos altos dividen $x+A_0\le3n^{1{,}004}$, pues $3a>1{,}004$. Suprimir esos primos de (16) cuesta como máximo cuatro índices. Cada primo restante aparece a lo sumo dos veces. Por (14) y (16)
$$
             \rho^{-8}\le M(x)\le R+2\le L\qquad (x\in I).
$$
Para la cota superior cada centro de índice positivo explica a lo sumo un primo por sitio y el centro $A_0$ a lo sumo dos. En la cota inferior solo se necesitan primos de $Q\setminus J$. Si se pintan de verde los de ese conjunto, todo sitio tiene al menos $\rho^{-8}$ primos verdes con alguna opción que lo visita. Todos los conteos de $M$ usan las listas completas aunque se desconozca si en los otros $q$ el residuo $-A_0$ pasa el umbral.

**Reserva independiente de las clases bajas.** Tomo $Y=n^b/\ell^2$ y $\mathcal W=Q\cap(Y/C_1,Y]$, con $C_1$ de §4. Hay $\asymp Y/\ell$ primos y $s_{\mathcal W}\asymp1/\ell$. Los reparto en $R$ grupos de cardinales que difieren a lo sumo en uno, antes de elegir los centros. Un primo en el grupo $i$ utiliza $-A_i$. La masa de cada grupo es $O(s_{\mathcal W}/R)$. Hay una elección de centros como en (16), sin igualdades ni coincidencias triples, en la que el número de sitios de exactamente dos filas de la reserva es al menos
$$
             (1-o(1))\, n s_{\mathcal W}^2/2 .
 \tag{17}
$$
En efecto, para cada $x$ un grupo aporta a lo sumo una fila y lo hace con probabilidad $p_i$ igual a la masa de su grupo más $O(|\mathcal W_i|/n)$, donde $\mathcal W_i$ denota el grupo. Entonces $\sum p_i=(1+o(1))s_{\mathcal W}$ y $\max p_i=O(s_{\mathcal W}/R)$. Por independencia entre grupos la probabilidad de dos aciertos es al menos
$(1-\sum p_i)((\sum p_i)^2-\sum p_i^2)/2$. Se suman en $x$ las probabilidades. Eliminar las realizaciones excepcionales de (16) y las dos coincidencias descartadas cuesta $O(n^{0{,}55})$ en la esperanza, lo cual prueba (17).

Fijo esos centros antes de la selección de $C_*$ y las clases de $F,S_0$. Elimino de la reserva los primos que dividen alguna diferencia de centros, incluido $A_0$. Son $O(R^2)$ primos, por el tamaño de las diferencias no nulas. Quitando también de la cuenta **todos** los sitios que tocaban, el coste es $O(R^2(n^{1-a}+1))=o(n s_{\mathcal W}^2)$. Para los restantes primos la opción escogida pertenece a $\mathcal B_q$ en toda realización de (14).

**Terminar la elección de las franjas inferiores.** Fijo $C_*$ como en (13), y sorteo $F,S_0$ como en §4. Para cada $x=x_{uv}$ de (11), con $k=\lceil\rho^{-8}\rceil$, se tiene $D_F(x)=D_{S_0}(x)=k$ con probabilidad $\ge n^{-o(1)}$. Para una de las familias $B$ la probabilidad de $k$ aciertos es
$$
 \left(\prod_{p\in B}(1-1/p)\right)
       \frac{(\sum_{p\in B}1/(p-1))^k}{k!}(1+o(1)).
$$
Tras ordenar las etiquetas la corrección es la probabilidad de no repetir ninguna en $k$ elecciones con pesos proporcionales a $1/(p-1)$. La probabilidad de repetir es $O(k^2/(s_B\min B))=o(1)$. La pérdida logarítmica es $O(k\log\ell)=o(\ell)$. Las dos familias son independientes. La cota sigue valiendo al pedir también (14), (15) y (15b), cuyos costes tienen ahorro de potencia. Por linealidad de la esperanza puedo fijar una elección con (2), (14), (15b) y al menos $n^{0{,}996-o(1)}$ parejas de $\mathcal U$ que pasan los dos grados de (4) en su sitio. No se requiere independencia entre parejas de productos.

## 6. Borrados, palabra corta y desviación en todas las clases de prueba

Considero el grafo de las parejas del final del §5. Cada pareja tiene un sitio distinto por (11). Después de ver las listas, se pueden dar todos los borrados admitidos en §2. Se pierden a lo sumo
$$
 |H|+\sum_{q\in\mathcal U}|E_{q,-A\bmod q}|
        \ll n^{0{,}880}+n^{0{,}498+0{,}498-0{,}061}
        =o(n^{0{,}996-o(1)})
$$
aristas, donde el último pequeño orden se interpreta frente al número de parejas obtenido. Elijo $m=\lfloor\alpha N/\ell\rfloor=n^{0{,}253-o(1)}$ primos de $\mathcal U$ al azar sin reemplazo. Cada arista sobrevive con probabilidad $m(m-1)/(|\mathcal U|(|\mathcal U|-1))$. Así se pueden fijar $T$ con al menos $n^{0{,}506-o(1)}$ aristas supervivientes y $y_q=-A\bmod q$ para $q\in T$. La masa es $\le m/(0{,}99n^b)\ll\alpha/\ell^2=o(\gamma)$. El producto solo lo visitan entre las clases elegidas los dos extremos. Esto prueba (3)–(4) con los borrados anteriores, sin usar ningún suplemento.

### 6.1. El paso de (31)–(33) de B-276

Fijo $D_0$ como el conjunto de sitios de todas las aristas supervivientes de $T$, antes de dar colores. Toda fila $X_{qz}$ recibe a lo sumo $m$ de estos sitios. Si es una de las $m$ elegidas solo recibe los de sus propias aristas. Si es otra, se cruza a lo sumo una vez con cada una de las filas elegidas de primo diferente y nunca con otra clase del mismo primo. En particular vale (30) de B-276 con $\eta=\ell^{-100}$, ahora por una razón determinista. Además $D_0\subseteq\{U_{S_0}=U_{P_0}=1,\ \rho^{-8}\le M\le L\}$.

Coloreo $T$ en rojo y azul de modo que como mínimo la mitad de sus aristas sean bicolores, lo que es posible por esperanza. Sea $R$ la parte roja, usando aquí esta letra para un conjunto en vez del número de centros, y $b_q$ el número de vecinos rojos del azul $q$. Agrupo los $b_q>0$ en intervalos diádicos $[D,2D)$. Hay una celda con $\ge n^{0{,}506-o(1)}$ aristas por haber $O(\ell)$ celdas. Como $b_q\le m$ y hay a lo sumo $m$ azules, se tiene $D=n^{0{,}253+o(1)}$ y una familia azul $B$ de cardinal $n^{0{,}253-o(1)}$ en la celda. Todos están en un mismo intervalo $(U,2U]$ con $U=n^b/2$. Se cumplen las desigualdades de (31) de B-276 para $C_1=1$, ya que $D\le m\le\gamma n^b$ y
$$
 \gamma n/(4U\ell^6)=n^{0{,}249+o(1)},\qquad
 h=\left\lceil n\gamma^2/(D\ell^7)\right\rceil=n^{0{,}249+o(1)}<|B|.
$$
Muestreo cada rojo con probabilidad
$$
 p_0=\frac{\gamma n}{n^b D\ell^{14}}=n^{-0{,}004+o(1)} .
$$
Por la cola exponencial de §4 para cada binomial de vecinos, con $p_0 D=n^{0{,}249+o(1)}$, se conservan simultáneamente al menos $p_0 D/2$ vecinos en cada azul de $B$ salvo probabilidad $o(1)$. Por Markov se puede fijar una muestra $R'$ de masa $\le4p_0\gamma$ y longitud $\le4p_0\gamma n^b$, con esa propiedad. La función
$$
 f=1_{D_0}\sum_{r\in R'}1_{X_{r y_r}\setminus E_{r y_r}}
$$
cumple $0\le f\le2$, $\mathbb E f\le m |R'|/n\le n^{-0{,}498+o(1)}$ y $\mathbb E f^2\le2\mathbb E f$. En particular satisface (32) de B-276, aun con $\eta=\ell^{-100}$. Cada azul de $B$ conserva una opción de $\mathcal B_q$ que da al menos $p_0D/2$ aciertos de $f$ tras el borrado de la fila azul.

Para contrastar con el promedio sobre todos los residuos, recuerdo la criba aditiva. Para cualquier función $g$ en $I$ se tiene
$$
 \sum_{q\in Q}\frac1q\sum_{z=1}^q
      |T_qg(z)-\mathbb E g|^2
       \le(n^{2b-1}+13)\mathbb E|g|^2.
 \tag{18}
$$
Las fracciones $j/q$ con $1\le j<q$ se separan en la circunferencia por al menos $n^{-2b}$. Para $F(t)=\sum_{x\in I} g(x)\exp(2\pi i x t)$ se domina cada valor de $|F|^2$ en esas fracciones por su media en el arco centrado de longitud $n^{-2b}$ más la integral allí de $2|FF'|$. Sumando y aplicando Cauchy y Parseval se obtiene $(n^{2b}+4\pi n)\sum |g|^2$. Basta dividir por $n^2$ y aplicar Parseval en las clases de cada primo.

Con $t=p_0DU/(4n)=n^{-0{,}249+o(1)}$, se tiene $\mathbb E f=o(t)$. La desviación que autoriza (18) es
$$
 \begin{split}
 \mu&=\sum_{q\in Q\cap(U,2U]}\frac1q
          \#\{z:T_q f(z)-\mathbb E f\ge t\}
         \le(n^{0{,}004}+13)\mathbb E f^2/t^2
         \le n^{0{,}004+o(1)},\\
 \#\{q\in Q\cap(U,2U]:\
      &\exists z\in\mathcal B_q,\quad
      K_q^{-1}\sum_{x\in X_{qz}\setminus E_{qz}} f(x)-\mathbb E f\ge t\}
         \ \ge |B|\ge n^{0{,}253-o(1)} .
 \end{split}
 \tag{19}
$$
Para la segunda línea basta $K_q\le n/U$ y el umbral $p_0D/2$. Aquí $\mu>0$ porque la primera prueba sin borrar incluye las clases exitosas de la segunda. Así $\mu=o(h)$, pero hay muchas más de $h$ etiquetas azules que admiten la desviación. La razón de los dos recuentos en el sentido de máximo sobre media es al menos $n^{0{,}249-o(1)}$. Incluso multiplicar el promedio por $L=n^{0{,}064}$ sigue sin justificar la transferencia. La clase que se usa en cada extremo está fijada para todas sus apariciones.

**La misma prueba sobre todo $D_{\rm nat}$, sin recortar por la palabra.** El conjunto $D_0\subseteq D_{\rm nat}$ usado para (19) dependía del testigo $T$. La objeción al paso de la media al máximo persiste fijando el conjunto solo por los datos de las listas y las bandas bajas, incluso antes de dar $H,E$. Sea
$$
     f_{\rm nat}=1_{D_{\rm nat}}\sum_{r\in R'}1_{X_{r y_r}}.
$$
Esta función domina a $f$ y, al igual que la suma de las filas de cualquier subfamilia de $\mathcal U$ centradas en $-A_0$, vale a lo sumo dos por la altura de $x+A_0$. Por (15b) su media es $\le4\eta p_0\gamma=o(t)$ y su segundo momento a lo sumo dos veces esa media. Las mismas opciones azules de (19) conservan la desviación $t$, pues dan al menos $p_0 D/2$ aciertos y $K_q\le n/U$. Se pueden borrar las incidencias de $E$ en las rojas también. Para la media de desviaciones $\mu_{\rm nat}$ definida como $\mu$ en (19) con esta función, por (18) y $t=\gamma/(8\ell^{14})$ se tiene
$$
 \mu_{\rm nat}\ll n^{0{,}004}\eta p_0\gamma/t^2
       \ll \eta\, n^b\ell^{14}/D,\qquad
 \frac{\mu_{\rm nat}}{h}\ll\frac{\eta\ell^{21}}{\rho s}=o(1).
 \tag{19b}
$$
La razón del máximo por etiqueta frente a la media es ahora al menos $n^{0{,}004-o(1)}$. Las dos variantes usan (30) en un conjunto que recibe muchas ofertas verdes. No se supone que el conjunto de todos los sitios que reciben muchas ofertas verdes cumpla (30). En las listas construidas este último conjunto sería todo $I$. Tampoco se ha impuesto la independencia de los azules respecto de las listas que usó B-276 para su modelo aleatorio. Lo refutado es la transferencia determinista bajo los recortes y las restricciones especificadas aquí.

### 6.2. Una palabra a prueba de las prohibiciones de parejas

Vuelvo a (17) con los mismos $H,E$. Escribo $\mathcal W^*$ para la reserva tras quitar los primos de las diferencias entre centros. Su masa $s_*=s_{\mathcal W^*}$ es $(1+o(1))s_{\mathcal W}$. Al contar solo los sitios de grado dos de (17) ya libres de los primos quitados, la pérdida por los borrados es a lo sumo
$$
 |H|+\sum_{q\in\mathcal W^*}|E_{q,-A_{i(q)}\bmod q}|
        \le n^{0{,}880}+n^{-0{,}061}ns_*=o(ns_*^2),
$$
con $i(q)$ el grupo de $q$. Queda un grafo simple sobre $\mathcal W^*$ con al menos $(1-o(1))n s_*^2/2$ aristas. La simplicidad se sigue de $qr>n$.

Retengo independientemente cada vértice con probabilidad $t=\gamma/s_*\in(0,1)$ y llamo $T'$ al conjunto resultante. La masa tiene media $\gamma$ y varianza $\le n^{-a}\gamma=o(\gamma^2)$. El número de aristas retenidas tiene media al menos $(1-o(1))n\gamma^2/2$ y varianza
$$
 O((t|\mathcal W|)^2+(t|\mathcal W|)^3)
          \le n^{0{,}759+o(1)}=o((n\gamma^2)^2).
$$
En efecto, las aristas con extremos disjuntos son independientes, y cada pareja distinta con extremo común exige retener tres vértices. Como $t|\mathcal W|\ll\gamma Y$, basta $3(b-0{,}249)<2b$. Por Chebyshev se pueden conseguir simultáneamente $s_{T'}=(1+o(1))\gamma$ y al menos $(1-o(1))n\gamma^2/2$ aristas. Se tiene $|T'|\le Ys_{T'}\le4\alpha N$ por $Y=n^b/\ell^2$. Cada sitio de esas aristas tiene grado exactamente dos también tras los borrados, porque ya era de grado dos en la reserva inicial. Satisface los dos cortes de $M$ por §5.

Para cualquier polinomio permitido $f$, una arista en $x$ con extremo $q$ puede tener $q\mid f(x)$ solo cuando $q\mid f(-A_{i(q)})$. Si $f(-A_i)=0$ para un centro de la reserva, por irreducibilidad y primitividad $f=\pm(X+A_i)$. Ningún primo de otro grupo puede entonces servir, al haber quitado los primos de las diferencias. Y dos del mismo grupo no se cruzan, pues $0<x+A_i\le 2n<q r$. Si todos los $f(-A_i)$ son no nulos, cada entero tiene módulo $\le(d_0+1)n^{h_0+d_0}$ y por grupo sirven a lo sumo $O_{d_0,h_0}(1)$ primos. Las aristas afectadas por un polinomio son $O_{d_0,h_0}(R^2)$. Así se pierden por toda lista, aun posterior,
$$
        O_{d_0,h_0}(n^{1-b}R^2)=o(n\gamma^2).
$$
Esto prueba (4b). El argumento vale para todas las prohibiciones sobre **los dos** extremos. No se ha producido una tercera fila que satisfaga la condición adicional de B-276 §5.

## 7. Alcance y siguiente ensayo

La primera inferencia inválida sería invocar la pequeña media $\mu$ de (33) de B-276 para acotar cuántos primos tienen **alguna** opción genuina que pase el umbral, usando solo la reducción roja, la condición de visitas en las dos clases, el control de las visitas a $D_0$, (32) y los cortes de $M$. El §6 cumple todas estas pruebas incluso con dos grados altos en los sitios y con las listas completas de (1). El ejemplo de B-276 §7.2 no permitía esta falsación porque usaba sublistas impuestas y excedía la masa. Aquí no se exige $M\le2\ell$ en todo el intervalo, hipótesis propia de aquel modelo aleatorio que allí se usó para obtener (32). La propia (32) se cumple aquí con $f\le2$.

En (4) las dos clases de cada encuentro tienen raíz común en $X+A_0$. Una prohibición basta para descartarlas de la versión con pagos. En (4b) las prohibiciones sobre las dos clases no bastan. En ambos ejemplos $G=Q$. El valor de $\rho$ que nació de la pérdida en §1 no se puede sustituir por (12) en la aplicación al #688.

### 7.1. Dónde el pago simultáneo detecta las dos palabras

La segunda entrada de (7) de B-276, exigida **en toda opción** de cada primo bueno, falla para cualquier palabra en las listas de (2). En efecto, por (14) y la ausencia de tres centros pequeños congruentes hay al menos $(R-2)/2$ opciones distintas en cada $q$. En un conjunto $V$ no vacío el número de aciertos de todas las opciones sumadas se acota superiormente por $(R+2)|V|$ por el corte de §5, aun sin borrados. Si se alcanzase esa entrada en cada opción, salvo primos de masa $o(1)$, se necesitaría al menos
$$
           \frac{(R-2)|V|}{512\rho^4}(s-o(1))
$$
aciertos, lo que excede la cota. Se está usando aquí la parte de (6) sin prohibiciones de B-276. La suma sobre **una única** opción por primo del segundo enunciado de B-276 no da este argumento. La elección de pocas opciones después de construir las listas puede cambiar esta prueba. La falta de la masa fija $s_S$ en (2) explica por qué no se deduce el reparto simultáneo del antecedente de §1.

La ley de §1.1 detecta el problema incluso sin elegir la palabra. Con probabilidades uniformes en las listas de (2), para todo prefijo y todos los borrados se cumple $Z(x)\le 2M(x)/(R-2)\le 2(R+2)/(R-2)$. Por tanto $W$ de (1a) es vacío y (1d) falla por completo. Así queda separado lo que desmienten los dos ejemplos de lo que se exigiría a un contraejemplo a la necesidad de bandas plenas.

### 7.2. Una obstrucción en la banda plena que solo usa $P$

La suma dual de §3.3 también limita las familias de centros sin imponer condiciones sobre $S$. Doy la versión que tolera dependencias periódicas y cambios en el orden de los primos. Fijo un entero $1\le t\le n^{0{,}0025}$. En cada clase módulo $t$ ordeno los primos de $Q$ y divido el orden en tramos consecutivos, en total $J$ tramos sumando todas las clases. Asigno a cada tramo un centro entero $A$, $|A|\le2n^{1{,}004}$, con $m$ valores distintos entre todos los tramos. Denoto por $A(q)$ el centro de $q$. Para $P_0=P$ y $w=w_P$ vale
$$
 \begin{split}
 \sum_{\substack{q\in Q:\\ -A(q)\bmod q\notin\mathcal A_q}}\frac1q
 \ \ge\ &
   (s_P-\rho-O(\sqrt w+n^{-0{,}0002}))s -2m w\\
 &-O\left(t^2 n^{-0{,}005396}\ell^2
             +t J n^{-0{,}010396}\ell\right).
 \end{split}
 \tag{20}
$$
En particular, con $tJ\le n^{0{,}010}$ y $m w=o(1)$ la masa rechazada es $\ge s_P s-o(1)$, **separada de cero**. Se pueden usar todos los primos con $t=1$. Si la descripción solo rige en una familia de masa $s-o(1)$, se rellenan los huecos por el centro vecino dentro de su clase módulo $t$, completando las clases vacías con un centro cualquiera ya usado y añadiendo a lo sumo $t$ tramos. Las constantes en (20) son absolutas.

**Prueba.** Para un centro fijo pongo $P_A=\{p\in P:a_p\equiv-A\bmod p\}$. Fuera de $-A$ el grado de esos primos es $\le2$ por la altura. La media del segundo factorial, evaluada por el resto chino, satisface
$$
 s_{P_A}^2\le2w+O(n^{-0{,}0004})
$$
al cobrar el posible centro dentro de $I$ por $|P|^2/n$, y reponer la diagonal de las masas recíprocas. En cada tramo considero solo las incidencias de $P\setminus P_A$. En $-A$ no hay tales incidencias. En cualquier otro $x$, como $|x+A|\le 3 n^{1{,}004}$, a lo sumo dos primos altos con el mismo centro tienen $x$ en su clase. Al sustituir el grado parcial en todas esas filas por la unión plena $U_P$, la pérdida en la suma ponderada por $1/q$ de los $T_q$ es pues $\le 2mw$. Se ha usado $1/(q K_q)=1/n$.

Para contar esas incidencias parciales, la extensión (10b) a los primos de una clase módulo $t$ cuesta un factor $O(t)$. En efecto, $p>t$ y solo interesa una clase coprima con $t$. En tipo I de (10), fijado un primer factor coprimo, el otro recorre una progresión de paso $t$. Escribiendo ese factor como $t k+r$, su inverso módulo $p$ es $\bar t\,\overline{k+r\bar t}$. Se usa la misma suma incompleta y se omiten los múltiplos de $p$. En tipo II se fija la clase del primer factor módulo $t$, lo que fija la del segundo. Se aplican las mismas cotas bilineales a coeficientes con esas restricciones y se suman a lo sumo $t$ casos. El resto de (10b) no aumenta.

Para $p\notin P_A$ uso ahora $x=-A$ en la fórmula de $j$ de §3.3. La longitud del intervalo es aún menor que $p$ aunque $x$ esté fuera de $I$. Parto en razones $1+n^{-0{,}005}$, añadiendo también los cortes de los tramos en cada clase módulo $t$. En total son $O(t n^{0{,}005}\ell+J)$ partes. En cada parte el centro es fijo y la oscilación de los extremos reales de $j$ es $O(n^{-0{,}001} n/q)$, ya que el desplazamiento puede ser ahora de orden $n^{1{,}004}$. La contribución del término constante, con el peso $1/n$ por incidencia, es $(1+O(n^{-0{,}001}))/(q p)$ por pareja $q,p$ de la parte. La de los términos no constantes, sumando en todas las partes y todos los $p$, tiene cota
$$
 \ll (t n^{0{,}005}\ell+J)
        t n^{(1+0{,}980)0{,}4998-1}\ell
   = (t n^{0{,}005}\ell+J)t n^{-0{,}010396}\ell .
$$
Al sumar queda la primera línea de (20) sin $-\rho s$, salvo esos errores, como cota inferior de la suma de visitas a $U_P$ ponderada por $1/q$. Los términos admitidos por la lista tienen $T_q U_P\le\rho$ y todos tienen $T_q U_P\le1+1/K_0$. Esto da (20) absorbiendo el redondeo en el error.

En particular, **cada** centro aislado del tipo permitido falta en una masa $\ge s_Ps-o(1)$ de las listas cuando $w_P\to0$, aplicando (20) con $m=J=t=1$. Se puede promediar esta conclusión sobre una familia arbitraria de centros con pesos positivos de suma uno. No se requiere que el producto del número de centros por $w_P$ tienda a cero en esta última media. Se descarta así en bandas plenas el patrón de (14) aun para un centro pequeño fijo de entre los $R$ de cada $n$, puesto que solo podría faltar allí en los primos que dividen $A_i-A_0$, de masa $o(1)$. La estimación de centros de B-268 §2.2 da un control distinto sobre $\mathcal B_q$ usando $S$. Aquí se controla directamente $\mathcal A_q$ y se admiten cambios del centro por tramos.

### 7.3. Primer término pendiente

Para continuar con las listas plenas empezaría por la ley uniforme de §1.1. En el prefijo, ordenaría por cardinal de lista y separaría bloques diádicos de primos y de cardinales. Para un sitio con $Z\ge\rho^{-9}$, las clases incidentes en un bloque de cardinal $m$ aportan a $Z$ a lo sumo su número dividido por $m$. El primer recuento por ensayar en una fila azul sería el de sitios donde se dan **a la vez** la condición de $D_S$, el corte de $M$ y muchas etiquetas incidentes en el bloque después de dividir por $m$. A diferencia del ensayo original, se pueden revelar los bloques que no contienen al azul antes de fijar su opción en la muestra, y se mide el promedio en su propia lista. En el ejemplo de (2) esa división ya vacía $W$. Queda por controlar la concentración de las etiquetas cuando muchas listas tienen pocas opciones.

(20) tiene dos costes distintos. Si se permite un centro nuevo por primo, ninguno de los dos da la obstrucción necesaria para (24a). El primer ensayo siguiente que propongo es mantener el componente $D_P-U_P$ con su coste por **sitio**, y descomponer los primos compatibles con un centro según el exceso de incidencias que se concentra en ellos. Para empezar, fijaría $A$ y en §7.2 estudiaría el segundo momento en $q$ de
$$
 B_A(q)=\#\{p\in P\setminus P_A:
       \exists j,\ (1+A)/q\le j\le(n+A)/q,\
                        jq\equiv a_p+A\bmod p\}.
$$
El primer momento ponderado ya es uniforme en $A$. Un segundo momento con desviación cuadrática media $o(1)$ para $B_A(q)/K_q$ en el peso $1/q$ daría, tras cobrar $2w_P$, masa $o(1)$ de las clases admitidas con cada centro en $\mathcal A_q$, usando exclusivamente $P$. Al expandir aparecen dos módulos $p,r$ y una congruencia sobre $q$ de módulo $pr$ de orden cercano a $n$. El paso que hizo posible (10b), completar una suma de inversos a escala comparable a la variable prima, deja de estar disponible. Probaría primero la contribución de los pares para los cuales los dos residuos en la nueva congruencia provienen de un mismo entero de módulo $\le n^{0{,}4}$. Fuera de esa subfamilia no tengo una estimación del término mixto. Ni siquiera el segundo momento por centro bastaría para la elección irrestricta $A(q)$.

## 8. Fuentes, comprobaciones y relevo

Ficha B-280, reserva `bbc95a85721a206a8a7c893c84d6300e4e6dcfacc080644eb8f0728c99592b92`. Las versiones del encabezado son las de la copia de trabajo. Contrasté también `main` en `ab7a7d4994a955e119044b0f26e98218b149996c`, versiones 100/13/194. Cambiaron estado y catálogo desde la copia. No cambiaron las fuentes matemáticas citadas, sus controles ni el resumen del cuello de botella. No hice integración ni cambios de catálogo.

Leí las instrucciones de la copia, el procedimiento, el estado, el resumen, la ficha, los relevos pertinentes y las fuentes de la ficha. Para los antecedentes históricos consulté parcialmente el diario, el registro de intentos y `concentracion/ronda3/treinta.md`. Para B-261 usé el alcance como contexto, sin invocar su demostración. Las premisas pendientes de revisión de B-276 y de sus antecedentes que uso en §1.1–1.3 se vuelven a justificar aquí, salvo el lema truncado (1) de B-253, ya revisado, del que consulté la prueba, la precisión de alcance y el dictamen. No tomo (24a) como demostrado ni presupongo la validez de la reducción por programas lineales de B-271. Para (7)–(10b) se incluyen las pruebas de las estimaciones y de la identidad de Vaughan. No se consultaron servicios externos.

Huellas SHA-256 de las fuentes directas en la copia

```text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
d5ba6d2e038cdd6253ddabbf02b3337b239639c1c8f3398464e341fff463c3c1  research/packets/muestra_comun/informe.md
d4cf918adff7de16d4c12544fc0793f8e22c27e2a797ac5a10764497da460072  research/packets/vecinos_altos/informe.md
dff492e3b4f02d6d8c24541c4175d200f35cfed3e834b2485460f49cb17c12eb  research/packets/rectas_altas/informe.md
02d22488d9f26df6fe6e29a51b40106163c379c8d85ffa7497eb2e62d65c3f7c  research/packets/momento_filas/informe.md
affdf9b47e278d3a0dab5620ad07c536365b2520275be3ce0a8a74f7efbcff14  research/packets/proceso_colores/alcance.md
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334  research/reviews/lectura_copias/informe.md
71c594da574b753bdccb0fac4c0d92a70f700d293af5ba698b05cbceee86c42c  research/packets/ofertas_reales/verificar.py
```

**Control local exacto.** Linux x86_64, Python 3.12.14, Git 2.56.1, sin dependencias de terceros. Ejecuté los cuatro modos siguientes para cada archivo `f` de la tabla, con `PYTHONDONTWRITEBYTECODE=1`, límite por invocación de 8 segundos y `RLIMIT_AS` de 2 000 000 000 bytes. Comparé salida estándar byte a byte entre ambos modos del intérprete y exigí error estándar vacío, prefijos `CONTROL_OK` y `VIOLATION:` y códigos 0 y 10 respectivamente.

```sh
python3 "$f"
python3 "$f" --self-test
python3 -O "$f"
python3 -O "$f" --self-test
```

Cada nombre, salvo el último, corresponde a `research/packets/NOMBRE/verificar.py`. La última fila usa `research/reviews/lectura_copias/control.py`. Anoto los primeros 16 dígitos hexadecimales del SHA-256 de la salida de cada modo.

| Control | Normal | Negativo |
|---|---|---|
| muestra_comun | `3f3fa5ab38abc546` | `9c070db951e07562` |
| vecinos_altos | `b724c39d0b41a9df` | `756ac80605335996` |
| rectas_altas | `77da50b8988e11fb` | `105ebb75537f209b` |
| momento_filas | `87abd70c3645aec0` | `8aea3e170c58ef66` |
| proceso_colores | `1c3b147e3bcb0db9` | `dc5457a945c4c0da` |
| copias_filas | `1254aac3751c27b0` | `227bf642a4298f74` |
| ofertas_reales | `8f3bf92667f8b441` | `6fecfd4ec61d79c2` |
| lectura_copias | `73cd97886c681e71` | `424d98d535cb5934` |

Los 32 modos se comportaron como se esperaba. El mayor tiempo de la serie fue inferior a 2,5 s. Los cuatro modos propios tardaron aproximadamente 0,644, 0,041, 0,694 y 0,078 s. Salidas de los dos modos propios

```text
CONTROL_OK grupos (127, 4760, 902185133) reserva (9, 256, 9, '7/9', '92/81') inversos (101646, 5084, 19402, 4018) convolución (3456, (196, 12600, 9731, 2811)) centros (23510, 2169, 12, 5376) listas (403824, 25872, 96, 9472, 15, 14, 1365, 4, '6656051372961246/1132555580906002709') ley (243, 3, '464/17787', '190359919/8120352471') intercambios (144, 13, 26, 468, 247, 456) monedas ((3, 4), '31/103', '59108049/106090000000') potencias (252000, 501500, 970000, 972500, 494450, 977000, 10396, -3196, 478000, 253000, 249000, -4000, 249000, -498000, 4000, 249000)
VIOLATION: centros independientes 1 1709748099814992/67675234241018881 5905940/260144641
```

El negativo sustituye el centro común de cada grupo por centros independientes por primo, lo que cambia la probabilidad de dos aciertos ya en el primer sitio. El control de grupos enumera centros y compara el polinomio de probabilidades. El de reserva examina las 256 subpalabras y el coste de prohibiciones lineales, incluyendo el sitio final. El de inversos comprueba identidades de momentos y de divisores, y el de Vaughan comprueba por separado los coeficientes de cada $\log p$. El de centros compara las dos parametrizaciones y la suma de pérdidas por tramos. El de listas recalcula la unión, las clases completas y los cortes, los borrados y los recuentos en (19) a escala finita. El de la ley enumera 243 palabras con pesos racionales. El de intercambios comprueba los 468 cambios en los 26 máximos, incluidos cambios de la propia clase y filas que se cruzan. El de monedas contrasta por enumeración la interpolación y la independencia en dos sitios de una fila. Las potencias se comparan como enteros en millonésimas.

En el desarrollo una primera prueba de inversión carecía de un cociente cero, detectado por el control de borde. Añadí $A=-1$. La primera instancia de la ley no tenía ningún sitio triple útil y por eso la eliminación de triples no se ensayaba. La sustituí por clases con centros en 72 y 111, manteniendo el requisito de desigualdad estricta. Estos ensayos verifican pasos finitos, no los límites asintóticos ni la validez de las premisas abiertas.

```sh
git diff --check
git diff --no-index --check /dev/null research/packets/ofertas_reales/informe.md
git diff --no-index --check /dev/null research/packets/ofertas_reales/verificar.py
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/ofertas_reales --allow-no-receipt --strict-warnings
```

Los controles de espacios no dieron diagnósticos. En los dos archivos sin seguimiento, el código 1 de `--no-index` corresponde a la diferencia frente al archivo vacío. Pasaron el control público y la compuerta local, esta última sin avisos, errores ni recibo. No se ejecutó Lean. Se trata de prueba escrita de autor y comprobaciones de cálculo. La revisión matemática independiente queda pendiente. El primer término sin resolver y los ensayos siguientes se describen en §7.3.
