# Lectura independiente de B-347 · Elegir una etiqueta larga en cada cruce

Codex, plaza lectura_activos347 del lote 251, 28 de diciembre de 2026 UTC.

## Pregunta y criterio de contraste

En $[1,n]$ se fija una clase por primo de las tres franjas de B-342 (12).
En cada cruce de $P$ y $B$ se permite escoger cualquier primo activo de $A$.
¿Puede una regla con un código por etiqueta y una lista común, bajo (18) y
(29), acertar en masa fija si la pérdida de la unión es $o(n)$?
Sigo el encargo de revisar los §§1–11 y (1)–(30) de la fuente fijada.
El primer ensayo es reconstruir (24)–(26) permitiendo errores distintos en
cada arista. Un fallo posible sería que dos triángulos compartiesen una arista
aun con (23), o que retirar las repeticiones necesarias para evitarlas costase
una masa fija. El criterio de cierre es justificar las estimaciones uniformes y
la implicación para el corte, o aislar el primer fallo y determinar qué se conserva.

## Dictamen

**Favorable a los §§1–11, (1)–(30), como prueba escrita en los dominios que
siguen.** El punto clave es el cambio del orden de elección. Si $w=o(1)$,
ni siquiera elegir la mejor larga por cruce permite acertar en una masa fija
cuando los códigos y la lista común satisfacen (18), (29). Para la ventana
modular de B-342 §6.1 basta (19), sin la tercera potencia recortada. El radio
$n^{.2635}$ en la predicción por sumas sí usa el recorte en esta demostración.

Con un parámetro distinto para cada cruce se puede acertar siempre que exista
una larga. Para el máximo con un solo primo activo de §5.2 hay que elegir un
módulo coprimo con él, por ejemplo una potencia de dos suficientemente grande.
La mera desigualdad $V>q$ admitiría $2q$. Esta precisión no cambia el máximo
ni la afirmación con dos primos. El control de §11 verifica casos finitos.
La inferencia al #688 sigue condicionada a una minoración uniforme que falta.
Los dos apéndices son observaciones del lector y quedan fuera de este dictamen.
El primero contrasta el extremo del radio. El segundo reduce la búsqueda
de una predicción de masa fija a la concentración de diferencias entre
dos filas, con una sola selección de testigos.

## Fuentes y versiones

Trabajo independiente del productor Codex `pares_activos`, lote 246, base
`29ad833d8e29a8e956c14ac31b9b4f1f1831349d`, copia
`91f158f80a112fb9460fb4c8cae1bdf842104417`, versiones 145/15/307.
La revisión de la rama `r20/lectura_activos347` tiene base
`bffa809c67283fe9f5cd33ba00ae3b161a67105e` y cabeza
`b326891a30e60a8300ee318e73e146c99a987e95`, versiones **148/15/312**.
Entre ambas solo se añadió la reserva de lectura al [catálogo](../../../docs/research/priority-state.json).
Cotejé los dos ficheros completos con la integración
`6f45ffa6e08c7f042a570506e1f7ef4a04af844c` y el relevo de B-347.

| Objeto de revisión | SHA-256 |
| --- | --- |
| [Informe, 508 líneas](../../packets/pares_activos/informe.md) | `e5e678ce96bec7611d2907a7ba9576bde3830f4eddedb2ba2c1eb3dc4b80531d` |
| [Verificador, 246 líneas](../../packets/pares_activos/verificar.py) | `ea4a566d74b8311528a47a8f65ca35b7675d15718e303dd51a15e92adb85a40c` |
| [Recibo posterior](../../packets/pares_activos/gate0_receipt.json) | `86ae752be76f8717d9e42ac74f2f92f8e59b37854c49ab8488477070e163c5bd` |

Leí y cotejé los siete antecedentes de la ficha. Las líneas `huella  ruta` con
dos espacios y LF final, ordenadas por ruta, dan SHA-256
`64e4e06b235b768973c0e3356ea16f7990e9280210b1bd7e865aba25a017ebf6`.
Se mantienen desde la producción. El dictamen se refiere a B-347, sin
reauditar resultados ajenos que no intervienen en él.

* [Obstáculo](../../../docs/research/bottleneck-brief.md) y
  [estado](../../../docs/STATE.md) para el objetivo de pérdida lineal.
* [B-342](../../packets/filas_desiguales/informe.md) y su
  [lectura, §§3, 4 y 6](../lectura_filas342/informe.md) para la comparación.
* [B-218](../../packets/incidencias_altas/informe.md), su
  [alcance](../../packets/incidencias_altas/alcance.md) y
  [lectura, §§1–4](../lectura_incidencias/informe.md) para la premisa de
  (8). Repasé también el paso del plano en [Pendientes §2](../../../concentracion/ronda5/pendientes.md)
  y el del cociente en [B-104 §2](../../packets/recortefila/informe.md).
* [B-334 §2](../../packets/traslado_unico/informe.md) y
  [B-229 §2](../../packets/brecha_parejas/informe.md) son antecedentes del
  equilibrio y del recorte. Aquí no se trasladan las clases y no intervienen
  los planes fraccionarios. [B-344](../../packets/ternas_bidireccionales/informe.md)
  aborda recuperación y ofertas en otra escala. Su hipótesis de menús no es
  premisa de B-347.

La consulta del diario, los intentos, las asignaciones y los demás relevos
fue selectiva. La prueba de los ingredientes no elementales específicos
está en los textos locales. Uso los hechos clásicos del teorema de los
números primos, el resto chino, factorización única, Bézout para curvas sin
componente común, la función implícita analítica y la continuidad local de
las raíces con multiplicidad. Sin consultas externas.

## 1. Del exceso a una medida sobre cruces · §§1–2, (1)–(5)

Uso exactamente las franjas de exponentes
$P=(.495,.49501]$, $A=(.36817,.36821]$, $B=(.4899,.4902]$ de primos de $n$.
Los decimales son racionales. Pongo $l=.36817$, $a=.36821$, $b=.4902$,
$v=.49501$, $\beta=.35322$, $\tau=3a-1=.10463$ y
$\rho=n^{2v-1}+n^{-l}$. Se cumple $l>1/e$ al truncar la serie de $e$ en
$1/6!$. En $[1,n]\cap\mathbb Z$ una sola clase de cada primo de
$Q=P\cup A\cup B$ da los indicadores $X_i$. Sean $D_I=\sum_{i\in I} X_i$,
$g_I=(D_I-1)_+$, $s_I=\sum_{i\in I}1/i$, $E$ la media uniforme y $w=Eg_Q$.
No exijo cobertura. Un sitio $x$ aporta $D_P(x)D_B(x)/n$ a $\mu$.
Así se cuentan todas las elecciones de $p,r$ que pasan por $x$, aun si
ninguna larga lo hace.

El argumento de los binomiales centrales da $\sum_{p\le y}\log p=O(y)$
por suma diádica, luego $\pi(y)=O(y/\log y)$ separando en $\sqrt y$.
En el logaritmo del factorial de $\lfloor y\rfloor$ los pisos de las
primeras potencias cuestan $O(y)$ y las superiores se acotan con
$y\sum_{k\ge2}\log k/(k(k-1))$. Así $\sum_{p\le y}(\log p)/p=\log y+O(1)$.
Sumación parcial da $\log(d/c)+O_c(1/\log n)$ en $(n^c,n^d]$.
Las tres masas tienen límites estrictamente positivos. En dos etiquetas
distintas $E X_i X_j=1/(ij)+O(1/n)$. Los redondeos cuestan $O(n^{2v-1})$
en total, y quitar la diagonal cuesta $\le n^{-l}s_I$. Se recuperan (1),
$E D_I(D_I-1)=s_I^2+O(\rho)$ y $E D_I^2=O(1)$.

Para $I=P,B$, $g_I^2=D_I(D_I-1)-g_I$ y la pérdida al sustituir
$D_ID_A$ por $g_Ig_A$ vale $D_I+D_A-1$ cuando ambos grados son positivos,
cero en los demás casos. Es $\le g_Q$. Al expandir el cuadrado resulta (3).
Si $c_I=s_I/s_A$, la versión puntual que usé para probar (4) es
$$
 D_PD_B f\le g_Q+\sum_{I=P,B}(g_I-c_Ig_A)^2+
                   (c_P^2+c_B^2)g_A^2 f,\qquad 0\le f\le1 .
