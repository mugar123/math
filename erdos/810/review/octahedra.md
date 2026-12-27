# Revisión independiente de los octaedros ordinarios y el problema 810

27 de diciembre de 2026. Revisión matemática de la versión de Git `730839861e09b4e73962d3c2f8984484d52a347d`. Las referencias a líneas corresponden a esa versión.

## Dictamen y alcance

**Acepto el resultado parcial**. Para $K$ fijo, toda tabla latina parcial de orden $n$ con a lo sumo $Kn$ símbolos, en la que todo rectángulo completo no degenerado tenga cuatro símbolos distintos, contiene $o_K(n^5)$ octaedros ordinarios. También se justifican la cota de densidad con error métrico fijo y las dos consecuencias espectrales. La prueba es cualitativa y uniforme sobre los grupos y las métricas admisibles.

**Esta vía deja abierto el 810.** Una tabla densa hipotética que cumpliera la condición arcoíris tendría que tener pocos octaedros. Falta demostrar que ello impide la densidad positiva bajo la misma condición o construir una familia densa para todos los órdenes suficientemente grandes. Al final doy un ejemplo explícito que muestra por qué la sola cota de octaedros permite densidad uno en tablas latinas sin la condición arcoíris. Esto resuelve una imprecisión de atribución del último párrafo del manuscrito.

