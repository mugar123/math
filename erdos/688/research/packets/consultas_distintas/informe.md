# B-287 · Intersecciones de listas en consultas distintas

Codex, producción `consultas_distintas`, lote 156, rama `r20/consultas_distintas`, 27 de diciembre de 2026 UTC. Base de reserva `3caa18222837437b1a9e79ad2f6a1908fb29468f`, copia `721183c4db087b5129e940e15d674a699cdb3d02`, versiones 102/13/202, clave `f29d6679723acb470a5e9b881da67897f0f616e1afaba5172db377925b7a3f67`. Prueba escrita de autor.

**Pregunta y primer ensayo.** En las bandas completas $S,Q$ de [B-284](../ley_opciones/informe.md), una clase por primo, busco excluir una sucesión de elecciones con exceso normalizado tendente a cero. Empecé por el último ensayo del §5 para $j=1$ y $j=2$. En el segundo momento en $p$ del número de consultas que admiten la clase trasladada, hay que descontar primero los sitios idénticos y luego los compañeros repetidos. Las pruebas de fallo incluyen consultas unitarias, un centro común y la comparación con las listas adelgazadas de B-280. El objetivo es una pérdida fija sobre $1/e$ o localizar con prueba el primer paso que falla.

**Resultados.** Hay dos formas de tratar el precio de los sitios repetidos.

* En §§1–3, para una clase por consulta alta, el momento cuadrático **centrado** de unas listas normalizadas queda acotado por $(1-s_Q)/s_Q+o(1)$. Las etiquetas de $Q$ se leen al consultar. Con una palabra compartida se puede descontar el ruido, incluida la dependencia por un compañero común. Los sumandos que emparejan dos veces el mismo sitio o tienen cualquier etiqueta común en los dos sitios cuestan $o(1)$ en el momento corregido. Una banda baja auxiliar reduce la masa total de opciones a $1-s_Q$ menos la masa de dicha banda, salvo $o(1)$. En §4 muestro un fallo de la suma **sin centrar** sobre todos los residuos para palabras arbitrarias, incluso con sitios y compañeros distintos.
* En §§5–7, bajo casi cobertura en el corte crítico, basta leer **solo la palabra**, que no contiene clases de la franja interrogada $(0{,}368,0{,}499]$ en exponentes. A coste $n^{0{,}052+o(1)}$ bits y tiempo polinómico por palabra, para más del $2{,}73\,\%$ de esa masa recíproca quedan **una o dos** candidatas incluyendo la verdadera. A coste $n^{0{,}25+o(1)}$ queda **solo la verdadera** en más del $5{,}96\,\%$. Se puede recuperar la propia clase en toda la franja salvo masa $o(1)$ con $o(n^{0{,}499}/(\log n)^k)$ bits para cada $k$ fijo. La novedad frente a [B-190](../recuperacion/alcance.md) es eliminar candidatas mediante las consultas altas y garantizar la recuperación de clases de la entrada. Véanse §6.1 para el alcance por cardinal y §7 para la comparación con trabajos anteriores.

Ninguna afirmación exige un catálogo ni una cota sobre centros. **Falta el margen fijo.** Identificar una clase necesaria en una entrada hipotética no la excluye.

## 1. Bandas y cuantificadores

Escribo $I=[1,n]\cap\mathbb Z$, $E$ para media en $I$, $\ell=\log n$, $s_F=\sum_{p\in F}1/p$, $C_{p,z}=\{x\in I:x\equiv z\bmod p\}$, $X_{p,z}=1_{C_{p,z}}$, $T_p f(z)=pE X_{p,z} f$. Con una clase $a_p$ por primo omito el residuo en $C_p,X_p$. Pongo $D_F=\sum_{p\in F}X_p$, $U_F=1_{D_F>0}$ y $w_F=E(D_F-U_F)$. Las probabilidades y esperanzas del muestreo se denotan por $\Pr,\mathbf E$.

Uso $s_{(n^r,n^t]}=\log(t/r)+O(1/\ell)$ para exponentes separados de cero, incluyendo los que varían con $n$. Los primos de $(m,2m]$ dividen $\binom{2m}m\le4^m$. La suma por escalas da $\sum_{p\le x}\log p\ll x$ y, separando en $\sqrt x$, $\pi(x)\ll x/\log x$. En la cuenta de $\log(\lfloor x\rfloor!)=x\log x+O(x)$ las potencias de orden $\ge2$ cuestan $O(x\sum_{j\ge2}\log(j)/j^2)=O(x)$, y los suelos de los primos cuestan $O(x)$. Queda $\sum_{p\le x}\log(p)/p=\log x+O(1)$ y se aplica sumación parcial. También $\pi(x)\gg x/\log x$, pues $\binom{2m}m\ge4^m/(2m+1)$ y la contribución logarítmica de cada primo es $\le\log(2m)$ por la fórmula de los suelos.

En §§2–4 fijo las franjas completas
$$
 S=(n^u,n^v],\quad u=0{,}368,\quad v=0{,}369,\qquad
 Q=(n^a,n^b],\quad a=0{,}501,\quad b=0{,}502.
$$
Los intervalos de primos son abiertos a izquierda. Fijo **antes del sorteo** una clase cualquiera en cada $q\in Q$, $\sigma=s_Q$, $D=D_Q$. Para $j=1$ o $2$ tomo
$$
 \beta=\ell^2 n^{-(1-v-b)/j},\qquad L=n^{0{,}064},
 \qquad j+1\le m\le L.
$$
$m$ es entero y puede crecer. Para la aplicación con pérdida $w\to0$ tomo $m\to\infty$ con $mw=o(1)$, por ejemplo $m=\lceil\rho^{-9}\rceil$ y $\rho=\max(w^{1/11},\ell^{-1/100})$. Elijo las etiquetas de una palabra $T$ independientemente con probabilidad $\beta$, sin cambiar sus clases. Con probabilidad $1-o(1)$, $|T|\sim\beta |Q|$ y $s_T\sim\beta\sigma$, por las varianzas de las sumas independientes, la de la masa a lo sumo $\beta n^{-a}\sigma$. Las longitudes son $n^{0{,}373+o(1)}$ y $n^{0{,}4375+o(1)}$. Las dos afirmaciones pueden usar palabras distintas. Frente a B-284 (13) cambia $\max F$ por $n^b$ y se conserva la masa positiva de toda la banda en vez del prefijo de masa decreciente.

**Vínculo con el problema.** Si no hay margen fijo bajo $1/e$, por la cota de capacidad hay una sucesión de coberturas con cortes $c_n\to1/e$. Al permitir $h=o(n)$ huecos sigue siendo necesario $w_{\rm total}=o(1)$ pues la suma de las longitudes dividida por $n$ es $-\log c_n+o(1)$ y es $1-h/n+w_{\rm total}$. Basta excluir esas sucesiones. Más directamente, una cota $w_{S\cup Q}\ge\eta>0$ para toda elección y todo $n$ grande dejaría al menos $(\eta/2-o(1))n$ huecos en el corte $\exp(-1-\eta/2)$, pues contiene ambas bandas y la pérdida es monótona. Esto daría $\limsup\varepsilon_n\le\exp(-1-\eta/2)$.

## 2. Qué queda del segundo momento al retirar sitios y compañeros repetidos

En la consulta $q$, para $x\in C_q$ escribo $d=D(x)$ y $k_q(x)=D_T(x)-1_{q\in T}$. El sitio está en la lista de visitas exactas $Y_q$ si $k_q(x)=j$. La prueba para un residuo $z$ de $p$ usa $x\equiv z\bmod p$, equivalente a examinar $y=(x-a_q)/q$ en la clase $(z-a_q)q^{-1}$ de $p$. El mismo $z$ debe valer en las distintas consultas. Defino
$$
 \pi_d=\binom{d-1}j\beta^j(1-\beta)^{d-1-j}\quad(d\ge m),\qquad
 N_q(x)=
 \begin{cases}
 0& x\notin C_q\ \text{o}\ d<m,\\
 1_{Y_q}(x)/\pi_d& x\in C_q,\ m\le d\le L,\\
 1& x\in C_q,\ d>L .
 \end{cases}                                                     \tag{1}
$$
La última línea **regala el sitio** en la prueba de admisión, incluso sin visita. No afirmo el momento de la versión con pesos $1/\pi_d$ sin límite de grado. La lectura de $d$ usa las consultas completas, sin consultar $S$. En particular es lícito formar $d$ por conteo de los sitios iguales de todas las filas presentadas. Sea
$$
 N=\sum_q N_q,\quad B=D1_{D<m},\quad
 R_p(z)=\frac{T_p N(z)}\sigma,\qquad
 Z_p(z)=1+\frac{T_p(N-D)(z)}\sigma .
$$
$R_p$ es la media en $q$ con pesos $1/(q\sigma)$ de $(pq/n)\sum_{C_{p,z}}N_q$. $Z_p$ descuenta en cada prueba el redondeo exacto de la fila. El resto chino da $|Z_p-R_p|\ll n^{v+b-1}/\sigma$ uniformemente. Este error puntual por sí solo no controla una suma sobre todos los residuos. Para una tabla $A_p(z)$ denoto por $\overline A_p$ su media en los $p$ residuos y defino
$$
 \mathcal M(A)=\sum_{p\in S}\frac1p\sum_{z\bmod p}|A_p(z)-\overline A_p|^2 .
