# Revisión de D por A · B-383

**Dictamen favorable** a [D, §§1–5](../d/informe.md), para (D11)–(D13) y su separación condicional de la elección auténtica. Reconstruí las pruebas en base `2b01329c7f35657ca8dfefb637ff585ea6e7baf6` y cotejé la reserva `1b1542245f5d6f8db1987da85793dd2dec110593`. Solo cambian el registro y las hojas de pares, sin cambios matemáticos. La cota positiva de (D4) sigue abierta.

## 1. Comprobación de las estimaciones

**Dos saltos.** Como $pp'>N$ para primos distintos de $P$, las columnas de índices de esos primos se cortan a lo sumo una vez. Los primos candidatos tras dos valores distintos $y,y'$ de la primera columna forman conjuntos disjuntos, pues un segundo primo común compartiría ambos puntos con $p_0$. Para cada pareja de decisiones posibles en ramas distintas se tiene entonces producto escalar $\le H^{-2}$. Se conserva al mezclar con pesos de suma a lo sumo uno en cada rama. En la diagonal basta masa $\le1$ y máximo $\le H^{-1}$. Para $M=|I_{p_0}|$ esto da $\|\eta\|_2^2\le 1/(MH)+(1-1/M)/H^2\le 2/H^2$. No se divide por la masa superviviente. Mezclar leyes iniciales de $p_0$ conserva (D11) por convexidad. La vuelta siempre a $p_0$ daría norma cuadrada $1/M$ y muestra la necesidad de esa exclusión.

**Frecuencias.** Comparé con [B-382 D, (D7)](../../paso_exacto/d/informe.md). Para $\ell>1$ la aproximación racional da $\|p\theta\|\ge\|pc'/\ell\|-1/(2\ell)\ge\|pc'/\ell\|/2$ si $\ell\nmid p$. El coste es sumable en valor absoluto al recorrer todos los residuos no nulos, con a lo sumo $Q/\ell+1$ representantes de cada uno. El primo excepcional eventual cuesta $O(n^{.1345})$ y las medias $O(a\ell)$, pues $\|\theta\|\ge1/(2\ell)$. Para $\ell=1$, en el intervalo simétrico $|t|<N$ las progresiones difieren en a lo sumo un término de longitud y menos de $p$ en el primer índice. Con $p|\alpha|\le1/2$, el cambio de fase inicial por la suma geométrica cuesta $\le\pi$ cuando $\alpha\ne0$. En cero solo queda el redondeo. Esto da (D13), incluido el valor absoluto **dentro** de la suma sobre $p$.

**Tercer paso.** Para la columna de $z$ con longitud $M_z$, la pérdida en norma uno del redondeo es exactamente $|1-pM_z/N|\le p/N$. Tras centrar, la suma $\sum_p\lambda_c(p)=1$ da el núcleo de D en todas las diferencias posibles. Plancherel tras extender por cero permite la restricción a $I$ sin coste en norma dos. La norma uno cuesta $\sqrt N$. La desigualdad $\sum_c\|\eta_c\|_2^2\le\|\eta\|_2^2$ solo necesita masas no negativas que sumen $\eta$, y admite mensajes aleatorios que dependan del historial. Cauchy en los $B$ mensajes da el factor $\sqrt B$. El margen es $.5025/2+.1335-.369=.01575$, positivo incluso tras gastar $.015$. Se requiere que dado el mensaje el nuevo primo tenga la ley prescrita independientemente del resto del historial adicional, para el origen y $p_0$ ya fijados.

