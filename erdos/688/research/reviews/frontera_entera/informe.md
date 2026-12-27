# B-207 · Frontera de los cuatro costes y ternas indivisibles

Codex, revisión matemática independiente de `frontera_entera`, 26 de diciembre de 2026. Examino [B-204 §6](../entera_cuarta/informe.md) de `lectura_entera`, a partir de [B-201 §§5–6](../todos_residuos/informe.md) de `todos_residuos` y de [B-196](../../packets/choque_entre_bandas/alcance.md) de `choque_entre_bandas`. Estado, prioridades y catálogo **47/7/76**.

## 1. Pregunta de revisión

¿Todo vector ordenado no negativo de suma $S$ en (C) admite las dos realizaciones de §§6.3 y 6.4 con sus respectivos recuentos, para todo $n$ suficientemente grande en las bandas fijas? Primero intento romper (D) condicionando en una pareja de probabilidad mínima, y después el ajuste de sitios, la diagonal y el orden de las clases, incluso con empates y coordenadas nulas. Un déficit en una sola cuota o una terna repetida en el dominio prometido invalidarían ese paso. Cierro al decidir los dos alcances y contrastarlos con la primera restricción adicional de los enteros, sin cambiar el estado del #688.

**Dictamen favorable con dos dominios distintos.** En el espacio de probabilidad de B-204 §§6.1–6.3 confirmo exactamente la frontera (C), incluso con todas las ternas acotadas por $1/n$ y las activas indivisibles. En §6.4 confirmo la existencia, en exactamente $n$ sitios equiprobables, de cada límite de (C) con las cuotas especificadas y las ternas de al menos dos activas indivisibles. Los dos modelos permiten también las tres opciones de coste tendente a cero bajo las hipótesis de B-204. En ninguno se realizan las progresiones del intervalo por este argumento. Mis observaciones adicionales de §6 quedan separadas del dictamen.

| Propiedad | B-204 §6.3 | B-204 §6.4 |
|---|---|---|
| Marginales | Exactas $1/p$ | Cada clase tiene su tamaño entero prescrito a distancia $\le1$ de $n/p$ |
| Parejas de primos distintos | Producto exacto para cualesquiera residuos | Solo para dos activas se prescribe el entero a distancia $\le1$ de $n/(ph)$ |
| Ternas de tres primos distintos | Todas pesan $\le1/n$. Con tres activas pesan $0$ o $1/n$ | Con dos o tres activas pesan $0$ o $1/n$. Con menos activas no hay tope prometido |
| Costes altos | Las activas ocupan los primeros puestos | Las activas ocupan los primeros puestos |

**Identificación.** Rama `r20/frontera_entera`, reserva de revisor `728f1c72725a9dbf17dd3c08fd77265bb219d2d5339af268d2cae3f6b1636b42`, base `718ed6d3377f65d313a7bb9f745b98314192d09c`, cabeza de la copia `5ce0f876c7896c849edd2844d4fbeaa2cf71b6bd`. El campo `status` de la ficha dice `completed` y la reserva de revisor B-207 está vigente en esta cabeza. Solo la reserva del lote distingue los dos árboles. En la primera consulta `main` coincidía con la copia y no había remoto.

### Hipótesis y cuantificadores

Para cada entero $n$ grande, las bandas de primos son $A=(n^u,n^a]$, $T=(n^a,n^v]$ con exponentes fijos $1/e<u<a<v<1/2$. Escribo $s=\sum_{p\in A}1/p$, $b=\sum_{q\in T}1/q$. La frontera de cuatro usa exclusivamente $(u,a,v)=(0{,}368,0{,}390,0{,}499)$. El ejemplo con tres sirve en todas las bandas fijas anteriores.

Cada primo $p$ tiene una partición en $p$ celdas, etiquetadas por residuos. $X_{p,z}$ indica la celda $z$ y $E$ es la esperanza del modelo correspondiente, con $E=n^{-1}\sum_{x=1}^n$ en los enteros. Una activa por primo bajo representa la clase elegida. Las $k=3$ o $4$ activas por primo alto son opciones auxiliares. Para una familia $J$ de etiquetas, $D_J$ cuenta aciertos, $U_J=1_{D_J>0}$ y $w_J=E(D_J-U_J)$. Ordeno $u_{q,z}=q E X_{q,z}U_A$ de menor a mayor por $q$, contando residuos distintos en los empates. La coordenada $U_i=\sum_{q\in T}u_{q,(i)}/q$ no se divide por $b$. Una terna indivisible tiene masa exactamente $0$ o $1/n$.

La cuenta elemental de [B-72 §1](../../packets/adversaria/informe.md) da $s=s_0+O(1/\log n)$, $b=b_0+O(1/\log n)$, con $s_0=\log(a/u)$, $b_0=\log(v/a)$. Para comprobarla, las potencias primas en $(m,2m]$ aportan sus pesos $\log p$ a $\log\binom{2m}{m}$ por la diferencia de pisos. Sumar diádicamente da $\sum_{d\le x}\Lambda(d)=O(x)$ para la función de von Mangoldt. Al desarrollar $\log(\lfloor x\rfloor!)$ como $\sum_{d\le x}\Lambda(d)\lfloor x/d\rfloor$ y comparar con la integral del logaritmo, el error de pisos es $O(x)$. Tras dividir por $x$, las potencias no primas cuestan $O(\sum_{j\ge2}\log(j)/(j(j-1)))=O(1)$. De $\sum_{p\le x}(\log p)/p=\log x+O(1)$ sale la fórmula por sumación parcial contra $1/\log x$. Mantengo $s,b$ finitos en los ajustes exactos.