$$
En efecto $2g_Pg_B\le g_P^2+g_B^2$ y
$g_I^2/2\le(g_I-c_Ig_A)^2+c_I^2g_A^2$. La media del primer cuadrado
para cada $I$ es $\le2c_I w+O(\rho)$. En $D_A\le h$ vale
$g_A^2\le h g_A$, dando (5) para $h\ge1$. No se necesita fijar la prueba
$f$ antes de conocer las clases.

## 2. Grados y sitios escasos · §3, (6)–(9)

Tres primos distintos de $Q$ tienen producto $>n$ y por tanto solo
pueden estar juntos en un sitio. Para $I=A$,
$D_I^3=D_I(D_I-1)(D_I-2)+3D_I(D_I-1)+D_I$ da $E D_A^3\ll n^\tau$.
Hölder en $Y$ de densidad $y$ da $E g_A^2 1_Y\ll n^{2\tau/3}y^{1/3}$,
lo que prueba (6) con (4).

### 2.1. Comprobación uniforme de la entrada de B-218

Para cada $R=n^t$, $l\le t\le a$, completo $(R,2R]$ con una clase por
primo, incluso en la última franja que rebasa $n^a$. Siempre conservo
las clases originales. Escribo $s$ para el número de primos, $L_0=\log n$,
$d$ para el grado, $H=2\sqrt s$, $K_R=\lceil n/R^2\rceil$ y
$B_R=\sqrt{sK_R}$. El teorema de los números primos da
$s\asymp R/L_0$ uniformemente, pues el menor $R$ tiende a infinito.
Si $J$ sitios con $d>H$ suman $V$ incidencias, por Cauchy en los primos
$$
 V^2/s\le V+2J(J-1)\le V+V^2/(2s).
$$
Dos sitios distintos comparten a lo sumo dos etiquetas. Se deduce
$\sum_{d>H} d^2\le sV\le2s^2$. El tercer momento de esta cola carece de
tal control. Con centro común hay un sitio de grado $s$.

Para los restantes sitios tomo $N=\binom s2$ filas distintas con
$M_e$ el producto de los dos primos y $1\le z_e\le M_e$ el primer acierto
positivo, incluido $M_e$ para el resto cero. Los puntos $(M_e:z_e:1)$
son primitivos, distintos y de altura $\le4R^2<n$. El índice de un
acierto $x$ es $\lfloor(x-1)/M_e\rfloor\in[0,K_R)$.
El tercer primo $q$ no divide $M_e$ y supera $K_R$. Por ello el índice
modular de B-218 es el verdadero índice. Hay $\le sK_R$ coordenadas posibles.
La cuenta de marcas en cada sitio es $\binom d2(d-2)$ para $d\le H$.

Verifiqué la prueba de B-218 (2) en esta carta, con altura de exponente
uno, razón de franja dos, $\eta=.04$, $\epsilon_0=.005$.
En efecto $N\asymp n^{2t}/L_0^2\ge n^{1-t+\eta}$ eventualmente por
$3l-1=.10451$. Estos son los pasos en que importa la uniformidad.

1. En un resto de $N_i>n^{.39}$ puntos se usa el grado
   $r_i=\lfloor\sqrt{N_i}n^{-\epsilon_0}\rfloor$, entre $n^{.16}$ y $R$
   con extremo superior estricto. Agotar grupos de rango completo deja
   puntos en una curva de grado $\le r_i$. Se asigna cada punto a un solo
   factor. En uno de grado acotado $d_0$ con más de $d_0 r_i$ puntos,
   Bézout identifica las relaciones como múltiplos de la ecuación. En
   grado $d_0$ los menores enteros dan un generador primitivo de altura
   polinómica. Se extraen grupos con la dimensión del cociente en grado
   $r_i$ hasta dejar $\le d_0 r_i$ puntos allí.
2. En un factor de grado $d_0$ grande el apéndice de B-218 da
   $O_{\epsilon_0}(d_0^2 n^{\epsilon_0})$ puntos. Para comprobar la
   dependencia en el grado, un factor no asociado al conjugado se corta
   por Bézout. En uno real absolutamente irreducible se fijan
   $k<d_0$, $\nu=\binom{k+2}2$, con $12/(k+3)<\epsilon_0$.
   Los numeradores de las derivadas y wronskianos iniciales de los
   monomios hasta grado $k$ tienen grado $O_k(d_0)$. La independencia en
   un arco se sigue de Bézout y el escalonamiento de las series analíticas
   da wronskianos no idénticamente nulos. Los cortes de la gráfica suman
   $O_k(d_0^2)$ incluso contando ramas. En cada abscisa el defecto de rango
   de Sylvester para $G,G_Y$ domina la suma de las multiplicidades menos
   uno en esa fibra, también si baja el grado al especializar. Su suma
   queda acotada por el grado del resultante no nulo. Entre cortes, Rolle
   tras dividir por el primer monomio de la lista y derivar los cocientes
   limita a $\nu-1$ los ceros de una combinación no trivial. A distancia
   $h$ de los extremos, la monotonía y el signo de las derivadas de la
   gráfica dan $O_k(n^k h^{-j})$ para la derivada de orden $j<\nu$ de
   cada monomio, por diferencias finitas. En un tramo de longitud $u$,
   diferencias divididas acotan el determinante por
   $O_k(n^{k\nu}(u/h)^{\nu(\nu-1)/2})$. Incluso pagando $n^{2k}$ por fila
   para limpiar denominadores, basta subdividir a razón
   $c_k n^{-6k/(\nu-1)}$ para forzar su anulación. Las puntas de longitud
   $n^{-2}$ cuestan $O(1)$ abscisas por gráfica y hay $O(\log n)$ escalas.
   Así sale la potencia $12/(k+3)$ con un logaritmo absorbible. Como la
   suma de $d_0^2$ no supera $r_i^2$, todo el resto tiene tamaño
   $O(r_i^2 n^{\epsilon_0})=O(N_i n^{-\epsilon_0})$.
3. En cada grupo de rango completo se separan las filas por recta de
   índice módulo $q$. Para que $T=Y+\lambda X-a_q Z$ no divida al
   factor reducido en las curvas de grado acotado $\ge2$, se retiran
   $O(1)$ primos por componente. En efecto, los coeficientes extremo
   constante y principal de $G(T',c+dT',1)$ restringen $c,d$ a dos listas
   finitas de raíces en característica cero. Si son constantes se quitan
   sus divisores. En otro caso una combinación entera acotada de los
   coeficientes evita todas las parejas por ausencia de un factor lineal.
   El doble resultante es un entero no nulo de altura polinómica divisible
   por cada primo problemático, tras excluir los divisores de los
   coeficientes principales. En una recta no vertical de intercepto $c$,
   fuera de los denominadores y de $x=c$, el primo excepcional divide el
   numerador no nulo de $x-c$ y hay $O(1)$ por término. La igualdad aparta
   $\le H$ marcas por fila. En las verticales $T$ no es factor.
4. Si el determinante del grupo tiene tamaño $J_0$, al filtrar por
   potencias de $T$ cada nivel pierde a lo sumo $D=r_i+1$ dimensiones
   en el plano o $D=d_0$ en el cociente, por coprimalidad. Una base
   adaptada levantada a enteros se completa con múltiplos de la curva,
   nulos al evaluar, con cambio invertible localmente en $q$. Así todos
   los menores en las $u$ filas de ese índice ganan al menos
   $\sum_{j<u}\lfloor j/D\rfloor\ge u^2/(2D)-u$ factores $q$.
   Laplace permite sumar las ganancias con bases distintas. Comparar con
   $J_0!\,n^{r_i J_0}$ da para la suma cuadrática de frecuencias dividida
   por $J_0^2$ la cota $4/t+o(1)+5\bar m_{J_0}/r_i$, donde $\bar m_{J_0}$
   es la media de marcas del grupo. Se usa $t<\log_n q\le t+\log_n 2$.
5. Con $\bar m$ la media inicial y $V_0$ el vector de frecuencias dividido
   por $N$ antes de reintegrar las igualdades, convexidad en los grupos
   y Cauchy en las etapas dan
   $$
   \|V_0\|_2\le\sqrt{4/t}+o(1)+O((\bar m n^{\epsilon_0}/\sqrt N)^{1/2}).
   $$
   En efecto $\sum N_i/N=1+o(1)$ y
   $\sum N_i/(N r_i)\ll n^{\epsilon_0}/\sqrt N$ por la caída geométrica.
   El último resto cuesta $\le n^{.39}\sqrt{s}/N=o(1)$ por $.39<3l/2$.
   Por Cauchy $\bar m\le B_R\|V_0\|_2+O(K_R+H)$.
   Se cumplen $H=o(K_R)$ por $5a/2<1$, $K_R=o(B_R)$ y
   $B_R n^{\epsilon_0}/\sqrt N=o(1)$ por $2\epsilon_0<3l-1$.
   Sale $\bar m/B_R\le O(1)+o(1)\sqrt{\bar m/B_R}$, luego
   $\bar m=O(B_R)$. Reintegrar las igualdades añade un vector de norma
   al cuadrado $\le2+H^3/N=2+o(1)$, separando sitios distintos de las
   $\le H^2$ filas de un mismo sitio. La constante 24 sirve porque
   $(\sqrt{4/l}+\sqrt 2)^2<24$.

