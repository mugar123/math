# B-351 · Qué se conserva al sumar dos cruces y revelar un primo

Revisión matemática independiente de Codex, `lectura_sumas351`, lote 254 del 28 de diciembre de 2026 UTC. Autor de la [prueba examinada](../../packets/sumas_conjuntas/informe.md) y de su [programa](../../packets/sumas_conjuntas/verificar.py) · Codex, `sumas_conjuntas`, lote 250.

**Dictamen favorable a los §§1–7 y (1)–(25) en los dominios del autor**, con una precisión sobre el representante en el caso $q=p$ de §6.1. Las dos clases son para **el desplazamiento ya reducido módulo $n$**. Tomar literalmente el entero $y+t$ antes de reducirlo puede dar tres clases, incluso con tres cruces auténticos de peso positivo. La biyección que se utiliza en la prueba conserva la cota de (24).

* Sin suponer cobertura ni pérdida pequeña, se obtienen las barreras de rango (1), (2) y de listas (24). La selección libre de parejas en el destino da una estimación centrada, con pesos por pareja constantes en el sitio. La comparación de probabilidades (12) toma allí todas las parejas conservadas.
* Bajo (15) se distinguen los dos sorteos observando el suceso (18). Para la mejora de (22) hace falta (15) **también en la extensión por la franja auxiliar**. El primo comunicado sigue saliendo de la familia indicada por el observador.
* Queda por demostrar que una prueba de coste admisible obtendría ventaja fija para toda sucesión hipotética de pérdida decreciente. **La cota general sigue en $1/e$**. Los dos anexos de esta lectura son consecuencias adicionales de la prueba escrita y quedan separados del dictamen.

## 1. Fuente y contraste inicial

La producción, sobre `1d96935f782e6c6e0f5a990a9d18b21f0a61026f` y versiones 148/15/312, quedó en `7e833adde51664150536ec4041babdecce76eccc`. La reserva de esta lectura es `7ad08a350e17b39eefbb5d055334c1e11cb937c1`, la copia `r20/lectura_sumas351` está en `da8e0127c2b72f48154da47d252c9acce9145166` y ambas tienen estado, prioridad y catálogo **148/15/316**. Entre reserva y copia solo se añadieron reservas. No hay remoto configurado. Cotejé los relevos y la [ficha](../../../docs/research/priority-state.json), con clave `89b50ad7b815cbb4ce442d66809803864080164bb92784c43971ccf68fd9c9fb`.

| Fichero de `research/packets/sumas_conjuntas` | SHA-256 verificado |
|---|---|
| `informe.md` | `067c35ed4e3d7d55c5d03f193e5a938e27da17b0592a1a1de63125828eaf1f5e` |
| `verificar.py` | `2aa7b686ee699470a291d0529f953113345dc20c3cd90d0863e75b720a05854a` |

Leí los dos ficheros completos. Para las premisas repasé [B-218, §§1–4 y apéndice](../../packets/incidencias_altas/informe.md), [su dictamen, §§1–4](../lectura_incidencias/informe.md), [B-347, §§2–3](../../packets/pares_activos/informe.md), [B-273, §2.1](../../packets/energia_breve/informe.md) y [B-342, §1](../../packets/filas_desiguales/informe.md). Los antecedentes sobre sumas se contrastan en §4. Uso el teorema de los números primos, la estimación de Mertens para primos, Bézout y los hechos elementales sobre determinantes, Fourier y valores singulares que se detallan abajo. La cota débil del apéndice de B-218 permite el cotejo local sin importar una nueva cota externa de puntos racionales.