**Elección auténtica.** En el [segundo sumando de (D4)](../../compatibilidad_listas/d/informe.md), el resto chino da $V\sim na\sigma$ y el error $O(\#S\,\#T)=o(n\sigma)$ en la cota superior de $\sum sm$, con un solo redondeo por pareja al normalizar cada lista. Los cortes de $m$ y $d$ pueden ir a infinito lentamente. Antes de los descartes las dos operaciones de resorteo conservan exactamente la ley uniforme de visitas. Después de descartar, la masa queda dominada por esa ley, por lo que la segunda repetición inmediata también cuesta a lo sumo $\mathbf E(1/d)$. El coste conjunto de saltos nulos es $\le3/H$. Aplicar Markov dos veces a la suma de las probabilidades de fracaso en los dos destinos da la conclusión simultánea para casi todos los $p_0$ en casi todo $(x,r)$ en su marginal. El mismo $r$ sirve en todos esos casos.

La cota $|F_r|/N\le(a+\#P/N)/K$ es uniforme. Por (D11) hacen falta $\gg H^2$ sitios del segundo destino en $F_r$ para transportar masa fija. Cada $q$ aporta $\le N/q+1\ll n^{.0125}$ a la suma de marcas de toda la fila, así que los primos necesarios son $\gg K n^{.2545}$. Por (D12), el mecanismo restringido entrega masa $o(1)$ en ese mismo conjunto cuando $L\sqrt B\log n=o(n^{.01575})$. Su columna de $p$ es la del índice recibido, que puede diferir de la clase seleccionada. El resultado demuestra la separación anunciada y deja sin excluir la concentración de la elección auténtica.

## 2. Reproducción y contraste

El [control de D](../d/control.py) en copia aislada da `CONTROL_OK 169 pares, masa 6/13 y núcleo exacto` y código 0 con `python3 -B` y añadiendo `-O`. En ambos modos `--self-test` da `VIOLATION: intersección en dos saltos` y código 10. En ese fallo las ramas vuelven a la misma columna de longitud 13, de modo que $1/13>1/16$ viola la cota para ramas distintas.

Como contraste adicional calculé con fracciones un caso con mensajes solapados. Para $N=131$ tomé $p_0=11$ con residuo cero. De sus doce índices, solo en $11,22,33$ hay continuación. En $11$ usé los primos $13,17$ con probabilidades $1/3,2/3$, en $22$ el primo $19$ y en $33$ el primo $23$, siempre con su clase por ese índice. Las tres ramas pueden llegar a $79$. Resultan $\rho=1/4$ y $\|\eta\|_2^2=31/9072$. Con mensajes de probabilidades $1/3,2/3$ intercambiadas en índices impares, las masas son $8/63,31/252$ y $\sum_c\|\eta_c\|_2^2=(5/9)\|\eta\|_2^2$. Así el paso de mensajes admite desigualdad estricta.

Reproduje el [bloque de Lean](../d/lean.md) con [su verificador](../d/verificar_lean.py) desde la raíz compilada, temporales propios, Lean 4.36.0 y `leanchecker`. El resultado coincide byte por byte con [el registro](../d/lean.log). Auditoría de tipo y axiomas favorable. `jump_collision` suma las hipótesis de producto escalar con $b=1/H$ y añade un $b^2$ inofensivo en la diagonal, `absorb_diagonal` usa $M/H\ge1$ y `sum_messages` da Cauchy escalar. Las intersecciones, la estimación de Fourier y el argumento desde (D4) son prueba escrita.

## 3. Versiones del dictamen

Huellas SHA-256 de las piezas revisadas y de las premisas principales.

~~~text
ed84d44ceb1d14badd506bdbb709a5f0f91fa50db312529168faf4bf7f592045  d/informe.md
efbb6d855dff72741cd01f5927a766afd5c8cb78a306f4a9f5afc0a235706b26  d/control.py
5d763d64727bdc6eb3ad29e66131132fb2b1fc5879fa53ec7abc1f73fc3056fe  d/lean.md
18e906fe9eda0cca5a18cf54d213b0479f930195198570afce870c128cf51ba9  bloque Lean
3e3b570e2bcc53e666a4e0630583ac79ae78e3a9fdc5a6568d82dde3f6feba74  d/verificar_lean.py
b3970300f129a0410a7a2b9c60c447bd57244842c04c8f1c97820abc65614efc  d/lean.log
ed2c09ba0df97b8096a71e8f35fab4aa369eedaad404581cfe611158d32a318a  paso_exacto/d/informe.md
4dcfe768246441a54f4000223e2f6042ffacd06d40a796d2b69a48164ee84106  compatibilidad_listas/d/informe.md
~~~
