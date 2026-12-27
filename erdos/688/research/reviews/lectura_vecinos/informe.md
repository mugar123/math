# B-256 · Dictamen sobre los colores únicos vecinos

Codex, `lectura_vecinos`, 27 de diciembre de 2026 UTC. Lote 123. Revisé de principio a fin el [contraste del orquestador](../../packets/opus_particion/contraste.md), su [control](../../packets/opus_particion/verificar.py) y el [original de Claude Code](../../packets/opus_particion/informe.md). Los números entre paréntesis sin otra indicación son los del contraste.

**Favorable como prueba escrita para (1)–(6) y las correcciones de la nota.** En el régimen crítico con $w=o(1)$, la proporción de vecinos compatibles a distancia uno está eventualmente entre $0{,}022659$ y $0{,}172575$. La cota inferior usa B-211. La ley de listas se obtiene sin cota de segundo momento superior y con el valor absoluto dentro de la suma sobre parejas. Ambas conclusiones dejan abierta la igualdad con la ley producto en el desplazamiento uno. El original contiene errores. En particular, el argumento de su línea 92 pasa de una cota por arriba a dos conclusiones injustificadas sobre la distribución conjunta. El anexo A es una propuesta de esta lectura, separada del dictamen.

| Resultado examinado | Decisión |
|---|---|
| §1, masa del triángulo | Correcta para pares ordenados distintos, incluido el borde $pq=n$. |
| §2, (1) y (2) | Correctas. El ciclo se usa para la correlación. Se retira la vuelta **después** de volver a los colores exclusivos. |
| §3, (3)–(5) | Correctas para todo conjunto de enteros del intervalo indicado, elegido incluso al final. Hay dos representantes como máximo por residuo del ciclo. La lista es común a las parejas. |
| §4.1, (6) | Correcta para $0\le M<\infty$ con las dos caras de la caja. También es correcto el límite en sentido extendido. |
| §§4.2–4.3 | Válidas las rectificaciones sobre extremos, cruces, soporte y modelo reparado. S solo se usa como criterio suficiente. |
| §5 | Se reproduce la evidencia finita. Falta demostrar la presencia obligatoria de suficientes excepciones o de otra obstrucción de tamaño fijo. |

**Ensayo y parada.** Intenté romper la transferencia al pasar de incidencias a colores, primero con dos sitios vecinos múltiples, luego con listas que contienen dos representantes del mismo giro y con las parejas de producto exactamente $n$. Una prueba que solo controla la suma con signo no serviría. Contrasté por separado la optimización fraccionaria y la reparación de parejas del modelo. El encargo se cierra al decidir las implicaciones de la nota y lo que exigen del problema real.

## 1. Hipótesis y masa

Sea $I=\{1,\ldots,n\}$, $E=n^{-1}\sum_{x\in I}$ y $\mathcal P$ el conjunto de **todos** los primos $n^{c_n}<p\le n$. Una sola clase completa $a_p\bmod p$ elegida por primo da el indicador $X_p$ en $I$. Defino
$$
 D=\sum_p X_p,\quad V=\#\{D=0\},\quad W=\sum_I(D-1)_+,\quad
 w=W/n,\quad Y_p=X_p1_{D=1},\quad B_p=X_p-Y_p.
$$
Para una familia $A$ sumo los indicadores o pérdidas con subíndice $A$ y escribo $s_A=\sum_A1/p$, $\theta_p=E B_p$. La unicidad es respecto de $\mathcal P$ entera. Salvo en cálculos explícitos del ciclo se extiende por cero. Usaré $L=\{p\in\mathcal P:p\le\sqrt n\}$ y $R=\{q\in\mathcal P:\sqrt n<q\le n^{1-c_n}\}$.

Una clase en cualquier intervalo de $t$ enteros da $t/p$ con error a lo sumo uno. Por tanto
$$
 w-V/n=E D-1=s_{\mathcal P}-1+O(\pi(n)/n),\qquad
 \sum_p\theta_p=E D1_{D\ge2}\le 2w.
$$
Se tiene $\pi(t)\ll t/\log t$ y, para $b$ separado de cero y $b<d\le1$, la suma de recíprocos en $(n^b,n^d]$ vale $\log(d/b)+O(1/\log n)$ uniformemente. Basta la deducción elemental de [B-211 §1](../../packets/ecos_traslados/informe.md). La valoración del binomial central da $\sum_{l<j\le2l}\Lambda(j)\le 2l\log 2$ para la función de von Mangoldt. Sumar en bloques de potencias de dos da $\sum_{j\le x}\Lambda(j)=O(x)$ y la cota de $\pi$ separando en $\sqrt x$. En la expansión de $\log(\lfloor x\rfloor!)$ el reemplazo de los pisos por $x/j$ cuesta $O(x)$. Al dividir por $x$, retirar las potencias superiores mediante $\sum_{j\ge2}\log(j)/(j(j-1))<\infty$ y comparar el factorial con la integral del logaritmo queda $\sum_{p\le x}\log(p)/p=\log x+O(1)$. La suma parcial contra $1/\log x$ da la estimación en bandas.

En particular, si $1/3<c_n<1/2$ y $c_n\to1/e$, entonces $V=o(n)$ y $w=o(1)$ son equivalentes, sin tasa prescrita. Se obtiene $s_L\to s_0=1-\log 2$. Para
$\mathcal C=\{(p,q)\in\mathcal P^2:p\ne q,\ pq\le n\}$
se tiene $|\mathcal C|\ll n/\log n$ sumando $\pi(n/p)$, ya que cada primer factor está por debajo de $n^{1-c_n}$. La masa $\kappa_n=\sum_{\mathcal C}(pq)^{-1}$ es
$$
 s_L^2-\sum_{p\in L}p^{-2}
   +2\sum_{p\in L}\frac1p
             \left(\log(2-2\log_n p)+O(1/\log n)\right).
$$
La última suma interior en $q$ admite el extremo $n/p$. La suma parcial con la función de masa de $p$ tiene error $O(1/\log n)$ porque el logaritmo usado aquí tiene variación acotada. La diagonal retirada cuesta $O(n^{-c_n})$. En el límite resulta la integral del §1 de la nota, o bien, integrando en todo el triángulo,
$$
 \kappa=\int_{1/e}^{1-1/e}\frac{1+\log(1-u)}{u}\,du.
$$

**Cifras independientes.** Pongo $a=1-2/e$ y cambio $v=2u-1$. El integrando con su diferencial se convierte en $(s_0+\log(1-v))\,dv/(1+v)$ sobre $[-a,a]$. Solo contribuyen las potencias pares. Así
$$
 \kappa=2\sum_{j\ge0}\left(s_0+\sum_{i=1}^{2j}\frac{(-1)^{i+1}}i\right)
                    \frac{a^{2j+1}}{2j+1}.