**Pregunta puesta a prueba.** Para $I=[1,n]\cap\mathbb Z$ con la suma del grupo $\mathbb Z/n\mathbb Z$ y una clase arbitraria por primo de $A=(n^u,n^v]\cap\mathbb P$, $1/e<u<v\le0.37$ fijos, ¿puede una prueba conjunta acotada ganar una ventaja fija con rango de orden menor que (1) o (2)? Un cruce incluye una pareja **ordenada de primos distintos** activos en su sitio. Mi primer ensayo fue seguir las tres marginales al cambiar de franja, permitiendo una máscara que conociera todo el perfil. Una cola que costara una vez por primo, una masa de destino sin control o una lista escogida conociendo $x$ sin pagar su multiplicidad romperían las respectivas deducciones. El criterio de cierre fue reconstruirlas o dar un contraejemplo en la primera implicación incorrecta, y comprobar la transferencia al [objetivo del #688](../../../docs/research/bottleneck-brief.md).

## 2. Un recorte para todos los pesos, (3)–(5)

Uso $E$ para media uniforme, $X_p$ para las indicadoras en $I$, $D=\sum_{p\in A}X_p$, $L=\log n$, $m=1-2v$, $\tau=3v-1$, $U=n^{\tau/2}L^{-5/2}$ y $s=\sum_{p\in A}1/p\to s_*=\log(v/u)>0$. Para $p\ne q$ el resto chino da $E X_p X_q=1/(pq)+O(1/n)$. Al sumar sobre parejas ordenadas se descuenta $\sum_p p^{-2}\le n^{-u}s$ y el redondeo cuesta $O(n^{-m}L^{-2})$. Todas las cuentas son uniformes en las clases.

### 2.1. Reconstrucción del insumo de incidencias

Para $R=2^i n^u<n^v$, $i\ge0$, sean $R=n^t$, $S=(R,2R]\cap\mathbb P$, $s_i=|S|$, $k=\lceil n/R^2\rceil$, $H=2\sqrt{s_i}$, $d=\sum_{p\in S}X_p$. Para completar el último bloque basta fijar las clases adicionales, por ejemplo a cero, antes de variar los pesos. Si ya hay clases asignadas se respetan. No se asigna dos veces un primo ni se cobran las clases adicionales en $D$. Uniformemente $s_i\asymp R/L$, pues el menor $R$ tiende a infinito. Se tienen $4R^2<n<R^3$, $k<R$ y $k=o(s_i)$ eventualmente.

Dos sitios distintos comparten a lo sumo dos primos, por divisibilidad de su diferencia. Para los $J$ sitios con $d>H$, de suma de grados $Z$, las cuentas por columna dan
$$
 Z^2/s_i\le Z+2J(J-1)\le Z+Z^2/(2s_i).
$$
Por tanto $Z\le2s_i$ y $\sum_{d>H}d^2\le2s_i^2$.

Para los restantes uso $N=\binom{s_i}2$ parejas sin orden. La fila $e=\{p,q\}$ tiene punto $(pq:z_e:1)$, $1\le z_e\le pq$, de altura $\le n$. Son distintos por factorización única, incluso si todos los orígenes coinciden. En la visita $x$ el índice $j=\lfloor(x-1)/(pq)\rfloor$ pertenece a $[0,k)$ e incluye correctamente el residuo cero. Para $r\in S\setminus e$ activo, $j=(a_r-z_e)/(pq)\bmod r$ y este representante determina el índice entero. Cada $r$ da a lo sumo una marca por fila, ya que $pqr>n$. Su número total es $\frac12\sum_{d\le H}d(d-1)(d-2)$.

Comprobé en particular que se puede usar una única constante en [B-218 (2)](../../packets/incidencias_altas/alcance.md) para estos bloques. Es importante porque hay un número creciente de escalas. Con $\eta=0.04$ y $\epsilon=0.005$, $N\gg n^{2t}/L^2\ge n^{1-t+\eta}$ eventualmente con margen. Reproduzco los pasos que intervienen en la uniformidad.

1. Para un grupo de evaluación de grado $d'$ y tamaño $J'$ igual a la dimensión en ese grado, se agrupan las filas marcadas módulo $r$ por recta $T=Y+\lambda X-a_r Z$. En el plano la dimensión en grado $l$ es $\binom{l+2}{2}$ y en una curva de grado $d_0$ se resta la de grado $l-d_0$, cero en grado negativo. Si $T$ no divide la ecuación reducida de la curva, multiplicar por $T$ es inyectivo en el cociente, incluso con reducción reducible. La filtración por potencias de $T$ pierde a lo sumo $D'=d'+1$ dimensiones por nivel en el plano y $D'=d_0$ en la curva. Una base adaptada levantada como múltiplos enteros de esas potencias, completada con múltiplos de la ecuación original, tiene cambio invertible localmente en $r$. Cada menor de $a$ filas del grupo gana al menos $\sum_{j<a}\lfloor j/D'\rfloor\ge a^2/(2D')-a$ factores $r$. La expansión por grupos suma estas ganancias sin exigir la misma base para todos. Con $|\det|\le J'!n^{d'J'}$ y $t<\log_n r\le t+\log_n2$, la energía de las frecuencias divididas por $J'$ es $\le4/t+o(1)+5\bar m_{J'}/d'$ donde $\bar m_{J'}$ cuenta marcas medias por fila.
2. Agotadas las bases del plano queda una relación de grado $\le d'$. El apéndice de B-218 aparta $O_\epsilon((d')^2 n^\epsilon)$ puntos en total contando también los restos de las curvas pequeñas. Para las grandes se puede tomar un grado fijo $k_0$ con $12/(k_0+3)<\epsilon$. La cuenta por componente de grado $d_0>k_0$ es $O_{k_0}(d_0^2 n^{12/(k_0+3)} L)$. En la carta real los cortes por derivadas y wronskianos iniciales dan $O_{k_0}(d_0^2)$ arcos. Las ramas en los cortes se cuentan con multiplicidad por el defecto de rango del resultante con la derivada en $Y$. En cada arco hay menos de $\mu=\binom{k_0+2}2$ ceros para toda combinación no trivial, por Rolle y los wronskianos. A distancia $h$ de los extremos, diferencias finitas con signo y monotonía dan derivadas de orden $j$ acotadas por $O_{k_0}(n^{k_0}h^{-j})$ para esos monomios en órdenes $j<\mu$. Para longitud $l$ el determinante con denominadores limpios cuesta $O_{k_0}(n^{3k_0\mu}(l/h)^{\mu(\mu-1)/2})$. Tomar $l/h$ un múltiplo suficientemente pequeño de $n^{-6k_0/(\mu-1)}$ y sumar por tramos diádicos da el exponente citado. Las puntas de longitud $n^{-2}$ tienen un número acotado de abscisas por separación. Las componentes no asociadas a sus conjugadas se cuentan por Bézout. Se usa $\sum d_0^2\le(d')^2$.
3. En grado $d_0\le k_0$, más de $d_0d'$ puntos permiten extraer bases por Bézout y obtener por menores una ecuación primitiva de altura polinómica uniforme. En grado $\ge2$ solo hay un número acotado de primos $r>R$ que admiten un factor lineal del tipo utilizado. Al sustituir $Y=c+aX$ en la ecuación afín, los coeficientes extremo inferior y superior son polinomios no nulos en $c$ y $a$ respectivamente. Si uno es constante bastan sus divisores. En otro caso una combinación de los coeficientes evita las a lo sumo $d_0^2$ parejas de raíces complejas, pues una anulación simultánea daría una recta en la curva. Los dos resultantes sucesivos dan un entero no nulo de altura polinómica, divisible por los primos excepcionales, retirando también divisores de los coeficientes principales. En una recta vertical no hay coincidencia. Para $Y=cZ+aX$ se retiran los divisores de los denominadores y en cada término real $x\ne c$ los del numerador de $x-c$, de coste acotado. El posible $x=c$ añade a lo sumo $H$ marcas por fila y $H/k\ll n^{5v/2-1}=o(1)$.
4. Si el resto tiene tamaño $N_j>n^{0.39}$ se usa $d'=\lfloor\sqrt{N_j}n^{-\epsilon}\rfloor\in[n^{0.16},R)$ y se agrupan puntos hasta dejar $N_{j+1}\ll N_j n^{-\epsilon}$. Se trabaja solo sobre el resto. Al final $n^{0.39}\sqrt{s_i}/N=o(1)$ por $0.39<3u/2$. Promediar las energías con el tamaño de cada grupo y usar $\sum N_j/(N d')\ll n^\epsilon/\sqrt N$ acota la norma del vector de frecuencias dividido por $N$ por
$$
 \sqrt{4/t}+o(1)+O\!\left(\sqrt{\bar m\,n^\epsilon/\sqrt N}\right)
$$
antes de reintegrar las rectas, con $\bar m$ la media de marcas antes de las supresiones. Para $B_i=\sqrt{s_i k}$ se sigue $\bar m\le B_i\|\text{vector}\|_2+O(k)$, por las $s_i k$ coordenadas posibles. Como $B_i n^\epsilon/\sqrt N\ll n^{(1-3t)/2+\epsilon}\sqrt L=o(1)$, dividir por $B_i$ da una desigualdad de la forma $X\le O(1)+o(1)\sqrt X$. Así $\bar m=O(B_i)$, sin suponerla acotada de antemano.

Esto ya basta para la tercera potencia. Al reintegrar una visita por fila la energía del vector añadido es $\le2+H^3/N=2+o(1)$, contando aparte los sitios iguales que admiten a lo sumo $H^2$ filas y $H$ marcas comunes. Puesto que $(\sqrt{4e}+\sqrt2)^2<24$, se recupera también el uso literal de B-218 (2) en B-351, con $O(Nk)$ marcas suprimidas y $\sum F_{r,j}^2\le24N^2$. No hacen falta los resultados posteriores de B-218 sobre cinco primos.

### 2.2. Sumar las escalas

En cada bloque los dos primeros momentos están acotados por resto chino y la tercera potencia se reconstruye sumando los factoriales de órdenes tres, dos y uno con coeficientes $1,3,1$. El término $s_i^2 B_i/n\asymp R^{3/2} n^{-1/2}L^{-5/2}$ tiende a infinito incluso para el menor bloque. Por tanto
$$
 \|d1_{d>H}\|_2\ll R n^{-1/2}L^{-1},\qquad
 \|d1_{d\le H}\|_3\ll R^{1/2}n^{-1/6}L^{-5/6}.
$$
Sea $d_+$ la suma de las partes altas y $d_-$ la de las bajas. En $\Omega=\{D\le2d_-\}$ se tiene $D\le2\sum_i H_i\ll n^{v/2}L^{-1/2}$. Fuera, $D\le d_++d_-$ implica $D\le2d_+$. Minkowski y las dos series geométricas de razones $2$ y $\sqrt2$ dan $ED^2 1_{\Omega^c}\ll n^{-m}L^{-2}$ y $ED^3 1_\Omega\ll U$. Esta elección se hace una vez y sirve para todo $K$, toda ventaja y todos los pesos. El control exhibe un sitio de $\Omega$ que excede el corte local de un bloque.