$$

**Teorema.** Si $mw_Q=o(1)$, con probabilidad $1-o(1)$ se tiene
$$
 \mathcal M(R)=\mathcal M(Z)+o(1)
 =\sigma^{-2}\sum_{p\in S}\frac1p\sum_z |T_p B(z)-EB|^2+o(1)
 \le \frac{1-\sigma}\sigma+o(1).                                  \tag{2}
$$
Además $\overline R_p,\overline Z_p=o(1)$ uniformemente. En la expansión de $\sigma^2\mathcal M(Z)$ puede restringirse a **sitios distintos que no comparten ninguna etiqueta de $Q$**, con error absoluto $o(1)$ en la suma. En particular las consultas y todos los compañeros que aparecen en los dos sitios son distintos entre los dos grupos. Para esta retirada ni siquiera hace falta $mw_Q=o(1)$.

### 2.1. Diagonal y covarianza

Escribo $F=N-D1_{D\ge m}$, de media de sorteo cero en cada sitio. Solo fluctúa si $m\le d\le L$. Por $\beta L=o(1)$, $\pi_d\gg_j(\beta d)^j$ allí y
$$
 \mathbf E F(x)^2\le\mathbf E N(x)^2\le d^2/\pi_d\ll_j \beta^{-j} d. \tag{3}
$$
Se aplica Cauchy a los $d$ sumandos, de segundo momento $1/\pi_d$ cada uno. Si $x\ne y$, sus familias de etiquetas son disjuntas o comparten un solo $r$, porque dos primos altos distintos tienen producto $>n$. En el segundo caso, condicionando a $\xi_r=1_{r\in T}$ hay independencia entre los dos sitios. En $x$ con $m\le d\le L$,
$$
 \mathbf E(F(x)(\xi_r-\beta))=j-(d-1)\beta .
$$
En efecto, la consulta $r$ omite su propia moneda. En cada una de las otras $d-1$ consultas, dados los $j$ aciertos, la probabilidad condicional de incluir $r$ es $j/(d-1)$. Las esperanzas centradas condicionadas a una sola variable binaria son múltiplos de $\xi_r-\beta$. Así, cuando ambos grados están dentro del corte,
$$
 \mathbf E F(x)F(y)=
 \frac{[j-(D(x)-1)\beta][j-(D(y)-1)\beta]}{\beta(1-\beta)}.         \tag{4}
$$
Si un sitio no fluctúa o las familias son disjuntas, la covarianza es cero.

En el cuadrado de $T_p F$ sin centrar, la diagonal $x=y$ cuesta por (3) a lo sumo $O(\beta^{-j} n^{2v-1})$ tras sumar sobre $p,z$ con peso $1/p$, pues $ED=O(1)$. Para $x\in C_r$, hay a lo sumo $2n/(pr)$ sitios $y\ne x$ en $C_r$ con $p\mid x-y$, contando los dos sentidos del paso $pr$. Luego
$$
 \mathbf E\sum_{p\in S}\frac1p\sum_z|T_p F(z)|^2
 \ll \beta^{-j} n^{2v-1}+\beta^{-1} n^{v-a}=o(1),                 \tag{5}
$$
pues $\sum_r |C_r|/(nr)\ll n^{-a}$. Los exponentes son $-0{,}133$ y a lo sumo $-0{,}003$. También $\mathbf E|EF|^2=o(1)$ por Cauchy en los residuos de cualquier $p$. Así $\overline Z_p=1-EB/\sigma+o(1)$ y $\overline R_p$ difiere en $o(1)$. Para $D\ge m\ge2$, $D\le2(D-1)$, de modo que $EB=\sigma+O(w_Q+n^{b-1})$.

Hay una retirada más fuerte que la de la covarianza. Pongo $f_q=N_q-X_q$ y $A(x)=\sum_q |f_q(x)|$. El término exacto de $\sigma^2\mathcal M(Z)$ es
$$
 \frac1{n^2}\sum_{p\in S}\sum_{x,y\in I}
 (p1_{p\mid x-y}-1)\sum_{q,q'\in Q} f_q(x)f_{q'}(y).               \tag{6}
$$
Por (1), $A=0$ en $D>L$ y $A\le N+D$ en el resto. Así $\mathbf E A^2\ll (\beta^{-j}+L)D$. Para $x\ne y$ que comparten $r$, por (4),
$\mathbf E A(x)A(y)\ll L^2+\beta^{-1}$. Aplicando el recuento anterior y, para el $1$ del núcleo, $\sum_r |C_r|^2/n^2\ll n^{-a}$, el coste esperado **con valores absolutos antes de sumar las etiquetas** de retirar esos dos tipos de términos es
$$
 \ll n^{2v-1}(\beta^{-j}+L)+n^{v-a}(L^2+\beta^{-1})=o(1).
$$
En particular $v-a+2\cdot0{,}064=-0{,}004$. Markov prueba la afirmación probabilística. En (6) queda un núcleo con signo. Eliminar el $-1$ y sumar solo las divisibilidades cambiaría la escala.

### 2.2. Proyección y redondeos

