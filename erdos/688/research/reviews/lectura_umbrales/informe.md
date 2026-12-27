# B-302 · Revisión del producto con dos llegadas recortadas

Codex, revisión independiente `lectura_umbrales`, lote 180, 27 de diciembre de 2026 UTC. Estudio el [informe de `dos_umbrales`](../../packets/dos_umbrales/informe.md) del orquestador y su [verificador](../../packets/dos_umbrales/verificar.py). Copia `a674162bfe71005074c79f4bd2d41841bfa61c61` en `r20/lectura_umbrales`, inicialmente igual a `main`, sin remoto. Desde la reserva `d8c792d960f4cbdb6e0c64eac9cc78494eba554c` solo cambia el catálogo. Versiones 112/13/230, clave `a633d99c11186f776f8cf7b6cd83967d9552c46508ffa5abf34afa75c39ed35c`.

**Ensayo inicial y criterio de parada.** Para una clase por primo de $(n^{0{,}368},n^{0{,}369}]$ y $w\to0$, pongo a prueba la cota constante de (2) con una sola dirección elegida antes de ver el paso, para ambas leyes. Busco primero si una concentración de los grados en el último bloque, en empates del cuantil o en los múltiplos de un divisor de criba puede hacer que el coste de (13) supere el principal de (15). Para distinguir la masa de una probabilidad quiero poner a prueba (18) y (19) con las prohibiciones de (1) y las marcas de (6). El criterio es identificar el primer fallo o reconstruir el resultado con sus hipótesis y precisar qué impide excluir $w\to0$ en el problema 688.

