# B-261 · Revisión del proceso de colores y del orden de elección

Codex, revisión independiente `lectura_proceso`, lote 131, 27 de diciembre de 2026 UTC. Base de reserva `a97754ad8e594f7f210c698ba10aff6a449be7a5`, copia `564959e9e58f9f24e09e6be5bf7e3b388a833fd4`, versiones 91/13/168. Clave `5697c7d95e1bc010513122cbf9ecab4a1fe6a55128f73c573329b8e48073d0f1`.

**Dictamen favorable a (1)–(21), incluidas (9a)–(9b) y (10a)–(10d), en sus dominios.** Leí completos el [informe de Codex, `proceso_colores`](../../packets/proceso_colores/informe.md) y su [verificador](../../packets/proceso_colores/verificar.py). Reconstruí las pruebas. Las palabras de colores únicos recuperan la masa de los cruces en una hipotética sucesión crítica. El modelo sin una clase global por primo prueba que la repetición individual y los recuentos de parejas especificados pueden coexistir sin esa masa de palabras dobles. No se excluyen las sucesiones críticas ni se mejora la cota $1/e$.

| Fuente de producción | SHA-256 comprobado |
|---|---|
| `informe.md` | `bc392c302f1d2f610b5bdf6b5dbf656c937a31add676a399065402a121aa9958` |
| `verificar.py` | `e2686aea3e6e69f68ddbc584dac1fa37bccff910766b88d326124c904fb78cb6` |

**Precisiones para el alcance.**

* En (9) hay un mismo desplazamiento $h$ en toda la suma y una lista común por lado. En (10b) se fijan las clases, las listas admisibles y toda la familia de cuadros antes de elegir un multiplicador por primo. Al final se permite escoger un cuadro de esa familia y después un múltiplo corto de $pq$ por pareja. Intercambiar la familia y los multiplicadores destruye el umbral, incluso con un solo cuadro. Lo pruebo en §4.
* En (10d) se mantienen $w=o(1)$ y la restricción de longitud de la frase anterior a la fórmula. El resultado uniforme sin pérdida pequeña es (10c). Para la variante $c_n\to c\in(1/3,1/2)$ de la línea 323 se debe sustituir la banda auxiliar de la línea 331 cuando quede fuera del corte. Doy la justificación en §4.
* En (14) entra $\mathcal C$ y puede añadirse la diagonal. La frase de la línea 402 sobre $pq>n$ corresponde a los excesos que se reparan en §6.1 del autor. La extensión de (14) a esos productos es falsa por integralidad, como muestro en §6.

**Pregunta y falsación.** ¿Se obtiene una ley de cruces simultánea para las mismas palabras en todos los ensayos permitidos sin imponer velocidad de convergencia a $w$? El primer ensayo fue escribir el error por índices de una sola fila y enfrentar dos órdenes de juego en un intervalo pequeño. Un coste que se repita por cuadro, un signo incorrecto en el segundo extremo, un fallo del cupo individual o una doble palabra frecuente en la construcción invalidarían pasos distintos. El criterio de cierre fue obtener la cadena cuantificada y una prueba que distinga ambas repeticiones, o aislar su primer fallo.

## 1. Intervalo y máscaras de traslaciones

Tomo $I=\{1,\ldots,n\}$ y $E=n^{-1}\sum_{x\in I}$. En §§1–4 fijo una sola clase $a_p\bmod p$ por primo de $\mathcal P=(n^{c_n},n]\cap\mathbb P$, $c_n\to1/e$. Escribo $X_p$ para su indicador en $I$, $Y_p$ para la incidencia exclusiva en **toda** $\mathcal P$, $B_p=X_p-Y_p$, $D_T=\sum_{p\in T}X_p$, $s_T=\sum_{p\in T}1/p$, $g_T=(D_T-1)_+$, $W=n E g_{\mathcal P}$ y $w=W/n$. Las señales se prolongan por cero y $|h|<n$ en (4)–(5). En las cuentas auxiliares de índices se prolongan las congruencias por periodicidad.

La valoración de $\binom{2j}{j}$ da $\sum_{j<d\le2j}\Lambda(d)\le j\log4$, con $\Lambda(p^i)=\log p$ y cero en los demás enteros. Sumando en potencias de dos da $\sum_{d\le y}\Lambda(d)=O(y)$ y, separando en $\sqrt y$, $\pi(y)\ll y/\log y$. En $\log(\lfloor y\rfloor!)=\sum_{d\le y}\Lambda(d)\lfloor y/d\rfloor$ los pisos cuestan $O(y)$ y las potencias de orden mayor, a lo sumo $y\sum_{j\ge2}\log(j)/(j(j-1))$. Comparar con la integral de $\log t$ y dividir por $y$ da $\sum_{p\le y}(\log p)/p=\log y+O(1)$. Por partes contra $1/\log t$ se obtiene
$$
 \sum_{n^b<p\le n^d}1/p=\log(d/b)+O(1/\log n)
$$
uniformemente con $0<b_0\le b\le d\le1$. Esto reproduce la entrada de [B-72 §1](../../packets/adversaria/informe.md) y [B-211 §1](../../packets/ecos_traslados/informe.md).

Se tiene $E D_{\mathcal P}=s_{\mathcal P}+O(\pi(n)/n)=1+o(1)$. Así la fracción de huecos es $1+w-E D_{\mathcal P}=w+o(1)$. Solo se usará la hipótesis $w=o(1)$ cuando corresponda. En un sitio múltiple $D_{\mathcal P}\le2g_{\mathcal P}$, luego $E\sum B_p\le2w$. La familia ordenada $\mathcal C=\{(p,q)\in\mathcal P^2:p\ne q,\ pq\le n\}$ tiene tamaño $O(n/\log n)$ al sumar $\pi(n/p)$ para $n/p\ge n^{c_n}$. En $I\cap(I-h)$ hay una clase módulo $pq$ para $p\ne q$, o una clase módulo $p$ si $p=q$ y $p\mid h$, y ninguna en el caso diagonal restante. Esto prueba (3)–(4) con un redondeo por pareja.

Para $R\subseteq\mathcal P\cap[1,\sqrt n]$ tenemos $E D_R^2=O(1)$ y $|R|^2/n=o(1)$. En $h\ne0$ la diagonal cuesta $o(1)$ porque $h$ admite a lo sumo dos divisores primos del corte. En $h=0$ aporta $s_R+o(1)$. El producto de grados menos el producto de sumas de colores tiene dos términos mixtos, de media total $\le4w$, y el producto de sumas de $B_p$. Se cumple
$$
 \sum_{p\in R}B_p-g_R=1_{\{D_R>0,\ D_{\mathcal P}\ge2\}},
$$
de norma dos $\le\sqrt w$. Cauchy permite cambiar ambas sumas por $g_R$ a coste $O(\sqrt w)$ en régimen crítico. Resulta (5), con $1-|h|/n$ en el producto de masas. En cero, desechar el producto de errores perdería todos los cruces entre primos distintos.

### La criba de (6)

Fijo $p\in\mathcal P$, $N=n/p$, $q\in\mathcal Q\subseteq\mathcal P\setminus\{p\}$ con $q\le Q\le N$. Para $M$ enteros distintos en $K$ de diámetro $\le20n$ escribo $m_{q,z}=\#\{k\in K:k\equiv z\bmod q\}$. En un período la media de una clase sobre $K$ toma los valores $m_{q,z}/M$ salvo permutación. Su varianza es
$$
 V_q=\frac{\sum_z m_{q,z}^2}{qM^2}-\frac1{q^2}.