## 2. Reconstrucción de la frontera

Sea $c=s+4b$, $H_c=\sqrt{1+(c-1)^2}$ y $S=s_0(c_0-H_{c_0})$ para $c_0=s_0+4b_0$. El [control](control.py) encierra $S$ en $(0{,}00249314536967453661,\ 0{,}00249314536967453662)$ y verifica $s_0<0{,}059$, $b_0>0{,}246$, $1<c_0<1{,}044$. La frontera (C) de elementos **minimales** entre los límites alcanzables en el orden parcial coordenada a coordenada es
$$
 0\le y_1\le y_2\le y_3\le y_4,\qquad y_1+y_2+y_3+y_4=S. \tag{C}
$$
Cada vector se construye a lo largo de todos los $n$ suficientemente grandes. La condición necesaria vale también para límites de subsucesiones.

**Cota necesaria.** Tomo como $B$ las cuatro primeras clases de cada $q$ y pongo $l=D_A$, $m=D_B$, $g=(l-1)_+$, $F=(l+m-1)_+-g$, $w=E g$. Para $\alpha\ge0$, si $l>0$ entonces $F=m$, y si $l=0$ entonces $F=(m-1)_+$. Se verifica en ambos casos
$$
 (F-\alpha g)^2+F+\alpha^2g
 =2(1+\alpha)1_{l>0}m+m(m-1)+\alpha^2 l(l-1)-2\alpha lm .
$$
Por integralidad, $(F-\alpha g)^2-F+(\alpha+1/4)g\ge0$. Para $g=0$ vale $F(F-1)\ge0$ y para $g>0$ vale $(F-\alpha g-1/2)^2+(g-1)/4\ge0$. La independencia por parejas da para los tres últimos términos del miembro derecho la esperanza
$$
 (4b-\alpha s)^2-\sum_{q\in T}16/q^2-\alpha^2\sum_{p\in A}1/p^2.
$$
El $16$ descuenta el cuadrado completo de la multiplicidad por primo. Se tiene $EF=c-1+\Pr(l+m=0)-w$. Usándolo dos veces y omitiendo los términos favorables de la diagonal y del vacío resulta
$$
 2(1+\alpha)\sum_{i=1}^{4}U_i
 \ge 2(c-1)-(4b-\alpha s)^2+(\alpha^2-\alpha-9/4)w .
$$
Para $x=1+\alpha=H_c/s$, $\alpha>3$ eventualmente. Al omitir el término de $w$ y dividir por $2x$ queda $sc-(xs^2+H_c^2/x)/2=s(c-H_c)$. Luego toda suma límite es al menos $S$.

**Suficiencia.** Fijado $0\le y_1\le y_2\le y_3\le y_4$ con $\sum y_i=S$, doy tasa $1$ a las inferiores y a cada alta de posición nominal $i$ la tasa
$$
 \lambda_i=1-\frac{(c-H_c)y_i}{bS} .
$$
Incluso en el vértice $y_4=S$ las tasas son mayores que $4/5$ eventualmente, y el total ponderado es $H=s+b\sum_i\lambda_i=H_c$. Los casos con $j=0,1$ coordenadas nulas y las restantes iguales tienen tasa común $1-(c-H_c)/((4-j)b)$ en estas últimas. Tampoco se divide por las coordenadas cuando $j=2,3$ o alguna tiende a cero. Las cotas son uniformes en el vector. Por §§3–5 de este dictamen se obtienen costes activos $s(1-\lambda_i)+o(1)$ uniformemente, mientras toda inactiva queda estrictamente por encima de las activas. Si una lista difiere término a término en $\le d$ de otra, su estadístico de orden $i$ difiere en $\le d$ al contar los términos por debajo y por encima del umbral correspondiente. Así
$$
 U_i=bs(1-\lambda_i)+o(1)=s(c-H_c)y_i/S+o(1)\longrightarrow y_i .
$$
Toda lista límite ordenada de suma mayor domina estrictamente en al menos una coordenada a su múltiplo de suma $S$. Dos listas distintas de suma $S$ son incomparables. Esto da (C) en los modelos de §6.1 de B-204. Si $U_3\to0$, el mínimo límite de $U_4$ allí es $S$.

Para tres etiquetas pongo $c=s+3b$, $\lambda_e=1$, $H=c$. Como $s_0+3b_0<3\log(v/u)<3(1-\log 2)<1$ hay margen fijo. Se obtiene $U_3\to0$. En ambos casos escribo $h_e=1/p(e)$, $h_p^*=\sum_{p(e)=p}h_e$, $\ell_p=\sum_{p(e)=p}\lambda_e h_e$, donde $p(e)$ es el primo de la etiqueta $e$. Entonces $\sum h_p^*=c$ y $\sum\ell_p=H$.

