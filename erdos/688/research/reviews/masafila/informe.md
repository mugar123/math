# B-150 · Revisión independiente de la masa por fila

**Dictamen favorable para la desigualdad finita.** Las hipótesis y constantes del [informe de B-150](../../packets/masafila/informe.md) coinciden con los tipos de [RowMass.lean](../../../RowMass.lean). La optimalidad para umbrales pares se refiere al paso puntual de grado bajo. La pérdida lineal requiere un margen uniforme. Sigue pendiente obtener ese margen para todas las asignaciones pertinentes. La cota general de $\limsup\varepsilon_n$ permanece en $1/e$.

Codex, `dictamen_masa`, 26 de diciembre de 2026. Revisión independiente del trabajo de Codex `formal_filas`, con antecedente de Codex-Orca `medidafilas` y revisión de `auditor_filas`. Leí primero el módulo completo y reconstruí sus dependencias matemáticas. Después contrasté los informes y el alcance revisado. La pregunta era si se pierde una multiplicidad, un redondeo o una condición de uniformidad al pasar de las pruebas por fila a $W$. Busqué fallos en los grados $0,1,T$, en un cruce de seis clases y en los extremos de una clase del producto. El criterio de cierre fue reconstruir la deducción hasta el corte de Erdős, identificando sus premisas pendientes.

## 1. Qué se cuenta

En `Erdos688.RowMass`, $n\in\mathbb N$ puede ser cero, $A,B$ son conjuntos finitos, $a:\mathbb N\to\mathbb N$ elige un representante arbitrario por módulo y $\psi:\mathbb N\to\mathbb N\to\mathbb R$. Para las cotas aritméticas se exigen primos y disjunción. No se presupone cobertura ni $p\le n$. [Window.interval](../../../WindowBound.lean) es $I=\{1,\ldots,n\}$. En `row` se filtra por $x\bmod p=a(p)\bmod p$ y se obtiene $X_p$. Pongo $L_p=|X_p|$, $L=\sum_{p\in A} L_p$ y $s_A=\sum_{p\in A}1/p$, análogamente $s_B$.

Para cada $x$, sean $j=D_A(x)$ y $k=D_B(x)$ los cardinales de [Energy.degree](../../../Energy.lean). Por [Sync.degree_add](../../../OverlapMoment.lean) y disjunción, $D=D_{A\cup B}=j+k$. La resta en [Redundancy.lost](../../../BandLoss.lean) ocurre en los naturales antes de convertir a reales. Así $W=\sum_I(D-1)_+$ vale cero en grados cero y uno. Si $S=\{x:jk>0\}$, se tiene $W=W_A+W_B+|S|$, con el mismo convenio para cada familia.

Las definiciones de las líneas 64–81 y el intercambio `cost_swap` dan
$$
C=\sum_{p\in A,x\in X_p}\psi_p(x),\quad
U=\sum_{p\in A,x\in X_p}k(x)\psi_p(x),\quad
R=\sum_{\substack{p\in A,x\in X_p\\D(x)>T}} k(x)(1-\psi_p(x)).
$$
Son `cost`, `tested` y `residual`. El segundo argumento de $\psi$ es el punto $x$. El peso puede cambiar entre dos filas que contienen ese punto. Dentro de cada fila es el mismo para todos los $q\in B$. Cada terna $(p,q,x)$ con $x\in X_p\cap X_q$ cuenta una vez en $J=\sum_I jk$. Si $J>0$, elegir ternas uniformemente da probabilidad $jk/J$ al punto $x$. Elegir uniformemente un par y luego uno de sus puntos, cuando las clases son no vacías, o elegir entre los puntos distintos de $S$ da en general otras medidas. En este último caso habría que reponderar cada terna por $1/(jk)$.

Si $C_p$ es el coste en la fila $p$, la discrepancia `discrepancy` es
$$
E_{13}=\sum_{p,q}|e_{pq}|,\qquad
e_{pq}=\sum_{X_p\cap X_q}\psi_p-C_p/q.
$$
Al abrir $k$ se obtiene $\Delta=\sum e_{pq}=U-s_B C$. Por tanto $\Delta\le E_{13}$ y `tested_bound` tiene la dirección correcta. Los módulos se toman antes de sumar. En el control con $n=60$, $A=\{2\}$, $B=\{3,5\}$ y clases cero, se eligen 15 posiciones con 6 y 2 aciertos respectivos. Entonces $e_{2,3}=1$, $e_{2,5}=-1$ y $E_{13}=2$ aunque $\Delta=0$.

## 2. Truncación y constante óptima

