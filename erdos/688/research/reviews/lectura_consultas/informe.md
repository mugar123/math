# B-287 · Revisión de las consultas distintas y la identificación de clases

Codex, revisión matemática independiente de la producción de Codex `consultas_distintas`. Lote 164, `lectura_consultas`, 27 de diciembre de 2026 UTC. Base `79c58a7de07d720e2a01a450d71b9883a25aa7e5`, copia y referencia local inicial `f17f088de230ce4b77e086ad2e8277174c2e9954`, rama `r20/lectura_consultas`, versiones 106/13/211. Clave de la ficha `f29d6679723acb470a5e9b881da67897f0f616e1afaba5172db377925b7a3f67`. Sin remoto.

**Pregunta inicial.** Para cada tabla de una clase por primo fijada de antemano, con las bandas y pérdidas del [informe de autor](../../packets/consultas_distintas/informe.md), ¿valen el descarte de coincidencias de (6) y las cuotas de (16) con la información indicada? En el problema 688 importa impedir una sucesión con cortes tendentes a $1/e$ y $o(n)$ huecos. Mi primer ensayo fue buscar en un mismo sitio varias etiquetas altas, intercambiar recuentos de incidencias y de sitios y modificar una franja final sin tocar la palabra. Daría por concluida la revisión al justificar o separar los pasos de (1)–(26), incluida la extrapolación por cardinal, y reproducir los controles de ambos signos.

**Dictamen.** Favorable como prueba escrita a (1)–(26) en sus respectivos dominios, con las precisiones de los §§2 y 5 sobre el centrado y la variante de una sola visita. El verificador de autor ya aplica en esta variante la versión correcta de (22). Los presupuestos, las tres cuotas de la tabla y la recuperación por masa subsisten. En un extremo superior prescrito la fracción de primos acertados podría tender a cero aun recuperando casi toda la masa recíproca. En §7 doy la justificación, incluso frente a una elección de palabra posterior a la tabla. El ensayo del §8 es una propuesta de este lector, separada del dictamen. No se obtiene un margen bajo $1/e$.

| Fuente exacta de B-287 | SHA-256 |
|---|---|
| [Prueba de autor](../../packets/consultas_distintas/informe.md) | `7a3e76539c3eec393d70289fbc9d06f149cba536a4481acde2f382e63400570d` |
| [Programa de autor](../../packets/consultas_distintas/verificar.py) | `4b7bf7edf8182d4feca800d671cc5a83dcd30da343860105d2ece7608fd3aff6` |
| [Recibo](../../packets/consultas_distintas/gate0_receipt.json) | `b575efc61a8d790d5103fab17eedd1a52a912acfd6eab1f31c39d90cd71eabae` |

## 1. Qué se supone y qué se aprende

Trabajo en $I=\{1,\dots,n\}$, $Ef=n^{-1}\sum_I f$. Cada primo tiene una clase $C_p=C_{p,a_p}$ con indicador $X_p$. Para un conjunto de primos $F$ uso $s_F=\sum_F1/p$, $D_F=\sum_F X_p$, $U_F=1_{D_F>0}$ y $w_F=E(D_F-U_F)$. Las progresiones incluyen ambos extremos enteros que les correspondan. Una clase tiene $n/p+O(1)$ sitios. Para primos distintos el resto chino da $n/(pq)+O(1)$ cruces. En ambos casos el error absoluto es menor que uno y es uniforme en las clases.

La divisibilidad por los primos de $(m,2m]$ del binomial central da $\sum_{p\le x}\log p=O(x)$ por duplicaciones. Por encima de $\sqrt x$ esto implica $\pi(x)\ll x/\log x$. La cota contraria sigue de $\binom{2m}{m}\ge4^m/(2m+1)$ con $m=\lfloor x/2\rfloor$, pues cada potencia de un primo añade cero o uno a la valuación, y el primo entero aporta a lo sumo $\log(2m)$ al logaritmo. En el logaritmo del factorial los errores de suelo para los primeros exponentes suman $O(x)$ y las potencias superiores cuestan a lo sumo $x\sum_{d\ge2}\log d/(d(d-1))$. Así $\sum_{p\le x}(\log p)/p=\log x+O(1)$. Por Abel, al tomar el intervalo abierto a izquierda $(n^r,n^t]$ de primos se obtiene $s=\log(t/r)+O(1/\log n)$ uniformemente para $r$ separado de cero y $r\le t\le1$.

Con $h$ huecos y todas las clases de $(n^{c_n},n]$ se cumple
$$
 1-h/n+w_{\rm total}=-\log c_n+O(1/\log n)
$$
si $c_n\to1/e$. Luego $h=o(n)$ obliga a pérdida $o(1)$ en toda subfamilia. Si el límite superior de los supremos fuese $1/e$, se podrían tomar cortes factibles a distancia decreciente de esos supremos en una subsucesión. Excluir las sucesiones anteriores mejoraría la cota estrictamente. Por otra vía, una pérdida $\ge\eta>0$ en dos bandas fijas contenidas en el corte $c=\exp(-1-\eta/2)$ dejaría $\ge(\eta/2-o(1))n$ huecos en él para **toda** elección y excluiría por monotonía todo corte mayor. Ninguna de esas exclusiones se deduce de clasificar los residuos.

Distingo las dos lecturas del paquete.

* En §§1–4 del autor las bandas enteras $S,Q$ tienen extremos en exponentes $(u,v]=(0{,}368,0{,}369]$, $(a,b]=(0{,}501,0{,}502]$. Se conocen las clases de **todo** $Q$ para (1), incluso las de etiquetas ausentes de la muestra. Si se usa (11) se conocen además las de $P$. Con $j=1,2$ por separado, $\ell=\log n$, $\beta=\ell^2 n^{-0{,}129/j}$, $L=n^{0{,}064}$, $j+1\le m\le L$ entero, se tiene $\beta L=o(1)$ incluso para $j=2$. El número de etiquetas de la muestra es asintótico en probabilidad a $\beta |Q|$ y su masa a $\beta\sigma$, $\sigma=s_Q\to\log(b/a)>0$. Las varianzas respectivas son a lo sumo $\beta |Q|$ y $\beta n^{-a}\sigma$, despreciables frente a los cuadrados de esas medias. Las potencias $0{,}373$ y $0{,}4375$ de la longitud no incluyen la lectura del resto de $Q$. Si $w\to0$, $\rho=\max(w^{1/11},\ell^{-1/100})$ permite tomar $m=\lceil\rho^{-9}\rceil$, con $mw=O(\rho^2)$.
* En §§5–7 del autor, para cada tabla fijada y cada $K$ público prefijado, bastan dos muestras. Ningún dato entregado de esas muestras pertenece a la banda interrogada $\mathcal R=(n^{0{,}368},n^{0{,}499}]$. El sorteo de las etiquetas es ajeno a las clases y sus respuestas son las de la entrada, incluyendo en el coste cada etiqueta y su respuesta. La misma palabra funciona para todos los residuos y prefijos de (16). La afirmación de probabilidad tendente a uno es por tabla, con errores uniformes según las pérdidas. Elegir la tabla después del sorteo cambia la afirmación.

## 2. Reconstrucción del momento y de la clasificación

Para $d=D_Q(x)$ en $[m,L]$ y $k$ etiquetas del sitio sorteadas se cuentan $(d-k)1_{k=j}+k1_{k=j+1}$ consultas con exactamente $j$ compañeros. En cada consulta se omite su propia moneda. La probabilidad es $\pi_d=\binom{d-1}j\beta^j(1-\beta)^{d-1-j}\gg_j(\beta d)^j$. Así la suma $N$ de (1) tiene esperanza de sorteo $d$. Para $d<m$ vale cero y para $d>L$ vale $d$ siempre, aunque no haya visitas. Es esencial conservar el regalo en la última región. Escribo
$$
 B=D_Q1_{D_Q<m},\qquad F=N-D_Q+B .
