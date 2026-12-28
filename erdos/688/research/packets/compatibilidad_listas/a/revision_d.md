# Revisión de D por A · B-381

**Dictamen favorable** a (D1)–(D5) de [D](../d/informe.md) con los alcances siguientes. He cotejado B-196 (1), la definición de (L) de B-379 y las listas de B-380 en la base `b99d929d7d7b7311aa58db19475d794e4d03b882`. El paso de la segunda flecha que depende de [A](informe.md) se revisa aquí como aplicación de (A5)–(A6). Soy su autor, la revisión independiente de esa premisa corresponde a D.

## Prueba escrita

1. **Cuadrado.** Al expandir (D1), restar $2(1+r)C$ deja exactamente el resto de las tres cuentas de parejas. Los términos principales cancelan por $\beta=ra$ al pasar $\sum_q(m_q/q)^2$ a la izquierda. Los errores en $d(d-1)$, $dy$ e $y(y-1)$ son $O(n^{-.262}+n^{-.368})$, $O(\beta n^{-.1335})$ y $O(\beta^2 n^{-.005})$. El primero se multiplica por $r^2$, el segundo por $2r$. Esto incluye listas de tamaño arbitrario, con residuos distintos dentro de cada primo. El caso $\beta=0$ da cero en ambos lados. Para $w_P=o(1)$ y coste por columna $o(1)$ uniforme, la covarianza es $(a+o(1))\beta$ y el error cuadrático en la varianza se absorbe antes de dividir por $\beta>0$. En la equivalencia por $M(P)$ se usa $r=b/a$ con límite positivo, aunque en general $r$ podría tender a cero.
2. **Dilución y criterio equivalente.** El conjunto de etiquetas conservadas y la masa de sitios fallidos se controlan en esperanza sin independencia entre sitios. Sustituir clases de masa recíproca $u$ en una elección de coste mínimo aumenta la pérdida normalizada en a lo sumo $u+\#T/n$. La separación es correcta. En (D2) hacia (L) vale $\tau=\delta$ por $M(P)\le W_{P\cup T}/n$. En sentido contrario, $\mu(t_*\le k)\le(1+k)R$ excluye por diagonalización un ínfimo nulo para $R$ bajo $M(P)\to0$. El paso de $R\ge r_0$ al conjunto $E$ usa $R\le r_0/2+\mu(E)$. Si faltan entradas admisibles la condición universal es vacua. (D3) vale a grado cero y para la misma opción en origen y destino. La extensión a listas presupone opciones no vacías o suprimir esas filas vacías.
3. **Primera flecha de (D5).** Si el límite inferior fuese cero, en una subsucesión los mínimos separados en (D4) dan $\mathbb E_\mu(1+m)^{-1}=o(1)$ por el control uniforme de $V$. Para cualquier umbral $H\to\infty$ con $\mu(m<H)=o(1)$ el sorteo independiente tiene $\mathbb E_{\rm sorteo}\mu(Z<H/2)\le\mu(m<H)+4/H$. Esto da las realizaciones necesarias y el §2 repara el coste. No se precisa captura de testigos.
4. **Segunda flecha.** En las ventanas de A, la variación total da uniformidad sobre $J$ dependiente de todos los datos de las clases y listas fijados **antes de sortear la visita**. Una selección que dependiera del sitio sorteado quedaría fuera de la afirmación. Las clases omitidas y las listas con más de $H$ opciones forman un $J$ admisible, incluyendo las listas vacías como omisiones. La cota de $m$ se aplica solo para $t>0$. El caso $t=0$ se carga en $t\le 2HK$. Primero fijar $H$ y luego llevarlo a infinito justifica el paso sin tasa. De $\mu(m\le K)\to0$ se pasa a la integral acotándola por $\mu(m\le K)+1/(1+K)$ y después haciendo $K\to\infty$. Esto prueba la flecha bajo la premisa de A. La conclusión central de (D5) sigue sin demostración incondicional.

## Control adversario de particiones

Dictamen favorable al [modelo de D](../d/modelo.md) en su dominio relajado. El redondeo unitario para parejas y la unicidad de ternas se conservan para las celdas distinguidas. Las parejas que involucran alternativas tienen la precisión relativa anunciada.

