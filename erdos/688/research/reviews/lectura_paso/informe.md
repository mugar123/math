# B-294 · Qué se conserva al invertir los saltos y al fijar la fila

Codex, revisión independiente `lectura_paso`, lote 173, 27 de diciembre de 2026 UTC. Base `3c75a9094cdb36ee01251699baf28aa0f0273a8e`, copia `9467d8b5b98c97725a0109690447a3b16d69800a`, rama `r20/lectura_paso`, versiones 110/13/223. El único cambio de la base a la copia es de coordinación. Sin remoto. Al inicio la referencia local principal coincidía con la copia. En el cotejo para entrega era `620def3547c4e104c3d7c8c4bffdf6a8f6eb99fe`, versiones 110/13/224. Se incorporó B-298 sin cambios en la ficha, reserva y relevo de B-294 ni en las dieciséis entradas cotejadas. Este dictamen y sus controles corresponden a la copia.

**Dictamen favorable a (1)–(24)** del [informe de paso_primo](../../packets/paso_primo/informe.md) con los dominios que se detallan aquí. En (21) deben contarse solo primos incidentes en el origen, como al definir $C_p$. En §5 doy una falsación de la lectura extendida a todos los primos. En (22a) se mantiene el umbral alto definido antes de esa fórmula. La primera línea de (3) da una comparación por factores y la tercera una aproximación aditiva. Las afirmaciones de multiplicidad dejan elegir la etiqueta tras conocer la consulta común. La cota uniforme pedida en la ficha para la fila previa sigue abierta.

El [control independiente](control.py) incluye una arista donde retener un solo signo pierde todo el peso. La prueba escrita no usa verificación en Lean. El anexo A, separado del dictamen, propone una extensión con $B$ variable que garantiza $\gg 1/w$ etiquetas en una consulta más corta. En el mismo anexo calculo la media completa de (24) para pasos enteros, sin recortar, y extiendo la comparación global con la pérdida a todo $L>2$ fijo. El anexo requiere su propia revisión.

## 1. Fuentes y alcance

~~~text
dce6ba3ecfa2053d9bfcb6e5aa5ed108ea55bf3af6211fcf1ba95e1a73b154ef  research/packets/paso_primo/informe.md
70d48b57ba1c40c8ad03b30bd70a93b0de467d7f02507870614f5e47cca81e34  research/packets/paso_primo/verificar.py
088f9a2e326ccd1f4bde65ffec2859aeb7e4a072bff61cf09b299afa02d39f08  docs/research/priority-state.json
~~~

He leído íntegros el informe y el [programa de autor](../../packets/paso_primo/verificar.py). La clave del encargo es `bd9013b9d882ca0236eb665c7053aaa4906fbd9238429cf45e89d465dd6167a4`. Cotejé las dieciséis huellas del §7.1 del autor, las siete fuentes y los cinco controles de la ficha, las reservas y los relevos. B-298 cita este paquete para otra investigación sobre fases. B-292 estudia el sorteo con fila previa. Para las entradas de la demostración rehice [B-266, (8)](../../packets/operador_filas/informe.md), [B-292, §§2, 6 y 7.2](../../packets/entropia_p/informe.md) y la geometría de [campoTernas, §§1–2](../../../concentracion/ronda8/campoTernas.md). Del último se usa solo la versión afín. Se conserva el orden de las consultas señalado en el [alcance de B-292](../../packets/entropia_p/alcance.md).

La lectura del diario, mapa e historial y de los antecedentes ajenos a esas premisas fue selectiva. De B-259, B-253 y B-260 cotejé los alcances de la ficha. De [B-281](../../packets/tercero_recortado/informe.md) importa la distinción entre etiquetas transportadas y nuevas, y entre consultar una fila prefijada y elegirla después. La demostración revisada se basta con las estimaciones reconstruidas abajo.

**Ensayo y parada.** Busqué un fallo de uniformidad al sumar las pruebas de todas las filas, un coste creciente con $B$ en los principales del segundo momento, y una arista que refutase la poda por grados. Para discriminar entre los dos experimentos pedí que el modelo artificial admitiese las dos mayoraciones y los orígenes simples además de la unicidad de ternas. El criterio de cierre fue reconstruir cada implicación en su dominio o exhibir la primera que fallase.

## 2. La ley de la raíz y el bloqueo por fila

Fijo $1/e<u<v<3/8$, $\mathcal P=(n^u,n^v]\cap\mathbb P$, una clase por primo e $I=[1,n]\cap\mathbb Z$. Conservo $S_x,D=|S_x|,d=(D-1)_+,H=\{D\ge2\}$ del informe, con grados e indicadores nulos fuera de $I$. Escribo $s=\sum_{\mathcal P}1/p$, $s_p=s-1/p$, $I_p$ para los aciertos de $p$, $M_p=n/p$, $m_p=|I_p|$, $K_p=\sum_{I_p}d$, $\alpha_p=|I_p\cap H|/M_p$, $w=\sum_I d/n$ y $Z=\sum_I Dd/n$.

La entrada de primos es $s\to s_0=\log(v/u)>0$, $\pi(n)=o(n)$ y $\pi(2X)-\pi(X)\gg X/\log X$ para $X\to\infty$ real. Mertens y el teorema de los números primos cubren lo usado. También basta la cuenta factorial de B-281 §1 para las dos primeras y la siguiente versión elemental para la tercera. Si $\vartheta(y)=\sum_{p\le y}\log p$, el binomio central acota $\vartheta(y)-\vartheta(y/2)$ por $y\log2+O(\log(2y))$, redondeando a un entero par y cobrando el posible primo del borde. Sumando escalas, $\vartheta(y)\le 2y\log2+O(\log^2(2y))$. Para $m=\lfloor X\rfloor$, en $\log\binom{2m}m\ge2m\log2-\log(2m+1)$ los primos hasta $\sqrt{2m}$ cuestan $O(\sqrt m\log m)$ por la fórmula de los pisos. Los mayores y hasta $m$ cuestan a lo sumo $\vartheta(2m/3)$ porque los de $(2m/3,m]$ tienen exponente cero. Restan $\gg m$ unidades de masa logarítmica en $(m,2m]\subseteq(X,2X]$ sobre los enteros, de donde el recuento al dividir por $\log(2m)$. La cota superior de $\vartheta$ da $\pi(y)\ll y/\log y$ separando en $\sqrt y$. En la expansión de $\log(\lfloor y\rfloor!)$ por potencias primas, quitar los pisos cuesta $O(y)$ por esa cota y la parte con potencia de exponente $\ge2$ cuesta $O(y)$ por convergencia de $\sum_{d\ge2}\log(d)/(d(d-1))$. Comparando con la integral de $\log t$ se obtiene $\sum_{p\le y}(\log p)/p=\log y+O(1)$. La suma por partes contra $1/\log t$ en la franja da $s=s_0+O(1/\log n)$.