**Contraste con la mezcla de §4.1 de B-204.** En la versión preliminar de §6.1, dentro de una zona de masa $\epsilon^2$ con $\epsilon=n^{-(3u-1)/2}$ se toman probabilidades $\lambda_e h_e/\epsilon$ por etiqueta, excluyentes dentro del primo e independientes entre primos. Suman $o(1)$ en cada primo. Las parejas exteriores tienen masas $h_eh_f(1-\lambda_e\lambda_f)$ para primos distintos. Al ajustar la marginal de $e$ queda al menos $h_e[1-c+\lambda_e(H-\epsilon)]>0$ para la individual. Con $\Delta=\sum_p((h_p^*)^2-\ell_p^2)=O(n^{-u})$ queda vacío de masa $1-\epsilon^2-c+\epsilon H+(c^2-H^2-\Delta)/2$. Para cuatro esto vale $\epsilon H-\epsilon^2-\Delta/2>0$ y para tres sobra un margen fijo. Cada activa alta cuesta $s(1-\lambda_e)+\epsilon\lambda_e P$, con $P$ la probabilidad condicional de la unión inferior dentro de la zona. La terna activa aquí pesa $\lambda_e\lambda_f\lambda_g h_e h_f h_g/\epsilon=o(1/n)$, positiva. Para la indivisibilidad se necesita el núcleo siguiente.

## 3. Existencia simultánea del núcleo de B-204 §6.2

Sean $\eta=1/\log n$, $N=\lfloor(1-\eta)n\eta^2\rfloor$, $L=\lceil10/\eta\rceil$. Una propuesta por sitio, independiente de las demás, elige a lo sumo una etiqueta por primo con probabilidades $\lambda_e h_e/\eta$ y con independencia entre primos. Son admisibles porque $4n^{-u}/\eta=o(1)$. Un sitio se vacía si tiene más de $L$ etiquetas o comparte una terna con un sitio conservado antes. Se buscan recuentos conservados $a_e,a_{ef}$ con
$$
 a_e\le2n\eta h_e,\qquad
 1-2\eta\le \frac{a_{ef}}{n\lambda_e\lambda_f h_e h_f}\le1-\eta/2
 \quad(p(e)\ne p(f)). \tag{D}
$$

Si indicadores adaptados tienen probabilidades condicionales $\le p$, la esperanza de $\exp(t\sum X_i)$ para $t>0$ es $\le\exp(Np(e^t-1))$ por iteración de la esperanza condicionada. Con probabilidades $\ge p$ sirve la misma cota para $t<0$. Por Markov con $t=\pm d/2$, $0<d\le1$, y $e^t\le1+t+t^2$ en ese rango, la cola correspondiente en $(1\pm d)Np$ es $\le\exp(-d^2Np/4)$.

* **Topes superiores.** Antes de vaciar, las medias son $N\lambda_e h_e/\eta$ y $N\lambda_e\lambda_f h_eh_f/\eta^2$. Son respectivamente $\gg n^{1-v}\eta$ y $\gg n^{1-2v}$ incluso para las etiquetas menos probables. Basta $d=\eta/3$ porque $(1+d)(1-\eta)\le1-\eta/2$. La unión sobre $O(n^{2v})$ variables cuesta $o(1)$ por $2v<1$. En el suceso favorable, todo prefijo de propuestas originales satisface los topes más amplios $2n\eta h_e$ y $2nh_eh_f$.
* **Riesgo en el siguiente sitio.** Condiciono a un pasado con esos topes amplios y a que se proponga una pareja $e,f$. En los demás primos sigue la ley producto. Por el momento exponencial a parámetro uno, la probabilidad de superar $L$ es $\le\exp(2+(\exp(1)-1)H/\eta-L)=o(\eta)$, ya que $H<1{,}1$ eventualmente. Poniendo $r=n^{-u}/\eta$, el coste de repetir alguna terna conservada, clasificada según comparta cero, una o dos etiquetas con la pareja, es a lo sumo
$$
 NL^3r^3+2n\eta(h_e+h_f)L^2r^2+2nh_eh_fLr
 =O(n^{1-3u}\eta^{-4})=o(\eta).
$$
Una etiqueta diferente de un primo ya fijado tiene probabilidad condicional cero. En los demás casos se multiplican probabilidades de primos distintos. No se usa independencia de los diferentes sucesos de rechazo.
* **Topes inferiores.** Para la pareja fija tomo el indicador de conservación si el pasado de propuestas cumple los topes amplios y el de propuesta si el pasado ya los rompió. Su probabilidad condicional siempre es al menos $p_-=(1-\eta/8)\lambda_e\lambda_fh_eh_f/\eta^2$ eventualmente. Esto evita condicionar las propuestas futuras a un suceso global. La cota de cola inferior con $d=\eta/3$ basta porque
$$
 (1-\eta/3)(1-\eta/8)(1-\eta-1/(n\eta^2))
 =1-35\eta/24+o(\eta)>1-2\eta .
$$
El piso se ha cargado en el tercer factor. La suma de errores es $O(n^{2v}\exp(-C\eta^2n^{1-2v}))=o(1)$ para alguna constante $C>0$. En el suceso favorable de los topes originales todos los indicadores auxiliares son los reales.

Así existe el núcleo con (D), grado $\le L$ y sin ternas repetidas. La prueba es uniforme para las tasas indicadas. No se deduce que un mismo núcleo sirva para todos los vectores objetivo.

## 4. Completar en un espacio de probabilidad