$$
Las dos series que se multiplican convergen absolutamente en el intervalo. Desde $j=12$ el resto es menor que $4a^{25}/(25(1-a^2))$. En el [control independiente](control.py) uso los términos hasta $1/20!$ de $e$ con resto a lo sumo $22/(21\cdot21!)$. Para $-\log(1-r)$ sumo hasta $r^{70}/70$ y añado a la cota superior $r^{71}/(71(1-r))$. Recupero $0{,}17257450784<\kappa<0{,}17257450786$. La aproximación de Simpson del original entra en su tolerancia. El coeficiente asintótico de la línea 84 requiere el teorema de los números primos si se quiere el equivalente allí escrito, $2\log(e-1)=1{,}0826497\ldots$ en el corte crítico. Para (1)–(5) basta la cota de orden.

## 2. Un vecino fijo y la medida de B-211

Para $p\ne q$ y $|h|<n$, el intervalo admisible tiene longitud $n-|h|$. El paso $p$ es invertible módulo $q$, así que
$$
 \left|E X_p(x)X_q(x+h)-\frac{1-|h|/n}{pq}\right|\le 1/n. \tag{I}
$$
Sumar en $\mathcal C$ y usar $Y\le X$ da la cota superior de (1). El paso falso de la línea 92 del original es inferir de esa cota que se alcanza la ley producto y, a la vez, que se podrían perder todos los vecinos compatibles. El control de los grados de un solo sitio tampoco da sin más la masa de los productos en sitios diferentes. Por ejemplo, si solo el segundo sitio es múltiple, ese caso cuesta globalmente a lo sumo $2w$ por unicidad en el primero. El producto entre dos sitios múltiples requiere otro argumento.

En el ciclo pongo $m=|L|$, $U=1_{X_L>0}$ y $g=X_L-U$. Para $1\le h<n$, el recuento en $[1,n-h]$ y $[n-h+1,n]$ usa respectivamente $h$ y $h-n$. El error al sumar todas las parejas distintas de $L$ es a lo sumo $2m(m-1)/n$. Una misma etiqueta solo contribuye si divide el salto entero del tramo. Hay como máximo dos primos del corte por tramo, pues tres darían producto mayor que $n$. La diagonal cuesta a lo sumo $4(n^{-c_n}+1/n)$ y retirar la diagonal formal cuesta $\sum_{L}p^{-2}$. La otra comparación es
$$
 0\le E X_L X_L'-E gg'-E UU'\le 2w,\qquad
 0\le E UU'-E Y_LY_L'\le 2E(U-Y_L)\le 4w,
$$
con prima para el traslado cíclico. En efecto $E g\le w$ y $U-Y_L$ está soportado donde $D\ge2$. Se obtiene así (2)
$$
 E Y_LY_L'=s_L^2-E gg'+O(w+1/\log^2 n+n^{-c_n}).
$$
La diagonal de $Y_LY_L'$ tiene el mismo mayorante que la de $X_LX_L'$. En el conjunto de las parejas distintas de colores únicos cada $x$ aporta a lo sumo uno. Deshacer la vuelta pierde a lo sumo $|h|/n$ en media. Esta última estimación aplicada directamente a los productos de grados carecería de justificación.

**Cotejo de la entrada fuerte.** Revisé los §§1–4 pertinentes de [B-211](../../packets/ecos_traslados/informe.md) y su [dictamen](../ecos_traslados/informe.md). El $w$ de esa fuente es aquí $E g$, su $R(h)$ es $E gg'$ en el ciclo, y normaliza por $s_L^2$. Basta fijar $1/3<u_0<1/e$. Eventualmente $p>n^{u_0}$ y se permite el extremo $\sqrt n$. Valen $m^2/n=o(1)$, $s_L\to s_0\in[0{,}30685281,0{,}30685282]$ y $E g\to0$. El orden de $h=1$ es $n$ y el de $0<|h|=o(n)$ es al menos $n/|h|$. Por tanto se supera 3297 en ambos casos.

Para precisar qué importa de la prueba, la identidad $g^2+g=X_L(X_L-1)$ da $R(0)\to s_0^2$. Si $r_j$ son límites simultáneos de $R(jh)$ en una subsucesión, la matriz límite de covarianzas de las traslaciones de $U$ en una ventana es $s_0\,\mathrm{Id}-(r_{|i-j|})$. Con orden creciente, el promedio de los primeros $l$ traslados satisface
$$
 r_0+2\sum_{j=1}^{l-1}(1-j/l)r_j\le s_0
$$
por positividad de esa varianza. Primero se pasa al límite en $n$ para cada $l$ fijo, luego en $l$ con los $r_j\ge0$. Esto recupera (14) de B-211 en la ventana de 1649 sin necesitar su ampliación a otros mapas. Su desigualdad local (11) viene de maximizar la forma de tres retardos en el símplex. La perturbación $(1,1,0,-1,-1)$ excluye cinco positivos consecutivos y el promedio de vecinos en el ciclo de cinco tiene segundo autovalor $\lambda=(\sqrt5-1)/4$. De ahí
$r_1\le\lambda r_0+((1-\lambda)/5)(r_0+2r_1+2r_2+2r_3)$.
Con $r_1\ge0{,}75935s_0^2$ queda menos de $0{,}000024$ para los restantes retardos, contando ambas orientaciones. El paso adicional de integralidad de B-211 es indispensable para invocar **esa cifra** por este camino. En su (17) se aplica el polinomio con raíces consecutivas al entero que queda al quitar la parte fraccionaria. Al integrar en la fase, la densidad desplazada menos uno tiene norma dos $2$ en cada realización. Cauchy se aplica en la medida uniforme producto sin suponer independiente la fase escogida. Las sumas de (19), reproducidas por los dos controles de B-211, dan $E\int Z^2<0{,}00002544$ y por ello $V_{\rm ventana}>0{,}1536$ frente a $V_{\rm ventana}<0{,}1531$. Se excluye también la igualdad en el límite supuesto.

En consecuencia la contribución inferior sola tiene límite inferior al menos $(1-0{,}75935)s_0^2>0{,}022659$. Sumando las otras parejas para la cota inferior y usando (I) para la superior, en el intervalo ordinario y para cualquier $0<|h|=o(n)$ se tiene eventualmente
$$
 0{,}022659 < \sum_{(p,q)\in\mathcal C}E Y_p(x)Y_q(x+h)<0{,}172575.
$$
La medida de partida en (1) es $1/n$ por sitio. Si se condiciona a dos sitios de color único dentro del intervalo, el denominador relativo está entre $1-|h|/n-2(V/n+w)$ y $1-|h|/n$, pues $\#\{D\ge2\}\le W$. Tiende a uno en el régimen indicado y los márgenes estrictos en los límites conservan las dos cifras anteriores. En particular para $h=1$ la fracción de sitios iniciales con dos etiquetas únicas incompatibles es al menos $1-\kappa-o(1)>0{,}827$ eventualmente. Esto justifica el porcentaje de la línea 90 sin identificar la medida con el valor límite exacto.