La última reintegración confirma la versión por término de B-218 (2).
Para (8) ya basta la cota anterior de $\bar m$. Queda
$\sum_{d\le H}d(d-1)(d-2)\ll s^2 B_R$ con constante independiente de $t$.
No se necesitó la constante optimizada de B-218 (8) ni sus recuentos con
cinco primos.

### 2.2. Suma de franjas

Defino $d_-$ y $d_+$ como las sumas sobre $R=2^i n^l<n^a$ de
$d1_{d\le H}$ y $d1_{d>H}$. Se tiene $D_A\le d_-+d_+$, incluso
cuando se completó el último intervalo. Para una franja los dos primeros momentos
son $O(1)$ por el resto chino. Como
$s^2 B_R/n\asymp n^{(3t-1)/2}L_0^{-5/2}\to\infty$ uniformemente, resulta
$$
 \|d1_{d\le H}\|_3\ll R^{1/2}n^{-1/6}L_0^{-5/6},\qquad
 \|d1_{d>H}\|_2\ll R n^{-1/2}L_0^{-1}.
$$
Multiplicar el primer término por $y^{1/6}$ da (9) por Hölder. Sumando
las normas por separado y usando las series geométricas de $R^{1/2}$ y
$R$, se obtiene
$$
 E d_-^3\ll n^{\tau/2}L_0^{-5/2},\qquad
 E d_+^2\ll n^{2a-1}L_0^{-2}.
$$
En (4), $E g_A^2 1_Y\le2(E d_-^3)^{2/3} y^{1/3}+2E d_+^2$.
El segundo término es $O(\rho)$ y el primero da exactamente (7).
Por tanto $o(n^{2-3a}L_0^5)$ sitios tienen masa de cruces $o(1)$
si $w=o(1)$, incluso escogidos al final.

## 3. Sorteo, acierto simultáneo y elección por sitio · §§4–6, (10)–(17)