Para $T\ge2$ real, $K(T)=T^2/(4(T-1))$ satisface $0<K(T)\le T/2$, con igualdad superior solo en $2$. En grado $2\le d=j+k\le T$ reconstruí `low_degree` mediante
$$
T^2(d-1)-4jk(T-1)
=(T-d)\big((T-2)(d-1)+d-2\big)+(T-1)(j-k)^2\ge0.
$$
Si $jk=0$ basta la resta truncada. En grado bajo la contribución a $U$ es no negativa si $\psi_p\ge0$ donde se evalúa. En grado alto $U$ y $R$ aportan juntos exactamente $jk$ incluso si $\psi_p>1$. Así `point` y `truncation` prueban $J\le K(T)W+U+R$ sin primalidad. La cota $\psi_p\le1$ permite interpretar $R$ como masa no negativa. Con pesos negativos el paso bajo falla ya en $j=k=1$, $T=2$, $\psi_p=-1$.

**Alcance de `balanced_even`.** Para $d=T=2j$ y $j=k\ge1$ se alcanza la igualdad puntual. El óptimo entero para cualquier $T\ge2$ es $\lfloor m^2/4\rfloor/(m-1)$, $m=\lfloor T\rfloor$. En efecto, a grado fijo se maximiza equilibrando los dos enteros. Los valores para $2r,2r+1,2r+2$ son $r^2/(2r-1),(r+1)/2,(r+1)^2/(2r+1)$, en orden no decreciente para $r\ge1$. En $T=3$ el óptimo vale $1$ frente a $K(3)=9/8$. La igualdad puntual no establece optimalidad aritmética para cada umbral con los otros errores presentes. Sí es necesario el factor $1/2$ en una cota proporcional a $T$ uniforme incluso con el error por par. Con $n=6m$, $A=\{2\}$, $B=\{3\}$, clases y prueba cero, $T=2$, resulta $J=W=m$, $R=E_{13}=0$. Una constante $\alpha$ en $\alpha TW$ exigiría $m\le2\alpha m+1$ para todo $m$.

**Regresión con primos admisibles.** En $n=17$, $A=\{3,5,7\}$, $B=\{11,13,17\}$ todos los primos cumplen $17^9<p^{25}$ y $p\le17$. Elijo todas las clases por $9$. Como el menor producto es $15$, solo $9$ pertenece a dos o más clases. Entonces $|S|=1$, $J=9$, $W=5$. Con $\psi_p=1/8$ y $T=2$ resultan $C=11/8$, $U=9/8$, $R=63/8$. Cambiar solo $k$ por $1_{k>0}$ en $R$ daría $5+9/8+21/8=35/4<9$, contra `truncation`. El residual correcto aún es $63/8$ en $T=11/2$ y baja a cero en $T=6$.

## 3. Los dos redondeos y el sentido de la implicación

En [OverlapKernel](../../../OverlapKernel.lean), `Sync.together` resta el grado de $A\cap B$ y la predicción resta `diag`. Ambas correcciones se anulan aquí. Para $p\ne q$ primos, [PairCount](../../../PairCount.lean) identifica $X_p\cap X_q$ con una clase módulo $pq$ por coprimalidad. [PrimeBridge](../../../PrimeBridge.lean) cuenta una aparición por bloque completo y a lo sumo una más en el resto. Así `off_row` y `together_round` dan $J=ns_As_B+\Delta_0$ con $|\Delta_0|\le h=|A||B|$. Se usa $\Delta_0\ge-h$ en `crossings`. En $n=pq-1$ y clases cero, $J=W=0$ y $ns_As_B=1-1/(pq)$ para un par. Con prueba cero la unidad por par es necesaria como constante uniforme. En $n=pq+1$ y clases por $1$ hay dos cruces y se invierte el signo. La disjunción importa. En $A=B=\{2\}$, $n=8$, $T=2$ y prueba cero, el exceso de la unión es cero y la desigualdad pretendida exigiría $2\le1$.

Sustituyendo las dos estimaciones se obtiene exactamente `sharp_bound`
$$
ns_As_B\le K(T)W+s_B C+R+E_{13}+h.
$$
`row_mass` usa $0\le\psi_p\le1$, sustituye $E_{13}$ por cualquier cota superior $E$ y $K(T)$ por $T/2$. En `linear_loss` basta $\epsilon\le1$ para poder multiplicar $L\le ns_A+|A|$ de `length_bound` por $s_B(1-\epsilon)\ge0$. Si $C\le(1-\epsilon)L$ y
$$
R+E_{13}+h+s_B(1-\epsilon)|A|\le\delta n,
$$
entonces $K(T)W\ge n(\epsilon s_A s_B-\delta)$. El tipo no exige $\delta<\epsilon s_As_B$. Aun con desigualdad estricta en cada tamaño, para asegurar pérdida lineal se necesita que el cociente por $K(T)$ quede uniformemente separado de cero. El parámetro $\epsilon$ mide el ahorro en filas. Reservo $\varepsilon_n$ para el exponente de Erdős.