Para frecuencias separadas por $\Delta$ en el círculo y $M$ enteros consecutivos, las filas de la matriz de Gram de los caracteres normalizados tienen suma fuera de la diagonal $\ll \log(2n)/(M\Delta)$ si hay a lo sumo $n^{O(1)}$ frecuencias. Se ordenan por distancia a la de la fila y se suma la cota $1/(2M\|\theta-\theta'\|)$ de la serie geométrica. Por Cauchy ponderada, una matriz con sumas absolutas por fila y columna acotadas por $A,C$ tiene norma $\le\sqrt{AC}$. La matriz de análisis y su adjunta tienen la misma norma por dualidad. Para $M=n$, las frecuencias $h/p$, $0<h<p,\ p\in S$, se separan por $n^{-2v}$. Parseval en cada clase y la cota de Gram dan
$$
 \sum_{p\in S}\frac1p\sum_z |T_p B(z)-EB|^2
 \le (1+o(1))E|B-EB|^2.                                          \tag{7}
$$
En efecto la izquierda es la suma de cuadrados de los coeficientes $E B(x)e^{-2\pi i h x/p}$, y para aplicar el centrado del lado derecho se agrega la frecuencia cero a la familia, se usa la cota para $B$ y se resta $|EB|^2$. Aquí $E B^2=EB+O(mw_Q)=\sigma+o(1)$ porque $D(D-1)\le m(D-1)$ en $1\le D<m$. Junto con (5) y Markov, esto prueba la segunda igualdad y la desigualdad de (2).

Para la primera igualdad, se desarrolla $D-\sigma$ en las frecuencias $k/q$, $0<k<q$, con suma de cuadrados de coeficientes $\le\sigma$. La matriz de productos con $h/p$ tiene sumas absolutas por fila y columna
$$
 \ll n^{v+b-1}+n^{2b-1}\ell,\qquad
 \ll n^{v+b-1}+n^{2v-1}\ell
$$
respectivamente. Se cobra el primer vecino usando $1/(pq)\ge n^{-v-b}$ y los demás como antes por separación dentro de cada familia. El producto es $o(1)$ porque $v+3b<2$. El término constante $\sigma$ proyectado fuera de cero también cuesta $o(1)$ por la fila de Gram de cero. Esto da $\mathcal M(R-Z)=o(1)$ y concluye (2). El argumento para $Z$ no requiere este último paso.


## 3. Admisión de una misma clase y separación de bandas

Si $w_{S\cup Q}=w\to0$, $mw=o(1)$, la media ponderada de $T_p B(a_p)$ sobre las clases propias es
$$
 \sum_{p\in S}\frac1p T_p B(a_p)=E D_S B\le m E D_S U_Q\le mw.
$$
En cada sitio con un acierto alto el exceso conjunto cubre todas las incidencias de $S$. Por (5) y el resto chino, para los mismos sorteos, $R_p(a_p)\ge 1-o(1)$ salvo masa $o(1)$ de $p$. Por tanto, para tolerancia $\epsilon\to0$ suficientemente lenta, las listas
$$
 \mathcal L_p=\{z:R_p(z)\ge 1-\epsilon\},\qquad
 \sum_{p\in S}\frac{|\mathcal L_p|}p\le \frac{1-\sigma}\sigma+o(1)    \tag{8}
$$
contienen las propias salvo esa excepción. La cota se sigue de (2) porque en cada clase de la lista la diferencia con su media es al menos $1-o(1)$. Para $\epsilon$ fija en $(0,1)$ se divide el término principal por $(1-\epsilon)^2$. El test se construye con los datos altos, sin saber las clases de $S$.

La misma palabra da una afirmación por consultas, previa al promedio en (8). Para todo $p,q,z$, con probabilidad conjunta $1-o(1)$,
$$
 \frac{pq}n\sum_{x\in C_{p,z}}N_q(x)
 =\frac{pq}n\#\{x\in C_{p,z}\cap C_q:D(x)\ge m\}+o(1).             \tag{9}
$$
Fijada una fila $q$, las monedas ajenas que intervienen en dos sitios suyos distintos son disjuntas por $qr>n$. Cada sumando normalizado es independiente de los demás y está entre $0$ y $O(pq/(n\beta^j))=O(\ell^{-2j})$. La suma de sus medias es $\le1+pq/n$. Para independientes en $[0,M]$ y media de la suma $b_0$, las colas de desviación $x>0$ están acotadas cada una por
$$
 \exp\left(-\frac{x^2}{4M(b_0+x)}\right).                         \tag{10}
$$
En efecto $e^t\le1+t+t^2$ para $|t|\le1$, y el segundo momento de cada variable es a lo sumo $M$ veces su media. Se multiplican las cotas exponenciales y se usa Markov con los parámetros $\pm x/(2M(b_0+x))$. Con $x=\ell^{-1/4}$ se suma sobre todos los triples. En (9) la clase propia pasa con $1-o(1)$ en la derecha para casi toda la masa producto de $p,q$ por la cuenta de $E D_S B$. Se permiten excepciones que dependen de la consulta. También se puede omitir $q\in T$ en esta garantía por consulta, por $s_T=o(1)$. Para el momento (6) se mantuvieron todas las consultas.

**Relación con (13) de B-284.** Allí se conservan también sitios altos con multiplicidad de opciones limitada y se cuenta con peso uno. Aquí se exige recuperar el número de sitios subyacentes con los pesos de (1), contando cada visita con su probabilidad real y regalando el extremo superior. En la zona intermedia $\pi_d\ge (1-o(1))(\beta(m-1))^j/j!$ si $m\to\infty$, con lo que una cuota ponderada da una cuota ordinaria en esa zona. (9) no demuestra que la zona intermedia retenga por sí sola la masa. El §2 no usa el recorte de B-253 ni exige que las clases de $Q$ sean opciones genuinas.

**Segunda prueba, con banda auxiliar.** Sea $P$ otra banda baja fija disjunta de $S$ con exponente superior $v'<1/2$ y masa $t=s_P$ separada de cero. Supongo $w_{S\cup P\cup Q}\to0$ y $m w_{S\cup P\cup Q}=o(1)$. Dadas las clases de $P$, uso
$$
 G=(D_P-U_P)/t,\qquad J=1-B/\sigma.
$$
Por el resto chino, $E G^2=1+o(1)$, pues $(D_P-U_P)^2=D_P(D_P-1)-(D_P-U_P)$. Además $E G=o(1)$ y $E G B\le m E D_P U_Q/t=o(1)$. Así $G$ y $J$ son asintóticamente ortogonales, $E J=o(1)$ y $E J^2=(1-\sigma)/\sigma+o(1)$. El vector
$$
 V=(1-\sigma)G+\sigma J,\qquad E V^2=1-\sigma+o(1)
$$
cobra las dos pruebas en una sola aplicación de (7) sobre $S\cup P$.

En concreto, si además de (8) se exige $T_p G(z)\ge 1-\epsilon$, la masa total de candidatas cumple
$$
             \sum_{p\in S}\frac{|\mathcal L'_p|}{p}
                      \le 1-\sigma-t+o(1).                         \tag{11}
$$
En $S$ se puede reemplazar $R_p$ por $T_p J$ con error $o(1)$ salvo clases de masa $o(1)$, por (5) y la estimación de la diferencia de las dos tablas de §2.2, o directamente descontando el error puntual del resto chino. En $P$, $T_p G(a_p)=1+o(1)$ uniformemente al contar los aciertos de $P\setminus\{p\}$, y $T_p J(a_p)\ge1-o(1)$ salvo masa $o(1)$ por $E D_P B=o(1)$ y $T_p1=1+o(1)$. Estas últimas clases consumen $t-o(1)$ del presupuesto de $V$. La cota (7) se aplica a $V$ con $2\max(v,v')<1$. Las clases propias de $S$ pasan la prueba de $G$ salvo masa $o(1)$ al usar $E D_S U_P=o(1)$ y el resto chino. Se elige de nuevo una tolerancia suficientemente lenta. Ni (8) ni (11) excluyen la primera clase.

En esta prueba, el segundo compañero comparte el presupuesto del primero. Si se usan dos umbrales $m_1,m_2$ con $\max m_i\cdot w_Q=o(1)$, las dos funciones $B_i$ difieren en norma dos en $o(1)$, pues el cuadrado de la diferencia se paga por $2\max m_i(D-1)_+$. Por (5) y (7) las dos tablas centradas coinciden en norma salvo $o(1)$. Asimismo, aplicar (7) al indicador de los sitios con $D\ge2$ daría un presupuesto $o(1)$, pero sobre las clases propias la media de ese indicador ya es $o(1)$ por $E D_SU_Q\le w$. No se puede transferir a él la señal del grado con multiplicidad.

**Contrastes.** Si todas las clases altas pasan por un mismo centro entero de $I$, dos etiquetas de $Q$ solo coinciden en él. La admisión con peso uno incluso en el extremo permitido cuesta entonces a lo sumo $O(p|Q|/(n\sigma))=o(1)$ en $R_p$. En cambio sin retirar sitios iguales se podrían pagar $\binom{|Q|}{2}$ parejas en esa posición. En las listas adelgazadas de [B-280, (2) y (14)](../ofertas_reales/informe.md) se compara una banda de masa $\sim\rho^{12}$ con pérdida $\sim\rho^2/2$ en la otra. Aun si el error absoluto fuera pequeño, $m w=o(s_{S_0})$ no se deduce. El paso a casi toda la masa **relativa** en (8) pierde así su justificación. Además, bajo las cotas de ese patrón $|\mathcal B_q|\ge(R_0-2)/2$ y $M\le R_0+2$, la carga media por opciones uniformes es $\le2(R_0+2)/(R_0-2)$. No representa el grado de las clases unitarias fijadas antes de sortear en (1). Esta comparación es condicional a los parámetros del patrón. Su existencia no es premisa de (2).

## 4. Falsación de la suma ordinaria sobre residuos para palabras arbitrarias

Para $j=1,2$ por separado y $d_0\to\infty$ con $d_0=n^{o(1)}$, llamo aceptado a $z$ para $p,q$ si hay al menos
$$
        (\beta d_0)^j n/(2j!pq)                                   \tag{12}
$$
sitios con $x\in C_{p,z}\cap C_q$, $k_q(x)=j$. Tomo las consultas ajenas a $T$. Es el ensayo de (13) sin $S$, sin el corte por la multiplicidad original ni los borrados. Existen tablas genuinas de una sola clase por primo alto y palabras con $|T|\sim\beta |Q|$, $s_T\sim\beta\sigma$, para las que
$$
 \sum_{p\in S}\frac1p\sum_{z\bmod p}
   \sum_{\substack{q,q'\in Q\setminus T,\ q\ne q'\\ z\text{ aceptado en ambas}}}
                   \frac1{qq'}\ \ge n^{0{,}364-o(1)} .              \tag{13}
$$
Se puede exigir que los dos sitios usados sean distintos y que no tengan ninguna etiqueta alta común. La fórmula agregaría a lo sumo $\sigma^2s_S$ si solo se consultara **una clase elegida** en cada $p$. Se refuta el mayorante sin centrar tras ampliarlo a todos los residuos, no la prueba para una selección ni la necesidad de (12) en su dominio.

**Construcción.** Una constante $C$ suficientemente grande da $\gg n^a/\ell$ primos en $(n^a,Cn^a]$ por las dos cotas de §1. Divido ese intervalo en partes de longitud a lo sumo $\lfloor n^{1-a}/(8C)\rfloor$. Hay una, de extremo izquierdo entero $U$ (redondeando la partición a enteros), con $\gg n^{1-a}/\ell$ primos. Toda pareja de ellos tiene
$$
                     1\le qr-U^2\le n .
$$
Elijo de allí dos grupos disjuntos, $J$ de consultas de cardinal $\asymp n^{1-a}/\ell$ y $R$ de compañeros de cardinal $M=\lfloor\beta\sigma n^a/8\rfloor$. Puedo hacerlo porque $M\le n^{0{,}4365+o(1)}$. Las clases de esos grupos son $-U^2$ módulo cada primo. En la fila de $q\in J$ hay una visita por $r\in R$, en $x_{qr}=qr-U^2$. Son sitios distintos para todas las parejas por factorización. La elección usa el mismo mecanismo de productos próximos de B-276 §7.1 y B-280 §§2–6. Interesa aquí su distribución en los residuos de *otros* primos.

Sea $m_{p,z}=\#\{r\in R:r\equiv z\bmod p\}$. Con las frecuencias de (7) en el intervalo corto y la indicadora de $R$, Parseval y la cota de Gram dan
$$
 \sum_{p\in S} p\sum_z (m_{p,z}-M/p)^2
 \ll (n^{1-a}+n^{2v}\ell) M.
$$
Para cada $p$, si la fracción de residuos con $m_{p,z}<M/(2p)$ es $f_p$, su contribución a la izquierda es al menos $f_p M^2/4$. Luego
$$
 \sum_{p\in S} f_p/p\ll n^{-u}(n^{1-a}+n^{2v}\ell)/M=o(1),
$$
con exponente máximo $-0{,}368+0{,}738-0{,}372=-0{,}002$. Esto vale también en cada consulta tras el cambio afín invertible $z\mapsto qz-U^2$ de los residuos de $p$.

**Completar la palabra.** Fuera de $J\cup R$ se añaden etiquetas $R'$ hasta tener ambas equivalencias de cardinal y masa. Para justificar la selección, en $Q_+=Q\cap(n^{(a+b)/2},n^b]$ sorteo con probabilidad $\beta$ y en $Q_-=Q\setminus(Q_+\cup J\cup R)$ con
$$
                 (\beta\sigma-s_R-\beta s_{Q_+})/s_{Q_-}.
$$
Esta segunda probabilidad es positiva y comparable a $\beta$ porque $s_R\le\beta\sigma/8$ y las dos semibandas conservan cada una al menos $(0{,}49+o(1))\sigma$ por §1. La media del cardinal total es $(1+o(1))\beta |Q|$ ya que $|Q_+|\sim|Q|$, $M=o(\beta|Q|)$. La media de la masa es $\beta\sigma$. Las varianzas de independencia como en §1 permiten fijar $R'$ con las dos equivalencias y $s_{R'}\asymp\beta$. Pongo $T=R\cup R'$.

Doy a $R'$ clases independientes uniformes. Las demás etiquetas altas fuera de $T$ usan $-U^2$. Para $p,q,z$ con al menos $M/(2p)$ visitas iniciales, sean $h$ esas visitas. Para $j=1$ se pierde en media a lo sumo la fracción $s_{R'}=o(1)$ por otra visita. Para $j=2$ se requieren exactamente una visita de $R'$ y la de $R$. El número de sitios con al menos una visita de $R'$ tiene media $\mu\sim h s_{R'}$ por independencia en cada sitio. Tiene varianza $\le\mu$ porque para dos sitios distintos de la fila de $q$ un compañero no puede visitar ambos. La probabilidad de eludir ambos es a lo sumo el producto de las de eludir cada uno, primero para cada compañero y después por independencia entre ellos. Esta covarianza no cambia al tomar los complementos. El número con dos o más visitas de $R'$ tiene media $O(hs_{R'}^2)$. Ahora $\mu\gg\beta^2 n^a/p\ge n^{0{,}003+o(1)}$. Chebyshev y Markov dejan $\gg\beta h$ sitios con probabilidad $1-o(1)$. En ambos casos lo logrado domina (12) por un factor $\gg n^{2a-1}/d_0^j$.

Los fallos tienen peso esperado $o(1)$ en la ley que toma $p$ con pesos $1/(ps_S)$, $z$ uniforme y $q$ uniforme en $J$. Se fija una elección con fallo $o(1)$. Dos consultas distintas de $J$ cumplen entonces las cuotas simultáneamente salvo fracción $o(1)$ en esa ley por la cota de unión. El único primo ajeno a $T$ incidente en $x_{qr}$ es $q$, pues divide $qr$ y $r\in T$. Fijada una visita en una de las dos consultas, a lo sumo $j$ visitas de la otra comparten algún compañero por la unicidad del encuentro. Se pueden usar por tanto sitios sin ninguna etiqueta común. Para pasar a (13) se gana al menos $n^u$ al sustituir la media uniforme en $z$ por la suma y se paga por las dos consultas el factor $\gg (|J|/n^a)^2=n^{-0{,}004-o(1)}$.

**Límite.** $s_J=o(1)$ y no se impone la pérdida pequeña ni la prueba de $S$. Se han elegido las palabras de forma adversaria. Por ejemplo una palabra del sorteo de §1 tiene en el intervalo de longitud $O(n^{1-a})$ de la construcción $O(\beta n^{1-a})$ etiquetas en media, cantidad $o(M)$. No se infiere que falle un recorte de consultas, un segundo momento centrado ni una afirmación con probabilidad $1-o(1)$. El contraste separa el primer intento de ampliación sin descontar el nivel de fondo.


## 5. Una palabra que no necesita las demás consultas

Cambio de prueba. En (1) se conocía el grado de todas las consultas altas. Ahora tomo una palabra con dos partes. De una muestra **baja** calculo una partición de $I$ compartida por todas las consultas. Luego sorteo las propias clases de algunas consultas **altas**. Para cada $p$ y cada residuo traslado las visitas de esas consultas, con la misma máscara por sitio en todas ellas. Todo lo que usa el lector está en esta palabra. No es el test de grado exacto de (12).

Pongo $L_0=\lceil 10\log_2(2n)\rceil$ y
$$
 A=(n^{0{,}3679},n^{0{,}36795}],\quad
 \mathcal P=(n^{0{,}36},\sqrt n/L_0],\qquad
 \mathcal R=(n^{0{,}368},n^{0{,}499}].
$$
$\mathcal P$ es un universo calculable de pruebas, no se piden datos de todos esos primos. Fijo cualquier conjunto $P_0\subseteq\mathcal P$ que contenga $A\cup\mathcal R$ y $H\subseteq(\sqrt n,n]$. Con una clase por primo de $P_0\cup H$ supongo
$$
                         w_{P_0\cup H}=o(1).                         \tag{14}
$$
La primera parte de la palabra solo usa etiquetas y clases de $A$. La segunda solo usa etiquetas y clases de $H$. No es necesario entregar $P_0$ al lector. El conjunto $H$ de muestreo se fija antes de elegir las clases y será un intervalo público en las aplicaciones. En (14) no se supone que se cubra $I$.

Sea $K$ un entero con $1\le K\le n$, prefijado. Con probabilidad $1-o(1)$ se obtiene de la palabra una puntuación **simultánea** $0\le c_{p,z}\le1$ para cada $p\in\mathcal P$, $z\bmod p$. La longitud en bits es
$$
       O\big((n^{0{,}051925}+K)L_0^3\big)
       \quad\text{si se toma la precisión } \delta=L_0^{-1/2}
       \text{ redondeada como en §5.1}.                              \tag{15}
$$
El tiempo es polinómico en $n$ por palabra. Para $1\le X\le n$ sea $H_X=\{q\in H:q X\le nK\}$. Se cumplen
$$
 \boxed{\begin{aligned}
 \sum_{p\in P_0} (1-c_{p,a_p})/p&=o(1),\\
 \sum_{\substack{p\in P_0\\p\le X}}\frac1p
        \sum_{z\ne a_p} c_{p,z}
        &\le 1-s_{P_0}-s_{H_X}+o(1)
                  &&\text{para todos los }X.
 \end{aligned}}                                                     \tag{16}
$$
La primera suma cuenta fallos sobre las **clases de la entrada**. La segunda tiene un solo presupuesto para las demás clases. La probabilidad se toma para cada tabla fijada, con estimaciones uniformes bajo las hipótesis. No se sortea una palabra que sirva a la vez para todas las tablas.

### 5.1. Cómo obtener las celdas privadas

Reconstruyo la parte usada de [B-190 §§3–4](../recuperacion/informe.md), con las [precisiones de su dictamen](../../reviews/puntuacion/informe.md). Escribo $s=s_A$, $g_A=D_A-U_A$, $q_0=\max A$, $B_0=q_0^3/n$ y $\delta=1/\lceil\sqrt{L_0}\rceil$. Con $m_0=\lceil256\sqrt{B_0}L_0/\delta^2\rceil$ hago dos listas de $m_0$ extracciones independientes en $A$, con reposición y ley $1/(sp)$. Cada extracción da el primo y su clase original. Repetir un primo siempre da la misma clase. De aquí el primer coste de (15). El resultado de B-190 que necesitamos es una función racional calculable $G\ge0$ con
$$
                   E(G-g_A)^2=o(1).                               \tag{17}
$$

Para cada pareja $\iota$ de índices, uno por lista, de etiquetas distintas $p,h$ pongo $F_\iota=s^2 ph X_pX_h/m_0^2$. Las demás aportan cero. Sea $F=\sum_\iota F_\iota$. Con probabilidad $1-o(1)$,
$$
\begin{aligned}
 EF&\ge E D_A(D_A-1)-\delta,\qquad E(F/D_A)\le w_A+\delta,\\
 t E\left[X_{t,b}\sum_{\iota:t\notin\{p,h\}}F_\iota/D_A\right]
 &\le t E X_{t,b}g_A+2\delta
                      \qquad(t\in A,\ b\bmod t).
\end{aligned}                                                       \tag{18}
$$
La convención es $0/0=0$. Para las dos primeras desigualdades la esperanza de $F$ es $D_A(D_A-1)$ por la ley de extracción. Los sumandos después de tomar la media espacial y antes de dividir por $m_0^2$ están en $[0,2]$ por el resto chino. Hay a lo sumo $2m_0^3$ parejas ordenadas de celdas que comparten un índice. Las varianzas son $\le 8/m_0$, suficiente por Chebyshev.

Para la tercera se promedia la matriz $s^2 pht E(X_pX_h X_{t,b}/D_A)$ con ceros si se repiten primos. Las entradas son $\le B_0$ porque $pht>n$ en las ternas distintas. Las medias ponderadas de fila y columna son $\le2$ al cancelar en la suma un factor primo con el peso y acotar el grado restante por $D_A$. La media doble es $\le t E X_{t,b}g_A$. Por (10) aplicado al promedio de la primera lista de las medias de fila, el incremento permitido $\delta$ falla con probabilidad $\le e^{-L_0}$. En cada columna el incremento permitido $x=2+8B_0L_0/m_0$ tiene coste $\le e^{-L_0}$ por $x\ge b_0$ en (10) para la media de columna. Así la cota tras la primera lista es $M'=4+8B_0L_0/m_0$. Con la segunda, condicionando a los éxitos de la primera, (10) permite otro incremento $\delta$ con el mismo coste, pues $m_0\delta^2\ge16L_0M'$. La suma de los fallos de esta línea sobre todas las pruebas es $\le n^2(n+2)e^{-L_0}$. Se usa $B_0\ge1$ para $n$ grande, por $3\cdot0{,}3679>1$.

En el producto de símplices de probabilidades $z_{t,b}$ de las clases de $A$ pongo $f_t(x)=z_{t,x\bmod t}$, $f=\sum f_t$, $f^\iota=f-f_p-f_h$ y potencial $E\sum_\iota F_\iota\log(2+f^\iota)$. Partiendo del vértice que escoge el residuo cero en cada primo, escojo el vértice de mayor derivada desde el punto actual, maximizando por etiqueta. Si la derivada es $\le\delta$, paro. Si no, avanzo la fracción $\lambda=\delta/(2|A|^2)$ del segmento hacia él. La segunda derivada en módulo es $\le2|A|^2$ porque $EF\le2$. Cada avance mejora al menos $\lambda\delta/2$, el potencial está entre $0$ y $2\log(2+|A|)$, y por tanto hay un número polinómico de pasos. Solo se calculan derivadas racionales y se guarda la combinación convexa de vértices. La longitud de los denominadores comunes del punto crece a lo sumo la longitud binaria del denominador de $\lambda$ por paso. Cada derivada es suma de un número polinómico de fracciones de longitud polinómica. Se fijan desempates por el menor residuo.

En la parada sea $G$ la mezcla de los excesos de los vértices, con los mismos pesos que producen $f$. El competidor verdadero da $D_A-2$ en las coordenadas restantes en el soporte de cada $F_\iota$. Así
$$
 E\sum_\iota F_\iota D_A/(2+f^\iota)\le EF+\delta.
$$
Usando $a/b+b/a\ge2$ y (18),
$$
 E\sum_\iota F_\iota f^\iota/D_A\ge E D_A(D_A-1)-2w_A-4\delta.
$$
La última desigualdad de (18), sumada con pesos $z_{t,b}/t$, acota este miembro izquierdo por $E g_A f+2s\delta$. Puesto que $0\le f-G\le1$ y $E g_A=w_A=o(1)$, resulta $E g_A G\ge s^2-o(1)$. Por el resto chino todos los vértices tienen segundo factorial $s^2+o(1)$, y el cuadrado de cada exceso está acotado por su segundo factorial. Por convexidad $E G^2\le s^2+o(1)$ y se obtiene (17). También $EG=o(1)$.

**Reparto, ya sin conocer las demás clases.** Ordeno todas las parejas $(p,z)$ en $\mathcal P$ por valor decreciente de $T_p G(z)/s$, resolviendo empates por primo y residuo crecientes. Cada sitio de $I$ se adjudica a la primera pareja que lo contiene. Se obtiene una partición en celdas $V_{p,z}\subseteq C_{p,z}$, algunas vacías. Probaré
$$
          \sum_{p\in P_0}|C_p\setminus V_{p,a_p}|/n=o(1).           \tag{19}
$$

En las clases verdaderas de $A$, $T_p g_A(a_p)=s+o(1)$ uniformemente, contando el grado de las otras etiquetas. En las de $P_0\setminus A$ se obtiene $s-T_p U_A(a_p)+o(1)$ y el coste ponderado de $T_p U_A$ es $\le w_{P_0\cup H}$. El error uniforme de redondeos es $O(\sqrt n|A|/n+1/\min A)$. Además $\sum_{p\in P_0} |T_p(G-g_A)(a_p)|/p\le E D_{P_0}|G-g_A|=o(1)$ por (17) y el segundo momento acotado de $D_{P_0}$. En consecuencia existe $\theta\to0$ tal que las clases de precio $T_p G(z)/s\ge1-\theta$ contienen las verdaderas salvo masa $o(1)$. **El lector no usa $\theta$**.

Toda subfamilia de esas clases, con grado $D'$ y masa $c\le3$ sumada por clase, satisface $E D'(D'-1)\le(1+L_0^{-2})c^2$ por el resto chino, aun con varias clases por primo. Si $g'=D'-1_{D'>0}$ y $w'=E g'$, entonces
$$
 s(1-\theta)c\le E G D'\le EG+\sqrt{E G^2}\sqrt{(1+L_0^{-2})c^2-w'}.
$$
Por $s$ separado de cero y las cotas sobre $G$, resulta $w'=o(1)$ uniformemente. Por ejemplo se puede pasar a una subsucesión con límites de $c,w'$ y comparar ambos miembros. La masa del menú entero es menor que dos eventualmente. Si no, un prefijo de masa entre dos y tres tendría $w'\ge E D'-1\ge1-o(1)$ por el redondeo por clase. Por tanto el exceso de la unión entera es $o(1)$, como en B-190 (15)–(16). Cada incidencia perdida de una verdadera del menú en la adjudicación se paga con ese exceso, porque una clase anterior que la desplaza también está en el menú. Las omitidas cuestan $o(1)$ por su masa y $\pi(\sqrt n)/n=o(1)$. Esto prueba (19).

### 5.2. Una sola muestra de clases altas para todos los extremos

Elijo independientemente las etiquetas $q\in H$ con probabilidad
$$
                         \alpha_q=\min(1,L_0^2 K/q).
$$
La segunda parte de la palabra da los primos elegidos $T$ y sus residuos verdaderos. El cardinal esperado es $\le L_0^2 K s_H$ y su varianza no excede esa cota. Con probabilidad $1-o(1)$ cuesta $O(L_0^3 K)$ bits incluyendo las etiquetas. Ambas partes se sortean independientemente. Para $(p,z)$ calculo
$$
 b_{p,z}=p|V_{p,z}|/n,\qquad
 \widehat M_{p,z}=\frac pn
       \sum_{\substack{q\in T\\pq\le nK}}
          \frac{|V_{p,z}\cap C_q|}{\alpha_q},\qquad
 c_{p,z}=\min(1,(b_{p,z}-\widehat M_{p,z}-\eta)_+),                  \tag{20}
$$
con $\eta=1/\lceil L_0^{1/4}\rceil$. En la coordenada de cada consulta $q$, el sumando usa los índices $y$ de la clase $(z-a_q)q^{-1}$ de $p$ cuya posición $a_q+qy$ fue adjudicada a $(p,z)$. Los mismos candidatos se consultan en todas las filas. El lector no necesita la tabla alta, el grado real ni una lista de borrados. Si se fijan $K$ y los extremos mediante potencias racionales y redondeos enteros, se conserva tiempo polinómico por palabra por operaciones con racionales y enumeración en $I$.

Condicionada la primera parte, la media de $\widehat M_{p,z}$ es
$$
                    M_{p,z}=\frac pn\sum_{x\in V_{p,z}}D_{H_p}(x).
$$
Los sumandos no deterministas son independientes, de valor $\le(1/q+p/n)/\alpha_q\le 2/L_0^2$ por $pq\le nK$ y $K\ge1$. Por (10), salvo probabilidad $o(1)$, simultáneamente
$$
          |\min(2,\widehat M_{p,z})-\min(2,M_{p,z})|\le\eta.       \tag{21}
$$
En efecto si $M_{p,z}\le3$ basta tomar $x=\eta$. Si supera tres se toma $x=M_{p,z}-2$ en la cola inferior. Se restan antes los términos deterministas, y el exponente en módulo es al menos una constante por $L_0^{3/2}$ en ambos casos. Hay a lo sumo $n^2$ clases que comprobar. Como $b_{p,z}<2$, truncar en dos no altera (20). Se sigue
$$
 \begin{split}
 c_{p,z}&\le (b_{p,z}-M_{p,z})_+
       \le \frac pn |V_{p,z}\setminus\{D_{H_p}>0\}|,\\
 1-c_{p,z}&\le (1-b_{p,z})_++M_{p,z}+2\eta.
 \end{split}                                                       \tag{22}
$$
Es importante sustraer el error **antes** de la parte positiva. Sumar un error aditivo por cada uno de los $p$ residuos no estaría justificado.

En las verdaderas, la primera pérdida de la segunda línea cuesta $o(1)$ en masa por (19) y los redondeos. Para la segunda, por la disjunción de las celdas,
$$
           \sum_{p\in P_0} \frac{M_{p,a_p}}p
                  \le E D_H U_{P_0}\le w_{P_0\cup H}.               \tag{23}
$$
Sin adjudicar los sitios una vez aparecería $E D_H D_{P_0}$, que puede tener masa positiva obligada. Queda la primera línea de (16). Para la segunda, las celdas verdaderas **de todos los primos de $P_0$** tienen tamaño total $(s_{P_0}+o(1))n$ por (19). La unión de las filas de $H_X$ cubre $(s_{H_X}+o(1))n$ sitios y se cruza con esas celdas en $o(n)$ por (14). Para $p\le X$ se tiene $H_X\subseteq H_p$. Todas las celdas falsas son disjuntas entre sí y de las verdaderas. Al sumar la primera línea de (22) se les puede cobrar como máximo el complemento de esas dos uniones. Esto da (16), sin elegir un corte separado para cada sorteo.

**Cobrar una sola visita de cada sitio.** Cuando $\alpha_q$ es pequeña, no se puede sin prueba sustituir su peso por uno, aun si el exceso total es pequeño. En cambio se puede **limitar el coste a una sola visita de cada sitio por consulta agregada** si se computa el máximo peso $1/\alpha_q$ entre quienes lo visitan. El coste verdadero en (23) solo baja en la estimación empírica. Para la cota superior de $c$ basta, en la prueba de (21), fijar para cada sitio de $V_{p,z}$ cubierto por $H_p$ su menor etiqueta de $H_p$ que lo cubre y contar en la muestra solo esa etiqueta con su peso. La nueva suma es menor o igual que la calculada por máximos. Sigue formada por variables independientes por etiqueta con la misma cota, y su media es la fracción de sitios cubiertos. La cola inferior de (10) prueba la primera línea de (22) para el coste por máximos. Para la segunda línea se domina por el coste completo. Esto distingue sitios de incidencias sin revelar al lector la elección del menor primo. No se requiere conjunción de dos palabras.


## 6. Cuántas candidatas se descartan

Fijo $\lambda=999999/1000000$. Hago pública la lista $\mathcal C_p=\{z:c_{p,z}\ge\lambda\}$. La masa de clases verdaderas omitidas es $o(1)$ por (16), sin que el lector reciba una tolerancia para $w$. Para $Y\subset P_0\cap[1,X]$ de masa separada de cero, la proporción de su masa que tiene entre una y $k$ opciones **incluida la verdadera** es al menos
$$
          1-\frac{1-s_{P_0}-s_{H_X}}{k\lambda s_Y}-o(1).             \tag{24}
$$
En cada fallo de tamaño con la verdadera presente hay al menos $k$ falsas. Si solo se pide que las primeras $k$ de cada primo en el orden de $c_{p,z}$ incluyan la verdadera, se puede quitar $\lambda$ del denominador. En efecto un fallo de esa prueba requiere $k$ falsas de puntuación al menos $c_{p,a_p}$ y la suma de déficits de la primera línea de (16) es $o(1)$. Esta última garantía por sí sola no indica cuáles primos se han acertado.

**Bandas fijas sin cobertura.** Con $P_0=(n^{0{,}3679},n^{0{,}4999}]$, $H=(\sqrt n,n^{0{,}553}]$, $K=\lceil n^{0{,}052}\rceil$, $Y=\mathcal R$, $X=n^{0{,}499}$, se incluye todo $H$ en $H_X$. El presupuesto límite de falsas es
$$
 1-\log(4999/3679)-\log(553/500)<0{,}592654 .
$$
Por (24) con $k=2$ hay más del $2{,}69\,\%$ con una o dos candidatas. Solo se pide (14), incluso si quedan huecos. La anchura del tramo de entrenamiento es fija. El coste en bits de la palabra es $n^{0{,}052+o(1)}$ como cota superior.

**Casi cobertura crítica.** Sea ahora $c_n\to1/e$ y supongamos $o(n)$ huecos para asignaciones de una clase por cada primo $n^{c_n}<p\le n$. Tomo $P_0=\mathcal P\cap(n^{c_n},n]$ y $H=(\sqrt n,n]$. Eventualmente $A\cup\mathcal R\subseteq P_0$. El tramo perdido entre $\sqrt n/L_0$ y $\sqrt n$ tiene masa $o(1)$, y por §1 se cumple (14). El lector desconoce $c_n$ y usa el mismo universo $\mathcal P$. Con $X=n^t$, $K=\lceil n^\kappa\rceil$, $0<\kappa<t<1/2$ fijos,
$$
 1-s_{P_0}-s_{H_X}=-\log(1+\kappa-t)+o(1).                         \tag{25}
$$
Para $Y=(n^r,n^t]\subseteq\mathcal R$ los siguientes límites inferiores **estrictos** de la proporción en (24) valen con probabilidad $1-o(1)$. El número de bits es $n^{\kappa+o(1)}$ como máximo en las tres líneas.

| $r$ | $t$ | $\kappa$ | $k$ | Proporción mayor que |
|---|---|---|---|---|
| $0{,}368$ | $0{,}499$ | $0{,}052$ | 2 | $0{,}0273$ |
| $0{,}368$ | $0{,}499$ | $0{,}25$ | 1 | $0{,}0596$ |
| $0{,}368$ | $0{,}369$ | $0{,}3679$ | 1 | $0{,}5944$ |

En particular en la $S$ original el mensaje de la última línea es menor por una potencia que su **menor primo**. Los dos componentes de la palabra proceden de bandas disjuntas de $Y$. No se recibe la etiqueta de ningún acierto ni corrección de $Y$. La parte alta se elige con una ley común para todos los $p$, no por separado después de comprobar en qué filas va a funcionar.

**Uso de los extremos móviles.** Una sola palabra con intensidad $L_0^2 K/q$ realiza a la vez (25) para todos los prefijos de la banda con $t>\kappa$ y $t<1/2$, con error de masas uniforme si $t$ se mantiene en un compacto de ese intervalo. Esto es mejor en los prefijos que usar siempre el corte del último primo. Para el porcentaje global no aumenta por sí solo el límite deducido de (24). En efecto
$$
 \log(t/r)+\frac{\log(1+\kappa-t)}{k\lambda}
$$
tiene derivada $1/t-1/(k\lambda(1+\kappa-t))>0$ en las tres aplicaciones. Aun imponiendo todas las restricciones de prefijo de (16), un reparto abstracto que coloca $k$ falsas de peso $\lambda$ en los últimos primos hasta agotar el presupuesto global, y ninguna antes, respeta cada restricción salvo el redondeo de un átomo. Esto se ve restando dos valores de la función creciente. El modelo solo comprueba las desigualdades de masa, sin producir posiciones aritméticas.

**Recuperación casi completa.** Para $X=n^v$ con $0{,}368<v\le0{,}499$ fijo tomo
$$
          K=\left\lceil X/2^{\lceil\sqrt{L_0}\rceil}\right\rceil .
$$
El corte $nK/X$ contiene al menos $n/2^{\lceil\sqrt{L_0}\rceil}$, de modo que el presupuesto de (16) es $o(1)$. Salvo masa $o(1)$ entre las etiquetas de $(n^{0{,}368},X]$, la única clase devuelta es la original. El coste es $O(X\exp(-\sqrt\ell)\ell^3)$ bits por (15), por debajo de $X/(\log n)^k$ para todo $k$ fijo. El lector puede usar $\lfloor X\rfloor$ con la misma conclusión.

### 6.1. Cuándo se recupera también por cardinal

En el extremo **prescrito** $X=n^v$ no afirmo que se recupere un porcentaje positivo por número de etiquetas. Una banda de razón dos tiene masa $O(1/\log n)$. Si se admite $o(n)$ de huecos y existiera la sucesión del supuesto, se podrían cambiar todas las clases de esa banda dentro de $\mathcal R$ a valores que contradigan una predicción fijada sin ellas y aún quedarían $o(n)$ huecos.

Hay una garantía distinta para casi todos los extremos diádicos $X=2^i$, $n^{v_1}\le X\le n^{v_2}$ con $0{,}368<v_1<v_2\le0{,}499$. Se conserva la primera parte de la palabra para todos los extremos. Para la segunda se puede usar un uniforme por primo a fin de acoplar los sorteos correspondientes a cada $K_X=\lceil X/2^{\lceil\sqrt{L_0}\rceil}\rceil$. Con probabilidad $1-o(1)$ se cumplen (21) y los topes de longitud para todos estos sorteos. Hay $O(\log n)$, el fallo en (21) es menor que cualquier potencia inversa de $n$ y la cota de Chebyshev para la longitud cuesta $O(1/(K_X L_0^2))$ al elegir un tope de $2 K_X L_0^2$ etiquetas. Para leer un extremo solo se usa **su** palabra.

Se necesita que los fallos de los distintos sorteos estén en un solo conjunto de masa $o(1)$. En la segunda línea de (22) se sustituye $D_{H_p}$ por $D_H$ para todas las verdaderas, y la suma ponderada del mayorante sigue siendo $o(1)$ por (19) y (23). En la primera línea se quita solo la unión de $H_*=(\sqrt n,n/2^{\lceil\sqrt{L_0}\rceil}]$, contenida en $H_p$ para todo $p\le X$. El total de los mayorantes para las falsas es $o(1)$ al usar todas las celdas verdaderas, como en la prueba de (16). Un conjunto $E_0$ que cubre todos los fallos se obtiene marcando los primos en que el mayorante del déficit verdadero supera $1-\lambda$ o el de alguna falsa alcanza $\lambda$. Su masa es $o(1)$.

Por intercambio de las sumas,
$$
 \sum_{i}\frac{\#\{p\in E_0:p\le2^i\}}{2^i}
             \le 2\sum_{p\in E_0}1/p=o(1).
$$
En cada extremo el número de primos de $(n^{0{,}368},2^i]$ es $\gg 2^i/\log n$. Hay $\asymp\log n$ extremos, así que la fracción de fallos por cardinal tiende a cero en media y salvo una fracción $o(1)$ de los extremos. En particular existe un extremo con $\log_n X\to v_2$ y fracción $o(1)$, tomando el último de los extremos buenos para una tolerancia que tienda a cero suficientemente despacio. Para cada uno de esos extremos buenos se leen $o(X)$ bits y las clases recuperadas por escritura directa en su alfabeto necesitarían $\asymp X$ bits.

## 7. Comparación y primer paso pendiente

**B-190.** El exponente del extremo inferior $0{,}368$ de [B-190 §7](../recuperacion/informe.md) es $(3\cdot0{,}368-1)/2=0{,}052$. El primer sumando de (15) usa su argumento en la banda auxiliar de extremo $0{,}36795$. B-190 obtiene menús de masa a lo sumo $1+o(1)$ con pocas omisiones y exceso $o(1)$ de toda la unión. Eso no impide tres alternativas totales por cada primo en $\mathcal R$, pues $3\log(499/368)<1$. También obtiene un perfil de pérdida controlada, que puede diferir en sus clases. Aquí se usa la adjudicación única entre **todas** las clases de los menús potenciales para que el perfil oculto no pueda ocultar una segunda vez los mismos sitios al consultar la parte alta. El coste adicional permite garantizar dos opciones en masa positiva con la misma potencia $0{,}052$. El resultado necesita el régimen (14) ampliado a las clases altas. No reduce la potencia de B-190 para el problema con bajas solamente. [B-225](../../reviews/listas_globales/alcance.md) garantiza tres en más del $23{,}10\,\%$ con su tolerancia, para otras consultas que solo usan las bajas. No se afirma la imposibilidad de lograr dos con aquellas consultas.

**B-200, B-206 y B-89.** [B-200](../sustitucion/alcance.md) y [B-206](../precision_alta/alcance.md) aproximan el **valor** de cobertura con pesos y menús. En una banda interior de $N$ primos, B-206 da, por ejemplo, error $O(s/(\log n)^A)$ a $A>0$ fijo con $O(N(\log\log n)^2)$ bits. Preserva también la escala de la reparación dejando libre cierta cola. No exigen (14) ni identifican necesariamente las clases de la entrada. Aquí no se estima el óptimo de un perfil arbitrario a esa precisión. El juego de [B-89 §§1–2](../secuencia/informe.md), con la [precisión de B-88](../secuencia/alcance.md), comprime exactamente las clases extensibles mediante correcciones del propio conjunto de etiquetas de masa acotada, permitiendo un lector exhaustivo. Un presupuesto $o(1)$ de masa puede contener un bloque superior de razón dos completo. En (15) las etiquetas leídas son ajenas a $\mathcal R$, el sorteo no recibe respuestas intermedias, el cálculo es polinómico por palabra y se admiten omisiones. La familia entera de palabras puede seguir siendo exponencial en una potencia de $n$.

**Desviación que exigirían las falsas.** En el régimen crítico de (25), sea $J$ el conjunto de primos de $Y$ con $|\mathcal C_p|\ge k+1$. De cada uno tomo las primeras $k+1$ candidatas de la lista, en el orden de (20). Sea $V$ la unión de las celdas de todas las elegidas y $s_J=\sum_J1/p$. Tanto $J$ como $V$ se calculan con la palabra. Para $H^+=H\setminus H_X$ y $\tau=s_{H^+}$,
$$
 \boxed{\quad
 \sum_{q\in H^+}\frac1q
    \big(\max_{z\bmod q}T_q1_V(z)-E1_V\big)
       \ \ge\ [k\lambda-(k+1)\tau]s_J-o(1).
 \quad}                                                            \tag{26}
$$
En efecto, como mucho una de las $k+1$ elegidas en cada $p$ es verdadera. Por (22) las celdas de las falsas **fuera de la unión de $H_X$** contienen al menos $k\lambda s_J n$ sitios distintos. Solo $o(n)$ pueden estar cubiertos por las bajas de $P_0$, por (19) y disjunción de las celdas. La banda omitida antes de la raíz y los huecos cuestan $o(n)$. El resto lo cubren las filas de $H^+$. Por otra parte $E1_V\le (k+1)s_J+o(1)$ por redondeo. Restar $\tau E1_V$ muestra (26). Por ejemplo en la primera línea de la tabla el coeficiente supera $0{,}22$. Si se desea que $V$ no consulte ni una sola clase de $H^+$, se usa en (20) solo $H_X$ para todos los $p\le X$ y se mantiene la misma prueba para ese extremo. No se obtienen entonces los otros extremos mejores a partir de ese mismo recorte.

La desigualdad distingue capacidad nominal y ubicación de las visitas tardías. La primera barrera restante en esta vía es que una parte de esas filas podría cubrir preferentemente celdas falsas. Para el próximo ensayo tomaría la primera línea de la tabla con corte común y separaría $H^+$ en intervalos de razón dos. En cada intervalo retendría los residuos que alcanzan al menos la mitad de la desviación media necesaria allí. Probaría sobre las celdas de cada primo ambiguo si esos residuos pueden pagar la cuota total **evitando a la vez una misma de las $k+1$ celdas en todos los intervalos**. El máximo de (26) no impone esa exclusión simultánea. Aunque se consiguiera reducir la ambigüedad a una sola opción, aún habría que excluir la existencia de las opciones propias. No se ha obtenido un margen fijo.


## 8. Relevo y comprobación

**Alcance de las cuentas.** El [control de autor](verificar.py) usa enteros y fracciones de la biblioteca estándar. Comprueba los siguientes casos finitos. Los pasos asintóticos dependen de la prueba escrita.

* Con $n=300$, $\beta=1/4$ y siete primos altos se recorren las 128 palabras para cada $(j,m,L)$ entre $(1,2,4),(2,3,4),(1,3,3),(2,3,3)$. Se suman por separado las clases y el núcleo de (6), incluyendo y retirando sitios con etiquetas comunes. Se verifica la esperanza nula y (4) en todas las parejas activas. La prueba negativa suprime la covarianza de los sitios con etiqueta compartida. Los sitios $1,47$ comparten el primo $23$ y tienen grados $3,2$. El valor de (4) es $2$ frente al cero impuesto.
* Con $n=1400$ se forman los productos $qr-1600$ con $q=41,47$ y $r=43,53,59,61$. Para $j=2$ se añade un primo distinto por sitio. Se cotejan el traslado de la lista y el cambio afín. Para cada $j$ quedan cero parejas de sitios iguales, ocho de compañero compartido y 23 de compañeros disjuntos, con las multiplicidades de los seis módulos de prueba.
* Con $n=221$ la función de precio procede de las clases de $3,5$. Se adjudican todas las celdas y se enumeran las muestras altas de probabilidad positiva para $K=1,2,3$, con $\alpha_q=\min(1,11K/q)$ y con el error de truncamiento medido en cada muestra. El cargo en sitios adjudicados es 29 frente al cargo con todas las multiplicidades de 51. Se comprueban las medias exactas, las dos variantes de (22) y 820 presupuestos de falsas. El uso del máximo reduce estrictamente el cargo en 105 pruebas. Es un ensayo algebraico de (19)–(23) con precio y tolerancia de prueba, sin estimar la probabilidad asintótica de (19) ni de (21).
* Para los márgenes de exponentes y porcentajes se usan intervalos racionales. Con $z=(a-b)/(a+b)$ y $a\ge b>0$ se suman los primeros 32 términos de $2\sum_{j\ge0}z^{2j+1}/(2j+1)=\log(a/b)$, por integración de la serie geométrica. La cola está entre cero y $2z^{65}/(65(1-z^2))$.

**Reproducción.** Linux x86_64, Python 3.12.14 y Git 2.56.1. Ejecuté desde la raíz de la copia los siguientes modos para cada nombre de la tabla, con tope individual de 8 segundos y $2\cdot10^9$ bytes, sin escribir caché de Python.

```sh
f=research/packets/consultas_distintas/verificar.py
python3 "$f"
python3 "$f" --self-test
python3 -O "$f"
python3 -O "$f" --self-test
```

Las seis primeras filas son todos los controles de la ficha. Las cuatro siguientes son antecedentes de §§5–7. En las once filas los positivos dieron `CONTROL_OK` y código 0, los negativos `VIOLATION:` en salida estándar y código 10. En cada pareja de intérpretes hubo igualdad byte a byte de las salidas y salida de error vacía. Se dan los primeros 16 dígitos hexadecimales del SHA-256 de cada salida y el mayor tiempo individual observado entre los cuatro modos, en segundos. El máximo de memoria residente registrado de los procesos hijos fue 19 404 KiB.

| Carpeta | Positivo | Negativo | Máximo |
|---|---|---|---|
| ley_opciones | `0fa19b8a63d30db6` | `378fc8eafcace513` | 0,134 |
| ofertas_reales | `8f3bf92667f8b441` | `6fecfd4ec61d79c2` | 0,665 |
| muestra_comun | `3f3fa5ab38abc546` | `9c070db951e07562` | 0,160 |
| vecinos_altos | `b724c39d0b41a9df` | `756ac80605335996` | 0,186 |
| rectas_altas | `77da50b8988e11fb` | `105ebb75537f209b` | 1,553 |
| copias_filas | `1254aac3751c27b0` | `227bf642a4298f74` | 0,301 |
| recuperacion | `f228e7ee729f7bc0` | `f24390553b92af2e` | 0,280 |
| secuencia | `7be26104031df64e` | `8414527ef978a4c5` | 0,260 |
| sustitucion | `a6ebb326bc8ef25b` | `dfcd26fc7cb66316` | 0,431 |
| precision_alta | `f5b6dfbf570d8201` | `a5f3dac08ff8a4f6` | 0,438 |
| consultas_distintas | `dc558968cbce039f` | `ba0921662c8142a9` | 0,601 |

Salidas del nuevo control, de SHA-256 `4b7bf7edf8182d4feca800d671cc5a83dcd30da343860105d2ece7608fd3aff6`.

```text
CONTROL_OK momentos ((256, 512, 512, 5, 2), (('5791/303750', '5089/303750'), ('359/7500', '262/5625'), ('203/22500', '29/3750'), ('679/22500', '13/450'))) productos ((1, 48, 0, 8, 23), (2, 48, 0, 8, 23)) celdas (29, 34, 51, 86, 82, 105, 2350, 164, 820) márgenes ((-133000, -3000, -4000, -125000, -2000, 129000), 51925, ((5530, 2733526), (7510, 5967770), (9989, 59442673)), 2691509)
VIOLATION: covarianza 1 1 47 2 0
```

**Cotejo local.** No hay remoto configurado. Sin mover la copia, comparé la ficha B-287 y cada SHA-256 con el contenido de `git show` de `main` en `62ddcf26bb59fe2fa2c06f65b8150e3805c3f7f6`, versiones 104/13/206. La ficha y los ficheros que siguen coinciden. Los primeros siete coinciden además con lo declarado en la reserva. Se incluyen controles, referencias de comparación e instrucciones. El argumento de §§1–3 rehace el momento de B-284 sin la condición de altura. La construcción de §4 usa productos de B-276 y B-280. En §5.1 se reconstruye la parte de B-190 que se utiliza. B-253, B-268 y B-271 son antecedentes de la ficha, sin dependencia de sus conclusiones.

```text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
a695e37bdb3eb301a7b27312f73089dabc72649e436a97c2300c9a67ecd48030  research/packets/ley_opciones/informe.md
4a1e30b28157466a7f1b7f5a93e762b0ea8695833591592fa7be0dab86076fd3  research/packets/ofertas_reales/informe.md
d5ba6d2e038cdd6253ddabbf02b3337b239639c1c8f3398464e341fff463c3c1  research/packets/muestra_comun/informe.md
d4cf918adff7de16d4c12544fc0793f8e22c27e2a797ac5a10764497da460072  research/packets/vecinos_altos/informe.md
dff492e3b4f02d6d8c24541c4175d200f35cfed3e834b2485460f49cb17c12eb  research/packets/rectas_altas/informe.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
aec9ecfb4a242830dda25921c1702fd06c7a351f61b700d2ef2b52ef37920ccd  research/packets/ley_opciones/verificar.py
71c594da574b753bdccb0fac4c0d92a70f700d293af5ba698b05cbceee86c42c  research/packets/ofertas_reales/verificar.py
89b30adbad11d70287267b011db341ff7607f8242f29cf20202cb626fb23fb00  research/packets/muestra_comun/verificar.py
aa16b6c0d20b287c11728c1b900313d3f00a1a21f14c390e8ece621e1c96759e  research/packets/vecinos_altos/verificar.py
77ba9144bc83ef7ee5a07d387c81838be993063a8c8c20876176589f17c7853d  research/packets/rectas_altas/verificar.py
aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4  research/packets/copias_filas/verificar.py
1a88f46f2fe5c97eca7925aaaaa3d65d51a578b88f9fa541a1b952d0ed502cab  research/packets/recuperacion/informe.md
a86884f1e38f9d647e1be0f54d5d358edfe097a5241827f178a3f9c0b837bdd0  research/packets/recuperacion/alcance.md
eccf626dfb4c42961a0d86298c485ba411281a36caee80f9b8f58c70bcca0e7e  research/packets/recuperacion/verificar.py
146a6695e796a7e4c839a5286f07e04277df44d6beabe14c8deb86f233abfe6c  research/packets/sustitucion/informe.md
ef7ee9f4433cdf83aba22bec5550cbc9349b2fb81a79883d096ce98f160f65e9  research/packets/sustitucion/alcance.md
2aef023bc929336120624e72a3db9024b904887f70b39e2b8c262b63e058844f  research/packets/sustitucion/verificar.py
f96367735d4d4c3b2468f391318a4e636f2c3247b8d5e6c3d1c03941a25ad826  research/packets/precision_alta/informe.md
cd69eee4a32738881739b254981e1fa823c4ad400f3d0e34e7506c98086b234d  research/packets/precision_alta/alcance.md
c0e333131eef67bb9987f9fe0523800a860e223ad83b43f02e21c785eabb6d8a  research/packets/precision_alta/verificar.py
cdaa338fc1c8e33f5ebb395b95af8a5d1bb81b488f8227e644367385eee7f05a  research/packets/secuencia/informe.md
e2f2d1d91c2d6f2a041a27ab07aa62ef7875d0f26a13998a75ffe17780090d98  research/packets/secuencia/alcance.md
5061bb46222dfb2f1b28627ebfd4c7415e233e6f603ce4b650b6880632348326  research/packets/secuencia/verificar.py
4071ee622e6eafa637e47b713f0dbc628e194d59fe828a4bd59073c56182830d  research/reviews/puntuacion/informe.md
2cadf180bdd1454df0d553ad53272a25da9c425c615f77c4dc451307f1423e1d  research/reviews/listas_globales/alcance.md
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
913951bf2a147a9d5465ad93f952122b6e8e488124c2cd2275c92bdfbd0df52b  research/packets/precios/alcance.md
9868ffa1616dc16d3aa8cea481093034b581424bf950cadd55333b01d836b546  research/reviews/lectura_global/nota.md
2dd257c92498826989efdf4559c9668b670f3278cb078ab74de8011dd2a8c8ae  AGENTS.md
eac88c06f9ac4b227fab1d6b950d2f2dfb14af619fd30d8c8e989ff337be67ed  autoresearch.md
dfefc8f5daad1c91e8c29ed78535d1032e1dc96ebe6024f30eb7f3a84c119d2c  docs/research/agent-procedure.md
7cf00230242d94ed66c06ae4c43d780f552eca90ce040c1b84933be84033a7ed  tools/check_public.py
5c08d99c8eac353946cfdfd5f81966e74d3a5f535f8a3b666bb8d3bd2df32238  tools/verification/packet_gate.py
```

Cambió el estado. Comprobé los SHA-256 en el orden copia y `main`.

```text
docs/STATE.md
60d55d85a43519afbbd7925ad8d203d7ea43b6564a121c9f5fb9a5a91cf12cc3
3bf685fbfae60ee0a8e455a867f2a0e98fa885b5283f1c19126e10fd9c7134fd
docs/research/priority-state.json
556ba71ac0058ee3bcebd910a17ac9e676681aa06fc9b0fd0f1c31394100b77c
8f842c5a1e001b651e6d2d2c7f06dd526b41c36536f69d7368b84b51d93f2000
```

Las versiones 103 y 104 incorporan B-280 y B-285. Contrasté §3 con el nuevo `research/packets/ofertas_reales/alcance.md` de `main`, SHA-256 `99cfa1dbb14f9e1faf4b8cc80729bcbfb48007ce9e426e7a6e8cafe6d5b2ea41`. Se conserva la distinción entre bandas adelgazadas y completas. No se usa un teorema sobre los polos.

Controles de entrega desde la raíz de la copia.

```sh
git diff --check
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/consultas_distintas --allow-no-receipt --strict-warnings
```

Los tres dieron código 0. Se comprobó también el espacio en blanco de ambos ficheros nuevos mediante `git diff --no-index --check` frente a `/dev/null`. Se deja el paquete sin recibo, sin cambios de Lean y pendiente de revisión independiente. El siguiente ensayo y la limitación matemática se indican al final de §7.
