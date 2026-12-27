# B-188 · Dictamen independiente sobre las dos transferencias y las fases

Revisión de Codex (`lectura_restriccion`), lote 46. La [propuesta](../../packets/restriccion/informe.md) y el [verificador](../../packets/restriccion/verificar.py) son de `restriccion`. La numeración remite a la propuesta.

## Pregunta y plan de contraste

Para $n$ entero grande, $P=n^{0{,}368}$, $Q=n^{0{,}3685}$ y una clase arbitraria por primo en $(P,Q]$, ¿se obtiene (4) en ambas filas para cualquier diseño permitido, con error uniforme para cada $L\ge3$ fijo? El efecto en el #688 depende de acotar al menos uno de los máximos con constante independiente de $n$ y de $L$. Examino por separado el carácter necesario de los errores, las dos raíces al transportar y al adelgazar, las podas y la separación de fases en (16). Primer ensayo de falsación al usar menús que contienen las dos raíces de un mismo primo, con controles de frontera y de dependencia. El criterio de cierre es reconstruir cada implicación en su dominio o delimitar su primer fallo mediante una obstrucción comprobable.

**Dictamen favorable a (1)–(15) con sus hipótesis, a la poda del §3.5 y a (16)–(17).** La fase de estabilidad es común a las frecuencias del mismo tamaño y puede variar con $n$. De la comparación del §5 con el cuerpo finito solo se debe citar la exactitud de los recuentos por parejas y la unicidad de las ternas. Cada pareja reparada tiene $q^5$ encuentros. Detallo ambas precisiones abajo. Verifiqué la prueba escrita y los cálculos finitos por separado. El tope uniforme de llegada, la cota de cola para algún $K$ fijo y la mejora de $1/e$ quedan abiertos.

## 1. Perfil libre y aplicación condicional

Escribo $u=0{,}368$ y $v=0{,}3685$. El perfil libre abarca **todos** los primos de la banda, cada uno con una sola clase, y se mide en $I=[1,n]\cap\mathbb Z$. Denoto $s=\sum 1/p$, $D$ el grado, $w=\mathbb E(D-1)_+$ y $B(d)=\binom{(d-1)_+}2$. La entrada sobre primos se obtiene sin hipótesis de distribución en progresiones. Cada potencia $p^k\in(m,2m]$ aporta una unidad a la valoración correspondiente del binomio central. Sumando en bloques de extremos potencias de dos da $\psi(x)=\sum_{p^k\le x}\log p\ll x$. Separando en $\sqrt x$ sale $\pi(x)\ll x/\log x$. La identidad de $\log(\lfloor x\rfloor!)$ como suma de $\lfloor x/p^k\rfloor\log p$ tiene error de suelos $O(\psi(x))$. Comparación integral para el factorial y convergencia de $\sum_{l\ge2}\log l/(l(l-1))$ dan
$$
 \sum_{p\le x}\frac{\log p}p=\log x+O(1).
$$
Sumación parcial contra $1/\log x$ da $\log(b/a)+O_a(1/\log n)$ para $(n^a,n^b]$ con $0<a<b$ fijos. En particular $s_0=\lim s=\log(737/736)>0$. La serie de $e$ hasta $1/6!$ ya da $0{,}368\,e>1$.

Por el resto chino cada pareja **ordenada de primos distintos** cuesta a lo sumo un redondeo en cualquier tramo. Así $\mathbb E D(D-1)=s^2+O(s/P+Q^2/n)$ y $B(d)=\binom d2-(d-1)_+$ da (5), incluido $d=0$. En el intervalo corto no se utiliza esta aproximación relativa por pareja.

Si para cada tamaño suficientemente grande hay un diseño de una variante con máximo en (4) acotado por $A+o(1)$, se fija $K\ge3$ entero y se usa $L=K$. Para $d>K$,
$$
 \frac{d^2}{K B(d)}
 \le \frac{2(K+1)^2}{K^2(K-1)}
$$
porque $d/(d-i)$ decrece para $d>i$, $i=1,2$. Aplicando (4) se obtiene (6) con el orden de cuantificadores necesario,
$$
 \limsup_n\sup_b\mathbb E[D^2 1_{D>K}]\le\frac{6(K+1)^2A}{K^2(K-1)}.
$$
Con $A$ fijo se puede tomar $K$ bastante grande para que la derecha sea estrictamente menor que $s_0^2$. No se necesita uniformidad en $L$ creciente. Si queda margen $\epsilon>0$ bajo $s^2$ en la cola, por (5) los grados $d\le K$ aportan al menos $\epsilon-o(1)$ al segundo momento factorial y a lo sumo $K w$.

Para un corte fijo $0<c<u$, una cobertura contiene esta subbanda. La desigualdad $(D_{\rm total}(z)-1)_+\ge (D(z)-1)_+$ vale punto por punto. La pérdida total domina $nw$ al sumar y equivale a la suma de longitudes menos $n$, por lo que $w\le-1-\log c+o(1)$, con error de filas $\le\pi(n)/n$. Quedaría excluido cada $c$ estrictamente entre $\exp(-1-\epsilon/K)$ y $u$. Subir el corte solo quita clases y una cobertura a un corte mayor se completaría en el menor. Haciendo descender $c$ resulta la cota condicional del §1 aun si el supremo no se alcanza. El margen deducible solo de $w$ tiene la limitación $w\le s_0^2/2+o(1)<10^{-6}$ por (5) y $\log(737/736)<1/736$. No justifica el objetivo $0{,}36$.

## 2. Intervalo corto, criba y errores de fila