**Comprobación independiente del redondeo.** El último sumando del presupuesto de Lean es válido y se puede ahorrar en el argumento escrito. Para $0\le\epsilon\le1$, contar en la fila $p$ da $|J-s_B L|\le |A|(|B|-s_B)$, pues la clase en $t$ módulo $q$ se desvía de $L_p/q$ a lo sumo $1-1/q$. También $ns_A-L\le |A|-s_A$. Se sigue
$$
\epsilon ns_As_B
\le K(T)W+R+E_{13}+h-(1-\epsilon)|A|s_B-\epsilon s_As_B.
$$
En efecto $\epsilon s_B L\le s_B(L-C)\le J-s_B C+|A|(|B|-s_B)$ y se añade $\epsilon s_B(ns_A-L)$. Esta variante y el óptimo entero anterior no figuran como teoremas del módulo.

## 4. Qué falta para usar el resultado

En [B-146, §§5 y 6](../../packets/medidafilas/informe.md), para volver de clases de productos a $jk$ se usa una misma clase de cada primo en todos sus pares. Para la fila de $p$ se toma $a_p\in[1,p]$ congruente con $a(p)$, incluido $a_p=p$ en la clase cero. La biyección $x_p(t)=a_p+p(t-1)$, $1\le t\le L_p$, convierte el acierto de $q$ en
$t\equiv1+(a(q)-a_p)p^{-1}\pmod q$. Se evalúa $\psi_p(x_p(t))=\Psi_p(t)$. La estimación (13) es una entrada adicional a la desigualdad finita.