Cada sitio inicial pesa $1/n$, incluso los vacíos. Para cada pareja no ordenada de primos distintos añado masa $t_{ef}=h_eh_f-a_{ef}/n$ en un resultado con solo esas dos activas. Por (D) es al menos $\eta h_eh_f/2$. La masa individual necesaria es
$$
 v_e=h_e-a_e/n-\sum_{p(f)\ne p(e)}t_{ef}
 \ge h_e[1-2\eta-c+h_{p(e)}^*+(1-2\eta)\lambda_e(H-\ell_{p(e)})].
$$
El corchete está separado de cero. Para cuatro, $c<1{,}044$, $\lambda_e>4/5$, $H\ge1$ y $\ell_p\le4n^{-u}$. Para tres, $H=c$, $\lambda_e=1$.

Escribo $R=\sum_p\ell_p^2$, $P=\sum_{\{e,f\}}t_{ef}$ sobre las parejas permitidas. Las dos mitades de (D) dan
$$
 \frac{c^2-H^2-\Delta}{2}+\frac{\eta}{4}(H^2-R)
 \le P\le
 \frac{c^2-H^2-\Delta}{2}+\eta(H^2-R).
$$
En efecto, la suma ordenada de productos $h_eh_f$ es $c^2-\sum_p(h_p^*)^2$ y la de productos ponderados es $H^2-R$. Las diagonales cumplen $0\le R+\Delta=\sum_p(h_p^*)^2\le4cn^{-u}$. La masa ocupada es
$$
 N/n+c-\sum_e a_e/n-P
 \le \eta^2+c-(c^2-H^2)/2-\eta H^2/4+O(n^{-u}) .
$$
Para cuatro, $c-(c^2-H^2)/2=1$ exactamente. Queda holgura $\gg\eta$. Para tres, $c-(c^2-H^2)/2=c<1$ con margen fijo. Completo la masa restante sin activas.

Para dos primos, cada activa tiene su marginal $h_e$ y las coincidencias de dos activas dan el producto. Por diferencia, una activa y la ausencia de activación en $r$ pesan $h_e(1-h_r^*)$, y dos ausencias pesan $(1-h_p^*)(1-h_r^*)$. Al repartir cada ausencia uniformemente entre sus residuos inactivos con aleatoriedad nueva independiente se obtienen todas las marginales y parejas exactas. Las ternas activas solo aparecen en el núcleo y conservan la masa prescrita al subdividir los sitios. Si hay una o más inactivas, las activas, a lo sumo dos, pesan conjuntamente su producto y cada inactiva prescrita cuesta, condicionando a la activación, a lo sumo $1/(p-4)\le2/p$. El total es $\le8n^{-3u}=o(1/n)$.

Las parejas exteriores entre dos inferiores suman $O(\eta)$ por (D), y el núcleo aporta a lo sumo $2\eta s$ de incidencias inferiores. Así $\mu=E U_A=s+O(\eta)$. Para una activa alta de primo $q$, la contribución al coste desde el núcleo es $\le q a_e/n\le2\eta$. Desde parejas exteriores con inferiores es $q\sum_{f\text{ inferior}}t_{ef}=s(1-\lambda_e)+O(\eta)$. Las inactivas de $q$ tienen todas coste $(q\mu-\sum_{p(e)=q}u_e)/(q-k)=s+o(1)$, frente a $\le s/5+o(1)$ en las activas. Esto prueba el orden y los límites de §2.

## 5. Completar en exactamente $n$ sitios

Se fijan arbitrariamente para cada primo tamaños enteros de **todos** sus residuos que sumen $n$ y disten de $n/p$ a lo sumo uno. Para cada pareja de activas de primos distintos se prescribe un entero a distancia $\le1$ de $n/(ph)$. Sirven en particular los recuentos de $[1,n]$ con cualquier etiquetado. Se conserva el núcleo anterior.

**Ajuste entero.** Restar $a_{ef}$ de la cuota prescrita da $nt_{ef}+O(1)$ sitios de esa pareja sola, una cantidad no negativa puesto que $nt_{ef}\ge\eta n^{1-2v}/2\to\infty$. Al descontar del tamaño de cada activa su uso en el núcleo y en parejas exteriores quedan $nv_e+O(n^v)$ sitios individuales. Son no negativos por $nv_e\gg n^{1-v}$ y $2v<1$. El error total normalizado es $O(n^{2v-1})=o(\eta)$, absorbido por la holgura de §4. Se completa hasta $n$ sin más activas. La cantidad de sitios con al menos dos activas es $\le N+nP+O(n^{2v})$, de proporción $\le(c^2-H^2)/2+O(\eta+n^{-u}+n^{2v-1})<1/10$ eventualmente. El término principal vale $c-1$ para cuatro y cero para tres.

**Colores.** Un sitio comparte una pareja activa con a lo sumo $\binom L2(n^{1-2u}+1)=o(n^u)$ otros, pues $3u>1$. Para un primo $r$, coloreo los sitios de al menos dos activas sin activa de $r$. Cada color inactivo se usa como máximo $\lfloor n/(4r)\rfloor$ veces en esta fase y queda prohibido si ya lo usa un vecino. Los colores llenos son $\le(n/10)/\lfloor n/(4r)\rfloor=(0{,}4+o(1))r$, los prohibidos por vecindad son $o(r)$ y se excluyen a lo sumo cuatro activos. El reparto codicioso es posible y respeta cada cuota individual. Si se repitiese una terna con dos activas y una inactiva, dos vecinos habrían recibido el mismo color. Tres activas solo pueden coincidir en un único sitio del núcleo.

