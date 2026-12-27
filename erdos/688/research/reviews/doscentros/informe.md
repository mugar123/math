# B-176 · Revisión de dos centros y de la cola

Codex, revisión independiente de `lectura_doscentros`, 26 de diciembre de 2026.

**Pregunta y ensayo inicial.** En $I=\{1,\ldots,n\}$, de la banda $n^{37/100}<p\le n^{99/200}$ se escoge una parte $A$ y una clase $b_p$ por primo de $A$. Con $s_A=\sum_{p\in A}1/p$, $\alpha=n^{-1/300}$ y $D(x)$ el grado, se cuentan $B(D(x))=\binom{(D(x)-1)_+}2$ ternas en cada posición con un primer acierto designado. ¿Se sostienen uniformemente (2), (5) y (6) de [B-176](../../packets/listas_intervalo/informe.md) para todas las particiones en centros permitidas en §2 y todas las clases libres en §3? Primero contrasto el término principal de (3) con sumas de caracteres que admiten signos y la diagonal. Busco una falsación con centros exteriores, clases congruentes de grupos distintos, anclas arbitrarias y retornos de una misma pareja en más de dos posiciones. El criterio de parada es aislar el primer fallo con su alcance residual o reconstruir las dos pruebas y medir los márgenes que quedan para el criterio de B-171.

**Dictamen favorable sobre (1)–(7) y sus consecuencias en §§1–3.** Para $s_A\le 3\alpha/10$ y cualquier partición en grupos de centros enteros de valor absoluto $\le2n$, la parte anclada con grupo repetido es a lo sumo $ns_A^3/8+o(n\alpha^3)$. Con dos grupos eso da el tope de (13) con $49$ para esos perfiles. Para $s_A\le\rho$ con $\rho\in\{\alpha,1\}$, sin condición de centros, la cola a partir de $n^{0{,}246}$ es $o(n\rho^3)$. Los errores son uniformes en la elección de las clases y de los primeros aciertos.

**Alcance de la lectura.** Examiné las definiciones, los dos primeros resultados de §1, §§2–3 completos y los límites correspondientes de §8 de `listas_intervalo`. Los resúmenes de §§4–7 y sus pruebas quedan fuera del dictamen. No se resuelve (13) para todos los perfiles de una familia de listas. Tampoco se mejora aquí la cota general del 688. Los dos refuerzos del §5 de esta revisión son propuestas del revisor que necesitan otra lectura.

## 1. Normalización y relación con B-171

Escribo $u=37/100$, $v=99/200$, $Q=n^v$, $P$ para la banda y $N=|P|$. Verifiqué la cuenta de [B-166, §1](../../packets/poisson_minimo/informe.md) y sus antecedentes [B-162, §1](../ley_grado/informe.md) y [B-72, §1](../../packets/adversaria/informe.md). Para potencias primas en $(m,2m]$ la suma de $\log p$ está acotada por $\log\binom{2m}m$. Sumando para $m$ diádico se obtiene $\psi(t)\ll t$ y, al separar en $\sqrt t$, $\pi(t)\ll t/\log t$. La factorización del factorial de $\lfloor t\rfloor$ da $\sum_{p\le t}\log(p)/p=\log t+O(1)$ tras quitar las potencias de orden $\ge2$ mediante la serie convergente $\sum_{j\ge2}\log(j)/(j(j-1))$. Así $N\ll Q/\log n$ y por sumación parcial $s_P=\log(v/u)+O(1/\log n)$.

Para cada pareja distinta de $A$ hay una clase común módulo $pq$ y a lo sumo una unidad de error al contarla en cualquier intervalo de enteros. Al sumar se obtiene (1), con error absoluto $\le\binom{|A|}2$. En un tramo de $m$ enteros la suma es $\le m s_A^2/2+|A|^2$. Tres etiquetas distintas tienen producto $>n^{3u}>3n$ eventualmente. Esto da unicidad de la posición, incluso si se considera una distancia $\le3n$. Por $\sum_Ap^{-2}\le n^{-u}s_A$ y la identidad $B(d)=\binom d2-(d-1)_+$, válida también para $d=0,1,2$,
$$
 Z(A)/n=s_A^2/2-w_A+O(N^2/n+n^{-u}).
$$
El error es $o(\alpha^3)$ porque $2v=1-3/300$ y el recuento de primos ahorra dos logaritmos al cuadrar. Si $d\ge1$, una vez fijado cualquier primero, las parejas de las otras $d-1$ etiquetas cuentan exactamente las ternas incidentes a él.