Reproduzco los parámetros relevantes. Escribo $r=0{,}001$, $\rho=n^{-r}$, $t=n^{-\tau}$, $\alpha=\rho/j$, $\beta=t\alpha$ y $H(y)=y^j$. Antes de adelgazar se usan $(b',h)=(\alpha,\eta_0)$ en las dos condiciones (2), después $(\beta,\eta)$. Escribo $Y=n^{\gamma+o(1)}$. El coste $V_j(k)$ es $1_{k=3}$ en la primera fila y $\sqrt{(k-2)_+}$ en la segunda.

| $j$ | $Y$ | $\tau$ | $\varphi$ | $\eta_0$ | $\eta$ |
|---|---|---|---|---|---|
| 1 | $\lfloor n^{0{,}735}\rfloor$ | 0,107 | 0,020 | 0,116 | 0,115 |
| 2 | $\lfloor\sqrt n/\log n\rfloor$ | 0,064 | 0,002 | 0,002 | 0,001 |

El diseño fija los menús de $\lfloor\rho p\rfloor$ residuos no nulos, y a lo sumo $n^\varphi$ tablas complejas de módulo $\le1$ entre las que está la constante uno. Se fijan antes del traslado y los sorteos. Se maximiza **dentro** de cada fila al final sobre la tabla de esa familia y el intervalo de índices. Siempre $Q=o(Y)$, $Y=o(P^2)$ y $H(Y)=o(n)$. En particular $X=n-H(Y)\sim n$, y cada pareja de etiquetas tiene a lo sumo una posición para cualquier perfil de llegada.

Sea $M_p$ la indicadora del menú de $p$. Sea $C$ la selección de etiquetas con una clase del menú por cada una, $R_p$ su fila en $[1,Y]$ o el vacío si falta y $D_C$ el grado allí. Su masa es $s_C=\sum_{p\in C}1/p$. El enunciado comprobado es
$$
 \max_{C\in\mathcal C_j}\frac{\sum_{y=1}^Y V_j(D_C(y))}{Y\beta^3}
 \ge\frac13\mathbb E[\min(D,L)B(D)]-o_L(1).
$$
En $\mathcal C_j$ se pide $|s_C-\beta s|\le\beta n^{-\eta}$ y $\mathcal R_\beta(C)\le Y\beta^2 n^{-\eta}$. La discrepancia $\mathcal R_{b'}$ suma para $p\in C$ los máximos de los módulos de
$$
 \sum_{y\in R_p\cap J}\sum_{q\ne p} f(p,y,q)
 \left(1_{R_q}(y)-\frac{b'}{\rho}\frac{M_q(y)}q\right).
$$
El segundo sumatorio incluye a todos los demás primos de la banda, también a los omitidos. Los errores dependen de la familia solo mediante las cotas prescritas.

### 2.1. De (1)–(2) a (3)

Para probar (8) por dualidad, un polinomio trigonométrico con $T$ frecuencias enteras consecutivas puede multiplicarse por un carácter para tener frecuencias en $[1,T]$. En cada arco de longitud $Q^{-2}$ la diferencia de un valor de su módulo cuadrado con la media es a lo sumo la integral de $2|FF'|$. Los arcos centrados en frecuencias separadas son disjuntos salvo bordes. La suma de los valores centrales se acota por $(Q^2+4\pi T)\sum |a_l|^2$ usando Parseval. El adjunto da (8). Desarrollar cada función periódica centrada y aplicar Cauchy por módulo da (9), pues las frecuencias no nulas $a/q$ son distintas y están separadas en el círculo por al menos $Q^{-2}$. La normalización es por $Y$ en ambas medias de (9).

Con $R=\sum M_q/q$, las varianzas de las indicadoras son $\le\rho$ y el error de centrar en $\rho s$ es $\le s/P$. Resulta (10) por (8). Escribo $\Delta=1+Q^2/Y$ y $D_C$ para el grado de llegada. Bajo (2) con $(b',h)$, $\sum D_C=Y s_C+O(|C|)\ll Y b'$ pues $|C|\le Q s_C$. Aplicando (1) con la tabla uno y la fila completa,
$$
 \sum D_C(D_C-1)\le \mathcal R_{b'}(C)+(b'/\rho)s\sum D_C.
$$
Así $\sum D_C^2\ll Y b'$. En la fila de $p$ el término de referencia es $(b'/\rho)(R-1/p)$, porque $M_p=1$ allí. Los errores agregados al cambiarlo por $b's$, normalizados por $Y(b')^2n^{-h}$, son por Cauchy
$$
 \ll n^h\sqrt{\frac{\Delta}{P\rho b'}}+\frac{n^h}{P\rho}.
$$
Se absorbió $P^{-2}$ en $\Delta\rho/P$. El primer sumando tiene exponentes $-0{,}066$ y $-0{,}0625$ antes de adelgazar, $-0{,}0135$ y $-0{,}0315$ después, salvo factores $n^{o(1)}$. También el segundo tiende a cero. Se obtiene (3) y, tomando filas completas de nuevo, $\sum D_C(D_C-1)\ll Y(b')^2$. Si el error por fila supera $n^{-h/2}b'Y/p$, esas filas pesan en total $O(b'n^{-h/2})$ en masa recíproca. Es $o(s_C)$ y los extremos de la fila aportan solo $O(b')$ al comparar con $b'sY/p$.

**Contraste del revisor.** Para tablas generales sería falsa la extensión que usa $b'/q$ en (1). Basta incluir $1$ y $1-M_q(y)$. La primera tabla con esa referencia aún implica $\sum D_C^2\ll Y b'$. Para la segunda, los aciertos tienen peso cero. Al tomar filas enteras la referencia suma
$$
 b'\sum_y D_C(y)(s-R(y))=(s_0^2+o(1))Y(b')^2,
$$
por (10), la misma cota de Cauchy y $s_C/b'\to s_0$. Contradice la tolerancia de (2). En la fórmula del autor ambas partes de esta segunda prueba son idénticamente cero.

### 2.2. Ramas de (7), (11) y (12)

Se elige $x$ uniforme en $[1,X]\cap\mathbb Z$. En el caso cuadrático los primos son impares eventualmente. Si hay raíces no nulas se elige el signo **antes** de comprobar la oferta, independientemente entre primos dado $x$. Aun si se ofrecen ambas raíces, para un $y$ dado solo una puede ser su resto. Si la única raíz es cero no hay oferta. Esto verifica (7). En cada $p$ se puede mayorar el máximo de la fila elegida por la suma de los máximos sobre todas las ramas posibles. Por ello la estimación de la media condicional de los compañeros no exige independencia entre los sucesos de activación de esas ramas.

Para la opción $a$ fijada, $x=b_p-H(a)+p l$ y $y=a+pk$ dan $x+H(y)=b_p+p(l+h(k))$ con $h(k)=k$ o $2ak+pk^2$. El signo correcto es $l+h(k)-(b_q-b_p)p^{-1}$ módulo $q$. El número $K=Y/p+O(1)$ de índices consecutivos es menor que $q$ eventualmente, por lo que cada valor de $h$ tiene a lo sumo $j$ preimágenes. Si $S_c=\sum_{h(k)\equiv c}w_{kq}$, la energía exacta de (12) es
$$
 q^{-1}\sum_c|S_c|^2-q^{-2}\left|\sum_c S_c\right|^2\le(j/q)\sum_k|w_{kq}|^2.
$$
Las fases unitarias comunes a todos los índices de cada frecuencia no cambian esta cuenta. Las fases que corresponden a clases sí son necesarias para leer el acierto y obtener (7). Por ejemplo en $p=5,a=1,q=7$ las posiciones $1,6$ dan la misma imagen de $h$ en la rama cuadrática. Si se ofrecen ambos signos y ambos son posibles, los aciertos son excluyentes y la diferencia de sus indicadores tiene varianza $1$, frente a $1/2$ al suponer independencia.

En el promedio de $l$ hay $X/p+O(1)$ términos. (8) aplicado a los coeficientes anteriores cuesta $O(1+Q^2p/n)$ en la media cuadrática. Dividir por $K$ usa **toda** la fila, incluso en los subintervalos. Tras completar con ceros, cada intervalo se descompone en a lo sumo dos bloques diádicos por nivel. Cauchy cuesta un logaritmo en el cuadrado y sumar los numeradores aditivos en cada nivel cuesta otro. La suma sobre tablas da $|\mathcal F|$. Para $w_{kq}=M_q(a+pk)f(p,a+pk,q)$, la varianza se estima con $\sum_{k,q\ne p}M_q(a+pk)/q$. Antes de elegir el signo, la rama pesa $1/p+O(1/X)=O(1/p)$ por tener un solo resto y el máximo normalizado vuelve a pesarse por $K/Y$. El total de pesos es $O(\mathbb E_y R)=O(\rho)$. Al ponderar los cuadrados se usa $1/K\ll Q/Y$ y
$$
 \frac1Y\sum_{p,a\in M_p,k}\frac1p R(a+pk)=\mathbb E_y R^2.
$$
La suma ponderada de cuadrados es $\ll n^{\varphi+o(1)}(1+Q^3/n)(Q/Y)\rho^2$. Cauchy entre ambas cantidades da el primer término de (11), con $3v>1$.

Para el ruido de signos dado $x$, se agrupa **por compañero** $q$. En cada intervalo hay a lo sumo $j$ incidencias posibles por $q$, así su contribución a la varianza es a lo sumo $j$ veces su número por Cauchy. Las varianzas se suman por independencia entre primos. Tras el máximo diádico se paga $O(|\mathcal F|\log^2(2Y)U_{pa})$ en el cuadrado. Cada incidencia contada antes de escoger signos determina una pareja ordenada en $x+H(y)$, pues $y$ fija el resto de la rama. Para cada $y$ el promedio sobre $x$ del segundo momento factorial es $O(n/X)$ por (5) y positividad. Por tanto $\mathbb E_x\sum U_{pa}\ll Y$. Hay a lo sumo $jQ$ ramas para cada $x$. Cauchy y la división por $Y$ dan el segundo término de (11), prescindible para $j=1$.

## 3. Transferencia y pago en un mismo perfil

### 3.1. Ternas y traslado

Se conserva $H(Y)<z\le X$. Los extremos descartados cuestan $O(H(Y)s^2+Q^2)=o(n)$ en parejas. Tres primos tienen producto $>n$ y por ello una terna de etiquetas se realiza a lo sumo una vez. Expandiendo $d^3=6\binom d3+6\binom d2+d$ se obtiene (13). Para $T=n^{0{,}106}$ el término mayor del coste de $D>T$ es $Q^3/T=n^{0{,}9995}$. En el interior de grado $3\le d\le T$ se pesan todas las ternas por $\lambda_d=\min(d,L)/d$. La identidad $\lambda_d\binom d3=\min(d,L) B(d)/3$ justifica el $U$ de la propuesta con coste de descarte $o_L(n)$ y $U=O_L(n)$.

En (14) se promedia sobre $y\le Y$ aunque $Y<pq$. Fijo un orden por terna y sustituyo primero $M_r$ por $\theta_r=|M_r|/r$. Cauchy usa $\sum w_e^2\le U$ y la ausencia de repeticiones. Para cada pareja se aplica (9) con $f=M_p M_q$ y varianzas $\le\rho$. Como $\sum_{p,q}\mathbb E_y M_p M_q\le Q^2\mathbb E_y R^2$, se paga $\ll_L\sqrt{n\Delta Q^2\rho^3}$. El redondeo hacia $\rho$ cuesta $\le U/P$. Después los pesos $d_{pq}=\sum_r w_{pqr}$ tienen $\sum d_{pq}^2\le QU$. Otra aplicación de (9) ahora con $f=M_p$ usa $\sum_p\mathbb E_y M_p\ll Q\rho$. Incluida la $\rho$ anterior el coste es $\ll_L\rho\sqrt{n\Delta Q^2\rho^2}$ más $\rho U/P$. Finalmente la cuenta por períodos completos e incompletos da $|\mathbb E_y M_p-\rho|\ll P^{-1}+\rho Q/Y$.

Relativos a $n\rho^3$, los primeros errores de criba tienen exponentes $-0{,}129$ y $-0{,}0115$ en las dos variantes, pues $\Delta=n^{2v-\gamma+o(1)}$. Los segundos son menores en $0{,}0005$ y los redondeos tienden a cero en esta misma escala. Se sigue (14) sin postular independencia de las tres ofertas en el intervalo corto.

Cada $y$ da $x=z-H(y)\in[1,X]$, incluidos los dos bordes conservados, y para $x$ fijo $y\mapsto z$ es inyectiva. La probabilidad condicional de la terna es $j^{-3}\prod_{i\in e} M_i(y)$. Así la suma de (14) se multiplica por $Y/(Xj^3)$ y se obtiene (15). Una vez fijadas las decisiones se cuenta en un solo perfil.

### 3.2. Descartes previos

Sea $Z_p$ la indicadora de que se retiene alguna opción antes de adelgazar. Las distintas elecciones del mismo primo son excluyentes, incluso si reclaman el mismo $x$ módulo $p$. De (7) y el resto chino, para $p\ne q$,
$$
 \mathbb E Z_p=\theta_p/j+O(\rho p/X),\qquad
 \mathbb E Z_p Z_q=\theta_p\theta_q/j^2+O(\rho^2pq/X).
$$
La segunda igualdad suma sobre opciones de **primos distintos**. Por tanto el sesgo de $s_{C_0}$ frente a $\alpha s$ es $O(P^{-1}+Q/n)$, la varianza diagonal $O(\rho/P)$ y la suma de covarianzas ponderadas $O(Q^2/n)$. Estos errores dan los exponentes de la tabla. Todos los exponentes de los cuadros admiten factores $n^{o(1)}$.

| Cantidad | Lineal | Cuadrática |
|---|---:|---:|
| Primer término de (11) | −0,122 | −0,0135 |
| Segundo término de (11) | −0,17325 | −0,06475 |
| Fallo en masa por Chebyshev | −0,029 | −0,257 |
| Fallo en filas por Markov | −0,004 | −0,0095 |

Ambos fallos tienen probabilidad $o(\rho^3)$. Suprimirlos requiere además controlar el **peso** que se pierde. En cada llegada de grado $k\le d$ se paga $\lambda_d\binom{k}3\le L B(k)/3\le Lk(k-1)/6$. La desigualdad del §2.1 de esta revisión sobre $\sum D_C(D_C-1)$, con $b'=\alpha$, sirve sin (2), usando $\sum D_{C_0}\le(Y+Q)s_{C_0}$. Por ello la esperanza de $U_0$ en el descarte está dominada por
$$
 O_L\left(\mathbb E\mathcal R_\alpha(C_0)+Ys\,\Pr(\text{fallo})\right)=o_L(Y\rho^3).
$$
La parte buena tiene probabilidad tendente a uno y contiene un perfil con $U_0\ge Y\alpha^3(U/n-o_L(1))$. Si la cota inferior es no positiva, sirve cualquier perfil bueno.

### 3.3. Condicionamiento y errores después de adelgazar

Fijado ese perfil, se retiene cada etiqueta con probabilidad $t$ de forma independiente. Sea $E$ un conjunto de hasta tres de ellas cuya conservación se condiciona. La masa tiene sesgo frente a $\beta s$ de a lo sumo $\beta n^{-\eta_0}+3/P$, despreciable frente a $\beta n^{-\eta}$. Su varianza es $\le t s_{C_0}/P\ll\beta/P$. Los exponentes de la varianza relativa al cuadrado de la tolerancia son $-0{,}030$ y $-0{,}301$.

En una fila retenida $p$, para cada $(f,J)$ escribo $a_q=\sum_{y\in R_p\cap R_q\cap J} f(p,y,q)$ en el perfil previo y $X_q$ para la retención. Si $O_p$ es la suma con signo anterior de (1), la nueva es exactamente
$$
 t O_p+(1-t)\sum_{q\in E,\ q\ne p} a_q+
 \sum_{q\in C_0\setminus E,\ q\ne p}(X_q-t)a_q.
$$
Toda la referencia se multiplica por $t$ incluso para etiquetas ausentes. Al sumar sobre las filas retenidas, el primer término cuesta en esperanza $t^2\mathcal R_\alpha$ más $O(t(Q+Y/P))$ por las filas forzadas. Cada fila tiene a lo sumo $Q$ compañeros en total por unicidad de la pareja. El segundo cuesta $O(\mathbb E|C|)=O(Q\beta+1)$. Para el tercero, cada $a_q$ recoge a lo sumo una posición, así la varianza es $\le t$ por el número de aciertos en el intervalo. Las variables de compañeros libres tampoco dependen de la retención de $p$. Aplicar el máximo diádico, Cauchy en las filas no forzadas y $U_p\le Q$ en las forzadas da
$$
 \ll \sqrt{|\mathcal F|}\log(2Y)
 \left(t^{3/2}\sqrt{Q\alpha\,Y\alpha^2}+\sqrt{tQ}\right).
$$
Aquí se ha usado $\sum U_p\ll Y\alpha^2$ por (3) previo. Los exponentes sin normalizar son los siguientes.

| Cantidad | Lineal | Cuadrática |
|---|---:|---:|
| Tolerancia $Y\beta^2 n^{-\eta}$ | 0,404 | 0,369 |
| $t^2\mathcal R_\alpha$ | 0,403 | 0,368 |
| $t(Q+Y/P)$ | 0,2615 | 0,3045 |
| $Q\beta+1$ | 0,2605 | 0,3035 |
| Ruido en filas libres | 0,39975 | 0,33775 |
| Ruido en filas forzadas | 0,14075 | 0,15325 |

Por Markov, $\Pr(G\mid E)=1-o(1)$ donde $G$ es el suceso de cumplir (2), uniformemente en el conjunto condicionado. No hay que sumar las probabilidades de fallo sobre las ternas.

### 3.4. Pago

En la rama lineal, dada la supervivencia de la terna, un cuarto acierto tiene probabilidad $\le tT=n^{-0{,}001}$. En $G$ y sin cuarto acierto, cada terna pagada tiene posición distinta y cobra $1\ge\lambda_d$.

En la cuadrática se divide el coste entre **todas** las ternas finales de cada posición. Dada la supervivencia de una terna, llamo $a$ a la probabilidad condicional de $G$ y $k$ al grado final. La media condicional de $k$ es $\le3+t(d-3)$ y al condicionar además en $G$ es a lo sumo $(3+td)/a$. La cuota es $6/[k(k-1)\sqrt{k-2}]\ge6k^{-5/2}$. La convexidad de $z^{-5/2}$ da, cobrando cero fuera de $G$, un pago medio $\ge 6a^{7/2}(3+td)^{-5/2}$. No se supone independencia de $G$ y $k$.

* Para $td\le1$ la cota supera $1/16$ eventualmente, suficiente si $d\ge16L$. Para $d<16L$, la probabilidad de cuarto acierto es $\le16Lt=o_L(1)$ y se cobra uno con probabilidad $1-o_L(1)$.
* Para $td>1$ el cociente entre esa cota y $\lambda_d$ es $\gg_L t^{-5/2}T^{-3/2}=n^{0{,}001}$ salvo constante.

Sumando por linealidad con el factor $t^3$ de supervivencia, se alcanza al menos $(1-o_L(1))t^3U_0$ en esperanza con pago nulo si falla $G$. No se vuelve a multiplicar por $\lambda_d$, que ya figura en $U_0$. Con (15), $U=O_L(n)$ y $\alpha t=\beta$ se obtiene (4). Las familias admisibles son no vacías eventualmente por las probabilidades de éxito, incluso si el objetivo es cero. La observación del autor sobre $B(k)$ corresponde a la cuota $3/k$ si no se excluyen fallos. Por sí sola no certifica tal cuota al excluirlos.

## 4. Poda, dispersión y recuperación de clases

En el §3.5 fijo $A_0>0$ independiente de $L$ y de $n$. El conjunto de registros puede ser vacío. Se borran solo registros, mientras que las clases de $C$ y las discrepancias permanecen fijas. Cada etiqueta que provoca un borrado deja de ser activa. Si $d_p$ es el número de registros que aún la contienen, $N_p=Y\beta^2/p$, $m=\lfloor n^{0{,}006}\rfloor$ y $e_p^{(1)},e_p^{(3)}$ los máximos de error de su fila, las tres razones posibles dan respectivamente
$$
 d_p< A_0 N_p,\qquad
 d_p\le100(sN_p+m e_p^{(3)}),\qquad
 d_p\le100(N_p+m e_p^{(1)}).
$$
En la segunda desigualdad se descompone la unión de longitud total $\le\beta Y/p$ en a lo sumo $m$ intervalos disjuntos, se cuenta al menos un compañero por registro detectado y se usa $\beta s\cdot\beta Y/p=sN_p$. En la tercera, se usan a lo sumo $m$ pruebas con referencia total $\le N_p$. Las tablas binarias dan pesos no negativos, por lo que la suma de aciertos domina la unión de detecciones aun con solapamientos. En ambos casos se usa que el fallo detecta más del $1\%$ del $d_p$ actual. Los intervalos y las pruebas se pueden elegir en cada paso, pues los errores ya contienen los máximos.

La eliminación termina y cada etiqueta se paga a lo sumo una vez. Se tiene $\sum_{p\in C}N_p=Y\beta^2 s_C=(s+o(1))Y\beta^3$. La suma de los términos de error cuesta $O(Y\beta^2 n^{-0{,}109})=o(Y\beta^3)$ porque $\beta=n^{-0{,}108}$. El coste agregado de la poda es $O_{A_0}(Y\beta^3)$, sin prometer que sea $o(Y\beta^3)$. Así basta una cota para $J_*$ con ajuste de la constante. Las dos condiciones se exigen sobre los registros **restantes**. No implican equidistribución completa.

En cada etiqueta activa los compañeros de sus distintos registros forman parejas disjuntas, pues compartir un compañero repetiría una pareja de etiquetas. Hay $\gg_{A_0} n^{0{,}735-2(0{,}108)-0{,}3685}=n^{0{,}1505}$ parejas salvo constante. Con muestreo independiente a tasa $\delta=n^{-0{,}07525}\log n$, la probabilidad de no muestrear una pareja completa es $(1-\delta^2)^{d_p}\le\exp(-c_{A_0}\log^2 n)$. La unión sobre $O(Q\beta)$ etiquetas sigue siendo despreciable y por Markov cabe una muestra de $O(n^{0{,}18525}\log n)$. Dadas las ternas sin posiciones, la identidad de la muestra y sus clases, dos compañeros conocidos determinan la posición por el resto chino y $pq>Y$, luego la tercera clase. Este paso recupera solo las clases activas. No se suprimen las ternas de los datos.

En el ensayo cuadrático del §5, si $k=3d+i$ con $d\ge1$ e $i\in\{0,1,2\}$, entonces $k-2\le3d\le4d^2$. Se pueden elegir $d\ge\sqrt{k-2}/2$ ternas sin etiquetas repetidas dentro de la posición. Entre posiciones tampoco se repiten parejas. Borrar hasta estabilizar los registros de las etiquetas con menos de $n^{0{,}001}$ usos cuesta $\le |C|n^{0{,}001}\ll n^{0{,}3045}$. Es $o(n^{0{,}305}/\log n)$, suficiente incluso con el factor $1/8$ de $Y\beta^3$. Una cota sobre las ternas así elegidas bastaría con ajuste de constante. La estimación directa por las parejas sigue perdiendo $\beta^{-1}$.

## 5. Restricción a los cuadrados y estabilidad

La escala de (16) es $1/n$ delante de la suma hasta $Y_*=\lfloor\sqrt n\rfloor$. La síntesis con $c_{p,a}=e(-ab_p/p)$ da $D-s$ exactamente. Para ambas familias, (8) en todo $I$ cuesta $O(s)$ en media cuadrática. Si $m=|\mathcal P|$ y $A=\sum p^{-1/2}$, entonces $m\asymp Q/\log n$ y $A\asymp\sqrt Q/\log n$. Para la inferior en $\pi(x)$ basta $\binom{2l}l\ge4^l/(2l+1)$ y el hecho de que cada exponente de potencia prima en la fórmula de los suelos aporta cero o uno, con contribución total por primo $\le\log(2l)$. Se resta $\pi(P)=o(Q/\log n)$. Para $A$ la inferior es $m/\sqrt Q$ y la superior sale sumando los bloques diádicos con $\log p\ge u\log n$.

**Clases.** Una clase da a lo sumo dos restos de $y$ y dos clases dan a lo sumo cuatro pares de restos, cada uno con a lo sumo un $y$ por $pq>Y_*$. Por tanto $\sum_{y\le Y_*}|D(y^2)-s|^2\ll Y_*+m^2\ll m^2$. Las clases de uno alcanzan $(m-s)^2$ en $y=1$. En el desplazamiento fijo $y^2+h$ se puede alinear el primer cuadrado admisible, aunque no sea el de $y=1$.

**Fases independientes por frecuencia.** Pongo $g_p(a)=p^{-1/2}\sum_{x\bmod p} e(ax^2/p)$ y $F_p$ la contribución de $p$. Para $a\ne0$, el cambio $(x,z)\mapsto(x-z,x+z)$ es biyectivo y $\sum_{h,l\bmod p}e(ahl/p)=p$, de donde $|g_p(a)|=1$. La media de $F_p(y^2)$ en su período es $p^{-3/2}\sum_{a\ne0}c_{p,a}g_p(a)$. El promedio de su módulo al cuadrado es $\le 2(p-1)/p^2$ por Parseval en el argumento de $F_p$ y la multiplicidad de raíces. Restar la media y aplicar (8) a las contribuciones centradas de períodos distintos da (17), ya que
$$
 \frac{(1+Q^2/Y_*)s}{A^2}\ll (\log n)^2(Q^{-1}+Q/Y_*)\longrightarrow0.
$$
Así $(Y_*^{-1}\sum_{y\le Y_*}|F(y^2)|^2)^{1/2}$ es $|A_c|+o(A)$ uniformemente, donde $A_c$ suma las medias. Se alcanza el máximo de $|A_c|$ eligiendo $c_{p,a}=\overline{g_p(a)}$. Vale $A'=A-\sum p^{-3/2}=(1+o(1))A$. Esto justifica el factor $1+o(1)$ en la segunda línea de (16). Con fases de clase la media por primo es $(\#\{\text{raíces}\}-1)/p$, de módulo $\le1/p$.

**Precisión sobre estabilidad.** Si se alcanza la escala relajada con constante $1-o(1)$, $|A_c|=(1+o(1))A$. Para $\zeta_n=A_c/|A_c|$, la suma ponderada de las distancias cuadráticas en el §4 es $2(A'-|A_c|)=o(A)$. Es una fase común dentro de cada tamaño. No se debe pedir una fase fija para todos los tamaños. Por ejemplo $c_{p,a}=(-1)^n\overline{g_p(a)}$ mantiene la energía y exigiría a la vez aproximar $1$ y $-1$.

La suma sobre $a\ne0$ de $e(a(z-x^2)/p)$ es $p1_{x^2\equiv z}-1$. Con el conjugado anterior esto da exactamente $F_p(z)=\chi_p(z)/\sqrt p$, también en $z=0$. En cada cuadrado se pierde a lo sumo $P^{-1/2}$ frente a $A$, porque $Y_*<P^2$. De aquí una cota inferior $\gg_r n^{(rv-1)/2}/\log^r n$ para el momento de orden $r$ relajado en todo $I$. Para clases de uno basta la cota inferior $\gg_r n^{rv-1}/\log^r n$ en el mismo momento. Divergen para $r>1/v$. En cambio ambas energías de (16) tienden a cero. No se deduce una obstrucción para todo $2<r\le1/v$, ni una cota de cola con $K$ fijo.

## 6. Comparaciones y límite de la interpretación del modelo

* El uso comparativo de [B-150](../../packets/masafila/informe.md) se comprueba por $4ab\le(a+b)^2$ y el crecimiento de $d^2/(d-1)$ para $d\ge2$. [B-152](../../packets/estructura_filas/alcance.md) permite seleccionar posiciones comunes a las filas, con otra hipótesis de pérdida. Aquí las tablas pueden leer al compañero y se eligen de una familia prescrita. Solo se demuestra la existencia de perfiles de llegada con los errores pedidos.
* En [B-176, §3](../../packets/listas_intervalo/informe.md) dos posiciones distintas que comparten $p,q$ tienen diferencia $kpq$ y no comparten otro primo. Al contar pares ordenados de posiciones por pareja aparecen al menos $(d-2)\sum l_{pq}(l_{pq}-1)$ terceros aciertos. En el intervalo corto esa cuenta se anula. En la variante de B-176 con subbanda adecuada la unicidad se impone sobre los registros. En B-188 es automática en todo el perfil de llegada. La comparación con [B-184](../../packets/emparejadas/alcance.md) respeta los distintos datos necesarios para reconstruir las clases. El [momento de banda](../../../concentracion/ronda6/momentobanda.md) daría otro exponente bajo sus entradas externas. No se usa para (13).
* En [el cuerpo finito, §§1–2](../../../concentracion/ronda8/campoTernas.md), para cada parámetro $t$ la primera ecuación fija $u$. Al sustituirlo, $W^\mathsf{t}AW=0$ anula el término cuadrático y los dos coeficientes restantes son independientes uniformes por la libertad de $Y,Z$. Si se eligen todas las etiquetas de $\ell=\lfloor s_0 q\rfloor$ parámetros, la masa es $\ell/q$ y el grado vale $\ell$ en la fracción $1/q^2$, es $\le1$ fuera. La reparación de parejas del mismo parámetro solo altera grados hasta dos. Así para $K\ge2$ fijo y $q$ grande la cola cuadrática es $(\ell/q)^2$.
* **Precisión para la línea 356.** Aquí hay **recuentos exactos de parejas y ternas únicas**. La lectura que atribuya también unicidad a las parejas es falsa. Con las etiquetas $(1,0),(2,0)$ y cualquier $W\in\mathbb F_q^6$ con última coordenada cero, sirven $V=-3W$, $U=2W$, $Y=Z=0$. Son $q^5$ posiciones de esa pareja y no las toca la reparación. En general para dos parámetros distintos se fija $W_6$ y quedan cinco coordenadas libres. Una tercera etiqueta determina la posición por interpolación y las ecuaciones de $Y,Z$. El ejemplo separa las hipótesis combinatorias del perfil original. No realiza por sí solo los perfiles cortos de (2). [B-70](../../packets/armonicosp/informe.md) permite cambiar el soporte de frecuencias en su aproximación. En (16) se mantienen los mismos racionales y amplitudes.

**Primer ensayo siguiente.** En la variante cuadrática, una vez hecha la poda descrita en §4 de esta revisión, fijar tablas binarias que separen a los compañeros por subbandas de exponentes. Contrastar el número de ternas que respetan simultáneamente los presupuestos en las tres filas con el que permite solo la cuenta de parejas. Haría falta llegar a $O(Y\beta^3)$ para todos los perfiles de (2) de algún diseño por tamaño. Ese paso no está probado.

## 7. Alcance de la lectura, procedencia y comprobaciones

26 de diciembre de 2026. Revisión en `r20/lectura_restriccion`, base `e37b2c82f244f17371e8a5b612c4f776177d8ec5`, copia `621b71cd0c6ef81d71eeecf6a9ecb3fc2990f8e6` con reserva explicitada en el catálogo, versiones 31/6/55. Clave de B-188 `5e6918d4dac1043ae44f4618a29ecf5024820021b0f84e8907865bb84767e656`. Sin remoto configurado. Al inicio `main` coincidía con la copia. Al cotejar `30374d51f4d8af89f3c7a8798166497108518248` (34/6/56), los cambios de estado y reparto no alteran las fuentes examinadas ni la cota general. El cotejo posterior con `baf5ae1a48a6ff7ba10ec3c4c7131e1c87ec613a` (34/6/57) tampoco mostró cambios en los textos o programas de la lista de huellas.

Leí íntegramente el informe y el programa de B-188. Reconstruí las pruebas necesarias, incluida la criba para $Y<Q^2$ y la estimación elemental de la masa. Como antecedentes cotejé la criba de B-171 §2 y B-176 §§2 y 5, las ternas y retornos de B-176 §§3–5, los recuentos en B-166, B-162 y B-72 §1, la comparación de B-81 §1 y la revisión de dos centros. De B-150, B-152, B-184, B-70 y las notas históricas se comprueba aquí el uso comparativo de §5, sin extender el dictamen a sus otros resultados. La lectura del diario, los intentos y los antecedentes ajenos a esas pruebas fue selectiva. No se reauditaron entradas externas sobre curvas. No son premisas de las transferencias ni de (16). No se tocó Lean. Se trata de revisión matemática escrita, los controles finitos no certifican los límites.

Huellas SHA-256 comprobadas con `sha256sum` desde la raíz de la copia.

```text
8ec3cf194091f19999d0a114beca1b9b9365f3115cb3d2e475353d75ac8c197d  research/packets/restriccion/informe.md
edcc01f7ea6fa76001ffc69789e78d919a14d67b054fc802742fe6c16474702f  research/packets/restriccion/verificar.py
bcbcc9e4a25a4af27a288a524fd2566954226aea96fbe1a9da0c7323eb4c398b  research/packets/restriccion/gate0_receipt.json
2f4a66ab6b8157d92521255014b6bad263a2386b0aef6a1fbb05e0c0b73a1571  research/packets/listas_intervalo/alcance.md
1bf6ffa6246bd25d9efb473415b98baacd29466a03309ea325270e04a62c7224  research/packets/listas_intervalo/informe.md
7ccb85e28c41c6b2b776d9eed3d950ce704721764c038982e372b8566f0e085a  research/packets/listas_intervalo/verificar.py
cc4d876560bb3e234d03a1f239bcbf096d8a9da3354f2cdefa0b90e1529309ad  research/packets/masafila/informe.md
be4882b62782c27791f047c6ab62c43908ed136bead1304bc7111da21dd91d21  research/packets/estructura_filas/alcance.md
22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21  research/packets/estructura_filas/informe.md
aa341f9e54b10aefa3317aa7ae920a99c8ca25916202732a0789234c2e9f5515  research/packets/ofertas_fijas/informe.md
9e67a38d6174b417e81538eebd4380cdbadd273e1b126caf05b144369be58203  research/packets/ofertas_fijas/verificar.py
12346e5260387088df7ed29e3b73d537ba72cdc518884dd2d5feeb0df98a9e0e  research/packets/armonicosp/informe.md
4b44e058af54aa253b81e292e9877735393a005867284df1848927745e9d7513  research/packets/emparejadas/alcance.md
c0d9b3140d50f30bc10238ca6797b41be07dfcc31259f53b6ec009a062e22b07  research/packets/emparejadas/informe.md
9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c  research/packets/poisson_minimo/informe.md
ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1  research/packets/adversaria/informe.md
a18033d7d5b6292f8d5c969b20d5cb985ddc330b5e5860bfc5fc2d2822c0bef6  research/packets/maximal/informe.md
1463751ddb9b8c85bbde23115752c16376b649bc1cb7f56200f41207f3f0e1f0  research/reviews/doscentros/informe.md
d0dcbe32decdc536386834a63f7f60c7b88d40d74b1175cdb192f12181aec2a1  research/reviews/ley_grado/informe.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
82723ef8b0938c1e9426e892e8b19b31ea0f5aad88f8bd6c4ccc077940d69ac0  concentracion/ronda6/momentobanda.md
fedb88d0268e7b3a848c2847ce9cfb6db96252d88e5652fd1eeae82fd3ac6a2a  research/reviews/restriccion/control.py
```

Con Python 3.12.14 y Git 2.56.1, desde la raíz, ejecuté cada script en modo normal y de falsación, con y sin optimización. Las salidas respectivas fueron idénticas en ambos modos de intérprete, con códigos 0 y 10. Los comandos se reproducen con este bloque.

```sh
for programa in research/packets/restriccion/verificar.py research/packets/listas_intervalo/verificar.py research/packets/ofertas_fijas/verificar.py research/reviews/restriccion/control.py
do
  python3 -B "$programa" || exit 1
  python3 -B "$programa" --self-test
  test "$?" -eq 10 || exit 1
  python3 -B -O "$programa" || exit 1
  python3 -B -O "$programa" --self-test
  test "$?" -eq 10 || exit 1
done
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/restriccion --receipt research/packets/restriccion/gate0_receipt.json --strict-warnings --require-receipt
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/restriccion/control.py
git diff --check
git diff --no-index --check /dev/null research/reviews/restriccion/control.py
git diff --no-index --check /dev/null research/reviews/restriccion/informe.md
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
```

El verificador del autor dio los recuentos de su recibo y la violación de la cota alterada de fibra, con energía $24/49>2/7$. Sus menús de transporte ofrecen a lo sumo uno de los dos signos. Los controles de B-176 y B-171 dieron `CONTROL_OK` y sus falsaciones detectaron el tercer acierto en 2109 y el fallo de independencia de tres éxitos, respectivamente. La compuerta del autor y el análisis estático del [control independiente](control.py) dieron `PASS` sin avisos. `git diff --check` terminó sin incidencias. Para los dos ficheros nuevos se usó además `--no-index --check` contra el vacío, con código 1 por diferencia y sin diagnóstico de espacios. El control público de la copia dio `1821 archivos, 344 módulos, 171 lemas y objetivos, 50 investigaciones y 5 reservas. Control local OK.`

Salidas del control independiente, con SHA-256 `c591b62950f51fe534f9884702d3c465dd334eab6c8b7c8eeaeec884afcc4a5a` y `6cb4bd3de2cee659a6b6974cb8423facb1ac682e65e9d753b955d060f3b56fa9`.

```text
CONTROL_OK perfiles=48180 transportes=130 ramas=4718 intervalos=3654 sucesos=8166 uniones=3024 pruebas=27888 vectores=11200
VIOLATION: probabilidad conjunta 2 (86, 6, (0, 1, 4)) 0 esperada 1/8
```

El programa usa enteros, fracciones y raíces inferiores por redondeo entero. Trabaja con parámetros auxiliares pequeños para aislar las identidades. En $n=361$, $Y=11$, con los primos $5,7,11,13,17$ y $L=7/2$, se comprueban los dos bordes y sus vecinos, centros comunes y desplazados, con menús que admiten ambos signos de uno. Se compara cada terna, traslado y destino con la enumeración de los signos. La mutación usa la misma moneda para todos los primos. Conserva (7) pero para $x=86,y=6,z=122$ exige simultáneamente la raíz menor de 5, la mayor de 7 y la menor de 17. La probabilidad es cero en la mutación, frente a $1/8$ con signos independientes.

También se prueban fases complejas por rama, sesgo y varianza de la retención condicionada, máximos de intervalo, pago con sucesos de descarte dependientes del grado y detectores sobre registros de una estrella. En la muestra de cuadrados $1\le y\le19$ se agrupan únicamente las clases con idéntico vector de impactos. Sobre las 11 200 combinaciones distintas la energía máxima **antes de dividir por 361** es menor que 33, mientras que las fases de Gauss dan más de 43 usando raíces redondeadas hacia abajo. Para el cuerpo se comprueban dos testigos de la misma pareja con $q=2953$ y $\ell=4$ dado que $1/737<s_0<1/736$. Los ejemplos ilustran las distinciones del argumento y no suponen que esos parámetros finitos reproduzcan los exponentes asintóticos.