Contrasté el enunciado con [la formulación de Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean) y [la ficha de 810](https://erdosproblemaday.com/problem/810). Se permite cualquier cuerda, los cuatro vértices son distintos y solo se exige simetría en las aristas. La coloración puede omitir colores. La afirmación pide una misma constante $\delta>0$ en todos los órdenes suficientemente grandes. Para refutarla bastaría que la densidad máxima tendiera a cero a lo largo de una sucesión no acotada.

La reducción a tablas propias conserva la cuestión de existencia. En un grafo admisible con $e\ge\delta n^2$ aristas, formemos el grafo de conflictos sobre sus aristas uniendo las incidentes del mismo color. Un conflicto con centro $x$ y extremos $y,z$ impide cualquier otro vecino común de $y,z$, pues produciría un ciclo prohibido. Hay a lo sumo $\binom n2$ conflictos. En una ordenación aleatoria retengamos las aristas anteriores a todos sus vecinos de conflicto. El tamaño esperado de este conjunto independiente es, por Cauchy–Schwarz, al menos
$$
 \frac{e^2}{e+2\binom n2}\ \ge\ \frac{2\delta^2}{3}n^2.
$$
Un corte retiene al menos la mitad. Aislando filas y columnas hasta completar el orden $n$ se obtiene una tabla latina parcial admisible, con al menos $\delta^2 n^2/3$ celdas y a lo sumo $n$ símbolos. El teorema se aplica a la tabla extraída. No se ha estimado el número de octaedros de una tabla original impropia. A la inversa, con tablas de densidad fija para cada orden grande y $K$ fijo, basta usar el orden $\lfloor N/\max(2,K)\rfloor$ para el grafo bipartito, añadiendo vértices aislados hasta $N$. El número de colores es a lo sumo $N$ y la pérdida de densidad es acotada.

## Versión examinada

Hashes SHA-256 tomados al abrir los textos. Los archivos de las fuentes externas son copias locales de consulta.

```text
a7d4882fffbcc66b40e4ee6dd127fd672ea6fc7c1edf3d40947881d64c07b581  notes/octahedra.md
109fe00cb46e6546683e8648c51915be33516c01c69a5ce5ebdaf5c0b07d35fa  notes/metric-quotient.md
a4f7db983d061c00b320b9e231b5d90adb5b79a9aaa585cfdb72cf05e5d4c656  notes/metric-paths.md
2309231e7d9afcbce59459892b24eac62195387f6c80cec94c824ddcfa80fea2  notes/metric-ramsey.md
88c4a803361c42b937f00446c386e3de15b24a904932d4910d44639019e8bee7  team/810/obstruccion/sanders.md
9746a14bfbd57bfc71f6c18b8fdeba09ed81b4fc062597fe304b8fcf34e3c5eb  team/810/obstruccion/sources/1904.08732.txt
fcdc154eb082a8f081efa032186ec0163a7e93c3a561b710dce1cba45681912b  team/810/obstruccion/sources/1110.5008.txt
93320cfe57f3075034af9ed259ea9d731633d176bd8559edab39df4ff1baecd4  sources/2209.01262.txt
68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f  sources/ErdosProblems/810.lean
42c6784760e3dcff2eaf781d4a7d4443781bc6aa0f01b9705706a7d236520ca3  sources/810.html
```

## El paso de octaedros a coordenadas

En [Gowers–Long, v3](https://arxiv.org/abs/1904.08732v3), definiciones 1.5 y 1.7, los rectángulos están ordenados y se permiten coincidencias. Su convención de llamar columnas al primer conjunto y filas al segundo no altera la cuenta. El orden común $N=\max(n,|\operatorname{im} T|)$ se consigue añadiendo índices sin celdas. La razón $N/n$ está acotada por $\max(1,K)$. Una cota inferior $\kappa_0 n^5$ produce así una cota $\kappa N^5$ con $\kappa>0$ fijo. Se puede reducir $\kappa$ a lo sumo a $1/2$.

**Objeción de inyectividad.** La separación de las imágenes como conjuntos, tomada literalmente, podría permitir que dos índices tuvieran la misma imagen. La prueba de la proposición 6.1, líneas 2341–2348 del texto local, usa generadores distintos de un grupo libre y prueba distancia al menos uno para generadores distintos. El grupo métrico es biinvariante por la convención explícita de las líneas 106–107. La truncación $d'=\min(d,2)$ conserva la desigualdad triangular, la biinvariancia, la separación y todas las cotas locales usadas.

El teorema 1.9, líneas 377–384, y el teorema 5.8, líneas 2235–2239, dan una restricción de al menos $c(\kappa,B)N^2$ entradas para el entero **prefijado** $B=10^{20}$, con error $e=B^{-1}$. Basta la positividad de esa constante. Borrar celdas preserva el requisito arcoíris. No se exige que sobrevivan octaedros en la restricción. Uso como resultados externos los teoremas publicados o citados, sin pretender verificar desde cero sus pruebas completas.

## Cubiertas y diferencias populares

En [octahedra.md](../notes/octahedra.md), líneas 19–59, las densidades y los tamaños lineales se refieren al orden de la tabla a la que se aplica el argumento métrico. Fijada una densidad $\delta>0$, el lema de regularidad bipartito da un par de tamaño lineal en cada lado y densidad $p\ge\delta/2$, eligiendo el error $\eta<\delta/20$. Las pérdidas por pares irregulares y vértices excepcionales son menores que $\delta/2$ del total de pares. Tras la poda queda en cada fila retenida al menos una fracción $p-2\eta$ del tamaño original del otro lado.

**Objeción sobre los paseos.** Las vecindades para contar paseos se toman en el par original $U_0,V_0$. Para cada $u,v$ retenidos aportan al menos $(p-\eta)^3|U_0||V_0|$ paseos. Las repeticiones de vértices no dañan el conteo. La secuencia de tres símbolos determina el paseo desde $u$ por unicidad latina y
$$
 (u v')(u'v')^{-1}(u'v)=uv.
$$
El error del producto de símbolos es a lo sumo $3e$ por biinvariancia. Por tanto los productos a distancia estrictamente mayor que $6e$ emplean listas disjuntas de ternas entre a lo sumo $(Kn)^3$. Una familia maximal da la cubierta de $UV$. Para el producto $u(u')^{-1}$, los pares de centros que aproximan $uv,u'v$ son distintos al variar $v$ porque $12e<1$. Cada par da error a lo sumo $12e$ y la separación estricta $24e$ permite repetir el conteo con $O(n^2)$ pares.

Asignemos cada producto $uv^{-1}$ con $u,v\in U$ a uno de los $C_*n$ centros de esta última cubierta. Hay al menos $|U|^4/(C_*n)$ colisiones ordenadas. Por biinvariancia
$$
 d(uv^{-1},u'(v')^{-1})=d((u')^{-1}u,(v')^{-1}v).
$$
Fijados $u',u,v'$ hay a lo sumo un $v$ a distancia admisible, pues $96e<1$. De ahí que si hay al menos $\alpha n^3$ colisiones y $\gamma<\alpha/2$, al menos $(\alpha/2)n^2$ pares sean populares. Podemos exigir además $\gamma n\le |U|$. Así $1\in A$ y la inversión intercambia las representaciones aproximadas, luego $A=A^{-1}$. El promedio sobre el primer índice da $U'$ lineal y la poda anterior asegura densidad en $U'\times V$.

**Objeción sobre la multiplicidad de las listas.** Para cada objetivo se fija una sola representación $a_1\cdots a_k v$. El primer centro aproxima $t_0w_1^{-1}$ con error $24e$ y por separación recupera $w_1$. El punto $w_1a_1$ recupera $t_1$ con error $48e$. Repitiendo, se recupera la lista entera de pares. No hace falta recuperar los $a_i$ desde los centros. En la cubierta de $A^k$ se fija $v$ en $U^{-1}$, y en la de $A^k V$ la única traslación que se deshace es por $t_0$. El error máximo para $k\le200h$, $h=1024$, es
$$
 (72\cdot 204800+24)10^{-20}=1.4745624\cdot10^{-13}<10^{-10}/2.
$$
Cada objetivo usa al menos $(\gamma n)^k$ listas entre $O_k(n^{k+1})$ y dos objetivos a distancia mayor que $\epsilon=10^{-10}$ no comparten lista. Las cubiertas de tamaño $O_k(n)$ quedan fijadas antes de elegir la dimensión de Hales–Jewett.

## Muestreo y estabilización

**Control del número de iteraciones.** En [sanders.md](../team/810/obstruccion/sanders.md) los centros pueden ser arbitrarios. Para la muestra independiente con reposición, la varianza de cada promedio de indicadores es a lo sumo $1/(4k)$. Sumando $2m$ radios, incluso con multiplicidad si $\epsilon=0$, y normalizando por $|U|$,
$$
 \mathbb{E}\mathcal E\le \frac{m C_2}{2k}\le\frac{1}{32m^2 C_2}.
$$
Markov garantiza al menos $|U|^k/2$ listas buenas. Hay a lo sumo $(C_1|U|)^k$ patrones. Para $a$ fijo, la separación estricta $>2\epsilon$ en $U$ asegura que un patrón determine su lista. El principio del palomar produce $|Y|\ge |X|/(2 C_1^k)$ valores distintos de $a$, incluso sin separación en $X$.

Para $h'=ab^{-1}$, el orden correcto de los factores da $d(u_i(a)h',u_i(b))\le 2\epsilon$. Sustituir $w,h'w$ por sus respectivos centros cuesta como máximo $2\epsilon$ más. Es por ello que se comparan los indicadores en radios $r+\epsilon,r+5\epsilon$ y se termina en $r+6\epsilon$. Sobre cualquier trasladado izquierdo de $U$ considerado, tanto $z(w)$ como $z(h'w)$ son inyectivos. La media del error individual es a lo sumo $\sqrt{C_2\mathcal E}\le 1/(4m)$. La pérdida total en $m$ pasos es a lo sumo $1/2$. Se parte de $F_0=1$ en $U$. El último producto $g$ satisface $d(ugw,U^2)\le6m\epsilon$ para algunos $u,w\in U$, lo que da exactamente la vecindad de $U^{-1}U^2U^{-1}$. La mención del teorema 5.3 de BGT es motivación y no hace falta una versión métrica de ese teorema como hipótesis externa.