Para fijar el sentido de (13) cotejé [B-171, §§1–4 y 7](../../packets/ofertas_fijas/informe.md), su [alcance](../../packets/ofertas_fijas/alcance.md) y el [dictamen](../listas_fijas/dictamen.md). La transferencia allí admitida necesita $N^2/n=o(\alpha^3)$, que acabamos de comprobar. Para un perfil libre de $P$ conserva, mediante una misma traslación, una parte ofrecida con $s_A=(1+o(1))\alpha s_P$ y $Z(A)\ge\alpha^3(Z(P)-o(n))$. El anclaje es compatible porque, si el primero sobrevive, las parejas de los demás supervivientes caben en $B$ del nuevo grado. Si se pierde, ninguna de las ternas anotadas allí se cobra. El error delicado de la criba para las ternas es $O(\sqrt n N\alpha^{3/2})=o(n\alpha^3)$, por Cauchy y la cota cuadrática $O(\alpha^3)$ por pareja en B-171, §3. La ley auxiliar de su §6 y las leyes de menús aleatorios de [B-162](../../packets/marcas_exactas/ley.md) no intervienen.

Con $s=\log(99/74)$, la serie de $\log((1+z)/(1-z))$ para $z=25/173$ da $0{,}291<s<0{,}3$. Si para cada tamaño grande existiera una familia de menús de $\lfloor\alpha p\rfloor$ clases que satisficiese (13) para **toda** parte y **toda** elección de masa $\le 3\alpha/10$, esta transferencia al perfil libre minimizante daría $\liminf w_*\ge s^2/2-1/d_0$. Para $24$ y $49$ las cotas superan respectivamente $0{,}0006738$ y $0{,}0219323$. Una cobertura a corte fijo $c<u$ impondría $w_*\le -1-\log c+o(1)$ por capacidad. Por monotonía eso da las implicaciones de §1, pues $\sum_{j=0}^{10}(1{,}0219323)^j/j!>10000/3599$. La clase se elige una sola vez por primo y la parte producida por la transferencia podría necesitar muchos centros.

## 2. Reconstrucción de (3) y (4)

En un bloque escribo $F_i=\sum_{p\in S_i}\chi(p)$, $U=\sum_{k\in J}\chi(k)$ y $K=n/(P_1P_2)$. Los tamaños de bloque $P_i,R$ están entre $n^u/2$ y $Q$, y $X=\max(P_1,P_2,R)$. Por tanto $n^{1-2v}\le K\le 4n^{1-2u}$ y $1-2u<u$. Para $n$ grande, todos los $k$ admitidos son unidades módulo cada $r\in V$. También lo son $p,q,z_r$ por las hipótesis de disjunción y de residuo no nulo.

La ortogonalidad de caracteres de las unidades da una contribución principal **exacta** $m_1m_2|J|\sum_{r\in V}1/(r-1)$, también si se solapan $S_1,S_2$. La diagonal cuenta cuando está presente. El resto es la integral de $F_1F_2 U\overline{\chi(z_r)}$ para la medida que da peso $1/(r-1)$ a cada carácter no principal módulo $r$. Los signos de $k$ están incluidos en $U$. Si uno de los tres conjuntos de factores o $V$ es vacío la cuenta es cero. Con $k=0$ o $r=p$ en la lista de factores el principal indicado sobraría en esos términos. Esas variantes no se usan.

Para verificar (4), sean $C_b$ las sumas de coeficientes en los residuos módulo $r$, $\mu_*$ la media en las unidades y $\mu$ la de los $r$ residuos. Para $F(t)=\sum_l a_l e(lt)$, $e(t)=\exp(2\pi i t)$, la comparación correcta incluso con múltiplos de $r$ es
$$
 \frac1{r-1}\sum_{\chi\ne1}\left|\sum_l a_l\chi(l)\right|^2
 =\sum_{b\ne0}|C_b-\mu_*|^2
 \le\sum_b|C_b-\mu|^2
 =\frac1r\sum_{b=1}^{r-1}|F(b/r)|^2 .
$$
La desigualdad usa la propiedad minimizante de la media. Las fracciones tienen distancia circular al menos $1/(4R^2)$, también dentro de un módulo. Sobre arcos disjuntos de esa longitud, el valor de $|F|^2$ en el centro es a lo sumo su promedio más la integral de $2|FF'|$. Tras trasladar el soporte de longitud $L$ a frecuencias de módulo $\le L$ sin cambiar $|F|$, Parseval y Cauchy dan la cota conjunta $(4R^2+4\pi L)\sum_l|a_l|^2$ para las muestras aditivas. Dividir por $R$ demuestra (4). Es la comparación de [B-81, §1](../../packets/maximal/informe.md), aquí sin requerir que el soporte entero evite los múltiplos.

Por ortogonalidad sin quitar el principal y a lo sumo $1+2P_i/r$ repeticiones por clase,
$$
 \|F_i\|_2^2\ll \rho X m_i .