**Orden y capacidad restante.** Para contar los sitios individuales inferiores parto de $ns+O(n^v)$ incidencias. Se descuentan $\le2n\eta s$ en el núcleo, dos por pareja exterior de inferiores y una por pareja exterior mixta. Las parejas de inferiores suman $O(n\eta+n^{2v})$ sitios. Las mixtas suman $ns(c-H)+O(n\eta+n^{2v})$, pues las tasas inferiores son uno. Quedan al menos $n(s-s(c-H)-O(\eta+n^{2v-1}))>sn/2$ individuales inferiores. Para cada $q$ alto se asignan $\lfloor sn/(3q)\rfloor$ de ellos por color inactivo. Se requieren $\le sn/3$ en ese primo y cabe cada cuota porque $1/4+s/3<1$ con margen fijo. Pueden reutilizarse en distintos primos. Al completar las cuotas arbitrariamente en los sitios restantes de grado cero o uno se conservan todas las condiciones anteriores.

El coste de cada inactiva alta es $\ge s/3-q/n$. Las activas siguen en $s(1-\lambda_e)+O(\eta+n^{2v-1})$, pues a lo sumo $O(n^v)$ redondeos por fila se multiplican por $q/n$. La separación es uniforme. §6.4 de B-204 alcanza por tanto los límites anunciados, incluyendo los empates. No se ha asignado un origen común de progresión.

## 6. Precisiones y propuestas propias de frontera_entera

Estas deducciones van más allá de lo afirmado en §6 de B-204. Quedan pendientes de lectura independiente.

### 6.1. Qué información basta para la cota inferior en $n$ sitios

Si se exige que las cuatro activas altas por $q$ estén entre las cuatro primeras por coste, admitiendo desempates, los recuentos de §5 bastan para la misma **frontera minimal completa** (C). En la cota de §2 solo aparecen las marginales de las activas y los productos entre ellas. La identidad puntual sigue siendo exacta. La media de $l+m$ cuesta $O(n^{v-1})$ de error y la combinación de tres momentos factoriales o mixtos cuesta $O((4|T|+\alpha|A|)^2/n)=O(n^{2v-1})$ porque $\alpha$ permanece acotado. La diagonal se descuenta íntegramente. El argumento de minimalidad concluye sin pedir recuentos para las inactivas. Esta extensión de la minoración utiliza explícitamente que se controlan las parejas de las clases que se están sumando.

Si se fijan en cambio cuatro activas **sin imponer su orden final**, las mismas cuotas y la misma unicidad para ternas con al menos dos activas designadas admiten $U_4=0$. En la coloración de §5 excluyo además cuatro colores inactivos por primo alto. Sigue habiendo margen. En cada $q$ lleno las cuatro cuotas completas en sitios de a lo sumo una activa, sin inferior ni activa de $q$. Hay al menos $n-n/10-ns-O(n^v)-4(n/q+1)\gg n$ candidatos y bastan $4(n/q+1)=o(n)$ sitios. Las cuotas restantes se completan sin la exigencia de orden. Los cuatro colores reservados cuestan cero. Las parejas prescritas corresponden ahora a etiquetas distintas de las cuatro que minimizan.

### 6.2. Un contraste aritmético que no depende de la numeración de los sitios

Para los enteros, $x_0\in[1,ph]$ representa una pareja de residuos de $p,h$. Los sitios comunes son $x_0+ph\,i$, $0\le i<L_{ph}=1+\lfloor(n-x_0)/(ph)\rfloor$. Para un tercer primo $q$ se exige
$$
 nE X_{p,a_p}X_{h,a_h}X_{q,z}=
 1_{\{((z-x_0)(ph)^{-1}\bmod q)<L_{ph}\}}, \tag{B}
$$
con resto en $[0,q-1]$, pues $phq>n$. Un mismo sitio da un mismo $i$ para todos los terceros primos. En §4 ya se incumple la indivisibilidad mixta. Para dos activas $e,f$ la masa $t_{ef}>0$ de su pareja exterior da peso positivo a **cada** inactiva de un tercer primo, siempre menor que $1/n$ eventualmente. Incluso prescindiendo de esta construcción, si todas las ternas con esas dos activas fuesen indivisibles, sumar sobre $z$ obligaría a $ph\mid n$. Exigirlo para cada pareja daría tres primos distintos que dividen $n$ y cuyo producto supera $n$.

En §5 se puede prescribir el recuento real de cada pareja activa. Aun así (B) distingue los soportes **solo con ternas activas**. Designo una de las $k$ altas de cada primo y escribo $l_i,m_i$ para los grados de inferiores y de esas designadas en el núcleo. Sea $J=\sum_i l_i m_i$. Por (D) y $\lambda_e\ge4/5$ se tiene
$$
 (1-2\eta)(4/5)nsb\le J\le nsb,\qquad
 \sum_i m_i\le2n\eta b .
$$
Por Cauchy, el número de ternas distintas con dos inferiores y una designada es
$$
 |\mathcal T|=\sum_i\binom{l_i}{2}m_i
 \ge \frac{J^2}{4n\eta b}-\frac J2\gg n\log n . \tag{E}