En [metric-quotient.md](../notes/metric-quotient.md) tomo $A_*=A^{48h}$. Para todo centro $u$, una familia con distancias estrictas $>2\epsilon$ en $A_*^2\cap B(u,1/4)$ tiene a lo sumo $C/c$ puntos. En efecto sus traslaciones izquierdas por $S$ siguen separadas, pues las de centros diferentes quedan a distancia al menos $1-2(1/4)=1/2$. La unión está en $A_*^3=A^{144h}$. Una familia maximal da la cubierta local por $L=\lceil C/c\rceil$ bolas de radio $2\epsilon$. Esta prueba no usa la décima potencia enunciada en [metric-paths.md](../notes/metric-paths.md), de modo que la aplicación con la sola cubierta de $A_*^3$ es legítima.

Si el diámetro en pasos de las componentes es a lo sumo $d_0$, ampliar los radios a $2\epsilon+1/20<1/4$ y volver a cubrir da $J=L^{d_0}$ bolas por componente. Para $D_0=SS^{-1}$ se puede tomar una copia trasladada de $S$ como subconjunto separado. En cada transición se usa un subconjunto separado $U\subset D_i$ y se toma $X=S$ de nuevo. Los conjuntos $US$ y $(SS^{-1})^m U$ están en $A^{2m+2}$, ya que $D_i\subseteq A^2$, y $2m+2=16386<200h$. Si $|U|\ge c_i n$, se pueden tomar $C_1=C_2=\max(1,C/c_i)$. Entonces $D_{i+1}=YY^{-1}$ contiene una copia trasladada de $Y$ de tamaño lineal y
$$
 D_{i+1}^{8h}\subseteq(D_i^4)_\rho,\qquad
 \rho=6\cdot8192\,\epsilon,\qquad 2\rho\le9.8304\cdot10^{-6}<1/20.