$$
En $F_i^2$ hay a lo sumo dos representaciones por producto de primos. En $U^3$ un producto no nulo tiene a lo sumo cuatro patrones de signos y $\prod_{\ell^a\parallel |m|}\binom{a+2}2$ descomposiciones de su módulo. Para todo $\epsilon>0$ los primos suficientemente grandes admiten $\binom{a+2}2\le3^a\le \ell^{\epsilon a}$ y para cada primo menor se absorbe un factor constante. Como $|m|\ll K^3$, el máximo es $n^{o(1)}$. Es el argumento de [B-105, §2](../../packets/intercaladas/informe.md). Con las masas $m_i^2$ y $|J|^3$ de los coeficientes, (4) da
$$
 \|F_i\|_4^4\ll X^2 m_i^2/R,\qquad
 \|U\|_6^6\ll n^{o(1)}R K^3(1+K^3/R^2).
$$
Los productos negativos quedan en un intervalo de longitud $O(K^3)$. Las mismas cotas sirven para pesos complejos de módulo $\le1$ por comparación de los valores absolutos de los coeficientes.

Interpolando,
$$
 \|F_i\|_{12/5}\le\|F_i\|_2^{2/3}\|F_i\|_4^{1/3}
 \ll \rho^{1/3} X^{1/2}R^{-1/12}m_i^{1/2}.
$$
Hölder con $5/12+5/12+1/6=1$ cancela exactamente los factores $R^{-1/6}$ y $R^{1/6}$. Resulta (3) sin normalizar de nuevo la medida, uniforme incluso si se escoge cada $z_r$ después de fijar los otros datos.

## 3. Suma por grupos y pago en el centro

Fijada una partición $A=\bigsqcup G_j$, sea $a_j\in[-2n,2n]\cap\mathbb Z$ con $b_p\equiv a_j\bmod p$ en $G_j$ y $R_j=\{r\in A:b_r\not\equiv a_j\bmod r\}$. Se tiene $R_j\subseteq A\setminus G_j$, inclusión que puede ser estricta. Pongo $s_j=s_{G_j}$, $s'_j=s_{R_j}$. En esta sección $s_A\le 3\alpha/10$.

Para $p<q$ de un grupo y $r\in R_j$, un acierto común satisface $x=a_j+kpq$ y $kpq\equiv b_r-a_j\bmod r$ con $k\ne0$. Parto los dos primeros ejes en intervalos de razón $1+1/\log n$ y el de $r$ en razón dos, dando cada extremo compartido a un único intervalo. En un bloque fino $P_1P_2\le pq\le P_1P_2(1+1/\log n)^2$, de modo que cada extremo de $[(1-a_j)/(pq),(n-a_j)/(pq)]$ se mueve a lo sumo $6K/\log n$ respecto del de referencia. El conjunto común de enteros de la envolvente sin cero tiene tamaño $\le K+12K/\log n+1$ y $|k|\le 3K$ si se usa la envolvente exacta. Esto vale en los extremos $a_j=\pm2n$ y con ambos signos de $k$.

Se incluyen los pares diagonales para mayorar la cuenta **antes** de aplicar (3). Como $K\ge n^{0{,}01}$ y $1/(r-1)=(1+o(1))/r$ uniformemente, al sumar el principal y dividir por dos por los órdenes resulta a lo sumo $(1+o(1))n\sum_j s_j^2s'_j/2$. El error relativo aquí cuesta $o(n\alpha^3)$ pues $\sum_j s_j^2s'_j\le s_A^3$.

Para cada bloque del tercer eje $|R_j\cap[R,2R]|\le 2R s_A\ll\alpha R$. Aunque los $R_j$ se solapen, en los otros ejes
$$
 \sum_j\sqrt{m_{1,j}m_{2,j}}\le
 \sqrt{\sum_j m_{1,j}\sum_j m_{2,j}}\ll \alpha\sqrt{P_1P_2}
$$
por disjunción de los $G_j$. El factor $X(1+K^3/R^2)^{1/6}$ es a lo sumo $X+X\sqrt K/R^{1/3}$. El segundo sumando tiene exponente $\le2v/3+1/2-u=0{,}46$ si $X=R$, y $\le1/2+(v-u)/2-u/3=527/1200<0{,}44$ si $X=P_i$. El número de bloques es polilogarítmico. Así el error agregado es
$$
 \ll n^{1/2+v+o(1)}\alpha^{5/3}
 =n^{99/100-1/1800+o(1)} .
$$
Esto prueba (2) sin factor por el número de centros.

