# B-324 · Revisión del descuento por fila

Codex, revisión matemática independiente `lectura_descuento324`, lote 218. La pregunta es si una **masa recíproca fija** explicada por alguna de las listas de §§2, 7 u 8 de [B-324](../../packets/descuento_general/informe.md) fuerza una unión de densidad positiva uniformemente en todas las clases, y qué queda sin hipótesis. Intento refutar la uniformidad al concentrar el coste en intervalos diminutos, al cambiar los centros y al elegir un solo término por bloque de visitantes. Cierro con la reconstrucción de los pasos necesarios o con el primer fallo y su alcance.

**Dictamen favorable** a la prueba escrita (1)–(31) y la extensión de §8.4, con los dominios y las precisiones siguientes. La uniformidad se refiere a parámetros fijos y a listas finitas con el coste de todas las opciones. El mínimo libre sigue abierto, igual que el #688. El anexo A es una propuesta del revisor, separada del dictamen. Determina hasta dónde puede relajarse la segunda condición de (4) en **el lema de dos entradas**, manteniendo la primera.

## 1. Fuente y traslado

Leí íntegros el informe y el verificador de `descuento_general`, integrados en `7bd5e2006a68178a0495e20b666d827de34e772a`. Mi reserva parte de `103abdb8a56851bfb26e3a37d7bbf5d5d7c250a3` y mi copia es `402b325493fa2746c846ff432294b1e1aefc634c`, 130/14/269. En ese paquete solo se añadió el recibo desde la integración. SHA-256 de los ficheros examinados en `research/packets`, incluidas las secciones de procedencia matemática.

| Fichero | SHA-256 |
|---|---|
| `descuento_general/informe.md` | `f1e22704163c104fb77989736a01ec5529f59079a3a8e11e2fa09a8c28762349` |
| `descuento_general/verificar.py` | `0a867dce319e9d72748b9781f23ed1438d1b693609c075fe5437b78b5b9a0f06` |
| `descuento_general/gate0_receipt.json` | `9662b1335bae371782c05474c3fad6a66cf84c9e9b114b14110aafa98a63cbed` |
| [B-308 §3](../../packets/testigos_once/informe.md) | `79188ab1f253ab08ada3389953426b73563ac3de843dbb9394319e0b68274648` |
| [B-81 §2](../../packets/maximal/informe.md) | `a18033d7d5b6292f8d5c969b20d5cb985ddc330b5e5860bfc5fc2d2822c0bef6` |
| [B-260 §§1 y 6.2–6.3](../../packets/segmentos_crt/informe.md) | `9689132968ba93d2984f281783fdf28f3b4d6dc93ebd15aa108002f1535fd1b8` |

La prueba de B-324 es autónoma. Cotejé los antecedentes por su uso, sin volver a auditar otros resultados de esas fichas. Para (1), los intervalos diádicos y el binomio central dan $\sum_{p\le x}\log p\ll x$. Así el error de suelos en la primera potencia al contar $\log(\lfloor x\rfloor!)$ es $O(x)$ y el de las potencias superiores es a lo sumo $x\sum_{d\ge2}\log d/(d(d-1))$. Dividir por $x$ y aplicar Abel con $1/\log x$ da ambas fórmulas, uniformemente en un compacto de exponentes positivos.

En orden decreciente cada sitio de grado $d>0$ pierde una unidad en exactamente $d-1$ filas. En la de $p$, $x=r_p+(i-1)p$ con $1\le r_p\le p$ da por cada anterior $q$ una sola clase $i=1+(a_q-r_p)/p\bmod q$. Se descuenta la unión. Con $a_*=(e-1)^{-1}<a<b<1$ y $1/e<c<d<a/(1+a)$, $M_p^a\gg n^{(1-d)a}>n^d$ eventualmente con margen de potencia, y $M_p^b<n$. Los anclajes y los visitantes existen en todo corte $t<1/e$ fijo o tendente a $1/e$. Cambiar $M_p/n$ por $1/p$ cuesta $O(n^{d-1})$. Así (2) solo relaja la compatibilidad entre filas. Si $\liminf f_{a,b}\ge\delta>0$, el margen es $\omega=\delta\log(d/c)$ y para $\exp(-1-\omega)<t<1/e$ la fracción de huecos es al menos $1+\log t+\omega-o(1)>0$. Toda cobertura en un corte mayor se extendería a este. Se obtiene (3), respetando el supremo estricto.

Si en cambio $t\to1/e$ y hay $o(n)$ huecos, entonces $W=o(n)$ por (1) y $\pi(n)=o(n)$. Para cada franja, la masa $1/p$ de filas con descuento relativo $\ge\epsilon$ es $o(1)$ para cada $\epsilon>0$. En la diagonal se fija **primero** la franja anidada y un par $c,d$ interior, después se toma $n$ tan grande que la masa mala sea menor que $\log(d/c)/2$, y se escoge una fila buena de longitud creciente. La diagonal para los mínimos libres se obtiene análogamente por restricción. En §1.1 los bloques de longitud $m$ retienen más de $M/2$ sitios en total y $(m^a,m^b]\subseteq(M^{\sigma a},M^b]$ para $M^\sigma\le m\le M$. Ninguna de esas implicaciones construye una cobertura a partir de filas independientes.