$$
Por Parseval es la energía de las frecuencias $a/q$, $1\le a<q$. Se recupera (7) incluso con un traslado entero en $b+pt+h$, porque multiplicar todos los restos de $h$ por $p^{-1}$ módulo $q$ es una permutación. La elección de la clase por $q$ es libre.

Para $Q'/2<q\le Q'$ la diagonal $k=l$ suma $O(1/(M\log n))$ por la cuenta de primos. Cada $k\ne l$ paga a lo sumo $4/Q'$ porque $n^{3c_n}>20n$ eventualmente. Así $\sum V_q\ll1/(M\log n)+1/Q'$. Para $K$ consecutivo, $\max_z m_{q,z}\le M/q+1$ da $V_q\le 1/(qM)$, de modo que desaparece el segundo sumando.

En un intervalo de índices $J$, las frecuencias de un tramo están separadas en el círculo por $\Delta=(Q')^{-2}$. La norma cuadrada de síntesis sin normalizar es $\le\Delta^{-1}+4\pi |J|$. En efecto, por dualidad se evalúa un polinomio trigonométrico de frecuencias $0,\ldots,|J|-1$. Cada evaluación de su módulo cuadrado se domina por el promedio en un arco centrado de largo $\Delta$ más la integral allí del módulo de la derivada del cuadrado. Los arcos tienen interiores disjuntos y la última suma se acota por $2\|T\|_2\|T'\|_2\le4\pi |J|\|T\|_2^2$. El traslado del comienzo de $J$ solo cambia fases.

En este dominio $q>\sqrt N$ eventualmente, pues $pq^2>n$. Si no hay compañeros el centrado es nulo. Para $|J|\le4N$, el coste de cada tramo en norma dividida por $\sqrt N$ es
$$
 \ll Q'/\sqrt{NM\log n}+\sqrt{Q'/N}.
$$
Las sumas diádicas son geométricas. Se obtiene (6), incluso sin necesitar el primer término en el dominio asintótico presente. Si se retiene el grupo bajo del autor, su coste adicional $O(n^{-c_n/2})$ para máscaras generales queda absorbido por $\sqrt{Q/N}$ si hay algún compañero. Esto distingue la cota de la [máscara de ronda 7](../../../concentracion/ronda7/saltos.md) y su [revisión §1](../../../concentracion/ronda7/revisiones/revision_saltos.md) con un único denominador máximo.

## 2. Palabras comunes en la banda inferior

Sean $1/e<u<a\le v\le1/2$ fijos, $A_0=(n^u,n^a]\cap\mathbb P\subseteq R\subseteq\mathcal P\cap[1,P]$, $P=n^v$, $Q=n^a$. Uso
$$
 \rho=|\mathcal P\cap[1,P]|^2/n+n^{-c_n},\quad
 L_*=\frac{PQ^2}{n(\log n)^2},\quad C=\{D_R\ge2\},\quad
 \theta_p=p E B_p.
$$
Para $\lambda_p=1-(s_R/s_{A_0})1_{p\in A_0}$ se tiene $\sum_R \lambda_p/p=0$ y $\lambda_p=O_{u,a,v}(1)$. Fuera de $C$ el cuadrado de $\sum_R \lambda_p X_p$ solo tiene diagonal. Los términos cruzados en todo $I$ suman en media $-\sum_R \lambda_p^2/p^2+O(|R|^2/n)=O(\rho)$. En $C$ la diagonal cuesta $O(w)$. Queda
$$
 \|1_C(D_R-(s_R/s_{A_0})D_{A_0})\|_2\ll\sqrt{w+\rho}.
$$
Es la comparación de [B-196 §1](../../packets/choque_entre_bandas/informe.md) y [B-259 §5](../../packets/espectro_farey/informe.md). Para la masa rige la [corrección de B-259](../../packets/espectro_farey/alcance.md), pues $1_CD_R^2=D_R(D_R-1)+g_R+1_C$.

Con $HP=o(n)$, $H\ge1$, sea $G_k(x)=\sum_R B_p(x+kp)$ para $|k|\le H$. La congruencia garantiza $G_k\le D_R$ en $I$, también con extensión por cero. Fuera de $C$ basta $G_k^2\le G_k$, de media $\le2w$. En $C$ se sustituye el segundo factor por $D_R$ y luego por $(s_R/s_{A_0})D_{A_0}$ con error $O(\sqrt{w+\rho})$ por la comparación y Cauchy. La diagonal de $E G_kD_{A_0}$ cuesta $\le2w$.

Para un conjunto de $M\ge1$ índices autorizados, pongo $y=x+kp=b+pt$ en la clase de $p$. El indicador de los $y$ malos tiene norma $\sqrt{\theta_p}$ con divisor $N=n/p$. El grado de los compañeros en $x$ está dominado por las congruencias en $t-k$ prolongadas, con $Q\le N$. Por (6) la norma de su promedio es $O(1+Q/\sqrt{NM\log n})$. Al sumar las contribuciones de las filas uso
$$
 \sum_R\frac{\sqrt{\theta_p}}p\ll\sqrt w,\qquad
 \sum_R\sqrt{\theta_p/p}\le\sqrt{2w|R|},\qquad |R|\ll P/\log n.
$$
Sale (8) con $O(\sqrt{w+\rho}+\sqrt{wL_*/M})$. Se ha aplicado Cauchy después de promediar en $k$. El promedio se permite también sobre el propio conjunto excepcional.

Supongo ahora $w=o(1)$. Pongo $\tau=(w+\rho)^{1/4}$, $\mathcal E=\{k\in\mathbb Z:|k|\le H,\ E G_k^2>\tau\}$. Si $\mathcal E\ne\varnothing$, absorbo $O(\tau^2)$ contra $\tau$ y obtengo
$$
 |\mathcal E|\ll wL_*/\tau^2\le\sqrt w L_* .
$$
Para cada lista común $\mathbf k=(k_1,\ldots,k_b)$ de $b\ge1$ índices buenos en $[-H,H]$ se tiene $0\le Z_{p,\mathbf k}(x)=1_I(x)\prod_{j=1}^b Y_p(x+k_jp)\le X_p(x)$. Al restar la palabra, en el interior se pierde a lo sumo la suma de los $G_{k_j}$ y en los extremos a lo sumo $D_R$. Contando las clases simples y dobles solo en dos intervalos de ancho $\lceil HP\rceil$ resulta
$$
 \left\|\sum_R (X_p-Z_{p,\mathbf k})\right\|_2
 \ll b\sqrt\tau+\sqrt{HP/n+\rho}.
$$
Para dos listas comunes buenas, con $b$ acotado, el coste de sustituir cada palabra por la incidencia en los productos de (9) es $o(1)$ por Cauchy con $D_R$. En el extremo trasladado su norma no aumenta. Todas esas pérdidas tienen un mismo signo. En la suma de módulos solo hay que añadir $O(|R|^2/n)$ por (4), con la diagonal $1_{p\mid h}/p$ correspondiente. El supremo es exterior a la suma. El $k=0$ es necesariamente excepcional, pues $E G_0^2\ge E D_R(D_R-1)=s_R^2+o(1)$.