Fuera de $a_j$, un tercer acierto con los dos de $G_j$ debe pertenecer a $R_j$, pues el entero no nulo $x-a_j$ tiene módulo $\le3n<pqr$. En $x=a_j\in I$, de las dos etiquetas posteriores de una terna anclada con al menos dos del grupo, al menos una está en ese grupo. Hay a lo sumo $|G_j|\,|A|$ parejas posteriores de esa forma, incluso si el primero pertenece a otro grupo. Esto suma $\le|A|^2\le(3\alpha Q/10)^2=o(n\alpha^3)$, aun con centros duplicados. Con $s'_j\le s_A-s_j$,
$$
 \frac n2\sum_j s_j^2s'_j\le\frac n2\sum_j s_j\frac{s_A^2}4
 =ns_A^3/8.
$$
Queda (5). En escala $n\alpha^3$ el coeficiente máximo es $27/8000<1/49<1/24$. Con dos grupos toda terna repite un grupo. Con más grupos, un fallo de (13) requeriría más de $(1/d_0-27/8000-o(1))n\alpha^3$ ternas ancladas con tres grupos distintos. Para la lista inicial agrupar por representantes iguales funciona. En listas rotadas la igualdad de las coordenadas internas por sí sola no implica un centro común para los residuos reales.


## 4. Reconstrucción de la cola (6)

Supongo solo $s_A\le\rho$, con $\rho\in\{\alpha,1\}$. En un bloque $[Y,2Y]$ con $M\le2\rho Y$ etiquetas, tomo $m$ posiciones distintas donde el conjunto local $S_x$ de aciertos tiene cardinal entre $d$ y $2d$ con $d\ge4$. Si $m=0$ no hay nada que estimar. Si $m>0$ entonces $M\ge4$. Sean $\ell_{pq}$ los números de estas posiciones por pareja no ordenada y $S=\sum_{p<q}\ell_{pq}$. Se cumple $3md^2/8\le S\le 2md^2$.

Para cada $x$ fijo aplico (3) con $P_1=P_2=R=Y$, $S_1=S_2=S_x$, $V$ las etiquetas del bloque ausentes en $x$, $z_r=b_r-x\bmod r$ y $J=\{k:0<|k|\le K=n/Y^2\}$. La cuenta ordenada está acotada por
$$
 \ll K\rho d^2+n^{1/2+o(1)}\rho^{2/3}d(1+n^3/Y^8)^{1/6}.
$$
Aquí el principal usa $|J|\le2K$ y $\sum_V1/(r-1)\ll\rho$. Si $V$ es vacío no hay otro punto de grado $\ge4$ que comparta una pareja con $x$.

Para cada $y\ne x$ de las posiciones consideradas que comparte $p,q$ con $x$, la unicidad triple impone $S_y\cap S_x=\{p,q\}$. El entero $k=(y-x)/(pq)$ pertenece a $J$. Cada uno de al menos $d-2$ terceros primos de $S_y$ está en $V$ y resuelve la congruencia. Dados $x,p,q,k$ se recupera $y$, por lo que estos cobros con un solo orden de $p,q$ son distintos. La suma sobre $x$ es al menos
$$
 (d-2)\sum_{p<q}\ell_{pq}(\ell_{pq}-1)
 \ge(d-2)\left(\frac{S^2}{\binom M2}-S\right)
 \ge \frac9{64}\frac{m^2d^5}{M^2}-2md^3.
$$
La última cota estima por separado el término positivo y el sustraído. Admite multiplicidades cero o uno y también $m=1$. Al comparar y multiplicar por $M^2/(md^3)$ se obtiene (7),
$$
 md^2\ll M^2+\frac{n\rho^3}d+
 \frac{n^{1/2+o(1)}\rho^{8/3}Y^2(1+n^3/Y^8)^{1/6}}{d^2}.
$$

Partiendo en $O(\log n)$ bloques disjuntos, cada punto de grado global $\ge n^{0{,}246}$ se asigna a un bloque de grado máximo. El cuadrado de su grado global es a lo sumo $O(\log^2 n)$ veces el del bloque. En los intervalos diádicos locales basta $d\ge n^{0{,}246-o(1)}$ y se suman solo $O(\log^2 n)$ combinaciones de bloque y grado. Con $Y^2(1+n^3/Y^8)^{1/6}\le Y^2+n^{1/2}Y^{2/3}\ll n^{0{,}99}$, quedan los exponentes siguientes, salvo $o(1)$.

| Masa máxima | $M^2$ | Principal | Error | Objetivo | Margen menor |
|---|---:|---:|---:|---:|---:|
| $1$ | $0{,}99$ | $0{,}754$ | $0{,}998$ | $1$ | $1/500$ |
| $\alpha$ | $0{,}99-2/300$ | $0{,}744$ | $0{,}998-8/900$ | $0{,}99$ | $1/1125$ |