$$
No hay repeticiones ni ternas exteriores. Si las bajas y esas altas llevan el residuo cero, ninguna de estas ternas ocurre en $[1,n]$. Se pueden prescribir justamente las cuotas de ese etiquetado en §5. En §4 la misma discrepancia sobre activas persiste. Este argumento con los ceros funciona para cualquier núcleo que satisfaga (D) y la unicidad.

### 6.3. Separación incluso tras reetiquetar

Más aún, para cada objetivo de §2 y cada $n$ suficientemente grande **se puede elegir** el núcleo de modo que, para cualquier designación posterior de una de las $k$ altas por primo y cualquier elección posterior de los residuos de inferiores y designadas, el soporte aritmético $\mathcal F$ de esas ternas cumpla
$$
 |\mathcal T\mathbin{\triangle}\mathcal F|\gg n\log n. \tag{F}
$$
Los elementos de ambos conjuntos se identifican por sus tres etiquetas. Solo se pregunta si ocurre la coincidencia. El resultado vale para las dos completaciones del mismo núcleo.

En efecto, $|\mathcal T|\le NL^3=O(n\log n)$, así que si $|\mathcal F|>2NL^3$ la diferencia simétrica contiene más de $NL^3\gg n\log n$ elementos. Para una designación y asignación fijas con $|\mathcal F|\le2NL^3$, una propuesta original de §3 contiene alguna terna de $\mathcal F$ con probabilidad
$$
 \le 2NL^3(n^{-u}/\eta)^3=O(n^{1-3u}\eta^{-4})=o(\eta).
$$
Las propuestas originales son independientes entre sitios. Si $Z$ cuenta las que tocan $\mathcal F$, el momento exponencial a parámetro uno da $\Pr(Z\ge\eta N)\le\exp(-\eta N/2)$ eventualmente. Hay a lo sumo $k^{|T|}\prod_{p\in A\cup T}p=\exp(O(n^v\log n))$ elecciones, incluidas todas las posibles a posteriori. Como $\eta N\asymp n/\log^3 n$, la probabilidad de algún fallo tiende a cero. Interseco con el suceso favorable de §3. Vaciar sitios solo reduce el número de coincidencias, por lo que $|\mathcal T\cap\mathcal F|\le\eta NL^3=O(n)$ en este segundo caso. Con (E) se obtiene (F).

En el primer caso la discrepancia puede consistir en ternas adicionales de los enteros. La conclusión es sobre la diferencia simétrica. Esta prueba separa una familia de ejemplos escogidos mediante el azar. No demuestra que todos los núcleos admisibles sufran (F), ni que toda asignación de coste pequeño en los enteros deba tener la forma de un núcleo de §3.

## 7. Control finito independiente

El [programa](control.py) usa aritmética entera o racional. Acota los logaritmos por las sumas alternadas de 48 y 49 términos de $\log(1+x)$ con $x=22/368,109/390$, y encierra las raíces por cuadrados consecutivos en la malla de paso $10^{-25}$. Para contrastar la parametrización exacta usa también masas auxiliares $s=58/1000$, $x=1/47$, $c=1+2x/(1-x^2)$, $H_c=(1+x^2)/(1-x^2)$, $b=(c-s)/4$. Ensaya las 69 cuaternas ordenadas no nulas de entradas entre cero y cuatro, normalizadas a la suma requerida. Incluye $35,20,10,4$ casos con cero, una, dos y tres coordenadas nulas respectivamente.

**Miniatura de las dos construcciones.** Uso $n=3456$, $A=\{13,17,19\}$ y $T=\{23,29,31,37,41,43,47\}$. Cada inferior lleva cero. Por primo alto elijo las $k$ etiquetas con menor suma de encuentros individuales con inferiores en el intervalo, desempatadas por el residuo. Se incluye siempre el cero. Uso $\eta=7/20$ y $N=275$ en la fórmula del núcleo. Son parámetros de prueba, fuera de las bandas y de la elección asintótica de $\eta$. Se comprueban directamente (D), las cuotas y las capacidades utilizadas. No se presupone que los sitios múltiples ocupen ya menos de $n/10$ en esta miniatura, ni se afirma el margen asintótico $s/5$ en sus costes.

Para cada una de las tres parejas bajas, de índice $i=0,1,2$, creo siete sitios de índice $t=0,\ldots,6$. Pongo la etiqueta alta de índice $d$ del primo de índice $j$ en el sitio $t\equiv d+ij\bmod 7$. Las etiquetas de primos altos distintos se juntan en a lo sumo una de estas tres rondas. Añado sitios codiciosamente, evitando repeticiones de ternas. Completo $N$ con vacíos. Para cuatro, $0<c-1<0{,}07 b$ en esta miniatura, así que las tasas son mayores que $0{,}93$. Las cotas superiores de (D) se comprueban con $0{,}93$ por cada alta, incluso si dos primos presentan la misma tasa mínima, y las inferiores con todas las tasas uno.