## 2. Presupuesto, criba y promedios locales

Para §§2–5 mantengo $1/2<a<b<1$, (4) y todos los datos de las listas, en especial $G=[T_i,T_j]$, $L=[G,r_i,r_j]$ también en la diagonal, alturas $B_0 M^{1+\xi}$ y $\rho_i=\max(|I_i|,M^{a-\eta})/P_i$. Repartir $\ell_q=\min(1,m_q)$ en proporción a $w_i$ entre las explicaciones, con reparto nulo cuando $m_q=0$, hace que el coeficiente total en cada sitio para $q$ esté en $[0,\ell_q]$. El recorte cuesta a lo sumo $\ell_q(2M^{1-\kappa}/q+1)$. Así la integral normalizada de $F$ es al menos $s-O(M^{-\kappa}+M^{b-1})$ y la diagonal del cuadrado cuesta $\le s+O(M^{b-1})$. En las parejas de primos **distintos**, incluso con entradas iguales, se reemplaza cada coeficiente por $w_i$ y se amplía a todas las ofertas. Sumar (8) cuesta exactamente el factor $(\sum_i w_i\rho_i/\varphi(r_i))^2$. Cauchy da (6) sin depender de la longitud de la lista ni del momento en que se escoge. Con constantes fijas, $s\ll1$ y $|U|/M\gg s^2-o(1)$ uniformemente, incluso si $s$ tiende a cero. Cauchy con $1/p$ da (7). Un supremo sobre listas por fila se alcanza a error arbitrario en cada una de las finitas filas.

Las holguras de (4) en milésimas son $(1,54),(1,54),(3,148),(3,208)$. En la primera opción $O(1+P/M^{0.417})$ bloques por escala pagan cada uno $O(M^{0.417}/P)$ por centro. En la segunda los $\varphi(r)$ restos pagan a lo sumo $2/\varphi(r)$ cada uno, con **un mismo módulo** y las restricciones por pareja para cambios de módulo. Cada escala cuesta $O(1)$ con un número acotado de opciones por grupo. Además $0.584(1-0.3685)=0.368796>0.3685$.

**Criba.** En (9), para $\ell\nmid L$, los ceros de las dos formas dan una raíz si $\ell\mid ABH$, dos en otro caso. Una pendiente nula deja el término independiente no nulo por $(AB,H)=1$. Si ambas clases módulo dos quedan prohibidas la cuenta es cero. Para los demás casos, sobre los productos libres de cuadrados permitidos, $g(\ell)=\nu_\ell/\ell$, $h=g/(1-g)$ en primos y $J=\sum_{d\le D}h(d)$. Con los pesos de §3,
$$
\sum_{d\le D,\ r\mid d}\lambda_d g(d)=\mu(r)h(r)/J
$$
donde se suma en $d$ múltiplo de $r$, por inversión en los divisores de cada $m\le D$. Expandir $1/g((d,e))=\sum_{r\mid d,e}1/h(r)$ da $1/J$ para el cuadrado medio en períodos completos. Como $|\lambda_d|\le d$, los errores de extremos suman $O(D^6)$. Se puede tomar $0<\delta\le a$, $D=M^{\delta/10}$ y $z=D^{1/8}$. En el producto sin truncar, la media de $\log d$ es $\le 2\log z+O(1)$, luego se retiene al menos la mitad por Markov. El producto armónico al cuadrado solo pierde $\Psi(L)^2\Psi((ABH)_{\perp L})$ en el denominador de la cota inferior de $J$. Se absorbe $D^6$ en $T/\log^2 M$.

**Encuentros.** Si $h=D-C=0$, $pq\mid Gx-C$ es imposible tras el recorte por $1+\xi+\gamma<2a$. Para $h\ne0$, (10) tiene $g\mid h$ y $(AB,H)=1$, pues un divisor primo común de $A,H$ tendría que ser $q>|u|$, y simétricamente. Los signos de $u,v$ solo cambian la orientación. Al ensanchar ambos intervalos hay espacio por los dos lados de cualquier solución, incluso en extremos y en intervalos puntuales. Como el paso de $X$ por clase de parámetro módulo $L$ es $L|uv|/(gG)$, se obtiene un largo al menos constante por
$$
\min(M^{2a-1-2\xi},M^{2a-1-\xi-\eta})/(GL).
$$
Por (4) supera una potencia positiva, reduciendo algo el exponente para absorber constantes. La traslación $(B,A)$ recorre el núcleo módulo $L$ por Bézout. Esto justifica el factor $R_g$ en (13).