$$
El ruido $F$ tiene esperanza cero en cada sitio. Por Cauchy, en la zona activa $\mathbf E F^2\le d^2/\pi_d\ll_j\beta^{-j}d$. Dos sitios distintos no pueden tener dos etiquetas altas comunes, ya que el producto de estas excede $n$. Si comparten $r$ y ambos son activos, el término de la consulta $r$ es independiente de $\xi_r=1_{r\in T}$. En los otros $d-1$ términos la probabilidad condicional de incluirla dados los $j$ aciertos es $j/(d-1)$. Por tanto $\mathbf E[F(x)(\xi_r-\beta)]=j-(d-1)\beta$. Proyectar en esa única moneda y usar la independencia condicional da (4), con denominador $\beta(1-\beta)$. Sin etiqueta común o con un sitio inactivo la covarianza se anula.

Para $T_pf(z)=pE(1_{C_{p,z}}f)$, la media de $T_pf$ en los residuos vale $Ef$ exactamente. El producto de dos entradas del cuadrado no centrado lleva factor $p1_{p\mid x-y}/n^2$ tras sumar en $z$ con peso $1/p$. La diagonal cuesta en esperanza $O(n^{2v-1}\beta^{-j})$. Si $x\ne y$ comparten $r$ y $p\mid x-y$, hay como máximo $2n/(pr)$ opciones de $y$ dado $x\in C_r$. Usando $\sum_r |C_r|/(nr)\ll n^{-a}$ y (4), el resto cuesta $O(n^{v-a}\beta^{-1})$. Los exponentes máximos de estas dos cantidades son $-0{,}133$ y $-0{,}003$. Se obtiene (5), y también $|EF|=o(1)$ con probabilidad tendente a uno por Cauchy en una fila. Para las medias de (2), $EB=\sigma+O(w_Q+n^{b-1})$ por $d1_{d\ge2}\le2(d-1)_+$. Resultan $\overline Z_p=1+(EF-EB)/\sigma$ y $\overline R_p=EN/\sigma$, independientes de $p$ y ambas $o(1)$ si $mw_Q=o(1)$.

Para retirar sumandos incluso antes de la cancelación entre etiquetas, $A(x)=\sum_q |N_q(x)-X_q(x)|$ se anula si $d>L$. En los demás sitios $A\le N+d$. El segundo momento puntual queda acotado por $O((\beta^{-j}+L)d)$ y en sitios distintos con etiqueta común $\mathbf E A(x)A(y)\ll L^2+\beta^{-1}$ al desarrollar el producto mediante (4). El núcleo centrado es $(p1_{p\mid x-y}-1)/n^2$. Para el $-1$ basta $\sum_r |C_r|^2/n^2\ll n^{-a}$. Con los recuentos anteriores, el coste absoluto esperado de todos los pares con alguna etiqueta común, incluida la diagonal no nula, es
$$
 O\big(n^{2v-1}(\beta^{-j}+L)+n^{v-a}(L^2+\beta^{-1})\big)=o(1).
$$
El exponente de $n^{v-a}L^2$ es $-0{,}004$. Markov permite la retirada de (6) sin hipótesis de pérdida. La suma que queda conserva el signo del núcleo.

**Precisión para (7).** Si $\mathcal M$ denota la suma en $p$ de las varianzas uniformes en $z$, Parseval identifica $\mathcal M(Tf)$ con la suma de $|E f(x)e^{-2\pi i h x/p}|^2$ en las frecuencias $0<h<p$. Para una familia de separación circular $\Delta$ y cardinal polinómico, sobre $M$ enteros consecutivos, las sumas fuera de la diagonal del Gram normalizado son $O(\ell/(M\Delta))$, ordenando por distancia y sumando la serie geométrica en módulo. Por Cauchy y dualidad esto controla también la norma cuadrada del análisis. Agrego cero y resto el cuadrado de la media. Con $M=n$, $\Delta=n^{-2v}$, resulta la forma general
$$
 \mathcal M(Tf)\le E|f-Ef|^2+O(n^{2v-1}\ell)\,E|f|^2 .