Bajo el [alcance revisado](../../packets/medidafilas/alcance.md) y sus entradas externas, sean las franjas disjuntas de exponentes fijos $(u_A,v_A],(u_B,v_B]$, $u_A,u_B>0$, $v_A+v_B<1$. Para $0<\delta'<\min(1/2,u_B,1-v_B/(1-v_A))$, las cotas $n^{1-v_A}/2\le L_p\le n$ implican eventualmente $L_p^{\delta'}<q\le L_p^{1-\delta'}$. Se admiten nilsecuencias polinómicas de grado, paso y dimensión acotados, de módulo a lo sumo uno y con complejidad y norma Lipschitz dentro de (1) a escala $L_p$. Se puede escoger una por fila tras ver toda la asignación. (3) ya suma en $q$. Para ver el margen, tómense $M_p=L_p^\xi$, $\lambda_p=L_p^{-\xi}$ con $2\xi(D_0+2)^{C_r}<\delta'/100$, siendo $D_0,r$ las cotas fijas de dimensión y grado de (1). Así se admite complejidad y norma Lipschitz $\le n^\eta$ para $0<\eta<\xi(1-v_A)$ y resulta
$$
E_{13}\ll\sum_p L_p^{1-\xi}\ll n^{1-\xi(1-v_A)}
$$
porque $L=O(n)$. También $h\le n^{v_A+v_B}$. Con $\Psi_p\in[0,1]$ se recupera (14) con ahorro de potencia al conservar las sumas $s_A,s_B$ exactas, sin factor $T$ en el error. La frontera $v_A+v_B=1$ no tiene este margen, aunque el redondeo pueda seguir siendo $o(n)$. Para deducir $C/L\to1$ de $TW=o(n)$ y $R=o(n)$ sin más tasas se exigen masas $s_A,s_B$ separadas de cero, como en franjas completas de anchura fija. En subfamilias de un solo primo por franja con $T=2$ y prueba cero se tiene $W=J=o(n)$ y $R=0$ con $C/L=0$.

Para el indicador de $k>0$, `indicator_cost` suma $j1_{k>0}\le (j+k-1)_+$, `indicator_residual` da $R=0$ y $U=J$. Esto justifica `indicator_discrepancy`, $E_{13}\ge ns_As_B-h-s_B W$. También $E_{13}\le J+s_B C$ por la desigualdad triangular. Así, con masas acotadas y separadas de cero, $h=o(n)$ y $W=o(n)$, el indicador tendría discrepancia de orden $n$. Con $T$ fijo la prueba cero tendría error ordinario agregado $\le W$ frente al indicador, pero dejaría $R\ge ns_As_B-h-K(T)W$ de orden $n$.

**Prueba de la limitación.** Denoto por $J_{>T}$ la parte alta de $J$ y por $U_{\le T}$ la parte baja de $U$. De las definiciones se deduce para cualquier prueba no negativa
$$
s_B C+E_{13}+R-J_{>T}=U_{\le T}+E_{13}-\Delta\ge0.
$$
El mínimo exacto del lado izquierdo es cero, alcanzado por la prueba cero. Con $h=o(n)$, conseguir uniformemente $s_B C+E_{13}+R\le ns_As_B-\gamma n$ para alguna $\gamma>0$ equivale, reduciendo la constante, a forzar $J_{\le T}\gg n$. Un sentido usa la identidad y el otro la prueba cero. Esto concierne al presupuesto conjunto. Las pruebas estructuradas pueden servir para **demostrar** una cota sobre $R$ que se desconoce para la prueba cero. La sola uniformidad de (13) no la da.

## 5. Corte del problema y siguiente ensayo

Sea $P_c(n)=\{p\text{ primo}:n^c<p\le n\}$ con $0<c<1$ fijo y $A\cup B\subseteq P_c(n)$. El exceso $W_P$ de todas las clases domina a $W$ punto por punto. En cobertura
$$
n+W_P=\sum_{x\in I}D_P(x)\le \sum_{p\in P_c(n)}\lceil n/p\rceil
=(\log(1/c)+o(1))n
$$
por [BandLimit](../../../BandLimit.lean). Con huecos se debe sumar su número al total de incidencias para recuperar $n+W_P$. Para excluir cobertura basta obtener $W/n>\log(1/c)-1$ con margen fijo, para todo $n$ suficientemente grande y toda asignación candidata a cubrir. Las pruebas pueden depender de $n,a$. Los márgenes deben ser uniformes. Entonces [Erdos688.sup_le_of_no_cover](../../../RealBridge.lean) da $\varepsilon_n\le c$ sin suponer que el supremo se alcanza. Una pérdida lineal arbitrariamente pequeña no basta en el corte $9/25$.

Para mejorar estrictamente $1/e$ sin fijar el nuevo corte bastaría excluir toda sucesión de coberturas con $c_i\to 1/e$, $n_i\to\infty$ y $W_{P_{c_i}}=o(n_i)$. En efecto, si el [límite superior](../../../Baseline.lean) fuese $1/e$, se podrían tomar $c_i<\varepsilon_{n_i}$ positivos cada vez más cercanos al supremo y usar la equivalencia de [RealBridge](../../../RealBridge.lean). Para cada $0<b<1/e$ fijo se tiene al final $P_{c_i}\subseteq P_b$. La capacidad de $P_b$ daría $\limsup W_{P_{c_i}}/n_i\le\log(1/b)-1$. Al subir $b$ hasta $1/e$ se deduce el exceso sublineal.

**Ejemplo condicional que distingue las constantes.** Para $c=9/25$, tómense las franjas completas $(36/100,42/100]$ y $(42/100,57/100]$, $T=4$. Si para cada candidata se consiguiesen pruebas en $[0,1]$ con $C\le L/3$, $R\le n/500$ y $E_{13}=o(n)$ uniformemente, entonces $K(4)=4/3$ daría
$$
\frac Wn\ge \tfrac12\log(7/6)\log(19/14)-\frac3{2000}-o(1)
>\frac{217}{10000}>\log(25/9)-1
$$
eventualmente. En efecto $\log y>2(y-1)/(y+1)$ para $y>1$ da la cota inferior $10/429-3/2000$. Para encerrar $\log(25/9)$ se suman los términos $2z^i/i$ para $i=1,3,5,7$ con $z=8/17$ y se acota la cola por $2z^9/(9(1-z^2))$. Con $T/2=2$, incluso suponiendo $R=0$, el mismo cálculo solo garantizaría como coeficiente límite $\tfrac13\log(7/6)\log(19/14)<5/252<1/50<\log(25/9)-1$. **Las hipótesis del ejemplo siguen abiertas.** El siguiente ensayo es forzar directamente $J_{\le4}\ge 29n/1000$ en esas dos franjas para toda candidata, pues $3\cdot29/4000>217/10000$. Una demostración de ese umbral bastaría sin aproximar el indicador.

## 6. Fuentes y controles

Rama `r19/dictamen_masa`, base científica `7ff65d774f28912c4c6e4b8ff2681586bcd21b82`, versiones de estado, prioridad y catálogo `2/1/3`. Al inicio `HEAD` y `main` en `002aa3b4609c12f49996a02767f1ccf90d15a429`, con solo las reservas añadidas respecto de la base, copia limpia y sin remotos. Clave de B-150 `309483be360909696a2f0bd6b48b890b0804891410d5ffeb38e14c7d7bd874e4`.

SHA-256 cotejados con las dos fuentes y las dos evidencias del catálogo, más los antecedentes de la revisión.

* `RowMass.lean` — `c81dc1a77b996c655462831db4fc883a9024deb9c228feea1679582cd8d792ee`
* `research/packets/masafila/informe.md` — `cc4d876560bb3e234d03a1f239bcbf096d8a9da3354f2cdefa0b90e1529309ad`
* `research/packets/medidafilas/informe.md` — `fcfab324405d07e02341497b8d682f1bb9238c54628ce85591901af4183caa8d`
* `Overlap.lean` — `ce96172bde5ceea5dd3075fd1f66f217644a1e884145373cb3140e56f5ad2adb`
* `research/packets/medidafilas/alcance.md` — `7bb24587977b768c951f149479fa98bce39dbd67427ed6dae0ef1d9924f73d93`
* [Revisión de B-146](../fibraslibres/informe.md) — `06cc81f1d4bd5e0526d7d79f5ec5c614f719dfcd5eb5921b72e0ab6ba9cf4fe4`

La lectura de los módulos auxiliares se limitó a las definiciones y demostraciones pertinentes. La siguiente orden fija las versiones de esos archivos, con resultado `edd60c4d8e294efc78dc78a7c63741ac79ae7c979a22ab2efe5faf056f34c78d`.

```sh
sha256sum BandLimit.lean BandLoss.lean Bands.lean Baseline.lean Blueprint.lean Capacity.lean Energy.lean EnergyPeak.lean MassLower.lean Overlap.lean OverlapKernel.lean OverlapMoment.lean PairCount.lean PrimeBridge.lean RealBridge.lean RowMass.lean WindowBound.lean | sha256sum
```

Ejecuté desde la raíz con Python 3.12.14 el [control independiente](control.py), SHA-256 `de9acd9bd69b20f7efab58da2d72d305c9abe34513806d2b17b7c5316b6e83f5`. Reproduce por enumeración los dos recuentos de B-150, el ejemplo de Lean, los controles de frontera anteriores, el redondeo por fila y la identidad del mínimo. La alteración sustituye $k$ por su indicador en $R$.

```text
python3 -I -B research/reviews/masafila/control.py
python3 -I -O -B research/reviews/masafila/control.py
CONTROL_OK ternas=93657 presupuestos=18900 fronteras=OK
python3 -I -B research/reviews/masafila/control.py --self-test
VIOLATION: truncación J=9 W=5 U=9/8 R=21/8
python3 -I -B research/packets/medidafilas/verificar.py
CONTROL_OK traslaciones=621 margen_min=0 margen_max=0.60191543 perfiles=1155 max_diferencia=3
python3 -I -B research/packets/medidafilas/verificar.py --self-test
VIOLATION: traslacion d=5 q=1 a=1 L=100 j=2 B=1 lhs=25350851/126755505 rhs=1050/470403763
python3 -I -B research/reviews/fibraslibres/control.py
CONTROL_OK diferencias=4725 perfiles=5775 cambios=23100 presupuestos=17325
```

Códigos 0 en los controles ordinarios y 10 en ambas alteraciones, como se esperaba. El control finito contrasta la aritmética. El dictamen reconstruye la prueba escrita y el significado de los tipos. Tomo la uniformidad de B-146 bajo las entradas de su revisión previa, sin volver a auditar las fuentes analíticas externas. La lectura estática de `RowMass.lean` muestra 16 teoremas públicos con sus 16 órdenes `#print axioms`. No ejecuté Lean, reservado a la integración. La promoción y el estado del problema quedan a cargo del orquestador.

En esta copia `git diff --check` terminó sin incidencias y `python3 tools/check_public.py` dio «1507 archivos, 306 módulos, 142 lemas y objetivos, 11 investigaciones y 5 reservas. Control local OK.» En el cotejo de entrega `HEAD` seguía en `002aa3b4609c12f49996a02767f1ccf90d15a429`, versiones `2/1/3`. En `main`, `a78fa663ac38ba1d94ce30b3110bf8aeced0dc17`, versiones `3/1/5`, revisé las diferencias del estado y del catálogo. `git diff --stat HEAD main` conserva las fuentes Lean, los paquetes de B-150 y B-146, el dictamen previo de B-146 y el control público. Los dos archivos de esta revisión son las únicas incorporaciones locales.