Para verificar (14), fijados $p,q$ unidades admisibles, $A p=z$ y $B q=z-H$ dan una pareja por $z$ con máscara $(z,H,L)=1$ y $gz+C=0\bmod G$. Hay $\varphi(L)^2/(\varphi(r_i)\varphi(r_j))$ elecciones de unidades. Para (15) basta tomar $y$ uniforme módulo $L|h|$ y clasificar $y\equiv-C\bmod G$ por $(y,h)=g$. Entre los múltiplos de $g$ la variable $y/g$ es uniforme módulo $L|H|$. Las condiciones restantes son exactamente la máscara anterior y coprimalidad con $N=H_{\perp L}$, independientes por CRT. Cada parte tiene masa $\Theta_g/(g\Psi(N))$. La suma vale $1/G$.

En (16) solo intervienen divisores $e$ coprimos con $LN$. La densidad en la clase prescrita de los múltiplos de $e$ coprimos con $N$ es $1/(Le\Psi(N))$ con error $\le\tau(N)$ por inclusión y exclusión. Las series con coeficientes $\mu(e)^2/\varphi(e)$ dan error $M^{o(1)}$ al sumar hasta una potencia fija. En (17) se aplica esto **dos veces**, se paga $\Psi(N)$ una vez y se cancela $\Psi(L)^2$ mediante (14). La parte principal se suma por (15). Para cada $X$ con una contribución, $U,V\gg GM^{1-\kappa-b}$ se hereda de la terna inicial porque los intervalos ensanchados siguen comparables con sus escalas. Con $g\ll\min(U,V)$, la suma de errores sin los dos divisores de Euler es $\ll M^{o(1)}GL^2(1/U+1/V)=o(\rho_i\rho_j)$ por la segunda condición de (4). Integrar en $[-M,2M]$ prueba (8).

Los dos ensayos de §5 distinguen propiedades diferentes. Para el primero pueden usarse intervalos puntuales con peso uno, evitando explicaciones accidentales. Los $R$ picos quedan a distancia $\sim M/4$ de los centros ofrecidos y tienen grado $\gg M^a/R$, de modo que subsiste $\gg M^{2a-\theta}$ en el cuadrado tras $o(R)$ borrados. En el segundo, $B-x$ es positivo menor que $pq$, y $T_j(B-c_j)$ es un entero no nulo de altura polinómica. Una entrada explica $O(1)$ primos. El peso total es $\ll M^{\eta+b-a+\lambda}\log M=o(M^a)$. El perfil tiene unión grande, aunque el presupuesto explique masa decreciente.

## 3. Sumas con una segunda fila fija

Para (18) conservo $a_*<a<b<3/5$, $0<\epsilon<3-5b$, $J\ge M^{4b-2+\epsilon}$ primos distintos de $p$ y entre sí, $1\le|k|\le M^{\epsilon/16}$. La opción de exigir visitantes en $J$ sitios distintos presupone $J\le |X_p|$ y que esos visitantes existan. La prueba general ni los necesita ni los garantiza para una fila arbitraria.

Con $d=\lfloor M^{\epsilon/8}\rfloor$, $h=\lfloor M^{1-b-\epsilon/4}\rfloor$ y $\lambda=|B_j|/p$, los términos distintos de la suma $A(z,\Delta)$ tienen covarianza $-\lambda(1-\lambda)/(p-1)$ para $z$ uniforme en todo el cuerpo y $\Delta$ independiente uniforme en sus unidades. Así la suma de cuadrados es $ph(p-h)\lambda(1-\lambda)$. Desplazar el origen $i$ posiciones cambia la suma en a lo sumo $i$. Como $h<p$, desde el máximo hay al menos $m_\Delta/2$ orígenes distintos con módulo $\ge m_\Delta/2$. La pérdida de repetir un resto de $q$ cuesta $\le1+M^b/p$ en la suma de cubos. Por Hölder el promedio de $m_\Delta/h$ es
$\ll(M^{2b}/(Jh^2))^{1/3}\ll M^{-\epsilon/6}$. Cada bloque macroscópico $H_j$ aporta peso $1/d+O(M^{b-1})$. El resto de menos de $h$ términos en cada uno suma error $O(dhM^{b-1})=O(M^{-\epsilon/8})$. La uniformidad por marca da (19) incluso para los residuos alcanzados por los $Y_q$.

Sea $A_0$ el número de residuos activos. Con los $V_r$ de §6.2, $A_0\ge\sum_r V_r\ge p(\alpha-O(M^{-\epsilon/8}))$. Para cada uno se cubre $kE_r+[1+\delta,M-\delta]$, $\delta=|k|M/d$, con los intervalos reales de los representantes. Sumar un intervalo a una unión finita no vacía añade al menos su longitud por el extremo derecho. Para $M$ grande se tiene $2\delta<M-1$. Se cuentan los enteros de una clase por componente con error a lo sumo uno. Los residuos de llegada son distintos porque $0<|k|<p$. En una subfamilia mínima para la misma unión ningún punto está en tres intervalos iguales en longitud y por ello se necesitan a lo sumo $2(1+|k|)$. Resulta la cota finita
$$
\left|\bigcup_q(kY_q+Z)\right|\ge
\frac{|k|M}{p}\sum_rV_r+
A_0\left(\frac{M-1-2\delta}{p}-d-2(1+|k|)|X_p\setminus Z|\right).
$$
Para el término negativo se usa $A_0\le p$. Dividir por $(1+|k|)M$ da (18). Se puede perder un segundo término adicional por intervalo si se excluye el cruce propio. Limitar los primeros términos a un mismo conjunto de residuos módulo $p$ prueba la agudeza para $Z=X_p$.