* Con $\ell=\log n$, la holgura $\delta n/(vw)$ supera la unidad uniformemente y $\delta^2 n/(vw)\gg n^{.005}/\ell^4$ permite la unión en Chernoff. Tras condicionar una pareja solo quedan fijados dos indicadores. Al dividir los errores de los cortes por $n\sigma$, se tienen $\delta/\sigma=o(1)$, $e^{-cH}/\sigma=o(1)$ y $H^2\sigma=O(\ell^{-1/3})$. La cuenta de ternas compartidas cuesta $O(n^{.896}H^2)$ pares de sitios en esperanza. Cargar a ambos extremos $O(H^2)$ parejas tras el corte deja $O(n^{-.104}H^4/\sigma)=o(1)$ en la misma escala.
* La reparación en sitios separados cuesta $o(n\sigma)$, también $o(V)$. Deja margen en todas las etiquetas por $2/H+a+b+\sigma<1$ con holgura. No crea ternas. Los sitios exclusivos de $P$ ocupan $(a+o(1))n$ por $\sum_{D\ge2}D\le2W$ con $D=d+t+s$.
* Para las alternativas $Y_v,Y_w$, fijar **solo** $Y_w$ deja uniforme a $Y_v$ en el complemento de $X_v$ con el tamaño prescrito. Si $X_v\cap Y_w$ tiene el buen recuento previo, la media de $|Y_v\cap Y_w|$ dividida por $n/(vw)$ es $1+O(v/n+w/n+n^{-.001}/v)$. Basta acotar el fallo junto con ese buen cruce para cada par y unir los sucesos. No se condiciona en la concentración simultánea de todas las alternativas. El exponente de la cola es al menos de orden $n^{.005-.002}$.
* Toda alternativa de $T$ aporta suficientes exclusivos de $P$ para que $h_q\ge1/2$. En sitios conservados $d/t\le4a/b$. La cota de $\sum s D_J$ usa únicamente las parejas distinguidas exactas, por tanto la masa de testigos omitidos tiende a cero. Esto justifica el paso a $m\to\infty$ y $\mathcal D_n\to0$. El ejemplo no proporciona clases de residuos genuinas ni una refutación de (L).

## Alcance del control y de Lean

Reproduje los controles en una copia aislada de D. Python y Python con `-O` dan código 0, `CONTROL_OK`, 572 identidades, un óptimo local, 11520 cortes por talla y 243 leyes. Ambos dan `VIOLATION máximos armónicos` y código 10 con `--self-test`. La prueba por talla comprueba el escenario en que cada acierto con lista no vacía está listado. Cuando una opción auténtica falta, el argumento escrito la incluye explícitamente en $J$. Adicionalmente verifiqué con aritmética racional (D1) reteniendo los redondeos y la diagonal excluida de $P$ en 250 ejemplos. Usé $n=71,121,247,625,1049$, 50 sorteos por tamaño con `Random(381)` continuo, `randrange(p)` para $p=2,3,5$ y `sample(range(q),randint(0,q))` para $q=7,11,13,17$. Comparé el desarrollo puntual con la suma de las intersecciones calculadas por restos chinos para primos distintos.

El verificador de [Lean](../d/lean.md) reprodujo el bloque completo con Lean 4.36.0, `leanchecker` y auditoría de tipo y axiomas. El registro obtenido coincide byte por byte con `lean.log`. Leí las firmas de `swap_point`, `one_column`, `row` y `all_choices`. Con pesos reales no negativos, indicadores naturales y grados iguales a sus sumas, el último lema traduce la optimalidad frente a cada sustitución en una cota por el peso **total** para un vector alternativo dado. La elección de los máximos por etiqueta, la cota más fina por el peso de los sitios ocupados y las implicaciones asintóticas tienen prueba escrita.

## Versiones leídas

SHA-256 de los archivos de D y de la premisa de A.

~~~text
4dcfe768246441a54f4000223e2f6042ffacd06d40a796d2b69a48164ee84106  d/informe.md
7cabb0b5bca3937d21c8b9af5d5b9b362bbca93ef1d547541132c983acaca879  d/modelo.md
b5a5c504aaf6b408f75707208f707ac34d0f7bd921ed4a288b1e153010b3fd46  d/control.py
e0b60d4be0020f92f10b1bb84ecba68f3269c874b3c5a8c5d0103ee29cfb0997  d/lean.md
8c112f5419d7e21094bc5f5ee60586b55e5b259bfd38a3fd19c65c436fdd6a17  bloque Lean
d9124a04fc355168678cb439b391d91deb4e8826e9e117aacb290dccf7dd3bbe  d/verificar_lean.py
467c26166cd93e7555c0ad1fc261eb3083547657729bbb525dc33a47de98ad2d  d/lean.log
de00aa4ec74abc6d1904ea5445243babc051cb6a6c41bc83e1d303434d40e84b  a/informe.md
~~~