Para $A=(n^{0{,}368},n^{0{,}370}]\cap\mathbb P$, $A_0=R=A$, $H=12m$ y $m=\lceil n^{0{,}11}\rceil$, resulta $L_*=n^{0{,}11}/(\log n)^2$. Eliminar los $d\in[m,2m]$ con algún $jd\in\mathcal E$ para $1\le j\le6$ cuesta a lo sumo $6|\mathcal E|=o(m)$. Para $Z_{p,d}=Z_{p,(d,2d,\ldots,6d)}$ y $F_d=\sum_{p\in A} Z_{p,d}$, tomar $h=0$ y omitir la diagonal prueba (1), con masa $E F_d(F_d-1)=\log^2(370/368)+o(1)$ en a lo sumo $W$ sitios. En cambio (2) solo requiere comparar cada $Y_p$ con $X_p$ en ambos extremos y pagar $\sum_A(|k_p|+1)$ por los bordes. El coste total es $\le4W+O(|A|(m+1))=o(n)$ incluso con un $k_p$ distinto por fila.

**Recuento de todos los representantes.** Para $f=g_R/s_R$ y $f_0=g_{A_0}/s_{A_0}$ resulta $\|f-f_0\|_2\ll\sqrt{w+\rho}$ por la comparación en $C$ y $|C|/n\le w$. Maximizo $p E B_p(x)|f-f_0|(x+h)$ sobre $|h|<n$ por separado en cada $p$. Al cambiar a la llegada en la suma ponderada por $1/p$, el grado de procedencia se domina por una clase de fase cambiada por primo. Su segundo momento es $O(1)$ por el mismo recuento doble. Por tanto salvo masa recíproca $O_\gamma(\sqrt{w+\rho})$ todos los errores son menores que $\gamma/2$. Quito también las filas con $\theta_p$ mayor que una constante suficientemente pequeña, a coste $O_\gamma(w)$.

En las restantes, si hay $M>0$ enteros con puntuación $\ge\gamma$, mayorar $g_{A_0}$ por $D_{A_0\setminus\{p\}}$ y aplicar la versión de (6) en la coordenada original a esos $M$ enteros da
$$
 \gamma s_{A_0}/2\ll\sqrt{\theta_p}\big(1+Q/\sqrt{NM\log n}\big).
$$
Tras absorber el primer término queda $M\ll_\gamma\theta_p pQ^2/(n\log n)$, que es (9a). La misma prueba usa $X_p1_C$ en la consulta y en $\theta_p$. También se puede restringir el grado total a $R$ y asumir solo $E g_R\to0$. En el dominio de [B-257 §3](../../packets/giros_comunes/informe.md) se obtiene $O_\gamma(w/\log n)$ al dividir por $p n^{2a-1}$ y sumar con peso $1/p$ fuera de la excepción especificada. El ahorro procede de promediar representantes de todos los residuos juntos.

## 3. Segunda aparición y ventanas locales

Con $J_*=\lfloor\min((w+\rho)^{-1/16},\log n)\rfloor$ y $H=2mJ_*$, la lista $jd$, $1\le |j|\le J_*$, que define $U_{p,d}$, pierde a lo sumo $2J_*|\mathcal E|=o(m)$ candidatos y la norma interior cuesta $2J_*\sqrt\tau=o(1)$. Para toda la banda inferior se conserva $A_0=A$, se toma $R=\mathcal P\cap[1,\sqrt n]$ y $m=\lceil n^{0{,}24}\rceil$. Entonces $L_*=n^{0{,}24}/(\log n)^2$ y $HP=O(n^{0{,}74}\log n)$. En ambos casos $J_*\to\infty$ sin exigir una tasa de $w$.

En las progresiones $T_{pq,h}=\{x\in I:X_p(x)X_q(x+h)=1\}$, $p\ne q$, (9) y (4) dan $o(n)$ fallos **sumados** sobre todas las parejas. Si un tramo tiene proporción de fallos $>\eta$, una selección disjunta en orden de longitud decreciente cubre tras triplicar los tramos seleccionados todo el conjunto afectado. El coste es $\le3/\eta$ veces el número de fallos. Eligiendo $\eta\to0$ despacio se obtiene la conclusión simultánea para todos los tramos del punto retenido. La excepción de puntos puede depender de $h$ y de las listas.

Una inyección parcial dentro de cada progresión pierde a lo sumo un origen por cada fallo en destino. En particular, para $pq\mid u_{pq}$ se pagan los fallos de origen y los de llegada, más
$$
 \sum_{p,q}\left(|u_{pq}|/(pq)+1\right)
$$
por recorte, sobre las parejas retenidas. Esto vale para ambos signos porque $I\cap(I-h)$ es un intervalo. Con $u_{pq}=pq\lceil n^{0{,}80}/(pq)\rceil$ el recorte es $o(n)$ en $A$. En la banda inferior se retiran primero los productos $>n/\sqrt{\log n}$, que cuestan $O(|R|^2(1+\sqrt{\log n}))=o(n)$. Tras la retirada $\max |u_{pq}|=o(n)$ y los dos centros quedan separados más que el alcance de las letras. Se recupera (9b) para dos multiplicadores buenos cualesquiera y, en toda la banda inferior, la constante $\log^2(e/2)$.

**Ventanas de §5.** Para cada $p$ y compañeros $q\le Q_p\le N$, la longitud $L=L_p=\max(1,\lceil Q_p^2/(N\log n)\rceil)$ hace que el promedio de $L$ términos consecutivos del grado prolongado tenga norma $O(1)$ por (6). Si $V$ es la unión de ventanas de longitud $\ge L$ y $T$ la suma de longitudes en la selección disjunta anterior, $|V+[0,L-1]|\le4T$. Ese conjunto está dentro de un intervalo de tamaño $\le4N$. Cada término en $V$ reaparece con peso total uno al sumar el promedio móvil hacia atrás en la ampliación. Cauchy da (12), con coste $O(\sqrt{TN})$. Para las ventanas con proporción mala $>\eta$, $T\le N\theta_p/\eta$. Sumar con los pesos anteriores da (11) con la multiplicidad de los triples.

En $A$, vuelvo a $m=\lceil n^{0{,}11}\rceil$ y tomo $Q_p=n^{0{,}370}$ y $l=\lfloor m/\sqrt{\log n}\rfloor$. La norma centrada del promedio móvil de $l$ términos es $O(l^{-1/2}+(\log n)^{-1/4})=o(1)$ por (6). Cada ventana de longitud $\ge m$ se compara por positividad con las sumas móviles en el intervalo reducido a la izquierda o ampliado a la derecha en $l-1$ sitios. Como $l/m\to0$ y $s_{\mathcal Q_p}=s_A-1/p$, un error $>\epsilon$ en la media implica discrepancia absoluta acumulada $\ge\epsilon|J|/2$ en la ampliación. Las ampliaciones de ventanas seleccionadas se solapan a lo sumo dos veces. Por Cauchy su longitud seleccionada total es $o_\epsilon(N)$ uniformemente. Aplicar (12), sumar y hacer decrecer la tolerancia da (13). En $m$ índices no se repite ningún compañero porque $m<q$. El conjunto malo de la ventana puede soportar casi toda la masa de los compañeros.

## 4. Una palabra por primo y el juego de cuadros

Escribo $L=\log n$. Para cada primo que interviene en $\mathcal C$ fijo un conjunto $K_p$ de enteros distintos con $|K_p|\ge n/(pL)$ y $|k|p\le n/\sqrt L$. Cada palabra $Z_p(x)$ usa las letras $Y_p(x+jk_p p)$ para $1\le j\le b$, con $1\le b\le L^{1/4}$ entero, y se restringe a centros $x\in I$. Se cumple $0\le Z_p\le X_p$. Fijadas la asignación de clases y las listas, se da una familia no vacía $\mathcal H$ de cuadros de enteros $|h_{pq}|<n$. No hace falta simetría. Los pesos $\omega_{pq}\in[0,1]$ se fijan en el juego. La pérdida $\mathcal L_\omega$ es la suma ponderada de las discrepancias absolutas de (10b).