$$
Aunque los $c_i$ decrezcan con rapidez, el mínimo sobre los $J+2$ conjuntos es positivo. El valor de $J$ se fijó con $A_*,S$ antes de los muestreos.

**Objeción de compatibilidad.** Una cadena en $A_*$ podría salir de $A_*$ al trasladarla. El argumento evita hacerlo. Cada $K_i$ se prueba en el mismo dominio $A^{12h}$ y con la misma relación $R$ de conexión en $A_*$. Los contextos de $D_i^4$ cuestan a lo sumo ocho factores de $A$ por lado. Al extenderlos a $D_{i+1}^{8h}$ se llega como máximo a $(16+12+16)h=44h$ factores. La sustitución de ambos contextos cuesta $2\rho$ en cada extremo y por eso une directamente extremos viejos y nuevos. Se obtiene (3) y $K_i\subseteq K_{i+1}$ sin acumular errores sobre $i$.

Todo $K_i$ está en la componente de $1$ por el test trivial. Dos puntos del dominio a distancia a lo sumo $1/20$ pasan simultáneamente todos los tests por biinvariancia. En particular la pertenencia es constante en la intersección del dominio con cada bola de la cubierta de esa componente, de diámetro a lo sumo $4\epsilon$. Cada aumento estricto toca una bola nueva, aun si las bolas se solapan. Entre $J+1$ transiciones existe una igualdad.

Para $D=D_{i+1}$ en esa igualdad y $x\equiv y$ en $D^{3h}$, el test con $ux^{-1},v$ para $u,v\in D^4$ es lícito porque $3h+4\le4h$. Da $x^{-1}y\in K_{i+1}=K_i$ y $x^{-1}y$ está en $A^{12h}$. Aplicar (3) con $ux,v$ extiende los tests a $u,v\in D^{5h}$. Por tanto se puede prefijar y posponer una palabra de $D^h$ si los dos resultados permanecen en $D^{3h}$. La inversión conserva la equivalencia por simetría de $D$ e invariancia de $R$ al invertir.

## El cociente local y las potencias largas

