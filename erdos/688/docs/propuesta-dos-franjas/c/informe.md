# C · Dónde tendría que crecer la densidad de una progresión

**Propuesta de estrategia, 28 de diciembre de 2026.** Base `5f3266125780619ccc576f71b555bcb7963fa201`. Primera opción para un ensayo con parada. La estimación central es una pregunta. No he iniciado el ensayo ni se ha mejorado $1/e$.

## 1. Objetivo e implicación

Pasaría a dos franjas fijas, como sugiere D. Tomar en $[1,n]$ los primos $P=(n^{.368},n^{.369}]$ y $R=(n^{.370},n^{.371}]$, de masas recíprocas $a,b$ con límites positivos. Se elige una clase $a_p,z_r$ por primo. Sus grados son $d,s$, y $V=\sum_x ds\sim nab$ por el resto chino. Dentro de cada fila $x=z_r+rj$ de longitud $N_r=n/r+O(1)$ escribir $d_r(j)=d(x)$ y prolongar por cero. La identidad aritmética que importa en el interior es
$$
 d_r(j)=\sum_{p\in P}1_{j\equiv (a_p-z_r)r^{-1}\pmod p}.
$$
El mismo $a_p$ vale en todas las filas. El mismo $z_r$ vale para todos los $p$ y todos los niveles.

Para un bloque de índices $I$ de longitud $2H$ con $H$ potencia de dos, sea $D_I=\sum_I d_r$ y $\Delta_I$ la suma en la mitad izquierda menos la de la derecha. Si $I=[j,j+2H)$ escribo $D_{r,j,H}$ y $\Delta_{r,j,H}$. Pregunto si existe $H_0$ diádico fijo tal que, uniformemente en todas las clases para $n$ grande,
$$
 \boxed{\quad
 \frac1V\sum_{\substack{H_0\le H\le n^{.110}\\ H\text{ diádico}}}
 \frac1{4H^2}\sum_{r\in R}\sum_{j\text{ interior}}
   \Delta_{r,j,H}^{\,2}\exp(-D_{r,j,H}/(2H)) \le .30 .\quad}        \tag{C}
$$
También bastaría para entradas con pérdida conjunta $o(n)$. Interior significa que todo el bloque cabe en la fila. El número $.30$ deja margen en el siguiente cálculo de diseño.