### 2.3. Espectro y momentos

Escribo $\nu=1_\Omega D(D-1)$, $\nu_\omega=1_\Omega\sum_{p\ne q}\omega_{pq}X_pX_q$, $s_\omega=\sum_{p\ne q}\omega_{pq}/(pq)$, $s_1=s^2-\sum_p p^{-2}$ y $h_\omega=\nu_\omega-s_\omega$, con $|\omega_{pq}|\le1$. Se pueden elegir los pesos con todos los datos y sin factorización, pero son constantes en el sitio de destino. El factor constante del desarrollo en caracteres de paso $pq$ suma exactamente $s_\omega$ antes del recorte. Para denominador reducido $p$ los coeficientes agrupados son de módulo $\le2s/p$. En denominador completo $pq$ suman a lo sumo $2/(pq)$ por los dos órdenes.

Para $\widehat h(\xi)=E h(x)e^{-2\pi i x\xi/n}$, las frecuencias racionales separadas por $\delta\ge n^{-2}$ cuestan en conjunto $O(1+L/(n\delta))$ antes de multiplicar por los coeficientes. Basta ordenar por distancia a $\xi/n$ en ambas direcciones y sumar la cota geométrica. Así los denominadores primos cuestan $O(n^{-u}(1+n^{-m}L))$, y un bloque $R<pq\le2R$ cuesta $O(R^{-1}+RL/n)$ por separación $1/(4R^2)$. Al sumar estas dos progresiones geométricas y añadir el coste de $\Omega^c$ se obtiene $\Delta=\sup_{\omega}\|\widehat{h_\omega}\|_\infty\ll n^{-m}L$, pues $u>m$. Vale también para $\xi=0$. No se supone que $s_\omega$ sea la media exacta tras la poda.

Finalmente $\|\nu\|_2^2\le(\sup_\Omega D) ED^3 1_\Omega\ll n^{(4v-1)/2}L^{-3}$. Su producto con $\Delta$ cuesta $O(n^{(8v-3)/2}L^{-2})=o(1)$. Para $b_p=1_\Omega X_p(D-1)$ se suman puntualmente $\nu$ y, al cuadrado, $1_\Omega D(D-1)^2\le1_\Omega D^3$. Con $a_K=\nu1_{D\le KU}$, $K\ge1$, se obtiene $E(\nu-a_K)\le ED^3 1_\Omega/(KU)$ y $E a_K^2\le KU ED^3 1_\Omega$. Quedan (4) y (5).

## 3. Matrices, colas y normalización, (6)–(13)

La matriz $H_{xy}=h_\omega(\pi(x)+\sigma(y))/n$ sobre $\ell^2$ se obtiene de la convolución por permutaciones de filas y columnas y una reflexión. Sus valores singulares son los módulos de los coeficientes del grupo. Para $T_{xy}=F(x)B(y)G(x,y)/n$, $|G|\le1$, se tienen $\operatorname{rg}T\le r$ y $\|T\|_{\rm HS}\le\|F\|_2\|B\|_2$. El promedio de (6) es $\operatorname{tr}(H^{\mathsf T}T)$, de módulo $\le\Delta\sum_j s_j(T)\le\Delta\sqrt r\|T\|_{\rm HS}$, donde $s_j(T)$ son los valores singulares. La trasposición preserva la norma incluso para matrices complejas.

En (7), al insertar $U_j(x)V_j(y)$ y sumar por Cauchy, los dos cuadrados son $\sum_j\|FU_j\|_2^2$ y $\sum_j\|BV_j\|_2^2$. Basta el producto de los dos máximos euclídeos. Si ya hay una matriz acotada de rango $r$, se gana la misma estimación con $\sqrt r C$. Para intervalos de sumas enteras no se confunden las vueltas. En el grupo de orden $2n$ los coeficientes de un intervalo están acotados por $1$ en cero y por $O(1/\min(j,2n-j))$ fuera. Se reparte la raíz del módulo a los dos caracteres de entrada y la fase a uno. Cuesta $O(L)$ en la parte matricial, también para diferencias por reflexión. La indicadora misma sigue acotada por uno en las colas.

**Una sola suma.** En el rectángulo donde $D(x),D(y)\le KU$, (6) cuesta $O(\sqrt r\Delta K U^2)=O(K\sqrt r\,n^{5v-2}L^{-4})$. Para el complemento tomo $\lambda=\nu-a_K$. Si $z=\pi(x)+\sigma(y)$, $|h_\omega(z)|\le\nu(z)+s_1$ y
$$
 E_{x,y}\lambda(x)\nu(y)(\nu(z)+s_1)
 =2s_1 E\lambda E\nu+E_{x,y}\lambda(x)\nu(y)h_{\mathbf1}(z).
$$
Aplicar (6) con rango uno al último término cuesta $\le\Delta\|\nu\|_2^2$. Se intercambian $x,y$ para la otra cola. Esto da (8)–(9) uniformemente en ambas permutaciones y evita todo uso de independencia condicional de los tres sitios.

**Una suma por primo.** Con $|F_p|\le b_p$, $|B_p|\le a_K$, las dos permutaciones y $\omega(p)$ pueden variar con $p$. Según (5) y (6), la suma de módulos es a lo sumo
$$
 \sqrt r\,\Delta\|a_K\|_2
 \sqrt{|A|\sum_p\|b_p\|_2^2}
 \ll\sqrt{Kr}\,n^{-m+v/2+3\tau/4}L^{1-1/2-15/4}.
$$
Así salen $(19v-7)/4$ y $-13/4$ de (10). Cuando $|B_p|\le\nu$, con **las dos permutaciones comunes** la parte de $y$ grande se domina, tras tomar módulos, por
$$
 E_{x,y}\left(\sum_p b_p(x)\right)\lambda(y)(\nu(z)+s_1).
$$
La suma en $p$ se hace antes de (9), luego (11) solo se paga una vez. No se restringe $D(x)$ de nuevo en (10)–(11).

Como contraste algebraico, en un grupo de 30 sitios dése a cada uno dos etiquetas exclusivas y al cero cuatro en total. Entonces $\nu=2+10\,1_{\{0\}}$, $E\nu=7/3$, $\lambda=12\,1_{\{0\}}$ al cortar a grado tres, $h=\nu-E\nu$ y $\|\widehat h\|_\infty=10/30$. Para cada etiqueta $p$ de sitio $x_p$ usemos $z_p=x-x_p+y$. Todas las colas caen en el mismo máximo de $h$. Multiplicando por $30^3$, la suma de los términos absolutos con $b_p,\lambda,h$ da $243600$, y al quitar $2(E\nu)^2E\lambda$ en esa escala quedan $126000$. Su cuadrado supera $(10\cdot30)^2\cdot260\cdot12^2$, la cota espectral al reunir las entradas como en (9). Esto refuta ese paso algebraico con permutaciones variables. El ejemplo usa etiquetas abstractas y deja sin decidir una posible estimación aritmética distinta para esas permutaciones.