Contrasté la construcción con [Breuillard–Green–Tao, v2](https://arxiv.org/abs/1110.5008v2), definiciones 1.1, 1.2, 2.3, 2.6, 2.9, B.1, B.4, B.6, B.7 y B.11, lema B.12 y teorema 2.10. La versión local es esencial.

1. Por (4) se puede cambiar uno a uno los representantes de un producto. Si ambas asociaciones de una terna están definidas, sus representantes son equivalentes a la misma palabra en $D^{3h}$. La topología discreta cumple las condiciones de apertura y continuidad. La cancelación vale incluso en el cociente local entero. De $xy\equiv xz$ con representantes de $D^h$, (4) permite multiplicar a la izquierda por $x^{-1}$ para obtener $y\equiv z$. A la derecha es análogo. La inversión de un producto definido es el producto de los inversos en orden contrario.
2. Para una palabra de hasta $h$ letras de $V$, la clase del producto de cada subintervalo de representantes pertenece al cociente y funciona para todos los cortes. Es el requisito completo de B.4. La cubierta de $A^{2h}$ da $|V^h|=O(n)$ porque dos representantes de $D^h$ en una misma bola distan a lo sumo $2\epsilon$ y son equivalentes. En el otro sentido cada componente contiene a lo sumo $J$ puntos del subconjunto separado de $D$. Por tanto $|V|=\Omega(n)$.
3. Los trasladados disjuntos $wV$, $w\in V^4$, tienen tamaño $|V|$ y están en $V^5$. Para $t\in V^4$ la maximalidad da $tv=wv'$ y $t=wv'v^{-1}$ por productos cortos. Los trasladores y sus inversos están en $V^4\subseteq(V^2)^3$. Se puede incluir la identidad. El conjunto $V^2$ cumple las condiciones de grupo aproximado con parámetro acotado y $2\cdot200\le h$.
4. El teorema 2.10 da $P\subseteq V^8$ con tamaño lineal, rango y constante de forma normal acotados. El núcleo genuino $H$ está en $P$ y cada fibra es una clase de tamaño $|H|$ por $WH=HW=W$, cancelación y B.12. La cota superior de volumen 2.6(iii) implica que crece $|H|$ o alguna longitud, pasando a una subsucesión.
5. Con $|H|$ no acotado, si los primos divisores son no acotados basta Cauchy. Si están acotados se obtiene un primo fijo con subgrupos de Sylow de tamaño no acotado. En un $p$-grupo $F$, si $B$ es abeliano normal maximal, un $C_F(B)/B$ no trivial sería normal e intersectaría no trivialmente el centro de $F/B$ por la ecuación de clases. Levantar un subgrupo central de orden $p$ de esa intersección da un grupo normal abeliano mayor, generado por $B$ y un elemento que conmuta con $B$. Así $F/B$ se inyecta en $\operatorname{Aut}(B)$ y el tamaño de $B$ es no acotado.

**Objeción de asociación para una longitud grande.** BGT, observación B.5, advierte que en un grupo local la asociatividad de ternas no basta para multiplicar arbitrariamente muchas letras. Aquí las potencias de un generador en $Q$ hasta $\lfloor N_j/C_0\rfloor$ están definidas en todos los cortes por la definición 2.3 y son distintas por 2.6(ii). En B.12 un producto del cociente se define cuando existe una pareja de representantes $a,b$ con $ab\in W$. Cualesquiera otros representantes son $ha,kb$ con $h,k\in H$ y
$$
 (ha)(kb)=h(aka^{-1})(ab)\in HW=W.
$$
Se usan $W^6$ definido, simetría de $W$ y la condición de normalización en la vecindad especificada. Por inducción en la longitud, cada corte de una potencia admisible se levanta a un producto en $W$. Los valores de los cortes coinciden. En efecto, para $b>1$ se compara $g^a(g^{b-1}g)$ con $(g^a g^{b-1})g$ por B.1(iii), con ambas expresiones ya definidas. Cada valor pertenece a $P$ por ser preimagen de un elemento de $Q$. Para cancelar en $g^a=g^{a-b}g^b$ se emplean a lo sumo tres elementos ya levantados de $V^8$, es decir, 24 letras de $V$. La inversión da el otro orden. Esta verificación evita suponer una asociatividad global de palabras largas.

En el caso abeliano, si ya se eligieron $j$ elementos con productos de subconjuntos distintos, hay a lo sumo $4^j$ cocientes prohibidos. En el caso de las potencias, los exponentes binarios dan sumas distintas hasta $2^{bM}-1$. Así se pueden tomar $b$ bloques de $M$ opciones. Los cocientes de pares con los mismos datos de diferencia coinciden en el grupo local. Representantes de distintos índices en $D^8$ están a distancia $>1/20$ y los cocientes reales en $D^{16}$ para datos fijos pertenecen a la misma componente de $R$, cubierta por $J$ bolas independientemente de $M$.

## La rama de los caminos y el paso de Ramsey

Si los diámetros en pasos no están acotados, se obtienen caminos mínimos de longitud arbitrariamente grande en órdenes arbitrariamente grandes. Basta esta subsucesión. Dos puntos separados por al menos dos pasos distan más de $1/20$ o habría un atajo. Para cada desfase fijo las dos listas de diferencias admiten un número acotado de colores por inducción sobre el valor absoluto del desfase, ampliando radios en $1/20$ y usando la cubierta local de $A_*^2$. La inversión trata los desfases negativos. Una extracción diagonal sobre los índices y desfases fija los colores en cada patrón finito.

**Objeción de recurrencia.** Un conjunto infinito de bases no bastaría. Si la densidad superior es $\alpha>0$, se toman más de $1/\alpha$ traslaciones a espaciado fijo arbitrariamente grande. Sobre una misma subsucesión de intervalos iniciales cada traslación tiene densidad tendiendo a $\alpha$. La suma supera uno en una constante y algún par tiene intersección de densidad superior positiva. Al trasladar de vuelta se obtiene el incremento $d$ requerido. Fijar los colores de todos los pares nuevos por partición finita conserva densidad superior positiva. Ambas copias heredan los colores de todos los pares viejos, de modo que cambiar una cola común cuesta a lo sumo $4\epsilon$ para ambas listas. Las sumas de incrementos distintas difieren en más de dos por la elección supercreciente.

Por biinvariancia $d(ab^{-1},cd^{-1})=d(a^{-1}c,b^{-1}d)$. Esto reduce el cambio de un prefijo común al caso de la cola común de las parejas cruzadas. Para un intervalo intermedio, la palabra auxiliar $w$ conserva el inicio de $s$ y el final de $t$ con el intervalo compartido. En los dos factores cambia un prefijo y una cola común, respectivamente. El coste total es a lo sumo $8\epsilon$, suficiente para la cota $16\epsilon$.

En [metric-ramsey.md](../notes/metric-ramsey.md), la codificación por un solo bit activo en cada bloque permite conectar los cocientes de datos fijos en a lo sumo $b$ cambios de intervalo. Como $2\epsilon+16\epsilon<1/4$, se requieren a lo sumo $L^b$ bolas de radio $2\epsilon$, **independientemente del número de opciones por bloque**. En la otra rama ya se dispone de $J$ bolas por componente. Para cada uno de los $3^b$ patrones de comparación, la coloración se define en productos de subconjuntos de tamaño uno o dos. La inducción con color vectorial en el último factor y los tamaños fijados hacia atrás homogeneiza todos los patrones. Los colores solo se interpretan sobre una misma lista de bolas cuando los datos de diferencia son iguales. Por tanto el coste final es $4\epsilon$ sin factor $b$.

## La contradicción métrica y la traza

**Objeción de circularidad.** Las cubiertas de $u_0 A^{48h+1}$ y $A^{48h}V$ sirven para todos los desplazamientos, independientemente de $b$. Aquí $V$ vuelve a denotar el conjunto de columnas retenidas. Por biinvariancia y simetría de $A$ cubren $X_x g_s^{-1}$ y $g_t Y_y$. Para cada pareja de palabras, cada celda ocupada se obtiene de al menos una pareja de centros. Dos celdas no pueden compartir esa pareja, por $2\epsilon<1$. Palabras distintas no pueden obtener la misma fila para un centro fijo, por $2\epsilon<1/20$, y lo mismo vale en columnas. Si la densidad retenida sobre $n^2$ es al menos $\delta'$ y las cubiertas tienen tamaño a lo sumo $C'n$, la densidad marcada esperada es al menos $\delta'/(C')^2$.