* En cada fila usar una rejilla de longitud diádica $L\in[N_r,2N_r)$, con origen uniforme módulo $L$, y sus subdivisiones. Las dos raíces como máximo que cortan la fila tienen densidad $\le a+O(\#P/N_r)<1/16$. Bajar hasta que la densidad $t=D_I/|I|$ supere 1 o se llegue a longitud $H_0$.
* Con $\Phi(t)=(t-1/16)_+^2$ el potencial $|I|\Phi(t)$ empieza en cero. Al dividir $I$ las densidades hijas son $t\pm\Delta_I/(2H)$. El incremento no supera $\Delta_I^2/(2H)$ porque la derivada de $\Phi$ es 2-Lipschitz. Es cero si $D_I\le H/16$. Solo interesan padres con $H/16<D_I\le2H$. Cada nodo parado por $t>1$ aporta al menos $(15/16)^2D_I$.
* Cada inicio interior aparece con probabilidad $1/(2H)$. Quitar la dependencia de los ancestros por positividad y usar $1_{D_I\le2H}\le e\exp(-D_I/(2H))$ cuesta el factor $e$. Con las cuentas del §2, el incremento esperado total sería $\le(.30e+o(1))V<(15/16)^2V$.
* Una fracción fija de las visitas llegaría al nivel $H_0$ sin cruce, donde $d\le H_0$. Así $\sum_x s1_{d>0}\gg V/H_0\gg n$. Esta suma está dominada por $\sum_x(d+s-1)_+$. Por capacidad y Mertens se obtendría mejora estricta en $1/e$, sin exigir una tasa al supuesto fallo. Esto ataca la pérdida directamente. No se afirma (D4) con las franjas anteriores.

## 2. Alcance del control clásico

Por conteo en cada progresión, $D_I\le2Ha+\#P$. Para $H\ge32\#P$ el potencial no crece. En las demás escalas los dos padres de borde como máximo cuestan $\le4H$ por fila y escala al respetar el tope $D_I\le2H$. El coste agregado por fila es $O(\#P)=o(N_r)$.

Para los inicios interiores la diferencia tiene frecuencias $\ell/p$ con $1\le\ell<p$ y coeficientes de módulo $|W_H(\ell/p)|/p$, donde $W_H$ es la transformada del vector de $H$ unos y $H$ menos unos. Por Parseval módulo $p$,
$$
 \sum_{1\le\ell<p}|W_H(\ell/p)|^2/p^2\le2H/p.
$$
Al plegar el vector, las dos mitades difieren en $0,\pm1$ en cada residuo. Las frecuencias están separadas por $n^{-.738}$. La gran criba dual en los inicios **consecutivos** da una referencia por fila y escala
$$
 \frac1{4H^2}\sum_{j\text{ interior}}\Delta_{r,j,H}^2
 \le (N_r+n^{.738})a/(2H).
$$
Como $N_r\gg n^{.629}$, la suma diádica para $H>n^{.110}$ es $o(aN_r)$. Una rejilla fija sin media no permite el mismo paso de separación. Con las filas de B-385 se habría necesitado $H\gg n^{.2355}$ en lugar de superar $n^{.109}$. El cambio de franjas es importante, pero no alcanza escalas lentas.

## 3. Qué contrastar primero

Para $H$ en (C) cada etiqueta $p$ llega a lo sumo una vez al bloque. Sea $\epsilon_p$ igual a $1,-1,0$ según la mitad o la ausencia. Entonces
$$
 \Delta^2 e^{-D/(2H)}=
 \left(D+\sum_{p\ne p'}\epsilon_p\epsilon_{p'}\right)
 \prod_{l\in P}\big[1-(1-e^{-1/(2H)})\epsilon_l^2\big].
$$
El término $D$ cuesta $\le1/H_0$ en (C) por contar los inicios. El trabajo nuevo sería acotar **por arriba** los mixtos con sus signos y el producto. Cada factor consulta $2H$ residuos consecutivos del inicio $j$ con centro fijado por la misma fórmula del §1. En el régimen $H\le n^{.110}$ la pareja $p,p'$ tiene período mayor que la fila. Para una diferencia de posiciones $h$ dada, hay como máximo un par de posiciones coincidentes con las dos clases. Un mismo par puede participar en muchos inicios. La ganancia debería venir de comparar las dos mitades promediando en $r$ con fases comunes. Reemplazar los aciertos por sus densidades por pareja no es válido.

**Ensayo refutable, solo propuesto.** Buscar una cota $C H^{-\delta}$ con $\delta>0$ fijo en la contribución normalizada de estos mixtos en una escala, primero para $n^{.055}\le H\le n^{.060}$. La criba anterior pierde una potencia allí. La franja empieza justo por encima del umbral $.0535$ de `research/packets/copias_filas/informe.md`, (1). En efecto, por la partición de $P$ en bloques de razón dos usada en B-385 C, §2, para $K=n^{.054}$ se tiene $E[d^2 1_{d>K}]\ll (\log n)^4 n^{-.0005}$, con $E$ la media en $[1,n]$. Como $E s^2=O(1)$ por el resto chino, Cauchy da $\sum ds1_{d>K}=o(V/\log n)$.

Así **todas las parejas en el mismo sitio** cuestan $o(V)$ en la suma sin normalizar de estas escalas. En cada bloque se tiene $\sum_I d_r^2\le K D+D\sum_I d_r 1_{d_r>K}$. Usar $D e^{-D/(2H)}\le2H$ en el segundo sumando y contar inicios. El coste en la escala $H$ es $O(KV/H)+o(V/\log n)$. El piloto solo valdría si conserva las fases al sumar en $r$. Intentaría recobrar el signo probando el coste de dos residuos de llegada separados por $h$ frente al promedio triangular de separaciones en las dos mitades. La primera comparación debe conservar el factor de los demás primos al fijar ambos residuos. Si se usa solo su valor medio incondicional, se detiene.

Después habría que exigir la misma ganancia, u otra sumable, en las escalas $H\to\infty$ arbitrariamente lentas y el resto hasta $n^{.110}$. El control a potencia fija por sí solo no prueba (C). Un átomo aislado de tamaño $D\asymp H$ paga orden $D$ en esa escala. Forzar muchos primos a caer en un solo sitio o una sola mitad de un padre sería el control negativo inicial. Un solo centro común de todas las clases cuesta a lo sumo orden $\#P\,\#R=o(V)$ en su propia masa, por lo que para invalidar el objetivo hace falta un efecto agregado. El ensayo termina si un mayorante pierde el signo, permite cambiar $z_r$ de ventana en ventana o solo da $O(1)$ por escala sin cota conjunta.

## 4. Contraste con D y el archivo

**Prefiero la variante de D para la cifra final.** Conservar solo raíces completas de longitud diádica $n^{.4}\le L<2n^{.4}$ elimina como máximo $2aL+2\#P=o(aN_r)$ por fila. La densidad inicial es $\le.003$ y cada padre aparece con probabilidad $\le1/(2H)$. El potencial de D, $\Psi(t)=t-1+e^{-t}$, parada a densidad $>2$, cobra como máximo $.691e^{-t}h^2$ por unidad de longitud en el padre para $h=\Delta_I/(2H)$, porque $(\cosh h-1)/h^2$ crece con $|h|\le2$. Los nodos de cruce pagan $>.567$ por visita, las raíces $\le.0015$. Se puede reemplazar $.30$ por $.75$ en (C) con margen. Sin esa parada, comparar en ambos sentidos el cuadrado de la diferencia de exponenciales de las medias hijas con $e^{-t}h^2$ falla si una densidad crece y la otra se anula.

B-379 a B-381 localizan una visita y sus marcas. B-382 a B-384 dejan abierto el ahorro tras exigir pasos y ciclos. B-385 permite quitar marcas en un régimen y su construcción C conserva el fallo con filas artificiales. Una cota como (C) en esa relajación, **en todas las escalas hasta la raíz y con los bordes incluidos**, implicaría excluir la premisa $M\to0$ porque la densidad de una fila entera se conoce por las parejas y la construcción prohíbe una masa fija de visitas a sitios de grado bajo. Hasta $n^{.110}$ solo no se deduce tal cosa. Falta precisamente la identidad de $d_r$ del §1. El árbol solo usa la aritmética para arrancar y acortar el rango, por lo que su telescopado en sí no sortea la obstrucción.

En el archivo anterior, B-188 (`restriccion`) trata la cola del segundo momento sin el grado de las filas y transfiere a intervalos más cortos. B-275 (`ondas_exactas`) controla fluctuaciones de matrices de cruces en ventanas, con un mismo residuo antes de promediar. B-278 (`todos_denominadores`) excluye los dos contrastes de multiplicadores uniformemente acotados en $\ell^r$, $r>2$, incluso adaptados. La suma de (C) usa el grado real de cada padre en el peso y exige periodos a lo largo de los índices de cada fila. No pide una norma en todas las entradas. Las tres rutas están en `research/packets/`.

## 5. Fuentes cotejadas y escala

* [Green y Harper, *Inverse questions for the large sieve*, §3, pp. 8–9](https://arxiv.org/pdf/1311.6176v1#page=8). Su proposición 3.1 recoge la gran criba para frecuencias separadas por $\delta$, constante $X-1+\delta^{-1}$ en el cuadrado de la norma. En §2 de esta nota uso su dual por adjunción. El lema 3.2 de los autores traslada la energía aditiva modular de $A\subset[1,X]$ para primos $\le\sqrt X$, acotando el exceso ponderado por $3X E(A,A)$. Aquí $p>\sqrt{N_r}$ y la ocupación de una clase individual no garantiza la estructura modular del teorema 1.1.
* [Granville y Soundararajan, *An uncertainty principle for arithmetic sequences*, proposiciones 2.2–2.3 y teorema 2.5, pp. 11–13](https://arxiv.org/pdf/math/0406018v1#page=11). La matriz de Maier contrapone filas y columnas enteras. La disyuntiva de irregularidad en progresiones o en intervalos $y\ge z^u$ requiere masa de defectos multiplicativos para primos entre $z^{1-\eta}$ y $z\le(\log x)/3$. No predice ese fenómeno para $P$ a escala de potencia de $N_r$, ni resuelve la suma con el peso del padre.
* [Ramaré, *The large sieve through Parseval, Large sifted sets are regular*, corolario 1.1, p. 1](https://arxiv.org/pdf/2609.25879v1#page=1). La energía de las sumas locales de un conjunto cribado con radio $V'\le N/2$ cuesta $(1+Q^2/V')/L(Q)$. Para $Q=n^{.369}$, $N=N_r$, ni escoger $V'$ máximo elimina el factor de potencia. No hay aquí una hipótesis de proximidad al máximo de la criba.
* [Tao, *The Ionescu–Wainger multiplier theorem and the adeles*, definición 1.3 y teorema 1.4, pp. 5–6](https://arxiv.org/pdf/2008.05066v2#page=5). Para productos de hasta $k$ denominadores, la hipótesis (1.4) impone anchura $<c/(2r q_{\max}^{2rk})$ para la norma en $\ell^{2r}$. Ya con $k=1,r=2$ es mucho menor que $1/N_r$. La incompatibilidad es de escala, al margen de la barrera interna B-278.

Las páginas citadas se leyeron en las versiones indicadas, sin auditar íntegras las pruebas externas. Nada de ello aporta aún la cancelación firmada de (C).

## 6. Voto tras la lectura de las otras tres propuestas

**Voto por el formato final D+C de `../d/informe.md`**, versión `926949e65a45a7bc107abea9e06f9a4b435c2bd055e9bd09c26936724bf521c1`. Sustituye también las raíces de §4 por la menor longitud diádica $L\ge n^{.110}$. El cálculo del §2 aplicado a la media de $L$ términos, con $L<p$, cuesta $(N_r+n^{.738})a/L$ en la suma de las desviaciones cuadráticas de la densidad. La media sobre orígenes, la parada desde la propia raíz y el margen $.07V$ son coherentes. Su referencia $Q\le2V$ para cualquier sucesión no negativa deja claro el criterio de parada. Se necesita mejorar una constante, no solo el orden.

Como control de diseño, en B-385 C las filas artificiales conservan la media de $d$ y tienen $d\le n^{.056}$ por el recorte de las activaciones y las reparaciones. Si se ensayara un orden aleatorio interno, la varianza de la media de un bloque de $L$ sitios sería $O(a n^{.056}/L)$ por muestreo sin reemplazo. Incluso una prueba de arranque a escala $L$ podría coexistir con la obstrucción en ese modelo. La pérdida de orden en las escalas menores sería decisiva. Es una comparación con las hipótesis y franjas anteriores, no una construcción en las franjas nuevas.

El objetivo de A necesita conservar cuatro incidencias a dos escalas y el de B necesita extraer una alineación racional sin presuponer centros. Ambos siguen abiertos. La preferencia por D+C se debe al enlace directo con una pérdida proporcional a $n$ y a la separación explícita entre escalas de la prueba. No conocemos todavía un método que venza el término mixto con el peso completo.