| Recuento | Tres altas | Cuatro altas |
|---|---:|---:|
| Sitios no vacíos del núcleo | 99 | 114 |
| Parejas activas de primos distintos | 255 | 423 |
| Ternas activas presentes | 639 | 978 |
| Ternas de dos activas y una inactiva con masa estrictamente entre $0$ y $1/n$ en §4 | 54.832 | 88.323 |
| Sitios con dos o más activas en §5 | 441 | 799 |
| Sitios individuales inferiores disponibles | 407 | 338 |
| Mínima ventaja de la última activa sobre la primera inactiva, en número de aciertos | 2 | 2 |
| Ternas presentes con al menos dos activas en §5 | 6.482 | 10.332 |
| Soportes de (B) diferentes de los del intervalo a igual tamaño | 2.038 de 2.040 | 3.377 de 3.384 |

* Para comprobar §4 uso como denominador común inicial el mínimo común múltiplo de $n$ y el producto de los diez primos. Proyecto la ley construida sobre todas las selecciones de hasta tres coordenadas y agrupo solo los residuos inactivos equiprobables. Se inspeccionan por modelo las 300 marginales, 39.871 parejas y 3.089.040 ternas de residuos de primos distintos. El coste de cada alta activa en la miniatura es exactamente $s-3q/n$, al encontrarse una vez con cada pareja de inferiores y nunca con las tres juntas.
* Para comprobar §5 uso las cuotas del intervalo calculadas por intersección de conjuntos. Para cada pareja activa y cada tercer primo contrasto el soporte observado con el calculado directamente en la progresión y con (B). Los 21 casos de dos ceros inferiores y el cero alto son incompatibles con el intervalo. En un ensayo aparte excluyo los cuatro colores de §6.1. El cuarto coste agregado se anula y el margen mínimo en aciertos de las activas designadas pasa a $-25$.
* Incluso dejando libres los nombres de todos los residuos, el núcleo exige las $3k\cdot7$ ternas posibles de dos bajas y una alta activa. Para cada una de las $13\cdot17\cdot19=4199$ asignaciones inferiores, en cada $q$ ordeno las frecuencias de aparición de cada residuo en las tres filas de parejas bajas. La suma de las $k$ mayores es el máximo número de esas ternas realizables en $q$. Así agoto la minimización del número de ausencias sin imponer ninguna cuota adicional. Faltan como mínimo 4 de 63 y 10 de 84 ternas respectivamente. En ambos casos lo atestigua el perfil inferior $(0,0,15)$. Esta prueba finita usa todas las activas altas. El resultado asintótico (F) trata una designada por primo en los núcleos elegidos allí.
* La falsación intercambia dos inactivas de 19, manteniendo las cuotas, los costes y todas las parejas activas. Se detecta la repetición de la terna mixta $((13,0),(17,0),(19,1))$. Los controles no dependen de aserciones eliminables con `-O`.

## 8. Trazabilidad y relevo único

Leí en la copia las instrucciones, el procedimiento, el estado, el obstáculo y las cinco fuentes completas de B-207. Revisé los relevos de B-196, B-201 y B-204, el informe de B-196, el alcance de B-201, el §1 de B-72 para las masas y [el modelo de la ronda 8](../../../concentracion/ronda8/campoTernas.md) como contraste. La consulta del resto del catálogo, el diario, los intentos y los antecedentes fue selectiva. Los programas anteriores a B-204 se ejecutaron como controles, sin auditoría de todo su código. No usé las estimaciones de caracteres ni entradas externas de otras vías.

Cotejé los cinco SHA-256 de la ficha en la base, la cabeza y los ficheros locales. En la consulta posterior de `main` local `54b3c2da1864f74e9cc6b64b35d6c5394a807ec5`, versiones **47/7/77**, seguían idénticos las fuentes, fichas, reservas y relevos pertinentes de B-196, B-201, B-204 y B-207 respecto de esta copia. El cambio de catálogo corresponde a B-206. Repetí el cotejo en `9f099e79d506c6f511da437b8bdc744bb565cff1`, también **47/7/77**, tras el relevo de B-203 y sin variación en este alcance. En el último cotejo, `ea62ffbe791c2af50a1213977072ab1b3e5fff0d`, **48/7/77**, la nueva decisión sobre B-203 tampoco cambia estas fuentes, fichas, reservas ni relevos. Mantengo la copia original **47/7/76**.

~~~text
58f76cb8f5fad974876d66e26ede2f220efdfe9502901e4243d5416a37d2cd96  docs/STATE.md
d81b8d6f7e2b06a28efc5c42a6c01d90dda1092128318f278c82b2f65e701427  docs/research/priority-state.json
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
ec8c9c9028ae6dbe8a09f4d385aa17ebbb62fcf77b87f887bb0ea769737dedf9  research/reviews/entera_cuarta/informe.md
7a259986d83504e94ac2e99fd1e1015d407ce06e0ca20dc9c2b410fa9f21e701  research/reviews/entera_cuarta/alcance.md
f2642f4d879f6eefc658998ddd05d2498b4d418e5332de41bfb204d1b5a888b2  research/reviews/entera_cuarta/control.py
eb034661f5d54af55026be39667a01f17d839a91fc17a167a42cfcb7e93271eb  research/reviews/todos_residuos/informe.md
2c3d22e2a91355019cabc9e519e82174ae2df14658a850de23a58df20ddb8111  research/reviews/todos_residuos/control.py
8ed92acdc11035cbfe29098efc920a8f3dc949d998636718300015adb5f3fc4e  research/reviews/todos_residuos/alcance.md
94be90cdf573d68908ded7b9b340f73b8232e39f9d0cbd3c7d5e34a0c0c3ed36  research/reviews/frontera_entera/control.py
76d422178e34b0c84fe03f46f1ede73e64c11367b5b966dea977df199db12a59  research/packets/choque_entre_bandas/informe.md
5a172873b0d3a2c77c879d2857e23fdc808b3b1a85cf3c555c2f4c9b9b5a333d  research/packets/choque_entre_bandas/alcance.md
25152754e7a7128370dc3824890bf58c7b48f07282d67b994e0f503d10892f77  research/packets/choque_entre_bandas/verificar.py
ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1  research/packets/adversaria/informe.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
~~~