**Probabilidades.** Con permutaciones comunes, las densidades de (12) respecto de la media producto son $\nu(x)\nu(y)/M_0$ y $\nu(x)\nu(y)\nu(z)/M_1$. Escribo $E_0,E_1$ para las respectivas esperanzas. Ambas leyes usan $\nu$ sin el corte auxiliar $KU$. Las masas son $M_0=(E\nu)^2\to s_*^4$ y $M_1=s_1 M_0+O(\Delta\|\nu\|_2^2)\to s_*^6$. Para un observable $G$ de módulo a lo sumo uno queda tras centrar el término de (8) dividido por $M_1$ y un error de módulo $\le|s_1M_0-M_1|/M_1$. Con el primer primo público se suma con $b_p$ y se usa (10)–(11). No se divide por la probabilidad de cada etiqueta. Para ventaja $\ge\eta>0$ primero se elige $K$ fijo grande y solo después $n$ grande, sin cambiar las leyes. Despejar y elevar al cuadrado da
$$
 r\gg_{\eta,u,v} n^{4-10v}L^8,\qquad
 r\gg_{\eta,u,v} n^{(7-19v)/2}L^{13/2}
$$
respectivamente. La segunda barrera crece en $v=7/19$ por el logaritmo. Para $v>7/19$ por sí sola acaba siendo trivial.

Dadas las posiciones, las dos parejas ordenadas son independientes y uniformes sobre las activas correspondientes en ambas leyes. El sesgo en $z$ no altera este núcleo. La probabilidad del primer primo es $b_p(x)/\nu(x)$. Integrar el segundo primo y el azar del emisor da $t_{p,j}(x)$, y promediar el cruce propio de $y$ y el azar del receptor da $f_{p,j}(y)$. Por tanto (13) es una suma de $r$ matrices de rango a lo sumo uno. Si se omite $p$, se promedian ambos primos del emisor. El azar público independiente se condiciona antes de usar la cota y se integra después, sin exigir que el promedio de matrices conserve su rango. El mismo emisor en las dos leyes permite al receptor ensayar el indicador que alcanza la variación total de $(p,j,y)$. Las conclusiones son uniformes para los mensajes de los tamaños indicados.

## 4. Comparación con las leyes anteriores

En [B-266, §§2–7](../../packets/operador_filas/informe.md) se suman enteros sin vuelta cíclica. Se compara el máximo sobre objetivos **dentro** de la media por fila o pareja con pesos $1/p$ o $1/(pq)$. Para $1/e<u<v<3/8$, con las familias y los cortes de aquel trabajo, las marcas por factor han de ser comunes a todas las filas. Con pérdida pequeña se obtienen la comparación para tres términos de una fila y para dos más dos, y la divergencia para dos más uno en la clase de (6). El multiplicador adicional en su (18) puede depender de la suma parcial mientras se comparan las dos expresiones en la misma progresión de paso $pq$. [Su alcance](../../packets/operador_filas/alcance.md) no lo lleva al paso de la progresión al intervalo.

En [B-269, §1](../../packets/tres_raices/informe.md) el sitio raíz pesa $D_A(D_A-1)$ y se escogen tres primos distintos de esa misma raíz cuando existen. Se considera una suma de tres filas ponderada por $pqr/n^2$ y el máximo sobre objetivos enteros. El corte $7/19$ aparece porque $(19v-7)/2$ es el exponente del umbral de grado de la raíz en su (3). Aquí aparecen dos cruces de partida y un peso de tercer sitio. Se controla una máscara conjunta por rango o factorización y se puede revelar un primo de un sumando. Se trata de promedios en $(x,y)$, sin comparación uniforme de la frecuencia de cada objetivo entero. Esta distinción no depende de la validez de la propuesta de B-269. Ninguna de sus conclusiones ni los teoremas de mezcla de B-266 son premisas de este dictamen.

## 5. Marginales y cambio de franja, (14)–(23)

### 5.1. Las tres marginales

Para $\alpha,\beta$ unidades módulo $n$ y $t$ arbitrario en el grupo, sea $z=\alpha x+\beta y+t$. En la primera ley las marginales de $x,y$ tienen exactamente densidad $\mu=\nu/E\nu$. En la segunda, ensayar contra cualquier marca acotada por uno de $x$ o $y$ cuesta, al centrar $\nu(z)$, a lo sumo $\Delta\|\nu\|_2^2$ antes de normalizar. Para observar $z$, cambio de $(x,y)$ a $(x,z)$. Entonces
$$
 y=(-\beta^{-1}\alpha)x+\beta^{-1}(z-t)
$$
es suma de dos permutaciones. Centrar $\nu(y)$ contra $\nu(x)\phi(z)$ o $\nu(x)\nu(z)\phi(z)$ cuesta respectivamente $\Delta\|\nu\|_2$ y $\Delta\|\nu\|_2^2$. Los términos principales son $s_1 E\nu E\phi$ y $s_1 E\nu E(\nu\phi)$. Como $E\nu-s_1=o(1)$, tras dividir por $M_0,M_1$ resultan las densidades $1,\mu$ salvo $o(1)$ en variación total. Esto prueba (14), uniformemente en las unidades y el traslado.

La restricción sobre $z$ importa. Incluso para las clases reales, se podrían elegir permutaciones comunes $\pi,\sigma$ que lleven el soporte de $\nu$ a los primeros $h$ sitios, $h=|\operatorname{supp}\nu|$. Por $\nu\ge2$ en el soporte, $2h/n\le E\nu\to s_*^2<1$. Con esas permutaciones la suma en el primer sorteo se concentra en a lo sumo $2h$ residuos y dista de la uniforme al menos $1-2h/n$. Las estimaciones anteriores de norma para permutaciones arbitrarias siguen siendo compatibles con este ejemplo.

### 5.2. Pérdida y soporte

Ahora $Q\subset(n^\ell,n^{b_Q}]\cap\mathbb P$, con $1/e<\ell<b_Q<1/2$ fijos, contiene $A$ y, cuando se usan, las familias disjuntas $P,B$ de masas recíprocas separadas de cero. Escribo $\rho=n^{2b_Q-1}+n^{-\ell}$ y supongo (15), $w=E(D_Q-1)_+\to0$. Para $J\subseteq Q$, $s_J=\sum_{p\in J}1/p$, $g_J=(D_J-1)_+$. Las identidades puntuales detrás de (16) son
$$
 D_J(D_J-1)-g_J^2=g_J,\qquad
 D_JD_I-g_Jg_I=1_{\{D_JD_I>0\}}(D_J+D_I-1)\le g_Q
$$
para $I,J$ disjuntas en la segunda. Los errores medios tras contar parejas y quitar diagonales son $O(w+\rho)$. Al dividir por las masas respectivas, $\|g_J/s_J-g_I/s_I\|_2^2=O(w+\rho)$, con las normas de cada sumando acotadas. De aquí y Cauchy se obtiene la cadena en norma uno
$$
 \frac{D_P D_B}{s_Ps_B}
 \ \longrightarrow\ \frac{g_Pg_B}{s_Ps_B}
 \ \longrightarrow\ \frac{g_A^2}{s_A^2}
 \ \longrightarrow\ \frac{\nu}{E\nu},
$$
con costes $O(w)$, $O(\sqrt{w+\rho})$, $O(w+\rho)$, respectivamente. El último incluye (3) y la normalización por $E\nu$ en vez de $s_A^2$. Así (17) se aplica a la indicadora de $H=\{D_P D_B>0\}$, que tiene densidad a lo sumo $w$ y masa $1-o(1)$ para $\mu$. También sirve $H=\{D_A\ge2\}$ sin $P,B$. (14) da (18).

