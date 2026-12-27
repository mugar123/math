# B-334 · Revisión de las cuotas con un solo traslado

**Dictamen favorable como prueba escrita de (1)–(16)** con una precisión sobre (6). El requisito $p\ne s$ abarca tanto la suma por un extremo como la suma completa de $a_{ps,e}$. Así lo usa la demostración. En la diagonal hay otra estimación, agregada. Explico en §2 por qué importa la distinción. Queda abierta la exclusión aritmética de los repartos. La cota general sigue en $1/e$. El anexo A es una propuesta de este lector, pendiente de otra revisión y separada del dictamen.

Revisión independiente de Codex, agente `lectura_traslado334`, lote 226 del 27 de diciembre de 2026 UTC. El [informe](../../packets/traslado_unico/informe.md) y el [verificador](../../packets/traslado_unico/verificar.py) son del orquestador de Codex, lote 225. Leí íntegros ambos ficheros. Sus huellas SHA-256, en ese orden, son

~~~text
9ed54811b250193e43644bc80b67e68157d5b1465267c735bd597ae8a30b9a37
ec91c65b1472872bf460a228ac4e1f034ecd46dc118bb41808966db6ef1e3c4e
~~~

Mi primer ensayo fue buscar una familia de denominadores casi resonantes admitidos por (3) y separar los casos de modo nulo. También intenté retirar una coordenada de una forma de Gram sin pagar el cambio en la forma. Esa operación puede aumentarla. El criterio de parada de la revisión fue localizar el primer paso que exigiera una hipótesis nueva o reconstruir hasta la última implicación y aislar lo que falta para el #688.

## 1. Orden de las elecciones y comparación con los antecedentes

Conservo las notaciones del autor. Los primos están en $R=(n^u,n^v]$ y $Q=(n^v,n^b]$ con
$(u,v,b)=(0.36790,0.36795,0.36800)$. Se fija una clase por primo. En $I=[1,n]\cap\mathbb Z$ solo se supone, a lo largo de una sucesión $n\to\infty$,

$$
 w=n^{-1}\sum_I (r+d-1)_+\to0,\qquad
 r=\sum_{p\in R}X_p,\quad d=\sum_{q\in Q}X_q.
$$

Para **cada** sucesión de enteros $k\to\infty$, $kw\to0$, $k\le n^{0.001}$, los conjuntos, el traslado y el reparto pueden depender de las clases y de $k$. El mismo reparto debe servir para **toda** parte de sus sitios. Se admiten huecos. Las partes no tienen que estar elegidas de antemano.

Escribo $s_U=\sum_{p\in U}1/p$, $L=n^b$, $\beta=\sqrt{L/n}$. Las masas tienden a $\sigma_R=\log(v/u)$ y $\sigma_Q=\log(b/v)$, ambas positivas. Para recordar la entrada aritmética de [B-332 §1](../../packets/reciprocidad_cruces/informe.md), el producto de los primos de $(m,2m]$ divide $\binom{2m}{m}\le 4^m$. Sumando en potencias de dos da $\sum_{p\le x}\log p=O(x)$ y separando en $\sqrt x$ sale $\pi(x)=O(x/\log x)$. En el logaritmo de $\lfloor x\rfloor!$, el redondeo de la primera potencia de cada primo cuesta $O(x)$ y las potencias superiores cuestan $O(x\sum_{j\ge2}\log(j)/(j(j-1)))$. Comparando con la integral de $\log t$ se obtiene $\sum_{p\le x}(\log p)/p=\log x+O(1)$. Por partes se recupera la fórmula de masa con error $O(1/\log n)$ en cada franja fija de exponentes positivos.

* [B-331 §4.2](../../packets/dos_aciertos/informe.md) prueba su (15) mediante muestreo independiente o bloques, dos colores de etiquetas, recorte superior de primos bajos y $k\le\log n$. B-334 reconstruye el método en las bandas contiguas de B-332. Usa todas las parejas admisibles, $n^v\log n=o(L)$ y monedas independientes solo después de conocer $T$. La partición en dos grupos es auxiliar. Se puede exigir además que dos sitios compartan como máximo un color.
* B-332 admite una lista finita prefijada de intervalos y restos en $[1,2\lfloor n^{0.296}\rfloor-1]$. Aquí se conserva la separación de modos con los mismos $K,D_0$, se añade (3) y se permite la ventana mayor $[1,\lfloor n^{0.3661}\rfloor]$. El producto de cuatro factores del §4 de B-332 se controla allí a escala $n^{0.618}$ en suma para una pareja ya fijada. Para dos colores bajos distintos la masa disponible puede ser del orden de $n^{0.2641}$. Aplicar aquí aquella estimación sería insuficiente. La prueba nueva utiliza (8).
* La ley del traslado en B-334 da uniformidad asintótica para dos módulos y una cota por el segundo momento en cuatro. No permite maximizar sobre todos los traslados iniciales, ni trae consigo una ley producto de los restos cuando se conoce $S$.

## 2. Pesos y el dominio de (6)

Sea $A=\{r+d\ge2\}$. En el cuadrado de (5), con $|c_i|\le C_0$ y $\sum_i c_i/i=0$, el indicador de $A$ vale uno sobre los productos de primos distintos. Estos aportan $-\sum_i c_i^2/i^2+O(C_0^2 n^{2b-1})$. La diagonal cuesta a lo sumo $2C_0^2 w$. En particular sirve para $d-\lambda r$, $\lambda=s_Q/s_R$, acotada y separada de cero. En la parte $d>2\lambda r$ de $A$ se tiene $d^2\le4(d-\lambda r)^2$. En la parte $d\le 2\lambda r,\ r<k$ se tiene $d^2\ll k(r+d)$. Fuera de $A$ no hay parejas. Se pierden así $O(n(kw+n^{2b-1}))=o(n)$ parejas contadas con su multiplicidad al pasar a $G=\{r\ge k,\ d\le 2\lambda r\}$. Para $n$ grande, $G\subset A$.

Un fallo de (3) requiere ambos modos no nulos, pues $1/q\ge n^{-b}$. Al fijar $q,a,a'$ con $0<|a|,|a'|<M=\lfloor n^{0.002}\rfloor$, se tiene $|al+a'q|<n^{b-0.006}$, que da $O(n^{b-0.006})$ opciones para $l$. En conjunto se excluyen $O(n^{0.734})$ aristas. En lo sucesivo, antes de muestrear, sumo solo sobre las admisibles.

Para $x\in G$ los pesos $u_{xp}=X_p(x)/r(x)$ suman uno. Para $e=\{q,l\}$ tomo
$$
 a_{ps,e}=\sum_{x\in G} X_q(x)X_l(x)u_{xp}u_{xs},\qquad
 A_e=(\sqrt{ps}\,a_{ps,e})_{p,s\in R}.