Así (6) es uniforme en las clases y se aplica a la banda entera porque $s_P<1$ eventualmente. La comparación de [centros, §4](../../packets/contraV/centros/centros.md) es correcta. Cauchy sobre etiquetas y el solape $\le2$ dan $(\sum_x |S_x|)^2\le M(\sum_x |S_x|+2m^2)$. Para absorber basta $d^2\ge 4M$. En masa $\alpha$ este argumento sencillo ya funciona a $0{,}246$, pues $(v-1/300)/2<0{,}246$. En la banda libre su exponente de referencia es $v/2=0{,}2475$.

## 5. Dos refuerzos del revisor, pendientes de otra revisión

Las pruebas anteriores se sostienen sin estos refuerzos. El primero usa la idea de comparar productos por sus divisores primos, presente en [centros, §5](../../packets/contraV/centros/centros.md), aplicada a retornos con igual multiplicador. El segundo usa los centros racionales de ese mismo antecedente y las normas de §2 de esta lectura.

### 5.1. Cola por coincidencias del tercer primo y del multiplicador

**Propuesta.** Para $s_A\le\rho\in\{\alpha,1\}$, $\lambda=\min(\rho,1/\log n)$ y $H\ge n^{1/5}$ se tiene uniformemente
$$
 \sum_{x\in I,\ D(x)\ge H} B(D(x))
 \ll \lambda^2Q^2+\frac{\lambda^3 nQ}{H^3}
             +\frac{\lambda^{5/2}\sqrt n\,Q^{3/2}}H .
 \tag{R1}
$$
En particular, para obtener $o(n\rho^3)$ basta $H(\log n)^{5/2}/n^{97/400}\to\infty$ con $\rho=1$, o $H/n^{293/1200}\to\infty$ con $\rho=\alpha$. En el primer caso se admite $H=n^{0{,}2425}$. En el segundo se admite, por ejemplo, $H=n^{0{,}2442}$.

**Prueba local sin criba.** En un bloque como en §4 ahora tomo cualquier conjunto de posiciones $E$ con $d_x=|S_x|\ge h\ge4$, sin extremo superior. Pongo $K=n/Y^2$, $e_x=\binom{d_x}2$ y $S=\sum_{x\in E}e_x$. Si $E$ es vacío la cota es inmediata. En otro caso, para $x\in E$ y cada etiqueta $r$ del bloque ausente en $x$, sea $f_x(r,k)$ el número de parejas no ordenadas $p<q$ de $S_x$ tales que
$$
 0<|k|\le K,\qquad y=x+kpq\in E,\qquad r\in S_y .
$$
Sea $F_x=\sum_{r,k} f_x(r,k)$. Si dos parejas distintas figuran con el mismo $r,k$, el primo $r$ divide $pq-p'q'$ porque $k$ es unidad. El entero es no nulo por factorización única y de módulo $\le3Y^2<Y^3$. Tiene a lo sumo dos divisores primos del bloque. Fijada la primera pareja y $r$, el $k$ está determinado módulo $r$ por $kpq\equiv b_r-x$ y es único porque $2K<Y$ eventualmente. Se deduce
$$
 \sum_{r,k} f_x(r,k)(f_x(r,k)-1)\le 2e_x(e_x-1).
$$
Hay a lo sumo $2MK$ índices $(r,k)$. Separar la diagonal **efectivamente contada** y aplicar Cauchy da
$$
 F_x^2\le 2MK\big(F_x+2e_x(e_x-1)\big),\qquad
 F_x\le 2MK+2\sqrt{MK}\,e_x .
$$
Para la segunda desigualdad basta resolver la cuadrática o usar que $t^2\le at+b$ implica $t\le a+\sqrt b$ para $a,b,t\ge0$. Del recuento inferior de §4 con $h$ en lugar de $d$ y de $|E|\le 2S/(h(h-1))$,
$$
 (h-2)\left(S^2/\binom M2-S\right)\le\sum_x F_x
 \le \left(\frac{4MK}{h(h-1)}+2\sqrt{MK}\right)S .
$$
Dividiendo cuando $S>0$,
$$
 S\le\binom M2\left(1+\frac{4MK/(h(h-1))+2\sqrt{MK}}{h-2}\right)
 \ll M^2+\frac{M^3K}{h^3}+\frac{M^{5/2}\sqrt K}{h}.
 \tag{R2}
$$