### La elección simultánea y el lado superior

Con el cuadro fijado, el recuento de incidencias cuesta $|\mathcal C|/n$ por (4), aun variando $h_{pq}$. Al pasar a palabras, los centros que pierden alguna letra fuera de $I$ cuestan $O(b/\sqrt L+|\mathcal C|/n)$ en ambos extremos juntos. Basta contar por pareja las dos franjas extremas de anchura $\lceil bn/\sqrt L\rceil$ en la coordenada del extremo correspondiente.

Para las demás pérdidas sorteo $k_p$ uniforme e independientemente en cada $K_p$. Dada una letra $j$, puedo conservar cualquier relación simétrica de parejas, fijada antes del sorteo. Para el primer extremo cobro
$$
 T_p(k_p)=\sum_{q:(p,q)\ {\rm retenida}}
                 E B_p(x+jk_p p)X_q(x+h_{pq}).
$$
Aunque los $h_{pq}$ varíen en la fila, cada compañero fija una clase de $t-jk_p$ al poner $x+jk_p p=b_p+pt$, donde $b_p\in[1,p]$ representa la clase de $p$. En efecto, el índice satisface
$$
 p(t-jk_p)\equiv a_q-b_p-h_{pq}\pmod q .
$$
Hay una sola máscara $-jK_p$ en la fila, de cardinal $|K_p|$ y diámetro $\le20n$ eventualmente. Con $Q_p=n/p=N$, (6) da una norma $O(1)$ porque $Q_p^2/(N |K_p|L)\le1$. Sirve asimismo el tamaño menor $\max(1,Q_p^2/(NL))$ si todos los compañeros cumplen $q\le Q_p\le N$ y se conserva la restricción de borde. De aquí
$$
 \mathbb E_{\mathbf k} T_p\ll\sqrt{\theta_p}/p,\qquad
 0\le T_p\le \sum_{q:(p,q)\in\mathcal C}(1/(pq)+1/n)\ll1/p .
$$
La segunda cota usa $B_p(x+jk_p p)\le X_p(x)$ en $I$. La suma de las esperanzas es $O(\sqrt w)$. Las variables dependen solo de la decisión de su propia fila porque se dejó $X_q$ en el otro extremo. Para cobrar el segundo extremo se repite por separado con el cuadro $(-h_{qp})_{p,q}$, usando el mismo sorteo. No se requiere independencia entre los dos cobros.

Si se retiran los primos $\le n^\alpha$, los cuadrados de los rangos suman $O(n^{-\alpha})$. Para incrementos centrados de rango condicional de longitud $c_i$, la segunda derivada del logaritmo del momento exponencial condicional es una varianza bajo cambio de pesos y vale a lo sumo $c_i^2/4$ por comparación con el punto medio. Integrando desde cero e iterando queda $\exp(t^2\sum c_i^2/8)$ como mayorante del momento. Optimizar en $t$ da la cola $\exp(-2z^2/\sum c_i^2)$ para desviación $z>0$. Esta cuenta sirve también al revelar una permutación, pues dos elecciones en un paso se acoplan intercambiando sus imágenes en las continuaciones uniformes.

Sin retirar filas, $\alpha=c_n$ y $z=n^{-1/10}$ permiten unión sobre $2n-1$ desplazamientos comunes, $b$ letras y ambos sentidos. Así queda (10) con probabilidad tendente a uno si $w=o(1)$ y $b$ es fijo o $b=\lfloor(w+1/L)^{-1/4}\rfloor$. En ambos casos $b(\sqrt w+1/\sqrt L)=o(1)$.

Para $\log|\mathcal H|\le n^a$ y $0\le a\le1$ tomo
$$
 \alpha=\max(a,c_n)+4\log L/L,\qquad z=L^{-1/2}.
$$
Si quedan parejas, la probabilidad total de fallo es a lo sumo $2b\exp(n^a-c n^a L^3)=o(1)$ para cierta constante $c>0$. Para cada pareja omitida el error en valor absoluto es $\le1/(pq)$, ya que la media del producto de palabras está entre cero y la referencia más $1/n$ y $1/n\le1/(pq)$. Al aumentar el corte de $a$ a $\alpha$, la masa adicional es $O(\log L/L)$ por §1, comenzando en $c_n$ si $a<c_n$. Esta cota sirve si se omiten todas las parejas. Con
$$
 M_n(a,\omega)=\sum_{(p,q)\in\mathcal C,\ \min(p,q)\le n^a}
                      \frac{\omega_{pq}}{pq}
$$
resulta la cota superior de (10c) con resto $O(b(\sqrt w+L^{-1/2}))$, incluso sin $w=o(1)$. Las constantes son uniformes en listas, residuos, pesos y presupuesto. La unión probabilística se hace para cada familia propuesta. No da una elección válida conjuntamente para todas las familias posibles.

Si $a=a_n\to1/e$, $M_n(a_n,\omega)=o(1)$ por la masa entre $c_n$ y $\max(c_n,a_n)$. Se obtiene (10b) en el régimen crítico para las dos longitudes indicadas. Una partición fijada en $n^{1/e+o(1)}$ grupos admite elegir un salto por grupo al final porque multiplicar ese recuento por $\log(2n)$ en el presupuesto logarítmico conserva el exponente límite.

### Cota inferior, extremos y órdenes alternativos

Sea $\beta=\min(a,1/2)-4\log L/L$. Uso solo las etiquetas $\le n^\beta$ **que aparecen en alguna pareja** de $\mathcal C$. Así no se precisa un compañero auxiliar. Si se desea uno, para el corte general $c_n\to c\in(1/3,1/2)$ basta fijar $c<u'<v'<1/2$ y emplear $(n^{u'},n^{v'}]$, con más de un primo eventualmente por §1. La banda $A$ concreta de la línea 331 puede quedar bajo el corte en esta variante.

Para las etiquetas escogidas incluyo todos los vectores de enteros $|h_p|<n$ y formo un cuadro por vector. Uso $h_{pq}=h_p$ si está escogido $p$, $h_{pq}=-h_q$ si solo está escogido $q$ y cero en los demás casos. El presupuesto logarítmico es $\le n^\beta\log(2n)\le n^a$, aun si no se escoge ninguna etiqueta. Esta familia puede proponerse antes de conocer las clases. Después de recibir $\mathbf k$ se toma el cuadro indexado por $h_p=k_p p$. Si está escogido $p$ y $Z_p(x)=1$, su primera letra obliga a $Y_p(x+h_p)=1$, incompatible con $Z_q(x+h_p)=1$. Si solo está escogido $q$, la primera letra de $Z_q(x-h_q)$ obligaría a $Y_q(x)=1$, incompatible con $Z_p(x)=1$. Se anulan simultáneamente todos los productos afectados, también si alguna elección es cero.

El coste es al menos $1-1/\sqrt L$ veces la masa con el primo menor $\le n^\beta$. Como el menor nunca excede $\sqrt n$, la masa omitida respecto a $M_n(a,\omega)$ es $O(\log L/L)$. Esto prueba la cota inferior de (10c) para
$$
 V_n(a,\omega)=\max_{\mathcal H}\min_{\mathbf k}
                   \max_{\mathbf h\in\mathcal H}\mathcal L_\omega(\mathbf k,\mathbf h).