$$
Son matrices de Gram. Una pareja de clases de primos distintos coincide $n/(ij)+O(1)$ veces. Tres clases de primos distintos coinciden a lo sumo una vez por $3u>1$. En particular $w_{p,e}=\sum_s a_{ps,e}$ es como máximo $1/k$. Para $e\ni q$ se paga a lo sumo $(d-1)/r\le2\lambda$ por sitio de $p,q$. La suma por extremo es $O(n^{1-u-v})=O(n^{0.26415})$. En la fila entera basta sumar $O(X_p r)$, con coste $O(n/p+|R|)=O(n/p)$. La segunda línea de (6) se lee como

$$
 \sum_{e\ni q}a_{ps,e}\ll 1,\qquad
 \sum_e a_{ps,e}\ll n/(ps)
 \quad\text{ambas para }p\ne s,\qquad
 \sum_{p,e}a_{pp,e}\ll nw .
$$

En efecto, para los dos colores distintos y $q$ hay a lo sumo un sitio y el pago es $\le d/r^2$. Sin fijar $q$ se paga a lo sumo $d^2/r^2$ por sitio de $p,s$. En la diagonal, al sumar en $p$, se paga $\le d^2/r\ll r$ por sitio de $G$, admisible por (5) o directamente por $1_A r\le2(r+d-1)_+$. Para $c_p=1_U(p)-s_U/s_R$, extendido por cero fuera de $R$, el vector $y_p=c_p/\sqrt p$ tiene norma cuadrada $\le s_R$. Su forma en $\sum_e A_e$ cuesta en cada sitio a lo sumo $(d/r)^2(\sum c_p X_p)^2$. Así (5) da (7) simultáneamente en todos los $U$.

**Prueba de estrés de la diagonal.** Si se interpretase la primera desigualdad de esta segunda línea también para $p=s$, la unicidad de ternas no la justificaría. Incluso partiendo de cualquier hipotética sucesión con $w\to0$, se puede alterar una masa despreciable de clases para que esa desigualdad diagonal falle. Fijemos $p,q$, tomemos $m=\lfloor n^{0.02}\rfloor$ vecinos admisibles distintos $l_j$ de $q$ y $k-1$ colores distintos adicionales por vecino, todos diferentes y ajenos a $p$. Hay suficientes, pues $|R|\ge n^u s_R$, $|Q|\ge n^v s_Q$ y solo $O(n^{0.366})$ vecinos se excluyen por $q$. En $x_j=t+jpq$, $1\le j\le m$, se prescriben $p,q,l_j$ y sus $k-1$ colores. Las clases de $p,q$ son las mismas para todos los $j$. Cada primo adicional solo toca su propio sitio entre los prescritos porque $0<|j-j'|<n^u$. Para $t$ uniforme entre $1$ y $\lfloor n/2\rfloor$ todos los $x_j$ están en $I$. La esperanza del número de incidencias ajenas por sitio es $\le s_R+s_Q+O(n^{b-1})<0.001$ eventualmente. Se puede elegir $t$ con más de la mitad de los sitios libres de ellas. El aumento de $w$ es $O(mk n^{-u})=o(1/k)$. En esos sitios se tiene $r=k,\ d=2$ y por ello $\sum_{e\ni q}a_{pp,e}\ge m/(2k^2)\to\infty$. Esta construcción es condicional en el punto de partida. No construye una sucesión de pérdida decreciente. La diagonal agregada es suficiente en (10) y todas las cotas por extremo usadas allí son para $p\ne s$.

## 3. Curvatura y dispersión de cuatro etiquetas

Fijada una arista admisible, la frecuencia $\alpha=a/q+a'/l$ de un modo no constante cumple $n^{-0.374}\le|\alpha|\le2n^{-0.36595}$. Para $0<|s_1|,|s_2|<M$ y
$|\alpha+s_1/m+s_2/m'|\le n^{-0.95}$ se tiene