**Suma global.** Tomo los bloques $(Y,2Y]$ con $Y=Q/2^j$, $j\ge1$, truncados al intersectar la banda. Tienen $M\ll\lambda Y$ por masa y $\pi(2Y)\ll Y/\log n$. Elijo pesos $w_Y=c(Y/Q)^{1/8}$ con una constante absoluta $c>0$ tal que $\sum_Y w_Y\le1$. Cada posición de grado $\ge H$ se asigna a un bloque donde $d_x\ge w_Y D(x)$. Allí $h=w_Y H\ge4$ eventualmente, pues $Y\ge n^u/2$ y $1/5-(v-u)/8>0$. Su $B(D(x))$ es $\ll w_Y^{-2} e_x$. Aplico (R2) a las posiciones asignadas a ese bloque y sumo. Tras extraer las tres cantidades de (R1), los factores restantes son series geométricas de razones $2^{-(2-2/8)}$, $2^{-(1-5/8)}$ y $2^{-(3/2-3/8)}$. Esto prueba (R1).

Al dividir por $n\rho^3$ los dos primeros términos tienden a cero en ambos casos porque $2v-1+1/300<0$ y $Q/H^3\le n^{v-3/5}$. El último exige que $(\lambda^{5/2}/\rho^3)n^{(3v-1)/2}/H$ tienda a cero, lo que da los umbrales anunciados. No se afirma el extremo exacto $H=n^{293/1200}$ para masa $\alpha$.

**Prueba de frontera.** Con $n=65536$, $Y=127$ y $x=1$ doy clase $x$ a $233,241,137,167$ y clase $x+233\cdot241$ a $127,131$. Las posiciones $x$, $x+233\cdot241$ y $x+137\cdot167$ están en $I$ con grado cuatro. La identidad
$$
 233\cdot241-137\cdot167=2\cdot127\cdot131
$$
da dos módulos admisibles para las mismas parejas y $k=1$. La afirmación con un solo divisor en el argumento previo a (R2) sería falsa. También se ensaya $x=n$, $k=-1$.

### 5.2. Dos centros racionales de denominador pequeño

**Propuesta.** En (2) y (5) se puede permitir cualquier partición en centros $a_j/e_j$ reducidos con $1\le e_j\le n^\eta$, $|a_j|\le2ne_j$ y $0\le\eta<1/900$ fijo. La clase de un primo de $G_j$ cumple $e_j b_p\equiv a_j\bmod p$ y $R_j$ se define por la desigualdad modular correspondiente. Con dos de esos centros vale de nuevo el tope de (13) con $49$ para dichos perfiles.

**Prueba.** Fijado un grupo omito el índice $j$. El entero $ex-a=kpq$ impone simultáneamente
$$
 kpq\equiv -a\pmod e,\qquad kpq\equiv e b_r-a\pmod r.
$$
Para $e=1$ ya está probado. En otro caso $-a$ es unidad módulo $e$, y todos los primos de la banda exceden $e$. Tomo los bloques de §3 y la envolvente para $(e-a)/(pq)\le k\le(en-a)/(pq)$. Quito cero. Su longitud es $\le eK+O(eK/\log n)$ y $|k|\le 3eK<r$ eventualmente, pues $1-2u+\eta<u$. Para cada pareja queda a lo sumo $K+O(K/\log n+1)$ en la única clase de $k$ módulo $e$. Por ello la contribución del carácter principal de $r$, manteniendo el filtro módulo $e$, tiene el mismo mayorante que en §3.

En el resto desarrollo el primer filtro en caracteres $\psi$ de las unidades módulo $e$, extendidos por cero. Es el promedio uniforme de $\overline{\psi(-a)}\psi(k)\psi(p)\psi(q)$. La ortogonalidad vale para $e$ compuesto porque las traslaciones del grupo finito de unidades son unitarias y conmutan. Una base propia común, normalizada en la identidad, da sus caracteres. Para cada $\psi$ fijo, los tres factores tienen pesos de módulo $\le1$ comunes a todos los $r$. Se aplica la prueba de (3) con $eK$ en lugar de $K$ en los factores de $J$. Promediar en $\psi$ no añade un factor por su número. En el factor secundario $X\sqrt{eK}/R^{1/3}$ el exponente es a lo sumo $0{,}46+\eta/2<v$. La suma de los errores queda
$$
 \ll n^{99/100-1/1800+\eta/2+o(1)}=o(n\alpha^3).
$$
Fuera del centro, $0<|ex-a|\le3en<pqr$, lo que justifica $r\in R_j$. El caso de igualdad $ex=a$ solo existe con $e=1$ y ya se pagó en §3.