Para el margen más elemental del contraste, la desigualdad triangular cuadrada da $r_0-r_2\le4(r_0-r_1)$, mientras que $r_1+r_2\le(s_0-s_0^2)/2$. Sale $r_0-r_1\ge(5s_0^2-s_0)/10>0{,}016$. La extracción se puede hacer a partir de cualquier subsucesión. Así, incluso sin la mejora numérica fuerte, el escenario de todos los vecinos incompatibles falla bajo las hipótesis.

## 3. Listas elegidas después de ver las clases

En esta sección $c_n$ puede recorrer cualquier compacto de $(1/3,1/2)$. Sea $\mathcal K\subseteq\{1-n,\ldots,n-1\}$ con $K\ge1$ elementos **distintos como enteros**. Escribo
$$
 \Delta(h)=\sum_{(p,q)\in\mathcal C}
 \left|E Y_p(x)Y_q(x+h)-\frac{1-|h|/n}{pq}\right|.
$$

**El orden de las operaciones.** Para cada pareja y cada $h$, (I) acota el valor absoluto correspondiente por
$1/n+E(X_p X_q'-Y_pY_q')$ en el intervalo. El último integrando es no negativo. Se puede añadir el tramo de vuelta **a esa diferencia**, y sumar. Por tanto el coste fijo es $|\mathcal C|/n$, con independencia de los signos o de una selección de parejas que dependa de $h$. A partir de aquí se usa el ciclo en el argumento del contraste. Dos enteros diferentes de la lista pueden representar el mismo giro, tres no.

**Rectángulos.** Para una unión disjunta $\mathcal B=\bigsqcup_i A_i\times B_i$ contenida en el triángulo de $L\times R$, sea $F_{\mathcal B}(h)=\sum_{(p,q)\in\mathcal B} E(X_pX_q'-Y_pY_q')$ en el ciclo. Aquí $B_i$ designa el segundo grupo de etiquetas. Sea $U_A(z)=K^{-1}\sum_{h\in\mathcal K}X_A(z-h)-s_A$. El paso que podría multiplicar el coste por el número de niveles se resuelve antes de separar niveles. Para todo $h$,
$$
 0\le\sum_{(p,q)\in\mathcal B}E (X_p-Y_p)(x)Y_q(x+h)
 \le\sum_{p\in L}\theta_p\le2w .
$$
En cada $p$ los segundos índices no se repiten y los colores $Y_q$ son exclusivos. Del mismo modo, al fijar $q$ se tiene $\sum_{i:q\in B_i}s_{A_i}\le s_L$. Así
$$
 \sum_i s_{A_i}|s_{B_i}-E Y_{B_i}|\le s_L(2w+|R|/n).
$$
El producto con $X_p$ en el primer lado y $Y_q$ en el segundo, promediado en $h$, suma $\sum_i(s_{A_i}E Y_{B_i}+E U_{A_i}Y_{B_i})$ por el cambio $z=x+h$. Al producto de las dos $X$ se le cobran dos redondeos por pareja. Queda la versión explícita de (4)
$$
 \frac1K\sum_h F_{\mathcal B}(h)
 \le 2w+2|\mathcal B|/n+s_L(2w+|R|/n)
                  +\sum_i |E U_{A_i}Y_{B_i}| .
$$
Aquí y en las medias siguientes $\sum_h$ recorre la lista, con las multiplicidades inducidas en el ciclo.

**Varianzas.** Para $A_i$ disjuntos en $L$ se obtiene la cota finita
$$
 \sum_i E U_{A_i}^2
 \le \frac2K(s_L+m/n)+2m^2/n
       +4(n^{-c_n}+1/n)+2s_Lm/n . \tag{II}
$$
Tras expandir, las parejas de primos diferentes usan el recuento en dos trozos, centrándose por $1/(pq)$. Al centrar se puede descartar $-\sum p^{-2}$. Los dos errores de medias lineales cuestan juntos $\le2s_Lm/n$. Para una pareja de giros iguales módulo $n$ la diagonal se acota por $s_L+m/n$. Hay a lo sumo $2K$ parejas ordenadas de este tipo. Para los otros giros se aplica el recuento de divisores del §2 a su diferencia reducida módulo $n$. Esto prueba (II) y (5). En un nivel con los $B_i$ también disjuntos, $\sum_i E Y_{B_i}^2\le1$. Cauchy da un coste por nivel $O(K^{-1/2}+1/\log n)$. Ningún grado superior aparece al cuadrado.

**Borde y orientaciones.** Para $p\in L,q\in R$, sean $u=(\log_n p-c_n)/(1/2-c_n)$ y $v=(1-\log_n q-c_n)/(1/2-c_n)$. Ambas coordenadas están en $[0,1]$ y $pq\le n$ si y solo si $u\le v$. Para $u<v$ la primera subdivisión que los separa coloca $p$ a la izquierda y $q$ a la derecha del mismo bloque. Por ello cada pareja entra en un único rectángulo o queda en el mismo bloque final. Se asigna una frontera interior a la derecha y el punto uno al último bloque. El caso $pq=n$ siempre va al resto. Los dos lados por separado son disjuntos en cada nivel. A profundidad $d$ la masa de una celda del lado alto es $O(2^{-d}+1/\log n)$ por la fórmula uniforme en bandas, pagando si hace falta un extremo de peso $O(n^{-c_n})$. Multiplicar por la masa baja de cada celda y sumar cuesta solo $O(2^{-d}+1/\log n)$. Esto domina su pérdida junto con el redondeo de (I) o sus dos copias cíclicas.

Para $R\times L$ se intercambian etiquetas y se usa $-\mathcal K$. Para $L\times L$ basta un solo bloque. Se mayoran las pérdidas por las del bloque con diagonal, y para el producto bruto la diagonal cuesta en promedio $O(1/K+n^{-c_n})$, porque el único entero que representa el giro idéntico es cero. El posible $- \sum p^{-2}$ de la parte distinta ayuda a la cota superior. Todo el argumento sigue siendo válido si se asigna un solo propietario incidente por sitio cubierto, ya que el nuevo indicador por primo está entre $Y_p$ y $X_p$.

Con $R_*=\min(\sqrt K,\log n)$ y $d=\lfloor\log_2 R_*\rfloor$ obtenemos
$$
 \frac1K\sum_h\Delta(h)
 \ll w+\frac{1+\log R_*}{R_*}.
$$
También cubre $K=1$ mediante el resto de profundidad cero. Si $w=o(1)$, fijados $0<\epsilon<1$ y $K_0=\lceil C\epsilon^{-2}\log^2(2/\epsilon)\rceil$, se elige $C$ suficientemente grande en función de las constantes uniformes. En efecto $(1+\log\sqrt{K_0})/\sqrt{K_0}\ll \epsilon(1+\log C)/\sqrt C$. Luego se toma $n$ grande en función de la sucesión y de $\epsilon$ para que $\log n\ge\sqrt{K_0}$ y el término con $w$ sea pequeño. Si hubiese $K_0$ excepciones se usarían **ellas mismas** como lista y la media sería menor que $\epsilon$, imposible. El cero sí da $\Delta(0)=\kappa_n$ por exclusividad.