Puede elegirse ahora $b$ por [Hales–Jewett de densidad](https://arxiv.org/abs/0910.3926) para cuatro letras, y solo después el número de opciones por bloque y un orden disponible. Una recta combinatoria con conjunto variable no vacío contiene las cuatro celdas de un rectángulo de dos filas y dos columnas distintas. Las configuraciones $00$ y $11$ dejan iguales los datos de diferencia. La distancia entre sus símbolos es a lo sumo
$$
 e+2\epsilon+4\epsilon+2\epsilon+e\le 10\epsilon<1.
$$
La separación exige igualdad y contradice la hipótesis del rectángulo. No interviene el problema auxiliar de las cuatro palabras con intervalo único.

El coeficiente de $nL$ entre $(i,j)$ y $(k,l)$ indica que $(i,l),(k,j)$ están ocupadas y tienen el mismo símbolo. Por tanto $L$ es autoadjunto para el producto de Frobenius. En la cuarta composición los factores a izquierda y derecha de $W$ son respectivamente $M_aM_b^\top M_cM_d^\top$ y $M_d^\top M_cM_b^\top M_a$. La traza del operador $W\mapsto PWQ$ es $\operatorname{tr}(P)\operatorname{tr}(Q)$. Rotando cíclicamente el segundo factor queda $R(a,d,c,b)$, que cuenta la matriz traspuesta. La permutación $b\leftrightarrow d$ conserva la suma de cuadrados y Cauchy–Schwarz da la comparación con el número ordinario de octaedros. Por autoadjunción el número de valores singulares al menos $\tau>0$ es a lo sumo $\tau^{-4}\operatorname{tr}(L^4)=o_K(n)$ para $\tau$ fijo. No se obtiene una cota constante.

Verifiqué el antecedente de [Davis y Codex](https://github.com/1337isnot1337/solved-conjectures/blob/cec7d68be58efa8ac2991f955173f16606833b22/research/erdos-burr-graham-sos-rainbow-four-cycle/ARBITRARY-GROUPS.md), blob `8d4303b21724cc81069105e9dd3aab17cd1f5db0`. Ya trata productos exactos en grupos arbitrarios mediante BGT y Hales–Jewett. El teorema 1 de [Hrushovski–Rodríguez Fanlo, v2](https://arxiv.org/abs/2209.01262v2) exige control a diferentes escalas y se cita como contexto. No se invoca para deducir conclusiones de una cubierta a una sola escala. Esta revisión no establece prioridad absoluta.

## Seguimiento de las objeciones y ejemplo de orden seis

Comparé `git diff 7308398 -- notes/metric-paths.md notes/metric-quotient.md notes/octahedra.md` con los originales. Las copias [de caminos](versions/metric-paths-input.md), [del cociente](versions/metric-quotient-input.md) y [de octaedros](versions/octahedra-input.md) tienen los hashes iniciales. Los SHA-256 de los textos corregidos son

```text
ebc597736a9a2eb45cd7193691933e9630a43ce076dc4854d6550f47e1ddc245  notes/metric-paths.md
d041cbf59e10e0323843e46dc58acae26aec0b5edea1db683947b4c6b5861946  notes/metric-quotient.md
59f281e9a6028d8e16f2b4d251440c1383527f7e711cb59951593255ae12ceea  notes/octahedra.md
```

El cambio a la tercera potencia y la conclusión en órdenes arbitrariamente grandes de la secuencia expresan exactamente lo probado para los caminos. La cancelación y la comparación explícita de los cortes de las potencias en el cociente concuerdan con la verificación anterior.

**Objeción bibliográfica del último párrafo.** La comparación en Gowers–Long, líneas 365–372, usa una cuadrícula con etiquetas aleatorias y por sí sola no prueba una afirmación sobre cuadrados latinos completos. El texto corregido incluye una construcción explícita. En la tabla suma de $\mathbb Z/5$, al sustituir la diagonal por $\infty$ se pierde el símbolo $2x$ en cada fila y columna $x$. Reponerlo en la última posición y completar con $T(\infty,\infty)=\infty$ da un cuadrado latino porque $x\mapsto 2x$ es biyectiva. Las filas $0,1$ y columnas $0,2$ dan $(\infty,2),(1,3)$, frente a $(0,2),(1,3)$ en las filas $4,0$ y columnas $1,3$.

Para tres etiquetas fijas de una esquina y sus dos vecinas, en un cuadrado latino completo de orden $q$ hay exactamente $q$ rectángulos ordenados, permitiendo repeticiones. La fila de esa esquina se elige libremente y las etiquetas fuerzan lo demás. Si $m_d$ son las multiplicidades de la cuarta etiqueta, entonces $\sum_d m_d^2\le q^2$ con desigualdad estricta si hay dos completaciones. La pareja exhibida da esa desigualdad para una terna fija. Sumando sobre las $q^3$ ternas se obtiene menos de $6^5$ en el ejemplo.

También reproduje el valor exacto sin depender de un cálculo asintótico ni de un programa externo. Fijemos las tres etiquetas como $(a,b),(c,d)$ con $d$ desconocida. Las 66 ternas con $a=b$ o $a=c$ fuerzan $d$, aportando $66\cdot36$. Para las demás, cualquier transformación afín de símbolos $u\mapsto \alpha u+\beta$ con $\alpha\ne0$ es realizable cambiando ambos ejes por $x\mapsto \alpha x+\beta/2$ y fijando $\infty$. También se pueden intercambiar $b,c$ por trasposición. La siguiente tabla da representantes, el número de ternas y las multiplicidades de los valores de $d$. Para reproducir la última columna se toma la fila $x$ de $a$ en orden $0,1,2,3,4,\infty$, se buscan en ella las columnas de $a,b$, y en la columna de $a$ se busca la fila de $c$.

| $(a,b,c)$ | Número de ternas | Valores de $d$ en ese orden |
| --- | ---: | --- |
| $(\infty,0,0)$ | 5 | $\infty,\infty,\infty,\infty,\infty,\infty$ |
| $(\infty,0,1)$ | 20 | $2,4,2,4,3,3$ |
| $(0,\infty,\infty)$ | 5 | $0,0,0,0,0,0$ |
| $(0,\infty,1)$ | 40 | $3,3,4,2,4,2$ |
| $(0,1,1)$ | 20 | $4,2,3,3,2,4$ |
| $(0,1,2)$ | 40 | $\infty,3,\infty,0,4,0$ |
| $(0,1,4)$ | 20 | $3,\infty,0,\infty,0,2$ |

En las tres últimas filas, la razón $(c-a)/(b-a)$ vale $1$, $2$ o $3$, y $4$, respectivamente. Las razones $2,3$ se intercambian al trasponer. En total se cuentan $66\cdot36+10\cdot36+80\cdot12+60\cdot10=4296$ octaedros. En el producto cartesiano las ecuaciones de los rectángulos se imponen coordenada a coordenada y las degeneraciones siguen permitidas. En orden $6^k$ la fracción de octaedros respecto a la quinta potencia del orden es $(4296/7776)^k=(179/324)^k\to0$. La densidad es uno. Estos cuadrados no satisfacen la condición arcoíris, pues en la submatriz simétrica las dos entradas opuestas fuera de la diagonal coinciden.

## Reproducción independiente

Con Python 3.12.14 ejecuté desde la raíz de la investigación

```sh
python3 -B review/octahedra-check.py > outputs/octahedra-review.txt
python3 -B review/octahedra-check.py | cmp - outputs/octahedra-review.txt
```

El [programa](octahedra-check.py) usa aritmética exacta, sin semillas ni dependencias externas. En 12 138 tablas latinas parciales con alfabeto etiquetado de los cuatro tamaños indicados en [la salida](../outputs/octahedra-review.txt), comparó los paseos cerrados de longitud cuatro, computados por intersección de vecindades, con los pares de rectángulos traspuestos y con los ordinarios. La tabla de $S_3$ da 3888 pares traspuestos frente a 7776 ordinarios. También se ensayaron 1296 cuádruplas de $S_3$, las cotas numéricas y 2541 rectas de cuatro letras hasta dimensión cinco. La segunda ejecución dio la misma salida byte por byte.

```text
156c55e54dd0492bb66376c3d371cfe78475d8e02008cd72b22ec939f825e915  review/octahedra-check.py
0c2b9fd4d7b588c76e34c2bbb4b4a499de74a026182e48d97be8b01c4e065c29  outputs/octahedra-review.txt
```

Los controles finitos complementan la demostración matemática. No constituyen una prueba formal. **No quedan objeciones pendientes al resultado parcial en las versiones corregidas.**
