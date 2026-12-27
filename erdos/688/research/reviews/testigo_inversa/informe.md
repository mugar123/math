# B-174 · El testigo uniforme en la transferencia inversa

Revisión matemática independiente por Codex, `lectura_testigo`, 26 de diciembre de 2026. La propuesta examinada es el [§7 de B-168](../inversa/informe.md) de `dictamen_inversa`. Modifica dos cotas de [B-166](../../packets/poisson_minimo/informe.md) de `poisson_minimo`.

**Dictamen favorable.** El coeficiente $\alpha^2/(1+\alpha)$ vale en (3) y en la cota inferior de (17) de B-166, con los cuantificadores de esas fórmulas. Hay que volver a elegir las palabras con la media exacta de las consultas. Para el redondeo se sortea una copia de la celda por primo y se mantiene su clase en todo el intervalo. El §6 de este informe contiene una **propuesta distinta, pendiente de revisión**, que no interviene en el dictamen.

**Ensayo y falsación.** Busqué un fallo en el coste de las etiquetas comunes cuando los dos perfiles tienen masas diferentes. Contrasté el cociente de esperanzas con el peso de cada testigo, las omisiones completas del primo consultado y la diferencia entre una permutación por copia y un nuevo sorteo de clases en cada posición. El criterio de parada era reconstruir el paso de las consultas al mínimo libre con errores uniformes o identificar una primera desigualdad falsa y su alcance.

## 1. Qué se afirma

Fijados $1/e<u<v<1/2$ y $0<\alpha<1$, sea $P$ el conjunto de primos de $(n^u,n^v]$, $I=[1,n]\cap\mathbb Z$, $s_J=\sum_{p\in J}1/p$, $s_n=s_P$, $s=\log(v/u)$ y $N=|P|$. Escribo $E$ para la media en $I$. En un perfil de $J\subseteq P$ hay una clase por primo de $J$. Sean $I_p$ su indicador, cero si está ausente, $D=\sum_p I_p$, $g=(D-1)_+$, $w_D=Eg$, $w_*(J)$ el mínimo libre de esa pérdida y $w_*=w_*(P)$. La pérdida en incidencias es $nw_D$. Todos los cocientes con numerador y denominador nulos valen cero.

Póngase $m_p=\lfloor\alpha p\rfloor$, $\lambda_p=m_p/p$. Si $T$ tiene ley producto de inclusiones con probabilidades $\lambda_p$, entonces

$$
 w_*(T)\ \ge\ c\,w_*-o_{\mathbb P}(1),\qquad
 c=\frac{\alpha^2}{1+\alpha}. \tag{1}
$$

Para (1) se pueden elegir libremente las clases después de conocer $T$. En el segundo experimento se sortean independientemente menús uniformes $M_p$ de $m_p$ residuos distintos, no vacíos eventualmente. Después de verlos todos, con monedas auxiliares si se desea, se marca $T$ y se elige una clase ofrecida por cada primo marcado. Se exige la ley indicada de $T$ **sin condicionar**. En cada primo restante se toma una clase uniforme de su menú con monedas nuevas, independientes entre sí y de todo lo anterior. Para el mínimo esperado $B_n(\alpha)$ entre estas reglas, poniendo $q=1-\alpha$ y $L=s-1+(1-\alpha s)e^{-qs}$, se tiene

$$
 B_n(\alpha)\ge L+e^{-qs}c\,w_*-o(1). \tag{2}
$$

La misma cota, con $o_{\mathbb P}(1)$, vale para la pérdida realizada por cada sucesión de reglas. El modelo admite marcar cuando se ofrece una clase prefijada. Las distribuciones de las decisiones dadas las ofertas forman un producto finito de símplices con restricción cerrada de ley, luego se alcanza el mínimo.

## 2. Reconstrucción de la consulta reforzada

La cuenta elemental de [B-162, §1](../ley_grado/informe.md) da $s_n=s+O(1/\log n)$. En efecto, cada potencia prima en $(k,2k]$ aporta su $\log p$ a $\log\binom{2k}k\le2k\log 2$. Sumando para $k$ diádicos se obtiene $\sum_{p^j\le y}\log p=O(y)$. La factorización de $\lfloor y\rfloor!$ y la comparación integral dan $\sum_{p^j\le y}(\log p)/p^j=\log y+O(1)$ porque los suelos cuestan $O(y)$ antes de dividir. Los $j\ge2$ cuestan $O(1)$ por la serie $\sum_{k\ge2}(\log k)/(k(k-1))$. Sumación parcial contra $1/\log y$ da la masa indicada.