## 4. Las correcciones del original y (6)

### 4.1. Primeros fallos y prueba lineal

* En la línea 17, $1+\lfloor(n-a_p)/p\rfloor$ sirve con $1\le a_p\le p$. Para la clase de cero el representante es $p$. En la línea 19, si los cortes varían, el balance con $\eta_n=-1-\log c_n$ da $\liminf\eta_n\ge\delta$ bajo la pérdida postulada. A tamaño finito hay error.
* Leo los decimales de la línea 23 como aproximaciones de límites. En la línea 32 la igualdad $|\mathcal P'|^2=\pi(\sqrt n)^2$ debe ser $\le$ porque faltan los primos hasta $n^c$. El orden del error es correcto. La primera conclusión de exactitud falsa tras esos ajustes está en la línea 34. En cualquier tamaño primo grande, cambiar de una clase corta a una larga de un primo de $L$ ya altera la media. El segundo factorial pierde la diagonal y tiene redondeos. Solo se recuperan los dos momentos de Poisson al orden indicado por el desarrollo del lema 2. La línea 37 prueba como máximo una intersección por triple. Para mostrar variación sirven los centros cero y uno. Con todos los residuos cero el grado inferior es a lo sumo dos, y su soporte múltiple tiene tamaño $(s_0^2/2+o(1))n$ al corte límite. Con todos los residuos uno cada triple tiene exactamente un encuentro. Esa alternativa no permite prescribir libremente el histograma.
* Con $\Gamma(\varphi)=\sum_p\min_{a\bmod p}\sum_{x\in I,\ x\equiv a\bmod p}\varphi(x)-\sum_I\varphi$, en las líneas 51–55 son válidas la minimización por primo, su aplicación en una cobertura bajo $\varphi\le1$ y la cota $\Gamma\le(s-1)\sum_I\varphi$ con $s=s_{\mathcal P}$. El último paso de la línea 53 usa el signo de $s-1$ y confunde $s-1$ con $\eta=\log(1/c)-1$. A $c=2/5$ se tiene $\eta<0$, y $\varphi=0$ ya lo viola. Para $\varphi=-M$ constante, $\Gamma=M(n-\sum_p\lceil n/p\rceil)$ crece sin cota en $M$ para cada $n$ suficientemente grande de ese corte. Para $|\varphi|\le1$ queda $\Gamma\le n|s-1|=o(n)$ en el régimen crítico. Para la prueba constante uno se tiene $\Gamma(1)=\sum_p\lfloor n/p\rfloor-n$. La diferencia de dos pruebas de norma uniforme uno puede alcanzar dos en valor absoluto y entonces hay que reescalarla. La barrera concierne al certificado que minimiza las clases separadamente. No decide el rendimiento de todas las pruebas adaptadas al perfil antes de proyectar.
* Las líneas 63–64 dan cardinales con error y dejan sin determinar las posiciones. Incluso la reflexión de todas las clases por $x\mapsto n+1-x$ conserva esos cardinales, $W'$ y el tamaño del soporte múltiple. Basta probar las clases cero con $n=143$, $c=3/8$, $L=\{7,11\}$, donde, en la franja baja, $7$ está cubierto y $137$ queda vacío.

Para (6), sea $\mathcal D$ la imagen por suma de cargas de los productos de símplex de probabilidades en las clases y sea $P_M=[-M,1]^n$. Es un juego finito al tomar las estrategias puras que son las elecciones enteras y los vértices de $P_M$. Cualquier distribución sobre elecciones enteras da exactamente las cargas de sus marginales, y las marginales se realizan tomando el producto. Las mezclas de vértices llenan la caja. La dualidad del programa lineal del juego da
$$
 \max_{\varphi\in P_M}\min_{d\in\mathcal D}\langle\varphi,d-1\rangle
 =\min_{d\in\mathcal D}\max_{\varphi\in P_M}\langle\varphi,d-1\rangle .
$$
El primer mínimo es $\Gamma$, el segundo máximo suma $(d_x-1)_++M(1-d_x)_+$. Esto incluye $M=0$. El valor crece en sentido amplio con $M$. Si permanece acotado, los déficits de los minimizadores son $O(1/M)$ y un límite por compacidad cubre. Su exceso es a lo sumo el límite de valores. La desigualdad inversa se obtiene evaluando cualquier carga factible que cubra. Sin carga factible el límite es infinito.

Una comprobación que discrimina los cuantificadores usa $n=7$, $c=3/8$ y primos $3,5,7$. En representantes de uno a $p$, pesos
$(2,1,1)/4$, $(2,2,0,0,0)/4$ y $(0,0,2,0,2,0,0)/4$
dan todas las cargas a lo sumo uno y déficit $3/2$. La prueba de valor $-M/2$ en los extremos y $-M$ dentro tiene $\Gamma=3M/2$. Para $M=1$ el máximo sobre vértices solos es $1$ y el mínimo para asignaciones enteras es $2$, por enumeración de los 128 vértices y 105 elecciones. En $n=6$ con $2,3,5$ se alcanza carga exactamente uno con los pesos del control, aunque toda elección entera incurre en coste al menos dos para $M=1$.

### 4.2. Extremos, soporte y alcance de S

Cada fila da a lo sumo dos incidencias extremas. Sumar contribuciones acotadas en una ventana de $k$ sitios por extremo cuesta $O((1+k)n/\log n)$. Una estadística formada a partir de todos los extremos puede reconstruir los residuos. El tamaño del soporte no limita por sí solo todos esos usos de la información. Para el coeficiente de redondeo de la línea 74, revisé [B-220 §2](../../packets/todas_bandas/nota.md) y su [lectura](../todas_bandas/informe.md). Para el equivalente basta el teorema clásico de los números primos. Fijado $K$, separamos $p>n/(K+1)$ en los bloques con $\lfloor n/p\rfloor=k$ para $1\le k\le K$. En unidades $n/\log n$ la contribución de $\{n/p\}$ en cada bloque tiende a
$\int_{1/(k+1)}^{1/k}(1/t-k)\,dt=\log(1+1/k)-1/(k+1)$
por sumas de Riemann. La cola tiene límite superior a lo sumo $1/(K+1)$. Al hacer crecer $K$ queda $1-\gamma$, también con corte móvil que tiende a $1/e$. La deducción de B-220 sobre clases enteramente asignadas mantiene su corte y su hipótesis más fuerte de $V=o(n/\log n)$.

Sea $\sigma=\log(1/(2c))$ para corte fijo. El segundo factorial de $X_L$ se acota puntualmente por el producto de $\max X_L$ y la pérdida inferior, pues $X_L(X_L-1)=X_L(X_L-1)_+$. Se obtiene $\max X_L\ge(\sigma^2+o(1))n/W$ y análogamente con $s_0$ en el régimen crítico. Para $c=9/25$ y $V=o(n)$ se tiene $W/n\to\eta>0$. El cuadrado es $0{,}107914922\ldots$ y $\sigma^2/\eta\in(4{,}9842,4{,}9843)$, suficiente para grado cinco. En una sucesión crítica se sigue divergencia, con tasa en $W/n$ y sin la sustitución por $\eta_n$ de las líneas 106–109. Si todos los grados múltiples son comparables a $d\ge2$,
$$
 |H|\asymp \sigma^2 n/d^2,\qquad W_L\asymp \sigma^2 n/d.