$$
Con pesos uno, el primo menor $p=n^t$ aporta la masa de los mayores en $(p,n/p]$, igual a $\log((1-t)/t)+O(1/L)$. La suma en $p$ usa la medida $dt/t$ por §1 y aproximación por escalones. Los dos órdenes duplican el resultado. Para $w=o(1)$ y las longitudes indicadas se obtiene
$$
 V_n(a,1)=2\int_{1/e}^{\max(1/e,\min(a,1/2))}
                 \log((1-t)/t)\,\frac{dt}{t}+o(1).
$$
Esto incluye $a=1/e$ y $a=1/2$. El valor límite cambia al sustituir $1/e$ por $c$ en la variante de corte general. Si $c<1/e$ la hipótesis $w=o(1)$ sería imposible con todas las filas por la propia masa. El umbral del juego está ligado al extremo inferior de los primos disponibles.

**Intento de refutación cambiando los cuantificadores.** Si se eligen las palabras antes de proponer la familia, un solo cuadro $h_{pq}=k_p p$ anula todos los productos. Incluso con $a=0$ el error óptimo de ese juego está entre $(1-1/\sqrt L)M_n(1,\omega)$ y $M_n(1,\omega)$. Si se revela el cuadro antes de escoger las palabras, se aplica (10b) a ese único cuadro y el error es $o(1)$ en régimen crítico para cualquier presupuesto. Estos dos juegos explican por qué el mínimo ha de quedar entre los dos máximos en (10c). Tampoco vale exigir éxito para toda selección en las listas. Es posible incluir el cero en cada lista y elegirlo en todas las filas, perdiendo todos los productos para el cuadro nulo.

### Triángulo y nueva aparición

En el rectángulo de la línea 237, $p\in A$ y $n^{0{,}50}<q\le n^{0{,}62}$, los productos son $\le n^{0{,}99}$ y §1 da $\log(370/368)\log(62/50)$ en el límite. En el triángulo $p\le\sqrt n<q\le n/p$ la suma interior es $\log(2-2t)+O(1/L)$ para $p=n^t$. Se recupera $\int_{1/e}^{1/2}\log(2-2t)\,dt/t$ como en el [contraste de B-238](../../packets/opus_superior/contraste.md). El coste de omitir $pq>n/\sqrt L$ **dentro de ese triángulo** es $O(|\mathcal C|(1+\sqrt L))=o(n)$ en incidencias. Aplicar la inyección de §3 en $h=0$ prueba (10a). El ejemplo $u_{pq}=pq\lceil n/(L^{1/8}pq)\rceil$ separa dos palabras de alcance $\le n/L^{1/4}$ y mantiene $\max|u_{pq}|=o(n)$.

Para cualquier cuadro ya escogido se puede repetir la misma prueba en $T_{pq,h_{pq}}$. La suma de fallos se acota por la discrepancia en (10b) más $|\mathcal C|/n$ en media. El traslado por $u_{pq}$, múltiplo de $pq$ elegido al final, paga ese total otra vez y añade $O(\max|u_{pq}|/n+|\mathcal C|/n)$. El límite uniforme de tamaño se aplica a todos los traslados permitidos. En (10c) se hace esto en las parejas retenidas para la cota superior y se conservan los ceros de la cota inferior.

## 5. Reconstrucción del modelo sin congruencia global

En §§5–6 cada $X_p$ indica un conjunto arbitrario de sitios. Uso el corte del modelo $c_n=1/e+1/\sqrt L$. La suma recíproca es $1-e/\sqrt L+O(1/L)<1$ y la de los activos $p\le n^{1-c_n}$ tiende a $\log(e-1)<0{,}6$. En efecto $e<11/4$ por la serie con resto geométrico y $e^{3/5}>1+3/5+9/50>7/4$. La suma de $1/j!$ hasta $j=6$ supera $1/0{,}368$, luego $A\subseteq\mathcal P$ eventualmente. La cuota de cada etiqueta será $\lfloor n/p\rfloor$.

### Casillas y reparación

Con $r=L^{1/10}$, $M=\lfloor n/r^2\rfloor$ se ponen en cada casilla los activos con probabilidades $r/p$, todo independiente. Para los recuentos $N_F$ de casillas que contienen $F$ se tiene $\mathbb E N_F=M\prod_{p\in F}(r/p)$. La probabilidad de superar $2n/(pr)$ para un activo es a lo sumo $\exp(-(2\log2-1)n/(pr))$ por el momento de base dos. Como $n/(pr)\ge n^{c_n}/r$, el tope simultáneo tiene probabilidad tendente a uno.

Verifiqué los cuatro errores antes de borrar casillas.

1. En $\mathcal C$ los redondeos y el piso de $M$ cuestan $O(|\mathcal C|+r^2)$ al sumar los errores de las medias. La suma de desviaciones absolutas esperadas es $\le\sqrt{|\mathcal C|\sum_{\mathcal C} n/(pq)}=O(n/\sqrt L)$.
2. En parejas de activos con $pq>n$ uso $(N_F-1)_+\le\binom{N_F}2$. El total esperado es $O(n^2\sum_{p\ {\rm activo}}p^{-2}\sum_{q>n/p}q^{-2})=O(n/L)$. La suma interior sobre primos es $O(p/(nL))$ por tramos diádicos desde $n/p\ge n^{c_n}$.
3. Para ternas el mismo segundo factorial da $O(n^2r^2(\sum_{\mathcal P}p^{-2})^3)=O(n^{2-3/e}r^2)=o(n/\sqrt L)$.
4. Si el grado de una casilla es $d$, su momento $\mathbb E e^d\le\exp((e-1)r)$ da $\mathbb E[d^2 1_{d>10r}]\ll\exp((e-6)r)$. Multiplicar por $M$ conserva $o(n/\sqrt L)$.

Markov para la suma permite fijar esos cuatro errores con cota total $O(n/\sqrt L)$ y respetar los topes simultáneos de las filas. Elimino primero los grados altos. Marco luego las casillas sobrantes para cada pareja y terna, con topes $\lfloor n/(pq)\rfloor$ en $\mathcal C$ y uno para las demás parejas y las ternas. Eliminar la unión de las marcas solo puede disminuir cada cuenta. Se pierden $O(n r^2/\sqrt L)$ parejas, incluido el primer descarte. Por tanto se precisan $O(n/r^3)$ casillas nuevas de exactamente dos etiquetas para restaurar las cuentas compatibles. No se crea ninguna terna. Descarto las casillas vacías o simples.

En las casillas finales $S$, $2\le d_s\le10r$ y $\sum_s d_s=O(n/r)$. La ocupación $c_p$ de cada activo está acotada por $(2/r+0{,}6)n/p<\lfloor n/p\rfloor$ eventualmente, pues $n/p\to\infty$ uniformemente. Los inactivos quedan intactos. Para $p\in A$ se tiene
$$
 10r c_p\ge \sum_{q\in A\setminus\{p\}}\lfloor n/(pq)\rfloor
 \ge (s_A-1/p)n/p-|A|\gg n/p,
$$
pues $p|A|=o(n)$ uniformemente. Esto da (16). La adaptación del muestreo de [B-208 §7](../../packets/una_opcion/informe.md) alcanza las parejas que cruzan la raíz al controlar el error agregado. El [contraste de B-255 §3.2](../../packets/opus_varias_filas/contraste.md) reproduce esta cuenta y añade otro presupuesto por primo. No lo usé como premisa.

### Bloques de la banda $A$