$$
 \alpha m+s_1=-s_2m/m'+O(n^{b-0.95}),\qquad
 |m'-F(m)|\le \frac{mm'n^{-0.95}}{|\alpha m+s_1|}
 \ll \frac{(m')^2}{|s_2|}n^{-0.95}\le n^{-0.214}\,O(1).
$$

Aquí $F(t)=-s_2t/(\alpha t+s_1)$. Para la última potencia se usa el cociente $m/m'$ en el denominador, cuyo término principal domina el error incluso si $|s_2|=1$. Hay a lo sumo un $m'$ por $m$. Basta contar $m$ enteros, sin pedir primalidad. Hay $O(\log n)$ intervalos según signo y escala diádica del denominador, cuyo módulo está entre $c n^{v-b}$ y $C n^{0.002+b-v}$. En cada intervalo $|F''|=|2s_1s_2\alpha|/|\alpha t+s_1|^3\asymp\gamma$ con

$$
 c n^{-0.374-3(0.002+b-v)}\le\gamma
 \le C n^{0.004+0.002-v+3(b-v)}.
$$

Los exponentes son $-0.38015$ y $-0.3618$. El polo está fuera de cada tramo. Sin (3), dos denominadores cercanos y modos opuestos podrían hacer mucho menor la cota inferior de curvatura. Si además se admitiesen los dos modos fijos nulos, $F$ sería lineal.

Rehice el ensayo de segunda derivada. Si $\eta\le|g''|\le C\eta$, $0<\eta<1/16$, en un intervalo de longitud $\le N$, la monotonía de $g'$ deja $O_C(1+N\eta)$ zonas donde dista $\le\sqrt\eta$ de un entero. Cada zona tiene longitud $\le 2/\sqrt\eta$. Se pagan directamente los enteros con celda unitaria que toca una zona y los extremos. Entre zonas, los incrementos de $g$ son monótonos en un mismo intervalo entre dos enteros, apartados de ellos al menos $\sqrt\eta$. Para $z_m=\mathrm e(g(m))$ se suma $(z_{m+1}-z_m)/(\mathrm e(g(m+1)-g(m))-1)$ por partes. El supremo y la variación del inverso del denominador son $O(\eta^{-1/2})$, lo segundo por integración de una constante por $\sin^{-2}(\pi t)$. El coste conjunto es $O_C((1+N\eta)/\sqrt\eta)$.

Con $V=\lfloor n^{0.12}\rfloor$, la distancia a enteros es $\le1/(2V)$ en todo acierto para $n$ grande. El núcleo de Fejér allí es $\ge4V/\pi^2$, también en los enteros por continuidad. Para $1\le j\le V$ el criterio se aplica a $g=jF$ con $\eta\asymp j\gamma=o(1)$ uniforme. La suma del núcleo dividida por $V$ deja por intervalo

$$
 O\left(n^b/V+n^b\sqrt{V\gamma}+1/\sqrt{V\gamma}\right)
 =O(n^{0.248}+n^{0.2471}+n^{0.130075}).
$$

Esto demuestra (8). Si exactamente uno de $s_1,s_2$ es nulo, dos denominadores distintos para el otro darían separación $\ge n^{-2b}>2n^{-0.95}$. Se fija así a lo sumo un denominador, dejando libre el otro.

El traslado $T=U_1-U_2$ de uniformes independientes entre $0$ y $H-1$, $H=\lfloor n^{0.999}\rfloor$, tiene carácter medio igual al cuadrado del módulo del promedio geométrico. Esto da (9), con valor uno en los enteros. Al fijar $U_2$, cada resto módulo $d_*$ aparece con probabilidad $1/d_*+O(1/H)$. Para uno o dos módulos distintos el error relativo es $O(n^{2b}/H)$. El peso $\rho_q=\mathcal F_M((a_q+T-B/2)/q)$ es positivo o nulo y a lo sumo $M$. Su media en un período es uno porque $M<q$, aunque $B$ sea impar. Así $\mathbf E\rho_e=1+O(n^{2b}/H)$.

Para (10), la suma de las diagonales en esperanza es $O(nw)$ por (6). Para $p\ne s$, fijo $e$ y escribo $a_f=a_{ps,f}$. Estimo $\sum_f a_f|\mathbf E(\rho_e-1)(\rho_f-1)|$.

* En las aristas con algún extremo común se paga $O(M^4)$ por (6), incluyendo $f=e$.
* Para aristas disjuntas el desarrollo de cada factor deja fuera exactamente el par de modos $(0,0)$ correspondiente. Todos los coeficientes tienen módulo $\le1$. La frecuencia total tiene módulo $<1/2$ eventualmente. Fuera de la franja de radio $n^{-0.95}$ alrededor de cero se pagan $O(n^{-0.098})$ por carácter. Sumando en modos y aristas basta $O(n^{0.008-0.098+1-2u})=O(n^{0.1742})$.
* Dentro de la franja, para cada cuaterna de modos con los dos móviles no nulos, (8) y $a_f\le1$ dan $O(n^{0.248}\log n)$. Si un modo móvil se anula, la suma del extremo libre cuesta $O(1)$ por (6). El coste total de la zona próxima es $O(n^{0.256}\log n)$.

El segundo momento se obtiene al multiplicar por $a_{ps,e}$ y sumar en $e$. Es $O(n^{0.257}n/(ps))$. Como $n/(ps)\ge n^{0.2641}$, la raíz es $O(n^{-0.00355}n/(ps))$. Sumando y añadiendo la diagonal se obtiene

$$
 \mathbf E\,\mathcal D\ll n(w+n^{-0.00355}). \tag{R1}
$$

No hay independencia de cuatro restos ni se ha reemplazado una media por un máximo. El margen $0.001$ entre $0.256$ y $0.257$ absorbe el logaritmo.

## 4. Coordenadas apartadas y doble selección

Escribo $B_p=\sum_e \rho_e w_{p,e}$, $A_\rho=\sum_e \rho_e A_e$, $D_{ps}=\sum_e a_{ps,e}(\rho_e-1)$ y $\mathcal D=\sum_{p,s}|D_{ps}|$. Tomo $C$ de modo que $\sum_e w_{p,e}\le Cn/p$. Por $|c_p|\le1$, la perturbación de la forma de $y$ cuesta $\le\mathcal D$ para todos los $U$ a la vez. La suma de la fila $p$ de $D$ es $B_p-\sum_e w_{p,e}$. Si $B_p>2Cn/p$, esa diferencia supera $B_p/2$. Luego la suma de $B_p$ apartados es $\le2\mathcal D$. Para una matriz de coeficientes no negativos el coste de borrar filas y columnas en la forma es a lo sumo dos veces su masa en filas apartadas, pues cada producto $c_p c_s$ tiene módulo $\le1$. El signo de la variación puede ser cualquiera.

El indicador de las coordenadas restantes depende de $T$ y de los datos iniciales. Para un vector $z$ extendido por cero en las apartadas, Cauchy da $(\sum_p\sqrt p\,u_{xp} z_p)^2\le\sum_p p u_{xp}z_p^2$. Multiplicando por los pesos no negativos y sumando se obtiene (11), en particular $\|A_{\rho,*}\|\le2Cn$. Si no hay coordenadas restantes, la afirmación sobre matrices es trivial.

Reconstruí (13) de la forma siguiente. Para matrices simétricas fijas $T_j$ y gaussianas estándar independientes, sea $X=\sum g_jT_j$. Integrar por partes en $g_j$ en la traza de $T_jX^{2h-1}$ da $2h-1$ términos por $j$. Para $h>1$, en una base propia de $X$, la media ponderada con pesos $a/(2h-2),1-a/(2h-2)$ mayoriza $|\lambda_i^a\lambda_l^{2h-2-a}|$ por las potencias de orden $2h-2$. Sumando contra las entradas simétricas $(T_j)_{il}^2$ se obtiene $\operatorname{tr}(T_j^2 X^{2h-2})$. Para $h=1$ hay igualdad directa. Iterar desde la dimensión $D$ da

$$
 \mathbf E\operatorname{tr} X^{2h}\le D(2h-1)!!\,\|\textstyle\sum T_j^2\|^h.
$$

Con $h=\lceil\log(2D)\rceil$ y raíces se obtiene la cota de norma esperada. Jensen en los módulos gaussianos, de media fija positiva e independientes de los signos, la pasa a signos uniformes. Para $Z=\sum\zeta_j H_j$, matrices positivas de norma $\le B_*$, simetrizo con copia independiente. Por independencia, las diferencias de monedas admiten signos independientes adicionales. La desigualdad triangular deja dos veces la cota con signos tras fijar las monedas. Como $\sum\zeta_j H_j^2\preceq B_* Z$, Jensen da para $x=\mathbf E\|Z-\mathbf EZ\|$ la desigualdad $x^2\ll B_*\log(2D)(\|\mathbf EZ\|+x)$. Resolverla da (13). La misma prueba vale para matrices positivas aleatorias independientes de norma $\le B_*$, simetrizando con copias de las matrices completas.

Condicionado en $T$, las monedas independientes tienen probabilidades $\beta\rho_q\le\beta M=o(1)$. Para cada realización de las monedas, dos veces la media de la diferencia de (12) restringida a aristas cruzadas de una bipartición justa da la diferencia completa. Basta convexidad y una estimación uniforme por partición fija. Se toman matrices nulas en aristas no admisibles.

1. Al revelar primero $Q_2$, la media condicional $Z_2$ tiene, en el coeficiente de $\xi_l$, norma $\ll n^v\beta M n^{0.2642}\ll n^v$. La norma de su esperanza dado $T$ está acotada por $\beta^2\|A_{\rho,*}\|\le2CL$ por positividad. Por (13) el error medio es $O(\sqrt{n^v L\log n}+n^v\log n)=o(L)$, de donde $\mathbf E(\|Z_2\|\mid T)=O(L)$.
2. Dada la primera muestra, el coeficiente de $\xi_q$ tiene norma $\le n^v\max_p Z_{pq}$ por (11). Cada $Z_{pq}$ es suma de monedas de $Q_2$ con coeficientes en $[0,1]$ y media $O(n^{-0.0498})$. La cuerda de la exponencial da a parámetro $0.02\log n$ momento $\le\exp(O(n^{-0.0298}))$. Superar 800 cuesta $O(n^{-16})$ por $p,q$, con $<n^2$ pruebas. En el suceso bueno aplico (13) con media $Z_2$ y luego Jensen, usando la primera etapa. En la excepción basta la cota $O(n)$ de (6) y (11) tanto para la elegida como para la media. Esto prueba (12) en esperanza.

La restauración en la forma de $y$ cuesta como máximo $2\sum_{p\ \mathrm{apartado},e}\xi_e w_{p,e}$. Su esperanza dado $T$ es $\le4\beta^2\mathcal D$. El mismo cálculo con $\rho_e$ paga la retirada inicial, antes de multiplicar por $\beta^2$. Por (7), (R1), (12), Markov y $\|y\|^2\le s_R$ se obtiene (14). Ya se pueden eliminar incidencias completas aun elegidas en función de las monedas porque los sumandos son cuadrados no negativos.

## 5. Ventana, filtros e incidencias finales

La muestra inicial tiene cardinal medio $O(n^{0.052}/\log n)$, suficiente para el tope de (1) por Markov. En su masa recíproca la media es $(1+o(1))\beta s_Q$, la diagonal del segundo momento cuesta $O(\beta n^{-v})=o(\beta^2)$ y el resto es $(1+o(1))\beta^2 s_Q^2$ por los dos módulos. Para $B=\lfloor n^{0.3661}\rfloor$, los restos fuera de $[1,B]$ están a distancia circular $t\ge B/2$ del centro $B/2$. El núcleo allí es $O(q^2/(Mt^2))$. Al sumar y dividir por todo el período se paga $O(q/(MB))=O(n^{-0.0001})$. Así la retirada cuesta en esperanza $o(\beta)$ de masa y $O(\beta^2 n^{-0.0001}(n^{2b}+n))=o(L)$ incidencias, por la misma ley de dos módulos.

La probabilidad de dos restos iguales entre etiquetas seleccionadas es $O(n^{2b}\beta^2 M n^{-v})=o(1)$ al usar una cota por el máximo de un núcleo y sumar el otro en su período. Dos restos prescritos junto con la selección cuestan $O(\beta^2 M^2 n^{-2v})$. Para tres basta $O(\beta^3 M^3/H)$ porque $2H<n^{3v}$ finalmente y cada valor de $T$ tiene probabilidad $\le1/H$.

Con restos distintos, una colisión de (2) para $l\ne m$ exige
$q\mid h(b_q-b_l)m-h'(b_q-b_m)l$. El entero es no nulo al reducir módulo $l$, pues los tres factores del primer producto son unidades. Fijados $l,m$, modos y restos, quedan $O(1)$ divisores primos mayores que $n^v$ por la altura polinómica. Para $m=l$ basta $2K<q$ con $K=\lfloor n^{0.105}\rfloor$. La cercanía prohibida al cero da $q\mid h(b_q-b_l)-jl$ con $|j|\le D_0=n^{0.260}$, otro entero no nulo por la misma reducción. Incluir la igualdad en el conteo de descartes es inocuo. Hay que borrar las aristas involucradas en ambas orientaciones. Los costes esperados tienen los exponentes siguientes.

| Motivo | Mayorante salvo constante | Exponente |
|---|---|---|
| Falla (3) | $n^{0.734}\beta^2$ | $0.102$ |
| Colisión de (2) | $n^{2b}B^3 K^2 \beta^3 M^3/H$ | $0.1033$ |
| Cercanía al cero | $n^b B^2 K D_0\beta^2 M^2 n^{-2v}$ | $0.1013$ |

Cada exponente es estrictamente menor que $0.1035$. Por Markov se logra (1) y se pierden $O(n^{0.1035+1-2v})=O(n^{0.3676})=o(L)$ incidencias. Las partes enteras solo cambian constantes en estos cálculos, y la brecha estricta del núcleo frente al borde de la ventana es necesaria para este argumento.

El traslado puede añadir y quitar sitios. Para ambos signos basta considerar de antemano los dos bordes exteriores e interiores de longitud $H$. Por tramo la cuenta previa de parejas es $O(n^{2b}+H)$ y después de las monedas su esperanza es $O(\beta^2(n^{2b}+H))=o(L)$. Fuera de $G$ en $I$ la pérdida esperada es $o(L)$ por §2. Un sitio de grado $j\ge3$ en $S$ pierde $\binom j2\le3\binom j3$ incidencias de parejas, así que los terceros cuestan a lo sumo $3\binom{|S|}3=O(n^{0.156})$ por la unicidad de ternas. El recuento de todas las parejas de $S$ en $I$ es

$$
 \frac n2\left(s_S^2-\sum_{q\in S}q^{-2}\right)+O(|S|^2).
$$

La diagonal cuesta $O(n^{1-v}s_S)=o_{\mathbf P}(L)$ y el redondeo $O(n^{0.104})$ en las realizaciones consideradas. Quedan $(s_Q^2/2+o_{\mathbf P}(1))L$ sitios distintos, cada uno de una pareja exacta. La misma cuenta restringida a $nJ$ tiene principal multiplicado por $|J|$ y error uniforme en los intervalos $J\subset[0,1]$ pues por pareja basta $O(1)$ y se pueden cargar todos los borrados. Por tanto (4) recupera las cuotas por intervalos de B-332 en la escala de la ventana actual.

**Compatibilidad de las fases.** En B-332 §6.1 el representante $N_{e,h}=c_{q,l,h}l+h b_l$ sigue en $[0,ql)$ porque $K B\le n^{0.4711}=o(D_0 n^v)$. Al invertir $q,l$ se obtiene el mismo entero por sus dos residuos. Las descomposiciones de (14)–(15) de B-332 siguen así válidas. Para el tercer filtro, que debe aplicarse antes de elegir el emparejamiento, dos modos de aristas distintas coinciden en $p$ solo si $p\mid h m_f-h' m_e$, $m_e=ql$. El entero es no nulo al reducir por un primo de $e\setminus f$. Hay $O(1)$ divisores posibles por cuaterna y $O(n^{0.418})$ modos en fibras repetidas en total, con coste $O(n^{0.418-0.1038})=o(L)$ pues $n/(pm_e)\le n^{-0.1038}$. En la misma arista basta $2K<p$. La cola y la constante conservan los exponentes $-0.095$ y $-0.0518$ por primo para las funciones suaves de aquella sección, por las mismas 200 integraciones por partes y el tamaño del emparejamiento. Esto no sustituye un indicador arbitrario de $Y$ por esas funciones. La uniformidad en $Y$ procede del redondeo.

## 6. Conflictos, redondeo y cuantificadores finales

En (15) hay tres etiquetas distintas. Condicionando en $T$ se paga a lo sumo $(\beta M)^3$. Para cada $p,e$ la suma en $f$ vecino cuesta $O(n^{0.2642})$ por sus dos extremos y $\sum_{p,e} w_{p,e}\ll n$. Esto da exponente $0.3222$. En (16) hay cuatro etiquetas distintas, con coste $\le(\beta M)^4$. Basta sumar $(\sum_e a_{ps,e})^2$ para $p\ne s$. Por (6) y $\sum_R p^{-2}\le n^{-u}s_R$ el exponente es $0.0082$. Los costes multiplicados por $k^2,k^4$ tienen exponentes a lo sumo $0.3242,0.0122$, ambos menores que $b$. Son mayorantes que pueden incluir el mismo sitio. El uso de independencia entre sitios se hará tras exigir parejas exactas en sitios distintos. Se fija una realización con todas las pérdidas $o(L)$ y (14) con error $o(L)$, posible por convergencia en probabilidad para una lista finita de errores normalizados y tolerancias que descienden suficientemente despacio.

Se elige por sitio una parte uniforme de tamaño $k$ de sus $r$ colores originales, independientemente entre sitios. Para partes $Y$ de estos sitios y $U\subset R$, la diferencia entre la esperanza de su cuenta y $k|Y|s_U/s_R$ es a lo sumo $k\sqrt{|Y|}$ por la raíz del supremo de (14). Es $o(kL)$ uniformemente. Al revelar las extracciones de $Y$ en orden, intercambiar dos opciones del mismo sitio da una biyección entre continuaciones, con diferencia de cuentas a lo sumo uno. Los incrementos de la esperanza condicionada tienen media condicional cero y módulo $\le1$. Por convexidad, su momento exponencial a parámetro $t$ es $\le\cosh(t)\le\exp(t^2/2)$. Para $\le C_1L$ sitios, optimizar en ambos signos deja riesgo

$$
 2\exp(-k^{1/2}L/(2C_1))
$$

para un desvío de más de $k^{3/4}L$. El conjunto vacío es trivial. La unión sobre $\le2^{C_1L+|R|}$ pruebas cuesta $o(1)$ ya que $k\to\infty$ y $|R|=o(L)$. La suma de los errores por primo es cero y la suma de sus módulos es dos veces el máximo sobre $U$. Así se obtiene (4) antes del borrado.

Para dos sitios distintos el uso conjunto del color $p$ tiene probabilidad $k^2u_{xp}u_{yp}$. En un sitio que admite $p,s$ distintos, la probabilidad de ambos es $k(k-1)/(r(r-1))\le k^2/r^2$ por $k\le r$, con igualdad si $k=r$. Los conflictos en aristas con un extremo común se pagan por (15) y los dobles en aristas disjuntas por (16), con los factores anteriores. La repetición de una arista con un mismo color en dos sitios es imposible porque $pql>n$. En esperanza los conflictos cuestan $o(L)$, de modo que existe un reparto simultáneamente bueno. Borrar ambos sitios completos de cada conflicto cuesta $o(L)$ sitios y conserva exactamente $k$ colores en el resto. Como todas las partes ya se controlaban, (4) sobrevive al borrado sin recálculo.

Para $X_0$ del §8 del autor, $|X_0\setminus X|=o(L)$. Si $Y_i\subset X_0$ y $|Y_i|\ge\eta L$ con $\eta>0$ fijo, la cuenta esperada de referencia en $Y_i\cap X$ es $\ge(\eta-o(1))kL/(p s_R)$. Caer por debajo de $\eta kL/(2p s_R)$ cuesta al menos $\eta kL/(3p s_R)$ por color para $n$ grande, luego la masa recíproca excepcional es $o(1)$ por (4), también uniendo las dos listas. La cota es uniforme, pero el conjunto excepcional puede depender de $Y_1,Y_2$. Si se eligiese la parte por separado para cada $p$, bastaría retirarle sus sitios, a lo sumo $|S|/2=o(L)$ por emparejamiento. Tampoco un solo centro de grado enorme puede dar las cuotas de dos partes disjuntas.

Por ello bastaría, para todo candidato y $n$ grande, hallar dos partes de tamaño $\ge\eta L$ en las que una masa recíproca fija de colores no supere $CL/p$ en al menos una de las dos, con $C,\eta$ uniformes y manteniendo una clase y un emparejamiento por color. Esa exclusión sigue abierta. Si se probase, por contradicción de sucesiones habría $\delta>0$ con $w\ge\delta$ eventualmente para toda asignación. La suma de $1/j!$ hasta $j=8$ excede $1/u$, luego $c=\exp(-1-\delta/2)<1/e<u$. Ambas bandas estarían presentes en el corte estricto $n^c<p\le n$. El exceso no disminuye al añadir clases y la suma de longitudes es $(-\log c+o(1))n$ por §1, incluido el error $\le\pi(n)$. Habría al menos $(\delta/2-o(1))n$ huecos. Por monotonía se seguiría $\limsup\varepsilon_n\le c$ sin necesitar que el supremo se alcance. La masa de estas dos bandas es $\log(b/u)+o(1)<0.001$ eventualmente y por sí sola no paga $-1-\log(0.36)$.

## 7. Fuentes, comprobaciones y relevo

Base `a9d342f01bea5d9667ba36db017cf2203967673c`, copia `fedf7179d40bc786006fe3328128a8c2dc78cb62` en `r20/lectura_traslado334`, versiones de estado, prioridad y catálogo 135/15/283. Clave de reserva `3347237a8e1e833f03c541644688289c223bd097441dc765301f447dda0dceea`. La diferencia respecto de la base es la reserva del catálogo. Su huella en la copia es `4aba3aec2d65a1d7d15b480111ad3a1b94bb59b528e5bcbb10c0f54cb063da44`. Sin remoto configurado. Al cotejar la entrega, la referencia local `main` había pasado a `9bf8cda50bd6655ec886624247dfe604f2c26276`, versiones 135/15/284. El cambio corresponde a B-333 y su registro. Coinciden la ficha, la reserva, el relevo de B-334 y las fuentes revisadas. Los controles corresponden a la copia asignada. Leí las instrucciones de entrada, el procedimiento, el estado, el obstáculo y la ficha con los relevos pertinentes. Consulta parcial del diario y de los intentos.

Cotejé los cinco SHA-256 de la ficha y los dos del relevo del productor. Leí íntegros los informes de B-331 y B-332 y la revisión de B-332. Usé sus respectivos §§3–4.2, §§1–6 y §§2–5 para contraste. Las lecturas de B-328 y B-324 fueron parciales, en particular los antecedentes de los filtros y de la curvatura. Ninguna de sus conclusiones se toma como premisa adicional. Las huellas de los informes y del obstáculo son

~~~text
6763a749e92b51647a391f4a3b72f4b857f5088203a3c42f6e1131f0e836286b  research/packets/dos_aciertos/informe.md
bb857d5c19cc874a6da6b6d536047a564458b5186cb3d0da6911f028ddfc6d36  research/packets/reciprocidad_cruces/informe.md
9b6012a718462c225cd8f13875b8c88d6539f0fdf0ffcdb36d277394c4094cc2  research/reviews/lectura_dos_tramos/informe.md
d442ec37171b3430645335e6fba8d23b5049ec90d9f9ea7d51986d104a95df59  research/packets/energia_recortada/informe.md
f1e22704163c104fb77989736a01ec5529f59079a3a8e11e2fa09a8c28762349  research/packets/descuento_general/informe.md
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
~~~

El [control independiente](control.py), SHA-256 `99697222af1f6ce31cac9787a90e4118cedacfa9b43ae113c9fd3c478a4e9031`, usa solo la biblioteca estándar. En Linux x86_64, Python 3.12.14 y Git 2.56.1, ejecuté las cuatro combinaciones por programa.

~~~sh
export PYTHONDONTWRITEBYTECODE=1
for f in research/packets/traslado_unico/verificar.py research/reviews/lectura_traslado334/control.py research/packets/dos_aciertos/verificar.py research/packets/reciprocidad_cruces/verificar.py
do
  python3 "$f"
  python3 -O "$f"
  python3 "$f" --self-test
  python3 -O "$f" --self-test
done
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_traslado334/informe.md
git diff --no-index --check /dev/null research/reviews/lectura_traslado334/control.py
python3 tools/check_public.py
~~~

Resultados normales con código 0 y negativos con código 10, idénticos con y sin optimización y sin diagnósticos por la salida de errores. Para los dos programas de B-334, primero el del autor y luego el de lectura, obtuve

~~~text
CONTROL_OK (-38015, -36180, 17420, (10200, 10330, 10130), 32220, 820) 644 256 (54, 48, 18)
VIOLATION: se rechazaron curvatura ventana colisiones constante traslado partición sin reposición
CONTROL_OK (-38015, -36180, 24800, 25600, 10200, 10330, 10130, 32420, 1220) (210, 272, 5680) (15497, 11666, 16125) (24, 6) (32, 224, '4/3', '55/18') (27, 136, 12, 3) (240, 288, 1920) 1295 (511, '26/27')
VIOLATION: frecuencias, cola, curvatura, modo, independencia, diagonal, monotonía, dos colores, fase, reposición, expansión
~~~

* El primer grupo del control independiente compara exponentes en cienmilésimas. Los dos últimos exponentes incluyen $k^2,k^4$. El segundo cuenta 210 aciertos con ambos modos móviles, 272 con un denominador libre y 5680 diferencias segundas contrastadas por la identidad racional exacta. La mutación de frecuencias eleva $M$ a exponente $0.072$ y la de cola quita el margen estricto de la ventana.
* Para tres parejas de etiquetas de $\{5,7,11,13\}$, con $H=157,M=3$, se evalúan dos desarrollos del segundo momento en el cuerpo de 20021 elementos con raíz 81 de orden 5005. Se controlan el orden y la primalidad, los casos de cero, uno y dos extremos compartidos y el carácter triangular. El signo del exponente y todos los coeficientes entran en la identidad. Sustituir la esperanza de un producto de dos parejas disjuntas por el producto de sus esperanzas altera el resultado. Esta prueba polinómica no estima sumas complejas.
* Con 24 sitios múltiplos de $137\cdot317$ en $[1,2000000]$, cada uno con un color adicional y otra etiqueta propios, la suma diagonal por el extremo 317 alcanza 6. Para los demás colores de cada sitio la contribución con 137 es $1/4$. En otro ejemplo aritmético en $[1,2400]$, los sitios $1,144,342$ permiten comprobar los pesos, las 32 muestras, las 64 pruebas por subconjunto de colores y el recorte real del color 17. En 224 casos la forma crece al suprimir esa coordenada. Las 27 elecciones de dos colores en esos sitios producen 12 conflictos simples y 3 dobles en total, con 136 partes supervivientes contando las repeticiones entre elecciones.
* El filtro recorre 240 modos próximos a cero, 288 colisiones y 1920 representantes interiores en tres módulos. Para el anexo se comprueban 1295 entradas del segundo momento de la elección sin reposición. Un plano afín de orden tres, con masas iguales y Gram $3I+\mathbf1\mathbf1^{\mathsf T}$, contrasta la deducción de la cota de colores ausentes en las 511 partes no vacías. Sustituir $k$ por $k^2$ en esa deducción falla. Estos ejemplos comprueban identidades finitas, sin reproducir las escalas asintóticas.

`git diff --check` dio código 0 y los dos cotejos sin índice dieron 1 por diferencia de contenido, sin avisos de espacios. El control público dio código 0 para 2977 archivos, 515 módulos, 307 lemas y objetivos, 193 investigaciones y 3 reservas. No ejecuté Lean. El siguiente ensayo es contrastar en las progresiones $x=y_{q,l}+jql$ cuántos colores quedan sin visita al elegir una parte común tras conocer todas las clases. El anexo propone una escala precisa para ese ensayo. Faltan la revisión independiente de esa extensión y el argumento aritmético de exclusión.

---

## Anexo A · Una restricción para partes de tamaño $L/k$

**Propuesta del revisor, sin revisión independiente ni autorización de uso.** Para el argumento por contradicción se puede elegir $k$ lento. Supongo adicionalmente
$$
 k^2 w\to0,\qquad k\le n^{0.00002}.
$$
Sirve la parte entera de $\min(w^{-1/3},n^{0.00002})$ con la convención del infinito. No impongo hipótesis nuevas a las clases. Pongo $c_n=s_Q^2/(2s_R)$.

Propongo que se puede obtener en B-334 un único reparto con $|X_0\setminus X|=o(L/k)$ y un subconjunto $R'\subset R$, $s_{R\setminus R'}=o(1/k)$, tal que cada sitio de $X$ lleva $(1-o(1))k$ colores de $R'$ y los $k$ de $R$. Escribo $P(x)$ para sus $k$ colores. Para todas las familias reales $f$ a la vez se tendría

$$
 \sum_{x\in X}\left(\sum_{p\in P(x)\cap R'} f_p\right)^2
 \le (c_n+o(1))\,kL\sum_{p\in R'}\frac{f_p^2}{p},
 \qquad \sum_{p\in R'}\frac{f_p}{p}=0 .                       \tag{A1}
$$

En particular, sea $U(Y)$ el conjunto de primos de $R$ cuya clase trasladada no visita ningún sitio de $Y$. Para toda parte $Y\subset X_0$, **incluidas las partes pequeñas**, el mismo candidato debe cumplir

$$
 \boxed{\quad
 \sup_{Y\subset X_0}
 \left(1+k\frac{|Y|}{|X_0|}\right)\frac{s_{U(Y)}}{s_R}
 \le 1+o(1).\quad}                                               \tag{A2}
$$

Vale incluso contando como ausentes los colores sin asignación en $Y\cap X$. Para $|Y|\sim |X_0|/k$, (4) por sí sola permite un error mayor que todas las asignaciones de $Y$ juntas. (A2) exige que al menos la mitad de la masa de los colores, salvo $o(1)$, esté asignada en esa parte. Para las clases completas se obtiene más en (A5).

### A.1. Norma antes del redondeo

Se puede pagar una escala más fina en las coordenadas apartadas. Sean $e_p=\sum_I 1_A X_p$ y $D_{ps}$ como en §4. Por (R1),

$$
 \mathbf E\sum_p\left(e_p+\sum_s |D_{ps}|\right)
 \ll n(w+n^{-0.00355})=o(n/k^2).
$$

Elijo $\epsilon_n\to0$ suficientemente despacio y retiro provisionalmente los $p$ para los que el paréntesis supera $\epsilon_n n/(kp)$. La masa retirada es $o_{\mathbf P}(1/k)$, por ejemplo tomando $\epsilon_n$ la raíz de $k^2(w+n^{-0.00355})$. Sea $\Pi$ la proyección ortogonal sobre los vectores $z$ soportados en lo restante con $\sum z_p/\sqrt p=0$. Depende de $T$ y queda fija antes de las monedas.

Para $z$ unitario en ese espacio, (7) se refina por la misma expansión, con $f_p=\sqrt p\,z_p$ sin cota de supremo. En $\sum_{x\in A}(\sum f_p X_p)^2$ la diagonal cuesta $\le\epsilon_n n/k$, el principal cruzado es no positivo por el centrado y el error del resto chino es $O((\sum|f_p|)^2)=O(n^{2v})$ por Cauchy. Como $d^2/r^2$ está acotado en $G$, se tiene $z^{\mathsf T}(\sum_e A_e)z=o(n/k)$. La perturbación por $\rho$ cuesta

$$
 \left|\sum_{p,s}f_p f_sD_{ps}\right|
 \le\sum_p f_p^2\sum_s|D_{ps}|\le\epsilon_n n/k,
$$

usando simetría y $2|f_pf_s|\le f_p^2+f_s^2$. Así $\|\Pi A_\rho \Pi\|=o(n/k)$, uniformemente en $T$.

Aplico la selección de §4 a $\Pi A_e \Pi$. En el primer paso cada coeficiente tiene norma $O(n^v n^{-0.0498})=O(n^v/k)$ por compresión y (11). La media tiene norma $o(L/k)$ por positividad. En el segundo paso se aplica la cuerda exponencial a $kZ_{pq}$ porque $k w_{p,e}\le1$. Su media es $O(k n^{-0.0498})$. La misma elección $0.02\log n$ descarta $k Z_{pq}>800$ para algún par con probabilidad $O(n^{-14})$. Fuera de la excepción el coeficiente tiene norma $\le800 n^v/k$. Por (13) en ambos pasos, $n^v\log n=o(L)$ y el coste $O(n)$ en la excepción, resulta

$$
 \left\|\Pi\left(\sum_e\xi_e A_e\right)\Pi\right\|
     =o_{\mathbf P}(L/k).                                          \tag{A3}
$$

Precisamente, al dividir (13) por $L/k$, la primera aplicación deja media de norma $o(1)$ en esas unidades y la segunda permite Jensen con esa media. La partición auxiliar se elimina por convexidad como antes. Eliminar incidencias completas preserva (A3) por positividad.

### A.2. Contabilidad a precisión $L/k$

Sea $W_p^0=\sum_e w_{p,e}$ antes de muestrear. Rehago la comparación de B-332 §3 con el error explícito de retirar aristas no admisibles.

$$
 \sum_p |W_p^0-c_n n/p|
 \ll n\left(\sqrt{w+n^{2b-1}}+kw+n^{-0.0019}\right)=o(n/k).
$$

En $A$ comparo $d^2$ con $\lambda^2r^2$ por (5) y Cauchy contra $d+\lambda r$, de segundo momento acotado por parejas. Los lineales cuestan $O(nw)$ y el $d(d-1)$ fuera de $G$ cuesta $O(n(kw+n^{2b-1}))$. Las aristas inadmisibles cuestan $O(n^{0.734+1-2v})$. Al repartir los errores por $X_p/r$ en $r>0$, el término de referencia es $\lambda^2\sum_I X_p(r-1)/2$. Difiere de $c_n n/p$ en $O(n/p^2+|R|)$ por el resto chino. Esto da la cota, pues $k\sqrt w\to0$.

Para $W_p^1=\sum_e \xi_e w_{p,e}$ la diferencia de la media condicional respecto de $\beta^2 W_p^0$ cuesta en suma de módulos $\le\beta^2\mathcal D=o_{\mathbf P}(L/k)$ por (R1). Las monedas de aristas disjuntas son independientes dado $T$. La suma de las varianzas condicionadas, en esperanza, es

$$
 O(L/k+L n^{-0.0458}).
$$

En efecto, la diagonal usa $w_{p,e}^2\le w_{p,e}/k$ y la media de dos módulos. Las aristas con un extremo común usan (15). Por Cauchy la suma esperada de desviaciones absolutas es $O(\sqrt{|R| L/k})=o(L/k)$, porque $k n^{v-b}\to0$.

Los descartes previos al redondeo cuestan $o_{\mathbf P}(L/k)$ en cantidad de incidencias. Los exteriores de la ventana cuestan $O(L n^{-0.0001})$ en esperanza, los bordes $O(L n^{-0.001})$, fuera de $G$ se paga $O(L(kw+n^{2b-1}))$ y las aristas excluidas por filtros cuestan $O(L n^{-0.0004})$ con alta probabilidad. Para los terceros se conserva $O(n^{0.156})$. Por ello el conjunto $X^-$ antes del redondeo satisface $|X_0\setminus X^-|=o_{\mathbf P}(L/k)$. Cada retirada de una incidencia de $G$ cuesta uno en la masa de colores. Para $W_p=\sum_{x\in X^-}u_{x-T,p}$ se tiene entonces

$$
 \sum_p|W_p-c_n L/p|=o_{\mathbf P}(L/k).                         \tag{A4}
$$

Se fija una realización con (A3), (A4), todas las condiciones anteriores y los costes de conflictos con los factores $k^2,k^4$ de tamaño $o(L/k)$, permitidos por §6. Se retiran además del conjunto provisional los $p$ con $|p W_p/L-c_n|>\delta_n$ para $\delta_n\to0$ suficientemente despacio. Por (A4) el conjunto $R'$ resultante tiene $s_{R\setminus R'}=o(1/k)$ y $\sum_{p\notin R',\,p\in R}W_p=o(L/k)$. Los vectores centrados y soportados en $R'$ pertenecen todavía a la imagen de $\Pi$.

### A.3. Redondeo con control de la norma

Sea $\Pi'$ la proyección análoga para $R'$. En $x\in X^-$ uso los pesos $u_p=u_{x-T,p}$ y $v_p=\sqrt p\,u_p$. Sea $g_x$ el vector de coordenadas $\sqrt p\,1_{p\in P(x)}/k$ en el sorteo de §6. La ley sin reposición da exactamente

$$
 \mathbf E g_xg_x^{\mathsf T}=(1-\theta_x)vv^{\mathsf T}
      +\theta_x\operatorname{diag}(p u_p),\qquad
 \theta_x=\frac{r-k}{k(r-1)}\in[0,1/k],
$$

donde $r$ se evalúa antes del traslado y $k\ge2$ eventualmente. Esto se comprueba entrada por entrada usando las dos probabilidades de §6. Por (A3), (A4) y la cota individual en $R'$,

$$
 \left\|\mathbf E\sum_{x\in X^-} \Pi'g_xg_x^{\mathsf T} \Pi'\right\|
 \le o(L/k)+(c_n+\delta_n)L/k .
$$

Las matrices por sitio son independientes, positivas y de norma $\le n^v/k$. La versión de (13) para matrices independientes de §4 da error esperado $o(L/k)$. Por Markov se logra a la vez esta cota con error $o(L/k)$, la simultaneidad de (4) y $o(L/k)$ conflictos. Como el número esperado de usos fuera de $R'$ es $k\sum_{p\notin R',\,p\in R}W_p=o(L)$, se puede exigir también que ese número sea $o(L)$. Se borran los sitios en conflicto y aquellos con más de $\delta'_n k$ colores ajenos a $R'$ para $\delta'_n\to0$ suficientemente despacio. El coste sigue siendo $o(L/k)$ sitios. Las formas positivas solo disminuyen. Probar la forma resultante en $z_p=f_p/\sqrt p$ y multiplicar por $k^2$ da (A1).

### A.4. De la norma a las clases ausentes

Sea $U\subset R'$ de masa $a>0$ sin usos en $Y\cap X$, $s=s_{R'}$. En (A1) tomo $f_p=1_U(p)-a/s$. Su norma ponderada al cuadrado es $a(1-a/s)$. En $Y\cap X$ la suma en cada sitio tiene módulo al menos $(1-o(1))ka/s$. Como $c_n Ls=(1+o(1))|X_0|$, resulta

$$
 (1-o(1))\,k\,\frac{|Y\cap X|}{|X_0|}\,\frac as \le 1-\frac as .
$$

Esto da (A2) al usar $|X_0\setminus X|=o(L/k)$ y $s_{R\setminus R'}=o(1/k)$, uniformemente incluso al multiplicar los errores por $k$. El caso $a=0$ es inmediato. Toda ausencia de la clase entera implica ausencia en el reparto.

### A.5. Las clases completas antes de elegir colores

Si $U(Y)$ mide ausencia de visitas de las clases y no solo ausencia en el reparto, la cota sin redondear (A3) da una exigencia más fuerte en la misma realización.

$$
 \boxed{\quad\sup_{Y\subset X_0} k\,\frac{|Y|}{|X_0|}\,
               \frac{s_{U(Y)}}{s_R}=o(1).\quad}                        \tag{A5}
$$

En efecto, sea $a=s_{U(Y)\cap R'}$, $s=s_{R'}$ y $f_p=1_{U(Y)}(p)-a/s$ para $p\in R'$, extendido por cero. En los sitios $x\in Y\cap X^-$ la suma $\sum_p f_p u_{x-T,p}$ vale $-(a/s)h_x$ con $h_x=\sum_{p\in R'}u_{x-T,p}$. Puesto que $0\le h_x\le1$ y $1-h_x^2\le2(1-h_x)$, la suma de $1-h_x^2$ en todo $X^-$ es a lo sumo dos veces la masa de $W_p$ retirada en A.2, es decir, $o(L/k)$. Por la inclusión de $X^-$ en las incidencias de (A3), aplicando esa cota a $z_p=f_p/\sqrt p$ se obtiene

$$
 \left(|Y|-o(L/k)\right)\frac{a^2}{s^2}
 \le o(L/k)\, a(1-a/s).
$$

Si $a>0$, dividir por $a$ da $|Y|a=o(L/k)$ uniformemente, y para $a=0$ es inmediato. Se añaden los colores retirados con coste $|X_0|o(1/k)=o(L/k)$. Esta es (A5). La matriz antes de elegir los $k$ colores evita el término diagonal del redondeo en (A1).

**Ensayo discriminante.** Para $t,\eta>0$ fijos, si una familia $U\subset R$ de masa relativa $\ge\eta$ deja $\ge t|X_0|/k$ sitios simultáneamente sin visita, se contradice (A5). Se permite elegir $U$ tras observar las clases y medir en los sitios de todas las progresiones de pareja exacta sin conocer los colores asignados. También se puede tratar la obstrucción en los propios emparejamientos, donde (A2) pide masa relativa $>1/(1+t)+\eta$. No he probado que tal parte exista para todas las clases libres, ni que (A1) sea incompatible con las congruencias. El anexo no modifica la cota del #688.