$$
Para $B$ vale $EB^2=EB+O(mw_Q)=\sigma+o(1)$. La varianza tiende a una constante positiva y se obtiene la forma multiplicativa impresa. Se cumple también para el $V$ de (11), con $v$ reemplazado por $\max(v,v')$. Para una función constante no nula, si $p\nmid n$, $T_p1$ no es constante. Por eso no extendería la forma multiplicativa a toda función. De $Z=1+T(F-B)/\sigma$, (5) y la desigualdad triangular sale la afirmación de (2) para $Z$.

Para $R-Z=T D_Q/\sigma-1$ expando $D_Q-\sigma$ en las frecuencias $k/q$, $0<k<q$. El coeficiente tiene módulo $1/q$, con suma de cuadrados $\le\sigma$. Entre las dos familias de frecuencias el vecino más cercano cuesta $O(n^{v+b-1})$, por separación $1/(pq)$. Para el resto valen $O(n^{2b-1}\ell)$ por fila, $O(n^{2v-1}\ell)$ por columna. El producto de las dos cotas completas es $o(1)$ por $v+3b-2=-0{,}125$. Cauchy con pesos absolutos da norma $o(1)$. La frecuencia cero cuesta $o(1)$ por la fila de Gram correspondiente. Esto prueba $\mathcal M(R-Z)=o(1)$ y completa (2). El error uniforme $O(n^{v+b-1}/\sigma)$ del resto chino sería insuficiente por sí solo al sumar sobre todos los residuos.

**Admisión.** Con $w=w_{S\cup Q}$ y $mw=o(1)$,
$$
 \sum_{p\in S}p^{-1}T_p B(a_p)=ED_S B\le m ED_S U_Q\le mw.
$$
En (5) también se puede restringir a las propias. Markov y el redondeo puntual dan $R_p(a_p)\ge1-o(1)$ salvo masa $o(1)$. Al tomar $\epsilon\downarrow0$ suficientemente lenta cada opción de (8) cuesta al menos $(1-o(1))/p$ en (2). Para $\epsilon$ fija se conserva el divisor $(1-\epsilon)^2$. No se afirma que cualquier tolerancia decreciente retenga las propias.

En una consulta $q$, dos sitios distintos usan conjuntos disjuntos de monedas tras omitir la de $q$. En (9) cada sumando es $\ll pq/(n\beta^j)\ll\ell^{-2j}$ y la media de la suma es $\le1+pq/n$. Para independientes en $[0,M]$ de media total $b_0$, $e^u\le1+u+u^2$ en $|u|\le1$ da momento exponencial centrado $\le\exp(t^2Mb_0)$ para $|t|M\le1$. Con $t=\pm x/(2M(b_0+x))$ resulta (10). Para $x=\ell^{-1/4}$ el exponente en módulo es $\gg\ell^{2j-1/2}$ y admite unión sobre todos los triples. La entrada verdadera pasa en casi toda la masa producto, pues los faltantes de la derecha suman $ED_S B$ con pesos $1/(pq)$. Esto no fuerza un conjunto de primos buenos que valga en cada consulta sin excepciones.

**Prueba auxiliar.** Para la banda baja disjunta $P$ de masa $t$ separada de cero, $v'<1/2$, ahora $m w_{S\cup P\cup Q}=o(1)$. Sean $G=(D_P-U_P)/t$, $J=1-B/\sigma$. El recuento de pares y $(D_P-U_P)^2=D_P(D_P-1)-(D_P-U_P)$ dan $EG=o(1)$, $EG^2=1+o(1)$. Además $EGB\le m ED_PU_Q/t=o(1)$, luego $EGJ=o(1)$ y $EJ^2=(1-\sigma)/\sigma+o(1)$. Para $V=(1-\sigma)G+\sigma J$ queda $EV=o(1)$ y $EV^2=1-\sigma+o(1)$. En $S$ se reemplaza $R_p$ por $T_pJ$ fuera de masa $o(1)$ por (5) y los errores puntuales. Las propias cumplen además $T_p G(a_p)\ge1-o(1)$ fuera de masa $o(1)$ porque $ED_SU_P=o(1)$. En $P$, sobre la clase propia, $D_P-U_P$ es exactamente el grado de las demás, y el resto chino da $T_p G(a_p)=1+o(1)$ uniforme. $ED_PB=o(1)$ garantiza la prueba de $J$ salvo masa $o(1)$. Estas últimas clases consumen $t-o(1)$ del momento de $V$ en $P\cup S$. Al exigir ambas pruebas con tolerancia decreciente lenta quedan $1-\sigma-t+o(1)$ para $S$, como en (11). Para dos cortes $m_i$ el cuadrado de la diferencia de los $B_i$ cuesta $\le2\max m_i\,w_Q$ en media. Las dos tablas centradas se aproximan en la misma norma por (5) y la versión aditiva de (7). No cabe sumar dos presupuestos independientes.

## 3. Falsación de la ampliación sin centrar

En [B-284 §4 y final de §5](../../packets/ley_opciones/informe.md) se trataba un prefijo de masa decreciente, con elecciones de clases según una ley, y con los borrados en la definición de los compañeros. Allí las excepciones de $p$ pueden depender de la consulta y de la opción. Restaurar los sitios borrados solo asegura **al menos** $j$ en el paso de comparación. Aquí las filas altas están fijadas y se verificó la independencia necesaria para el grado exacto. Los $d>L$ de (1) pueden aportar señal sin compañero. El resultado centrado no es el segundo momento ordinario de las listas de B-284. En la frase posterior a (12) entiendo «ensayo de (13)» referido a **B-284 (13)**. El (13) de B-287 es la conclusión de la falsación.

Si todas las clases altas pasan por un punto común de $I$, solo allí hay grado $\ge2$. Eventualmente el grado supera $L$ y el aporte a $R_p(z)$ es $\le p|Q|/(n\sigma)=o(1)$. Para las listas adelgazadas de [B-280](../../packets/ofertas_reales/informe.md) se dispone de $s_{S_0}\sim\rho^{12}$ frente a $w_{P_0}\sim\rho^2/2$. El error $mw$ del argumento de admisión con esa pérdida no es pequeño respecto de $s_{S_0}$. Si en el patrón hay $R_0$ centros menores, a lo sumo dos coinciden por residuo y se omiten hasta dos. Con $M\le R_0+2$ resulta carga uniforme $\le2(R_0+2)/(R_0-2)$. Esta estimación condicional tampoco da el grado de las clases elegidas una por primo. Los dos contrastes respetan la distinción de dominios.

Rehice (13) con los parámetros de (12), $d_0\to\infty$ y $d_0=n^{o(1)}$. Cada $j$ usa su propia construcción.

1. Por las cotas bilaterales para $\pi$ hay $\gg n^a/\ell$ primos en $(n^a,Cn^a]$ eligiendo $C$ fijo grande. Caben en $Q$ eventualmente. Al partir en trozos enteros de longitud $\lfloor n^{1-a}/(8C)\rfloor$ salvo el último, alguno con extremo izquierdo $U$ contiene $\gg n^{1-a}/\ell$ primos. Entonces $1\le qr-U^2\le n$ en él, pues el aumento máximo es $\le 2Cn^a n^{1-a}/(8C)+O(n^{2-2a})$. Se eligen grupos disjuntos $J,R$ de los tamaños declarados. Para $M=|R|$ el exponente es $0{,}372$ o $0{,}4365$, ambos menores que $1-a$. La clase $-U^2$ en ambos grupos da sitios $qr-U^2$ distintos por factorización. La traslación en el índice $y$ de la fila alta equivale al mapa invertible $r\mapsto qr-U^2$ en los residuos de $p$.
2. En la pieza corta, Parseval y el Gram de §2 aplicado a $1_R$ dan $\sum_{p\in S}p\sum_z(m_{p,z}-M/p)^2\ll(n^{1-a}+n^{2v}\ell)M$. Una fracción $f_p$ de residuos con menos de $M/(2p)$ cuesta al menos $f_p M^2/4$. Luego $\sum f_p/p=o(1)$ por $2v-u-0{,}372=-0{,}002$. La fracción vale también después de cada mapa afín.
3. Los grupos $J,R$ están en la mitad inferior. Excluirlos no cambia la masa límite de esa mitad, ya que $s_J=O(n^{1-2a}/\ell)=o(1)$ y $s_R\le\beta\sigma/8$. La masa de cada mitad supera eventualmente $0{,}49\sigma$. Con la probabilidad de la fuente en $Q_-$, positiva y comparable a $\beta$, y $\beta$ en $Q_+$ se obtiene exactamente la media de masa deseada. $|Q_+|\sim|Q|$ y $M=o(\beta|Q|)$ dan el cardinal medio. Las dos variaciones relativas tienden a cero en probabilidad como en §1. Fijo así $R'$ con $s_{R'}\asymp\beta$ y sorteo **solo** sus clases.
4. Si $h\ge M/(2p)$ son los sitios iniciales para $p,z,q$, en $j=1$ una fracción esperada $\le s_{R'}$ se estropea. En $j=2$ un sitio marcado por $R$ precisa una marca más. La media del número de sitios alcanzados por $R'$ es $\mu=h(1-\prod_{r\in R'}(1-1/r))\sim h s_{R'}$. En dos sitios de la misma fila, $r$ no puede acertar ambos. La probabilidad de que eluda ambos es $1-2/r\le(1-1/r)^2$. El producto en $r$ y el paso a complementos dan covarianza no positiva para los aciertos. La varianza de la cuenta es $\le\mu$, donde $\mu\gg\beta^2 n^a/p\ge n^{0{,}003+o(1)}$. Las marcas dobles de $R'$ cuestan $O(hs_{R'}^2)$ en media. Chebyshev y Markov dan $\gg h\beta$ sitios útiles con probabilidad $1-o(1)$. Para ambos $j$ el cociente frente a la cuota es $\gg n^{2a-1}/d_0^j\to\infty$.
5. Se fija un resultado con fallo $o(1)$ al promediar $p$ con $1/(ps_S)$, $z$ uniforme y $q$ uniforme en $J$. Por unión lo mismo vale para dos consultas distintas. Ninguna etiqueta ajena a la palabra salvo $q$ incide en $qr-U^2$ porque tendría que dividir $qr$. Cada sitio tiene exactamente $j$ compañeros y descarta a lo sumo $j$ sitios de la otra consulta por compañero común, pues $q'r>n$. Incluso se puede reservar primero la cuota redondeada de una fila y luego la de la otra sin etiquetas compartidas, por la holgura divergente. Pasar de la media en $z$ a la suma gana $\ge n^u$ y pasar de la media en las dos consultas a los pesos gana $\gg |J|(|J|-1)n^{-2a}$. El exponente final es $u+2-4a=0{,}364$.