Escribo $u=0{,}368$, $v=0{,}370$, $P=n^v$, $B=\lfloor n^{0{,}55}\rfloor$, $R_0=\lfloor n^{0{,}16}\rfloor$, $Z=\lfloor n^{0{,}73}\rfloor$. En cada bloque, incluido el último truncado, tomo $r'$ uniforme en $[1,R_0]$ y $z$ en $[Z,2Z)$ enteros, con independencia. Para $|t|\le2B$,
$$
 0< Z-2R_0B\le z-r't<2Z+2R_0B<n^{2u}
$$
eventualmente, por las holguras $0{,}02$ y $0{,}006$. Como $r'<p$, la regla $p\mid z-r't$ da una clase local por primo y a lo sumo un color en cada sitio. Esto vale al prolongar el bloque dentro del rango indicado.

La discrepancia individual en cualquier intervalo es $O(n/B+1)$, luego el error agregado es $o(n)$. Un desplazamiento de hasta $12m$ pasos por fila solo modifica valores al cruzar el borde de un bloque o de $I$. Sumar los términos de las dos clases a los dos lados de cada borde cuesta $O((n/B+1)|A|(m+1))=O(n^{0{,}93})$. Si hay una palabra en un centro $x$, su primera letra $x+dp$ obliga a que la prolongación del bloque de esa letra asigne $p$ al centro. Como $12mP=o(B)$, hay a lo sumo dos bloques candidatos y un solo primo por bloque. Dos palabras distintas exigen que el centro esté a distancia $\le12mP$ de un borde. Por ello el total factorial es $O((n/B+1)mP)=o(n)$ para **cada** $d$ en la escala, que es (18). Retirar letras no aumenta ese total.

### Parejas en los bloques, (19)–(20)

Fijo $0<h<n$. Para sitios de bloques distintos las probabilidades individuales son $1/p+O(1/Z)$ y su producto tiene error sumado $O(|A|s_A/Z+|A|^2/Z^2)=o(1)$. En el mismo bloque las condiciones para $p\ne q$ son $z\equiv r't\bmod p$ y $z\equiv r'(t+h)\bmod q$. De ahí el signo **positivo** de
$$
 C_{pq}=t+p(h\bar p\bmod q),\qquad z\equiv r'C_{pq}\pmod{pq}.
$$
Dado $r'$, como $2Z<pq$, hay una sola elección o ninguna. La probabilidad es la frecuencia de $\{r'C_{pq}/(pq)\}$ en $[Z/(pq),2Z/(pq))$ dividida por $Z$.

Con $H_0=\lfloor n^{0{,}05}\rfloor$, $\lambda=n^{-0{,}09}$ y $\xi=n^{-0{,}025}$ descarto los $q\mid h$ y los casos de (20). Para $q\nmid h$ y $1\le a\le H_0<q$ la aplicación $p\mapsto ah\bar p\bmod q$ permuta los restos no nulos. Hay a lo sumo $O((1+P/q)(1+\lambda q))=O(P\lambda)$ candidatos por $a,q$. Las excepciones cuestan $O((P+P^2H_0\lambda)/Z)=o(1)$ en probabilidad más referencia, con exponente dominante $-0{,}03$. Para las demás, $H_0B/n^{2u}=O(n^{-0{,}136})=o(\lambda)$, luego $\|a C_{pq}/(pq)\|\ge\lambda$. La suma geométrica normalizada es $O((R_0\lambda)^{-1})$ para esas frecuencias y las opuestas.

El núcleo de Fejér de orden $H_0$ tiene masa uno y está acotado por $1/(4H_0\|t\|^2)$ fuera de cero. Su masa fuera del arco de radio $\xi$ es $O((H_0\xi)^{-1})$. Al ampliar o contraer el intervalo en $\xi$ por cada extremo, convolucionar y sumar o restar esa cota, se obtienen mayorante y minorante puntuales también en los extremos semiabiertos. Los coeficientes no constantes del indicador valen en módulo $\le1/(\pi |a|)$. Así la discrepancia de frecuencia es
$$
 O(\xi+1/(H_0\xi)+\log(2H_0)/(R_0\lambda))=O(n^{-0{,}025}).
$$
Después de dividir por $Z$ y sumar cuesta $O(n^{-0{,}015})$. La diagonal en el mismo bloque requiere $p\mid h$, a lo sumo dos etiquetas. En bloques distintos basta la suma de cuadrados de probabilidades individuales. Ambas contribuciones son $o(1)$.

Para pasar de medias a una realización, cada par de bloques aporta a lo sumo una incidencia del par de primos distintos fijado, porque $pq>B$. Para $h$ fijo un bloque toca a lo sumo dos a la llegada y dos a la partida. En consecuencia cada indicador comparte variables con $O(1)$ otros y la varianza del recuento es a lo sumo una constante por su media. Cauchy da una suma de desviaciones esperadas $O(|A|\sqrt n)=o(n)$ puesto que solo hay un color por sitio. La diagonal se trata por su esperanza. Cambiar un bloque afecta $\le2B$ pares de sitios, cada uno a coste $\le2$ en suma de módulos. Por la desigualdad de §4 con $z=n^{0{,}9}$ la probabilidad de fallo es $\le\exp(-c n^{0{,}25})$. La unión sobre $h>0$ y la trasposición para $h<0$ dan una sola realización simultánea.

## 6. Completar el modelo y delimitar la ley desplazada

Inyecto uniformemente las casillas de grado múltiple en los $G=(1-s_A)n+o(n)$ sitios sin color provisional, completando con plazas nulas. Para $h\ne0$, las posiciones de cada arista son distintas. Su producto esperado de grados aportados por las casillas es $\le(\sum_s d_s)^2/(G(G-1))=o(1)$. Fuera de las plazas disponibles el producto es cero. Una transposición afecta a lo sumo cuatro aristas con coste $O(r^2)$ cada una. Con $z=n^{0{,}9}$ la cola en la suma sin normalizar es $\le\exp(-c n^{0{,}8}/r^4)$, suficiente para obtener (21) uniformemente.

Para $p\in A$ se retienen $\lfloor n/p\rfloor-c_p$ letras provisionales. Son suficientes por $c_p\gg n^{0{,}630}/r\gg n/B+1$. En total se borran $O(n/r)$ letras, luego las leyes de parejas de $A$ cambian en $o(n)$ antes de normalizar. En (2) cada modificación cuesta a lo sumo dos términos, incluso si se desplaza cada fila de modo distinto. Para las incidencias se añaden las $O(n/r)$ entradas de las casillas. Los colores únicos de $A$ solo han perdido términos, así que se conserva (18).

Sea $V$ el conjunto de lugares libres después de la inyección y la retención. Las demandas restantes $l_q=\lfloor n/q\rfloor-c_q$ son no negativas. La cifra de huecos después de satisfacerlas será
$$
 n-\sum_{p\in\mathcal P}\lfloor n/p\rfloor+\sum_s(d_s-1)\ge0 .
$$
Es $o(n)$, y toda la pérdida proviene de las casillas. Los encuentros a desplazamiento cero son los reservados, incluidos los topes de parejas incompatibles y ternas. A diferencia del [anexo de B-253](../lectura_copias/informe.md), aquí las cuotas se exigen sobre el intervalo completo.

Para cada $h\ne0$, al tratar $V$ como un solo color, se conoce el cuadro de $A\times A$ con suma de errores $o(n)$. Restar las sumas por filas y columnas de los recuentos en los intervalos de salida y llegada da las entradas con exactamente un extremo en $V$. Restar del total da $V\times V$. Se pierden a lo sumo $2|S|$ aristas por las casillas. Esta operación solo multiplica los errores agregados por una constante.