Cada pareja distinta ocupa $n/(pq)+O(1)$ sitios. Por ello $K_p=M_p s_p+O(n^v)$ y $Z=s^2+O(n^{-u}+n^{2v-1})$. En $H$ se tiene $d\le D\le2d$ y $Dd\ge2d$, luego
$$
 w\le\sum_p\alpha_p/p\le2w,\qquad 2w\le Z.
$$
Al contar cruces ordenados, cada sitio tiene $Dd$ posibilidades y cada etiqueta incidente tiene $d$ compañeros. Esto da (1)–(2), en particular $\mu(x)=Dd/(nZ)$, $\pi_p=K_p/(nZ)\sim1/(ps)$ uniformemente, y $E_\mu D^{-1}=w/Z$. El condicional de $x$ en $p$ tiene pesos $d/K_p$.

En índices consecutivos de $I_p$ escribo $U_p$ para la indicadora del intervalo y $d_p$ para el peso. La suma sobre todos los compañeros $Q<q\le2Q$ de los módulos de las transformadas de sus clases centradas cuesta $O(M_p/Q+Q\log(2Q))$ uniformemente en la frecuencia. En efecto las frecuencias $j/q$ no nulas son distintas con separación $\ge1/(4Q^2)$, el coeficiente cuesta $1/q$ y cada suma geométrica cuesta a lo sumo el mínimo entre la longitud y el inverso de dos veces la distancia al entero. Sumando los bloques, $M_p n^{-u}\le n^v$ por $2u+v>1$. En el cuadrado de $d_p$, la diagonal es $K_p$ y las parejas distintas de compañeros cuestan a lo sumo $n^{2v}$ por unicidad de la terna, ya que $3u>1$. Se cumple $M_p=o(n^{2v})$. Por Cauchy, $K_p^2\le M_p\alpha_p\sum d_p^2$. Así se verifica (7) con $\Delta_p=n^v\log(2n)/M_p$, $G_p=n^{2v}/M_p$ y $\alpha_p\gg G_p^{-1}$.

Si $j\ne0$, las traslaciones $jr$ son distintas. Extendiendo la suma de cuadrados de la correlación a todas las traslaciones y aplicando Parseval se obtiene (8). Para $F=1_{d_p>0}$, al dividir el cuadrado por $\alpha_p^2$, el cuadrado de la norma de $F/\alpha_p$ es $M_p/\alpha_p\ll M_pG_p$. Para $|F|\le d_p$ basta $\sum d_p^2$. Tras dividir por el número de primos de $(R',2R']$, la cota común de (9) es
$$
 \ll \frac{n^{4v}\log^3(2n)}{R'M_p^2}.
$$
Con $R'=M_p/L$ esto es $O_L(n^{7v-3}\log^3(2n))$ por fila. Con $R'=R=n^{1-v}/(16B)$, al sumar sobre $p$ se obtiene
$$
 \ll B n^{5v-3}\log^3(2n)\sum_{p\le n^v}p^2
 \ll B n^{8v-3}\log^3(2n).
$$
Para $B$ fijo y un número fijo de pruebas por fila es $o(1)$. La media del cuadrado del máximo se acota por esa suma. Por Markov se puede tomar una tolerancia que tienda a cero, válida simultáneamente salvo una fracción decreciente de consultas. Las pruebas y los índices se fijan antes de $r$, con libertad por fila. La estimación no es un supremo sobre todas las pruebas adaptadas a $r$.

Con $F=d_p$, el término de media se evalúa en el solapamiento de longitud $(m_p-|j|r)_+$ con error $O(n^v)$ antes de normalizar. Con $F=1_{d_p>0}$ se cuentan los destinos con preimagen. Para $L\ge5$ y $r\in(M_p/L,2M_p/L]$ cada destino admite un origen a distancia $r$ en al menos un sentido, pues $m_p\ge2r$. La unión tiene peso al menos la semisuma para los dos signos, y a lo sumo la suma para $1\le |j|\le L$, que cubre todo salto posible por el extremo inferior estricto. Dividir por $K_p/M_p=s_p+o(1)$ da la primera línea de (3). La tercera usa $j=1$ y $m_p=M_p+O(1)$. El error en la primera, relativo a $\alpha_p$, también se controla en media absoluta, esencial si $w$ es pequeño. Con (1)–(2) se deduce $J_L\asymp_{u,v,L} w$.

Queda así una equivalencia de márgenes uniformes para la **ambigüedad** con cualquier $L\ge5$ fijo. No se ha estimado por abajo de la misma forma el error del mejor adivinador. La fila modificada de B-292 §7.2 falla ya en (7), pues la masa en los múltiplos de su primorial crece como $sM_p$ mientras la media les dedica $o(M_p)$. El indicador de esos múltiplos es un promedio de caracteres y su discrepancia está acotada por la norma suprema de Fourier.

Si $w\ge\delta>0$ uniformemente, el corte $c=\exp(-1-\delta/2)<1/e$ incluye toda la banda. Añadir clases conserva o aumenta el exceso. La capacidad total no supera $(1+\delta/2+o(1))n$ por Mertens y el redondeo $O(\pi(n))$. Restar $\delta n$ deja huecos en toda asignación y por monotonía $\limsup\varepsilon_n\le c$. Excluir toda sucesión con $w\to0$ daría ese margen por negación de los cuantificadores. Esta implicación para el #688 es unidireccional.

## 3. Dos ramas, los compañeros coincidentes y la cuenta de residuos

En (4), $B$ es entero fijo y $1\le b_p\le n^v/p$ es entero fijado antes de $r$. Para $1\le|k|,|l|\le B$ y $p\ne q$ pongo $m=kb_p$, $h=lb_q$, $K=n/(pq)$. Eventualmente $r>n^v$, $0<|m|,|h|<n^u$ y $|mp|,|hq|\le B n^v$. Así una llegada válida de la rama de $p$ conserva exactamente $p$ de la raíz y dos ramas distintas no llegan al mismo sitio, pues $mp=hq$ implicaría $p\mid h$. Con $b_p=\lfloor n^v/p\rfloor$ la doble desigualdad de §1.2 usa $\lfloor t\rfloor\ge t/2$ para $t\ge1$.

**Criba.** En (11), con $H_0$ grande y $h_0=\lceil4H_0\rceil$, las primeras 199 entradas de módulo $\le h_0/400$ dejan la última en $[-h_0,h_0]$ para una suma de módulo $\le2H_0$. Tras la normalización dan una constante inferior positiva. La progresión geométrica elevada a la potencia 200 da el decaimiento anunciado. Para la subprogresión de paso entero $a$ el promedio de traslaciones en $(\theta+j)/a$ lleva el factor $1/a$. Tras el término más cercano se suma $O((H_0/a)^{-200})$ dentro del factor $H_0/a$, absorbible por la cota de (11). La integral del módulo para $a=1$ es $O(1)$.

Para $z=\lfloor n^{1/1000}\rfloor$, la inversión en los libres de cuadrados da $\lambda_d=d\sum_{d\mid t}\mathfrak m(t/d)\mathfrak m(t)/(G\varphi(t))$ en la notación de §3.1. En particular $\lambda_1=1$, $|\lambda_d|\le d$ y $\sum|\lambda_d\lambda_e|\le z^4$. La pérdida de masa armónica al retirar múltiplos de cuadrados es una fracción $\le\sum_{j\ge2}j^{-2}<1$. Luego $G\gg\log n$. La identidad $\gcd(d,e)=\sum_{a\mid d,e}\varphi(a)$ da el principal $1/G$. Para $a=[d,e]\le z^2$, el promedio de frecuencias de divisibilidad da masa $\widehat W_R(0)/a+O(R(a/R)^{200})$. El error tras sumar pesos es $o(R/\log n)$. La integral de cada promedio de traslaciones cuesta $O(1)$, lo que prueba (12). En una clase módulo $t\in\mathcal P$ se usa $(a,t)=1$ para contar $R/(at)+O(1)$ enteros. El error $O(z^4)$ cabe en $O(R/(t\log n))$. Al dividir por el número de primos resulta $O(1/t)$ con constante principal independiente de $B$.

**Antes de abrir el cuadrado.** En $x=c+pqj$, $1\le c\le pq$, cada $j$ admisible cumple $0\le j<K$. Si las dos llegadas tienen un compañero común $t\notin\{p,q\}$, entonces $t\mid mp-hq$ por primalidad y tamaño de $r$. Hay a lo sumo uno porque $0<|mp-hq|<n^{2u}$. Fijado $j$, exige una clase de $r\bmod t$, de probabilidad $O(n^{-u})$ por la criba. El coste es $O(K n^{-u})$ ya que $K\to\infty$. El control presenta un ejemplo donde esta contribución no es nula.

Con $t\ne t'$ ajenos a $p,q$, dividir las dos congruencias por $p,q$ en sus respectivos cuerpos da (13). Solo ahora se amplía el dominio con el peso no negativo $W_KW_RV$ y luego se abre la criba. Para cada $a=[d,e]$ se expande la ortogonalidad. Los dos caracteres cero, tras recomponer, cuestan $O(KR s^2/\log n)$ por (12). Esta suma se hace con los signos de $\lambda_d\lambda_e$.

**Frecuencias restantes.** La biyección de §3.3 se ve reduciendo $H_1$ módulo $t$ y $t'$ por separado, con $am,ah$ invertibles donde corresponden. (11) da (15). El descarte de $|H_1|>n^{3v-1+0{,}01}$ gana $n^{-1{,}6}$ por el factor $R/(att')$, salvo constante dependiente de $B$. El de $K\|\theta\|>n^{0{,}01}$ gana $n^{-2}$. La suma tras normalizar cuesta $O_B(n^{2v-1{,}6})$.