Los productos próximos de [B-276 §7.1](../../packets/muestra_comun/informe.md) y B-280 (11) se usan aquí con el reparto en residuos **de otros primos**. Se refuta el mayorante ordinario con todos los residuos para palabras adversarias. La masa de $J$ tiende a cero y, con el sorteo de §1, se esperan $O(\beta n^{1-a})=o(M)$ etiquetas en la pieza. No se contradice una estimación con alta probabilidad ni la búsqueda de una sola clase por primo.

## 4. La primera parte de la palabra y el reparto

Conservo $L_0=\lceil10\log_2(2n)\rceil$ y las bandas del autor
$$
 A=(n^{0{,}3679},n^{0{,}36795}],\quad
 \mathcal P=(n^{0{,}36},\sqrt n/L_0],\quad
 \mathcal R=(n^{0{,}368},n^{0{,}499}].
$$
Se supone $A\cup\mathcal R\subseteq P_0\subseteq\mathcal P$, $H\subseteq(\sqrt n,n]$ prefijado, $w_{P_0\cup H}=o(1)$. No se necesita cubrir para (16). Pongo $s=s_A\to\log(0{,}36795/0{,}3679)>0$, $B_0=(\max A)^3/n>1$ eventualmente y $\delta=1/\lceil\sqrt{L_0}\rceil$. La ley de las dos listas independientes de $m_0=\lceil256\sqrt{B_0}L_0/\delta^2\rceil$ extracciones con reposición es $1/(sp)$. El tamaño total en bits es $O(n^{0{,}051925}L_0^3)$ porque $(3\cdot0{,}36795-1)/2=0{,}051925$ y cada par de primo y residuo cuesta $O(L_0)$. El orden y las repeticiones se determinan por ese sorteo, sin reordenar según las clases ocultas.

Reproduzco el argumento decisivo de [B-190 §§3–4](../../packets/recuperacion/informe.md). Para $\iota$ una pareja de índices de las dos listas, con primos $p,h$ distintos, $F_\iota=s^2 ph X_pX_h/m_0^2$, y cero si coinciden. Al sumar $F=\sum_\iota F_\iota$ y promediar el sorteo se obtiene $D_A(D_A-1)$ punto por punto, y para $F/D_A$ se obtiene $g_A=D_A-U_A$, con $0/0=0$. En las dos medias espaciales las entradas antes de la división por $m_0^2$ están en $[0,2]$. Hay $\le2m_0^3$ pares de entradas con algún índice compartido. Las demás son independientes, aunque una realización pueda repetir etiquetas. La varianza de cada media es $\le8/m_0$, con coste de fallo conjunto $\le16/(m_0\delta^2)$.

Para $t\in A$ y el residuo $b$ uso la matriz $s^2 pht E(X_pX_h X_{t,b}/D_A)$ con ceros si alguna etiqueta se repite. Las tres distintas dan a lo sumo un sitio porque $3\cdot0{,}3679>1$. Esta matriz tiene entradas $\le B_0$ y medias por filas y columnas $\le2$, pues al sumar en $h$ se cancela el factor $h$ y los indicadores restantes suman $\le D_A$, quedando $\le spt EX_p X_{t,b}$. La media doble es $\le t E X_{t,b}g_A$. Por (10) al promediar $m_0$ términos el exponente se multiplica por $m_0$. La primera lista controla la media de las medias de fila con incremento $\delta$ y cada columna con incremento $x=2+8B_0L_0/m_0$, pagando $\le e^{-L_0}$ por prueba, pues $m_0\delta^2\ge24L_0$ y $m_0 x/(8B_0)\ge L_0$. Condicionada la primera lista, la cota de columna es $M'=4+8B_0L_0/m_0$ y la media a comparar es $\le2+\delta$. Para el segundo incremento $\delta$ basta
$$
 16L_0 M'=64L_0+128B_0 L_0^2/m_0\le64L_0+\sqrt{B_0}L_0/2\le m_0\delta^2.
$$
Al sumar en todas las columnas y residuos el fallo adicional cuesta $\le n^2(n+2)e^{-L_0}=o(1)$. Así (18) vale simultáneamente.

Para calcular $G$ solo se requiere $F_\iota$ y el universo $A$. Con los símplices, $f$ y $f^\iota$ de §5.1 del autor, el potencial es $E\sum F_\iota\log(2+f^\iota)$. La dirección de mayor derivada se calcula separadamente por primo con desempate público. La cota $EF\le2$ y la pendiente de $f^\iota$ de módulo $\le|A|$ dan segunda derivada en módulo $\le2|A|^2$. Si la derivada supera $\delta$, avanzar $\delta/(2|A|^2)$ mejora al menos $\delta^2/(4|A|^2)$. Hay a lo sumo $8|A|^2\log(2+|A|)/\delta^2$ avances. El punto y la mezcla de vértices se conservan con denominador común que divide una potencia del denominador del paso, de exponente a lo sumo el número de pasos. Los gradientes son sumas de un número polinómico de racionales de longitud polinómica. Para $L_0$ se compara con $(2n)^{10}$, para $m_0$ se comparan cuadrados y para las bandas racionales se comparan potencias enteras. No se necesita evaluar el logaritmo del potencial.

Al parar $G$ es la mezcla de los excesos de los vértices registrados. Sobre $F_\iota>0$ las dos etiquetas son reales y ambas aciertan, de modo que el competidor verdadero aporta $D_A-2$ en las coordenadas restantes. Esta igualdad usa la coherencia de las extracciones señalada en el [dictamen sobre B-190](../puntuacion/informe.md). La derivada de parada da $E\sum F_\iota D_A/(2+f^\iota)\le EF+\delta$. Por $y+y^{-1}\ge2$,
$$
 E\sum F_\iota f^\iota/D_A\ge EF-\delta-2E(F/D_A)
 \ge E D_A(D_A-1)-2w_A-4\delta .
$$
Por la última parte de (18) con pesos $z_{t,b}/t$ el primer miembro es $\le E g_A f+2s\delta$. Como $0\le f-G\le1$, sigue $E g_A G\ge s^2-o(1)$. El segundo factorial de cada vértice es $s^2+o(1)$ uniformemente, de modo que por convexidad $EG^2\le s^2+o(1)$. Resultan $E(G-g_A)^2=o(1)$ y $EG=o(1)$. Esta recuperación del exceso, por sí sola, no garantiza el acierto de las clases de la entrada.

**Por qué la partición de (19) es pública.** Para $p\in A$, $T_p g_A(a_p)=s+o(1)$ al contar las demás clases. Para $p\in P_0\setminus A$ se obtiene $s-T_p U_A(a_p)+o(1)$ con error uniforme $O(|A|/\sqrt n+1/\min A)$. El coste agregado del sustraendo sobre estos últimos es $\le w_{P_0\cup H}$. El error agregado de sustituir $g_A$ por $G$ es $\le E D_{P_0}|G-g_A|=o(1)$ por Cauchy, ya que $ED_{P_0}^2=O(1)$ por el resto chino. Hay una tolerancia $\theta\to0$ para la cual el prefijo de precios $T_pG(z)/s\ge1-\theta$ contiene todas las verdaderas salvo masa $o(1)$.

Para cualquier subfamilia del prefijo de masa $c\le3$, contando $1/p$ por clase, sean $D'$ su grado y $w'$ su pérdida. Las clases distintas del mismo primo no se cruzan y cada pareja de primos distintos cuesta a lo sumo $(1+L_0^{-2})/(pq)$ en media. Por tanto
$$
 s(1-\theta)c\le EGD'\le EG+\sqrt{EG^2}\sqrt{(1+L_0^{-2})c^2-w'}.