**Un perfil que distingue los alcances.** En las listas iniciales, para cada $t=0,\ldots,n-1$ considero la clase $t+2^{-1}$ módulo cada primo de $(n^{0{,}4},Q]$. Al promediar en $t$ la masa de los primos donde se ofrece esa clase es $(\log(v/0{,}4)+o(1))\alpha$. En efecto, por primo la proporción es $\alpha+O(1/p+p/n)$ uniformemente, de error $o(\alpha)$. Para algún $t$ se puede tomar una parte de masa entre $0{,}05\alpha$ y $0{,}06\alpha$ por suma sucesiva de términos $o(\alpha)$. En $(n^u,n^{0{,}4}]$ tomo otra parte de masa en ese intervalo, posible por Mertens, de clase cero. Los dos centros son $t+1/2$ y $0$. Ningún entero $|z|\le2n$ sirve a más de dos etiquetas de la parte superior, pues cada una dividiría $2z-2t-1\ne0$, de módulo $\le6n+1$. Esa parte tiene al menos $0{,}05\alpha n^{0{,}4}$ etiquetas. Dos centros enteros del rango original no bastan para representarla.


## 6. Versiones y comprobaciones

Reserva `B-176:reviewer` para `lectura_doscentros`, clave `f7c6c1db17f8e9432f50b1c64cfa6ee32942449692e875aea709ce2ca9e89453`. Base `0c9b8df91272be82f139c06bbbda5b5c56f11f8f`, cabeza de trabajo `55b9e36a702db9bebd48fd4d5924d50fdea5c28a` en `r20/lectura_doscentros`, estado, prioridad y catálogo `24/6/42`, sin remoto. La diferencia de la base a la cabeza es la reserva en el catálogo. El autor `listas_intervalo` produjo el informe y su control en `21/6/33`. Comprobé los SHA-256 de su relevo y de la ficha. Cotejé los trece ficheros de la tabla byte a byte en la copia, base, cabeza y `main` en `42f32a2be4a11a56b27cb9e6d7468217ca1f5a21` (`25/6/43`). Coinciden. El cambio de estado en ese cotejo se refiere a B-172.

| Ruta en `research/` | SHA-256 |
|---|---|
| `packets/listas_intervalo/informe.md` | `1bf6ffa6246bd25d9efb473415b98baacd29466a03309ea325270e04a62c7224` |
| `packets/listas_intervalo/verificar.py` | `7ccb85e28c41c6b2b776d9eed3d950ce704721764c038982e372b8566f0e085a` |
| `packets/ofertas_fijas/informe.md` | `aa341f9e54b10aefa3317aa7ae920a99c8ca25916202732a0789234c2e9f5515` |
| `packets/ofertas_fijas/alcance.md` | `dc963807d497517b4554f7a0cfa4cae27245a48ae755608268836ce682d7efd0` |
| `packets/ofertas_fijas/verificar.py` | `9e67a38d6174b417e81538eebd4380cdbadd273e1b126caf05b144369be58203` |
| `reviews/listas_fijas/dictamen.md` | `0620820b97c35c60d2c5e60f1b4ac8b51b97fb3f528c7609151e60a4480fffb3` |
| `packets/poisson_minimo/informe.md` | `9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c` |
| `packets/marcas_exactas/ley.md` | `93a8a4da7c1987ad51e3f64f160e8926fde1e4829fd73d5e02d1bf54915abcc6` |
| `reviews/ley_grado/informe.md` | `d0dcbe32decdc536386834a63f7f60c7b88d40d74b1175cdb192f12181aec2a1` |
| `packets/adversaria/informe.md` | `ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1` |
| `packets/maximal/informe.md` | `a18033d7d5b6292f8d5c969b20d5cb985ddc330b5e5860bfc5fc2d2822c0bef6` |
| `packets/intercaladas/informe.md` | `a2a504565bb635d79c5ff7870f02b07519c32a4fb616e2db93857a2c9f0a5529` |
| `packets/contraV/centros/centros.md` | `5335f5cf661c10e467efb6efb1d363cc36b34cfdbbe7f2e8a9f49abe57f35fe1` |

La lectura de los antecedentes se centró en las secciones citadas. La consulta del diario, mapa e intentos fue parcial. El examen matemático de los controles de autor se limitó a los pasos pertinentes, aunque los ejecuté enteros. No ejecuté Lean. El trabajo consiste en una revisión escrita y un contraste finito.

Con Python 3.12.14 ejecuté desde la raíz de la copia los siguientes comandos. Los seis primeros se repitieron también con `-B -O`.

~~~sh
python3 -B research/reviews/doscentros/control.py
python3 -B research/reviews/doscentros/control.py --self-test
python3 -B research/packets/listas_intervalo/verificar.py
python3 -B research/packets/listas_intervalo/verificar.py --self-test
python3 -B research/packets/ofertas_fijas/verificar.py
python3 -B research/packets/ofertas_fijas/verificar.py --self-test
python3 -B tools/verification/packet_gate.py lint-verifier research/reviews/doscentros/control.py --strict-warnings
git diff --check
python3 -B tools/check_public.py
~~~

Resultados de los seis primeros, idénticos con optimización. Código 0 en cada control normal y 10 en cada fallo provocado.