$$
Para la segunda comparación de la línea 111 faltaría $W=O(W_L)$. Solo se sabe aquí $W_L\le W$. Con un primo bajo y uno alto compatibles en un sitio de grado dos, las dos orientaciones dan dos pares y $D'(D-1)=1$. La línea 113 pierde ese factor. En general $a(a-1)+2ab\le2a(a+b-1)$ para $a+b>0$, donde $a,b$ son los grados bajo y alto. La conclusión débil $\max X_L\ge(\kappa+o(1))n/(2W)$ sí se conserva al corte crítico.

En la proposición D, la desigualdad $(\ast)$ usa a tamaño finito $s_L$ en el papel de $\sigma$, como en la línea 22. En efecto, para $Z_p=\sum_H X_p$ y $h=|H|$, la ortogonalidad de caracteres de cada primo y la gran criba clásica para frecuencias separadas por $1/n$ dan $\sum_{p\in L}p(Z_p-h/p)^2\le2nh$. Cauchy da $\sum_{p\in L} Z_p\le s_L h+\sqrt{2s_Lnh}$. El valor logarítmico de $\sigma$ es el límite. Con el coeficiente $2n$, la sustitución del perfil exactamente equilibrado da un segundo sumando $\sqrt{2(1-1/d)/\sigma}\ge1/\sqrt{\sigma}>1$. Esto solo diagnostica el uso de esa cota. El argumento de [B-227](../../packets/energia_espectral/alcance.md) con marca común exige centrado de los dos índices y [B-231](../../packets/marca_alta/alcance.md) exige una correlación en el recorte. Una matriz constante se anula al centrarla. De ello no se deduce que toda prueba acotada de vecinos falle.

La afirmación S limita por $\epsilon n$ el número de parejas no ordenadas en cualquier conjunto de hasta $\delta n$ sitios, para toda asignación de la franja baja y todo $n$ suficientemente grande. Lo pide para cada $\epsilon>0$ con algún $\delta>0$. Para la aplicación basta una tolerancia fija menor que $s_0^2/2$ en la banda $(n^{1/e},\sqrt n]$ y un $\delta>0$ común. Si $W_L\le\delta n$, entonces $H=\{X_L\ge2\}$ tiene a lo sumo $\delta n$ sitios y contiene las $(s_0^2/2+o(1))n$ parejas no ordenadas, contradicción. El exceso solo aumenta al añadir las clases restantes para un corte inferior. Al probar cada $c$ fijo entre $e^{-1-\delta}$ y $1/e$, el presupuesto $(-\log c+o(1))n$ imposibilitaría cubrir y daría $\limsup\varepsilon_n\le e^{-1-\delta}$. La negación para una tolerancia no proporciona una casi cobertura.

### 4.3. Qué cambia al reparar el cuerpo finito

En [campoTernas §§1–2](../../../concentracion/ronda8/campoTernas.md) se toman $q\ge5$ primo, $n=q^{19}$, $P=q^7$ y $m_f=(q-1)q^6$ etiquetas. Para $U,V,W_{\!f}\in\mathbb F_q^6$ con $U_6=0$, fijar $t\ne0$ determina $u=U+tV+t^2 W_{\!f}$. En $Y+tZ=u^t A W_{\!f}$, con $A$ alternante invertible, la alternancia borra el término cuadrático en la ecuación restante, afín en $t$. Sus dos coeficientes son uniformes independientes al variar $Y,Z$. Así los dos ceros dan un núcleo de tamaño $N=n/q^2$ y grado $q-1$. Solo uno de los dos coeficientes nulo da $2(q-1)N$ vacíos y el resto son simples. Dos parámetros distintos dejan cinco coordenadas libres de $W_{\!f}$, ya que $U_6=0$ fija la sexta. En efecto el coeficiente de $W_{\!f}$ al despejar $U$ es el producto de esos parámetros no nulos, y $Y,Z$ quedan fijos. Tres parámetros fijan la cuadrática por interpolación. Por etiqueta quedan libres cinco coordenadas de $V$, las seis de $W_{\!f}$ y $Z$. Imponer $Z=V^t A W_{\!f}$ deja $q^{11}$ de sus $q^{12}$ sitios en el núcleo.

Para reparar cada pareja de etiquetas con el mismo parámetro se le dan $q^5$ vacíos exclusivos. El total $B=(q-1)\binom{q^6}{2}q^5<n/(2q)$ cabe, y cada etiqueta puede devolver $(q^6-1)q^5$ de sus sitios simples. Quedan $2(q-1)N+B$ vacíos, $(q-1)^2N-2B$ simples, $B$ dobles y $N$ sitios del núcleo. No se crean ternas. Para la **totalidad** del soporte múltiple,
$$
 |H|=N+B,\qquad A=(q-1)N+2B,\qquad W=(q-2)N+B,\qquad
 \sum_H\binom D2=\binom{q-1}2N+B=\binom{m_f}2q^5.
$$
Por tanto $|H|\sim n/(2q)$, $A\sim2n/q$, $W\sim3n/(2q)$ y la última masa es $\sim n/2$. Con $\sigma=m_f/P$ el cociente $A/\sqrt{2\sigma n|H|}$ tiende a cero para ese soporte y a $1/\sqrt2$ para el núcleo solo, tomando su propia masa de incidencias. El núcleo sigue refutando el análogo abstracto de S en la versión reparada. Incluso si se retienen solo $\lfloor q s_0\rfloor$ parámetros completos como permite el §5 de esa fuente, el núcleo sostiene $\binom{\lfloor q s_0\rfloor}{2}N\sim s_0^2 n/2$ parejas. Conviene distinguir ese núcleo de $H$ en las líneas 115 y 166 del original. Esta comparación numérica no traslada el teorema de gran criba de los primos al modelo, ni decide que una prueba real deba usar una propiedad aritmética particular.

## 5. Procedencia, controles y relevo

Trabajé en la copia `7a2f210964276d56cd0b9c4de2785a2b66acb3d4`, versiones **87/13/158**. Sobre la base `1189d0449c5939ce92a6314930ef86492d28cad7` solo se añadió la reserva de revisor `fb2dffb08b7deb99cc3e2624badf634d31ba7cf470570f8540d34b7601a0d0ad`. Sin remoto configurado. Leí las instrucciones de entrada, el estado, el obstáculo, la ficha, las reservas y el relevo de B-256. Consulté los pasajes pertinentes del diario y de los intentos previos. La ficha y las seis evidencias del productor coinciden con los SHA-256 del catálogo. Al comparar con `main` en `c3a0c307211fca247066c139008e58c1db104987`, versiones **88/13/162**, seguían idénticos la ficha, la reserva, el relevo y sus fuentes.