Para dos perfiles $D,D'$ de masas $t=s_J,t'=s_{J'}$, sea $C=\sum_p I_p I'_p$. Cada par de clases de primos distintos tiene un único residuo módulo su producto. De ahí que

$$
 |ED-t|\le N/n,\qquad
 \left|E(DD'-C)-tt'+\sum_{p\in J\cap J'}p^{-2}\right|
 \le (|J||J'|-|J\cap J'|)/n . \tag{3}
$$

La suma correctora incluye los primos comunes de residuos distintos. En $C$ solo contribuyen los de igual residuo, en sus aciertos. El error de $E(DD'-C)$ respecto de $tt'$ es $O(R)$ para $R=N^2/n+\sum p^{-2}=O(n^{2v-1}+n^{-u})$.

Para un perfil con $t\ge t_0=\alpha s/2$, sigo el muestreo de B-166 §5.2, procedente de [B-102 §2](../../packets/distancia/informe.md). Escribo $B=n^{3v-1}$, $l=\lceil10\log(2n)\rceil$, $m=\lceil\sqrt B\,l^3\rceil$, $\delta=1/l$. Una palabra registra dos listas independientes de $m$ extracciones independientes de pares (primo, clase verdadera), con probabilidad $1/(tp)$ por primo presente. Se cuentan todas las ocurrencias. Para cada pareja $p,r$ entre listas con $p\ne r$ se suma $pr I_pI_r/m^2$ en $F$. Para $F^{(-j)}$ se omiten las parejas que usan $j$, con idéntico divisor.

Sea $X=1_{x\equiv z\bmod j}$. La entrada de la matriz para la consulta $(j,z)$ es $H(p,r)=prj E(I_p I_r X/D)$ si las tres etiquetas son distintas, cero en otro caso. Sean $\mu$ su media bajo dos extracciones y $\widehat\mu=j E(XF^{(-j)}/D)$ su media en la palabra. Al cancelar los pesos queda exactamente

$$
 t^2\mu=j E\left[X\frac{(D-I_j)(D-I_j-1)}D\right]
       =j E\left[Xg(1-2I_j/D)\right]. \tag{4}
$$

En grado cero todos los indicadores elegidos son cero. En grado uno no hay parejas. Para $D\ge2$, si $I_j=1$ se pierden $2(D-1)$ parejas ordenadas. Si falta $j$ o su clase no acierta, no se pierde ninguna. Esto sirve para **cada** residuo consultado.

### Existencia uniforme de la palabra

La media de $F$ en el muestreo es $D(D-1)/t^2$. Por (3) con $D'=D$, las medias de $EF$ y $t^2 E(F/D)$ son $1+O(R/t_0^2)$ y $w_D$. Cada entrada de los promedios en $I$ antes del factor $t^2$ vale a lo sumo $1+n^{2v-1}\le2$. Dos entradas con índices de extracción disjuntos son independientes, aunque puedan resultar etiquetas iguales. A lo sumo $2m^3$ parejas de entradas comparten índice. La varianza es $O(1/m)$ y el fallo a escala $\delta$ es $O(1/(m\delta^2))=o(1)$.

Por $3u>1$ las tres clases de módulos distintos de $H$ se encuentran a lo sumo una vez, luego $0\le H\le B$. Para $p\ne j$ su media por fila es a lo sumo $pj E(I_p X)/t\le 2/t_0=:K$, pues la suma de indicadores permitidos de la segunda lista antes del muestreo es $\le D$. La fila $p=j$ es nula. Vale lo mismo por columnas.

Para $0\le Z\le A$ de media $b$, la cota de la exponencial por su cuerda da $\mathbb E e^{y(Z-b)/A}\le e^{by^2/A}$ si $0\le y\le1/2$, usando $e^y-1-y\le y^2$. Markov con $y=h/(2(b+h))$ en $m$ copias independientes da probabilidad $\le\exp(-mh^2/[4A(b+h)])$ de superar $b+h$ en promedio. En la primera lista se aplica a las medias por fila con $A=K,h=\delta$ y a cada columna individual con $A=B,h=K+8Bl/m$. Cada fallo cuesta $\le e^{-l}$ eventualmente. Para la columna se usa $h\ge b$ y $mh/(8B)\ge l$. Condicionada en esos éxitos, la segunda lista tiene columnas de tope $2K+8Bl/m$ y media $\le\mu+\delta$. Con $h=\delta$ el exponente en módulo es $\gg_{t_0} l^3$. Hay $O(n^3)$ pruebas en total por perfil y $n^3e^{-l}=o(1)$.

Así, para cada perfil existe una palabra con error común $\epsilon=O_{t_0}(\delta+R)$ tal que

$$
 |EF-1|\le\epsilon,\quad |t^2 E(F/D)-w_D|\le\epsilon,\quad
 t^2\widehat\mu\le t^2\mu+\epsilon\quad\text{para todo }j,z. \tag{5}
$$

La existencia se prueba perfil por perfil. La última cota conserva (4). Si se retuviera solo el lado derecho sin la resta de (4), como en (19) de B-166, no se podría deducir esta precisión.

## 3. Dos perfiles de una celda

Para dos perfiles con la misma palabra, toda pareja activa de $F$ usa dos primos que también aciertan en $D'$. De ahí que $\sum_{j\in J'} I'_j F^{(-j)}=F(D'-2)$. Es una identidad por ocurrencia, incluso cuando la palabra repite muchas veces el mismo primo y su clase. Al sumar (5) para las clases de $D'$ con peso $1/j$ se obtiene

$$
 E\big[gD'-2Cg/D\big]\ge t^2 E\big[F(D'-2)/D\big]-t'\epsilon. \tag{6}
$$

Si la clase consultada de $j$ difiere de la elegida en $D$, el producto $I'_j I_j$ es cero. Este es el origen de la corrección por $C$.

Escribo $V_D=t^2 E(F/D)$. Sumo las dos orientaciones de (6). Sobre $F>0$ ambos grados son $\ge2$ y

$$
 t^2 D'/D+(t')^2 D/D'=2tt'+(tD'-t'D)^2/(DD').
$$

Conservando $2tt'$, el lado derecho de la suma queda acotado inferiormente por $2tt'EF-2V_D-2V_{D'}-(t+t')\epsilon$. En particular las masas de los perfiles pueden ser distintas.

Sea $\mathcal C$ una celda que solo contiene perfiles con esa palabra. Denoto la esperanza en ella por $\langle\cdot\rangle$ y tomo dos copias independientes. En cada posición defino

$$
 m_p(x)=\langle I_p\rangle,\quad r_p=\langle I_p/D\rangle,\quad
 h_p=m_p(x)-r_p=\langle I_p g/D\rangle,\quad
 a=\sum r_p,\quad b=\sum m_p(x),\quad w=b-a.
$$

Aquí $m_p(x)$ se distingue del tamaño $m_p$ del menú. Así $a=\langle1_{D>0}\rangle$, $b=\langle D\rangle$, $w=\langle g\rangle$, $W=Ew$ y $\bar t=\langle t\rangle$. Las copias independientes dan $\langle Cg/D\rangle=\sum m_p(x)h_p$ y $\langle gD'\rangle=wb$. Promediando la suma anterior y dividiendo por dos,

$$
 E\left(wb-2\sum m_p(x)h_p\right)\ge \bar t^2-2W-O(\epsilon).
$$

En (3) la esperanza de $C$ es $\sum m_p(x)^2$, de donde $E(b^2-\sum m_p(x)^2)=\bar t^2+O(R)$. Restando se recupera (G) de B-168 con su signo y sus constantes,

$$
 \chi=ab-\sum m_p(x)^2+2\sum m_p(x)h_p
     =\underbrace{a^2-\sum r_p^2}_{A}+aw+\sum h_p^2,\qquad
 E\chi\le 2W+O(\epsilon+R). \tag{7}
$$

Cada término de la última descomposición es no negativo. El cociente se toma dentro de la esperanza. En general $r_p\ne m_p(x)/b$.

## 4. Condicionamiento y redondeo

Se tiene $\mathbb E s_T=\alpha s_n+O(\sum p^{-2})$ y $\operatorname{Var}s_T\le\sum p^{-2}$. Se descartan los $T$ con $s_T<t_0$ a coste probabilístico $o(1)$. Para cada $T$ restante fijo determinísticamente un perfil minimizante y una palabra con (5). Agrupo por palabra y por intervalo semiabierto de longitud $\delta$ de $w_*(T)$, empezando en cero. Como $w_D\le s_n+N/n=O(1)$ y se eligen $2m$ símbolos de entre $\sum_{p\in P}p$ opciones, el logaritmo del número de celdas es $O(m\log n+\log l)=o(n^\xi)$ para $(3v-1)/2<\xi<u$. Las celdas de probabilidad menor que $e^{-n^\xi}$ cuestan juntas $o(1)$.

Para una celda restante pongo $\rho_p=\mathbb P(p\in T\mid\mathcal C)$, $\eta=n^{-(u-\xi)/4}$ y $\beta=\alpha-\eta>0$ eventualmente. Para $Y_p=1_{p\in T}$, la segunda derivada del logaritmo del momento exponencial es la varianza bajo la medida inclinada, a lo sumo $1/4$. Integrando dos veces y usando la independencia **antes** de condicionar,

$$
 \mathbb E e^{\sum c_p(Y_p-\lambda_p)}\le e^{\sum c_p^2/8}.
$$

Restringir a $\mathcal C$ y usar Jensen da una cota inferior $\mathbb P(\mathcal C)e^{\sum c_p(\rho_p-\lambda_p)}$. Tomando $c_p=4(\rho_p-\lambda_p)$, queda $2\sum(\rho_p-\lambda_p)^2\le n^\xi$. Si $\rho_p<\beta$, entonces $\lambda_p-\rho_p\ge\eta-n^{-u}\ge\eta/2$ para $n$ grande, incluido el redondeo del menú. Por ello el conjunto excepcional $J_0$ satisface

$$
 s_{J_0}\le 2n^{\xi-u}/\eta^2=2\eta^2 .
$$

Esto admite $\rho_p=0$. El caso de igualdad $\rho_p=\beta$ puede conservarse. La ley de la celda puede tener dependencias arbitrarias. Con simples marginales originales el argumento fallaría, pues marcar con un mismo uniforme $V$ cuando $V\le\lambda_p$ deja vacío $T$ con probabilidad $\ge1-\alpha$.

Para cada $p\notin J_0$ sorteo independientemente un perfil de la celda condicionado a contener $p$ y una permutación uniforme de los **primos presentes en esa copia**. Copio la clase de $p$ para todo $I$. Solo para estimar la pérdida en $x$, llamo primero al acierto de $p$ si es el primero entre los aciertos de su copia en ese orden. Su probabilidad condicional en el perfil es $I_p/D$. Por tanto la probabilidad de ser primero es $r_p/\rho_p$ y la de acertar sin ser primero es $h_p/\rho_p$. En cada $x$ hay independencia entre copias de primos diferentes. Entre posiciones esa independencia no es necesaria ni en general válida.

El exceso entre primeros es a lo sumo el número de parejas no ordenadas. Reponer los restantes aciertos añade como máximo su número. Para la pérdida esperada $\mathcal L(x)$ de los primos buenos,

$$
 2\beta^2\mathcal L(x)\le A+2\beta w. \tag{8}
$$

Cada primo excepcional recibe una clase arbitraria y aporta a lo sumo $1/p+1/n$. Comparar el mínimo libre con la esperanza de esta asignación completa, usando (7) y (8), da

$$
 w_*\le (1/\beta^2+1/\beta)W
            + O((\epsilon+R)/\beta^2)+2\eta^2+N/n.
$$

En cada celda conservada $|w_*(T)-W|\le\delta$. Todos los errores son uniformes, $\beta\to\alpha>0$ y el conjunto descartado tiene probabilidad $o(1)$. Esto prueba (1).

**Falsación del cobro puntual más fuerte.** En el ejemplo de B-168 hay tres inclusiones independientes con probabilidad $1/2$. En la posición de prueba solo hay aciertos si aparecen las tres y entonces aciertan todas. Dan $a=1/8$, $b=3/8$, $m_p(x)=1/8$, $r_p=1/24$, $h_p=1/12$ y $\chi=1/16$. Al redondear cada primo acierta con probabilidad $1/4$ de forma independiente. La pérdida media es $3/4-1+(3/4)^3=11/64>\chi/(2\beta^2)=1/8$. El ejemplo refuta esa desigualdad puntual. No asegura la existencia de una celda aritmética de óptimos con esa ley.

## 5. Relleno y alcance para el #688

Fijados los menús, las marcas y sus clases, sean $S=P\setminus T$, $k=|S|$, $V_p(x)=1_{x\bmod p\in M_p}/m_p$ en $S$ y $V=\sum_{p\in S} V_p$. Por promedio de clases o parejas en (3), cada redondeo cuesta a lo sumo $1/n$. Como $V_p^2=V_p/m_p$,

$$
 E[(V-s_S)^2]\le\sum_{p\in S}\frac{1/p+1/n}{m_p}
                    +\frac{k(k-1)+2ks_S}{n}=o(1).
$$

Por las monedas nuevas la probabilidad condicional de no añadir aciertos es $\prod_{p\in S}(1-V_p)$. Su distancia media a $e^{-s_S}$ es a lo sumo $\frac12\sum m_p^{-2}+\sqrt{E[(V-s_S)^2]}=o(1)$, por telescopado y $0\le e^{-z}-(1-z)\le z^2/2$ para $z\in[0,1]$. Se puede multiplicar esta diferencia por la indicadora de cualquier conjunto de huecos de las marcas, aunque dependa de todos los menús. Al revelar las monedas, los incrementos de la esperanza condicional de la pérdida son ortogonales y de módulo $\le2(1/p+1/n)$. Su varianza total es $o(1)$.

Así, por $s_T=\alpha s+o_{\mathbb P}(1)$ y la identidad entre pérdida, primer momento y huecos,

$$
 w_{\rm final}=s_n-1+e^{-s_S}(1-s_T+w_T)+o_{\mathbb P}(1)
              =L+e^{-qs}w_T+o_{\mathbb P}(1).
$$

La pérdida marcada satisface $w_T\ge w_*(T)$. Aplicar (1) y pasar a esperanzas por acotación uniforme prueba (2), también para una regla minimizante por tamaño. La cota superior previa de (17) se mantiene. Con un óptimo libre prefijado, al marcar sus apariciones en los menús el exceso retenido en cada posición es a lo sumo el número retenido entre los últimos $(D-1)_+$ aciertos en un orden fijo. Su media es $\le\alpha g$.

La mejora cambia un factor cuantitativo de la equivalencia de B-166. En cualquier sucesión de tamaños, si $w_*(T)$ queda bajo un umbral que tiende a cero con probabilidad de límite inferior positivo, entonces $w_*\to0$. El recíproco vale por restricción a todo $T$. La cota inferior de $B_n(\alpha)$ no pasa al mínimo tras ver los menús sin marcas y sin relleno obligatorio, cuya esperanza es $\le B_n(\alpha)$. Para mejorar $1/e$ bastaría probar $\liminf_n w_*>0$ en una banda fija, por la capacidad $(-\log c+o(1))n$ para cada corte fijo $0<c<u$ y la monotonía de la pérdida al añadir filas. Esa positividad y las dos preguntas del #688 siguen abiertas.

## 6. Propuesta de `lectura_testigo` pendiente de revisión independiente

**Fuera del dictamen de B-174.** Propongo reforzar el coeficiente de (1) y (2) a

$$
 c'=\frac{\alpha^2}{1+\alpha-\min(\alpha/3,1/6)}. \tag{9}
$$

Para $\alpha\le1/2$ el denominador es $1+2\alpha/3$. Para $\alpha\ge1/2$ es $5/6+\alpha$. La idea es aprovechar una segunda comparación de los mismos perfiles. Permite redistribuir el coste entre posiciones.

### Otra consulta en la misma palabra

Descarto además los $T$ con $|s_T-\tau|>\nu_n$, donde $\tau=\alpha s>0$ y $\nu_n=(\log n)^{-1/2}$. La cuenta de la media y la varianza del §4 da coste probabilístico $o(1)$. Esta restricción se impone **antes** de crear las celdas. Defino

$$
 \psi(0)=0,\quad\psi(1)=1,\quad\psi(2)=1/2,\quad
 \psi(d)=\frac1d+\frac1{3d(d-2)}\quad(d\ge3),
 \qquad Y(d)=d(d-1)\psi(d).
$$

En $d\ge2$ la función $\psi$ es decreciente, incluida $\psi(3)=4/9$, y $Y(d)\le d$. Se tiene $Y(D)=g+M(D)$ con $M(d)=0$ para $d\le2$ y $M(d)=(d-1)/(3(d-2))$ para $d\ge3$.

Sustituyo $1/D$ por $\psi(D)$ en $H$ y exijo en la misma palabra la cota superior por su nueva media y

$$
 t^2 E[F\psi(D)(D-2)]=E[Y(D)(D-2)]+O(\epsilon).
 \tag{10}
$$

En la matriz los topes de entradas y medias de filas y columnas se pueden multiplicar por $4/3$, ya que $\psi(d)\le4/(3d)$ para $d\ge1$. Para (10), sobre las parejas activas $0\le\psi(D)(D-2)\le1$. La esperanza es la indicada y la varianza es $O(1/m)$ por el recuento de índices de §2. Se satisfacen a la vez estas exigencias y (5) aumentando el error por una constante. En la prueba de colas se usan los topes aumentados en las tres aplicaciones. El tamaño de la palabra no cambia.

Para dos perfiles de la misma palabra pongo $Z_{12}=D'-2C/D$. El recuento de parejas de (4) con el nuevo peso da $Y(D)(1-2I_j/D)$. Sumo las consultas en las clases de $D'$ y resto (10). Resulta

$$
 T_{12}:=E[Y(D)(Z_{12}-D+2)]\ge
 t^2 E[F\psi(D)(D'-D)]-O(\epsilon).
$$

Divido por $t^2$ **antes** de intercambiar los perfiles. En la suma de las dos orientaciones aparece
$F(\psi(D)-\psi(D'))(D'-D)\ge0$ porque $F>0$ implica $D,D'\ge2$. Por tanto $T_{12}/t^2+T_{21}/(t')^2\ge-O(\epsilon)$. Además $T_{12}=O(1)$ uniformemente, pues $0\le Z_{12}\le D'$ sobre $D\ge2$, $Y(D)\le D$, y $E(DD'+D^2)=O(1)$ por (3) y $EC\le ED$. Así se pueden sustituir los dos divisores por $\tau^2$ a coste $O_\tau(\nu_n)$. Sobre dos copias independientes de la celda se obtiene $\langle T_{12}\rangle\ge-o(1)$.

En una posición defino $Z=b-(2/D)\sum_p I_p m_p(x)$ para $D\ge2$ y $Z=0$ en otro caso. Es la media de $Z_{12}$ en la segunda copia donde la primera tiene $Y(D)>0$. En particular $0\le Z\le b$. Pongo

$$
 R_x=\langle M(D)(D-2-Z)\rangle.
$$

La relación $\langle gZ\rangle=wb-2\sum m_p(x)h_p$ da $\chi=b^2-\sum m_p(x)^2-\langle gZ\rangle$. De aquí se deduce la identidad

$$
 E(\chi+R_x)-2W=
 \left\langle E(DD'-C)-E[D(D-1)]\right\rangle-\langle T_{12}\rangle.
$$

En efecto $D(D-1)-g(D-2)=2g$ incluso en grado cero. Por (3) y las masas a distancia $\le\nu_n$ de $\tau$, la diferencia de los momentos es $o(1)$. Concluyo

$$
 E(\chi+R_x)\le 2W+o(1). \tag{11}
$$

### Ganancia después del redondeo

Afirmo que, en cada posición,

$$
 3R_x\ge \min(1-3a,b-2a)\,w. \tag{12}
$$

Doy los casos porque $R_x$ puede ser negativo. Sean $z=\mathbb P_{\mathcal C}(D=2)$ y $y=\mathbb P_{\mathcal C}(D\ge3)$. En la expresión
$3R_x=\langle(D-1)(1-Z/(D-2))\rangle_{D\ge3}$
se suma solo sobre perfiles de grado al menos tres, con sus probabilidades originales. Uso $Z\le b$.

* Si $b\le1/2$ el integrando en $D\ge3$ es al menos $D-2$, ya que $(D-1)/(D-2)\le2$. Así $3R_x\ge\max(0,w-a)$, suficiente por $b-2a=w-a$ y $w\le1$.
* Para $b\ge1/2$ se tiene $3R_x\ge w-z-2by\ge w-2ab$, pues $z+y\le a$. Si $b\ge3a$ esto es $\ge(1-3a)w$ porque $2b\le3w$.
* Queda $b\ge1/2$, $b<3a$. Si $b\ge1$, el factor $1-Z/(D-2)$ es $\ge1-b$ y $w-z\le w$. Así $3R_x\ge(1-b)w\ge(1-3a)w$.
* Para $1/2\le b<1$, $b<3a$, se tiene $3R_x\ge0$. En grado $d\ge3$, al restar $2(1-b)(d-2)$ de $(d-1)(1-b/(d-2))$ queda $(d-3)(2b-1+b/(d-2))\ge0$. Luego $3R_x\ge2(1-b)(w-a)$. Si $2b-a\le1$, entonces $w\le1-b$ y se cubre $(b-2a)w$, usando la no negatividad si $w-a<0$. En el caso opuesto,
$$
 2(1-b)(w-a)-(1-3a)w=(b-3a)(1-2b+a)\ge0.
$$

Por (8), $2\beta^2\mathcal L\le\chi+(2\beta-a)w$. Contar todas las parejas de aciertos buenos antes de distinguir testigos da también
$2\beta^2\mathcal L\le b^2-\sum m_p(x)^2\le\chi+bw$.
Pongo $U=\max(a,2\beta-b)$. Por (12) y $U\ge a$, $U+b\ge 2\beta$,

$$
 Uw+R_x\ge\min(1/3,2\beta/3)w .
$$

Tomando el menor presupuesto resulta
$2\beta^2\mathcal L\le\chi+R_x+(2\beta-\min(1/3,2\beta/3))w$.
Aplicar (11), añadir los excepcionales y usar el mismo paso de $W$ a $w_*(T)$ da (9). El cambio respeta la selección por primo y utiliza una comparación integrada adicional. Queda por revisar la prueba, en especial (10)–(12), antes de admitir esta propuesta.

## 7. Procedencia, controles y relevo

Encargo B-174 como revisor, clave `7a9327c77e8c0a3bbcbbee271fc759d98c5773b660ad94cff1aeee1dcd3e934e`. Reserva `aa7bf58bfe6651416b879e88783548ffefec3a15`. Rama `r20/lectura_testigo` en `b477451e1971f17a336b975429f2fd19ba428a80`, estado 19, prioridad 5, catálogo 30. Al inicio `main` coincidía con la copia y desde la reserva solo había cambiado el catálogo. Sin remoto. Al cotejar `main` en `254a132fd9cde7d4537c309f62f43f650c7ea2f0`, versiones 20/5/32, la reserva, las tres entradas de B-174 y todos los antecedentes de la tabla seguían sin cambios. Leí también el nuevo alcance de B-166 en esa rama, que deja el coeficiente pendiente.

| Fuente | SHA-256 |
|---|---|
| [B-168, informe](../inversa/informe.md) | `13a643edb4e878f7f7bdeca87be660884ea7627bc69726cc9d4ea048fe5218b4` |
| [B-168, control](../inversa/control.py) | `d0dd7cb573652690c383020846205134c4673e0d3f4e409cc19d9f54484fe3c4` |
| [B-166, informe](../../packets/poisson_minimo/informe.md) | `9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c` |
| [B-166, verificador](../../packets/poisson_minimo/verificar.py) | `07a4dd814cc9152aae02a7637a0ccf583e78b3cb8facdee4f63f70fc4e17112b` |
| [B-166, recibo](../../packets/poisson_minimo/gate0_receipt.json) | `105a862be29f04a9548e138d3baca125a56581e58dc6b01ad00024d9c18686c6` |
| [B-102, muestreo](../../packets/distancia/informe.md) | `b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9` |
| [B-162, recuentos del §1](../ley_grado/informe.md) | `d0dcbe32decdc536386834a63f7f60c7b88d40d74b1175cdb192f12181aec2a1` |
| [B-52, §1](../../packets/global/logaritmica.md) | `dcc2d0fd2c3e2e9dd4901bc8152748d430cc1f2f79c3384c014b0062302e7390` |
| [B-72, §1](../../packets/adversaria/informe.md) | `ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1` |

Leí completos B-168, B-166 con su evidencia y B-102. En los tres últimos antecedentes la lectura se limitó a los recuentos o al muestreo y las secciones contiguas. Lectura selectiva de catálogo, diario e intentos. El dictamen se circunscribe al §7 de B-168 y su aplicación a las dos cotas. Las premisas se reconstruyen en §§1–5.

Desde la raíz de la copia en Python 3.12.14 ejecuté cada línea y la repetí con `-O` después de `-B`.

~~~sh
python3 -B research/packets/poisson_minimo/verificar.py
python3 -B research/packets/poisson_minimo/verificar.py --self-test
python3 -B research/reviews/inversa/control.py
python3 -B research/reviews/inversa/control.py --self-test
python3 -B research/reviews/testigo_inversa/control.py
python3 -B research/reviews/testigo_inversa/control.py --self-test
~~~

En ambos modos los códigos fueron 0, 10, 0, 10, 0 y 10, con todos los diagnósticos por salida estándar y el canal de errores vacío. Los SHA-256 de las salidas positivas de B-166 y B-168 coincidieron con los publicados, `7fdbf6f0e478f83b0ba02d538ab501bc0c2f40f2e2128de91e385ab18a7d01c6` y `9a426e3582a836ec8ba9870e253f2bc021d3e1ce3060fb6081d4bcda9f301fd1`. Sus fallos intencionados detectaron la igualdad cúbica en grado cuatro y la comparación errónea de masas, respectivamente.

El [programa independiente](control.py), SHA-256 `df6e457538476a9a33548c5006e11f9e4faf9fc96985b6dfee2320b816025a64`, solo usa la biblioteca estándar y aritmética exacta. La huella de su salida positiva fue `20b986336822086e26fbc5388f48d9b9cd31bb1f8f0f42fb6b2a8027e98f22eb`.

~~~text
CONTROL_OK leyes=15504 fallos_puntuales=3585 celdas=9 permutaciones=798 asignaciones=156 pares=246 rellenos=506 picos=3185
VIOLATION: cobro puntual sin reposición 11/64 1/8
~~~

* Las 3876 leyes de cuatro átomos equiprobables sobre conjuntos de aciertos de cuatro etiquetas, con repeticiones, se ensayan a cuatro umbrales de inclusión. En 3585 de las 15504 combinaciones falla el cobro puntual $\chi/(2\beta^2)$. El fallo deliberado usa el ejemplo de tres etiquetas del §4. Se comprueba aparte (12) con $Z$ sustituido por su peor cota $b$ en 3185 leyes de grados con picos hasta 100.
* Para $n=933$, $u=37/100$, $v=99/200$ la banda exacta es $13,17,19,23,29$. Con $\alpha=2/3$ se condiciona en la presencia de $13,17$ y se varían las restricciones en los tres restantes. Se usan centros $1,n,0$ y listas $(13,17,13)$, $(17,13,17)$ con cinco parejas válidas de nueve. En nueve celdas de prueba se reconstruyen las dos matrices y sus medias mediante parejas ordenadas en cada residuo. Se cotejan (6), el cuadrado de masas y el balance de (11) con los errores medidos, incluidos los redondeos y los perfiles iguales.
* Se aplican 798 permutaciones a todo el intervalo y se comprueba la probabilidad condicional de primer testigo en cada acierto. Se enumeran 156 elecciones globales ponderadas con varios umbrales, también con marginales nulas y excepcionales. Para dos posiciones congruentes y una clase no determinista se verifica que la probabilidad conjunta de acierto es la individual, mayor que su cuadrado. Las 506 elecciones de relleno contrastan el producto condicional y la varianza espacial de $V$ con menús fijados.

Estos ensayos comprueban identidades finitas y casos adversos. Las celdas construidas para el cálculo no presuponen optimalidad, concentración ni palabras de error pequeño. La parte asintótica es la prueba escrita. Pasaron `git diff --check` y `python3 -B tools/check_public.py` con «1666 archivos, 322 módulos, 157 lemas y objetivos, 32 investigaciones y 4 reservas. Control local OK.» Se verificaron también los dos ficheros nuevos contra `/dev/null` con `git diff --no-index --check`, sin diagnósticos de espacios. Sin ejecución de Lean ni verificación global.

**Siguiente ensayo.** Revisar por separado el cambio de peso del §6. Conviene empezar por la comparación tras dividir por $t^2$ y por las dos fronteras $b=1/2$ y $b=3a$ de (12). Aun si se acepta (9), falta una cota positiva para la pérdida mínima de la banda.