~~~text
CONTROL_OK ancladas=36 cúbicas=120 vértices=8 perfiles=16384 primeros=58080 saltos=6336 inversiones=3680 envolventes=28 vacíos=62 retornos=6036 subconjuntos=645 dobles=2 filtros=12006
VIOLATION: tope con d₀=49 en el centro 1 120
CONTROL_OK márgenes=6 perfiles=645 mixtas=1332 ancladas=2975 caracteres=128 retornos=9 vecindades=195 retenciones=512 orientaciones=128 traslaciones=4563 cribas=126 cuartas=9204 recíprocos=6 modos=62 núcleos=12 factorizaciones=13440
VIOLATION: tercer acierto fuera del centro [2109]
CONTROL_OK máscaras=16383 ternas=95 interiores=50 traslaciones=4520 discrepancias=1008 renovaciones=1142
VIOLATION: independencia de tres éxitos 0
~~~

SHA-256 del [control independiente](control.py) `c393b079db704b914f72ad0037791d4015275a91555e80d59c630e2f05e61a25`. Salida normal `d7aa8b426634561cbf7353ec68cae20d8ff4c086820475ed946db503862b0aff` y salida adversa `56299ebde77857a3e6739ce02b62e14e2e0bdf4944437cef68f88197f793d0ec`. El análisis estático dio `PASS` sin errores ni avisos. Pasó el control de diferencias. Para los dos ficheros nuevos comprobé además el espacio final de cada línea y el salto de línea final. El control público de la copia dio `1713 archivos, 330 módulos, 161 lemas y objetivos, 41 investigaciones y 6 reservas. Control local OK.`

### Qué se intentó refutar

* Para $n=4096$ y seis primos se recorren las cuatro asignaciones por primo (omitir o elegir uno de tres grupos) en cuatro familias de centros. Hay centros repetidos, congruencias parciales y los extremos $-2n,2n$. Se comparan las progresiones generadas directamente con el cálculo del salto por congruencia. En cada posición se prueban todos los primeros posibles. Con las diez etiquetas de la banda en la clase $1$ hay $36$ ternas ancladas y $120$ ternas totales. La prueba adversa sustituye la primera cuenta por la segunda y rompe el tope con $49$.
* Para $r=13,17,19$ se calculan los caracteres como polinomios en una raíz primitiva de orden $r-1$. Se reduce por el polinomio ciclotómico, sin redondeo, y se prueban inversión para cada $z_r\ne0$, momentos, signos, diagonal, conjuntos solapados y lista $J$ vacía. Para (4) se añaden ceros y múltiplos de los módulos. Se comprueba Hölder tras elevar a la duodécima potencia y permitir el peor residuo por módulo. Son pruebas locales de las identidades, independientes del régimen asintótico.
* En $n=16384,65536$ se reconstruyen los retornos de posiciones de grado al menos cuatro en todos los subconjuntos de las muestras, con casos vacíos y un solo sitio, así como las colisiones de (R2). Los filtros racionales se verifican por ortogonalidad con denominadores hasta $12$, incluidos grupos de unidades no cíclicos. Este último ensayo comprueba las identidades modulares. No exige el umbral asintótico $e\le n^\eta$ en los ejemplos.

## 7. Límite y siguiente ensayo

La diferencia entre las dos cuentas de ternas es también asintótica. Como señala §8 del autor, en $(n^{0{,}49},Q]$ hay por Mertens suficientes primos para escoger $\lfloor\alpha n^{0{,}49}/10\rfloor$ con clase $1$ ofrecida. La masa es $\le0{,}1\alpha$. Solo en $1$ puede haber al menos tres aciertos. Allí el cubo del grado tiene orden $n^{1{,}46}$, mientras que $B$ tiene orden $n^{2(0{,}49-1/300)}=o(n^{0{,}99})$.

El primer obstáculo a extender (2) aparece ya para tres representantes distintos. Por ejemplo, $3887$ acierta $0,1,2$ en $23,29,37$ respectivamente. Con dos centros distintos para la pareja de partida, el desplazamiento es $a_i+p((a_j-a_i)p^{-1}\bmod q)$. Depende de ambos primos. Falta la separación en tres factores que permitió (3). Este ejemplo solo distingue el mecanismo de las dos cuentas.

**Siguiente ensayo.** Verificar (R1) y (R2) independientemente, en particular que se cobra la diagonal real $F_x$ y que $k$ es único al fijar $r$ y una pareja. Para el objetivo original queda medir las ternas ancladas de tres grupos distintos por debajo de la cola, aun en las listas iniciales. La escala que habría que comparar con su masa es $(1/d_0-27/8000)n\alpha^3$, con margen estricto si se usa (5).