En (16) se resta $mp\cdot a(mf/t+hg/t')$ de $amh\theta$, obteniendo $(hq-mp)am f/t$. Así se recupera el signo y solo queda reducir $am f\bmod t$. La distancia al entero del primer sumando de la derecha de (16) es a lo sumo
$$
 |amh|n^{0{,}01}/K+|mp H_1|/(tt')
 \ll_B n^{4v-2u-1+0{,}012}
 \le\Delta=n^{4v-2u-1+0{,}02}
$$
eventualmente. Se cumple $\Delta=o(1)$ y $t\Delta\ge n^{4v-u-1+0{,}02}\to\infty$. Como $0<|H_1|<n^u$, salvo a lo sumo un $t\mid hq-mp$, el mapa $t'\mapsto(hq-mp)H_1/t'$ en $\mathbb F_t^*$ es biyectivo sobre residuos no nulos. Para $\Delta<1/2$ hay exactamente $2\lfloor t\Delta\rfloor$ residuos permitidos. Cada uno admite a lo sumo $1+n^v/t$ representantes. La fila excepcional cuesta $O(n^v)$ para cada $H_1$, absorbible en $O(n^{2v}\Delta)$. No se exige que todos esos representantes sean primos al mayorar.

El exponente de la cuenta restante es
$$
 (3v-1+0{,}01)+2v+(4v-2u-1+0{,}02)-2u
 =9v-4u-2+0{,}03<-0{,}063
$$
usando $u>0{,}367$, $v<3/8$. Esto basta para (14). El coste $z^4$ y el logaritmo de la división por el número de primos conservan un ahorro de potencia. Se obtiene (10) con constante principal independiente del entero fijo $B$.

## 4. Dos letras de una fila y el signo del recorte

**Una prueba de (18) con constante uno.** Sean $m,h$ enteros no nulos distintos. Después de poner $z'=i+hr$ con $h\mid z'-i$, uso
$$
 G\big(i+m(z'-i)/h\big)
 =\int_0^1\widehat G(h\theta)\,
 e\big(((h-m)i+mz')\theta\big)\,d\theta.
$$
Así se puede expandir la divisibilidad con el promedio de los $|h|$ caracteres. La fase $e(\beta(z'-i)/h)$ y cada carácter solamente trasladan las transformadas de $F,J$. Las pendientes enteras $h-m,m$ son no nulas, por lo que conservan la medida de Haar del círculo. Cauchy y Parseval dan exactamente $\|\widehat G\|_\infty\|F\|_2\|J\|_2$ como cota para cada integral. Esto también justifica intercambiar $G,J$. El argumento del autor, con pendientes racionales acotadas para $B$ fijo, es suficiente. El requisito de usar el mismo $b_p$ garantiza pasos distintos, aunque para esta desigualdad basta que los pasos sean enteros, no nulos y distintos.

Para (17) se aplica el peso $W_RV$ a la expresión positiva. Después se sustituye un factor de llegada cada vez por $s_pU_p$. En cada error se usa (18) con el factor centrado en la posición de $G$, y la integral del módulo de la transformada del peso. Escribiendo $e_p=|E_p|/M_p$, se obtiene
$$
 E_r\sum_{x\in E_p}d(y_{p,k})d(y_{p,l})
 \le C s^2|E_p|+
 C M_p\sqrt{e_p}\ z^4\log n\,(M_p/R)\,\Delta_p\sqrt{G_p}.              \tag{R1}
$$
La primera constante viene de $\sum W_RV\ll R/\log n$ y del número de primos. El error relativo a $M_p$ es $O(Bn^{0{,}004+(7v-3)/2}\log^2(2n))$, usando $(M_p/R)\Delta_p=n^v\log(2n)/R$. Tiende a cero para $B$ fijo. El conjunto $E_p$ se elige antes de $r$. No se habría podido pasar a un subconjunto adaptado a la consulta por el mismo argumento.

**Masa de (19).** Al multiplicar por $\mu(x)$, el $D(x)$ del denominador de $c_{p,k}$ se cancela y quedan productos $d(x)d(y)$ divididos por $nZ$. Con $a_A=\sum_{p\in A}1/p$, el valor sin recorte está entre $(7/4-o_B(1))B a_A$ y $(2+o_B(1))B a_A$ en las consultas de §2, simultáneamente para $a_A\ge a>0$. Se suman $2B$ letras, cada solapamiento mide al menos $7M_p/8+O(1)$ porque $|k|b_pr\le M_p/8$, y $s_p^2/Z=1+o(1)$ uniformemente.

Para $T>1$, usando $F=d_p1_{d_p<T}$, retirar por el destino cuesta por letra y antes de normalizar a lo sumo
$$
 s\sum_H Dd1_{d<T}+o_B(n)\le 2sTnw+o_B(n).
$$
Retirar por el origen cuesta lo mismo **tras sumar ambos signos**. Se exige primero que los dos extremos superen o igualen $T$. En las aristas que quedan, intercambiar $x,y$ e invertir $k$ es una involución sin puntos fijos dentro de la misma fila. El peso con $d(y)\le d(x)$ es exactamente la semisuma del peso total y el de los empates. Por tanto el coste descontado de la mitad del principal es a lo sumo $4BsTw/Z+o_B(1)\le Ba/8+o_B(1)$. Para $T=1$ no hay coste inferior. Queda $(3/4-o_B(1))Ba_A$ como se afirma. Se puede fijar la prueba en $T_*=\max(1,a s_0/(32w))$ y luego usar monotonía para todos los umbrales permitidos. El límite superior sin recorte sirve para todos ellos.

**Tres términos en (20).** Para cada letra la diagonal cumple $c_{p,k}^2\le c_{p,k}$. La comparación sin recorte en media absoluta de §2 da $(2+o(1))Bs$ tras sumar. Para dos letras distintas de la misma fila se usa $\mu(x)/D(x)^2\le 1/(nZ)$ y (R1) con $E_p=I_p\cap H$. La suma de los principales está acotada por $C B^2 s^2\sum_p |E_p|/(nZ)\ll B^2 w$. Para dos filas distintas la misma desigualdad y (10) dan $C B^2 s^2\sum_{p\ne q}1/(pqZ)\ll B^2 s^2$. Los errores de (17) suman $o_B(1)$ porque $\sum M_p=ns$, los de (10) porque $\sum_{p\ne q} n/(pq)\le ns^2$. Las tres constantes principales son independientes de $B$.

Markov con factor $4/\epsilon$ para las dos líneas de (20), más la excepción $o_B(1)$ de (19), deja al menos $1-\epsilon$ de las consultas. Para cada una y todo $A$ de masa $\ge a$, se tiene $E_\mu C_A\ge Ba/2$ y $E_\mu C_A^2\le C_0 B^2$ por $2w\le Z$. Cauchy en $\{C_A\ge Ba/4\}$ da probabilidad $\ge a^2/(16 C_0)$. Si $w\to0$, para cada $B$ fijo el primer término de (20) incluida la parte $O(B^2w)$ se acota por $C_1 B$ después de Markov. El umbral en $n$ sí puede depender de $B$ y de la sucesión. Al retirar $\sum_p C_p^2>32 C_0 C_1 B/a^2$ queda probabilidad $\ge a^2/(32 C_0)$. Allí $N_A\ge C_A^2/\sum_p C_p^2\ge Ba^4/(512 C_0 C_1)$. Se puede disminuir la constante para los dos requisitos de (6). Esta prueba de (5)–(6) permite $A$ dependiente de $r$ y no exige que un mismo $x$ sirva para todos los $A$.

## 5. Qué se cuenta en (21)–(22a)

Preciso el dominio de (21) mediante la fórmula
$$
 N'=\#\{p\in S_x:\exists k\in\mathcal K,\ d(y_{p,k})\ge\eta D(x)\}.
$$
Con $\eta>0$ fijo, cada etiqueta señalada aporta al menos $\eta$ a la suma de $d(y)/D(x)$ sin recorte. Para dos etiquetas distintas se aplica la segunda cuenta de (20), que ya se había hecho sin recortar. Esto prueba (21).

**Falsación si se omite $p\in S_x$.** Tómense $B=1$, $b_p=1$, $\eta=1/2$ y clases independientes uniformes. Para todo $r$ permitido, $x\in[n/4,n/2]$ entero y $p\ne q$, los tres sitios $x,x+pr,x+qr$ están en $I$ y son distintos. Retiro temporalmente los primos de $\mathcal P$ divisores de alguna de sus diferencias. Hay a lo sumo seis por $3u>1$, entre ellos $p,q$. Hago que todos los retirados fallen en los tres sitios, con probabilidad $1-o(1)$. Cada primo restante $t$ acierta en cada uno con probabilidad $1/t$ y no puede acertar en dos. La probabilidad de dos aciertos exactos en cada sitio tiende uniformemente a
$$
 e^{-3s_0}s_0^6/(2!)^3>0.
$$
En efecto se multiplica $\prod_t(1-3/t)$ por la suma sobre seis primos distintos ordenados de los productos de $1/(t-3)$, dividida por $(2!)^3$. Las repeticiones en la sexta potencia cuestan $O(\sum_t1/t^2)=o(1)$. Como $Z\sim s_0^2$ uniformemente, en ese suceso $\mu(x)\gg1/n$ y ambas llegadas contarían. Promediar las clases y sumar sobre $x,p,q$ daría $\gg|\mathcal P|^2$ en vez de $O(1)$. La restricción ya está implícita en el inicio del §5 del informe. Conviene conservarla al citar el resultado.

Para (22), fijados $x,p,k$ antes de $r$, cada posible compañero exige una clase concreta de $r$ en su módulo. La esperanza de $d(y_{p,k})$ es $O(s)$ por §3. La unión sobre $h$ etiquetas y $2B$ letras cuesta $O(Bhs/T)$ por Markov. Si $w\to0$ y $T=a s_0/(32w)$, las listas de longitud $o(1/w)$ tienen probabilidad decreciente para $B$ fijo. El coste de las llegadas con $d(y)\le T_0$ fijo en la suma ponderada es $O_B(T_0w)+o_B(1)$ por el argumento del recorte inferior.

En (22a) la referencia es $\Pr(X)\Pr(P_*\mid X)\Pr(r\mid X)$. Su probabilidad de éxito $q_0$ es $O_{a,u,v,B}(w)$ para ese mismo umbral alto, incluso con elección aleatoria de etiqueta. La divergencia entre la ley verdadera y la referencia coincide con $I(P_*;r\mid X)$ por definición. Al agrupar el éxito y su complemento y aplicar Jensen a $t\log t$, para $q_0>0$ esa divergencia es $\ge\gamma\log(1/q_0)-\log2$. Si $q_0=0$ la ley verdadera es absolutamente continua respecto de la referencia en este espacio finito y $\gamma=0$. Esto da (22a). Elegir el primer éxito en (5) y desempatar de forma fija proporciona $\gamma$ separado de cero.

En el sorteo común y con etiqueta uniforme en $S_x$, la probabilidad recortada es exactamente $E_{r,\mu}(N_{\mathcal P}/D)$. Está acotada por $O_B(w)$ usando la prueba de indicador de §2 y sumando las $2B$ letras. La cantidad sin dividir por $D$ responde a otra pregunta. Tampoco se pueden identificar los intervalos de $r$ de (4) con los de (3).

## 6. Geometría del contraensayo y la diferencia de (24)

En $\mathbb F_Q$ con $Q$ primo impar grande, $m=|S|$, $m/Q\to c\in(0,1)$, las coordenadas libres en una fila del modelo son $V_1,\ldots,V_5,W,Z'$. Hay $Q^{12}$ sitios. Para parámetros $t\ne t'$ y códigos $u_0,u_1$, despejar da
$$
 V=(u_1-u_0)/(t'-t)-(t+t')W,\qquad
 U=u_0-t(u_1-u_0)/(t'-t)+tt'W.
$$
Queda fijado $W_6$ por $U_6=0$, con $Q^5$ elecciones y valores únicos de $Y,Z'$. Los códigos de un mismo parámetro son incompatibles si difieren. Tres parámetros distintos determinan el polinomio vectorial cuadrático y por tanto como máximo un sitio. La alternancia de $A_0$ reduce la última condición a una función afín de $t$ que se anula para dos parámetros solo si sus dos coeficientes son cero. El soporte $H$ de cruces tiene así $Q^{17}$ de los $Q^{19}$ sitios y $Q^{11}$ de cada fila. Su grado es $m$, de modo que $\mu$ es uniforme allí, $w=(m-1)/Q^2$ y $Z=m(m-1)/Q^2$.

El incremento conserva $U_6$ y ambas ecuaciones de su fila. Para otro parámetro $a$, la variación del código es $k(a-t)(e_1+(a+t)b e_2)$. Es distinta de cero y las variaciones de dos ramas de parámetros diferentes no coinciden para un código nuevo, pues igualar las dos componentes y dividir la segunda por la primera forzaría $a+t=a+t'$. Aquí $b=r\bmod Q\ne0$ y las letras son no nulas y distintas módulo $Q$ para $Q>2B$.

Con $\rho=Z'-V\cdot A_0W$ en un origen cualquiera de la fila, la condición de llegada a $H$ queda
$$
 0=\rho+k(t+z-W_2-bV_1)-k^2 b .
$$
En $H$ se recupera (23). En una fila y con $r$ fijo, $V_1$ es libre al fijar $W$. Así cada letra gana en $1/Q$ de los orígenes múltiples y los éxitos de letras distintas son disjuntos. El producto medio de los dos $d$ en la fila es $(m-1)^2/Q^2$ por letra. La probabilidad previa es $2B/Q$. En todo $H$ y con $r$ fijo, para cada letra hay a lo sumo una etiqueta ganadora y el candidato $t$ es uniforme por $W_2$. La media posterior es $2Bm/Q$, o $2B|A|/Q^7$ para cualquier subfamilia $A$ por la cuota $Q^{-6}$ de cada fila en $H$. La cota puntual $2B$ da probabilidad positiva de multiplicidad proporcional a $B$ con masa fija, aun si $A$ depende de $r$.

Fijado el origen, para dos etiquetas distintas y dos letras se obtiene $t-t'=b(k-l)$, imposible para $k=l$ y determinante de $b,z$ en otro caso. Para dos letras distintas de la misma fila se obtiene $b=-\rho/(kl)$, luego $z$ único. Esta última cuenta también vale con origen simple y no admite solución con $\rho=0$. Una cifra doble especifica una clase módulo $Q^2$. En la criba del autor $z_{\rm criba}\le Q^{19/1000}<Q$ y $R/Q^2\asymp_B Q^{10}$, así que cada clase cuesta $O(1/Q^2)$ en probabilidad. Para una sola etiqueta y letra hay a lo sumo $Q-1$ clases. Esto verifica los análogos de (10), (17), (22) sin suponer equiprobabilidad de las cifras. Para $c=s_0$, $T/(m-1)\to a/(32s_0)<1$ en el umbral alto, y $\log m=\log(1/w)+O_c(1)$ acota por arriba la información necesaria en el modelo.

El contraensayo conserva estas cotas y la unicidad de ternas. No reproduce los saltos enteros de paso producto, los primos distintos de las etiquetas ni los cruces de dos códigos del mismo parámetro. Incluso si $b=0$, (23) sigue dando a lo sumo una etiqueta por letra en una raíz. Esto separa los dos órdenes de elección a nivel de los datos conservados.

En (24) se cambia a $r$ entero uniforme. Al contar solo compañeros distintos ajenos a $p,q$ se obtiene una minoración, incluso si algún divisor de $r$ conserva otra etiqueta inicial. Los pesos interiores propuestos, sin multiplicador adicional, miden a lo sumo uno por la normalización de la convolución. Sus semianchos son a lo sumo $200(4K/10000+1)$ y $200(4R/10000+1)$, suficientes con el redondeo de los centros. Sus masas son $\asymp K,\asymp R$. Los dos destinos permanecen en $I$ porque $c\le pq=o(n)$ y los saltos son $\le n/8$. El carácter cero aporta $\gg KR(s^2-o(1))$ tras retirar $p,q$ y la diagonal. (14) con $a=1$ controla los demás con $o(KR)$. Dividir por $R+O(1)$ prueba (24). La minoración es para enteros y sin recorte. Para primos el peso de criba usado en (10) solo permite la desigualdad superior.

## 7. Control exacto y relevo

Ejecuté el [control de revisión](control.py) y los siete controles del §7.1 del autor en Python 3.12.14, biblioteca estándar, con `timeout=8` en `subprocess.run` y `RLIMIT_AS=2000000000` bytes por proceso. Las cuatro variantes por ruta fueron

~~~sh
python3 -B research/reviews/lectura_paso/control.py
python3 -B -O research/reviews/lectura_paso/control.py
python3 -B research/reviews/lectura_paso/control.py --self-test
python3 -B -O research/reviews/lectura_paso/control.py --self-test
~~~

Los 32 procesos dieron el resultado previsto, códigos 0 y 10, salidas normales y optimizadas idénticas y canal de error vacío. En la tanda completa final los tiempos máximos medidos fueron 1,720 segundos para el control propio y 2,571 segundos para el conjunto de programas, por ejecución. Las dos salidas del programa de autor coinciden exactamente con las de su §7.2. En particular los 37 compañeros coincidentes de su ensayo se cuentan aparte, y su mutante reduce de cuatro a tres la primera cuenta plantada. El control de autor prueba identidades finitas, con parámetros que no imponen todos los límites de la franja. Mis salidas fueron

~~~text
CONTROL_OK franja (1311, 2676, 1324, 3964, 47066, Fraction(2703921025913, 87108267421440), 73, 12914, 12671, 12428, 780, 396, 247) pasos enteros (1501, 534, 200, 511, 256) divisores (7614, 144, 168, 3720) caracteres (496604, 188) afín (30000, 1200, 4800, 1800)
VIOLATION: recorte (19) 401 499 2 2 masa obtenida 0 necesaria 6
~~~

* Tomé $n=10^7$, $u=\log(377)/\log(10^7)$ y $v=\log(420)/\log(10^7)$ como constantes. Las potencias enteras verifican $u>46/125>1/e$ y $v<3/8$. Se usan todos los primos de la franja, $379,383,389,397,401,409,419$, con residuos $250,215,114,267,9,395,55$ en ese orden. Las progresiones de paso producto generan 1311 sitios múltiples, $nZ=2676$, $nw=1324$. Formé las aristas sin consulta y clasifiqué sus diferencias. Para $L=5$ contrasté los extremos con los grupos por residuo y comprobé la desigualdad del número de vecinos de §A.5 en las 3964 combinaciones de fila y primo. Se suman 47066 pesos de ambigüedad. Al dividir por el número de consultas de **cada** fila y por $nZ$ se obtiene $J_5=2703921025913/87108267421440$.
* Para $B=3$, $b_p=1$ y los 73 primos del bloque común, el peso orientado es 12914, se conservan 12671 y los empates pesan 12428. Se comprueba $2\cdot12671=12914+12428$ y la identidad por fila, primo, módulo de la letra y umbral $T=1,2,3$. Se cuentan 780 pares de compañeros en ramas distintas sin ordenar las ramas, 396 con compañero común, y 247 pares de saltos acertados de una misma fila. Se cuenta cada ocurrencia con su origen y su consulta.
* En $x=4321987$, $p=401$, $q=383$, $r=499$, las llegadas con letras $2,1$ tienen el compañero común $419=2p-q$. En la arista de $p$ los dos valores de $d$ son 2 y 3. Para $T=2$ el mutante conserva solo la orientación positiva al aplicar $d(y)\le d(x)$ y pierde el producto seis. El ensayo usa este umbral para la identidad finita de inversión, válida para todo $T$. La condición sobre $Tw$ solo interviene en la cota asintótica de la masa eliminada.
* En el mismo bloque de todos los enteros, para las letras $(1,1),(2,1),(-1,2)$ y todas las parejas ordenadas de primos, las 1501 contribuciones se separan como en §A.4. Son 534 de compañeros distintos ajenos a $p,q$, 200 que usan $p$ o $q$ en la otra rama, 511 con compañero común divisor de $mp-hq$ y 256 con compañero común que divide el paso sin dividir $mp-hq$. En el último grupo comprobé que cada terna de etiquetas determina un único origen.
* Para los dos representantes centrados del anexo se comparan las parejas de denominadores por enumeración de caracteres y por divisibilidad. En el rectángulo de radio 45 se hallan 7614 contribuciones con ambos numeradores no nulos, 144 con el primero nulo y 168 con el segundo nulo. Se cuentan también 3720 residuos en el contraste de (16), incluidas las excepciones. En (18) se integran los caracteres por ortogonalidad entera para cinco pares de pasos, conservando el índice de $r\bmod 7$. El peso común es 496604. Suprimir el filtro $h\mid z'-i$ añadiría 188 ternas espurias.
* En la sección de $\mathbb F_5$ con $S=\{1,2,4\}$ se varían $V_1,W_2,t,\rho,b,z,k$, con $b\ne0$, $B=2$ y las demás coordenadas como en el control. De 30000 llegadas, 1200 éxitos parten de sitios múltiples y 4800 de simples. Para las 1800 parejas sin ordenar de letras y orígenes simples hay una única pareja de cifras que funciona. Para los orígenes múltiples no la hay. El barrido no asigna la ley uniforme a las cifras del primo.

Además ejecuté

~~~sh
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_paso/control.py
git diff --no-index --check /dev/null research/reviews/lectura_paso/informe.md
python3 tools/check_public.py
~~~

Sin diagnósticos de espacios. Los cotejos frente a `/dev/null` devuelven 1 por diferencia de contenido. El control de ficheros públicos dio `Control local OK`. Los ensayos contrastan identidades y cuantificadores finitos. La uniformidad y los límites se justifican mediante la prueba escrita.

**Primer obstáculo y siguiente ensayo.** El peso de dos llegadas de (24) tiene un término principal para pasos enteros. Seguiría faltando convertirlo en una masa de orígenes con dos etiquetas útiles y, después, en una fracción de las incidentes. Propongo medir en (24) las ramas que satisfacen simultáneamente $\eta D(x)\le d(y),d(z)\le d(x)$, con $\eta>0$ fijo. En ese sector los pesos divididos por $D(x)^2$ son acotados y (21) permite medir la multiplicidad para la consulta prima. El §A.4 propone la fórmula sin recorte y el control análogo de multiplicidad para la consulta entera. La reversión de una sola arista cambia la raíz de la otra. La pareja de letras iguales en (23) es un ensayo negativo previo a la poda. Una minoración obtenida en enteros tampoco se traslada automáticamente a primos. Continúan abiertas la cota uniforme de la ficha y las dos preguntas del #688.

## Anexo A del revisor · Una consulta común con un número creciente de saltos

Propuesta nueva separada del dictamen. No uso B-253 ni una concentración de los grados en una escala. En (4) admito **todo entero $1\le B\le n^{3v-1}$** fijado junto con los $b_p$ antes del sorteo. Para $0<a<s_0$, $0<\epsilon<1$ fijos existe $c=c(a,u,v,\epsilon)>0$ tal que, para todo $n$ suficientemente grande y toda asignación, salvo a lo sumo $\epsilon$ de los primos $r\in(R,2R]$, para todo $A$ con $a_A\ge a$ y todo umbral permitido en §1.2 del autor,
$$
 \Pr_\mu\!\left\{N_A(x,r;T)\ge
       \max\!\left(1,\frac{cB}{1+Bw}\right)\right\}\ge c.                \tag{A1}
$$
La excepción puede depender de $B$ y de los multiplicadores. Con $B=\lfloor n^{3v-1}\rfloor$ esto permite exigir $\gg 1/w$ primos distintos. Sigue siendo necesario elegirlos después de conocer $r$.

### A.1. Una segunda frecuencia en (15)

Pongo $\tau=(3-8v)/16>0$, $z=\lfloor n^\tau\rfloor$ en la criba. Entonces $R\ge n^{2-4v}/16$ y $R/t\gg n^{2-5v}$, con $2-5v>4\tau$. Así $r>n^v$ y (12) y la cota por clase siguen siendo uniformes. En efecto $z^2\ll R^{1/2}$ y el error en la clase es $O(z^4)$. Además $|m|,|h|\le n^{4v-1-u}<n^u$ y $|mp-hq|\le2 n^{4v-1}<n^{2u}$ eventualmente. Sigue valiendo la separación de $t=t'$.

En esta sección denoto por $a_0=[d,e]\le z^2$ el índice de criba. Para $t\ne t'$ retengo junto con $H_1$ el representante centrado $H_2$ de $q f t'+p g t\bmod tt'$. Cada uno es no nulo para toda frecuencia distinta de $(0,0)$ por las dos biyecciones. Al reducir módulo $t$ y $t'$ se obtiene
$$
 t\mid X=a_0mH_2-qH_1,\qquad
 t'\mid Y=a_0hH_2-pH_1.                                               \tag{A2}
$$
No pueden anularse $X,Y$ a la vez, ya que implicarían $mp=hq$. Cada entero no nulo de esos dos tiene módulo $O(n^3)$ y por tanto solo $O_u(1)$ divisores primos mayores que $n^u$. Para cada pareja de denominadores y cada $H_1$ hay a lo sumo una pareja $(f,g)$.

En un bloque $P\le t<2P$, $Q\le t'<2Q$ pongo $U=4PQ$. La cota de (15), ya dividida por $KR/a_0$, queda mayorada por
$$
 \frac C{PQ}
  (1+R|H_1|/(a_0U))^{-200}(1+K|H_2|/U)^{-200}.
$$
Si $XY\ne0$, por (A2) hay $O_u(1)$ parejas por par de enteros $H_1,H_2$. Primero se acota la multiplicidad para $|H_i|\le n^{2v}$ y después se extiende la mayorante positiva a todos los índices no nulos. La suma cuesta $O(a_0PQ/(KR))$, usando $\sum_{j\ne0}(1+|j|/L)^{-200}\ll L$ para $L>0$. Si $X=0$, fijado $H_1$ queda fijado $H_2$ y hay a lo sumo $O(P)$ parejas porque $Y\ne0$. Se paga $O(a_0P/R)$ al omitir el segundo factor de decaimiento. Si $Y=0$ se paga $O(a_0Q/R)$.

Sumando escalas diádicas y restituyendo $KR/a_0$, el total de módulos por índice de criba es
$$
 \ll n^{2v}+K n^v\log(2n)\ll n^{2v},
$$
pues $K\le n^{1-2u}$ y $2u+v>1$. Tras abrir los pesos, dividir por el número de primos y comparar con $K$, el error es
$$
 \ll z^4 n^{2v}\log(2n)/(KR)
 \ll n^{4\tau+8v-3}\log(2n)=o(1).
$$
El principal de frecuencia cero se conserva con los signos, exactamente como en §3. Queda (10) con constante uniforme en el rango nuevo.

### A.2. Primer momento sin exigir simultaneidad de cada error

Para las pruebas $F=d_p$ y $F=d_p1_{d_p<T_*}$ y cada letra, (9) da
$$
 E_r |C_{p,k b_p}(r;F)|^2
       \ll B n^{7v-3}\log^3(2n).
$$
Con $B\le n^{3v-1}$ la potencia es a lo sumo $10v-4<0$. Por Cauchy, la media de
$$
 \frac1B\sum_p\frac1p\sum_{k\in\mathcal K}
              |C_{p,k b_p}(r;F)|
$$
es $o(1)$ para cada una de las dos familias de pruebas. Markov da $o(1)$ fuera de una fracción decreciente de consultas. La suma de valores absolutos controla todos los subconjuntos $A$, incluso elegidos después de $r$. Los redondeos cuestan $O(n^{2v-1})$ tras dividir por $B$ en el primer momento normalizado. Como $|k|b_pr\le M_p/8$, la inversión y el coste de los extremos de §4 conservan $E_\mu C_A\ge Ba/2$ en estas consultas para $T_*$ y por monotonía para todos los $T$ permitidos. La diagonal de (20) cuesta $O(B)$ en media conjunta por la mayoración sin recorte y la misma suma de errores.

### A.3. Segundo momento en la nueva escala

En (R1) para $E_p=I_p\cap H$ se tiene $e_p=\alpha_p$. La suma de errores para letras distintas de la misma fila, después de normalizar y sumar todas las parejas, es
$$
 \ll B^3 n^{4\tau+(7v-3)/2}\log^2(2n)
                  \sum_p\frac{\sqrt{\alpha_p}}p
 \ll B^3 n^{4\tau+(7v-3)/2}\log^2(2n)\sqrt w.
$$
El último paso usa Cauchy y (1). Al dividir por $B+B^2w$, la parte que depende de $B,w$ queda acotada por
$$
 B^{3/2}\frac{\sqrt{Bw}}{1+Bw}\le \frac12 n^{3(3v-1)/2}.
$$
Así el error relativo es $O(n^{4\tau+8v-3}\log^2(2n))=o(1)$. Por §A.1 para las filas distintas, y (R1) para el principal de una misma fila, se obtiene
$$
 E_r E_\mu\sum_p C_p^2\ll B+B^2w,\qquad
 E_r E_\mu C_{\mathcal P}^2\ll B^2 .
$$
Se pueden usar aquí los $C_p$ de $T=1$ para mayorar todos los demás. Markov conserva ambas cotas con constantes dependientes de $\epsilon$ en al menos $1-\epsilon$ de las consultas, incluyendo la condición de §A.2. Para cada $A$ y cada una de estas consultas, Cauchy da probabilidad $\gg1$ de $C_A\ge Ba/4$. Retirando donde $\sum_p C_p^2$ exceda un múltiplo fijo suficientemente grande de $B+B^2 w$, aún queda probabilidad $\gg1$. Allí $N_A\ge C_A^2/\sum_p C_p^2$ prueba (A1).

Finalmente (7) da $\alpha_p\gg n^{1-3v}$ para todo $p$, luego $w\gg n^{1-3v}$ por (1). Para $B=\lfloor n^{3v-1}\rfloor$ resulta $Bw\gg1$ y $B/(1+Bw)\gg1/w$. Si $w\to0$, también se puede elegir $B=\lfloor w^{-1/2}\rfloor$, eventualmente admisible. En ese caso (A1) exige $\gg w^{-1/2}$ etiquetas usando $T=T_*$. En cambio cualquier lista previa de longitud $o(w^{-1/2})$ falla con probabilidad tendente a uno por (22), cuya cota por clase sigue siendo uniforme por §A.1.

**Límite.** Hacer crecer $B$ acorta el bloque de primos y permite más saltos. El coste superior para la etiqueta previa pasa a $O(Bw)$ por (9) en media relativa para el indicador. Cuando $B$ llega a la escala $1/w$, ese coste ya puede ser de orden constante. La extensión no da una cota positiva uniforme para $J_L$ con $L$ fijo ni una mejora de $1/e$.

### A.4. Una fórmula para todos los pasos enteros de (24)

La misma pareja de frecuencias permite calcular la media completa. Con el rango de $B$ del anexo, $p\ne q$, $m=kb_p$, $h=lb_q$ y $r$ **entero uniforme** en $(R,2R]$, sea
$$
 \omega=\max(0,mp,hq)-\min(0,mp,hq).
$$
Entonces, uniformemente en todas las clases, primos y letras,
$$
 E_{r\ {\rm entero}}\sum_{x\in I_p\cap I_q}d(x+mp r)d(x+hq r)
 =K s^2\left(1-\frac{3R\omega}{2n}\right)+o(K).                         \tag{A3}
$$
La proporción principal es al menos $13/16$, pues $R\omega\le n/8$. El caso de (24) tiene $m=h=1$. No se recortan los grados. El recuento no pide que el compañero de cada llegada sea nuevo.

**Cuenta rectangular.** Tomo $x=c+pqj$ y llamo $\Phi(j,r)$ al número de parejas ordenadas de compañeros distintos y ajenos a $p,q$ que satisfacen (13), sin imponer que las llegadas estén en $I$. Para dos intervalos de enteros $J,L$ con $|J|\le K+1$, $|L|\le R+1$ se tiene
$$
 \sum_{j\in J,\ r\in L}\Phi(j,r)
 = |J|\,|L| \sum_{\substack{t\ne t'\\t,t'\notin\{p,q\}}}\frac1{tt'}
                  + O(n^{2v}\log^2(2n)).                              \tag{A4}
$$
En la expansión de (13) uso (A2) con $a_0=1$. Si $XY\ne0$, por cada $H_1,H_2$ hay $O_u(1)$ parejas. Por las sumas geométricas, la contribución por pareja se acota en módulo por
$$
 \frac C{tt'}\frac{tt'}{|H_1|}\frac{tt'}{|H_2|}
 \le \frac{C n^{2v}}{|H_1H_2|}.
$$
Se suma sobre $1\le |H_i|\le n^{2v}$. Si uno de $X,Y$ es cero, por cada $H_1$ se determina $H_2$ y hay $O(n^v)$ parejas. Usando $|J|\ll K$ en vez de la segunda suma geométrica, el coste es $O(K n^v\log(2n))$, absorbible como en §A.1. El carácter cero da el término escrito.

**Bordes.** Para cada $r$, los $j$ con los tres sitios en $I$ forman un intervalo de tamaño
$$
 K(1-r\omega/n)+O(1).
$$
Estos intervalos decrecen por inclusión al aumentar $r$. Parto los enteros del bloque en $\lceil\log n\rceil$ intervalos consecutivos de tamaños lo más iguales posible. En cada uno, los intervalos extremos de $j$ difieren en $O(1+K/\log n)$ posiciones por $R\omega\ll n$. La suma válida de $\Phi$ queda entre los dos rectángulos correspondientes por positividad. El coste total de cambiar los dominios en los principales y de los errores de (A4) es
$$
 O(R+KR/\log n+n^{2v}\log^3(2n))=o(KR),
$$
ya que $n^{2v}/(KR)\ll B n^{5v-2}\le n^{8v-3}$. El coeficiente de (A4) es $s^2+O(n^{-u})$ y la media entera de $r$ es $3R/2+O(1)$.

**Compañeros restantes.** Cada llegada en el intervalo conserva su propia etiqueta, pero ahora el paso puede ser múltiplo de otras. Si la primera llegada guarda $q$, se exige $q\mid r$. Por cada $j$ y cada compañero $t'\ne q$ en la segunda llegada hay una clase adicional de $r\bmod t'$. Por el resto chino el coste total es $O(K(Rs/q+n^v))=o(KR)$. Análogamente se cobra $p$ en la segunda. Para $t=t'$ ajeno a $p,q$, el único posible $t\mid mp-hq$ cuesta $O(K(R/n^u+1))$. Si $t\nmid mp-hq$, entonces $t\mid r$ y $x\in I_t$. Por unicidad de la terna hay a lo sumo un $j$ por $t$. El coste es $O(Rs+n^v)=o(KR)$. Dividir por $R+O(1)$ concluye (A3). En particular, para pasos enteros también se obtiene el control de multiplicidad de (21) con $p\in S_x$ por la misma suma sobre $p\ne q,k,l$.

La fórmula (A3) separa las clases genuinas del ensayo afín para letras iguales ya en la media íntegra. La parte de esa masa que sobrevive a los dos recortes de llegada sigue abierta.

### A.5. Qué se mantiene en el sorteo original

Para $4\le L\le n^{3v-1}$, incluso variable, se conserva en **cada** fila y salvo una fracción $o(1)$ de sus primos $r\in(M_p/L,2M_p/L]$ la cota
$$
 \left(1-\frac1{\lfloor L/2\rfloor}-o(1)\right)\alpha_p
       \le J_{p,r}\le (1+o(1))L\alpha_p .                               \tag{A5}
$$
Los errores son uniformes en fila, $L$ y clases. En particular $w\ll J_L\ll\min(1,Lw)$. Para cada $L>2$ **fijo** se tiene $J_L\asymp_L w$, admitiendo dependencia adicional en $u,v$.

En efecto, sea $h_r=\lfloor m_p/r\rfloor$. Cada índice de la fila tiene $h_r-1$ o $h_r$ vecinos distintos de él en su residuo módulo $r$. Son todos los saltos posibles, pues la diferencia de índices es $\le m_p-1\le M_p$ y $r>M_p/L$. Además $m_p\ge\lfloor M_p\rfloor\ge r\lfloor L/2\rfloor$ y $h_r\le L+1/r$. Sea $Q_{p,r}$ la esperanza condicional, dados $p,r$, del número de esos vecinos en $H$. Se tiene
$$
 J_{p,r}\le Q_{p,r}\le h_r J_{p,r}.
$$
Al centrar el origen en la suma de $Q_{p,r}$ para cada $1\le|j|\le L$, el principal es $s_p/K_p$ veces la suma, sobre $y\in I_p\cap H$, del número de vecinos de $y$ en la **fila entera**. Está entre $(1+o(1))(h_r-1)\alpha_p$ y $(1+o(1))h_r\alpha_p$. Para cada $j$ el segundo momento de (9) con el indicador, relativo a $\alpha_p$, es $O(L n^{7v-3}\log^3(2n))=o(1)$. Por Cauchy, la media absoluta de la suma de errores es $o(L\alpha_p)$. Markov y $h_r\gg L$ prueban (A5). El control en media absoluta también da la superior global. Para $2<L<4$ fijo basta, en la inferior, restringir a $M_p/L<r\le M_p/2$. Allí $h_r\ge2$ y la fracción de consultas retenida tiende a $L/2-1>0$ por el teorema de los números primos. No se reivindica este argumento de borde para $L=2$.

Así mejora la comparación con $w$ en la fila previa. No se ha separado de cero el propio $w$.