Si $|U|=o(M)$, se puede incluso mantener el grado alto **dentro de la familia retenida**. Tómese $T\to\infty$ con $\eta=T|U|/M\to0$. Bórrese una fila mientras tenga más de una fracción $\sqrt\eta$ de puntos de grado actual $<T$. Cada punto paga menos de $T$ borrados por ese motivo, pues el grado decrece. Por tanto se pierden a lo sumo $\sqrt\eta M$ incidencias de las filas borradas, de masa recíproca $o(1)$. En toda fila restante casi todos los puntos admiten compañero retenido, y $pq>M$ los hace distintos entre puntos. Sobran para el mínimo de $J$ porque $4b-2+\epsilon<1-b$. Así se justifican las selecciones de §6.3, también los exponentes $0.400,0.410,0.816$ en el ejemplo.

Para (18) de B-260 se usan dos pasos producto disjuntos y muchas segundas incidencias en el agregado. Aquí se fija un solo segundo paso. En §6.4 una mitad aleatoria contiene los $\lceil5\log_2 M\rceil$ residuos distintos de cualquier bloque con probabilidad $\le M^{-5}$ y se prueban a lo sumo $M^2$ bloques. Existe una mitad evitable simultáneamente. El control da también un ejemplo determinista con $M=2^{30}$, $a=7/12$, $b=0.59$, $\epsilon=1/150$, $p=185369$ y $J=2048$ visitantes de $185993$ a $210901$. Para cada uno $0<q-p<p/2$ y $149(q-p)\ge\lfloor p/2\rfloor$. Ningún bloque de 150 términos queda enteramente en la mitad inferior módulo $p$, pues mientras esté allí el paso no puede envolver. Elegir el primer término permitido de cada bloque completo da 72 993 representantes contados con repeticiones y exactamente 275 161 575 sumas con $X_p$ de clase uno. Esto distingue un representante por bloque de la hipótesis cuantitativa en (18).

## 4. Fases, retícula y cambios de origen

En §§7–8 conservo $|c_i|\le B_0 M$, pendientes reales arbitrarias, desviaciones enteras $|d_p|\le D_0$ y el coste respectivo. Eliminar $|x-c_i|<M/4$ deja primer momento $\ge s/2-O(M^{b-1})$. Cada encuentro restante produce (26) con $h=c_j-c_i$, $|A|\asymp U_0$, $|B|\asymp V_0$, y hay $O_{D_0}(1)$ sitios por cuádrupla. Para §7 ambos signos coinciden y pueden hacerse positivos cambiando ambas fases. En general $r>0$ y $s'$ puede tener ambos signos. Aplicar Dirichlet a $A/B$ con $\lfloor V_0M^{2\sigma}\rfloor$ y reducir da $|E|\ll M^{-2\sigma}$ con $E=Ar-Bs'$. No cabe $s'=0$ por el tamaño de $A$. Además $r,|s'|<M^a$.

**Secciones largas.** Completar $m=rq-s'p$ por Bézout preserva la retícula y el área. La forma resultante es $Ep-Bm-rh$. Se proyecta en $m$ sobre un intervalo de longitud $O(R)$ alrededor de $-rh/B$, con $R=\max(r/V_0,H|E|)$. La sección tiene longitud $\ll\min(P/r,1/|E|)=H/R$ salvo constantes, omitiendo el segundo tope para $E=0$. Su variación total es $O(H/R)$ por concavidad en el soporte, incluidos los saltos de extremos. También vale para un segmento o punto. En una clase módulo $l$ de las dos coordenadas la discrepancia respecto de área dividida por $l^2$ es $O(1+(R+H/R)/l)$, sumando los redondeos y la variación por celdas.