$$
Pasar a límites de $c,w'$ en cualquier subsucesión convergente da $w'=o(1)$ uniformemente. No se llega a masa dos, pues el primer prefijo que la alcanzase tendría $c\le3$ y $w'\ge(1-\max\mathcal P/n)c-1\ge1-o(1)$. Así la pérdida de todo el prefijo es $o(1)$. Se ordenan **todas** las clases de $\mathcal P$ por precio y desempates fijos, dando cada sitio a la primera que lo contiene. Cada incidencia desplazada de una verdadera del prefijo se paga en la pérdida del mismo prefijo. Las omitidas cuestan $o(1)$ por su masa y el redondeo. Esto prueba (19). Aunque $\theta$ dependa del error real, solo se usa para la prueba. El algoritmo no conoce $\theta$, $P_0$, $w$ ni la identidad de las verdaderas en $\mathcal R$.

## 5. Una muestra alta y el presupuesto común

Con $1\le K\le n$ entero fijo antes del sorteo se retiene cada $q\in H$ con probabilidad $\alpha_q=\min(1,L_0^2 K/q)$ independientemente de las dos listas bajas y de los demás $q$. El cardinal tiene media y varianza $\le K L_0^2 s_H$. Como $s_H\le\log 2+o(1)$, Chebyshev da cardinal $\le2K L_0^2$ salvo probabilidad $O(1/(K L_0^2))$. Enviar la longitud y las parejas primo y clase en orden creciente cuesta $O(K L_0^3)$ bits. $K$ cabe también en $O(L_0)$ bits. No se envían índices de éxitos, la lista de primos acertados ni correcciones. Para $H$ público el lector ni siquiera necesita enumerar sus elementos ausentes. Los recuentos en $I$, fracciones de (20) y comparaciones se hacen en tiempo polinómico en $n$ por palabra, no se afirma lo mismo al recorrerlas todas.

Fijadas las celdas, para $i=(p,z)$ sea $b_i=p|V_i|/n$, $H_p=\{q\in H:pq\le nK\}$ y $M_i=(p/n)\sum_{V_i}D_{H_p}$. El estimador $\widehat M_i$ de (20) es insesgado. Para cada moneda no determinista su contribución es a lo sumo
$$
 \frac{1/q+p/n}{\alpha_q}=\frac{1+pq/n}{L_0^2 K}\le2/L_0^2.
$$
Con $\eta=1/\lceil L_0^{1/4}\rceil$, para $M_i\le3$ aplico (10) con $x=\eta$. Para $M_i>3$ el fallo relevante es $\widehat M_i<2$ y basta la cola inferior con $x=M_i-2$. Al restar los deterministas la media aleatoria es $\le M_i$. El exponente en módulo es $\gg L_0^{3/2}$ en ambos casos. Se puede sumar sobre todas las $\le n^2$ clases y aun sobre $O(\log n)$ valores de $K$. Así vale (21). La función que da $c_i$ descuenta $\eta$ **antes** de la parte positiva. Ya que $b_i\le1+p/n<2$, se puede reemplazar $\widehat M_i$ por $\min(2,\widehat M_i)$. De (21) se obtienen
$$
 c_i\le(b_i-M_i)_+\le b_i-U_i,\qquad
 1-c_i\le(1-b_i)_++M_i+2\eta,\qquad
 U_i=\frac pn |V_i\cap\{D_{H_p}>0\}|.
$$
Descontar $\eta$ evita un error por cada falsa que habría que sumar sobre todos los residuos.

Para las propias, el primer sumando de la segunda cota cuesta en masa a lo sumo la pérdida de (19) más $|P_0|/n$. El total de los $M_i$ con pesos $1/p$ es $\le ED_H U_{P_0}\le w_{P_0\cup H}$, pues las celdas son disjuntas y cada acierto alto en la unión inferior se paga con exceso. Cobrarlo en todas las clases sin la adjudicación daría $ED_H D_{P_0}$ y perdería esta justificación. El último error suma $\le2\eta s_{P_0}$. Queda la primera línea de (16).

Las celdas de **todas** las verdaderas de $P_0$ ocupan $(s_{P_0}+o(1))n$ sitios. Para $1\le X\le n$, $H_X=\{q\in H:qX\le nK\}$ tiene unión de tamaño $(s_{H_X}+o(1))n$ uniformemente por (14) y $\pi(n)/n=o(1)$. La intersección con las verdaderas ocupa $o(n)$ por la misma pérdida. Para $p\le X$ vale $H_X\subseteq H_p$. La suma de $c_i/p$ de las falsas en ese prefijo cabe en el complemento de ambas uniones por disjunción y la primera cota. Es la segunda línea de (16) para todos los $X$ con un único error uniforme. No se usa un nuevo sorteo al cambiar $X$.

**Precisión y falsación de una lectura de (22).** Si en cada sitio visitado se toma el máximo de los pesos $1/\alpha_q$, la primera cota que se conserva es $c_i^{\max}\le b_i-U_i$. Para probarla fijo en cada sitio cubierto su menor etiqueta en $H_p$ y solo cuento su impacto ponderado si fue seleccionada. Esta suma auxiliar no supera la obtenida por máximos. Es suma de variables independientes por etiqueta con la misma cota para las aleatorias y media $U_i$. La cola inferior da la cota indicada. La suma por máximos tampoco supera la suma de todas las visitas, así que sigue valiendo la cota de $1-c_i^{\max}$ con $M_i$. El lector no recibe la etiqueta auxiliar. No se necesita ni se obtiene aquí $c_i^{\max}\le(b_i-M_i)_+$.

Para distinguir ambas lecturas, en $n=119$ tomo una celda completa $V=C_{7,1}$ con 17 sitios. Las siete filas de $19,23,29,31,37,41,43$ toman el residuo uno. Como $7q>119$, solo tocan la celda en el sitio 1. Para $K=n$ todas las probabilidades son uno, $L_0=79$ y $\eta=1/3$. Entonces
$$
 b=1,\quad M=7/17,\quad U=1/17,\quad
 c^{\max}=31/51>10/17=(b-M)_+,\quad c^{\max}\le16/17=b-U .
$$
Es un contraejemplo algebraico al paso intermedio con multiplicidad. No representa bandas asintóticas. El [control de autor](../../packets/consultas_distintas/verificar.py) en sus líneas 213–228 ya exige el complemento de la unión en ambas variantes. Esta precisión no cambia (16), (24) ni (26).

## 6. Clasificación, cifras y comparación

Sea $\lambda=999999/1000000$ y $\mathcal C_p=\{z:c_{p,z}\ge\lambda\}$. La masa de verdaderas ausentes es $\le\sum_{P_0}(1-c_{p,a_p})/(p(1-\lambda))=o(1)$. Para $Y\subset P_0\cap[1,X]$ de masa separada de cero y $k$ entero positivo fijo, con la propia presente pero más de $k$ opciones se gastan al menos $k\lambda/p$ en falsas. Así la proporción buena en masa es
$$
 \ge 1-\frac{1-s_{P_0}-s_{H_X}}{k\lambda s_Y}-o(1).
$$
Si se toman solo las primeras $k$ por orden decreciente de puntuación y desempate público, cada omisión paga al menos $k c_{p,a_p}/p$ en falsas. Se puede quitar $\lambda$ del denominador usando la suma de los déficits verdaderos. Esta segunda garantía no señala en qué primos se acertó.