Distribuyo uniformemente sobre $V$ los colores restantes y los huecos. La suma de errores absolutos entre las proporciones $l_q/|V|$ y $(1/q)/(1-s_A)$ es $o(1)$ por $|V|=(1-s_A)n+o(n)$, los pisos y $\sum c_q=o(n)$. Dos plazas distintas se muestrean sin reemplazo. Frente al producto, el coste en suma de módulos es $\le2/|V|$ por arista por acoplamiento al repetir solo la extracción que coincide. Quedan controlados los errores de **las medias** de los recuentos.

Para el paso a una realización, el vector $\mathbf N$ restringido a $\mathcal C$ y la diagonal tiene $O(n/L)$ entradas. Una transposición varía el vector en norma uno a lo sumo ocho. Por el acoplamiento de continuaciones, los incrementos de sus medias condicionales tienen norma dos $\le8$. Son ortogonales en esperanza, de modo que
$$
 \mathbb E\|\mathbf N-\mathbb E\mathbf N\|_2^2\le64|V|,\qquad
 \mathbb E\|\mathbf N-\mathbb E\mathbf N\|_1\ll n/\sqrt L.
$$
La segunda norma también cambia en a lo sumo ocho. La cola para $n^{0{,}9}$ permite otra unión sobre $h$. El cambio de referencia de la diagonal cuesta en media $\le\sum p^{-2}+\sum_{p\mid h}1/p=o(1)$. Finalmente pasar de $Y$ a $X$ cuesta $\le2 E D_S+E D_S(x)D_S(x+h)=o(1)$ por (21), ya que los sitios fuera de $S$ tienen grado $\le1$. Esto completa (14). El exceso de toda subfamilia está dominado por $D_S$, luego su autocorrelación en cada $h\ne0$ es $o(1)$ uniformemente.

**Una lectura que sí falla.** No se puede sumar en (14) sobre todas las parejas con $pq>n$. Para $h=1$, $p\in(n^{0{,}40},n^{0{,}45}]$, $q\in(n^{0{,}70},n^{0{,}80}]$, la referencia sin normalizar $(n-1)/(pq)$ es estrictamente menor que $1/2$ para $n$ grande. Cada cuenta entera tiene error al menos esa referencia. Por §1 la suma de errores normalizados sobre ese rectángulo tiene límite inferior
$$
 \ge \log(45/40)\log(80/70)>0 .
$$
La dimensión del vector en la prueba anterior usa precisamente la restricción de producto. A desplazamiento cero para $pq>n$ se exige solo la cota de un encuentro.

Por (16) y el grado mínimo dos, $W\ge \sum_A c_p/2\gg n/r$ y también $W=O(n/r)$. De (2) se deduce $\sum_A E Z_{p,d}=s_A+o(1)$ porque $|Z_{p,d}-Y_p|$ se domina por la suma de las seis diferencias de letras. El mismo argumento con $2J_*$ diferencias sirve para $U_{p,d}$. En efecto $J_*=O(r^{1/16})$, y hasta $|k_p|\le 2m\log n$ el coste de los bordes $O(n^{0{,}93}\log n)$ se absorbe en $O(n/r)$, que ya incluye los cambios posteriores. Por (18) el segundo factorial de las palabras de seis letras es $o(1)$ en media uniformemente en $d$, que es (15). El producto de dos palabras largas en cada uno de dos centros está acotado por el de las dos palabras cortas en origen al ser $J_*\ge6$ eventualmente. Así falla incluso la conclusión de (9b) en el modelo mientras la masa lineal de palabras sigue siendo la prevista.

## 7. Ensayos de refutación y consecuencia para Erdős 688

Si los colores de sitios distintos son independientes con probabilidades $1/(p s_{\mathcal P})$, el producto de un color en $x,x+p$ tiene esperanza agregada $O(\sum_A p^{-2})=o(1)$, incompatible con (2) y la masa $s_A$. Si en cambio las clases de $A$ comparten un centro entero en $I$, fuera de él a lo sumo dos aciertan simultáneamente por $3\cdot0{,}368>1$. Descontar el centro cuesta $O(|A|^2/n)$ en cruces normalizados y los demás fuerzan pérdida $\ge s_A^2/2+o(1)$. Esto concuerda con [B-238 §3](../../packets/opus_superior/contraste.md).

También verifiqué el ensayo de [campoTernas §§1–3](../../../concentracion/ronda8/campoTernas.md). En esta comprobación $A$ denota una matriz alternante invertible de orden seis, $q$ es primo impar y $G=\{(U,V,W,Y,Z)\in(\mathbb F_q^6)^3\times\mathbb F_q^2:U_6=0\}$ tiene tamaño $q^{19}$. Las ecuaciones $U+tV+t^2W=u$, $Y+tZ=u\cdot AW$ de una etiqueta $(t,u)$ con $t\ne0$ dejan libres cinco coordenadas de $V$, las seis de $W$ y $Z$. Dos parámetros distintos dejan $q^5$ puntos porque $U_6=0$ fija $W_6$ y las dos ecuaciones escalares determinan $Y,Z$. Tres parámetros distintos determinan $U,V,W$ por interpolación. Con el mismo parámetro, etiquetas distintas no se encuentran antes de reparar. Al sustituir $u=U+tV+t^2W$ en la ecuación escalar se obtiene
$$
 (Y-U\cdot AW)+t(Z-V\cdot AW)=0.
$$
En una fila dada, la multiplicidad es $q-1$ si la pendiente es cero y uno en otro caso.

Para $b_0=A^{-1}e_6$ se tiene $(b_0)_6=b_0\cdot Ab_0=0$ y $b_0\cdot AW=-W_6$. La variación por $j(0,-t b_0,b_0,0,u_6/t)$ preserva las dos ecuaciones de la fila. El cambio de $V\cdot AW$ es $j(V_6+tW_6)=j u_6/t$, incluido el término cuadrático nulo por alternancia. Se conserva la pendiente y por tanto la exclusividad original. Los $(q-1)\binom{q^6}{2}q^5<q^{18}/2$ encuentros que faltan caben en los $2(q-1)q^{17}$ huecos. Se retiran por etiqueta $(q^6-1)q^5$ simples, disponibles entre $(1-1/q)q^{12}$. Cada palabra reparada de esa etiqueta con al menos una letra exige que el centro fuese simple de ella antes de reparar. El segundo factorial de palabras es cero. El de incidencias es $(q-1)q^6((q-1)q^6-1)q^5/q^{19}\to1$. La repetición individual cambia en media $O(1/q)$ por las retiradas. Son direcciones del grupo finito y este cálculo no postula una versión de (14) en él.

**Primer paso pendiente.** De vuelta en la banda $A$ de primos, $F_d\le D_A$ y
$$
 F_d(F_d-1)1_{\{2\le F_d\le T\}}\le T(D_A-1)_+ .
$$
La masa de (1) puede estar enteramente sobre grados crecientes. La información que falta es una cota que obligue a que una fracción fija de los cruces tenga multiplicidad acotada. Un ensayo concreto consiste en contar, para cada $d$ bueno, los centros $2y-z$ con $z-y=dp$ que sostienen la palabra completa y, para cada segundo color $q$, exigir su repetición en el centro trasladado por $u_{pq}$ de (9b). Habrá que acotar la parte correspondiente a $F_d>T$ por debajo de la masa de (1) con margen fijo para una proporción fija de $d$. La inyección de §3 controla fallos de destino y permite el mismo par de etiquetas. Por sí sola no limita cuántos pares nacen en un centro.