El original se produjo sobre `1763456d7ac9d6ebb4321264523d1ebaf5b90473`, copia `ecac594b63c4bbe0283b3f9934cb1e50ac011c30`, versiones **82/13/143**. El primer registro indica agotamiento de salida. El [segundo](../../packets/opus_particion/registro.json) identifica la selección de Opus 5.6 y atribuye la salida a Opus 5. El contraste y su programa corresponden al orquestador. Cotejé los once ficheros del [manifiesto](../../packets/opus_particion/informe.sha256) en ambas referencias de producción y en la copia revisada, incluidas las ocho fuentes de la ficha. Leí esas fuentes completas. Los antecedentes indirectos se consultaron en los apartados citados. En particular [B-70 §2](../../packets/armonicosp/informe.md) también conserva la reparación con incidencias nuevas. [B-196](../../packets/choque_entre_bandas/alcance.md) distingue entre el grado y el indicador de la unión. La revisión se limita a estas pruebas escritas y a los controles citados. No ejecuté Lean porque no cambia ninguna fuente formal.

SHA-256 de los ficheros examinados directamente y de las dependencias adicionales principales, además del manifiesto.

~~~text
9d706ee9b9a9daec63fa2c9b0051e086292a40e5e9f3aa6f6d689f07259f794b  docs/research/priority-state.json
0426eef8a38dedc16e021b63c501505be8661f93102f612cc1bf0de919f52457  research/packets/opus_particion/contraste.md
663a2db8562d378f0fe3831502ddec09768df250934d457b2d873d7650a8d693  research/packets/opus_particion/verificar.py
6323bdefcf6cbfde665802301b7e573b268dad0bc4c502497a5ec80f50cff024  research/packets/opus_particion/gate0_receipt.json
ba4be14fa7a620a453e2cef543ee0d38940cc08fbacff2092e4e69e47e19b0ca  research/packets/opus_particion/informe.md
8156d810effd5f460fa83e467d83db2fc5eb4959092c750ba34a9611b8bc58f5  research/packets/opus_particion/informe.sha256
192b00f4bbafda7a2cccebe676e98887668b4a3515aec9afcb10981b7368a7e2  research/packets/opus_particion/limite_salida.json
c16e3b8a9d5938437e89cda0a0dd2b70243cc34869b0c7caf45cbf71160119b5  research/packets/opus_particion/registro.json
95428c349f998ff13d1f2e394fcaa23d93d84d6642956f36428a6ff0746ae80b  research/packets/ecos_traslados/informe.md
38effb7799abe331304993c240e9b1048abec3f0dcdb517227657c66ca94613d  research/reviews/ecos_traslados/informe.md
8927bf7341f391dcae6f14451120d45399ea3d65af2cc232f45228bc23436a30  research/packets/todas_bandas/nota.md
fe87a234c12e12cf86b2b95dd6bd184c2f1843e1dd49d00c33ceeed213de0189  research/packets/todas_bandas/informe.md
c3bf8d390d03b544313431f0bafdecb8bce59bf2fbec3a3a72797b91c9a01d69  research/reviews/todas_bandas/informe.md
6c3ca1ab437746442a062136b7c31311886c3a45f5877bada6d8e10a963cb45b  research/packets/giros_comunes/informe.md
bc392c302f1d2f610b5bdf6b5dbf656c937a31add676a399065402a121aa9958  research/packets/proceso_colores/informe.md
5150527b0713870482d6b841c6b902fc3c630d9df33ad577cca4dc7f8b23d4eb  research/packets/trasladofila/informe.md
b82fc7546037fae5a6fa50420dc7ac71cfb96f426604779864ffc89f43e00749  research/reviews/lectura_vecinos/control.py
~~~

Con Python 3.12.14 ejecuté desde la raíz de esta copia los controles siguientes. En las comparaciones de salida se usó `subprocess.run` con captura de ambos canales, límite de 8 segundos por proceso y `RLIMIT_AS` de $2^{31}$ bytes. Los programas no modifican las fuentes.

~~~sh
a=research/packets/opus_particion
r=research/reviews/lectura_vecinos
sha256sum -c "$a/informe.sha256"
for f in "$a/verificar.py" research/packets/ecos_traslados/verificar.py \
    research/reviews/ecos_traslados/control.py research/packets/armonicosp/verificar.py \
    research/packets/energia_espectral/verificar.py "$r/control.py"
do
    python3 -B "$f"
    python3 -B -O "$f"
    python3 -B "$f" --self-test
    python3 -B -O "$f" --self-test
done
python3 -B tools/verification/packet_gate.py check --packet-dir "$a" --require-receipt --strict-warnings
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings "$r/control.py"
python3 -B - <<'PY'
from scripts.test_reviews import run
run('lectura_vecinos/control.py', [], 0, 'CONTROL_OK')
run('lectura_vecinos/control.py', ['--self-test'], 10, 'VIOLATION:')
PY
git diff --check
git diff --no-index --check /dev/null "$r/control.py"
git diff --no-index --check /dev/null "$r/informe.md"
python3 tools/check_public.py
~~~

Los seis programas devolvieron 0 en las pruebas normales y 10 en las mutaciones, sin errores en el canal secundario e idéntica salida con y sin `-O`. Los positivos de los cuatro programas de paquetes reproducen sus recibos. Los del autor y del revisor de B-211 dieron 244 y 314 bytes respectivamente. Los dos filtros estáticos y ambas llamadas focalizadas a `run` pasaron.

| Salida | Bytes | SHA-256 |
|---|---:|---|
| Orquestador | 126 | `3b36b8659e17249fe67f7f62cc14e7d298da2002002e76663057457b6a7756ff` |
| Orquestador, sin vuelta | 45 | `bac5a7cfa68fd3722ecf38898e625b7941cf7d585fa5020459598e2956b3c0bf` |
| Esta lectura | 398 | `18ecf25f5ef2386dd3c89836e33322e9118fb881db14f3e9ea429bda6cd3a4c4` |
| Esta lectura, valor absoluto exterior | 68 | `1849c01cea0e8718799d1e405f6cc75ef43535d896cfbcfdc621c0251d8009fd` |

El [recibo](../../packets/opus_particion/gate0_receipt.json) y la ejecución del orquestador coinciden en los 39 rectángulos, 91 parejas residuales, 3834 comparaciones, 1204 vueltas con pérdida adicional, 180 varianzas, seis tamaños del campo y 1701 evaluaciones lineales. El mutante da `VIOLATION: ciclo sin vuelta 143 7 11 -11 1 2`. El programa separa por medianas en las coordenadas $p,n/q$. Prueba la distribución de parejas, sin certificar la estimación asintótica de celdas logarítmicas. La comprobación de $\Gamma$ minimiza con prueba fija, sin resolver el juego.