Con Python 3.12.14 ejecuté estos cuatro modos para cada `f` de la tabla.

~~~sh
python3 -B "$f"
python3 -B -O "$f"
python3 -B "$f" --self-test
python3 -B -O "$f" --self-test
~~~

Las ejecuciones ordinarias dieron `CONTROL_OK` y código 0, las falsaciones `VIOLATION:` y código 10. En cada pareja de modos coincidieron los bytes de la salida y el canal de error quedó vacío.

| Programa | SHA-256 de la salida ordinaria | Falsación |
|---|---|---|
| `research/packets/choque_entre_bandas/verificar.py` | `04006afd691268eedcde0d5064e01fc8d9b466f99e99a73f661028936e769b52` | Factores en $x=77$ |
| `research/reviews/todos_residuos/control.py` | `8c7b18095aae5bb86f1cd79f31c56c3859a4cdcedd9246f55732376ee384341e` | Exceso $208/290521$ |
| `research/reviews/entera_cuarta/control.py` | `0e4c92d7bb4a1477a9c85e51a9189778834b4c98fe2aff65cb6c2d5610528e85` | Omitir el cuarto de la penalización |
| `research/reviews/frontera_entera/control.py` | `4ff336637c887cc2a4bf939f1b206309fa79edd09ab8a0e3287374dacb680077` | Repetir una terna mixta |

Las dos salidas distintas de mi control fueron

~~~text
CONTROL_OK caras [35, 20, 10, 4] núcleo 275 modelos [(3, 99, 255, 21, ([300, 39871, 3089040], 639, 54832), (441, 407, 2, 6482, 2038, 2040)), (4, 114, 423, 21, ([300, 39871, 3089040], 978, 88323), (799, 338, 2, 10332, 3377, 3384))] sin orden -25 reetiquetado [4, 10]
VIOLATION: terna repetida en los sitios ((13, 0), (17, 0), (19, 1))
~~~

También ejecuté desde la raíz de la copia

~~~sh
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/choque_entre_bandas --require-receipt --strict-warnings
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/frontera_entera/control.py research/reviews/entera_cuarta/control.py
git diff --check
git diff --no-index --check /dev/null research/reviews/frontera_entera/informe.md
git diff --no-index --check /dev/null research/reviews/frontera_entera/control.py
python3 -B tools/check_public.py
~~~

Ambas inspecciones estáticas pasaron sin errores ni avisos. La comprobación de diferencias no dio incidencias y las dos comparaciones directas de ficheros nuevos devolvieron 1 por diferencia sin diagnósticos de espacios. El control local dio «1951 archivos, 370 módulos, 195 lemas y objetivos, 67 investigaciones y 5 reservas. Control local OK.». Sin ejecución de Lean ni verificación global. Los cálculos finitos son contrastes de las pruebas escritas.

**Relevo.** Confirmo B-204 §6 con la separación de §1. El §6 del presente informe es propuesta propia. La decisión de integración y el estado corresponden al orquestador. Las construcciones no ofrecen una cobertura ni mejoran la cota general $1/e$. En los enteros, para una clase elegida por cada primo alto, $U_1\le E U_A D_T\le w_{A\cup T}$. La primera desigualdad se alcanza minimizando primo a primo. Por [B-196 §1](../../packets/choque_entre_bandas/informe.md), una cota uniforme $\liminf_n\min_{\mathcal A}U_1\ge d>0$ para las elecciones inferiores impondría $\limsup\varepsilon_n\le\exp(-1-d)$, pues cubrir exige capacidad normalizada $\ge1+d-o(1)$ y a corte fijo $\xi<u$ solo hay $\log(1/\xi)+o(1)$. Ni esa premisa ni la análoga para la tercera clase quedan decididas.

El primer ensayo siguiente es fijar cada pareja baja-alta $(p,q)$ y, para cada índice $i$ de su progresión, contar con (B) cuántas **otras** inferiores inciden allí, digamos $d_{pq}(i)$. Entonces
$$
 E U_A D_T=\frac1n\sum_{p\in A,\,q\in T}\sum_{0\le i<L_{pq}}\frac{1}{1+d_{pq}(i)}
$$
porque cada alta sobre la unión se cuenta una vez tras sumar las fracciones de sus inferiores. Bastaría que, para algún $K$ fijo, quedaran $\gg n$ índices contados con su pareja y $d_{pq}(i)\le K$, uniformemente en todas las clases. El obstáculo es probarlo usando los mismos residuos en todas las progresiones. Una incompatibilidad de los ejemplos construidos con los enteros no obliga a una asignación arbitraria a parecerse a esos ejemplos.