Con ambos índices de sorteo equiprobables, $1_H(z)$ y el índice discrepan con probabilidad $o(1)$. Un acierto $\ge1/2+\eta$ en esa predicción da diferencia de esperanzas de al menos $2\eta-o(1)$ para la probabilidad de responder uno. Si ambas entradas se restringen a conjuntos de masa $1-o(1)$ para $\mu$, la unión de los dos fallos cuesta $o(1)$ en las dos leyes por (14). Extender por cero fuera del rectángulo mantiene el rango. Una restricción arbitraria sobre la pareja no tiene esa propiedad.

### 5.3. Transferir el experimento completo

Añádase a $Q$ la franja disjunta $C=(n^{u_0},n^{v_0}]\cap\mathbb P$, $1/e<u_0<v_0<u$, $v_0\le0.37$, ajustando $\ell$ y manteniendo (15). Para $J=A,C$ se usa su propio recorte fijo y $\mu_J=\nu_J/E\nu_J$. El cálculo anterior da $\|\mu_A-\mu_C\|_1\ll\sqrt{w+\rho}$. Basta telescopar para el primer sorteo.

Para el segundo, $\theta=\min(\mu_A,\mu_C)$, $d=1-E\theta=\tfrac12\|\mu_A-\mu_C\|_1$. Para cada $\mu=\mu_A,\mu_C$, $\psi=1-\theta/\mu$ donde $\mu>0$, y cero fuera, cumple $0\le\psi\le1$ y $E\mu\psi=d$. La masa $M=E_{x,y}\mu(x)\mu(y)\mu(z)$ es $1+o(1)$ por (4), (6). La diferencia entre este producto y el de $\theta$ es no negativa y su integral, por $1-\prod(1-\psi_i)\le\sum\psi_i$, es a lo sumo
$$
 M\left(3d+\sum_{a=x,y,z}
   \|\mathcal L_1(a)-\mu E\|_{\rm TV}\right)=o(1).
$$
Aquí $\mathcal L_1(a)$ es la marginal respectiva del segundo sorteo y $\mu E$ la ley en el intervalo. Cuento tres entradas incluso al repetirse posiciones. Para las dos franjas se compara con el **mismo** producto menor y luego se normaliza. Esto da (20) sin multiplicar una distancia en norma uno por un máximo creciente.

Un ejemplo algebraico comprueba por qué se necesitó la tercera marginal. Sea $n=a^2$, $a\ge5$ entero, $S=\{x\equiv1\bmod a\}$ en el grupo y $j=2$ o $2+a$. Use densidad $\mu_j=(a-1)1_S+a1_{\{j\}}$. Las dos leyes de un sitio distan $1/a$ en variación total. En el segundo sorteo con $z=x+y$ solo sobreviven $x,y\in S$, $x+y=j$, con masa antes de normalizar $(1-1/a)^2$. Ambas entradas son uniformes en $S$, a distancia $1/a$ de la ley correspondiente. Sin embargo los dos destinos son constantes distintos y las leyes de parejas tienen soportes disjuntos. Es una falsación de la deducción por dos marginales en abstracto. No son grados de un sistema de primos.

### 5.4. Mantener el primo comunicado

Sea $P'$ disjunta de $C$ en $Q$, de masa acotada inferiormente y $|P'|\ll n^b/L$. El exponente $b$ de esta cuenta puede ser menor que $b_Q$. Usar el mismo núcleo condicional de $x$ al primo, con símbolo vacío donde no haya ninguno, no aumenta la variación total. Para $P'=A$ el núcleo uniformemente distribuido en los activos de $A$ es el de (12), también cuando se pasa a muestrear sitios con $C$.