En mi prueba usé corte $3/8$, tamaños $143,169,221,377,529$, tres perfiles por tamaño y cortes diádicos exactos por comparación de potencias, con profundidades 0, 1, 2 y 4. Las 180 listas incluyen la identidad, representantes repetidos de giros y los once enteros escogidos tras ordenar errores de las filas en ambas orientaciones. Hay 252 usos de bloques no vacíos, 58 listas con pago común positivo y 36 parejas de borde en los restos contando las repeticiones de profundidad y perfil. Las 4302 comparaciones cíclicas ejercitan 3364 casos con término mixto positivo y 3702 con alguna pareja única en la vuelta. Para el anexo A se cotejaron 1248 saltos cortos y la energía agregada por residuos con el coeficiente redondeado hacia arriba a 14 en (A3). La cota general del redondeo puede tapar el término centrado en estas muestras pequeñas. Al usar los redondeos medidos se obtienen 27 restos positivos en la cota del error por fila y 1403 en la de la masa de llegada, contando los distintos niveles y perfiles.

**Falsación por signos.** De 32 280 comparaciones por fila y desplazamiento, en 16 745 hay cancelación si se mueve el valor absoluto fuera de la suma. El control enfrenta la suma de módulos a una prueba de signos elegidos por pareja, evaluada directamente en los sitios de color único. El mutante da `VIOLATION: módulo por pareja 143 7 -129 142723 386351 unidad 46189`. Para $n=143$, clases cero, $p=7$ y $h=-129$, los compañeros $11,13,17,19$ dan respectivamente $264537,-49742,-38038,-34034$ en unidades $1/46189$ para $n$ veces el error de fila normalizado por $p$. Solo hay un acierto, $140\mapsto11$. Así se distingue $142723$ de $386351$.

En el campo finito el control enumera las ecuaciones con dos coordenadas en vez de seis, $n=q^7$ y $P=q^3$. Para $q=5,7$ obtiene respectivamente 3125 y 16 807 sitios del núcleo, 6000 y 49 392 dobles añadidos, 12 500 y 336 140 ternas distintas. Se comprueba la disponibilidad de vacíos y simples y la restauración de todos los pares. La dimensión seis se justifica por la prueba escrita.

El control propio empleó 2,699 y 2,860 segundos en las dos ejecuciones positivas medidas. El máximo de memoria residente registrado por el proceso supervisor fue de 67 984 KiB. `git diff --check` terminó con código 0. Cada `git diff --no-index --check` devolvió 1 por la existencia del fichero nuevo respecto de `/dev/null`, sin diagnósticos. Ambos ficheros tienen salto final y cero líneas con blancos finales. `python3 tools/check_public.py` devolvió 0 y «2495 archivos, 482 módulos, 259 lemas y objetivos, 122 investigaciones y 4 reservas. Control local OK.».

**Efecto en el #688.** Para excluir una sucesión crítica bastaría forzar una cantidad no acotada de excepciones para alguna tolerancia fija a lo largo de cada tal sucesión. De no existir sucesión crítica, para algún $j$ fijo grande y todo $n$ suficientemente grande quedarían al menos $n/j$ huecos al corte $1/e-1/j$. De lo contrario se extraería una sucesión eligiendo tamaños crecientes para $j\to\infty$. La monotonía al añadir primos entonces daría un margen estricto para el supremo, aun sin alcanzarlo. La presencia de una sola excepción en cero no activa esta implicación.

**Primer ensayo siguiente.** En las filas bajas medir qué fracción de las pérdidas forzadas por coincidencias se puede llevar a residuos de llegada distintos de la clase propia. La pregunta concreta del anexo A es si se pueden forzar, en una masa recíproca separada de cero, listas de residuos distintos de longitud creciente con un déficit medio fijo. La repetición de cada color en los múltiplos de su propio primo solo proporciona una de esas opciones. Las dos preguntas originales siguen abiertas.

## Anexo A · Una lista distinta por primo bajo

**Aportación adicional del revisor, sin revisión independiente ni propuesta de promoción en este dictamen.** El parámetro que se puede controlar por fila es la repetición de **residuos**. Se mantiene una sola clase real por primo y se admite la elección de las listas tras conocerlas todas. Parto de la idea de separar residuos candidatos y representantes de [B-257 §3](../../packets/giros_comunes/informe.md) y del argumento de gran criba de [B-261 §2](../../packets/proceso_colores/informe.md). Doy aquí la prueba necesaria. En este anexo se cuentan colores únicos de la asignación original, con todos los compañeros compatibles a la vez. No se escogen palabras nuevas por primo.

Para $p\in L$ pongo $Q_p=\{q\in\mathcal P:q\ne p,\ pq\le n\}$ y, siempre en el intervalo,
$$
 d_p(h)=p\sum_{q\in Q_p}
  \left| E Y_p(x)Y_q(x+h)-\frac{1-|h|/n}{pq}\right|,\qquad
 M_{p,b}=\max_{\substack{|h|<n\\ a_p+h\equiv b\bmod p}} d_p(h).
$$
El indicador de la clase $b$ módulo $p$ sobre todo $I$ será $I_{p,b}$. La masa de incidencias perdidas en la llegada es
$$
 T_{p,b}=p E I_{p,b}(y)\sum_{q\in Q_p}(X_q-Y_q)(y).
$$
Para todo entero $j\ge0$, con $C$ uniforme para $c_n$ en un compacto de $(1/3,1/2)$,
$$
 \boxed{\quad
 \sum_{p\in L}\frac1p\sum_{b\bmod p}
 \left(T_{p,b}-C(w+2^{-j}+1/\log n)\right)_+^2
 \ll (1+j)^2 .
 \quad} \tag{A1}
$$
También se cumple sustituyendo $T_{p,b}$ por $M_{p,b}-p\theta_p$, con ajuste de $C$.

**Paso de los dos extremos a una sola clase de llegada.** Se usa la identidad de pérdidas
$X_pX_q'-Y_pY_q'=(X_p-Y_p)Y_q'+X_p(X_q'-Y_q')$.
En el primer producto la exclusividad cuesta $p\theta_p$ tras sumar sobre $q$. En el segundo pongo $y=x+h$ y amplío a todo $I$ por positividad. La condición de la primera clase queda exactamente $y\equiv b=a_p+h\bmod p$ sobre el dominio original. Para $|h|<p$ la ampliación añade a lo sumo un $y$ de esa clase, de coste a lo sumo $p|Q_p|/n$. Por (I) y las dos desigualdades triangulares, para cualquier representante corto $|h_0|<p$ de $b-a_p$,
$$
 T_{p,b}-2p|Q_p|/n\le d_p(h_0)\le M_{p,b}
                 \le T_{p,b}+p\theta_p+p|Q_p|/n. \tag{A2}
$$
En particular, $p|Q_p|/n=O(1/\log n)$ uniformemente, incluso si hay compañeros sobre la raíz. El paso conserva que $h$ es el mismo para todos los $q$ de una fila. Contando de nuevo contra $X_q$ en el intervalo ampliado se obtiene
$$
 T_{p,b}=s_{Q_p}-p E I_{p,b}Y_{Q_p}+O(p|Q_p|/n).