Con $P_0=(n^{0{,}3679},n^{0{,}4999}]$, $H=(\sqrt n,n^{0{,}553}]$, $Y=\mathcal R$, $X=n^{0{,}499}$, $K=\lceil n^{0{,}052}\rceil$, se respeta $P_0\subseteq\mathcal P$ eventualmente, aunque el margen $0{,}0001$ sea pequeño. Se incluye todo $H$ porque los exponentes suman $1{,}052$. El límite del presupuesto es $1-\log(4999/3679)-\log(553/500)<0{,}592654$. Se obtiene una proporción $>0{,}0269$ con $k=2$ solo bajo (14).

Para $c_n\to1/e$ con $o(n)$ huecos fijo $P_0=\mathcal P\cap(n^{c_n},n]$ y $H=(\sqrt n,n]$. Eventualmente $c_n<0{,}3679$, y $s_{P_0}=1-\log2+o(1)$ porque el coste de $(\sqrt n/L_0,\sqrt n]$ es $O(\log L_0/\ell)$. El lector desconoce $c_n$. Con $X=n^t$, $K=\lceil n^\kappa\rceil$, $0<\kappa<t<1/2$, el exponente del extremo efectivo de $H_X$ es $1+\kappa-t+O(n^{-\kappa}/\ell)$. Así (25) vale uniformemente para $t$ en compactos de ese intervalo. La constante garantizada para $Y=(n^{0{,}368},n^t]$ es $1+\log(1+\kappa-t)/(k\lambda\log(t/0{,}368))$.

| $t$ | $\kappa$ | $k$ | Constante, redondeada hacia abajo a ocho decimales |
|---|---|---|---|
| $0{,}499$ | $0{,}052$ | 2 | $0{,}02733526$ |
| $0{,}499$ | $0{,}25$ | 1 | $0{,}05967770$ |
| $0{,}369$ | $0{,}3679$ | 1 | $0{,}59442673$ |

El control usa $x=1-b/a$ para $a\ge b>0$ e integra la serie de $1/(1-x)$ hasta obtener $\sum_{i=1}^{48}x^i/i$ con resto en $[0,x^{49}/(49(1-x))]$ para $\log(a/b)$. Por tanto se conservan las desigualdades estrictas anunciadas una vez absorbido el $o(1)$. El coste es $\le n^{\kappa+o(1)}$ en las tres líneas. Para los prefijos la derivada indicada es positiva porque $k\lambda(1+\kappa-t)>t$ aun en el extremo derecho de cada caso. Llenar de $k$ falsas de valor $\lambda$ los últimos primos hasta agotar el presupuesto final respeta los presupuestos anteriores por diferencia de esa función creciente, salvo el peso del último átomo. Ese argumento de saturación es solo de masas.

**Qué cambia.** El mecanismo de (17)–(18) ya está en B-190. Sus menús de masa $\le1+o(1)$ y pérdida pequeña de la unión no impiden tres opciones para cada primo de $\mathcal R$, porque $3\log(499/368)<1$. La [nota admitida en B-225](../listas_globales/alcance.md) da a tolerancia $1/100$ tres en más del $23{,}10\,\%$ por masa usando solamente bajas y otras consultas. [B-200](../../packets/sustitucion/alcance.md) y [B-206](../../packets/precision_alta/alcance.md) aproximan el valor de cobertura. [B-88](../../packets/precios/alcance.md) recibe las respuestas reales a lo largo del juego y [B-89](../../packets/secuencia/alcance.md) permite guardar correcciones de la propia franja y usar un lector exhaustivo. Aquí la novedad respecto a esas comparaciones es adjudicar cada sitio una vez y restar la visita alta estimada con una muestra común **exterior**. Así se identifica la clase que figuraba en la entrada en las cuotas indicadas. El coste de la palabra no incluye la enumeración de todas las palabras posibles. Para las garantías críticas se usa la información de la parte alta y la casi cobertura. No se mejora por ello el exponente del problema de bajas solas.

## 7. Cuánta información se recupera realmente

**Masa en un extremo prescrito.** En el régimen crítico anterior, para $X=n^v$, $0{,}368<v\le0{,}499$ fijo, sea $d=\lceil\sqrt{L_0}\rceil$, $K_X=\lceil X/2^d\rceil$. Entonces $nK_X/X\ge n/2^d$, con $d\log2=O(\sqrt\ell)$, y por tanto $1-s_{P_0}-s_{H_X}=o(1)$. Esta vez se usa (16) directamente, pues $\log_n K_X$ se aproxima a $v$. Por (24) con $k=1$ queda una única clase, la verdadera, salvo masa $o(1)$ en $(n^{0{,}368},X]$. Para un extremo real se puede trabajar con su parte entera suministrada y tomar el techo correspondiente a ese entero. Como $d\log2\ge\sqrt{10\log2}\sqrt\ell$, el coste de (15), incluida la primera parte, es $O(X e^{-\sqrt\ell}\ell^3)=o(X/\ell^k)$ para todo $k$ fijo.

Esto sí implica al menos $n^{v-o(1)}$ primos acertados en el sentido de que su logaritmo en base $n$ tiende a $v$. Para cada $0{,}368<x<v$ queda en $(n^x,n^v]$ masa $\log(v/x)-o(1)>0$ de aciertos con peso individual $<n^{-x}$. Se aplica el mismo argumento de [B-225 §2.4](../lectura_global/nota.md) y se deja crecer $x$ hasta $v$. No se sigue una proporción positiva por cardinal.

**Prueba de estrés en el extremo fijo.** Una banda final de razón dos, como la mencionada por el autor, permite alterar ese bloque. Para descartar toda proporción positiva de aciertos por cardinal conviene ensancharlo. Condicionalmente a que exista la sucesión del supuesto, cambio libremente los residuos en
$$
 B_X=(Xe^{-\sqrt\ell},X].
$$
Eventualmente $B_X\subset\mathcal R$. Sus etiquetas tienen masa $O(\ell^{-1/2})$, y quitar las filas originales pierde a lo sumo $ns_{B_X}+|B_X|=o(n)$ sitios. Las nuevas tablas siguen teniendo $o(n)$ huecos. Sin embargo $N=|B_X|\asymp X/\ell$ y los primos anteriores de la franja son $o(N)$ por las dos cotas de §1. Frente a una predicción fija de tamaño acotado y con datos solo externos basta cambiar cada clase a una fuera de la lista.

Incluso si se sospecha que la selección de etiquetas de la palabra pudiera transmitir datos ocultos, el siguiente recuento excluye una garantía uniforme por cardinal con $o(X)$ bits. Fijo los datos exteriores y un lector público. Para cada cadena fija, marco éxito en $p$ si su lista tiene tamaño $\le k$ fijo e incluye la clase real. Al elegir las nuevas clases independientes uniformes en $B_X$, la probabilidad de al menos $\xi N$ éxitos para esa cadena es
$$
 \le 2^N\big(k e^{\sqrt\ell}/X\big)^{\lceil\xi N\rceil}
 \le \exp(-\Omega_\xi(X))\qquad(\xi>0\ \text{fijo}).
$$
La unión sobre $\exp(o(X))$ cadenas sigue tendiendo a cero. Hay pues elecciones que derrotan simultáneamente todas las cadenas, aunque se escojan después de ver las clases. Por diagonal se hace tender a cero $\xi$ y, sumando los primos anteriores, también la proporción de aciertos por cardinal. El cálculo usa el alfabeto completo de cada primo y que todos los datos variables de la predicción se cobran. Es una obstrucción bajo la relajación a $o(n)$ huecos. No produce una sucesión inicial ni garantiza que se conserve una cobertura exacta.