Una cota así contradiría $w=o(1)$ en toda sucesión crítica. Si para cada $\delta,\eta>0$ arbitrariamente pequeños hubiera tamaños arbitrariamente grandes con menos de $\eta n$ huecos en $1/e-\delta$, se podría tomar $\delta=\eta=1/j$ y $n$ creciente, y §1 daría justamente una sucesión crítica. Excluirla implicaría que para ciertos $\delta,\eta>0$ hay al menos $\eta n$ huecos eventualmente para todas las elecciones en ese corte. La monotonía daría $\limsup\varepsilon_n\le1/e-\delta$ aunque el supremo no se alcance. Falta la exclusión.

## 8. Fuentes, comprobaciones y relevo

La [ficha B-261](../../../docs/research/priority-state.json), la reserva y el relevo de producción concuerdan con la copia. Entre la base reservada y mi copia solo cambió el catálogo. La versión de autor era 84/13/148 en `945fff2d0197fd47a0710503805780637d3a57f7`. Las quince huellas de antecedentes del §10 del autor, incluidas las siete de la ficha, coinciden con los archivos locales. El cotejo con `main` en `309bc4e85b492e3c53d2b7d4e9631b44fc3cc8eb`, versiones 92/13/173, dio las mismas quince huellas y las dos de producción, con la misma ficha, reserva y relevo B-261. Sin remoto configurado.

Leí las instrucciones de la copia, [STATE](../../../docs/STATE.md), el [obstáculo](../../../docs/research/bottleneck-brief.md), la ficha, los relevos aplicables y las entradas pertinentes del [diario](../../journal.md). Leí las pruebas de las premisas usadas, incluidos los pasajes citados en §§1–7 y la [corrección sobre la masa de B-259](../lectura_farey/informe.md). Para el antecedente [B-220](../../packets/todas_bandas/alcance.md) comprobé la [nota corregida](../../packets/todas_bandas/nota.md). Aquí no se supone la escala $o(n/\log n)$ de huecos ni se confunde el reparto de los sitios con la exclusividad. La consulta de las restantes investigaciones fue selectiva. Este dictamen cubre el texto y programa completos de B-261. Las pruebas son escritas. No se ejecutó Lean ni se intervino en el estado.

**Reproducción.** Python 3.12.14, biblioteca estándar, desde la raíz de la copia. Para cada uno de los dos programas y los tres verificadores de antecedentes ejecuté las cuatro formas siguientes, con `P` igual a su ruta.

```sh
python3 -B "$P"
python3 -B "$P" --self-test
python3 -B -O "$P"
python3 -B -O "$P" --self-test
```

Usé `subprocess.run` con `timeout=8` y `RLIMIT_AS` de 2 000 000 000 bytes por proceso. Los cinco programas dieron código 0 y `CONTROL_OK` en modo normal y 10 y `VIOLATION:` en el ensayo negativo, sin salida de errores y con stdout idéntico byte a byte al repetir cada modo con optimización. Los tres antecedentes fueron `research/packets/ecos_traslados/verificar.py`, `research/packets/choque_entre_bandas/verificar.py` y `research/packets/todas_bandas/verificar.py`.

En `research/packets/proceso_colores/verificar.py` se reprodujeron los 191 bytes de éxito del recibo, SHA-256 `1c3b147e3bcb0db9b938995a777db809e7c20deb9d149ccc79da669519020440`. El ensayo negativo invirtió el signo de (19). Verifiqué en el código que los ensayos de cuadros usan una subfamilia y dos opciones por primo. Distinguen la alineación, pero no calculan el máximo sobre todas las familias propuestas con ese presupuesto.

```text
CONTROL_OK (360, 88, 4) ('11/100', '3/500') (25328, 1084, 6024, 54, 20) (381, 43, 660) 3576 (42, 90) (72, 1, 11100) ((6, 3, 2), 11, 80, 621) (3600, 8) (16, 256, 175, 1376, 64) (63958, 50972)
VIOLATION: signo CRT 11 13 1 1 1 [67] [78]
```

Mi [control independiente](control.py), `research/reviews/lectura_proceso/control.py`, tiene SHA-256 `76c996d38f06832bc4395cf1b475dad5e58138e81ce49e1ed6a7a0591e1f1ad2`. En la repetición cronometrada las cuatro ejecuciones tardaron menos de medio segundo cada una.

```text
CONTROL_OK (103, 124, 135) (5904, 2776) (775, 2, 0, 1, 44947) (216, 918, 648)
VIOLATION: orden de cuadros n=138, obtenido 135 certificado 124
```

* **Juego exacto.** Con $n=138$, corte $46/125$, todas las clases cero y una letra, doy peso uno a $(7,13)$ y cero a las demás parejas. Las listas $K_r=\{1,\ldots,\lceil138/(4r)\rceil\}$ de las etiquetas con compañero son admisibles porque $4<\log138<5$ y $r\le19$. Solo importan las 15 elecciones para $7,13$. Los 275 desplazamientos dan todas las columnas posibles. Se comprueba también la descomposición exacta del fallo como unión de borde y dos conjuntos de pérdidas por fila con el signo traspuesto. En unidades de $1/(138\cdot91)$ el peor error con un cuadro es 103. Con $a=0$ caben hasta dos cuadros y el valor es **124**. Los saltos $-14$ y $8$ alcanzan 124 en el peor caso para el proponente, y ninguna pareja de máscaras de respuestas con error $\ge125$ cubre las 15 elecciones. Si el proponente puede ver primero la respuesta alcanza 135. También lo alcanza con tres saltos prefijados $1,2,3$. El mutante mueve la propuesta después de las palabras y choca con el certificado de dos máscaras.
* **Máscaras.** Se calculan 5 904 varianzas por conteo en un período, con desplazamientos originales y con desplazamientos por índices, de ellas 2 776 con restos repetidos.
* **Dos centros.** En $n=6007$ se usan los 775 primos del corte $46/125$. Elijo la clase uno para $29$ y para $31$ y en las demás filas el menor resto que evita las 24 letras de paso $3p$ en los centros $1$ y $3597$. Cada fila restante tiene más de 24 residuos. Esos son exactamente los dos centros de palabra doble para esa pareja. Para todos los $|h|<n$ se cotejan los recortes y las inyecciones de pasos $-pq,4pq$ con un caso de segunda aparición y 44 947 pérdidas de borde sumadas. Mover las letras simples $88$ y $3684$ de la fila 29 a los dos primeros huecos conserva las cuotas y todas las intersecciones entre etiquetas distintas, pero desaparecen los dos centros. Este ensayo finito usa dos primos concretos fuera de la banda estrecha $A$. Ilustra el papel de la fase global en la inyección.
* **Grupo finito.** En la versión de dos coordenadas sobre $\mathbb F_3$ se recorren los $3^7$ sitios y las 18 etiquetas. Se reparan 216 encuentros, se obtienen 918 pares ordenados y 648 orígenes posibles de letras simples, cada uno de un solo color incluso dejando elegir cualquier múltiplo por etiqueta.

También ejecuté `git diff --check` y `git diff --no-index --check /dev/null RUTA` para cada archivo nuevo. Sin diagnósticos, con código 1 en la comparación de archivos nuevos frente a vacío. `python3 tools/check_public.py` informó de 2522 archivos, 482 módulos, 263 lemas y objetivos, 128 investigaciones y 5 reservas, con `Control local OK.`. Los ensayos finitos discriminan los errores descritos. El resultado asintótico se apoya en §§1–7. Queda como relevo el control de la multiplicidad de centros con las mismas dos palabras en ambos lugares.