$$
Para $b=a_p$ el término con $Y_{Q_p}$ es cero por exclusividad, independientemente de las clases y de $w$.

Tomo los rectángulos del §3 hasta profundidad $j$. Para cada $p$ sea $J_p$ la unión de $L$ con los grupos altos de los rectángulos que le contienen por el primer lado. Contiene $p$, y $J_p\setminus\{p\}\subseteq Q_p$. Lo que falta pesa $O(2^{-j}+1/\log n)$ **en cada fila**. La clase propia introduce a lo sumo $pE I_{p,b}Y_p\le2\,1_{b=a_p}$. Además $|s_{J_p}-E Y_{J_p}|\le 2w+|\mathcal P|/n$. Por la expresión recién obtenida de $T_{p,b}$, el término positivo dentro de (A1) se acota, con $C$ suficientemente grande, por
$$
 2\,1_{b=a_p}+|p E I_{p,b}Y_{J_p}-E Y_{J_p}|.
$$

**Energía sobre los residuos.** Para cualquier señal $f$ en $I$,
$$
 \sum_{p\in L}\frac1p\sum_{b\bmod p}
   |p E I_{p,b}f-E f|^2
 =\sum_{p\in L}\sum_{a=1}^{p-1}
       \left| E_x f(x)e^{2\pi i a x/p}\right|^2
 \le (1+4\pi)E|f|^2 . \tag{A3}
$$
La igualdad usa ortogonalidad en cada primo. Las frecuencias distintas distan al menos $1/n$ en el círculo. Para $F(t)=E_x f(x)e^{2\pi i tx}$ y cada arco de longitud $1/n$ centrado en una de ellas, $|F|^2$ en el centro se acota por la media en el arco más la integral de $2|F F'|$ en él. Sumar en arcos de interiores disjuntos y usar Parseval da $n\|F\|_2^2+2\|F\|_2\|F'\|_2\le(1+4\pi)E|f|^2$, pues $\|F'\|_2\le2\pi n\|F\|_2$.

Para $Y_L$ se aplica (A3) una vez. En cada nivel y en cada bloque $A\times B$ se aplica con $f=Y_B$ restringiendo a $p\in A$. Los $A$ son disjuntos y $\sum_B E Y_B^2\le1$ en el nivel. El vector de errores de $Y_{J_p}$ es la suma del de $Y_L$ y de los vectores de esos $j$ niveles, con norma a lo sumo $(1+j)\sqrt{1+4\pi}$. El vector de la clase propia tiene norma $\le2\sqrt{s_L}$. Esto demuestra (A1).

**Dos consecuencias.**

1. Fijada $0<\epsilon<1$ y supuesto $w=o(1)$, se retiran los $p$ con $p\theta_p>\epsilon/4$, de masa recíproca $\le8w/\epsilon$. Eligiendo $2^{-j}\le\epsilon/(8C)$ con $j=O(\log(2/\epsilon))$ y luego $n$ grande, se tiene
$$
 \sum_{\substack{p\in L\\ p\theta_p\le\epsilon/4}}\frac1p
       \#\{b\bmod p:M_{p,b}\ge\epsilon\}
 \ll \epsilon^{-2}\log^2(2/\epsilon).
$$
Para $T_{p,b}$ en vez de $M_{p,b}$ se obtiene la misma estimación **sin retirar ninguna fila** por (A1). La excepción de filas en la estimación de $M_{p,b}$ es despreciable para $\epsilon$ fijo. La cota es una media ponderada del número de residuos. No garantiza una misma cota para cada fila individual.

2. Para cada $p$ se permite una distribución arbitraria $\lambda_{p,h}$ en los enteros $|h|<n$. Sea $\nu_{p,b}$ su imagen por $h\mapsto a_p+h\bmod p$. Cauchy en (A1), (A2) y $\sum_{p\in L}\theta_p\le2w$ dan
$$
 \sum_{p\in L}\frac1p\sum_h\lambda_{p,h}d_p(h)
 \ll w+2^{-j}+\frac1{\log n}
   +(1+j)\left(\sum_{p\in L}\frac1p\sum_b\nu_{p,b}^2\right)^{1/2}. \tag{A4}
$$
En particular, una lista uniforme distinta por fila de $K$ enteros incongruentes dos a dos módulo su primo cuesta a lo sumo el lado derecho de (3), al elegir $j=\lfloor\log_2 R_*\rfloor$. La toma de pesos puede dejar fuera filas por simple positividad. Para una lista uniforme **común** de $K$ enteros distintos, la suma bajo la raíz es a lo sumo $s_L/K+2n^{-c_n}$ eventualmente. Cada diferencia no nula tiene módulo menor que $2n$ y admite a lo sumo dos divisores primos del corte por el margen fijo sobre $1/3$. Aplicar (A4) también a la lista opuesta recupera (3) por una segunda vía, sin ciclo, ya que cada pareja compatible tiene algún extremo bajo. Con pesos que dependen de la fila se respeta la orientación que toma ese primo como primer extremo.

**Dos intentos de retirar hipótesis.** En $h=kp$ con $|h|<n$ vale $Y_p(x)Y_q(x+h)=0$ para todo $q\ne p$, ya que en el dominio común $X_p(x+h)=1$ si $Y_p(x)=1$. Así $d_p(h)=(1-|h|/n)s_{Q_p}$. Tomando $1\le k\le\lfloor n^{1/4}\rfloor$ por fila resultan listas crecientes de enteros distintos con $d_p(h)\ge s_0-o(1)$ en el régimen crítico. Todas sus entradas conducen a una misma clase de llegada.

Incluso con residuos distintos, el descarte de filas en la primera consecuencia importa. Partamos condicionalmente de cualquier sucesión crítica con $w\to0$. Elijamos $\lfloor n^{1/6}\rfloor$ primos de $L$, disponibles por el teorema de los números primos. Sus sitios reunidos suman a lo sumo $n^{1/6}(n^{1-c_n}+1)=o(n/\log n)$. Como en el principio de reserva de [B-97](../../packets/trasladofila/informe.md), se puede intervenir en los sitios señalados. Aquí basta dar a cada sitio un primo distinto de $(n/2,n]$ y cambiar su clase para que pase por él. Se conservan todas las clases bajas. Cada cambio cuesta a lo sumo cuatro en la suma de los cambios absolutos de grados, luego preserva $V=o(n)$ y $W=o(n)$. Ahora $Y_p$ es idénticamente cero en cada fila escogida. Para cada residuo hay un representante $0\le h<p$ y $d_p(h)\ge s_0-o(1)$. Por consiguiente, sin retirar filas, la suma ponderada del número de residuos excepcionales sería al menos $\lfloor n^{1/6}\rfloor$ para $\epsilon<s_0$ fijo. El control en $n=4096$ interviene las filas de 59 y 61, cubre sus 136 sitios con la reserva y mide un cambio absoluto total de 498. Esta implicación condicional no presupone la existencia de una casi cobertura y no produce una.