**Casi todos los extremos diádicos.** Para $X=2^i$ en $[n^{v_1},n^{v_2}]$, $0{,}368<v_1<v_2\le0{,}499$, se comparte la primera parte de la palabra y se acoplan las retenciones altas mediante un uniforme por primo. La unión de las probabilidades de fallo de (21) es $o(1)$ y la de los topes de longitud es $O(\ell/(\min_X K_X L_0^2))=o(1)$. Para cada $p\le X$,
$$
 H_*=(\sqrt n,n/2^d]\subseteq H_p(K_X)\subseteq H.
$$
Para todas las verdaderas uso el mayorante $(1-b_i)_++(p/n)\sum_{V_i}D_H+2\eta$. Suma $o(1)$ con pesos $1/p$ por (19) y (23). Para las falsas uso $(p/n)|V_i\setminus\{D_{H_*}>0\}|$. Suma $o(1)$ entre todas las falsas de $P_0$, por el mismo complemento de las dos uniones de §5, pues $1-s_{P_0}-s_{H_*}=o(1)$. Ambos mayorantes son independientes del extremo. Marco como $E_0$ los primos cuyo primer mayorante supera $1-\lambda$ o donde algún segundo alcanza $\lambda$. Su masa es $o(1)$ y cubre los fallos de todos los extremos. Sumar $O(\ell)$ veces una masa excepcional individual $o(1)$ no habría dado esa conclusión.

Por la serie geométrica
$$
 \sum_i2^{-i}|E_0\cap[1,2^i]|\le2s_{E_0}.
$$
Hay $\asymp\ell$ extremos y en cada uno $\gg 2^i/\ell$ primos de la franja. El promedio de las fracciones de fallo por cardinal es $o(1)$. Por Markov se puede tomar una tolerancia decreciente lenta que solo falle en una fracción $o(1)$ de los extremos. El último extremo bueno tiene $\log_n X\to v_2$. El lector para cada extremo recibe su propia palabra de $o(X)$ bits. El precio $\asymp X$ mencionado por el autor para los aciertos cuenta la escritura directa de sus residuos, sin pretensión de cota inferior informativa sobre todas las representaciones comprimidas. No se envía $E_0$ ni se afirma que el lector pueda reconocer por sí mismo los extremos buenos.

## 8. La cola que falta para $1/e$

**Comprobación de (26).** En el régimen de (25), sea $J$ el conjunto de primos de $Y$ con al menos $k+1$ candidatas. Se pueden usar las primeras $k+1$ por puntuación, con desempate público por residuo. En cada primo hay al menos $k$ falsas entre ellas. Sus celdas, todas disjuntas, aportan por (22) al menos $k\lambda s_J n$ sitios fuera de la unión de $H_X$. Solo $o(n)$ de estos pueden estar en clases reales de $P_0$, pues fuera de las celdas verdaderas el total de incidencias reales bajas es $o(n)$ por (19). Los huecos y el intervalo omitido antes de la raíz también cuestan $o(n)$. El resto requiere visitas de $H^+=H\setminus H_X$. Si $V$ es la unión elegida, entonces
$$
 \sum_{q\in H^+}q^{-1}\max_z T_q1_V(z)\ge ED_{H^+}1_V\ge k\lambda s_J-o(1).
$$
Como $E1_V\le(k+1)s_J+o(1)$, restar $\tau E1_V$, $\tau=s_{H^+}$, da (26). En la primera fila de la tabla $2\lambda-3\log(1000/553)>0{,}22$. Con el corte común $H_X$ en todas las candidatas de $p\le X$ se conserva el control de cada sumando de (20), porque $qX\le nK$ implica $pq\le nK$. Se puede muestrear solo $H_X$ para que ni siquiera se transmitan las etiquetas de la cola. Esta versión no ofrece los presupuestos más fuertes de los prefijos menores.

**Siguiente ensayo del lector, separado del dictamen.** El miembro derecho de (26) puede anularse si desaparece la ambigüedad. Para que la prueba todavía exija una señal en ese caso, propongo conservar **todas** las celdas candidatas de $Y=\mathcal R$ en la primera fila de la tabla con corte común. Escribo $i=(p,z)$ para cada una de ellas, $b_i=p|V_i|/n$, $m=\sum_i1/p$. Entonces $m\le1/\lambda$ por disjunción. Tras fijar solo la palabra, para una clase libre $C_q$ por $q\in H^+$ pongo $a_{qi}=p|V_i\cap C_q|/n$ y
$$
 L_i=\sum_{\substack{q,r\in H^+\\ q\ne r}}
 \left[(a_{qi}-b_i/q)(a_{ri}-b_i/r)
             -\frac{p^2}{n^2}|V_i\cap C_q\cap C_r|\right].
$$
El término cuadrático sin centrar cuenta dos sitios **distintos** en dos etiquetas distintas. Fijada una constante $\delta_*>0$, retengo solo celdas con $\sum_q a_{qi}\le b_i+\delta_*$ para evitar valores arbitrariamente grandes en una masa pequeña. La siguiente cota sería necesaria en la elección genuina
$$
 \sum_{i\ {\rm retenida}}\frac{L_i}{p}
 \ \ge\ \tau^2 s_Y+(\lambda-\tau)^2(m-s_Y)-o(1).                 \tag{R}
$$