Para $R\ge M^\sigma$, $H/R\gg M^{2\sigma}$. La criba plana tiene $1-g(\ell)=(1-1/\ell)^2$. Con $L=[t_i,t_j]\le M^{\sigma/10}$ en §8 y $L=1$ en §7, hay $\varphi(L)^2/(\varphi(t_i)\varphi(t_j))$ clases de unidades autorizadas, tomando $t_i=t_j=1$ en §7. Omitir los primos de $L$ cuesta como máximo $\Psi(L)^2$, que cancela el numerador relativo. Con $D=M^{\sigma/20}$ el error de todos los pares de divisores es $\ll D^8L^2HM^{-\sigma}\le HM^{-2\sigma/5}$. Para §7 el área es $2CP/B$. Para §8 se suman áreas en las variables $Ap+c_i,Bq+c_j$. En cada punto de esa banda de área $O(M)$ hay $O(\rho_iU_0\rho_jV_0)$ pares de cofactores, pues cada intervalo de cofactores mide $O(\rho_iU_0)$ o $O(\rho_jV_0)$ y ambas cotas crecen. El jacobiano inverso es $O(1/(U_0V_0))$. El error total se absorbe porque $\rho_i\rho_j/(\varphi(t_i)\varphi(t_j))\ge M^{-3\sigma/10}$.