**Dictamen favorable como prueba escrita a (1)–(19) en los dominios del informe.** Las igualdades de (18) cuentan las llegadas múltiples **antes** de las exclusiones de etiquetas. La masa de parejas sobrevive asintóticamente a las exclusiones, con la consulta uniforme del modelo. En (19) se exige cruce de las dos etiquetas, una marca de la raíz, otra de la primera llegada y, opcionalmente, un carácter de la consulta. La ley cribada de (2) admite compuestos. El signo se escoge una vez por asignación y subfamilia. La cota de (2) no da probabilidad separada de cero ni una mejora de $1/e$. El [anexo A](#anexo-a--una-condición-sobre-los-grados-para-obtener-probabilidad) aporta una condición suficiente nueva. El anexo B trata la elección de las mismas ternas para ambas leyes. Ambos anexos quedan fuera del dictamen.

| Afirmación | Resultado del contraste |
|---|---|
| (1)–(3) | Se conserva una constante del producto recortado con las tres intersecciones indicadas. El coste en probabilidad de una sola etiqueta uniforme, previa al paso, es $O(w)$. |
| (4)–(6) | Cotas uniformes por fila y por pareja. La pérdida de Fourier con criba cabe en el error admisible $o(KM\delta)$. |
| (7)–(10) | Valen las dos cotas de criba. La inferior de (10) usa raíces interiores para **todo** el intervalo de pasos. La superior vale para cualquier conjunto de raíces. |
| (11)–(15) | La potencia $15/16$ permite fijar $\alpha$ antes de $\gamma$. El umbral alto admite el empate. Jensen cobra la diagonal una sola vez. |
| (16)–(18) | La tabla conserva los tamaños para parámetros distintos, las ternas únicas y la consulta lineal común. La frase sobre consulta fija con $b_0\ne0$ es para la cuenta de ramas múltiples. |
| (19) | Es una comparación con la **media de la fila de la tabla**. Sustituirla por la masa nominal de las etiquetas altera la precisión. La ley es uniforme en un espacio vectorial. |

## 1. Leyes y enlace con el problema

Sean $u=368/1000$, $v=369/1000$, $R=n^u$, $P=n^v$, $\ell=\log n$, $M=\lfloor n^{1-v}/16\rfloor$. En $I=[1,n]\cap\mathbb Z$ se usa una sola clase por primo $p\in\mathcal P=(R,P]\cap\mathbb P$. Denoto sus sitios por $I_p$, las etiquetas que aciertan en $x$ por $S_x$, $D=|S_x|$, $d=(D-1)_+$, $w=\sum_I d/n$, $Z=\sum_I Dd/n$, $s=\sum_{\mathcal P}1/p$, $s_p=s-1/p$, $s_0=\log(v/u)$. Fuera de $I$ uso conjuntos vacíos y grados cero, salvo extensión expresa. En una sucesión con $w\to0$, para todo $0<a<s_0$ fijo y toda $\mathcal A\subseteq\mathcal P$ de masa recíproca $\ge a$, las constantes de (2) deben ser uniformes después de fijar $a$. La subfamilia y las clases pueden variar con $n$. El umbral de validez en $n$ puede depender de la sucesión.

En la terna ordenada de cruce $(x,p,q)$ uniforme, $x$ tiene ley $\mu(x)=Dd/(nZ)$ y cada $p\in S_x$ tiene probabilidad condicional $1/D$. La segunda etiqueta es uniforme en las otras $d$. El sitio tiene $D\ge2$ casi seguramente y $\mathbf E_\mu(1/D)=w/Z$. El paso positivo se sortea independientemente de $x$ con ley uniforme en $\mathcal R=(M,2M]\cap\mathbb Z$, o en su parte $\mathcal R_\rho$ con todos los factores primos $>n^\rho$. Uso el mismo signo $\sigma$ en $y_p=x+\sigma pr$ para todas las etiquetas. Si $V_{pq}$ es el producto de los dos $d$ de llegada multiplicado por el indicador de (1) y por $1_{p,q\in\mathcal A}$, (2) mide
$$
 \mathbf E_{\mu,r}\frac{\sum_{p\ne q\in S_x} V_{pq}}{D(x)d(x)}
 =\mathbf E_{(x,p,q),r} V_{pq}.
$$
Solo la primera escritura contiene el divisor. El producto está acotado por $n^{0{,}22}$ en cada resultado del sorteo. La cota de probabilidad $c n^{-0{,}22}$ que se deduce directamente tiende a cero.

Para (4), con $\vartheta(X)=\sum_{p\le X}\log p$, el binomio central da $\vartheta(2m)-\vartheta(m)\le 2m\log2$. Redondear y sumar intervalos diádicos da $\vartheta(X)\ll X$ y, separando en $\sqrt X$, $\pi(X)\ll X/\log X$. En $\log(\lfloor X\rfloor!)$, las potencias de orden $\ge2$ cuestan $\le X\sum_{k\ge2}\log k/(k(k-1))$ y quitar los pisos del primer orden cuesta $\le\vartheta(X)$. La integral de $\log t$ da entonces $\sum_{p\le X}\log(p)/p=\log X+O(1)$. Por partes contra $1/\log t$ se obtiene $\sum_{p\le X}1/p=\log\log X+C+O(1/\log X)$, pues la integral de la cola del error es $O(\int_X^\infty dt/(t\log^2t))$. En particular $s=s_0+O(1/\ell)$, $|\mathcal P|\ll P/\ell$. En una intersección el resto chino da $n/(pq)+O(1)$. Así
$$
 \sum_{I_p} d=(n/p)s_p+O(P),\qquad
 Z=s^2+O(R^{-1}+P^2/n).
$$
Eventualmente $Z>0$ y $w>0$.

En (3) se invierte la orientación de **una** arista. Para cada llegada $y\in I_p$ con $d(y)>0$, los orígenes aportan $\sum_r d(y-\sigma p r)\le M s_p+O(P)$ en la ley entera. En la otra ley, (9) con $U$ y las clases prolongadas da $O(M\delta)$ y hay $\asymp M\delta$ pasos. Como $\sum_{d>0} D\le2nw$, después de dividir por $nZ$ ambas probabilidades son $O(w)$. Ninguna inversión de este tipo preserva por sí sola el origen de una segunda rama.

Si se excluyera toda sucesión con $w\to0$, por negación de los cuantificadores existiría $\epsilon>0$ con $w\ge\epsilon$ para todas las asignaciones y todo $n$ suficientemente grande en la banda. La suma de $1/k!$ para $0\le k\le6$ da $1957/720>125/46$, de modo que $1/e<u$. En el corte fijo $c=\exp(-1-\epsilon/2)<1/e$, las clases de la banda están disponibles, el exceso solo aumenta al añadir las demás y la capacidad total es $\le(-\log c+o(1))n$ por la cuenta anterior y $\pi(n)=o(n)$. Restar el exceso da al menos $(\epsilon/2-o(1))n$ huecos. Por monotonía $\limsup\varepsilon_n\le c$. Una cota inferior fija en la consulta de (3) bastaría. Se mantiene la diferencia con [B-294, §§1.1–1.2 y 5](../../packets/paso_primo/informe.md), que permite elegir la etiqueta después del paso en el resultado de multiplicidad. Aquí tampoco se pasa del promedio sobre enteros a primos.

## 2. El coste de dos marcas

Para cualquier representante $c$ de la clase de $p$, en los índices $i$ de $c+pi\in I$ la función $f_p(i)=d(c+pi)$ es la suma de las clases $i\equiv (a_t-c)\bar p\bmod t$ para $t\ne p$. Fuera vale cero y $J_p$ indica el intervalo. En el cuadrado la diagonal cuesta $O(n/R)$ y hay $O(P^2)$ términos cruzados de coste $\le1$ porque $R^3>n$. Así $\|f_p\|_2\ll P$. Para la otra parte de (5) rehice [B-298, (1) y (7)](../../packets/fases_por_pareja/informe.md) con todos los compañeros salvo el propio. En $H<t\le2H$ cada armónico no constante cuesta $\le1/H$ y las frecuencias distintas distan al menos $1/(4H^2)$ en el círculo. Tras modular y sumar sobre el intervalo, dos frecuencias cuestan $O(n/(pH))$. Ordenadas por distancia, las demás cuestan $\ll\sum_{j\le4\lceil H\rceil^2}H/j$ por la serie geométrica. La suma diádica da $\|\widehat{f_p-s_pJ_p}\|_\infty\ll P\ell$ porque $n/R^2<P$. En esta cuenta se quita exactamente $s_p$.

Para $p\ne q$ y $c\in[1,pq]$ simultáneo, $x=c+pqj$, $i=qj+\sigma r$ y el índice de $y_q$ respecto de $c,q$ es $i+(p-q)j$. Pongo $A_j=A(x)$ sobre las raíces, $B_i=B(c+pi)f_p(i)$ y $C=f_q-s_qJ_q$. Extiendo las secuencias por cero. Con $\widehat f(\alpha)=\sum f(i)e(-i\alpha)$, $e(t)=\exp(2\pi it)$, la suma a acotar en (6) es exactamente
$$
 \iint \widehat\nu(\beta)\widehat C(\alpha)
 \widehat A\big(q\sigma\beta-(p-q)\alpha\big)
 \widehat B\big(-\alpha-\sigma\beta\big)\,d\alpha\,d\beta
$$
sobre el cuadrado unidad. Aquí $\nu$ depende solo del paso. Por ortogonalidad de caracteres, Parseval en $\alpha$ conserva la norma de $A$ incluso con pendiente entera $q-p\ne0$. Cauchy, (5) y $\|A\|_2\le\sqrt{K+1}$, $K=n/(pq)$, dan $\ll\Lambda P^2\ell\sqrt K$ con $\Lambda=\int|\widehat\nu|$. Las dos marcas de módulo $\le1$ se pueden fijar por pareja con todos los datos. Multiplicar $C$ por una tercera marca arbitraria destruye la justificación de la cota suprema.

Con $D_0=n^{0{,}004}$, para cada $d_0\le D_0$ los múltiplos de $d_0$ en el intervalo de pasos tienen transformada de norma integral $O(\ell)$, integrando el mínimo entre la longitud y $1/(2\|d_0\beta\|)$. Así $\Lambda\ll D_0\ell$ con los dos pesos de (7). El presupuesto exacto de potencias es
$$
 \frac{P^2}{M\sqrt K}\ll n^{4v-3/2}=n^{-0{,}024},\qquad
 \frac{\text{error de (6)}}{KM\delta}
 \ll n^{-0{,}020}\ell^3=o(1)
$$
si $\delta\asymp_\rho1/\ell$. Los pisos influyen en las constantes. Sin criba bastan $\Lambda=O(\ell)$ y $\delta=1$. Es un error aditivo por pareja y se aplica una sola vez para todas las marcas de sus bloques.

## 3. Criba de ambos signos y control de las excepciones

Fijo $Z_0=n^\rho$, $\delta=\prod_{l\le Z_0}(1-1/l)$ para primos $l$. La estimación de §1 y $\sum l^{-2}<\infty$ dan $\delta\asymp_\rho 1/\ell$. En los bloques $(Z_0^{2^{-j-1}},Z_0^{2^{-j}}]$ la masa recíproca es uniformemente acotada y la densidad $\delta_j$ de evitar los primos del bloque es $\ge c_0>0$, también al final. Trabajo primero en la ley uniforme de restos independientes para esos primos.

Sea $b_j$ el número de primos del bloque que dividen al argumento, $G_j=1_{b_j=0}$, $k_j=2(m_*+j)$, $U_j=\sum_{h=0}^{k_j}(-1)^h\binom{b_j}h$ y $E_j=\binom{b_j}{k_j+1}$. Para $b_j>0$, $U_j=\binom{b_j-1}{k_j}$ por Pascal. Por tanto $0\le U_j-G_j\le E_j$. Si $U=\prod U_j$, $G=\prod G_j$, entonces
$$
 0\le U-G\le\sum_j E_j\prod_{i\ne j}U_i=:U-L.
$$
Los pesos son pares. En cada desarrollo por divisores libres de cuadrados hay una única elección por producto, pues fuera de $U$ solo se admite el exceso de un primo en un único bloque. Cada coeficiente tiene módulo $\le1$ y cada divisor es a lo sumo $Z_0^{\sum_{j\ge0}(k_j+1)2^{-j}}=Z_0^{4m_*+6}$. Fijando $\rho=0{,}004/(4m_*+6)$ queda dentro de $D_0$.

Sea $e_j=\|E_j\|_{2,*}$. La unión sobre $h$ divisores elegidos acota $\Pr_*(b_j=h)\le C^h/h!$. Usando $\binom{h}{k_j+1}\le2^h$ se obtiene $e_j^2\le\sum_{h>k_j}(4C)^h/h!$. Por el cociente entre términos consecutivos son colas al menos geométricamente decrecientes para $m_*$ grande. Se puede fijar $\sum e_j$ tan pequeña como se requiera, uniformemente en $n$. Así
$$
 1\le\mathbf E_*U/\delta\le\exp\left(\sum_j e_j/c_0\right),\quad
 \mathbf E_*(U-L)\le\mathbf E_*U\sum_j e_j/c_0 .
$$
Esto prueba el intervalo de 0,99 a 1,01 en (7), sin suponer $L\ge0$.

Para traslaciones de diferencia $h\ne0$, las dos copias de $G_j$ tienen media de producto igual al producto de $1-1/l$ si $l\mid h$ y $1-2/l$ si $l\nmid h$. Está acotada por $\delta_j^2 S_j(h)$ con $S_j$ la parte del bloque en $S(h)=\prod_{l\mid h,\ l\le Z_0}(1-1/l)^{-1}$. Reemplazar ambas copias por $U_j$ añade a lo sumo $2e_j+e_j^2$ por Cauchy. La **cota superior** local vale al menos $c_0^2$, incluso si la media real es cero por paridad. Multiplicar los bloques cuesta un factor acotado y prueba el segundo momento de (7). Para (8) se expande $S^{16}$ en divisores con coeficientes positivos multiplicativos, de valor $\ll1/l$ en cada primo. Contar $\lfloor H/d_0\rfloor\le H/d_0$ deja un producto acotado por $\prod_l(1+C'/l^2)$. Sin criba valen directamente $U=L=G=\delta=S=1$.

**Recuento en intervalos.** Las sumas de $U,L$ sobre $M$ pasos difieren de $M$ veces sus medias independientes en $O(D_0)$ por los pisos. La fracción cribada está entre $(0{,}99-o(1))\delta$ y $(1{,}01+o(1))\delta$. Un factor de $r$ en ese conjunto excede $n^\rho$ si es primo y, como $r<n$, hay menos de $1/\rho$ factores con multiplicidad. En una rama de $p$, con grados extendidos por las clases sin límites de intervalo, cada compañero $t$ determina una clase de $r\bmod t$ por invertibilidad de $\sigma p$. Es independiente de cada condición de divisor de la criba porque $t>Z_0$. Con $F=U,L$ se obtiene (9) con error $O(PD_0)=o(M\delta)$, también para subintervalos con su longitud en el principal.

Para (10), con ambas llegadas siempre interiores sobre las raíces seleccionadas, se minora el numerador por la suma con $L$ usando que los **grados** son no negativos. Tras (6), el segundo grado se sustituye por $s_q$ en el principal, y (9) evalúa el primero sin aprovechar ningún signo de $L$. El cociente principal antes de $s_ps_q\sum A$ es al menos $0{,}99/1{,}01-o(1)$. Para la cota superior se usa $U$. Ahora, **después** de (6), se puede quitar la indicadora del segundo intervalo y prolongar la primera fila, por positividad de $U$. Esto cubre cualquier subconjunto de las raíces. El cociente superior es $\le1{,}01/0{,}99+o(1)$. Como $s_p,s_q\sim s$, se justifican los factores $1/2$ y $2$ con error $o(K)$, también sin criba. Las raíces pueden escogerse mirando los promedios en $r$, pero su indicadora no puede variar con el paso sorteado.

**Una llegada excepcional.** En un bloque completo $\mathcal B$ de $8M$ índices de $p$, con $H=M/q$ y $J$ los índices $j$ de las raíces elegidas de la pareja en el bloque, se tiene $|J|=a_{\mathcal B}H\le9H$ y $|j-j'|\le9H$. Si $0\le B\le1$ está soportada allí, la suma de (11) se mayora por $\sum_i f_p(i)B(c+pi)\Omega(i)$ con $\Omega(i)=\sum_{j\in J}U(i-qj)$, gracias a la paridad y positividad de $U$. Al elevar al cuadrado $\Omega$, para $j\ne j'$ y divisores $d_0,e_0$ del desarrollo se exige $\gcd(d_0,e_0)\mid q(j-j')$. Si se cumple se cuentan $8M/(t\,\mathrm{mcm}(d_0,e_0))+O(1)$ índices por compañero $t\ne p$ y, en caso contrario, ninguno. El término principal recompuesto obedece a (7), pues $S(q(j-j'))=S(j-j')$. Queda
$$
 \sum_{i\in\mathcal B} f_p(i)U(i-qj)U(i-qj')
 \ll Ms\delta^2 S(j-j')+O(PD_0^2).
$$
La diagonal cuesta $O(sMD_0^2)$ por $j$, dado $U\le D_0$. Los errores relativos a $MsH^2\delta^2$ tras sumar cuestan
$$
 \ll \delta^{-2}\left(PD_0^2/M+D_0^2/H\right)
 \ll n^{-0{,}254}\ell^2 .
$$
Aquí $H\gg n^{0{,}262}$ y $s$ está separado de cero. Cada diferencia no nula aparece $\le9H$ veces. Por (8) y Hölder,
$$
 \sum_{j\ne j'\in J} S(j-j')
 \ll (H^2)^{1/16}|J|^{30/16}=H^2 a_{\mathcal B}^{15/8}.
$$
Con $\sum f_p B^2\le\sum f_p B\le C_0\alpha sM$, Cauchy da (11) con la potencia $15/16$ y constante independiente de $\alpha$. El error uniforme es aditivo incluso si $J$ es vacío o muy pequeño.

Para (13), $A_{pq}(x)$ indica las raíces elegidas por pareja ordenada distinta de $\mathcal A$ y $m=(nZ)^{-1}\sum_{p\ne q\in\mathcal A}\sum_x A_{pq}(x)$. Cada llegada desde una raíz elegida debe permanecer en el mismo bloque completo que la raíz en su propia fila, para todos los pasos. La marca de los destinos se define en **todos** los bloques antes de aplicar (6) con $U$ por pareja. Para marcar la otra llegada se intercambian $p,q$ y se trasladan las indicadoras de raíces, sin exigir simetría. Los errores de Fourier son $o(nZ)$ tras dividir por el número de pasos, ya que $\sum_{p\ne q}K\le ns^2$. Sobre parejas y bloques de la primera fila,
$$
 \sum H\le\sum_{p\ne q}\frac{n/p+1}{8q}\le ns^2/8+o(n),\qquad
 \sum H a_{\mathcal B}=nZm .
$$
Hölder da $\sum H a_{\mathcal B}^{15/16}\le(\sum H)^{1/16}(nZm)^{15/16}$. El segundo grado aporta $s_q\le s$. Tras (11), dividir por $\asymp M\delta$ y por $nZ$ deja $Cs^2\sqrt\alpha\,m^{15/16}+o(1)$ como en (13).

## 4. Reconstrucción de (2)

Elijo $0<\alpha<1/2$ pequeño en función de $a$, y luego $\gamma>0$ con $2\gamma/\alpha<a s_0/4$. Pongo $T=\gamma/w$. Las filas de $\mathcal A$ tienen peso total $\sum_{p\in\mathcal A}\sum_{I_p}d\ge(as+o(1))n$. Cada bloque completo pesa $D_{\mathcal B}=8Ms_p+O(P)=(8s+o(1))M$ por progresiones. Todos los fragmentos finales cuestan $O((M+P)|\mathcal P|)=o(n)$. Para (14) descarto los bloques con peso de $d<T$ mayor que $\alpha D_{\mathcal B}$. El peso descartado es a lo sumo
$$
 \alpha^{-1}\sum_{0<d<T}Dd\le 2Tnw/\alpha=2\gamma n/\alpha .
$$
Quedan al menos $asn/2$ unidades. Cada incidencia contribuye su peso $d$.

Sea $h_{\mathcal B}$ el mayor entero cuya cola inclusiva pesa al menos $\alpha D_{\mathcal B}$. Existe y es $\ge\lceil T\rceil$ porque la masa en $d\ge T$ es al menos $(1-\alpha)D_{\mathcal B}$. La cola estricta pesa menos de $\alpha D_{\mathcal B}$. Seleccionar como posibles orígenes $d\ge h_{\mathcal B}$ y conservar en destino $d\le h_{\mathcal B}$ aprovecha dos veces la posibilidad de empate, en papeles distintos. El mutante de §6 distingue este punto.

Pongo $U_0=n^{0{,}11}$. Por (5), $\sum_I Dd^2=\sum_p\|f_p\|_2^2\ll P^3$. Al quitar orígenes con $d>U_0$ se pierden $O(n^{0{,}997})=o(n)$ unidades de $Dd$. En los marcados de la primera mitad de cada bloque tomo $+$, en los de la segunda $-$. Como $r\le2M$, todo destino de una rama marcada queda en su bloque. Si $g_\sigma$ cuenta dichas etiquetas en $x$, elijo un signo que maximice $\sum_x d(x)g_\sigma(x)$, desempatando libremente. Para él
$$
 \mathbf E_\mu(g_\sigma/D)
 =\frac{\sum_x d(x)g_\sigma(x)}{nZ}
 \ge \alpha as/(4Z)-o(1)\ge c_a\alpha
$$
con $c_a$ independiente de $\alpha$. El signo depende solo de datos previos al sorteo. Para las parejas ordenadas de estas marcas, en el soporte de $\mu$,
$$
 m=\mathbf E_\mu\frac{g_\sigma(g_\sigma-1)}{Dd}
 \ge \mathbf E_\mu\left((g_\sigma/D)^2-1/D\right)
 \ge c_a^2\alpha^2-w/Z\ge c_a^2\alpha^2/2
$$
eventualmente. La primera desigualdad usa $Dd\le D^2$ en un numerador no negativo y $g_\sigma\le D$. Esto comprueba (15).

Por (10), el peso inicial sobre estas raíces es $\ge s^2m/2-o(1)$. En destino, el peso malo de $d<T$ o $d>h_{\mathcal B}$ es $\le2\alpha D_{\mathcal B}\le20\alpha sM$ por bloque. Por unión con (13) la pérdida de ambas ramas cuesta a lo sumo $2Cs^2\sqrt\alpha\,m^{15/16}+o(1)$. Dividiendo la parte principal por $s^2m$, el coste es $\ll_a\alpha^{3/8}$. Se fija $\alpha$ para que cueste a lo sumo $1/4$. Esto explica el orden de las elecciones y la necesidad de no perder un factor por bloque en (6).

**Etiquetas repetidas.** Si $t\ne p$ está en el origen y en $y_p$, se exige $t\mid r$. Se paga por los $D(x)\le U_0+1$ candidatos en ambas ramas a la vez. Si $t\notin S_x$ acierta en $y_p,y_q$, divide $(p-q)r$ y no divide $r$. Hay a lo sumo un divisor de $p-q$ en la banda por $P<R^2$ y exige un residuo de $r\bmod t$, pues $t\ne p$. Por candidato el coste en cualquiera de las leyes es $\ll(M/R+1)/(M\delta)\ll\ell/R$. Ya recortado, el peso por pareja es $\le U_0^2$. Normalizar por $nZ$ cuesta en total $O(n^{0{,}33}\ell/R)=o(1)$. Se obtiene (2) para ambas leyes con el mismo signo y, por ejemplo, $c=s_0^2 c_a^2\alpha^2/16$. También se puede excluir en **probabilidad** todo conflicto a la vez entre ramas incidentes en cualquier origen recortado, por unión en $O(D(x)^2)$ candidatos y coste $O(n^{0{,}22}\ell/R)$.

La consecuencia tras (15) vale por ley. Para el conjunto de ternas cuya esperanza de $V_{pq}$ excede $c/2$, de proporción $b$, se tiene $c\le c/2+2s^2 b+o(1)$ por la superior de (10). Esto da $b\gg1$ por separado. El anexo B estudia la simultaneidad. Si $N$ cuenta las ramas incidentes que cumplen los recortes de grado, entonces $\sum V_{pq}/(Dd)\le N(N-1)$ y se fuerza el segundo factorial medio. Un momento acotado de orden $2+\eta$, $\eta>0$, daría $\mathbf E[N^2 1_{N>C}]\ll C^{-\eta}$ y permitiría conservar probabilidad positiva de dos éxitos **con elección posterior**. No se ha establecido ese momento.

## 5. Qué separa el ensayo afín

Con $Q$ primo impar, $m/Q\to s_0$, $\mathcal S\subset\mathbb F_Q^*$ de tamaño $m$, mantengo $(U,V,W,Y,Z')$ y las matrices $A_0,L_0$ del §6 del autor. La alternancia da $W\cdot A_0 W=0$. En la fila $(t,b)$ se fija $V_6=b_6/t-tW_6$ y quedan libres $V_1,\ldots,V_5,W,Z'$. Hay $Q^{12}$ sitios. Sustituir $b$ en la segunda ecuación deja una expresión afín en $t$ que se anula para dos parámetros distintos precisamente en $\mathcal H$. Allí hay grado $m$ y fuera grado $\le1$. En dos etiquetas de parámetros distintos $t,u'$, con $C=(b'-b)/(u'-t)$, resulta
$$
 V=C-(t+u')W,\qquad U=b-tC+tu'W .
$$
Se fija $W_6$, quedan $Q^5$ elecciones, y una tercera etiqueta concurrente determina todo por interpolación. Hay $Q^{17}$ sitios en $\mathcal H$ de $Q^{19}$ totales y $Q^{11}$ en cada fila. Luego $w=(m-1)/Q^2$, $Z=m(m-1)/Q^2$, $\mu$ es uniforme en $\mathcal H$ y $dw\to s_0^2$ allí. Los dos recortes de grado se respetan con $\gamma<s_0^2$. Los tamaños de fila y cruce corresponden al módulo nominal $Q^7$, con $u<7/19<v$.

**(16)–(18).** El incremento conserva las dos ecuaciones de la fila y $\Delta U_6=0$ porque $\Delta V_6=-t(b_0)_6$. Las diferencias de $W,V,Z'$ recuperan en ese orden $b_0,v_0,f$. Fijada la raíz, el parámetro uniforme da una llegada uniforme en la fila. Para una raíz en $\mathcal H$, la única condición extra es anular
$$
 Z'_{\rm nuevo}-V_{\rm nuevo}\cdot A_0 W_{\rm nuevo}
 =f-V\cdot A_0b_0-v_0\cdot A_0(W+b_0)
    +t\big((v_0)_1-(L_0b_0)\cdot A_0(W+b_0)\big).
$$
Fijados $x,b_0$ y las componentes segunda a quinta de $v_0$, las dos formas se especifican libremente, primero con $(v_0)_1$ y luego con $f$. En sentido inverso, con consulta fija y $b_0\ne0$, variar $W$ especifica la segunda y luego $V$ la primera, uniformemente en $\mathcal H$. Ello usa la no degeneración de $A_0$ y la invertibilidad de $L_0$. Con $m\ge2$,
$$
 \Pr(N=m)=Q^{-2},\qquad \Pr(N=1)=m(Q-1)Q^{-2},
 \qquad \mathbf E N=m/Q,\quad \mathbf E N(N-1)=m(m-1)/Q^2 .
$$
Así queda (18) en ambos órdenes indicados. El peso por pareja fija antes de exclusiones es $(m-1)^2/Q^2$.

Para un parámetro $a'\ne t$ la variación del código es $(a'-t)(v_0+tL_0 b_0+(a'+t)b_0)$. Igualar los cambios de dos ramas de parámetros $t,u'$ y dividir por $u'-t$ deja $v_0+(t+u'-a')L_0b_0+(t+u')b_0=0$. Cada coincidencia exige valores concretos de las cuatro coordenadas libres aun condicionando por $N=m$, $x$ y $b_0$. Cuesta $\le Q^{-4}$. Por unión son $O(Q^{-3})$ para las dos ramas prescritas y $O(Q^{-1})$ para todas. De aquí el producto constante con (1) y probabilidad de dos éxitos $(1-o(1))/Q^2$ para el sorteo de consultas.

**Falsación de una lectura más fuerte.** La consulta nula hace $N=m$ y conserva todas las etiquetas, de modo que (18) no es una igualdad exacta para las parejas ya filtradas. También con $b_0\ne0$ puede fallar la conclusión filtrada **por pareja y consulta fija**. Tomo $b_0=e_1$, $t\ne a'$ en $\mathcal S$ y $v_0=-(a'+2t)e_1$. Al llegar por $t$ se conserva el código de $a'$. Si $N=m$ sigue acertando esa etiqueta y se viola (1) para cualquier pareja que use $t$. El recuento en sentido inverso de (18) sigue siendo cierto para $N$.

**(19).** En una pareja con cruce, $y$ es independiente de $x$ y uniforme en la primera fila. El grado sobrante medio es exactamente $\bar d=(m-1)/Q$. El peso formal de todas las etiquetas con módulo nominal $Q^7$ sería $m/Q$ y al quitar solo la propia sería $m/Q-Q^{-7}$. La diferencia con $\bar d$ es de orden $1/Q$ porque las demás etiquetas del mismo parámetro están ausentes. Centrar con cualquiera de esas dos masas invalidaría el error $O(Q^{-2})$ ya con marcas uno, pues la media del producto es $\bar d^2$. Esta diferencia sí cabe en la escala más débil $n^{-0{,}024}\ell$ de (6) para $n=Q^{19}$.

Condicionando por $y\in\mathcal H$, de probabilidad $1/Q$, la segunda llegada es múltiple si y solo si $C_2=0$. Con $X=W_{x,1:5}$,
$$
 C_2=\big((2t+u')e_1+(A_0W_y)_{1:5}\big)\cdot X
       +V_{y,1}-C^{(1)}-tW_{y,1}
       -(L_0W_y)\cdot A_0W_y-W_{x,6}(A_0W_y)_6 .
$$
El signo final viene de la sexta componente de $L_0W_x$. La normal $\lambda$ es uniforme en $\mathbb F_Q^5$ por rango cinco y $b_*$ es uniforme aun dado $W_y$, pues $V_{y,1}$ queda libre. Extraer de la media el producto de $1/Q$, $m-1$ y $\bar d$ da precisamente $\bar d^2$. El núcleo restante $F=Q1_{\lambda\cdot X=b_*}-1$ tiene $\mathbf E_y F(X,y)F(X',y)=(Q-1)1_{X=X'}$, ya que para $X\ne X'$ las dos igualdades tienen probabilidad $1/Q^2$. Por Cauchy respecto de $y$,
$$
 |\mathbf E_{X,y} A(X)B(y)F(X,y)|^2
 \le (Q-1)Q^{-5}.
$$
La consulta se recupera linealmente de $y-x$ para la etiqueta fija, luego un carácter suyo se separa entre las marcas. El error $Q^{-2}$ del modelo, para $Q^{19}$ sitios, es menor que la escala relativa $n^{-0{,}024}\ell$ de (6) con un carácter y la media correcta. Por inversión, varios caracteres cuestan la suma de módulos de sus coeficientes normalizados. La comparación no conserva las progresiones $pq$ de enteros, el escalar común $r$, los cruces dentro de cada grupo $t$ ni la criba. El modelo solo refuta la suficiencia de los datos conservados.

## 6. Fuentes, comprobaciones y relevo

Leí íntegros el informe y el programa de B-302. Cotejé la ficha, reserva y relevo de autor, los [alcances de B-294](../../packets/paso_primo/alcance.md), [B-298](../../packets/fases_por_pareja/alcance.md), [B-292](../../packets/entropia_p/alcance.md), [B-266](../../packets/operador_filas/alcance.md), [B-265](../../packets/cuatro_colores/alcance.md) y [B-253](../../packets/copias_filas/alcance.md). De B-294 y su [dictamen](../lectura_paso/informe.md) importan los dos órdenes de consulta, el recorte de una sola arista y la limitación del anterior modelo de §6. La media del anexo A.4 de aquel dictamen sirve de contraste, sin usarse como premisa. De B-298 cotejé §§1–2 y [su revisión §1](../lectura_movimiento/informe.md). Para el antecedente de Fourier seguí también la parte de los armónicos en [B-295, (10)](../../packets/rango_producto/informe.md), [cúbico §2](../../../concentracion/ronda8/cubico.md) y [B-266, §3](../../packets/operador_filas/informe.md). La geometría inicial está en [campoTernas §§1–2](../../../concentracion/ronda8/campoTernas.md). B-302 usa la tabla afín sin reparación de parejas.

La lectura de los antecedentes fuera de estos pasos, del estado, del historial, del diario y de los cambios en la referencia fue parcial. Los pasos necesarios están reconstruidos arriba. No uso como premisa los resultados de reparación, los terceros momentos de otras notas, una distribución especial de los primos de consulta ni una fuente externa adicional. Bastan la cuenta elemental de §1, el resto chino, las identidades de sumas geométricas y de ortogonalidad, Cauchy, Hölder y Jensen. La prueba es escrita. No se ha ejecutado Lean.

Las huellas SHA-256 de la copia revisada son

~~~text
42360a1276941decc8cdf28e3d5bc2e695a412362cfcffb637077b4a313d0e49  research/packets/dos_umbrales/informe.md
94ebd73e09644116017daea9215c8501c690c849ecac5c4c22f6fd1564730d58  research/packets/dos_umbrales/verificar.py
1202e23205975723cc8d352f15451b9a84645704d626605549d970327b8cd1ae  research/reviews/lectura_umbrales/control.py
453e5a101cb342da7fd95bfa810a23629f398c70d76a58f581ad8c5d41f033be  docs/research/priority-state.json
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
da386f25389da7c3f7fc3ddfe90a75771486a1389d9d516f5d667b468f8874af  research/packets/paso_primo/alcance.md
dce6ba3ecfa2053d9bfcb6e5aa5ed108ea55bf3af6211fcf1ba95e1a73b154ef  research/packets/paso_primo/informe.md
ffef3821a9dcc3b87649a2e9f25a7d2f42c0fad588ef736ee465d8ea30b8c117  research/reviews/lectura_paso/informe.md
6a5be6fcaa439cab6d60beafb69125f3cd8126e746e91d9e2b64c62cb523c4f8  research/packets/fases_por_pareja/informe.md
c8715ad9bc84e0d36d9acdab26a1c45351654ecddee5afe92f5172f63292ea1f  research/packets/entropia_p/alcance.md
8a3de62451d732e9f9636c3c28465ca8aada29d8627c0117e0cccfc7a738dd2b  research/packets/operador_filas/alcance.md
9595169ca337487d43da247c0ab060282e09b2737c6d9c58d27e2c6fd95589d4  research/packets/cuatro_colores/alcance.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
70d48b57ba1c40c8ad03b30bd70a93b0de467d7f02507870614f5e47cca81e34  research/packets/paso_primo/verificar.py
6854225806ee3d66e5b5a611016301d6eb229087a2687e18cf1feb2783136269  research/packets/fases_por_pareja/verificar.py
c56bd96953314556d0cefb8b714ebcbb29d8b6f0ab35b14de4ee885c51c621d0  research/packets/entropia_p/verificar.py
1ad56da9018b9b67d90b7c08ca5fd7be23b8a0eb5d75df7720d209396e3bfda1  research/packets/operador_filas/verificar.py
8e1039036c17b46d0304052fca4bcd037f8ecc2ed59913ec2dd6091ddf87b3bc  research/packets/cuatro_colores/verificar.py
aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4  research/packets/copias_filas/verificar.py
e80e8f9a6805536baee43012148c95c07da2cb072ec1cdda5f942bcb557e1fda  research/reviews/lectura_movimiento/informe.md
c1ff5fce3a4d08854eba74c42666b9667ca9e254d4ca2c821df5c4c526d7c162  research/packets/fases_por_pareja/alcance.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
f1154041c9fb0fe99ef83c8008ada28a1f07c9f5c26b39122228544ef7a89121  research/packets/operador_filas/informe.md
0b80f880294edfa271ee4789d2b9e29cf5750a331f916791ea8113363a562cff  research/packets/rango_producto/informe.md
855f21b2781232615d6a487a59d001544d2c34e90e60cc2e75bee1c848fb2061  concentracion/ronda8/cubico.md
~~~

La referencia local `main` en el cotejo de entrega era `3758de8fcd456720ba7557782c04bfcd70347048`, versiones 113/13/232, sin cambios en la ficha, reserva ni relevo de B-302 y con las 23 fuentes y controles cotejados idénticos. Esta lectura y sus pruebas corresponden al encabezado.

**Ejecución.** Python 3.12.14 y biblioteca estándar, con `timeout=8` en `subprocess.run` y `RLIMIT_AS=2000000000` bytes por proceso. Ejecuté las cuatro variantes de abajo para `f=research/reviews/lectura_umbrales/control.py` y para cada una de las siete rutas de `verificar.py` de la lista. Repetí la tanda completa también sin la opción `-B`. Los 32 procesos de cada tanda dieron los códigos esperados, 0 con `CONTROL_OK` y 10 con `VIOLATION:` en la falsación, sin salida de error y con salidas idénticas entre modos. En la primera tanda los tiempos máximos medidos fueron 1,293 segundos para el control propio y 2,083 segundos entre todos, por ejecución. En la segunda fueron 1,229 y 1,958 segundos, respectivamente. El positivo del autor coincide en bytes con la huella de su recibo. La mutación de autor falla en el hiperplano de (19) con $Q=3$.

~~~sh
python3 -B "$f"
python3 -B -O "$f"
python3 -B "$f" --self-test
python3 -B -O "$f" --self-test
python3 tools/verification/packet_gate.py check --packet-dir research/packets/dos_umbrales --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_umbrales/informe.md
git diff --no-index --check /dev/null research/reviews/lectura_umbrales/control.py
~~~

El control del paquete dio `PASS`, cero errores y cero avisos. Revisa el verificador y el recibo, sin prueba de validez matemática ni constantes suministradas. El control público dio `Control local OK`. No se encontraron defectos de espacios en los archivos finales. Las dos comparaciones con `/dev/null` devuelven 1 por contenido diferente. Solo entrego este informe y el [control independiente](control.py). Sus salidas son

~~~text
CONTROL_OK franja (4034, 8104, 4043, 61, 1176, 1175, 594, 208, [(19272, 108, 122), (5140, 30, 32)]) Fourier [-3, 10] criba (1024, 512, Fraction(200444184090709, 150680874516480)) caminos (900, 900) tabla (46875, 30000, 1875, 22500, 2) Gram (729, 59049, 243)
VIOLATION: empate del cuantil 79202053 26357 peso 0 esperado 8
~~~

* En $n=500\,000\,000$ las potencias enteras fijan la banda exacta y $M=19\,272$. Los primos son $1597,1601,1607,1609,1613,1619,1621$, con residuos $435,583,1058,1326,1421,514,1299$. Los 4034 sitios múltiples dan $nZ=8104$, $nw=4043$. Uso $T=1$, $\alpha=1/1000$ para las identidades finitas. Los extremos incompletos cuestan 61 unidades. Las masas con signo positivo y negativo valen 1176 y 1175. Hay 594 ternas marcadas con signo positivo, con las etiquetas ordenadas. Retiré 208 parejas sin ordenar por etiquetas repetidas. En todos los enteros y en la prueba adicional de pasos coprimos con 30 hay 19 272 y 5140 pasos. En el subconjunto de ramas marcadas con el recorte por el cuantil, los numeradores del producto son 108 y 30 y los de la probabilidad posterior de un par son 122 y 32, con denominador común por ley $8104$ veces el número de pasos. Esta prueba con 30 solo ensaya la normalización de un filtro fijo.
* En $x=79\,202\,053$, $r=26\,357$, las dos llegadas de $1597,1601$ tienen $d=2=h_{\mathcal B}=d(x)$ y sus etiquetas son disjuntas. Ambas orientaciones de la **pareja ordenada** dan en total peso 8 con signo positivo. El mutante exige $d(y)<h_{\mathcal B}$ y pierde ambas.
* Para la doble inversión de (6) contrasté dos sumas enteras con signos opuestos del paso, de valores $-3$ y 10, en el ciclo de tamaño primo 23 sin vueltas espurias. La evaluación en las raíces de unidad se hace acumulando coeficientes enteros y usando $1+\zeta+\cdots+\zeta^{22}=0$. Para la criba contrasté los 1024 patrones de divisibilidad de la diferencia con dos bloques de cuatro y seis primos, por conteo de residuos, incluyendo los 512 pares de la minoración adicional de A.2.
* En la prueba auxiliar de A.2, con pasos coprimos con 30, al principio $M=240$ no garantizaba las etapas intermedias prescritas. Con las diez clases del control y desde el índice $3832$ los cuatro pasos admisibles hacia atrás entre 301 y 315 dan peso cero. Con $M=480$ se comprobaron 900 parejas de cada paridad relativa en los bloques inicial y final, con dos o cinco pasos según la paridad. Se cuenta solo el peso de los índices intermedios. Esta prueba usa una fila sintética.
* En la tabla sobre $\mathbb F_5$ se fijan una raíz y tres valores de $b_0$, incluido cero. Recorriendo todos los $v_0,f$ en ellas hay 46 875 consultas, 30 000 con una ganadora y 1875 con cuatro. Las 22 500 parejas ordenadas cuentan antes de exclusiones. En dos de las consultas con cuatro ganadoras se viola alguna prohibición. Para $\mathbb F_3$, una sección con $W_{y,5}=1$ y $V_{y,2:5}=0$ realiza exactamente los 729 pares $(\lambda,b_*)$ de la ecuación de hiperplano, incluso los de normal cero. Las 59 049 entradas del Gram se calculan por intersección de conjuntos de aciertos y solo las 243 diagonales son positivas.

Los controles finitos no demuestran los límites. **Relevo.** Conservar (2) para las dos leyes especificadas, (18) antes de retirar etiquetas y (19) centrada en la media efectiva. Sigue abierto el paso incondicional a probabilidad, incluso escogiendo las dos etiquetas tras la consulta. El primer ensayo del anexo A mide si hay escalas de grado muy separadas en el mismo bloque. En bloques con grados comparables queda pendiente controlar la masa de las consultas que activan demasiadas ramas, como propone el autor en §7. Una fracción fija de las etiquetas iniciales o una mejora de $1/e$ requieren más.

## Anexo A · Una condición sobre los grados para obtener probabilidad

Propuesta del revisor, separada del dictamen de B-302. La hipótesis de este ensayo se mide en bloques de una fila, antes de sortear el paso. No requiere una cota superior para un tercer momento de llegadas. La tabla de (18) falla la hipótesis porque el grado positivo de los cruces es constante. No sé si las clases de enteros en una sucesión con $w\to0$ la satisfarían.

### A.1. Enunciado

Conservo las clases y $\mathcal A$ de §1. Elijo $m_*$ de la criba suficientemente grande también para A.2, por tanto un $\rho>0$ fijo. Escribo $d_i$ para el exceso en el índice $i$ de una fila de $p\in\mathcal A$, cuyos índices empiezan en cero. Dentro de cada fila pongo $m_i=d_i/(sM)$ y a escala global $\kappa=s^2 M/(nZ)$. Parto cada fila en bloques completos $B$ de $\lfloor M/16\rfloor$ índices consecutivos y omito el último segmento incompleto. Defino
$$
 \Phi(b)=\kappa\sum_{p\in\mathcal A}\sum_B
       \sum_{i,j\in B}m_i m_j\,1_{d_i>b d_j}.
 \tag{A1}
$$
La masa de cada bloque es $1/16+o(1)$ por el recuento en progresiones, y $\kappa\sum_{p,i}m_i\le s$. La hipótesis $\Phi(b)\ge\eta>0$ significa que en la misma fila y bloque hay una masa separada de cero de cocientes de grados grandes, midiendo los dos sitios con el peso $d$. Por ejemplo bastan bloques de peso agregado fijo con una fracción fija del peso a cada lado de una separación multiplicativa estrictamente mayor que $b$.

Sea $L\ge2$ entero fijo para la cantidad de etiquetas. En este anexo denoto por $L_{\rm cr}$ el peso inferior de criba. Existe $C$ independiente de $L,\eta,H$ tal que, si $w\to0$ y para ciertos $0<\eta<1$, $H>1$ fijos se cumple eventualmente
$$
 \Phi(H^5)\ge\eta,\qquad H\ge C L/\eta^2,
 \tag{A2}
$$
entonces, para algún $\gamma>0$ fijo y $T=\gamma/w$, hay un solo signo elegido antes del paso con el que **en ambas leyes** hay probabilidad separada de cero de obtener al menos $L$ etiquetas en $\mathcal A\cap S_x$ cuyas parejas cumplen todas las condiciones de (1). En ese mismo signo se obtiene también el producto de (2). Las etiquetas se pueden elegir viendo $x,r$. No se afirma que el signo sea el que maximiza la cuenta de marcas en §4.

### A.2. Pasos cribados entre índices próximos

Uso el operador no negativo sobre cada fila
$$
 K(i,j)=m_j\,1_{M<|i-j|\le2M}\,G(i-j)/\delta .
$$
No está normalizado a probabilidad. Sus sumas de fila son $O(1)$ por (9) con $U$, y $m_i K(i,j)=m_j K(j,i)$. En cualquier intervalo de índices de longitud $\lambda M+O(1)$ dentro de la fila, con $0<\lambda\le2$ fijo, la suma de $m_k G(k-i)/\delta$ es comparable a $\lambda$, uniformemente en el desplazamiento $i$. Es la cuenta de (9) con $U,L_{\rm cr}$, con error $O(PD_0/(M\delta))$ y $s_p/s\to1$.

Para $i,j$ de igual paridad y cualquier intervalo $J$ de longitud $\asymp M$ dentro de la fila,
$$
 \sum_{k\in J}m_k\,G(k-i)G(k-j)/\delta^2\gg1 .
 \tag{A3}
$$
En efecto, abreviando $U_i=U(k-i)$, $L_i=L_{\rm cr}(k-i)$ y $G_i=G(k-i)$, una minorante es
$$
 W=U_iU_j-(U_i-L_i)U_j-U_i(U_j-L_j).
$$
Se deduce de $U_iU_j-G_iG_j=(U_i-G_i)U_j+G_i(U_j-G_j)$. En cada bloque de criba $b$, la media del producto de las dos copias de $G_b$ es $\delta_b^2 S_b(i-j)$ por el producto adicional de $1-1/(l-1)^2$ sobre $l\nmid i-j$. Cuando $i=j$ todos los primos se consideran divisores de cero. Como el 2 divide la diferencia, el producto adicional es al menos $\prod_{k=2}^\infty(1-1/k^2)=1/2$. En particular la media por bloque está separada de cero, y para el conjunto de todos los bloques el producto adicional sigue siendo $\ge1/2$.

Por independencia de los bloques y Cauchy, el cociente
$$
 \frac{\mathbf E_*[(U_i-L_i)U_j]}{\mathbf E_*[U_i U_j]}
 \le \frac2{c_0^2}\sum_b e_b(1+e_b)
$$
se puede hacer $\le1/4$ con $m_*$ fijo grande. Se tiene la misma cota para la otra corrección. Luego $\mathbf E_* W\ge\delta^2/4$. Al desarrollar los productos de dos pesos en $W$ y contar por cada compañero de la fila, la suma de $d_k W$ en $J$ es $|J|s_p\mathbf E_* W+O(PD_0^2)$ por el mismo recuento de compatibilidad que en (12). El error es $o(M\delta^2)$, lo que prueba (A3). Con diferencia impar el producto de las dos indicadoras es cero.

Si $i,j$ tienen la misma paridad y distan $\le3M/4$, y hay sitio en la fila para las dos ventanas en un mismo sentido, éstas se solapan en $\ge M/4$ índices. Por (A3),
$$
 K^2(i,j)\gg m_j .
$$
Esto cubre toda pareja de igual paridad del mismo bloque $B$ de (A1). Si la paridad difiere uso cinco pasos. Oriento los índices hacia el lado con más espacio a partir de $i$, de modo que se pueda avanzar al menos $4M$, pues la fila mide $\ge16M$. En esa orientación tomo
$$
 20M/16<k-i\le21M/16,\qquad
 10M/16<l-i\le11M/16,\qquad l\equiv j\bmod2 .
$$
La suma de $K(i,k)$ en este intervalo está separada de cero y, donde cuenta, $k\equiv j\bmod2$. La suma de $m_l$ con la paridad prescrita también está separada de cero por el resto chino con 2 y los compañeros impares. Las distancias entre $k,l$ y entre $l,j$ son $\le3M/4$ y hay espacio para las dos ventanas hacia delante. Por tanto
$$
 K^5(i,j)\ge\sum_{k,l}K(i,k)K^2(k,l)K^2(l,j)\gg m_j .
$$
Las sumas de la derecha se restringen a esos índices. La posición más alejada hacia delante está como máximo a $(21/16+2)M$ de $i$. Los caminos auxiliares usan varios pasos solo para medir una masa de aristas. El sorteo final usa un único $r$ para todas las ramas.

### A.3. De los caminos a una dirección común

Escribo $K_\sigma$ para la parte de $K$ con $\sigma(j-i)>0$. Sea
$$
 B_{\sigma,c}=\kappa\sum_{p\in\mathcal A}\sum_{i,j}m_i K_\sigma(i,j)1_{d_i>H d_j}.
$$
Escribo $B_{\sigma,e}$ con $G/\delta$ sustituido por uno. Si $d_i>H^5d_j$ y un camino de longitud dos o cinco entre los extremos tiene peso positivo con $m_i>0$, hay un salto dirigido en que el grado disminuye por un factor mayor que $H$. Si las sumas de fila son $\le C_0$, para una arista prescrita prolongar $b$ pasos a la derecha cuesta un factor $\le C_0^b$. Por la izquierda se usa reversibilidad, $\sum_i m_i K^a(i,k)=m_k\sum_i K^a(k,i)\le C_0^a m_k$ para $a$ pasos. Cada par de extremos solo pertenece a un bloque. Sumando sobre las posibles posiciones del salto y usando A.2 se obtiene
$$
 \Phi(H^5)\ll B_{+,c}+B_{-,c}.
 \tag{A4}
$$
Fijo $\sigma$ que maximiza $B_{\sigma,c}$. Para trasladar este signo a los enteros, demuestro
$$
 B_{\sigma,c}\ll\sqrt{B_{\sigma,e}}+o(1).
 \tag{A5}
$$
La mera inclusión de conjuntos de pasos perdería el factor $\delta$.

Fijado un entero $J\ge8$, parto ahora cada fila completa en intervalos de $\asymp M/J$ índices, todos de longitud $\le2M/J$, reuniendo el último fragmento con el anterior. Por (9) en intervalos y la cuenta de progresiones, en cada celda $X$ la masa $m(X)$ es comparable a $1/J$, y para todo $i$ la suma en $j\in X$ de $m_jG(j-i)/\delta$ es $O(1/J)$. Las constantes son independientes de $J$ una vez tomado $n$ suficientemente grande en función de $J$.

Los rectángulos $X\times Y$ cortados por los bordes de la ventana dirigida aportan $O(1/J)$ en total a $B_{\sigma,c}$. En efecto para cada $i$ solo se involucran dos franjas de ancho $O(M/J)$ en torno a las distancias $M,2M$ y $\kappa\sum m_i\le s$. En un rectángulo interior sea $e$ la proporción con $d_i>H d_j$ en la medida producto $m_i m_j$ restringida al rectángulo. Las filas $i$ que admiten más de $\sqrt e\,m(Y)$ destinos en peso tienen masa $\le\sqrt e\,m(X)$. Para las demás filas, todos los conjuntos de destinos están anidados por el umbral de $d_j$, por lo que su unión tiene masa $\le\sqrt e\,m(Y)$. Aplicando la cota $O(1/J)$ en una u otra coordenada, el coste cribado del rectángulo, antes de $\kappa$, es $\ll\sqrt e\,m(X)m(Y)$. La suma de $\kappa m(X)m(Y)$ sobre rectángulos interiores y filas de primos es $O(1)$ por el tamaño de las ventanas. Cauchy da (A5) con $O(1/J)$ adicional. Se puede hacer éste arbitrariamente pequeño tomando primero $J$ y luego $n$.

### A.4. Paso a la probabilidad y límite

En la ley correspondiente a $c$ o $e$, pongo
$$
 F_0(x,r)=\sum_{p\in\mathcal A\cap S_x}
 \frac{d(y_p)}{D(x)}1_{d(x)>H d(y_p)} .
$$
Su media bajo $\mu,r$ es $B_{\sigma,e}$ en los enteros y $B_{\sigma,c}M\delta/|\mathcal R_\rho|$ en la otra ley, por la elección de $\kappa$. Por (A2), (A4) y (A5), ambas medias son $\gg\eta^2$ en el mismo signo. Al imponer $d(x)\le n^{0{,}11}$ se pierde $o(1)$ por §4 y (9) con $U$. Al exigir $d(y_p)\ge\gamma/w$, invierto la arista como en (3). La suma media de $d$ en los orígenes de una llegada dada es $O(1)$ por (9). Por ello el coste es $\ll(nZ)^{-1}\sum_{d<\gamma/w}Dd=O(\gamma)$ por (14). Para $\gamma>0$ suficientemente pequeño queda una suma $F$ con $\mathbf E F\ge\lambda=c_1\eta^2$.

Cada sumando $f_p$ de $F$ es $\le1/H$. La diagonal de $\mathbf E F^2$ cuesta a lo sumo $(\mathbf E F)/H=O(1)$ por (9). Para $p\ne q$ se usa $\mu/D^2\le1/(nZ)$ y la superior de (10), que tras sumar cuesta $O(1)$. Así
$$
 \Pr(F\ge\lambda/2)\ge \lambda^2/(4\mathbf E F^2)\gg\eta^4 .
$$
Tomando $C$ en (A2) de modo que $H\ge4L/\lambda$, en ese suceso hay al menos $L$ etiquetas distintas. Quitando probabilidad $o(1)$ se conservan todas las prohibiciones por la unión de §4. Además el producto normalizado de las parejas admisibles es al menos $F^2-\sum_p f_p^2\ge F^2-F/H\ge\lambda^2/8$. Esto demuestra lo anunciado en A.1.

Para la sola ley entera se puede usar directamente $G=\delta=1$. Dos saltos bastan sin distinción de paridad, se escoge el signo por el primer momento entero y no se necesita (A5). En (A2) bastan entonces $\Phi(H^2)\ge\eta$ y $H\ge C L/\eta$.

**Ensayo siguiente.** Para la ley entera, si a lo largo de una sucesión la mejor probabilidad para dos etiquetas tendiese a cero para todo $\gamma>0$ fijo, se necesitaría $\limsup_n\Phi(b)\ll b^{-1/2}$ para todo $b>1$ fijo. De lo contrario se aplicaría la última variante en una subsucesión con $H=\sqrt b$. Esto permite buscar primero una violación en los grados de una sola fila por vez, agregando con los pesos de (A1). Si los grados son comparables dentro de cada bloque, el ensayo puede no dar nada. Aun de tener éxito, la conclusión permitiría decidir las etiquetas después de conocer el paso. La estimación de (3) seguiría requiriendo otro argumento.

## Anexo B · Las mismas ternas para las dos leyes

Segunda observación del revisor, separada del dictamen. Para cualquier $0<\epsilon<1$ fijo se pueden tomar las constantes y las marcas de §4 de forma que, salvo a lo sumo una fracción $\epsilon$ de las ternas **marcadas**, cada una satisfaga a la vez
$$
 \min\{\mathbf E_{\mathcal R} V_{pq},\ \mathbf E_{\mathcal R_\rho}V_{pq}\}
 \ \ge\ s^2/4 .
$$
La proporción de las marcadas entre todas las ternas de cruce está separada de cero, con posible dependencia de $\epsilon$ y $a$.

En efecto, para cada ley el coste de sustituir en las ternas marcadas el producto inicial por $V_{pq}$, dividido por $nZ$, es
$$
 \le 2Cs^2\sqrt\alpha\,m^{15/16}+o(1)
 \ll_a s^2m\alpha^{3/8}+o(1)
$$
por (13), (15) y la retirada de etiquetas compartidas. Dado $\epsilon$, elijo primero $\alpha$ para que la parte principal cueste $\le\epsilon s^2m/16$ y después $\gamma$ como en §4. Para una de las leyes, restrinjo (10) a las ternas marcadas cuya esperanza final es menor que $s^2/4$. La selección depende del promedio y está fija al sumar sobre los pasos. Si son $bnZ$ ternas, el producto inicial aporta al menos $s^2 b/2-o(1)$ al normalizar, frente a una contribución final $\le s^2 b/4$. Por tanto $b\le\epsilon m/4+o(1)$. Uniendo las dos excepciones queda el resultado, pues $m\gg_{a,\epsilon}1$. Se comparan esperanzas sobre dos sorteos distintos. Sigue faltando controlar cuánto pesan las consultas de multiplicidad grande dentro de cada esperanza.