Para verificar la necesidad, adjudico cada sitio cubierto por la cola a una sola de sus etiquetas, y llamo $a'_{qi}$ al recuento correspondiente con la misma normalización, $u_i=\sum_q a'_{qi}\le b_i$. Por disjunción $\sum_i\sum_q(a_{qi}-a'_{qi})/p\le w_{H^+}=o(1)$. Se descarta masa $o(1)/\delta_*$ y $b_i\le1+o(1)$ uniforme. Entre las verdaderas presentes, de masa $s_Y-o(1)$, el déficit de $b_i$ respecto de uno y el aporte de $u_i$ suman $o(1)$ en masa por (19) y (23). Entre las falsas, $\sum_i(\lambda-u_i)_+/p=o(1)$ por el argumento de (26) aplicado a todas ellas. De ahí que $\sum_{\rm retenidas}(u_i-\tau b_i)^2/p$ domine el miembro derecho de (R), pues $\lambda>\tau$ eventualmente.

Las parejas de adjudicatarios distintos usan sitios distintos. Al pasar al producto de los recuentos completos con los sitios repetidos retirados, la parte sin centrar solo aumenta. Los términos lineales cuestan como máximo $2\tau b_i\sum_q(a_{qi}-a'_{qi})$. Por ello
$$
 L_i\ge (u_i-\tau b_i)^2-\sum_q(a'_{qi}-b_i/q)^2
                  -2\tau b_i\sum_q(a_{qi}-a'_{qi}).
$$
La diagonal tiene coste $o(1)$ uniformemente por $a'_{qi}\le1/q+p/n=o(1)$, $\sum_q a'_{qi}\le b_i$ y $\sum_q1/q^2=o(1)$. Esto prueba la implicación. La adjudicación de la cola solo se usa en la demostración.

El ensayo comprobable es buscar un déficit fijo frente a (R) en las palabras que dejan masa $o(1)$ de listas vacías, manteniendo las clases de cada $q$ comunes en todas las celdas y exigiendo pérdida $o(1)$ de la cola. Se puede empezar por $\delta_*=1/100$ y agrupar por rangos de $q,r$. La prueba es finita para cada tabla. Una cota uniforme estrictamente menor por una constante descartaría las sucesiones críticas por §1, incluso si $m-s_Y=o(1)$, porque queda el término positivo $\tau^2s_Y$. No he demostrado esa cota superior. La simple eliminación de los términos repetidos no controla los pares de sitios distintos.

## 9. Fuentes, controles y entrega

Revisé el informe y programa de B-287 completos. Leí las instrucciones de entrada, el estado, el obstáculo, la ficha, las reservas y los relevos, y consulté las entradas pertinentes del diario y de los intentos. Cotejé los 35 SHA-256 de las líneas 451–485 del informe de autor mediante `sed -n '451,485p' research/packets/consultas_distintas/informe.md | sha256sum --check`. Los 35 dieron `OK`, incluidos los siete documentos de la ficha y los seis programas de antecedentes.

Para la prueba revisé los argumentos matemáticos de B-284 §§1–5 y B-190 §§1–7, las precisiones de [lectura_opciones](../lectura_opciones/informe.md) sobre §§4–5 y de [puntuación](../puntuacion/informe.md) sobre muestreo y ascenso, así como el antecedente de las dos listas [B-166 §5.2](../../packets/poisson_minimo/informe.md) y la comparación de [B-102](../../packets/distancia/informe.md). Para el mecanismo de productos y los parámetros del contraste leí B-276 §7.1 y los pasajes de B-280 §§2, 4 y 5 sobre (2), (11), (14)–(16), con su [alcance](../../packets/ofertas_reales/alcance.md). La prueba de B-287 es autónoma respecto de la existencia del patrón adelgazado, la criba para inversos y las cotas por centros. De [B-253](../../packets/copias_filas/alcance.md), [B-268](../../packets/rectas_altas/informe.md) y [B-271](../../packets/vecinos_altos/informe.md) revisé el alcance o planteamiento que distingue las hipótesis, sin utilizar sus teoremas. Las restantes comparaciones de §6 son lecturas parciales de resultados, alcances y de B-89 §§1–2 y B-225 §2. No es una nueva revisión de esos paquetes.

| Registro adicional en la copia | SHA-256 |
|---|---|
| `docs/STATE.md` | `044d54e532170653af94e43b55dfa653a9395672157ab3ad608455138f469309` |
| `docs/research/priority-state.json` | `e3960abe13bcdefacb8a53e4d1e89aaacc0c6b06e222224bedbd88a0b3f5a3a8` |
| `research/packets/ley_opciones/alcance.md` | `2839754cb539a79a87e99279c9546f99d59a8ca9d2b8ffd0c8064da9d6b5fc87` |
| `research/reviews/lectura_opciones/informe.md` | `46f9d53d25f35304d28204310eda2468d97808740270bfdccdd97cd5db823cc5` |
| `research/packets/ofertas_reales/alcance.md` | `99cfa1dbb14f9e1faf4b8cc80729bcbfb48007ce9e426e7a6e8cafe6d5b2ea41` |
| `research/packets/poisson_minimo/informe.md` | `9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c` |
| `research/packets/distancia/informe.md` | `b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9` |
| `research/packets/precios/informe.md` | `c0d0ee0d7f62b98e4abc287482553acbc942e3d3edacc1419c013522a22eebca` |
| [Control del lector](control.py) | `0aa947207ae416c946660cf623d2562032add601de389560c34f3051ac5a1904` |

Al cotejar la referencia local `main` en `222ce469de6bc1cd2ec0af33f7c96ecd336bea17`, versiones 106/13/213, coincidieron byte por byte los 35 ficheros, los tres de B-287 y las seis fuentes matemáticas adicionales de la tabla. Tampoco cambió el contenido de la ficha, reserva o relevo de B-287. No se movió la copia de revisión.

**Reproducción.** Linux x86_64, Python 3.12.14 y Git 2.56.1. Desde la raíz de la copia ejecuté ambos signos con y sin optimización, salida de error vacía, límite individual de ocho segundos y $2\,000\,000\,000$ bytes de espacio de direcciones. Usé `PYTHONDONTWRITEBYTECODE=1`. Para cada fichero `f` las invocaciones fueron

```sh
python3 "$f"
python3 "$f" --self-test
python3 -O "$f"
python3 -O "$f" --self-test
```

Los once programas `research/packets/<carpeta>/verificar.py` de la tabla del §8 del autor dieron las mismas salidas ordinarias y adversarias que las registradas allí según los dieciséis dígitos iniciales de cada SHA-256. Los modos normales y optimizados coincidieron byte por byte. Los positivos empezaron por `CONTROL_OK` con código 0 y los negativos por `VIOLATION:` con código 10. En esas 44 ejecuciones el máximo individual fue 1,364 s y el máximo de memoria residente de los hijos fue 19 408 KiB. Para B-287 las salidas completas coinciden con la transcripción del autor. El [control independiente](control.py) dio los mismos códigos en los cuatro modos, con un máximo individual observado de 0,436 s y 13 672 KiB. Las huellas de las salidas son

| Programa | SHA-256 positivo | SHA-256 negativo |
|---|---|---|
| Autor B-287 | `dc558968cbce039f9ca92a370520520ec23ad96cd01028d0c1a2f9b13d7a02ee` | `ba0921662c8142a92fb8013afd2e0fe205c357dcf4f23978525e03677b72eae9` |
| Lector | `24a14bbbc5b2bf0e62c9da08d5994a9273448eb44f6a9de4de00802593a48f3a` | `2fff8e6199d0590796b01408a40b77492492e09c0a7f99e589a89b3ed1ac5936` |

```text
CONTROL_OK momentos [(1, 6, 4, '173/3718'), (2, 2, 1, '2917/20449')] palabra (12900, 82, 81, 78246) máximo (7, 1, '31/51', '16/17') cuotas (2733526, 5967770, 59442673, 2691509) diádicos 4096 cola (72, 248, 187, 187)
VIOLATION: máximo por sitio 31/51 > 10/17
```

* Para $n=143$ y $\beta=1/3$, por cada $j$ se suman 1024 palabras. La esperanza del momento corregido, multiplicado por $\sigma^2$, se calcula también con la varianza binomial por sitio y el coste de las parejas clasificadas por etiqueta común. Las dos cuentas coinciden.
* Para $n=540$ uso las clases 1 de $11,13,17,19$ y dos listas con 12 900 entradas cada una, cuyas frecuencias realizan exactamente la ley de muestreo. Se verifica la condición de parada en ese vértice y (18) con error cero. No se reproduce el recorrido desde el vértice inicial. Mantengo ocultos los residuos de 7 y 23. Para $K=1,2,3$ uso $\alpha_q=\min(1,17K/q)$ y $\eta=1/8$ públicos. De las 82 muestras posibles en total, 81 cumplen el control truncado. Para cada una se calculan las puntuaciones una vez y luego se prueban los seis prefijos en las 161 compleciones, 78 246 presupuestos. No se usa un error calculado con respuestas ocultas para formar las listas.
* La mutación sustituye los sitios por las incidencias en el mayorante de la variante de §5. El ejemplo de siete visitas la detecta. También se ensayan todos los subconjuntos de doce primos en la suma diádica y la comparación finita de §8 para 320 celdas, 187 con visitas repetidas. La parte de márgenes procede de los intervalos racionales de §6.
* Estos datos pequeños contrastan identidades y cuantificadores. No son realizaciones a escala de las franjas fijas ni pruebas de los límites. Se trata de revisión matemática escrita, sin compilación ni formalización en Lean.

`git diff --check` y `python3 tools/check_public.py` dieron código 0 en la copia. El control local contó 2636 archivos, 482 módulos, 278 lemas y objetivos, 150 investigaciones y 4 reservas. Para los dos ficheros nuevos comprobé además `git diff --no-index --check` frente a `/dev/null`, sin diagnósticos de espacios en blanco. La decisión de integración y el estado del problema quedan a cargo del orquestador.