En una familia no vacía de subconjuntos de $A$ tomo $J(x)$ como el máximo
número de largas activas en un grupo. Para $k=2,3$ considero los subconjuntos
de $k$ etiquetas distintas que caben en algún grupo de **todo** el repertorio.
Se pagan una vez, aunque sirvan en varias listas. Sumar
$\binom{J(x)}k$ primero por tales conjuntos cuesta a lo sumo $n t_k$, usando
$1+n/(qq')$ para la pareja y uno para la terna. Esta prueba de (10) cubre
las opciones que se elijan después de ver el sitio. Si se usa un repertorio
distinto en cada sitio, la estimación necesita su unión.

En (4) tomo $f=1_{D_A=0}+J/\max(1,D_A)$, que representa acertar cuando
falta la etiqueta o cuando el sorteo posterior uniforme da una incluida.
Se tiene $g_A^2f\le g_A J$. La parte de una o dos etiquetas cuesta
$\le 2w$. Para el resto valen
$$
 (E g_A(J-1)_+)^2\le2t_2 E g_A^2,\qquad
 (E g_A(J-2)_+)^3\le6t_3 E g_A\, E g_A^2 .
$$
En la segunda desigualdad se aplica Hölder a
$g_A^{1/3},g_A^{2/3},(J-2)_+$. Esto recupera el mínimo de (11),
incluso si uno de los dos costes es cero.

En (2) la unidad exige que el primo y el multiplicador sean invertibles.
Si $0<|j|,|j'|,|j''|\le n^\lambda$ con $\lambda<l$, el entero
$qj-q'j'$ para $q\ne q'$ no se anula y tiene módulo $\le2 n^{a+\lambda}$.
Cada módulo válido lo divide. Para cualquier $\epsilon>0$ solo hay
$O_\epsilon(n^\epsilon)$ divisores, absorbiendo los factores $k+1$ del
número de divisores en potencias de los primos grandes y acotando el cociente
para los pocos restantes. Para cada módulo $V\ge n^\beta$, $q''$ cae en
una sola clase con $\le1+n^{a-\beta}$ candidatos. Con $n^{2a}$ elecciones
iniciales y tres multiplicadores se obtiene (12). A módulo fijo
$V\in[n^\beta,2n^\beta]$ se pueden usar directamente $\le V$ listas de
$\ll n^{\lambda+a-\beta}$ etiquetas cada una, dando (13). Esto también vale
para cualquier conjunto común de $O(n^\lambda)$ unidades en ese módulo.

| Cuenta | Potencia antes de transferir | Consecuencia |
| --- | --- | --- |
| (12), $\lambda=.005$ | $-.23359+\epsilon$ | Por (11), $R^+\ll w+\rho$ |
| (12), $\lambda=.08$ | $-.00859+\epsilon$ | $R^+\ll w+n^{-.0042}$ |
| (13), $\lambda=.20$ | $-.00181$ | El sorteo falla en masa asintótica si $w=o(1)$ |
| (14), $\lambda=.005$ | $-.24318$ | (15) con $O(w+\rho)$ |
| (17), dos productos | $-.11318$ | La parte excepcional cuesta $O(w+n^{-.0028})$ |

Para las dos primeras filas vale $(wt_3)^{1/3}\le(w+2\sqrt{t_3})/3$
y se puede tomar $\epsilon=.0001$. En (14), con un repertorio global de
hasta $n^{.10}$ módulos, para cada $q$ hay
$O(n^{.10+.010}(1+n^{a-\beta}))$ candidatos $q'$. En el peso de la pareja
se usa $qq'<n$, se conserva $1/q$ al sumar y se sustituye $1/q'$ por
$n^{-l}$. Con (6) la potencia pasa a $(2\tau-.24318)/3<-.00998$.
En (16) todos los módulos juntos cuestan por (6)
$(2\tau-.23359+.0001)/3<-.008$ y con (7) la potencia baja de $-.00998$.

Si $w=o(1)$, por (5) casi toda la masa tiene más de cualquier número fijo de
largas. Una potencia de dos fija en la ventana permite por lo menos una
con $j=1$, y (15) excluye dos salvo masa $o(1)$. Para dos activas distintas
funcionan $V=q+q'$ y $j=1$, $j'=-1$. Son unidades, el módulo supera
$n^\beta$ y $r>2n^a$ es también invertible allí para $n$ grande. Con (16)
se obtiene el máximo dos salvo masa $o(1)$ para la familia de todos los
módulos. Este ejemplo también explica por qué no basta la diferencia de los
dos primos, que puede ser pequeña. No se ha construido una sucesión con
$w=o(1)$.

En (17) se admite una elección por $(p,x)$ de módulo y unidad, con todas
las opciones para $r$ bajo esa misma elección. Fijados $V,j,j'$ y $qr$,
hay $\le 1+n^{a+b-.85}$ productos $q'r'$ posibles. Cada producto identifica
la pareja por disjunción y factorización única. Para dos parejas distintas,
aunque compartan una etiqueta, hay tres o más primos y un único sitio posible.
La potencia para $|Y|/n$ es
$.01+.010+2(a+b)-.85-1=-.11318$, pues $a+b>.85$. La diferencia con
$-\tau$ es $-.00855$ y dividir por tres en (7) permite $-.0028$. Fuera de
$Y$ cada $p$ cobra a lo sumo un $r$. Se paga
$E D_P 1_{D_A>0}\le w$. Un repertorio sin límite permitiría la suma de dos
productos coprimos como módulo. La prueba no se extiende a la escala
$n^\beta$ con $\beta=.35322$.

## 4. La regla común por etiqueta · §7, (18)–(21)

Se pueden elegir, con todas las clases a la vista, un grupo abeliano $G$,
tres funciones $\alpha,\gamma,\xi$ en $A,B,P$ respectivamente y una lista
no vacía $L\subset G$. La **misma** elección vale en todo el intervalo.
Con $\lambda\ge0$, $\sigma>0$ fijos se exige $|L|\le n^\lambda$ y
$\sum_{\alpha(q)^2=z}1/q\le n^{-\sigma}$ para todo $z$. Esto controla
también cada fibra de $\alpha$. Las otras dos aplicaciones pueden tener
repeticiones arbitrarias. Cada cruce se cuenta una vez si existe $q\in A(x)$
con $\xi(p)\in\alpha(q)\gamma(r)L$. Los testigos pueden cambiar al cambiar
cualquiera de $p,r,x$. Denoto por $S^+$ la masa de aciertos más la de los
cruces sin larga. Bajo $\sigma>\max(\tau+24\lambda,2\tau+5\lambda)$, el
primer objetivo con $h=(\sigma-5\lambda)/2$ es, para todo $\epsilon>0$,
$$
 S^+\le\epsilon+C_\epsilon w+
   O_\epsilon(\rho+n^{-(h-\tau)/2}+n^{-(\sigma-24\lambda-\tau)/2}).
$$

En el módulo potencia de dos de B-342 la unidad de la fila es $\xi(p)=u_p$
y $\alpha(q),\gamma(r)$ son las reducciones de los primos. Dos raíces
impares del mismo cuadrado coinciden salvo signo módulo $V/2$, pues entre
suma y diferencia una tiene valoración dos-ádica uno. Para $V\ge8$ hay a
lo sumo cuatro raíces por unidad. Una fibra cuadrada tiene masa
$\le4(1+n^{a-\beta})n^{-l}=O(n^{-.35318})$. En la fila
$M_p=n/p+O(1)$ y $.009\cdot.505=.004545<.005$. Los multiplicadores impares,
con ambos signos, caben todos en un solo $L$ de tamaño $\le n^{.010}$
eventualmente. Sirven $\sigma=.35$ y $\lambda=.010$ porque en (19)
$\tau+24\lambda=.34463$ y $2\tau+5\lambda=.25926$. Restringir a una mitad
solo puede reducir la masa de aciertos.

En B-342 (15) se sortea la larga tras fijar los grupos. En (15a) se elige
una colección de largas común a las cortas de cada $(p,x)$. En (16) se gana
libertad reduciendo la masa o el coste de los grupos. En (20) de aquel texto
el máximo incluye las asignaciones, con cota inferior de pérdida positiva
en el ejemplo y anulación para listas subpolinómicas. Aquí (20) de B-347
permite variar la larga con $r$ en el mismo sitio, conserva $A$ completo
y en el ejemplo modular admite la potencia de §6.1 de B-342. La regla de
producto restringe la forma de los grupos y no abarca (13) arbitrario de
B-342. Un $u$ por cruce, en cambio, acertaría tomando $u=qr$ en la potencia
de dos si hay alguna larga.

## 5. Reconstrucción del lema de grafos · §8, (22)–(26)

Tomo partes $U,V'$ y colores $W$ de tamaños $\le CK$, grafo bipartito
simple con $\ge\delta K^2$ aristas y coloración propia. En cada arista
$\xi(p)=\alpha(q)\gamma(r)j$ con $j\in L$. Pongo $E_i=L^i(L^i)^{-1}$.
Estos conjuntos son simétricos, crecientes, $E_iE_j=E_{i+j}$ y
$|E_i|\le |L|^{2i}$. Para $z\sim_i z'$ se exige $z/z'\in E_i$.
No usé transitividad a margen fijo. En $U$ se exige separación a margen
12 tanto en códigos como en cuadrados, según (23). Las constantes siguientes
solo dependen de $C,\delta$.

### 5.1. Recorridos, intersecciones y selección de representantes

Sean $d=\delta/(2C)$ y $\theta=d^3/(32C^2)$. Al menos $dK$ vértices
de $V'$ tienen grado $\ge dK$, pues los de grado inferior no absorben más
de la mitad de las aristas. Llamo malo a cada par ordenado con menos de
$\theta K$ vecinos comunes. La suma de sus apariciones en las vecindades
anteriores es $\le C^2\theta K^3$. Alguna vecindad $D$ tiene tamaño
$\ge dK$ y $\le d^2 K^2/32$ pares malos. Suprimiendo los vértices con
más de $dK/4$ compañeros malos se pierden a lo sumo $dK/8$. Dos vértices
de los que quedan en $U_0$ tienen al menos $dK/2$ intermedios aptos en
$D$, cada uno con dos elecciones independientes de vecinos comunes, de
$\ge\theta K$ posibilidades cada una. Se permiten repeticiones.

En $q,r,m,s,q'$ los cuatro colores determinan el recorrido desde $q$.
Hay entre $(d/2)\theta^2 K^3$ y $C^3 K^3$ palabras en $W(q,q')$,
la cota superior por los tres vértices interiores. Al dividir el producto
de las posiciones impares entre el de las pares, se cancelan
$\gamma(r),\alpha(m),\gamma(s)$. Queda
$$
 \frac{\xi(p_1)\xi(p_3)}{\xi(p_2)\xi(p_4)}
     =\frac{\alpha(q)}{\alpha(q')}\frac{j_1j_3}{j_2j_4}.
$$
Así (24) cuesta margen 2. Cauchy aplicado a las multiplicidades de palabras
da suma de intersecciones $\gg K^{10}/K^4=K^6$. Cada intersección cuesta
$\le C^3K^3$. Las $\gg K^3$ cuádruplas con intersección no vacía dan,
por la biyección $(q,q',s,s')\mapsto((q,s'),(q',s))$, tantas parejas de
parejas con productos próximos a margen 4.

Para cualquier valor de referencia hay a lo sumo $CK$ parejas con producto
a margen 4. Fijado el primer vértice, dos segundos posibles quedarían
a margen 8 entre sí. Por (23) son el mismo. Entre $\le C^2K^2$ parejas
base, por tanto, $\gg K^2$ tienen al menos $cK$ vecinas, para cierto $c>0$.
Aquí se cuentan parejas de vértices y se permiten productos repetidos.

Para cada una de esas parejas $(t,q)$ la probabilidad de obtener con una
palabra uniforme de $W^4$ un recorrido de $t$ a $q$ es $\gg1/K$.
La de obtener con una pareja uniforme de $U_0^2$ un producto a margen 4
es también $\gg1/K$. Con $K$ extracciones con reposición en cada familia
las dos probabilidades de al menos un éxito quedan separadas de cero.
Solo hace falta independencia entre los dos muestreos, pues la esperanza
del número de parejas que satisfacen ambas pruebas se suma linealmente.
Se fijan dos repertorios con $\gg K^2$ parejas buenas. Para cada una se
fija una sola elección de $x,z$ en las respectivas imágenes, cada una de
tamaño $\le K$. En (25) se conservan los márgenes 2 y 4 originales.

### 5.2. Aristas, eliminación y multiplicidades

Sobre tres copias disjuntas $X,U_0,Z$ se genera un triángulo por $(t,q)$.
En sus lados se leen las aproximaciones
$$
 \alpha(t)/x\sim_2\alpha(q),\qquad z/\alpha(t)\sim_4\alpha(q),\qquad
 z/x\sim_6\alpha(q)^2 .
$$
Las dos primeras aristas recuperan $q$ por márgenes $4,8$ y, conocido $t$,
recuperan el triángulo. La tercera recupera el **cuadrado** a margen 12
y por (23) también $q$. Dados $x,q$, dos posibles $t$ estarían a margen 4,
así que coinciden. Las aristas de los generadores son disjuntas entre
triángulos. Es esencial haber fijado una sola vez $x,z$ por pareja.

El grafo tripartito tiene $N\asymp K$ vértices, por la cota superior y
las $\gg K^2$ aristas distintas. Para $\zeta N^2$ triángulos disjuntos en
aristas tomo $0<e<\min(1/8,\zeta/6)$. La energía de una partición que
respeta las partes es la media en pares **ordenados** de las densidades
cuadradas de sus celdas. Refinar por los testigos de irregularidad produce
a lo sumo $k2^k$ celdas desde $k$. Por la varianza de las nuevas densidades,
cada pareja irregular da, antes de pesar, un incremento $\ge e^4$
al tener un testigo de tamaño relativo $\ge e^2$ con desviación $>e$.
Si el peso irregular **no ordenado** excede $eN^2$, se gana $\ge e^5$.
La energía no supera uno, por tanto el tamaño final está acotado solo
en función de $e$.

Se borran a lo sumo $(e+e+3e)N^2$ aristas por celdas menores que $eN/k$,
parejas irregulares y densidades menores que $3e$. Sobrevive algún
generador. En sus celdas $D,F,H$, al menos $(1-2e)|D|$ vértices tienen
grados $\ge2e|F|,2e|H|$ en ambas, pues cada defecto en una proporción
$\ge e$ violaría la regularidad. En las dos vecindades hay densidad
$\ge2e$. Se obtienen $\ge(1-2e)(2e)^3|D||F||H|\gg N^3$ triángulos en
el grafo original. Esta es la entrada de eliminación de Ruzsa y Szemerédi
usada en la adaptación de la cuenta de caminos de Balog y Szemerédi.

En cualquier triángulo las etiquetas $q_1,q_2,q_3$ pueden proceder de
generadores diferentes. Multiplicar los dos primeros lados y dividir por
el tercero da (22) con margen $2+4+6=12$. Si $q_1=q_2$, la separación de
los cuadrados fuerza $q_1=q_3$. Si coincide una de ellas con $q_3$ basta
la separación ordinaria. Una diagonal completa viene del generador de
$(t,q_1)$, luego hay $O(K^2)$ diagonales. Para una terna dada y $t$ fijado,
$(t,q_1),(t,q_2)$ determinan $x,z$, y hay $\le CK$ opciones de $t$.
Restar las diagonales antes de dividir prueba la cuota $\gg K^2$ de ternas
ordenadas distintas con tres etiquetas diferentes.

## 6. Códigos repetidos · §9, (27)–(28) y prueba de (21)

Sea $K=D_A$ en el sitio original. Por (5) retirar $K<K_0$ cuesta
$O_{K_0}(w)+O(\rho)$ para $K_0\ge2$ fijo. Si
$|g_I/s_I-g_A/s_A|>g_A/(2s_A)$ para $I=P$ o $B$, la integral de
$g_A^2$ en esa excepción es $O(w+\rho)$ por (3), y su masa de cruces
también por (4). En los demás sitios los cocientes $g_I/s_I$ están entre
la mitad y tres medios de $g_A/s_A$. Como $K-1\ge K/2$ y las masas tienen
límites positivos, (27) vale con $c,C$ fijos, independientemente de $K_0$.
Estos grados son previos a todos los borrados.

Una cuenta $Z$ de etiquetas, a lo sumo $C'K$ en los sitios comparables,
se puede extender por cero fuera. Allí se cumple
$$
 E KZ\le (E Z)^{1/2}(E K^2 Z)^{1/2}
       \le (C' E Z\, E D_A^3)^{1/2}\ll(n^\tau E Z)^{1/2}.
$$
Para poder pagar de este modo los éxitos hay que justificar el coste
por etiqueta. Comprobé los tres pasos en el orden de la fuente.

1. **Etiquetas pesadas.** Para $\xi$ y $\gamma$ por separado, la masa
   recíproca de la vecindad de margen 1 de una pesada excede $n^{-h}$,
   $h=(\sigma-5\lambda)/2$. Se toman vecindades disjuntas en etiquetas
   de una subfamilia maximal. Hay $O(n^h)$ centros. Si una pesada no fue
   elegida, su vecindad toca una elegida y el margen hasta el centro es 2.
   Para cada $r$ fijo todo testigo largo de algún $p$ pesado tiene código
   en $\bigcup_{p_0}\xi(p_0)\gamma(r)^{-1}E_2 L^{-1}$.
   La unión tiene $O(n^{h+5\lambda})$ valores y la masa de las fibras es
   $O(n^{h+5\lambda-\sigma})=O(n^{-h})$. Cuento en $Z$ los $r$ activos con
   algún testigo de esa unión. Como $rq<n$, sumando por parejas se obtiene
   $E Z\le2\sum_r r^{-1}\sum_{q\ \mathrm{posible\ para}\ r}1/q\ll n^{-h}$.
   Los éxitos que usan un $p$ pesado cuestan $\le D_P Z$,
   sin necesidad de acotar cuántos $p$ se repiten en una fibra. Con los
   $r$ pesados se fija $p$, se cubre por
   $\xi(p)\gamma(r_0)^{-1}E_2 L^{-1}$ y se intercambian los papeles.
2. **Ligeras próximas.** Dentro de $P(x)$ retiro toda ligera próxima a
   margen 1 a otra ligera activa. La media del número retirado es
   $\le2s_P n^{-h}$ al sumar sobre parejas ordenadas de primos distintos
   por el resto chino. Vale la misma estimación con $s_B$ para $B(x)$.
   Por cada retirada se pierden a lo sumo $CK$ cruces. Así ambos pasos
   cuestan en total $O(n^{-(h-\tau)/2})$ por (28). No es necesario que
   toda etiqueta ligera tenga un código único fuera del sitio.
3. **Largas.** Para cada $q$ hay $\le |E_{12}|$ candidatos de código
   y otros tantos de cuadrado en la negación de (23).
   Por las fibras de (18) y de nuevo las parejas distintas, la media
   de etiquetas retiradas es $\le4s_A n^{24\lambda-\sigma}$. Fijados
   $p,q$, dos $r$ con éxito estarían a margen 1 en $\gamma$, lo que ya es
   imposible. Cada $q$ retirado cuesta por tanto $\le D_P$. La justificación
   de ese coste usa la separación previa de las cortas. Por (28) sale
   $O(n^{-(\sigma-24\lambda-\tau)/2})$.

Se conservan los éxitos con algún testigo superviviente. Para $(p,r)$
queda a lo sumo un $q$ por la separación de $\alpha$. Para $(q,r)$ queda
a lo sumo un $p$ por la de $\xi$. Para $(p,q)$ ya se probó la unicidad
de $r$. Por tanto la proyección a $(q,r)$ es un grafo simple con color
$p$, y la coloración es propia. Aunque existieran varios testigos antes,
cada cruce sin testigo tras la retirada queda cubierto por los costes
anteriores.

Con menos de $\delta K^2$ éxitos por sitio se paga en media
$\le\delta E D_A^2\ll\delta$. Para el resto el lema del §8 se aplica con
$K_0$ suficientemente grande en función de $\delta,C$. Las partes y los
colores conservados cumplen las cotas superiores de tamaño con el $K$
original. Cada sitio requiere $\gg_\delta K^2$ ternas y tiene
$\le C^2K^2$ cruces. Por cada $q_1,q_2$ el cuadrado de $\alpha(q_3)$
tiene $\le n^{24\lambda}$ valores posibles y cada fibra contiene
$\le n^{a-\sigma}$ primos, por $1/q\ge n^{-a}$. Con las mismas funciones
en todo el intervalo y con tres primos distintos, cada terna se cobra
una sola vez. La masa densa cuesta $O_\delta(n^{\tau+24\lambda-\sigma})$.
Se absorbe en (21) por (19). Primero fijo $\delta$ para dejar a lo sumo
$\epsilon$ en la parte poco densa y luego $K_0$. Los sitios sin testigo
por $K=0$ ya están pagados. Esto prueba (21), sin tomar unión sobre las
funciones elegidas ni elegir $K_0$ según $w$.

## 7. El recorte final y la predicción por sumas · §10, (29)–(30)

En los sitios comparables con $K\le2d_+$ se tiene
$E D_P D_B 1_{\rm sitio}\le 4C^2 E d_+^2=O(\rho)$.
En los demás $K\le2d_-$, así que para (28) basta
$E 1_{\rm resto}K^3\ll n^{\tau/2}L_0^{-5/2}$.
Los términos de retirada son entonces
$$
 O\big(n^{-(h-\tau/2)/2}+n^{-(\sigma-24\lambda-\tau/2)/2}\big).
$$
En cambio la suma de las ternas distintas de sitios densos conserva
$O_\epsilon(n^{\tau+24\lambda-\sigma})$. Por ello (29) es suficiente,
pues implica $h>\tau/2$ y el último exponente sigue siendo negativo.
Sustituir $\tau$ por $\tau/2$ en la cuenta global carecería de justificación.

En (30) tomo $J=n^{.2635}$ y escribo
$\alpha=\lfloor b_q/J\rfloor$, $\xi=\lfloor u_p/J\rfloor$,
$\gamma=-\lfloor v_r/J\rfloor$ en $\mathbb Z$. Con
$|b_q-u_p-v_r|\le J$ se tiene
$$
 \xi-\gamma-\alpha
 = (u_p+v_r-b_q)/J-\{u_p/J\}-\{v_r/J\}+\{b_q/J\}\in(-3,2).
$$
Los extremos reales pueden ser negativos, y se admiten las dos igualdades
del error permitido. El entero pertenece incluso a $\{-2,-1,0,1\}$, dentro
de $L$ de la fuente. Duplicar en $\mathbb Z$ es inyectivo. Como los rangos
son enteros distintos, hay $\le1+J$ en cada fibra, de masa
$\le(1+J)n^{-l}=O(n^{-.10467})$.
Con $\sigma=.10466$ y $\lambda=.000001$ se tiene
$$
 \tau+24\lambda=.104654<\sigma,\qquad
 h=.0523275>\tau/2=.052315 .
$$
El ahorro en el exponente denso es $.000006$ y en el primer coste de
retirada es $.00000625$. Son estrictos y muy pequeños. (19) no serviría.
Como $L$ es fijo, (18) vale para todo $n$ suficientemente grande. Se
obtiene (30) tomando el límite superior para cada $\epsilon$ y después
$\epsilon\downarrow0$. También se puede elegir $\sigma$ estrictamente
entre $\tau$ y $l-\max(0,\theta)$ para cualquier radio $n^\theta$ con
$\theta<.26354$, y luego $\lambda$ suficientemente pequeño.

### 7.1. Qué implicaría para Erdős 688

Si para **todo** $n$ grande y **toda** asignación en $Q$ se garantiza una
masa $\eta>0$ independiente de ambos, basta cualquiera de las pruebas de
§10.3. Para (20) se fijan de antemano $\sigma,\lambda$ con (29) y se permite
adaptar el grupo y los códigos admisibles. En (30) se permiten rangos y
valores reales adaptados. En §5.1 se exige una pareja en el mismo grupo de
un repertorio global admisible, y en §5.2 una terna con módulos libres.
En los cuatro casos se permite sumar también los cruces sin larga. De ser
cero el límite inferior del mínimo de $w$, unas asignaciones minimizantes
en una subsucesión contradirían (21) con (29), (30) y (5), o (15)–(16)
y (5), respectivamente. Para (21) se toma $\epsilon<\eta/2$ antes del límite.

Si $d>0$ es una cota inferior eventual del mínimo, para $0<c\le l$ fijo
cada primo de $Q$ está permitido por el corte **estricto** $n^c<p\le n$.
Añadir las demás clases no reduce el exceso. Escribiendo $H_n$ para los
huecos, $W$ para el exceso total y $D$ para el grado completo,
$$
 H_n/n=1-E D+W/n\ge1+\log c+d-O_c(1/\log n).
$$
Se paga un redondeo por primo. Para cada $e^{-1-d}<c\le l$ el lado
derecho es positivo eventualmente. Una cobertura en un corte mayor se
extendería a este, luego $\limsup\varepsilon_n\le e^{-1-d}<1/e$, sin
suponer que el supremo finito se alcance.

La falta de larga es indispensable en la prueba de éxito universal. Con
todos los restos cero, $pr\mid x$ y $pqr>n$ impiden cualquier larga sobre
un cruce. Las fibras también son imprescindibles en (18), ya que códigos
constantes darían una regla trivial. No se ha deducido la premisa de
masa fija para clases libres. Además $w\le E D_Q=s_Q+o(1)$ y la suma de
los tres límites de masas es menor que $.001$, por
$\log(1+t)\le t$. Este solo exceso no puede pagar el déficit de $.0216512475\ldots$
en $.36$. Quedan abiertas las dos preguntas del #688.

## 8. Evidencia y controles · §11

Reproduje la salida de `pares_activos/verificar.py` y sus controles previos.
En el programa de B-347 el recuento por divisores coincide con la enumeración
directa, se ensayan 42 asignaciones en $[1,1175]$, se recorren 23.328
caminos y se encuentran 168 triángulos adicionales. El contraste con el grupo
binario es correcto. Con la identidad y $L=\{0\}$, $x=z=t+q$ y hay una
misma arista $(x,z)$ para todas las parejas de esa suma. La condición
$q_1+q_2=2q_3$ fuerza $q_1=q_2$, aunque se cumpla la separación ordinaria.

Alcance del ensayo de caminos de la fuente. En el primer perfil sin ruido
$z=32(t+q)-1$ satisface la desigualdad local de (25), pero ningún producto
aditivo de códigos da ese valor, y al recorrer todas las parejas aparecen
once valores de $z$ para $K=6$. Ese ensayo comprueba las implicaciones
locales y la cuenta de triángulos. La selección de los repertorios la
justifica el argumento de esperanza del §8.2 de la fuente. En el
[control de esta lectura](control.py) exigí además el origen de cada valor.

### 8.1. Comprobaciones independientes

* `exponentes` usa racionales, incluidos los dos extremos para (8), los
  redondeos y los márgenes de (29)–(30). Imprime en unidades de $10^{-7}$
  los ahorros de (14), (12) para $\lambda=.005$, (17), $h-\tau/2$ en (30)
  y el exponente del apéndice.
* `filas` ensaya 14 perfiles de clases en $[1,10000]$ con los primos
  de $(30,60]$, $(60,80]$ y $(80,100]$. Se mantienen las desigualdades
  para los productos de dos y tres primos. Se maximiza el lado variable
  de (4) sobre todas las pruebas $f$ sumando las partes positivas, con
  errores finitos del resto chino. Sumando los perfiles, la cola alta
  aporta 147 a la suma de cuadrados, y las 207 marcas restantes coinciden
  por sitios y por índices modulares. De 372 cruces, 250 carecen de larga.
  Hay 20 elecciones de perfil, sitio y unidad módulo 16 donde el sorteo,
  la mejor larga común y la mejor por corta dan tres valores estrictamente
  crecientes para el número esperado de cortas acertadas. Hay cuatro
  coincidencias de parejas distintas de productos, contadas por perfil y
  pareja sin repetir sitio, con $4370=31\cdot61+37\cdot67$. Para (10)–(11)
  se usan $V=64$ y la familia $V\ge90$ con $1\le |j|\le3$. Por encima de
  $6\cdot59$ ya no cabe ninguna pareja. La suma de $\binom{J(x)}3$ con
  módulos libres da 19.
* `triangulos` trabaja en $\mathbb Z/288$ con $L=\{0,1\}$, nueve vértices
  en cada parte y 72 aristas, omitiendo un emparejamiento perfecto. Los
  errores cambian por arista. Los 36.864 recorridos producen 36.500 palabras
  distintas y la suma de intersecciones es 37.622. Se fijan repertorios de
  a lo sumo nueve palabras y nueve productos alcanzables. Se verifican
  los márgenes, las tres inyectividades y la multiplicidad. Se obtienen
  once generadores y cinco triángulos adicionales con cinco ternas distintas.
* `limpieza` examina las 256 configuraciones de ocho etiquetas variables
  en $\mathbb Z/256$, con masas recíprocas de primos y umbral $19/2000$.
  Hay centros a distancia dos, códigos iguales y otros iguales solo al
  duplicarlos. Se eliminan 1.280, 416 y 304 ternas testigo en los tres
  pasos, quedan 1.072 y sus tres proyecciones a parejas son inyectivas en
  cada sitio. Estas cuentas son de testigos, sin ponderarlas como masa de
  cruces. En doce perfiles alguna pareja $(p,q)$ con $q$ que se debe retirar
  admite varias cortas antes de separar las ligeras.
* `redondeos` usa $J=1/2,7/3,5$, valores de ambos signos y ambos extremos
  cerrados. En 24.591 aciertos, 1.520 de frontera, se obtienen exactamente
  los cuatro enteros de §7.
* `compatibilidad` usa nueve parejas en $[1,170000]$ con dos visitas
  por pareja. En las nueve primeras comprueba los rectángulos y el ciclo
  de seis del apéndice B con $J=100$. Con las 18 visitas, tres sin larga,
  comprueba además tres cuentas con pesos recíprocos de primos y muestras
  independientes, por cuatro visitas, por una fila y columna de apoyo y
  mediante las diferencias de dos filas.
  Las probabilidades de rectángulo en millonésimas truncadas para radios
  50 y 100 son 375648 y 477516, respectivamente.

El fallo provocado de esta lectura baja el margen final a 11. El triángulo
$(x,t,z)=(96,3,160)$ usa lados de los generadores de $(3,0),(3,2),(4,1)$,
a saber $(96,3,96),(32,3,160),(96,4,160)$, respectivamente. Sus errores
aditivos con los signos de (26) son $-2,-4,6$. En efecto
$\alpha(0)=3$, $\alpha(2)=67$, $\alpha(1)=29$, $\alpha(3)=97$ y
$\alpha(4)=127$. Se alcanza
$\alpha(0)+\alpha(2)-2\alpha(1)=12$. Por tanto la suma de márgenes
puede saturarse incluso con representantes alcanzables. Esto no demuestra
que toda elección de representantes requiera margen 12.

Los ejemplos finitos comprueban cuentas y posibles errores de la deducción.
Sus franjas no pretenden ser las potencias literales de B-342. La prueba
asintótica es la escrita.

### 8.2. Reproducción

Linux x86_64, Python 3.12.14 y Git 2.56.1, sin bibliotecas de terceros en
el control. Desde la raíz de la copia se pueden reproducir las ejecuciones
individuales con el siguiente bucle.

~~~sh
for f in research/packets/{pares_activos,filas_desiguales,incidencias_altas,brecha_parejas}/verificar.py \
         research/reviews/{lectura_filas342,lectura_incidencias,lectura_activos347}/control.py
do
  python3 -B "$f"
  python3 -B -O "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f" --self-test
done
~~~

Comparé los bytes de la salida estándar con y sin `-O` en cada modo.
Todas las positivas dieron `CONTROL_OK` y código 0, todas las negativas
`VIOLATION:` y código 10. En cada pareja hubo igualdad literal y salida de
error vacía. Usé por proceso tope de 7 segundos de pared con `subprocess.run`,
7 segundos de CPU y 2.000.000.000 bytes de espacio de direcciones con
`resource.setrlimit`. En las tandas de reproducción el máximo observado fue
inferior a dos segundos y 32.000 KiB residentes. Estos son los primeros
16 dígitos hexadecimales del SHA-256 de cada fichero y de las salidas.

| Carpeta | Programa | Positiva | Negativa |
| --- | --- | --- | --- |
| pares_activos | `ea4a566d74b83115` | `e38853ff25c48b39` | `dc383090b3cd7185` |
| filas_desiguales | `72c17537d2d20e59` | `741b59da1d7a0e44` | `7ccfef3df95917db` |
| incidencias_altas | `43d4ad128e487c48` | `2fbcea7b199147ba` | `5c61f9579d3b6913` |
| brecha_parejas | `74cf6e6481c067f5` | `8aa7df2ee4d4473c` | `b8f7bf2bc88b5b11` |
| lectura_filas342 | `ac37700b0ff8f793` | `253dae89b6879512` | `5ee03701f0ab836c` |
| lectura_incidencias | `51645caa863389b7` | `48982fc9ba700f49` | `5837d42326d550de` |
| lectura_activos347 | `46d0ba5f452e0c6c` | `e29db335af5d527a` | `3bacced8df90dde4` |

Las dos salidas del control de lectura fueron

~~~text
CONTROL_OK (2431800, 2335900, 1131800, 125, 2635800) (14, 147, 207, 372, 250, 20, 4, 19) (36864, 36500, 37622, 11, 5, 5, 12) (256, 1280, 416, 304, 1072, 12) (24591, 1520) (9, 350, 700, (375648, 477516))
VIOLATION: margen 11 insuficiente en (96, 3, 160) etiquetas (0, 2, 1) error 12
~~~

También ejecuté

~~~sh
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/pares_activos --strict-warnings
python3 -B tools/verification/packet_gate.py check --packet-dir research/reviews/lectura_activos347 --strict-warnings --allow-no-receipt
git diff --check
for f in research/reviews/lectura_activos347/{informe.md,control.py}
do
  git diff --no-index --check /dev/null "$f"
done
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

Ambas comprobaciones de paquetes dieron `PASS`, cero errores y cero avisos,
sin manifiesto de constantes. La primera cotejó el recibo de la producción
y la segunda se ejecutó sin recibo. La salida ordinaria de la producción
da SHA-256 `e38853ff25c48b39029ff08e24709e766e09ef24747fbd9b9a251ed5d5a2d2bd`.
El control de espacios de Git dio cero. Con los dos ficheros nuevos contra
el vacío dio uno en cada caso por la diferencia, sin diagnósticos en la
versión final. El control local dio «3077 archivos, 522 módulos, 320 lemas
y objetivos, 209 investigaciones y 5 reservas. Control local OK.» No se
ejecutó Lean ni se intervino en la coordinación.

Mi copia sigue en 148/15/312. En el cotejo local con `main` en
`7ad08a350e17b39eefbb5d055334c1e11cb937c1`, 148/15/316, se mantuvieron
la ficha, reserva, relevo, siete fuentes y dos evidencias de B-347. No
había servidor remoto.

## Apéndice A. Prueba del lector sobre el radio límite

Para comprobar dónde se usan las holguras de (30) separé las dos franjas
que intervienen en el coste. Bajo $w=o(1)$ la conclusión $o(1)$ de (30)
se conserva si se cambia $n^{.2635}$ por cualquier sucesión $J_n\ge1$ con
$$
          \limsup \log_n J_n\le 1-2a=.26358 .
$$
La estimación es uniforme en los rangos enteros distintos y en los valores
reales, para cada cota de los radios de esa forma.

Primero controlo las retiradas. Sea $A_0=(l,m]$ en exponentes,
$m=.36818$, $\tau_0=3m-1=.10454$. En (3) se compara $P$ con $A$ y también
$P$ con $A_0$, siempre con disjunción. Como $s_{A_0}$ tiene límite positivo,
la desigualdad triangular da
$$
 E(g_A/s_A-g_{A_0}/s_{A_0})^2=O(w+\rho).
$$
Descartar una diferencia en valor absoluto mayor que $g_A/(2s_A)$ cuesta
$O(w+\rho)$ en masa de cruces por (4). Queda $D_{A_0}\asymp K$ sobre los
sitios comparables, con $K=D_A$ original. Aplico §2.2 de esta lectura a
$A_0$, con sumas $d_{0,-},d_{0,+}$. Donde $D_{A_0}\le 2d_{0,+}$ el coste
es $O(E d_{0,+}^2)=O(\rho)$. En el resto
$$
 E 1_{\rm resto}K^3\ll n^{\tau_0/2}(\log n)^{-5/2}.
$$
Se mantienen las largas de **todo** $A$ para la predicción. Ahora
$(1+J_n)n^{-l}\le n^{-.10459+o(1)}$. Con $\sigma=.10458$ y
$\lambda=.000001$ se cumple
$$
 h=.0522875>\tau_0/2=.05227,\qquad
 \sigma-24\lambda=.104556>\tau_0/2.
$$
Así (28) recortada con $\tau_0$ permite las tres retiradas de §6 de esta
lectura con coste $o(1)$. Estas constantes incumplen (29) para $A$, así
que falta una nueva estimación de los sitios densos.

Fijo $0<\eta<a-m$. En el grafo ya formado quito las aristas con larga en
$A_1=(a-\eta,a]$. Fijados $p,q$ queda a lo sumo un $r$. Por tanto la masa
perdida es
$$
 \le E D_P D_{A_1}=s_Ps_{A_1}+O(\rho)=O(\eta)+o(1),
$$
con constante uniforme al tender $\eta$ a cero por la cota de §1. El
umbral sigue siendo $\delta K^2$. El coste de los sitios con menos aristas
es $O(\delta)$, y en los restantes el lema de grafos sigue dando
$\gg_\delta K^2$ ternas. Aquí $L=\{-3,\ldots,3\}$, luego $E_{12}$ aditivo
es el intervalo entero $[-72,72]$ de tamaño 145. Para las dos primeras
etiquetas hay $\le n^{2(a-\eta)}$ posibilidades y en una fibra del doble
caben $\le 1+J_n$ primos por inyectividad de los rangos. Así el número de
ternas en todos los sitios es a lo sumo
$$
               145 n^{2(a-\eta)}(1+J_n)\le n^{1-2\eta+o(1)}=o(n).
$$
Esto paga los sitios densos. El límite superior de la masa es
$O(\eta+\delta)$. Primero se hace tender $n$ a infinito con $\eta,\delta$
fijos y $K_0$ suficientemente grande, después se hacen tender ambos a cero.
Esta observación no da una cota inferior de éxito ni prueba que el exponente
sea óptimo.

## Apéndice B. Ensayo del lector para el relevo de §11

Dados rangos comunes $b_q$ y radio $J$, a cada cruce con larga se asocia
la unión de intervalos de centros posibles
$$
 I_{pr,x}=\bigcup_{q\in A(x)} [b_q-J,b_q+J],\qquad
 F_{pr}(y)=\#\{x:\ (p,r,x)\text{ cruce con larga e }y\in I_{pr,x}\}.
$$
La elección independiente cobra $\sum_{p,r}\max_y F_{pr}(y)/n$ y la elección
de (30) cobra $\max_{u,v}\sum_{p,r} F_{pr}(u_p+v_r)/n$. En una sola pareja
hay $n/(pr)+O(1)=O(n^{.0151})$ sitios. Podemos ordenar las largas para
juntar un testigo de cada sitio que disponga de uno, si solo se pretende
acertar en esa pareja. No se sigue la posibilidad de hacerlo con los mismos
rangos en todas las parejas.

Para una selección de cruces y **un testigo fijado** en cada uno hay un
criterio exacto. Dibújese el multigrafo bipartito de los $p,r$, con una
arista por cruce elegido y el rango $b$ de su testigo. Existe una elección
de $u_p,v_r$ que acierte en todos esos testigos si y solo si en cada ciclo
de $2k$ aristas la suma alternada de sus rangos tiene valor absoluto
$\le 2kJ$. Se incluyen los ciclos de dos aristas paralelas. En efecto,
se buscan potenciales $u_p$ en la primera parte y $-v_r$ en la segunda.
Por arista se añade un arco de $r$ a $p$ de coste $J+b$ y el inverso de
coste $J-b$. La condición dice que todos los ciclos tienen coste no negativo
en ambas orientaciones. Las diferencias de potenciales que cumplen las
restricciones lo exigen por telescopado. Para la suficiencia añádase una
fuente con arcos de coste cero a todos. Las distancias mínimas existen
porque se pueden quitar los ciclos sin aumentar el coste. Dan potenciales
que satisfacen las dos desigualdades por cada arista.

**Contraste con los rectángulos.** Ya en el grafo completo de tres filas y
tres columnas con una sola arista por pareja, las desigualdades de los
ciclos de cuatro no bastan. Para $J=100$, $0\le i,j\le2$, tomo rangos
$$
             b_{ij}=350\,1_{i\le j}+3i+j.
$$
Son distintos. La suma alternada en todo rectángulo tiene valor absoluto
$\le350<4J$, pues los soportes del indicador en las filas están anidados
y $3i+j$ se cancela. Pero
$\sum_i(b_{ii}-b_{i+1,i})=700>6J$ con índices módulo tres. De hecho el
radio mínimo es $350/3$, ya que los centros $3i+j+350(2+j-i)/3$ lo alcanzan.

Se puede realizar la obstrucción en nueve cruces reales de las franjas
para $J=n^{.2635}$ cambiando a lo sumo quince clases de cualquier asignación,
con variación $O(n^{-l})$ de $w$. Reemplazo $350$ por
$350\lfloor J/100\rfloor$ en los rangos, lo que conserva las dos
desigualdades estrictas para $n$ grande. Elijo tres $p_i$ y tres $r_j$
y les asigno residuos uniformes independientes. El primer acierto positivo
$x_{ij}$ es uniforme en $[1,p_i r_j]$. La probabilidad de que alguna
larga de la asignación inicial pase por él es
$\le s_A+|A|/(p_i r_j)$. La suma de esas nueve cotas tiene límite
$9\log(a/l)<1$. Dos sitios coinciden con probabilidad $o(1)$, pues
condicionado el primero hay al menos un residuo primo nuevo del segundo
que debe ajustarse a él. Por unión existen nueve sitios distintos sin
larga original. Para cada uno elijo una larga nueva distinta que no
divida ninguna de sus ocho diferencias no nulas con los demás. Cada
diferencia excluye a lo sumo dos primos. Fijo su clase por ese sitio.
Resulta un único testigo por sitio, al que asigno el rango prescrito,
completando los demás rangos inyectivamente. El cambio en $w$ se acota
sumando por las quince clases el coste $2/q+O(1/n)$ de modificar el
indicador correspondiente de primo $q$.

Este ejemplo cuesta solo $9/n$ de masa señalada y usa rangos prescritos.
Excluye que las desigualdades de los rectángulos aseguren el acierto en
**todos** los testigos señalados al mismo radio. Para una fracción fija
y un radio multiplicado por una constante el resultado cambia.

### B.1. Basta una proporción fija de rectángulos

Para los mismos rangos enteros distintos y clases de B-347, tomo $p$ y $r$
independientes con probabilidades $1/(p s_P)$ y $1/(r s_B)$ respectivamente.
Sorteo un sitio $x$ uniforme entre los $N_{pr}$ de esa pareja. Los hay para
todo $n$ grande, pues
$$
 N_{pr}=n/(pr)+O(1)=(n/(pr))(1+O(n^{v+b-1})),\qquad v+b-1=-.01479 .
$$
En consecuencia la probabilidad de cualquier conjunto de cruces es
su masa de B-347 dividida por $s_P s_B$, con error relativo $O(n^{-.01479})$.
Sea $D(J)$ la máxima probabilidad de acertar con una suma $u_p+v_r$ al
radio $J$, sin contar los cruces sin larga.

Fijo antes del sorteo un testigo largo por cada cruce que lo admita.
Denoto por $B_{pr}$ el rango de ese testigo con el sitio sorteado y por
$\bot$ la falta de larga. Las cuatro esquinas de un rectángulo se obtienen
sorteando independientemente dos filas $p,p'$ y dos columnas $r,r'$,
y luego **cuatro visitas independientes dadas las filas y columnas**,
incluso al repetir pareja. Sea $R(J)$ el máximo, sobre estas elecciones
de testigos, de la probabilidad de que los cuatro valores existan y
$$
                |B_{pr}+B_{p'r'}-B_{pr'}-B_{p'r}|\le4J.
$$
Se cumple
$$
                     D(J)^4\le R(J)\le D(4J).
$$

Para la primera cota elijo testigos que realicen los éxitos de una
predicción óptima. Sea $f(p,r)$ su probabilidad de éxito condicionada a la
pareja. Cuatro éxitos implican la desigualdad por cancelación de los centros.
La probabilidad de cuatro éxitos es
$$
 E_{p,p'}\big(E_r f(p,r) f(p',r)\big)^2
 \ \ge\ \big(E_r (E_p f(p,r))^2\big)^2
 \ \ge\ D(J)^4 .
$$
Para la segunda cota uso una elección óptima de testigos para $R(J)$.
Sorteo $p',r'$ y un rango de apoyo $t=B_{p'r'}$. Para **cada** fila $p$
sorteo $U_p=B_{pr'}$, y para **cada** columna $r$ sorteo $V_r=B_{p'r}$.
Todas las visitas se sortean independientemente, aun cuando sus parejas
coincidan. Fijo
$$
                     u_p=U_p-t,\qquad v_r=V_r
$$
donde estén definidos y valores arbitrarios en los demás casos. En una
consulta nueva $(p,r,x)$, si se verifica la condición del rectángulo el
testigo de la consulta da éxito al radio $4J$. La esperanza de la
probabilidad de éxito de estos potenciales es por lo menos $R(J)$. Se
puede fijar una sola realización para todas las consultas.

Con $J=n^{.2635}$ se tiene $4J\le n^{.26352}$ eventualmente. Por tanto
la versión de (30) de la propia fuente, sin el apéndice A, da
$R(J)=o(1)$ si $w=o(1)$, **uniformemente en los rangos y los testigos**.
Recíprocamente, obtener una cota positiva uniforme en alguna elección
de este ensayo, sumando la probabilidad de cruce sin larga, bastaría
para §10.3. Que para cada rectángulo se puedan elegir sus cuatro testigos
tras ver las otras esquinas no establece esa cota.

### B.2. Primer paso siguiente

La cuenta sugiere un ensayo solo con dos filas. Para testigos fijos
defino $\nu_{pp'}$ con la ley de $B_{pr}-B_{p'r}$ al sortear una columna
común y dos visitas independientes. Se omiten las parejas sin ambos datos,
así que su masa puede ser menor que uno. Sea $m_{pp'}$ la masa máxima en un
intervalo cerrado de longitud $4J$. Para la probabilidad $R_0$ de
rectángulo con esos mismos testigos se tiene
$$
 E_{p,p'}m_{pp'}^2
 \le R_0 =
 E_{p,p'}\int \nu_{pp'}([z-4J,z+4J])\,d\nu_{pp'}(z)
 \le 2E_{p,p'}m_{pp'} .
$$
La izquierda toma ambas diferencias en un intervalo óptimo. La derecha
cubre un intervalo de longitud $8J$ con dos de longitud $4J$.

Ensayaría primero la concentración de esas diferencias entre dos filas
de las progresiones reales, buscando masa media separada de cero cuando
hay pocos cruces sin larga. Basta una ordenación común y una selección
de testigos por cruce, sin compatibilidad previa entre los centros de los
intervalos para distintas parejas de filas. Si se obtiene en ese régimen,
Cauchy y B.1 darían el margen. La cercanía de las medidas de sitios no
proporciona por sí sola esa selección. Queda abierta la minoración uniforme
y con ella el margen frente a $1/e$.