**Direcciones con $R<M^\sigma$ y origen común.** Primos distintos implican $m\ne0$ y $(m,rs')=1$ por el tamaño y la primitividad de la dirección. Solo si $h=0$ se deduce directamente $R\gg1$. En ese caso se puede cribar por (9) en cada sección alargada a $C'H/R$, lo que da (22). Para $r\le V_0$ hay $O(1+V_0/r)$ parejas por dirección, pues $ur-vs'$ queda fijo. Sumar $\Psi(rs')\le\Psi(r)\Psi(s')$ cuesta $O(U_0V_0)$ por la media acotada de $\Psi$. Para $r>V_0$ hay $O(1)$ parejas por dirección y basta la cota subpolinómica si hay $\le U_0V_0 M^{-\sigma}$ direcciones.

En ambos argumentos de aproximación uso lo siguiente. Si en $N$ enteros consecutivos hay $A_0$ aciertos de $\theta r$ en un arco de longitud $2\Delta$, dos sucesivos distan $d\ll N/A_0$ y $\nu=\|d\theta\|\le2\Delta$. Si $\nu>0$, al levantar el arco en cada resto módulo $d$ se tiene
$$
A_0\le(N\nu+2d)(1+2\Delta/\nu)\le4N\Delta+2d+4d\Delta/\nu.
$$
Cuando los dos primeros sumandos son $o(A_0)$, $\nu/d\ll\Delta/A_0$, también cierto si $\nu=0$. En §7.2 una fibra tiene $A_0\gg V_0M^{-2\sigma}$ con $N\asymp V_0M^\sigma$. Con $\Delta=M^\sigma/H$ esto da (23), y se intercambian coordenadas. El margen $40\sigma<\min(1-b,2a-1)$ asegura que el error tras sustitución es menor que $1/(d_1d_2)$.

Se obtiene (24) porque $(D_1V_1,D_2U_1)=g$. Si $g\le\sqrt L$, $R\gg\sqrt L$ y $N'=D_1D_2\mid rs'$. Conservar $(m,N')=1$ en (22) ahorra $1/\Psi(N')$ por (16), con error $\ll\tau(N')\log(2+R)$ absorbible por $N'\le L\ll R^2$. Para (25), los coeficientes del desarrollo en divisores de $\Psi^2$ valen $\le6/\ell$ en primos y se anulan en potencias superiores. Cada divisor admisible impone una clase porque las fracciones están reducidas. Los errores $M^{o(1)}$ se absorben en $U_0,V_0$. Para $g>\sqrt L$ el recuento por ambas congruencias cuesta
$O(U_0V_0/\sqrt L+(U_0+V_0)\log M+M^{4\sigma}\min(U_0,V_0))$. Los dos últimos sumandos quedan absorbidos en el primero. Cauchy con (25) paga el factor restante $\Psi(N')L^{-1/4}=O(1)$. Así se conserva la constante de densidad.

**Orígenes distintos.** Con $h\ne0$, incluso $r=s'=1$ permite $R=1/V_0$ y $m\ne0$. Tómense dos primos de la franja en un mismo bloque $[P,2P]$, con fases nulas, $A=B=\lfloor M/(3P)\rfloor$, $c_i=0$, $c_j=A(p-q)$ y $x=Ap$. Ambas distancias superan $M/4$ eventualmente, $E=0$ y $m=q-p$. Hay tales parejas por (1) y el número de escalas. Es esencial mantener el desplazamiento de (27).

En §8 con $\delta=\sigma/10$, $t_i\le M^{\sigma/20}$, mantengo $1000\sigma<\min(2a-1,1-b,1-b-2(b-a))$ y para la prueba corta también $1000\sigma<2-3b$. Para $T<r/V_0\le2T$ hay $O(U_0V_0T^2)$ direcciones y $O(1+1/T)$ parejas por dirección. Cada una cuesta $\ll H\max(1,1/R)$ por secciones. Si $T<M^{-4\sigma}$ y $R>M^{4\sigma}T$ el total es $\ll M^{1-4\sigma}$. En el resto $R\le M^{5\sigma}T$. Con a lo sumo $U_0V_0T^2 M^{-5\sigma}$ direcciones cuesta $\ll M^{1-3\sigma}$, usando $R>T$ y $T<M^\sigma$.

Si hay más y $\min(U_0T,V_0T)\ge M^{15\sigma}$, la fibra anterior tiene $N\asymp V_0T$, $A_0\gg NM^{-5\sigma}$ y $\Delta=M^{5\sigma}T/H$. Se deduce (30) porque $V_0H=P$, $U_0H=Q$. **Una sola** pareja de aproximantes basta para ambos intervalos completos. Cortar cada uno en tramos de ancho $P M^{-11\sigma}$ o $Q M^{-11\sigma}$ hace oscilar la parte lineal residual en $O(M^{-\sigma})$. Para una clase levantada módulo $[t_i,d_1]$, restar $r_0/d_1$ fuera del suelo es correcto porque el término suprimido es $a_1 p/d_1$ y $p\nmid d_1$. Hay $O_{D_0}(1)$ centros por tramo y levantamiento, a distancia $O(M^{10\sigma})$ del original. Se puede aumentar $B_0$ en uno y el recorte original implica el de (8). En (4) se pagan $36\sigma$ y $2(b-a)+49\sigma$, con $L\mid t_i t_j d_1d_2$. La nueva suma de costes por entrada es
$$
\ll \frac{\varphi([t_i,d_1])}{\varphi(t_i)}
\frac{(1+M^{11\sigma}|I_i|/P)2M^{-11\sigma}}{\varphi([t_i,d_1])}
\ll\frac{\rho_i}{\varphi(t_i)}.
$$
Así entran el último tramo y los intervalos puntuales. Los $O(\log M)$ grupos no multiplican esta aplicación de (8).

**Dirección corta.** En el caso pendiente $N=1/T\gg M^{1-b-15\sigma}$. Fijada la dirección, $v=v_0+rj$ fuerza $u$, y $B=r(j+\alpha)$ da (31). La exclusión de $m=0$ requiere los dos primos distintos. Implica $|h|\gg N$ porque $W_0=o(1)$. Si $|h|\le N^2M^{-5\sigma}$, hay $O(|h|/N)$ enteros $m$, cada uno con $O(1+W_0N^2/|h|)$ índices por monotonía en cada signo. Si $|h|$ es mayor, en tramos de longitud $Y=M^{20\sigma}$ el doble del área triangular es
$\ll YW_0+M Y^3/N^3=o(1)$ por $3b-2+105\sigma<0$. Luego es cero. El error máximo de cuerda $2W_0$ acota el producto de los huecos a ambos lados de la mediana por $O(M^{10\sigma})$, de donde salen $O(M^{5\sigma})$ índices por tramo. Los dos casos dan $O(N M^{-5\sigma})$ por dirección. Multiplicar por $O(HN)$ y $O(U_0V_0/N^2)$ deja $O(M^{1-5\sigma})$ por grupo. Sobran potencias para sumar los grupos y pagar el presupuesto.

**Todo $b<1$.** Se parte en un número fijo $J_0$ de franjas de ancho $\le(1-b)/4$. Una conserva al menos $s/J_0$, incluso para deducir (7) con $s$ variable. Las escalas que explican algún primo de la subfranja satisfacen sus cotas de $P_i$, y el coste de §8 no aumenta. Se toma un $\sigma$ común a las finitas pruebas. Con $K,A_k,B_k$ de §8.4 y $A_{K+1}\sigma<(1-b)/4$, $N\ge M^{(1-b)/2}$ y los cortes $N^k M^{-A_k\sigma}$ son crecientes desde $o(N)$ hasta $\gg M^{7/4}$, por lo que cubren las alturas posibles de $h$.

En un bloque de ancho $Y=M^{B_k\sigma}$ el determinante de §8.4 es entero. La diferencia dividida de $-h/(j+\alpha)$ es $(-1)^{k+1}h/\prod(j_i+\alpha)$, por inducción en $k$. El determinante de valores redondeados queda acotado por
$$
O_k\left(M^{(\binom{k+1}{2}B_k-A_{k+1})\sigma}
+M^{(\binom{k}{2}B_k+5)\sigma}/N\right)=o(1).
$$
Ambos márgenes proceden de $A_{k+1}=(k+1)^2 B_k+1$. Entre $t\ge k+1$ aciertos se eligen rangos separados por $\lfloor(t-1)/k\rfloor\ge t/(2k)$. Como el determinante se anula, $|h|/N^{k+1}\ll_k W_0/t^k$, luego $t\ll_k M^{(A_k+5)\sigma/k}\le Y M^{-15\sigma}$ en el sentido de cota superior. También basta para $t\le k$. Esto sustituye el triángulo sin exigir $b<2/3$. Las constantes pueden crecer con $b$.

Para el centro exterior de §5, en una escala hay $O(M^{1+\zeta}/P)$ cofactores, cada uno con $O(1)$ primos por el factor $|u+\theta|$ de tamaño $\gg M^\zeta$. Con el coste de §8 la masa explicable es $\ll M^{1+\zeta-2a+\delta+\sigma/20}\log M$. Se puede elegir $\xi<\zeta<2a-1-\delta-\sigma/20$ pues $2\xi<2a-1$. Así una unión densa puede eludir los tres presupuestos simultáneamente.

## Anexo A. Un umbral para el lema de dos entradas

**Propuesta independiente, pendiente de otra lectura.** Mantengo la primera condición de (4) y el dominio de §2 salvo la segunda condición. Entonces la cota uniforme (8) para todas las parejas de entradas vale **si y solo si**
$$
                         2b-a+\eta+\lambda<1.                         \tag{A1}
$$
En la suficiencia basta excluir $x=c_i,c_j$, sin recortar vecindades. Por ello (6) vale con error $O(M^{b-1})$ en el primer momento. La necesidad se refiere solo a (8). Por ejemplo, con $a=0.74,b=0.75,\eta=0.21,\lambda=0.02,\gamma=\xi=0$ la nueva condición permite el descuento aunque la segunda de (4) falle.

### Suficiencia

Conservo (9)–(16). El recorte solo se necesitaba hasta aquí para que $u,v$ fueran no nulos. En la integral de §4.3, a $X,g$ fijos, llámense $S,T$ las longitudes de los intervalos posibles de $A,B$, acotadas por $O(\rho_i U/g),O(\rho_j V/g)$. En vez de sumar todos los errores de (16) por clases, fijo primero $p,q$ unidades admisibles módulo $L$ como en (14). Las restricciones de (12) y la coprimalidad que necesitamos conservar son
$$
gpA+C\equiv0\bmod G,\quad (A,H)=1,\qquad
B\equiv q^{-1}(pA-H)\bmod L,\quad (B,N)=1,\qquad N=H_{\perp L}.
$$
En efecto, dadas las unidades y la congruencia, $(A,B,L)=1$ equivale a $(A,H,L)=1$. Olvido las demás restricciones. Por (16) la suma de $\Psi(B_{\perp L})$ es $\ll T/(L\Psi(N))+M^{o(1)}$. Para $A$ se obtiene
$$
\sum_{gpA+C\equiv0\bmod G,\ (A,H)=1}\Psi(A_{\perp L})
 \ll S\Theta_g/\Psi(N)+M^{o(1)}.
$$
Para probarlo, cada divisor $e$ de la expansión de $\Psi$ es coprimo con $LH$. La primera congruencia es vacía o una sola clase módulo $G/(g,G)$. Contando sus múltiplos de $e$ con inclusión y exclusión sobre $|H|$ el error es a lo sumo $\tau(|H|)$. La densidad exacta es $\Theta_g/(e\Psi(N))$ por CRT en $L,N,e$ y el cambio $z=pA\bmod L$. Se concluye sumando los coeficientes como en (16).

Al multiplicar $\Psi(L)^2/L$ de (13) y (12) por el número de parejas de unidades admisibles resulta $L/(\varphi(r_i)\varphi(r_j))$. Al incluir $\Psi(N)$, y suprimiendo $1/(\varphi(r_i)\varphi(r_j)\log^2 M)$, queda como cota del integrando
$$
 \ll \frac{gG}{UV}
 \left(\frac{ST\Theta_g}{\Psi(N)}
       +M^{o(1)}(LS+T+L)\right).                                      \tag{A2}
$$
La parte principal se trata por (15). Donde hay contribución, $U,V\gg1$ por la integridad de los cofactores no nulos, y ambos están acotados por potencias fijas de $M$. Los términos $LS+T$ se integran con coste $\ll M^{o(1)}L(\rho_i Q+\rho_j P)$, pues $G/V=Q/|X-c_j|$ y análogamente para $U$.

Para el último término de (A2), en $U\asymp U_1,V\asymp V_1$ con cortes diádicos hay $O(U_1/g)$ enteros $A\ne0$ posibles. Cada uno permite un intervalo de $X$ de longitud $O(\rho_i U_1 P/G)$ por la transformación de $I_i^*$. Por tanto la medida donde se necesita aplicar (A2) es
$$
 \ll \frac1{gG}\min(\rho_i U_1^2 P,\rho_j V_1^2 Q)
 \le \frac{U_1 V_1}{gG}\sqrt{\rho_i\rho_j P Q}
$$
salvo constante. Integrar $LgG/(UV)$ cuesta $\ll L\sqrt{\rho_i\rho_j P Q}$ por caja. Las cajas y los divisores $g$ son $M^{o(1)}$. Divididos por $M\rho_i\rho_j$, todos los errores son $\ll M^{2b-a+\eta+\lambda-1+o(1)}$, porque $P/\rho_i,Q/\rho_j\le M^{2b-a+\eta}$. Esto prueba la suficiencia.

### Necesidad, incluido el extremo

Fijo $X=M^{a-\eta}$, $t$ la mayor potencia de dos $\le M^\lambda$ y $R$ el producto de los primos impares hasta $\sqrt{\log M}$. Entonces $R=M^{o(1)}$, $\Psi(R)\to\infty$ por la suma armónica impar, y $X/t\gg M^{a-\eta-\lambda}$ crece como potencia por la primera condición de (4).

Existe una escala $[P,2P]$ con $P\asymp M^b$ en la franja y $\gg P/\log M$ primos. En efecto, restar la primera fórmula de (1) en $M^b$ y $M^b/2^j$ para $j$ fijo suficientemente grande da una diferencia $\ge1$ y basta una de las $j$ escalas. Por partición existe un intervalo $I$ de longitud $\le X$ y una clase invertible módulo $t$ con $Z\gg X/(t\log M)$ primos en ella. Agruparlos por residuos módulo $R$ da al menos $(Z^2/\varphi(R)-Z)/2$ parejas $p>q$ de igual residuo. Hay a lo sumo $X/(tR)$ diferencias posibles. Para alguna $d>0$ aparecen
$$
                 \gg X\Psi(R)/(t\log^2 M)
$$
parejas con $p-q=d$.

Tomo dos entradas en el mismo intervalo, módulo y resto, de centros enteros $0$ y $u d$, donde $u=\lfloor M/(4P)\rfloor$. Cada pareja anterior da $x=up=uq+ud\in[1,M]$ y ambas distancias a los centros son $\ge M/5$ eventualmente. Son admisibles para cualquier $\kappa>0$ fijo. Si se desea una asignación efectiva compatible, basta conservar al menos la mitad de las aristas alternando en cada camino de paso $d$. La razón entre los encuentros y la escala de (8), usando $\rho_i=\rho_j=X/P$ y $\varphi(t)\asymp t$, es
$$
        \gg \Psi(R)\frac{P^2t}{MX}
        \gg \Psi(R) M^{2b-a+\eta+\lambda-1}.
$$
Diverge incluso en la igualdad de exponentes. El control exhibe el mecanismo con $M=2^{24},P=2^{17},X=2^{14},t=4,R=105$. Entre 704 primos de la clase uno aparecen 252 parejas de diferencia 420, de las que se conservan 189 disjuntas.

**Ensayo siguiente.** En el borde de (A1), agrupar por diferencia $d$ antes de mayorar cada pareja por separado, conservando el tope de peso uno por primo. La construcción solo explota una diferencia por bloque. Para refutar una estimación agregada habría que realizar esas multiplicidades en muchas parejas de bloques con un mismo centro por entrada. Un fallo de (8) aislado no implica el del segundo momento agregado ni una unión pequeña.

## Comprobaciones y alcance

Linux x86_64, Python 3.12.14 y Git 2.56.1, ejecución en serie, una CPU. Control propio [control.py](control.py), SHA-256 `51861b23c8b2429dacb8f9e49096d6589033d64f295ccaa15038213345d3fd80`. Desde la raíz ejecuté `python3 -B R` y `python3 -B -O R` para el verificador de autor y el control propio, añadiendo también `--self-test` a ambos y `--completo` solo al propio. Ambos modos de Python dieron salidas idénticas y ningún error por stderr. Primeros 16 dígitos SHA-256 de stdout.

| Programa | Ordinario, 0 | Adverso, 10 | Completo, 0 |
|---|---|---|---|
| Autor | `029e2245a1d19cdf` | `83cff0b2521c7fee` | — |
| Revisión | `5641ca819a2ad34a` | `83359035bcdfb683` | `756ca17b78e12042` |

Las salidas ordinarias y completa llevan `CONTROL_OK`. Las adversas llevan `VIOLATION:`. El recibo de autor coincide en las huellas completas del script y su salida ordinaria. En modo completo el control independiente recorre 27 720 descuentos, 3942 particiones por máximo común divisor, 76 650 muestras de criba, 78 000 clases de retícula y 360 diferencias divididas hasta orden 30. También comprueba aproximantes, costes y cambios de centro, sumas y los dos ejemplos de esta lectura. Se rechazaron las diez mutaciones de índice, máscara local, raíz doble, signo del traslado, distancia de aproximación, resto racional, diferencia dividida, covarianza, paso del bloque y signo del centro del anexo.

Además de `git diff --check` y del control de espacios de cada fichero nuevo contra `/dev/null`, pasaron `python3 tools/check_public.py` y las órdenes siguientes con `python3 -B tools/verification/packet_gate.py`.

```text
check --packet-dir research/packets/descuento_general --require-receipt --strict-warnings
lint-verifier research/reviews/lectura_descuento324/control.py --strict-warnings
```

En el cotejo de entrega con `main` local `1b9f63fe0d9f15101476db4f75dfa96864952828`, 132/14/269, no cambiaron el paquete ni las tres fuentes de procedencia de la tabla. Sin remoto configurado, red ni Lean. El cálculo finito comprueba identidades e instancias. La uniformidad procede de la prueba escrita. La decisión sobre el estado corresponde al orquestador.