Fijado $0<c\le s_{P'}/(4s_C)$ uniformemente, fuera de $\mathcal G=\{D_C\ge2,\ D_{P'}\ge cD_C\}$ y con $D_C\ge2$, la diferencia $g_C/s_C-g_{P'}/s_{P'}$ es $\ge D_C/(4s_C)$. Por (16) el coste en $\mu_C$ es $O(w+\rho)$ y en las dos leyes es $o(1)$ por (14). Dentro, las probabilidades del núcleo suman uno y sus cuadrados suman $1/D_{P'}$. Por ello
$$
 \sum_{p\in P'}\|\widetilde b_p\|_2^2
 =E1_{\mathcal G}\nu_C^2/D_{P'}
 \le c^{-1}ED_C^3 1_{\Omega_C}\ll U_C.
$$
Para la variante de (21) basta el mismo presupuesto de cuadrados sobre el alfabeto declarado, salvo masa $o(1)$ de $\mu_C$. Se incluye cualquier símbolo vacío si se conserva como posible observación. En el núcleo uniforme original ese símbolo ya desaparece en $\mathcal G$. No se elige un primo nuevo mirando $y$.

En (10) se sustituye ahora $\sqrt{|A|}$ por $O(n^{b/2}L^{-1/2})$ y el resto por sus valores para $C$. Las colas comunes de (11) usan $\sum\widetilde b_p\le\nu_C$. El nuevo exponente es $-(1-2v_0)+b/2+3(3v_0-1)/4=(17v_0+2b-7)/4$. Así se obtiene (22), con potencias $4-10v_0$ y $(7-17v_0-2b)/2$ y logaritmos como antes. Para $v_0=0.368$ y $b=0.37$ dan $8/25$ y $1/500$. Si (15) vale en cada extensión fija admisible, (23) permite aproximar por debajo $4-10/e$ y $(7-17/e-2b)/2$. Se elige primero la potencia y luego los extremos fijos. No se obtiene de este límite uniformidad para franjas que se estrechan con $n$. El umbral para $b$ está entre $0.37302475$ y $0.37302476$.

## 6. Listas y pruebas de fallo

### 6.1. El orden de elección en (24) y los extremos de (25)

Considero la segunda ley, $z=x\pm y+t$ en el grupo, $t$ fijado antes de la muestra y $p$ primer primo del cruce de $x$ en $A$. Cada uno de los $r$ mensajes permite al receptor proponer hasta $k$ primos de $(n^\ell,n^b]$ con $1/e<\ell<b<1/2$. Basta acertar **alguno** en su clase dada. No se usa (15).

Por (5), (14), restringir los tres grados de $A$ a $D\le KU$ deja fuera probabilidad $O(K^{-1})+o(1)$ para $K$ fijo. Condiciono el azar común independiente y fijo la aleatoriedad del receptor para cada mensaje posible. Dados $p,y$ y el cruce propio de $y$, se puede tomar la unión de todas las listas antes de sumar en $x$. El cruce de $y$ sigue teniendo el mismo núcleo uniforme. El conjunto resultante puede depender de esos datos y del perfil entero, pero tiene a lo sumo $kr$ elementos. El mensaje real puede usar $x$ y sus dos primos, de modo que no se puede imponer esta independencia en $x$ a una sola lista elegida.

Escribo $h=(\pm y+t)\bmod n$ en $\{0,\ldots,n-1\}$. Si $q\ne p$, en $x\le n-h$ vale $z=x+h$ y después $z=x+h-n$. La clase de $p$ en $x$ y la condición del candidato sobre $z$ fijan una clase módulo $pq$ en cada tramo. Las longitudes suman $n$, por lo que la media es incluso $\le1/(pq)+2/n$. Esto implica (25), con $pq<n$ eventualmente. Para $q\ne p$ el argumento tolera también clases escogidas por el receptor. En los sitios conservados $b_p(x)\le KU X_p(x)$ y $\nu(z)\le K^2U^2$. Se paga así
$$
 O\!\left((KU)^3 E\nu\, kr n^{-\ell}\sum_{p\in A}1/p\right)
$$
antes de dividir por $M_1$.

Para $q=p$ la clase **debe ser la misma** que en $x$. Entonces $h$ o $h-n$ es múltiplo de $p$. El conjunto admisible de $h$ tiene tamaño $\le2(n/p+1)$. La aplicación $y\mapsto h$ es biyectiva desde $I$, luego el peso medio de $\nu(y)$ en su preimagen recortada es $O((KU)^2/p)$. No hace falta que la preimagen sea globalmente unión de dos clases en los enteros. El peso medio recortado de $b_p(x)$ es $\le KU(1/p+1/n)$ y $\nu(z)\le(KU)^2$. El coste total de la diagonal, sin multiplicador por listas, es
$$
 O((KU)^5\sum_p p^{-2})\ll (KU)^5 n^{-u}=o(1),
$$
pues $5\tau/2\le0.275<u$. Para $kr=o(n^{\ell-3\tau/2}L^{15/2})$ el primer coste tiende también a cero. Se deja crecer $n$ y después $K$, lo que prueba (24).

**Comprobación de la precisión sobre $y+t$.** En $n=337$ uso $2x\equiv1\bmod q$ para $q=7,11,13,17,19$. En los sitios siguientes el grado es dos. Para $p=7$, $t=101$ y la suma con signo positivo se obtienen

| $x$ | $y$ | $z$ | Entero $y+t$ | $(y+t)\bmod 7$ | $h\bmod 7$ |
|---:|---:|---:|---:|---:|---:|
| 193 | 39 | 333 | 140 | 0 | 0 |
| 319 | 215 | 298 | 316 | 1 | 1 |
| 298 | 314 | 39 | 415 | 2 | 1 |

Todos los $x,z$ tienen activo el 7. El último desplazamiento se reduce a $78$. El control negativo usa deliberadamente $415$ para mostrar el primer fallo de la lectura en enteros. En el mismo sistema, fijados $p=7$, $y=39$, $t=5$, los $x$ posibles en la segunda ley son $67,270$, con destinos $111,314$. Sus conjuntos de etiquetas son $\{13,17\}$ y $\{11,19\}$. Una lista de un primo, fija para esos datos, acierta en un caso a lo sumo. Con un bit que distingue los dos $x$, el emisor puede escoger entre $13$ y $11$ y acertar en ambos. Es una comprobación del coste de unir las listas, sin afirmar optimalidad asintótica de $kr$.

### 6.2. Qué descartan los dos ensayos

Si todas las clases pasan por $n$, antes del recorte $x=y=n$ contribuye $(|A|(|A|-1))^3/n^2\asymp n^{6v-2}L^{-6}\to\infty$ a la masa triple. El coste en la media de una sola entrada es $O(n^{-m}L^{-2})$. Esto invalida el paso a tres pesos completos incluso cuando una sola entrada apenas cambia.

Bajo (15), $1_H(x+y)$ distingue las leyes por (18). Puede enviarse $x$ entero con $n$ opciones. En el grupo completo el rango de la matriz es el tamaño del soporte de la transformada del indicador, por la reflexión de (6). Una suma de caracteres de norma de coeficientes $C$ factoriza con coste a lo sumo $C$ al repartir raíces de módulos. Si su salida está acotada por uno y la ventaja es fija, (8) obliga a $C\gg n^{2-5v}L^4$. El peso $D_P D_B$ puede superar uno y no justifica la misma estimación de colas.

La clase de un solo primo da la igualdad de dos vectores coordenados unitarios en la suma entera. Para la vuelta cíclica hay dos igualdades separadas por máscaras de intervalo. El coste directo de sumar todas las de $A$ es $O(|A|L)$, superior a la escala buscada. En §6.3, si un $G$ complejo de módulo $\le1$ logra el error medio $<1/2-\eta$ respecto de $1_H(z)$ en la mezcla equiprobable, su error respecto del índice del sorteo es $<1/2-\eta+o(1)$. En particular
$$
 1-\operatorname{Re}(E_1G-E_0G)\le E_1|1-G|+E_0|G|
 \le1-2\eta+o(1).
$$
Responder uno con probabilidad $(1+\operatorname{Re}G)/2$ conserva ventaja fija. La hipótesis de error sobre la mezcla es esencial. Aproximar solo en la primera ley se consigue con cero.

## 7. Consecuencia para el #688

Una prueba con ventaja separada de cero y rango de orden menor que la barrera correspondiente en **toda sucesión**, incluso sobre subsucesiones de tamaños, con (15) excluiría tales sucesiones. Para franjas fijas esto implicaría $\liminf_n\min w>0$. Si $w\ge\delta>0$ eventualmente, para cada $e^{-1-\delta}<c<1/e$ los primos de las franjas fijas están en $(n^c,n]$. Al completarlos con una clase por cada otro primo, el exceso solo aumenta. La proporción cubierta queda acotada por
$$
 \sum_{n^c<p\le n}1/p+\pi(n)/n-\delta
 =\log(1/c)-\delta+o(1)<1.
$$
Por monotonía se excluyen también los cortes superiores. El extremo inferior estricto y la convención del supremo dan $\limsup\varepsilon_n\le e^{-1-\delta}$ tomando $c$ arbitrariamente próximo por arriba. Si se emplean extensiones fijas como en (23), una sucesión de coberturas con cortes tendiendo a $1/e$ tendría exceso $o(n)$ por la misma suma uniforme de recíprocos, y pérdida relativa $o(1)$ en cada extensión fija. El razonamiento sigue valiendo para $o(n)$ huecos al restar la proporción cubierta. En particular, si el límite superior fuera $1/e$, se podrían aproximar los supremos por exponentes con cobertura en una subsucesión. Ni la construcción de §6.3 ni una pérdida positiva uniforme quedan demostradas. No se decide ninguna de las dos partes del problema.

## Anexo A del lector · Dos comprobaciones cambiando el extremo superior

### A.1. Otra vía para el momento recortado

La [cota finita de B-253 (1)–(2)](../../packets/copias_filas/alcance.md) proporciona una verificación alternativa de (3). Cotejé los [§§1–6 de su demostración](../../packets/copias_filas/informe.md) con los [§§1–2 del dictamen](../lectura_copias/informe.md). Para cualquier $S\subset(R,2R]$ de $s_i$ primos, $R\ge2$ y $n<R^3$, una clase por primo, allí se demuestra
$$
 \sum_{x\in I}d(x)(d(x)-1)\min((d(x)-2)_+,2k)
 \le24s_i^2\sqrt{s_i k},\qquad k=\lceil n/R^2\rceil .
$$
En esa prueba cada tercer primo marca a lo sumo un término por fila. Con $B_i=\sqrt{s_i k}$ se copian $k$ veces las filas de más de $23B_i$ marcas y se usan $2k-1$ índices posibles por primo. El defecto de rango módulo cada primo fuerza una relación de grado $\le\lfloor B_i/5\rfloor$. La selección de un factor por clase de traslaciones exige bloques de $k$ para los factores no verticales **del máximo común divisor** de las relaciones trasladadas. Se conserva una sola copia por fila superviviente. Al contar raíces, un residuo de producto admite hasta $s_i/2$ parejas, porque fijado un factor el otro está determinado en un intervalo más corto que el tercer primo. Con el coste de las direcciones excepcionales, el balance de marcas es $\le(23/2+2/25+2/5)s_i^2 B_i<12s_i^2 B_i$ antes de contar los dos órdenes. No hay un límite en $t$ que deba intercambiarse con la suma de bloques.

En toda la banda $1/e<u<v\le3/8$, $s_i/k^2\ll n^{5v-2}/L=o(1)$, luego $d\le2\sqrt{s_i}$ implica $d\le2k$. Se conserva en esos sitios la terna completa. Esto da el mismo (3) sin prolongar siquiera el último bloque. El extremo $v=3/8$ todavía da $\Delta\|\nu\|_2^2\ll L^{-2}$ y $5\tau/2=5/16<u$ allí. Así la prueba de las estimaciones (1)–(25) se extiende con este insumo hasta ese extremo manteniendo las restantes hipótesis y la precisión sobre (25). Se conserva el umbral propio de cada potencia. En particular la segunda fila de (22) solo tiene exponente positivo si $17v_0+2b<7$. Esta ampliación del dominio es independiente del uso de B-218 por el autor.

### A.2. Retirar una parte superior pequeña conservando las etiquetas

Hay una mejora para ventaja fija que no necesita (15). Fíjese $u<v'<v$ y $A'=(n^u,n^{v'}]\cap\mathbb P$, con las mismas clases de $A$ en los primos comunes. Para comparar los dos experimentos incluso con los dos primos de cada cruce registrados, mantengo en $A'$ solo los cruces de $\Omega_A\cap\Omega_{A'}$. Su peso de sitio es
$$
 \nu_* = 1_{\Omega_A\cap\Omega_{A'}}D_{A'}(D_{A'}-1).
$$
La diferencia en media respecto de $\nu_{A'}$ es $\le ED_A^2 1_{\Omega_A^c}$. Por tanto $\|\widehat{\nu_* -s_{\mathbf1,A'}}\|_\infty\ll n^{-m}L$ usando el $m$ de la franja grande. Además $0\le\nu_*\le\nu_A$. Por (6) las masas de los productos con dos y tres pesos $\nu_*$ tienden a $\log(v'/u)^4$ y $\log(v'/u)^6$, respectivamente, para las mismas permutaciones comunes.

Estas medidas sin normalizar están contenidas en las dos correspondientes de $A$ y $A'$, **también con las etiquetas**. Basta contar cada par de cruces y, en el segundo sorteo, el cruce adicional en $z$, con el mismo peso elemental $1/n^2$. Para dos medidas que dominan una medida común de masa $M_*$, la distancia en variación total tras normalizar es $\le1-M_*/\max(M_A,M_{A'})$, al integrar el mínimo de las dos densidades normalizadas. Poniendo $\lambda=\log(v'/u)/\log(v/u)$ se obtiene
$$
 \|\mathbb P_{0,A}-\mathbb P_{0,A'}\|_{\rm TV}\le1-\lambda^4+o(1),\qquad
 \|\mathbb P_{1,A}-\mathbb P_{1,A'}\|_{\rm TV}\le1-\lambda^6+o(1).
$$
No se está infiriendo esta comparación de dos marginales. Se construyó una medida común de los tres sitios mediante la inclusión de familias y (6).

Para una ventaja $\ge\eta>0$ en $A$ elijo $v'<v$ fijo tan próximo que $2(2-\lambda^4-\lambda^6)<\eta/2$. La misma prueba conserva ventaja $\ge\eta/2$ para $n$ grande en $A'$. Puede mantener como parámetros fijos todas las clases de $A$. Las matrices se restringen sin aumentar rango y, para los protocolos, se mantienen los mismos mensajes sobre las etiquetas comunes. Así se puede sustituir $v$ por ese $v'$ en (1) y (2) para la ventaja fijada. En particular, en $v=7/19$ el rango con primo ha de crecer al menos como una potencia positiva que puede depender de $\eta,u$. También en (24) basta
$$
 \limsup_n \frac{\log(kr)}{\log n}\le \ell-3\tau/2
$$
para $kr\ge1$. Si una subsucesión tuviera éxito separado de cero, se conservaría parte de ese éxito en una franja fija $A'$ por la segunda distancia. En ella el exponente admisible sube estrictamente y se aplica (24), contradicción. La retirada en este argumento se elige para comparar dos leyes ya definidas. No se modifica la retirada original al formular el resultado.

## Anexo B del lector · Una obstrucción para contrastes por primo con signos

El ensayo de §6.3 permite combinar las congruencias de los primos. Para una familia concreta de esas combinaciones se puede obtener una barrera incluso sin contar el rango. Supónganse las clases de la fuente, $z=\alpha x+\beta y+t$ en el grupo, $\alpha,\beta\in\{-1,1\}$, sin primo comunicado ni hipótesis (15). Sea $J\subset(n^\ell,n^b]\cap\mathbb P$ con una clase dada por primo, $1/e<\ell<b<1/2$. Si se repiten primos de $A$, se usan sus mismas clases.

Sea $|G|\le1$ y supóngase que existen funciones no negativas $a_q(x),b_q(y)$ con
$$
 |G(x,y)|\le \sum_{q\in J} a_q(x)b_q(y)X_q(z),\qquad
 A_2^2=\max_x\sum_q a_q(x)^2/q,\qquad
 B_2^2=\max_y\sum_q b_q(y)^2/q .
$$
Los $b_q$ de este anexo son coeficientes del contraste, independientes de la notación de (5). Estas hipótesis incluyen sumas con signos o fases y varias coordenadas por primo, tomando sus normas euclídeas y usando Cauchy. También permiten la truncación de la salida en módulo. Entonces, para $K\ge1$ fijo,
$$
 E_0|G|+E_1|G|
 \ll K^{-1}+(KU)^3 A_2B_2+o(1).                                      \tag{B}
$$

En efecto, para cada $x,q$ se tiene la cota sin recortar
$$
 E_y D(y)X_q(z)\le(2+3s)/q .
$$
Para $p\ne q$ en la suma de $D$, los dos tramos de pendiente $1$ o $-1$ de (25) cuestan $\le1/(pq)+2/n\le3/(pq)$. Para $p=q$ basta $EX_p\le2/q$. Esta vez el candidato está fijo al sumar sobre los primos de la entrada, por lo que se paga una sola diagonal. Lo mismo vale en $x$ fijado $y$.

En el primer sorteo restrinjo los grados de $x,y$ a $\le KU$ y en el segundo los tres, con gasto $O(K^{-1})+o(1)$ por (5) y (14). En la región conservada $\nu(y)\le KU D(y)$ y, si figura, $\nu(z)\le(KU)^2$. Integrando primero en $y$ y usando $E\nu=O(1)$, los valores esperados restringidos de $\sum_q a_q(x)^2 X_q(z)$ son $O(KU A_2^2)$ y $O((KU)^3 A_2^2)$ en los dos sorteos. Las masas normalizadoras siguen siendo las originales. Para $\sum_q b_q(y)^2 X_q(z)$ se intercambian $x,y$. Cauchy en los sitios y en $q$ prueba (B), ya que $U\to\infty$.

Así $A_2 B_2=o(U^{-3})$ obliga a que ambas esperanzas tiendan a cero, enviando primero $n$ y después $K$ a infinito. En particular, si se omiten los divisores $q$ en la definición de las dos normas, basta que el producto de esas normas sin peso sea $o(n^{\ell-3\tau/2}L^{15/2})$. La potencia supera a $2-5v$ en $\ell+v/2-1/2>0$. Esta comparación de potencias se refiere a los coeficientes que exhiben los contrastes por primo. Una factorización arbitraria de (7) no proporciona esa mayoración. El resultado excluye incluso una ventaja debida a muchas contribuciones pequeñas de estos contrastes, además de las listas breves de §6.1.

## Comprobaciones y relevo

### Fuentes

Las nueve rutas de la ficha coinciden con sus SHA-256, al igual que las dos referencias complementarias del §7 del autor y los dos ficheros examinados. Para reproducir la identificación completa, a esas trece rutas añadí las cuatro siguientes.

| Ruta adicional | SHA-256 |
|---|---|
| `research/packets/filas_desiguales/informe.md` | `c7dd1c713f0f8d1df3308ee5283a77c9daa33a00d8ead0dff81294edb6cc0db8` |
| `research/packets/copias_filas/alcance.md` | `58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f` |
| `research/packets/copias_filas/informe.md` | `3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1` |
| `research/reviews/lectura_copias/informe.md` | `60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334` |

Ordené las rutas relativas a la raíz, sin `..`, y concatené por cada una su SHA-256 hexadecimal minúsculo, dos espacios, ruta y salto LF. Las diecisiete líneas dan `973119455a48c7127ea55b6ddf423fc854a2d65bbbea7025da14553af05eb219`. Verifiqué la identidad de los ficheros al producirse B-351, en la reserva, en la copia y en el cotejo con `main` en `01889921ca56bf8b886bea2541ac155a512095dd`, versiones 151/15/317. La aceptación posterior de B-347 en esa referencia conserva el recorte del §3.

### Reproducción

Ejecuté desde la raíz con Python 3.12.14 los siguientes controles. Para cada resultado comprobé el código, la ausencia de salida de error y la identidad de bytes de la salida estándar entre ambos modos.

~~~sh
ulimit -v 2097152
export PYTHONDONTWRITEBYTECODE=1
python3 - <<'PY'
from pathlib import Path
import subprocess
c = "operador_filas energia_breve incidencias_altas pares_activos sumas_conjuntas filas_desiguales tres_raices copias_filas"
r = "lectura_incidencias lectura_copias lectura_sumas351"
files = [Path("research/packets", d, "verificar.py") for d in c.split()]
files += [Path("research/reviews", d, "control.py") for d in r.split()]
for path in sorted(files):
    for args, code in (([], 0), (["--self-test"], 10)):
        results = []
        for mode in ([], ["-O"]):
            p = subprocess.run(["python3", *mode, str(path), *args], capture_output=True, timeout=7)
            if p.returncode != code or p.stderr:
                raise SystemExit((path, args, p))
            results.append(p.stdout)
        if results[0] != results[1]:
            raise SystemExit(path)
        print(path, code, results[0].decode().strip())
PY
python3 tools/verification/packet_gate.py check --packet-dir research/packets/sumas_conjuntas --strict-warnings
python3 tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/lectura_sumas351/control.py
git diff --check
python3 tools/check_public.py
~~~

Los once programas dieron códigos 0 y 10 en los dos modos, 44 ejecuciones en total. El SHA-256 conjunto de los once programas con la misma convención de rutas es `fec326e3b20f7a35b6c444836ec6752881f20ef5a009616be78c5a9f8ad0bc76`. Reproduje las dos salidas del §7 del autor, con sus huellas `e90f733ede707cf4e7388dc80b8a4e381f638fb443fc230f073a33824e56c3c3` y `69848113d230d804c5c1b5dc6e35baa0c2d0592de8df14f00603728a85d1abee`. El análisis del programa y el recibo del autor, así como el análisis estático independiente, pasaron sin errores ni avisos. Pasaron también la comprobación de espacios y el control público local, con 3089 archivos, 522 módulos, 320 lemas y objetivos, 209 investigaciones y 5 reservas en esta copia.

El [control independiente](control.py), SHA-256 `c3a398f54d5c4f64acbe36339db9cf3b399f487c1a102aebbd51c7f38c232621`, dio las siguientes salidas.

~~~text
CONTROL_OK ('8/25', '1/500', '203/1000') (450457, 1764, (564, 1326)) (720, 52, 9216, 1872) (48, 384, '97/3') (243600, 126000) ((24, 90316, 1, 2), (1348, (1124, 1000))) (12, 8)
VIOLATION: diagonal p=7 (298, 314, 39) desplazamiento 415
~~~

Huellas con LF final · `6965f59d1cce012c19501dd51bd1b011597171dc2f31d0f901791fce063dec69` y `fa337fb8fb2c9358065a736daa9a5fb4b877a33f36f4e078528e38c5bd95de35`. En la tanda conjunta la ejecución más larga de este control tardó 0,977 segundos, con el límite de memoria indicado. El caso negativo cambia la reducción del desplazamiento en la misma comprobación del caso positivo.

* En $n=450457$, con bloques sobre $137$ y $274$, se prolonga la última franja en cuatro primos. Se excluye $n$ y se conserva $1$ aunque su primer bloque pasa el umbral. El control coteja los índices de las marcas y las cuentas de ternas ordenadas.
* El modelo de seis sitios comprueba las desigualdades matriciales con signos, 720 permutaciones, los errores de las tres marginales para dos pesos y 24 sumas afines, las repeticiones de sitio, la energía de las etiquetas y la comparación de las submedidas del anexo A. El espectro se calcula con $2\cos(2\pi j/6)$ entero. Las dos falsaciones abstractas de §§3 y 5.3 se ensayan por separado.
* Para las clases reales de §6.1 se cotejan 90 316 residuos candidatos, además de la diagonal y las listas con mensaje. Se prueban 1348 combinaciones de signos y traslados en la estimación del anexo B. Estos tamaños distinguen identidades y cuantificadores. No prueban los límites asintóticos ni suponen que los exponentes de las franjas se realicen en los ejemplos.

### Primer paso siguiente

Para el ensayo de §6.3 propongo medir directamente el coste de (7) en el rectángulo $\operatorname{supp}(\nu)^2$ para
$$
 G(x,y)=1-(1-\sqrt w)^{D_A(x+y)} .
$$
En una sucesión con (15), $0<w<1$ eventualmente por la masa positiva de parejas. Esta función ya tiene ventaja $1-o(1)$. En la primera ley, por (14) y $1-(1-\sqrt w)^d\le d\sqrt w$, su media es $O(\sqrt w)+o(1)$. En la segunda, $\nu 1_{D_A\le w^{-3/4}}\le w^{-3/4}g_A$ da masa $O(w^{1/4})+o(1)$ a esos destinos. En el resto $1-G\le\exp(-w^{-1/4})$. Para obtener una contradicción habría que factorizar la matriz restringida con coste $o(n^{2-5v}L^4)$. Conviene ensayar primero si agrupar los términos de la expansión del producto antes de tomar módulos permite controlar ese coste. Sumar costes de congruencias individualmente no lo consigue y (B) limita las mayoraciones de contribuciones por primo. La factorización queda abierta. La revisión es escrita y no se ejecutó Lean ni se modificó el estado matemático.
