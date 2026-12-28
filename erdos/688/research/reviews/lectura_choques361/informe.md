# B-361 · Dictamen independiente sobre los choques en un grupo

Codex, `lectura_choques361`, lote 274, 28 de diciembre de 2026 UTC. Revisión matemática escrita del trabajo de Codex `choques_comunes`, lote 267. He cotejado el [informe](../../packets/choques_comunes/informe.md) íntegro, incluidos §§1–8, (1)–(19), (17a), (18a)–(18c), y el [programa](../../packets/choques_comunes/verificar.py). He reconstruido también el [anexo A de la lectura de B-355](../lectura_cuatro355/informe.md#anexo-del-lector). Fuentes exactas, lecturas auxiliares y ensayos en §9.

**Dictamen favorable en los dominios escritos.** Se sostienen la obstrucción cuantitativa, las podas simultáneas, la condición necesaria de divergencia, la mayoración de Fourier y el ejemplo de alta multiplicidad. La obstrucción requiere comparar **los mismos grupos** con las mismas casillas baratas. La casilla del ejemplo admite desigualdades estrictas en los dos cortes. Por sí sola queda muy lejos de proporcionar la masa lineal necesaria. El margen fijo en $1/e$ continúa abierto. Doy en un anexo separado una variante de la prueba de suficiencia de Fourier. Es trabajo nuevo del lector y queda sin revisión independiente.

**Ensayo de falsación.** Busqué tres posibles pérdidas que anularían el ahorro. Una marca retirada podría costar tantas veces como la riqueza de una casilla. Las ventanas por salida podrían costar tantas veces como salidas. En una recta entera módulo $s$ la suma por primos podría perder la separación de las abscisas. Verifico respectivamente la inyección de §4, el orden de los máximos de §5 y el argumento por divisores de §6. Otra prueba fue reconstruir una compra y un rechazo en dos filas de la banda real, cambiando también los dos orígenes. Para aceptar el argumento exigí seguir cada pérdida hasta su efecto en (7), identificar qué obliga realmente (9) y comprobar por separado el paso a $1/e$.

## 1. Parámetros, cupos y cortes de §§1 y 2.1

Uso la notación de la fuente. En $[1,n]\cap\mathbb Z$ hay una clase $X_w$ por primo con representante $1\le z_w\le w$, **el mismo entre filas**. Los intervalos de primos son abiertos a la izquierda y cerrados a la derecha. Se fijan
\[
(u,v,a,b)=(0.3679,0.3682,0.583,0.590),\quad
P=(n^u,n^v],\quad M_p=1+\lfloor(n-z_p)/p\rfloor,\quad F_p=(M_p^a,M_p^b].
\]
Con $\ell=a(1-v)=0.3683394,\ h=b(1-u)=0.372939$ se tiene eventualmente
$F_p\subset R_0=(n^\ell/2,2n^h]$, disjunto de $P$ y por encima de él. Uso $s_I=\sum_{q\in I}1/q$. La fórmula uniforme de B-350 §1 para $s_{(x^\alpha,x^\beta]}$ resulta por suma parcial de $\sum_{p\le x}\log(p)/p=\log x+O(1)$, obtenida allí de $\log(\lfloor x\rfloor!)$, las potencias de primos y las cotas elementales de Chebyshev. Los exponentes están en compactos positivos. Las constantes en los extremos y el $O(1)$ de $M_p=n/p+O(1)$ solo modifican en $o(1)$ las sumas recíprocas.

Para $e=(p,r)$ con $p\in P,\ r\in F_p$, los sitios son $z_e+iN_e$ en el intervalo, $N_e=pr$, $z_e$ el primero. En los $M_p$ índices de la fila hay una clase módulo $r$, de longitud $L_e$ que difiere en menos de uno de $K_e=M_p/r$. Con $3u>1$ una etiqueta $s\in F_p\setminus\{r\}$ da a lo sumo un sitio. Primero se retiran los sitios $H$ de grado $>n^{0.190}$ en todo $R_0$. Se cuentan las marcas $\mathcal T_e$ restantes por etiqueta con su sitio, dando $m_e$. En bloques $P_1<p\le2P_1,\ R_1<r\le2R_1$, con $K=\lceil n/(P_1R_1)\rceil$, se usa
\[
 B^2=C_1 K(n/P_1)^b/\log n,\qquad ZK_e<m_e\le C_2 B .
\]
Es (1) con $Z\ge1$ fijo y $C_1,C_2$ suficientemente grandes de B-350. El valor de $m_e$ queda fijado antes de cualquier selección de marcas. Se usa sin recalcular al restringir las etiquetas, escoger representantes, votar o podar. De $M_p^{1-b}\le K_e$ y $r\gg n^\ell$ salen los exponentes $\kappa_-=0.259038,\ \kappa_+=0.2637606$ de (2). Sumando $M_ps_{F_p}$ sale $\sum_e K_e=O(n)$. Para $B$ el exponente superior es $(1-u)(1+b-a)/2=0.31826235$ usando $R_1\gg(n/P_1)^a$. La cota inferior $B\gg n^{0.3136002}/\sqrt{\log n}$ también da $K_e=o(B)$.

### La compra y las primeras

Sea $\epsilon=1/16$, $U_p=X_p\cap\bigcup_{q\in F_p}X_q$ y $\mathcal U=\sum_p|U_p|/n$. Se compra en orden creciente cuando los comprados cubren a lo sumo $\epsilon K_e$ sitios distintos. Quedan $\ge(1-\epsilon)K_e-1\ge K_e/2$ nuevos, de donde (5). En una consulta rechazada $(p,q)$ se toman $\lfloor\epsilon\Lambda_{pq}\rfloor$ sitios distintos, $\Lambda_{pq}=M_p/q$, un auxiliar comprado $r<q$ por sitio. Este cupo se paga **una vez en total**. El auxiliar dado tiene una sola salida en esa consulta. Dos etiquetas distintas en una misma progresión pueden marcar el mismo sitio. La prueba permite ese empate.

Tras quitar las consultas que tocan $H$ y descartar las marcas cuyos testigos incumplen (1), llamo $S_e$ a las primeras restantes con testigo $e$. Para $\ell<t\le h$ fijo se miran las primeras resultantes con $q\le n^t$. Se mantiene la selección completa anterior. Por particiones fijas en $\log p/\log n$ y suma recíproca en $F_p$,
\[
 n^{-1}\sum_{p,q\le n^t}\Lambda_{pq}=T(t)+o(1),\qquad
 T(t)=\int_u^v \left(\log\frac{\min(b,t/(1-z))}{a}\right)_+\frac{dz}{z}.
\]
En la suma $p\in P,\ q\in F_p$. El integrando es continuo incluso al vaciarse la franja y es positivo cerca de $v$. Los pisos cuestan $O(n^{v+h})=o(n)$. Se pierden a lo sumo $2\epsilon n\mathcal U$ por compras y $2Zn\mathcal U$ por el corte bajo usando (5).

Para la pérdida por **consultas enteras** que tocan $H$, escribo $D_H$ para la suma de grados allí. Dos sitios distintos comparten a lo sumo dos primos, de modo que $D_H^2/|R_0|\le D_H+2|H|^2$. Como $|H|\le n^{-0.190}D_H$ y $h<0.380$, se sigue $D_H\le2|R_0|$ eventualmente. Las filas con al menos dos centros suman masa normalizada $O(n^{2(h-0.190)-u})=o(1)$. En las filas con uno los visitantes por él son disjuntos fuera de él pues $qq'>M_p$. Sus longitudes suman a lo sumo $|U_p|+O(|F_p|)$. Esta retirada añade $\epsilon n\mathcal U+o(n)$.

### La cola de B-350 y las ventanas

Volví a la prueba de B-350 §3 y §6.5 con clases verdaderas. No se precisa un sorteo, una hipótesis de ofertas ni una media sobre los orígenes. En un bloque los puntos $(pr,z_e)$ son distintos y cada marca da la recta $Y+iX=z_s$ módulo $s$ entre a lo sumo $B^2$ etiquetas $(s,i)$. Repaso los pasos que hacen uniforme la cola.

* A grado $l$ hay $J=\binom{l+2}2$ monomios y salto máximo $D_0=l+1$. Sobre un factor primitivo irreducible racional de grado $d\le l$ se restan $\binom{l-d+2}2$ y el salto es $d$. Una base de $J$ filas de evaluación da un menor entero con $\log_n|\Delta|=O(lJ)$. Salvo las rectas que dividen la reducción del factor, multiplicar por la forma lineal es inyectivo en el cociente homogéneo. Adaptando una base módulo $s$ a sus potencias y levantándola, $c$ filas en la recta aportan $\sum_{i<c}\lfloor i/D_0\rfloor\ge c^2/(2D_0)-c/2$ de valoración a cada menor de esas filas. Los grupos de filas de un mismo $s$ son disjuntos. Laplace suma las valoraciones, incluso usando una base distinta por recta. Por Cauchy y $D_0/J\le2/l$ la media restante es $O(B+B^2/l)$.
* Con más de $32d^2$ puntos el factor tiene altura $n^{O(d)}$ por cajones a grado $32d$ y paso a factores como en §6 de esta lectura. En un factor no lineal, fuera de $O(d^2)$ puntos, el entero $\mathcal K=G_Y^2G_{XX}-2G_XG_YG_{XY}+G_X^2G_{YY}$ es no nulo. De dividirlo $G$, una gráfica regular por un punto racional sería una recta con tangente racional, imposible. Una recta modular contenida fuerza $s\mid\mathcal K$ por derivación en su dirección, aun en una singularidad. Cuesta $O(d)$ marcas por punto. En un factor lineal $AX+CY+E$ con al menos dos puntos se usa $s\mid C(z_e+iN_e)+E$ con $s\nmid C$. Son $O(1)$ por índice salvo un posible cero, de coste $\le n^{0.190}$ fuera de $H$. El total $O(K+n^{0.190})$ es $o(B)$.
* Para umbral $T_0\ge C_2 B$ con algún punto por encima, $B^2/T_0\ge K$. Se elige $l=\lceil C_3B^2/T_0\rceil\le B$ con $C_3$ grande y después $C_2$ grande. La media y las excepciones excluyen rango lleno primero en el plano y después en cada factor de la ecuación obtenida, apartando los $O(d^2)$ puntos indicados. Bézout deja a lo sumo $dl$ más por factor y $\sum d\le l$. La cuenta $O(B^4/T_0^2)$ suma $O(B^3)$ marcas en la cola por bloque. Las dos sumas diádicas geométricas dan $O(n^{0.95478705}/(\log n)^{3/2})$.

Para una partición regular en partes de $H_0=\lfloor n^\omega\rfloor$ índices, $\omega=(2-3b)(1-v)=0.145314$, se sustituye $K$ por $H_0$ en $B^2$, dando $B_0^2$. Las rectas cuestan $O(H_0+n^{0.190})=o(B_0)$. Pagando **todas** las partes pesadas resulta $\sum (K/H_0) B_0^3=O((\log n)^2 n^{0.8958261})$. Cualquier ventana de $H_0$ índices toca a lo sumo dos partes ligeras de coste $O(K_e/\sqrt{\log n})$, por $r\le M_p^b$ y la elección de $\omega$. Así se cobra el peor borrado de cada pareja. Con $b_e^*$ el mínimo restante entre las primeras restringidas de $S_e$, queda exactamente (6),
\[
 \sum b_e^*/n\ge\epsilon T(t)-(3\epsilon+2Z)\mathcal U-o(1).
\]

### De la masa al segundo momento

Uso caminos entre dos primeras **propias** de $S_e$ con etiquetas restringidas y distancia de índices $>\lfloor(H_0-1)/2\rfloor$. Cada primera tiene al menos $b_e^*$ llegadas, por inclusión en una ventana y recorte en los extremos. Para la consulta $p,q$, $a_{ys}$ es el peso en la llegada $y$ de etiqueta $s$ sumando $1/K_e$ por camino, $P_{pq}=\sum a_{ys}$ y $\sigma_{pq}=s_{F_p\setminus\{q\}}$ de la banda original. Entonces
\[
 D=n^{-1}\sum P_{pq},\qquad E=n^{-1}\sum_{p,q}\frac{\sigma_{pq}}{\Lambda_{pq}}\sum_s s\sum_{y\ne y'}a_{ys}a_{y's}.
\]
Con (5), Cauchy da $(\sum b_e^*/n)^2\le2\mathcal U D$. Cada llegada propia $(y,s)$ determina el auxiliar por la elección en $p,s$ y luego el camino para $p,q$. Por ello $a_{ys}\le M_p^{b-1}$. Aplicando Cauchy con $1/s$ en la consulta y con $\Lambda_{pq}$ entre consultas, la diagonal cuesta $\ll M_p^{3b-2}P_{pq}$ tras dividir por $\Lambda_{pq}$. Así $D^2\le(T(t)+o(1))(E+O(n^{-\omega}D))$. Los términos distintos requieren auxiliares y salidas distintos. Una llegada en $X_q$ repetiría el sitio de la salida por unicidad, incompatible con la separación. Las compras y los rechazos separan auxiliares de ambas etiquetas. Quedan cuatro sitios y cinco primos como en B-355 (2). Si $\mathcal U\to0$, entonces $D\to\infty$ y
\[
 \liminf \mathcal U^2 E\ge\epsilon^4T(t)^3/4. \tag{7}
\]
Vale igual con una resta $o(1)$ en (6) y una pérdida acotada en $D$. Una cota de $D$ o de $E$ en otro régimen de selección no se transfiere automáticamente.

## 2. Reconstrucción de A.1–A.3 y de (8)–(9)

**A.1.** Una prueba $0\le f(s,a')\le1$ señala al valor uno en $a'=N_e\bmod s$. Su media total es $\mu=\sum_s s^{-1}\sum_{a'} f(s,a')$. Al centrar en cada módulo y dar a cada columna peso $1/s$ queda $\|f^0\|^2\le\mu$. Proyectando $s1_{a'=N_e}-1$ en el espacio común de las centradas, de dimensión real $R$, su norma $\Delta_e$ da la mayoración $\mu+\sqrt\mu\Delta_e$ de (8) por unicidad de la etiqueta. Para cada vector unitario de una base centrada, Parseval da energía uno en frecuencias no nulas $j/s$ separadas circularmente por $S^{-2}$ si $s\le S$. En los arcos disjuntos de esa longitud, el valor central de $|P|^2$ se acota por su media más la integral de $|(|P|^2)'|$. Para frecuencias de $1$ a $N$, esta última suma es $\le 2\|P\|_2\|P'\|_2\le4\pi N\|P\|_2^2$. Dualidad, abscisas distintas $N_e\le N$ y suma en la base dan $\sum_e\Delta_e^2\ll R(S^2+N)$, sin pedir independencia.

Para $J$ curvas racionales de grado fijo $\le d_0$, se asigna un solo sitio verdadero por pareja cubierta. B-355 §6 pasa los factores verticales, los puntos escasos en los demás y los ceros de $\mathcal K$ en no lineales a $O_{d_0}(J)$ horizontales. En los no lineales restantes los menores de evaluación dan altura polinómica por Bézout. En un bloque $T_1/2<K_e\le T_1$ se toman las raíces de las especializaciones **no idénticamente nulas** $G(X,z_s-jX)$ para $|j|\le T_1$. La media total es $\le4.1d_0\log(h/\ell)K_e$ eventualmente. Para $S/2<s\le S$ es $O_{d_0}(K_e/\log n)$ por la cota de primos. El rango por bloque de columnas es $O_{d_0}(J\log n)$ contando los bloques de $K_e$. Luego el error es $O_{d_0}(\sqrt{K_e}W_e)$ con
\[
 W_e=(\log n)^{-1/2}\sum_S\Delta_{e,S},\qquad
 \|W\|_2\ll_{d_0}\sqrt J\sum_S(S+\sqrt N)\ll_{d_0}\sqrt J\,n^h .
\]
Aquí $N\le2n^{v+h}$ y $v<h$ absorbe el logaritmo en el segundo sumando. Se suman las medias originales, sin aplicarles esta triangular.

Las especializaciones nulas en no lineales cuestan $O_{d_0}(1)$ mediante $\mathcal K$. En $DY=A+B'X$, $\gcd(D,B')=1$, obligan a $s\mid B'+jD$. Cada entero no nulo admite a lo sumo dos primos, por $v+h+\kappa_+<1.005<3\ell$. El eventual cero en el intervalo real de $L_e$ índices cuesta $n^{0.190}=o(K_e)$. Con $\ge n^{0.44}$ puntos, las diferencias primitivas dan $|B'+jD|\le n^{0.566}$. Los primos $\le L_e$ aportan al logaritmo del producto de términos no nulos al menos $(\kappa_--o(1))K_e\log n$. Sin cero se usa $L_e!$ descontando $L_e\sum_{\lambda\mid D,\ \lambda\ {\rm primo}}\log\lambda/(\lambda-1)=o(L_e\log n)$ al dividir en $\sqrt{\log n}$. Con cero se tiene $D=1$ y queda un producto de dos factoriales $\ge (L_e-1)!/2^{L_e-1}$. Para $s\in R_0$ queda por tanto menos de $0.84 K_e$ por $(0.566-\kappa_-)/\ell<0.84$. La media de la recta es $\le0.052 K_e$.

Resulta $m_e\ll_{d_0}K_e+\sqrt{K_e}W_e$. Si $d_0\le18$ los términos anteriores al error suman $\le0.96K_e$ salvo en rectas cortas. Con (1) se absorben dejando $0.04 m_e$ y $\sum m_e^2/K_e\ll_{d_0} J n^{2h}$ pues las cortas añaden $O_{d_0}(J n^{0.44+\kappa_+})$. A grado fijo arbitrario se añade $O_{d_0}(\sum K_e)$ a esa cota. Se recupera A.1, incluido el caso de masa fija cubierta $\sum K_e\gg n$ para $J=O(n^{1-2h})$ a grado fijo. En efecto la suma de grados de esas clases fuera de $H$ sobre $(p,x)$ difiere de $\sum K_e$ en $O(n^{v+h})$, el segundo momento se acota por la suma de grados más $\sum m_e=O(n)$ y el soporte es $\le n\mathcal U$.

Para curvas propias por $q$ y grado $\le18$, se repite por etiqueta sobre sus salidas, con coste $\sum m_e/K_e\ll (n^{2h-\kappa_-}+n^{0.44})\sum_q J_q$ sumando por salidas. En $E$ el segundo camino, incluso libre, cuesta $\ll M_p^b\epsilon\Lambda_{pq}M_p^{b-1}/\Lambda_{pq}\ll n^{0.113778}$ por el cupo compartido. Queda $O(n^{-0.399382}\sum_q J_q)$, que es $o(1)$ para $J_q=O(n^{0.026443})$ por la cota de primos. A grado fijo arbitrario, con $\mathcal J$ el conjunto de salidas cubiertas, Cauchy da
\[
 \sum_{\mathcal J}m_e/K_e\ll_{d_0}|\mathcal J|+
 \left(|\mathcal J| n^{2h-\kappa_-}\sum_q J_q\right)^{1/2}.
\]
Para $\sum_q J_q=O(n^{1-2h+\kappa_-})$ es $O(n)$. Retirar $u_e$ salidas en cada pareja da $\sum u_e^2/K_e\le\sum_{\mathcal J}m_e/K_e$ y por (5) son $O(n\sqrt{\mathcal U})$ primeras, retirables en ambos papeles. Esto explica la diferencia entre estimar los términos que tocan una salida y podar para conservar (7).

**A.2.** Si $r<q\le n^t$, entonces $K_e\gg n^{k_t}$, $k_t=\max(\kappa_-,1-v-t)$, $N_e\le n^{v+t}$, $v<t$. Para las primeras y llegadas restringidas se repite la cuenta con $t$ en lugar de $h$ y $\rho_t=1-2t$. El corte inferior atañe a todas las etiquetas. Usarlo después de restringir perdería la hipótesis $m_e>K_e$. Para las curvas comunes y particulares bastan aquí las cotas de grado fijo arbitrario sobre el recuento restringido, con $O(n^{\rho_t})$ y $O(n^{\rho_t+k_t})$ curvas respectivamente. En la primera se suma por compras y en la segunda por las salidas cubiertas, también usando el recuento restringido para $u_e$.

Con media $\ll K_e$ por prueba de B-355 §4, los tres presupuestos de rango son **totales**.

1. Con rango $O(n^{\rho_t})$ el peor coste por pareja se suma en las compras por (5) y (8), dando $O(n(\mathcal U+\sqrt{\mathcal U}))$. Se resta una vez por las primeras y otra por la peor salida al retirar llegadas.
2. Con $\sum_q R_q=O(n^{\rho_t+k_t})$, para segundas por salida, $\sum_{(e,q)}\Delta_{e,q}^2/K_e\ll n^{2t-k_t}\sum R_q=O(n)$ por unicidad. Cauchy en $O(n)$ salidas da pérdida $O(1)$ en $D$.
3. Con $\sum_{q,w}R_{q,w}=O(n^{\rho_t+2k_t})$ se requiere una fracción fija de votos sobre las $l_e$ primeras restantes de la etapa usada, aun si son de la banda completa. Al sumar $\Delta_{e,q,w}/(l_e\sqrt{K_e})$ se cuentan a lo sumo $l_e^2$ pares por pareja de primos $e$. Cauchy deja $\big(n^{2t}\sum R_{q,w}\sum_{e:l_e>0,\,r\le n^t}1/K_e\big)^{1/2}=O(n)$ por (2). Las medias cuestan $O(\sum l_e)=O(n)$.

Estos cargos se suman sin recuperar presupuesto al cambiar de fila ni por una nueva elección de $w$. Para presupuestos originales por factores $n^{o(1)}$ se fija primero $t<h$ y solo después del límite inferior en $n$ se hace $t\uparrow h$. Se recupera la constante completa para la energía total por positividad, con $Z$ fijo.

**A.3.** En cada bloque doble se parten las filas y cada pareja se acredita una vez. Una tabla de coste $O(K_G)$, $K_G=n/(P_1R_1)\asymp K_e$, solo puede señalar $O(n^t K_G)$ casillas con $s\le n^t$. Con $O(n^{\rho_t})$ grupos el rango cabe en la primera regla y los aciertos son $o(n)$ si $\mathcal U\to0$. Sin esta última hipótesis, para acertar $\gg n$ primeras se requerirían por Cauchy en las casillas con grupo
\[
 \sum d_{G,s,a'}(d_{G,s,a'}-1)\gg n^{2-\rho_t-t-\kappa_+}-O(n)
 \gg n^{1+t-\kappa_+}.
\]
El término lineal se controla por los cupos. Es (9). Las filas son distintas por $r<s$ y la invertibilidad de $p$. Un par de productos distintos no se repite para dos etiquetas comunes, pues ambos son positivos menores que su producto por la orientación y la separación de bandas.

## 3. De (3) a (13) con los orígenes verdaderos

Considero primero solo (1), sin compras ni hipótesis en $\mathcal U$. Hay $O(n^{0.369})$ grupos de $O(n^g)$ filas distintas con $g=0.1141$, un grupo por pareja. Cada $y_e=z_e+j_eN_e$ es un sitio en el intervalo, incluso en $H$, escogido con todos los datos. El índice relativo es $i-j_e$. La repetición de (3) pide una **segunda pareja**, con el mismo $s$, el mismo producto módulo $s$ y diferencia de índices relativos $b_G$ fijada por grupo. (4) cuenta marcas fuente una vez cada una. Los $P_e=(N_e,y_e)$ tienen abscisas distintas. Son $O(n^{g+h})$ por grupo y $O(n^{1-\kappa_-})$ entre todos.

### Los centros de §3

Escribo $T=n^\lambda$ con $(\lambda,\beta,\theta)=(0.254,0.190,0.238)$. Para cada centro reducido $A/D$ de (10), $1\le D\le n^\theta$, $|A|\le n^{1+\theta}$, se consideran las filas y visitantes por él, es decir, $Dz_w\equiv A\bmod w$. Se usa (11) con $|P_{G,c}||R_c|\ge T$ **dentro del grupo en las filas**. Dos centros distintos comparten a lo sumo cuatro primos por $1+2\theta<5u$. En un universo de tamaño $m_0$, si todos los tamaños son al menos $H_1$ con $m_0/H_1^2=o(1)$, la suma $V$ satisface $V^2/m_0\le V+4(V/H_1)^2$, así $V\le2m_0$.

* Para $|R_c|\le n^\beta$ se aplica en las filas del grupo pues $2(\lambda-\beta)>g$. Con (1) salen $O(n^{0.99136235})$ marcas.
* Para $|R_c|>n^\beta$, $|P_c|\le n^\beta$ se suma en visitantes por $2\beta>h$. Las $O(n^{h+\beta})$ parejas se cuentan globalmente, acreditadas una sola vez. Su coste es aún menor.
* Para ambos tamaños grandes se pueden sumar ambos por separado. Fijado el centro, los enteros $(Dy-A)/N_e$ recorren una progresión de paso $D$ de longitud $\ge K_G/8$ en $[-2n^\theta K_G,2n^\theta K_G]$. Con $L_0=\lfloor K_G/8\rfloor$ la progresión toca un $b'+jD L_0$, $0\le b'<D$. Para todo el bloque hay $O(D+n^\theta K_G/L_0)=O(n^\theta)$ opciones. La recta $DY=A+(b'+jDL_0)X$ toca algún sitio verdadero, que puede diferir del representante. B-355 (12) en los $O((\log n)^2)$ bloques da $\sum_e m_e^2/K_e\ll n^{2h+\theta}(\log n)^3$ por centro. Se necesitan aquí $m_e>K_e$ y las marcas completas. Cauchy por centro y luego en los centros introduce $n^{\kappa_+/2}\sum_c\sqrt{|P_c||R_c|}\ll n^{(\kappa_++v+h)/2}$. Se obtiene (12) con exponente $0.9943888$ antes de $(\log n)^{3/2}$.

Por tanto retirar esas parejas cuesta $O(n^{0.9945})$ marcas, sin pagar una recta por cada sitio posible.

### Comprobación del lema de arcos (13)

Sean $m$ monomios fijos independientes en una curva irreducible compleja de grado $d\ge2$, $A$ la suma de pesos en la caja, $b_m=m(m-1)/2$. Si cada determinante no nulo tiene módulo $\ge n^{\sigma b_m}$, sale $O(d^2(1+n^{A/b_m-\sigma})\log n)$ puntos. Verifiqué la uniformidad en $d$ en los pasos siguientes.

1. Una curva diferente de su conjugada da a lo sumo $d^2$ puntos reales. De otro modo se usa una ecuación real y se normaliza la caja. Se corta en el borde, $G_Y=0$, ceros de wronskianos iniciales y ceros de derivadas no idénticamente nulas hasta orden $m$. Por derivación implícita se limpian denominadores con numeradores de grado $O_m(d)$, permitiendo dependencia en la lista fija. Los monomios son independientes como gérmenes por Bézout. Escalonar series a órdenes distintos hace no nulo el primer coeficiente del wronskiano por Vandermonde.
2. Hay $O(d^2)$ cortes. En cada fibra, las multiplicidades $m_0$ de las raíces en $Y$ permiten a lo sumo $m_0$ ramas por lado por raíz. El resultante de $G,G_Y$ en $Y$ tiene grado $O(d^2)$ y es no nulo. Su orden local domina $\sum(m_0-1)$ pues la imagen de Sylvester se especializa en múltiplos del factor común, incluso si cae el grado. El defecto de rango obliga a que el determinante sea divisible por la potencia correspondiente del parámetro local. Esto evita un factor $d$ adicional. La proyección regular y la monotonía de las gráficas dan extremos en los cortes.
3. Sin ceros de los wronskianos iniciales se divide por la primera función y se aplica Rolle a las derivadas de los cocientes. Sus wronskianos iniciales son los originales divididos por potencias de esa primera función. Por inducción no hay $m$ ceros distintos de una combinación no trivial. A distancia $\ge H_1$ de los extremos, la derivada de orden $j<m$ de la gráfica es $O(H_1^{-j})$ por diferencia finita de paso $H_1/(2j)$ en el sentido de módulo creciente para $j>0$, pues su signo es fijo y es monótona. Leibniz lo transmite a los monomios normalizados.
4. Las puntas de una unidad de rejilla horizontal cuestan $O(1)$ por arco. En los $O(\log n)$ tramos diádicos restantes, las diferencias divididas en un subintervalo de longitud $w$ dan $O(n^A(w/H_1)^{b_m})$ al restituir los pesos. Tomando $w/H_1$ una constante suficientemente pequeña por $\min(1,n^{\sigma-A/b_m})$, el determinante se anularía en $m$ puntos distintos, imposible por el paso anterior.

La integridad permite $\sigma=0$. En un punto regular común módulo $p$, para $\sigma=u$ basta usar como parámetro una coordenada y resolver la otra, intercambiándolas según la derivada unidad. Se eleva la raíz en la abscisa fija cifra a cifra y luego los coeficientes del polinomio en el incremento hasta grado $b_m-1$ por la misma derivada. El incremento es múltiplo de $p$ y la solución en la clase es única por diferencia de valores. Módulo $p^{b_m}$ el determinante es así divisible por el Vandermonde del parámetro, luego por $p^{b_m}$. Funciona sobre $\mathbb Z_{(p)}$ para expresiones polinómicas en las nuevas coordenadas. Las cotas reales son de los monomios de partida.

### Los grados de §4

Para cada grupo restante pruebo la barrera $dT$. En orden graduado se omiten los múltiplos de un término principal de grado $d$. El cociente de (13) con pesos $1,1$ se calcula contando las tiras $i<d,\ i+j\le k$. Sus grados medios son $\ge k/2$, por lo que añadir tiras de grados $\le k$ no aumenta $A/b_m$. A $k=256$ desde grado cuatro se tiene $A/b_m\le131580/521731<0.253$. Para $d>256$ es $<0.011$. Solo importan $d\ll n^{g+h-\lambda}$ y $g+h+0.011<2\lambda$, lo que absorbe $d^2\log n$ en la segunda zona.

Con más de $d^2$ puntos en grado fijo, Bézout y menores de evaluación dan una ecuación primitiva entera de altura polinómica. Los puntos de una fila se reducen todos a $(0,z_p)$. En grado tres la prueba $k=64$ da $6239/18336<u$ y cuesta $O(\log n)$ por fila regular. Para las reducciones singulares el máximo común divisor de $G(0,Y),G_X(0,Y),G_Y(0,Y)$ controla los primos, salvo $O(1)$ divisores de denominadores y coeficientes de altura polinómica en una identidad de Bézout. El primer polinomio es no nulo. Solo cabe una raíz común compleja, racional por conjugación y por ser múltiple en grado $\le3$.

Si es $A_0/D_0$, escribo $V=D_0Y-A_0$ y $w=V/X$. Trasladando se obtiene $Q_2(1,w)+XC_3(1,w)=0$, pues el término homogéneo cuadrático es no nulo por irreducibilidad. Como $p\Vert X$, $w$ es $p$-entero. Un término constante no nulo en lugar del polinomio en $w$ no admite reducción salvo excepciones. En cada raíz simple se aplica el caso regular a $(X,w)$ y $Y=(A_0+Xw)/D_0$. Para una raíz doble racional el primer sumando tiene valoración al menos dos y el segundo uno, excluidos los divisores de los coeficientes y de $C_3$ en la raíz, valor no nulo por irreducibilidad. En cada uno de los $O(1)$ primos apartados se usan $(r,(y_e-z_p)/p)$ con pesos $1-u,1-u$, de exponente $(1-u)6239/18336<\lambda$.

En grado dos el determinante proyectivo no nulo deja $O(1)$ primos apartados. Los regulares dan exponente $g+65/129-u<\lambda$. Si hay $Y^2$, se usan en las filas apartadas las coordenadas anteriores y los siete monomios de grado $\le3$ con grado en la segunda coordenada $<2$, de cociente $(9h+3(1-u))/21<0.251$. Si falta $Y^2$ y hay $XY$, $(A_1X+B_1)Y+C'_1X^2+D_1X+E_1=0$ obliga a $A_1X+B_1$ a dividir $C'_1B_1^2-A_1B_1D_1+A_1^2 E_1\ne0$. Solo caben $n^{o(1)}$ divisores por altura polinómica, separando las potencias de los primos pequeños.

Para la parábola $Y=f(X)$, tener más de $2T$ puntos obligaría a una fila apartada con $\gg T$. Al escribir $(f(pr)-z_p)/p=(a_0+a_1r+a_2r^2)/D_1$ en forma primitiva, tres raíces módulo $q^k\Vert D_1$ distintas módulo $q^{\lceil k/2\rceil}$ harían divisibles por $q$ todos los coeficientes por Lagrange, pues las valoraciones de los denominadores son $<k$. Por el resto chino quedan $n^{o(1)}$ clases de paso $\ge\sqrt{D_1}$. En la más poblada, extremos y mediana se separan por $\sqrt{D_1}n^{\lambda-o(1)}$. La amplitud y la interpolación en cero dan $D_1\le n^{2(h-\lambda)+o(1)}$ y $|a_0|\le(n/p)n^{2(h-\lambda)+o(1)}$. Como $2(h-\lambda)=0.237878<\theta$, $f(0)=z_p+p a_0/D_1$ cumple (10). Los denominadores de $f$ solo usan primos de $pD_1$. En el propio $p$ se usa directamente la fórmula de $f(0)$ y en los demás se reduce $f(N_e)$. Todas las parejas pasarían por ese centro, contradiciendo la retirada por (11).

Una vertical tiene a lo sumo un punto. En una recta $DY=A+B'X$ con más de $T$ puntos hay una fila con $\gg Tn^{-g}$. En las coordenadas reescaladas las diferencias son múltiplos enteros del vector primitivo $(D,B')$. Así $D\ll n^{h+g-\lambda}$, $|B'|\ll(n/p)n^{g-\lambda}$ y $|A|\ll n^{1+h+g-\lambda}$. Al ser $h+g-\lambda=0.233039<\theta$ aparece de nuevo (11). Esto concluye la barrera.

## 4. La inyección de §5, (4), (14) y §5.1

Por la marca $y_e+(i-j_e)N_e\equiv z_s\bmod s$. Si el segundo índice relativo menos el primero es $b_G$, entonces $y_e\equiv y_{e'}+b_G N_{e'}\bmod s$ en la casilla común. El signo coincide con los dos desplazamientos de mi control. Si $|b_G|>2\max L_e$ no hay tales marcas. En (14) se conservan el producto y la etiqueta y se comparan dos polinomios enteros por grupo, de grado acotado y altura polinómica, ambos de grado positivo en $Y$. Para (3) son $Y$ y $Y+b_G X$.

Se unen sin duplicados las dos imágenes de las parejas **restantes** conservando la abscisa. Sustituir en una ecuación de grado $d$ de la imagen da un polinomio no nulo de grado $O(d)$ porque cada sustitución en $\mathbb C(X)[Y]$ es no constante en $Y$. Factorizando y aplicando §3 quedan $O(dT)$ puntos en la curva. El total $m\ll n^{g+h}=o(T^2)$ permite interpolar como sigue.

* Por dimensión se obtiene una ecuación de grado $O(\sqrt m)$ y se reduce a $G=\prod G_i$ sin repeticiones. Para $h_i$ puntos de $G_i$ y $d_i=\deg G_i$, el espacio de grado $l_i=d_i+\lceil2h_i/d_i\rceil$ módulo sus múltiplos tiene dimensión $>h_i$. Hay un $H_i$ que anula esos puntos sin contener $G_i$. Entonces $\sum(G/G_i)H_i$ anula todos, es coprimo con $G$ reduciendo factor a factor y tiene grado $O(T)$.
* Para curvas coprimas de grados $a_1,a_2$ se escoge una recta en el infinito que evite su intersección proyectiva. Las formas binarias principales son coprimas. A grado $j\ge a_1+a_2-1$ la dimensión de la suma de sus múltiplos es $(j-a_1+1)+(j-a_2+1)-\max(0,j-a_1-a_2+1)=j+1$. Se rebaja cualquier interpolador construido con productos de rectas hasta grado $a_1+a_2-2$. El rango de evaluación homogénea se conserva al volver de carta. El conjunto vacío no requiere menor.
* Se obtiene un menor entero $\Delta\ne0$ de orden $m$ con $\log|\Delta|\ll mT\log n$. En cada clase de reducción de las dos coordenadas se resta la primera fila a las demás. Las filas en clases múltiples son a lo sumo $2\,{\rm ord}_s\Delta$. Sumando en $s$ se cobran $O(mT)$ fuentes de reducción múltiple, pues $s$ es grande, cada pareja da a lo sumo una marca por $s$ y una imagen fuente no identifica dos abscisas distintas.

Las fuentes retiradas cuestan $O(n^{0.9945})$. Si una fuente superviviente tiene reducción simple, cualquier testigo fue retirado. Se le carga uno. La marca testigo fija grupo por acreditación única, $s$ y reducción mediante el **segundo** polinomio. Solo puede recibir una fuente simple. Esta inyección evita multiplicar por la riqueza de la casilla. Sumando $mT$ sobre grupos da $O(n^{1-\kappa_-+\lambda})=O(n^{0.994962})$ en (4) y (14). La unión sobre hasta $n^{0.005}$ opciones por grupo, alineando los índices de las listas, da $O(n^{0.999962})$.

### Subfranja y cuenta de todos los testigos

En $t=0.369$ se exige $r\le n^t$, luego $K_e\gg n^{k_t}$ con $k_t=0.2628$. Se toman $g=0.1063,\ \beta=0.188$ y se reduce $R_c$ a la subfranja, manteniendo **todo** $m_e$ en (1). Estos son los dos cálculos para §§5.1 y 6.1.

| Uso | $\lambda$ | $\theta$ | Exponente de lista | $h+(\theta+\kappa_++v+t)/2$ | $1-k_t+\lambda+$ exponente de lista |
| --- | --- | --- | --- | --- | --- |
| Entre las restantes | 0.2426 | 0.253 | 0.020 | 0.9999193 | 0.9998 |
| Para contar pares | 0.244 | 0.2502 | 0.017 | 0.9985193 | 0.9982 |

Se cumplen $1+2\theta<5u$, $2\beta>t$, $2(\lambda-\beta)>g$ y $\max(t+g-\lambda,2(t-\lambda))<\theta$. Los casos pequeños de centros cuestan como máximo exponente $0.98156235$. En los grandes el $h$ exterior sigue procediendo de B-355 con todas las etiquetas. Para las cónicas regulares $g+257/513-u<\lambda$ y para las apartadas con $Y^2$, $(16t+4(1-u))/36<\lambda$. Los cálculos de cúbicas se mantienen. Desde grado cinco se usa $k=512$ con cociente $<0.203$ hasta grado 512 y $<0.006$ después, con $g+t+0.006<2\lambda$.

Para cuárticas con más de 16 puntos, las derivadas hasta orden tres en $X=0$ no tienen raíz común compleja. Trasladar a ella haría homogénea la cuártica, reducible. Por la identidad univariante anterior salvo $O(1)$ primos la multiplicidad $\mu$ en la reducción es $\le3$. Trasladando el punto, módulo $p^k$ con $k>b_m$ se trunca en grado $k$. Se elige el primer monomio unidad de grado $\mu$ en orden por grado y lexicográfico. Sus múltiplos en grados menores que $k$ se eliminan por las relaciones de la ecuación multiplicada y truncada. La submatriz en esas columnas es triangular con diagonal unidad módulo $p$, por tanto invertible módulo $p^k$. Importa esta inversión porque puede haber términos inferiores no nulos divisibles por $p$. Quedan $\le\mu$ columnas por grado $j$, cada una divisible por $p^j$. Por multilinealidad las $m$ columnas distintas necesarias dan valoración al menos $\sum_{i<m}\lfloor i/3\rfloor\ge b_m/3-m$. Con $m=1022$ la suma exacta es $173570$ y $g+131580/521731-u(1/3-m/b_m)<0.237$. Para los apartados basta $(1-u)131580/521731<\lambda$.

Se retiran los centros **una sola vez** y se cobra la unión de las condiciones entre supervivientes. En la primera fila de la tabla bastan $O(n^{0.99995})$ excepciones. Una marca conservada aún puede tener testigo entre ellas, diferencia importante frente a (4). En la segunda fila bastan $O(n^{0.9986})$. Para primeras propias orientadas $r<s$, cada marca retirada participa en $O(n^{0.1063})$ pares en los dos órdenes pues por fila y casilla hay a lo sumo un $r$. Esto recupera (16), $O(n^{1.1049})$ pares **incluidos todos los testigos y excepciones**, frente a $\gg n^{1.1052394}$ de (9).

## 5. Conjuntos en casillas y podas simultáneas de §6

Si un conjunto contiene varias marcas en la casilla, cada una tiene una repetición con diferencia en la lista. Si contiene una, se cobra a ese conjunto. Los solapamientos se cuentan por unión. Sale (15), $\sum L_{G,s,a'}+O(n^{0.999962})$. Para intervalos de diámetro $\lfloor n^{0.005}/3\rfloor$ caben todas las diferencias con ambos signos. Para diferencias modulares polinómicas en $a'$ se usa $Y+X b_G(X)$ en (14). En el ejemplo de intervalos para $F_G(a',z_s-a'd)$ entiendo, conforme a la premisa de (15), que hay una **lista común al grupo** de traslaciones de valor que cubre las diferencias dentro de cada intervalo. Se comparan marcas en el mismo intervalo. La posición del intervalo puede variar libremente. Admitir diferencias arbitrarias renovadas por casilla no se deduce de (14).

Para $O(n^{\rho_t})$ grupos de filas por bloques, subdividir añade $O(n^{v-g}(\log n)^2)$ grupos pues cada fila aparece a lo sumo una vez por bloque. Cabe por $0.2541<0.254122$ y en la subfranja por $0.2619<0.262$. Se hereda la tabla y se vuelve a aplicar (9) **dentro de los subgrupos** tras las excepciones. Las parejas entre subgrupos no necesitan obedecer la evitación. En todas las casillas con $s\le n^t$ el número de términos para un conjunto por casilla es $O(n^{\rho_t+2t}/\log n)=O(n/\log n)$. Si se paga $O(n^\delta K_G)$ por las activas y $O(n^{\gamma'})$ conjuntos por activa, basta $\delta+\gamma'<t-\kappa_+$. El ejemplo $0.050+0.055$ da exponente $0.9997606$. En la subfranja también caben diámetros $\lfloor n^{0.020}/3\rfloor$ tras la retirada de §5.1.

Con el menor testigo disponible, en un sitio de una fila el primer comprado por él permanece como menor para toda consulta rechazada que lo use. Fijados sitio y dos filas se fijan así los dos productos y por (9) a lo sumo una etiqueta común. La suma de cuadrados del número de filas por sitio es $O(n)$ por el resto chino, $s_P=O(1)$ y $O(n^{2v})$ redondeos. Solo con ese desempate se afirma aquí el descuento de $O(n)$ pares del mismo sitio.

Para la primera familia de (15) con $\sum L=o(n)$ se retiran $u_e$ primeras en ambos papeles. Para las llegadas medidas desde la salida efectiva se fija otra familia, la misma al variar la salida. Sea $v_e$ el máximo número señalado por una salida de $e$. Se elige simultáneamente un representante que realiza ese máximo en cada pareja, arbitrario si no hay salida. Ahora una sola aplicación de (15) da $\sum v_e=o(n)$, aunque los representantes sean distintos e incluso con empates. Quedan al menos $(b_e^*-u_e-v_e)_+^2$ caminos por pareja antes de las otras podas. Las retiradas de §2 se agregan en el mínimo o en el pago total de $D$, según su tipo. La cuenta sería distinta si se sumaran los máximos sobre salidas o si se renovase la familia para cada una.

## 6. De (17) a (18b) sin grupos

Fijados $p,q$, escribo $\Lambda=\Lambda_{pq}$, $x_r=x_0+pq t_r$ con $x_0$ el primer sitio de la consulta. Hay $m\le\epsilon\Lambda$ puntos $(r,t_r)$, ambos índices sin repeticiones, y $K_{(p,r)}\ge\Lambda$. Una llegada propia en $s\ne q$ exige $r<s$ y es única por $r,s$. En (17a) la lista se elige con el primer camino, sin renovarla para cada segundo auxiliar. El intervalo $|\delta|\le C K_{(p,r')}$ se comprueba sobre **el segundo auxiliar**. Si $b'=0$ equivale en ese intervalo a $d'=\delta$ eventualmente por $s\gg n^\ell$ y $|d'|\le2K_{(p,r')}$. Con $x'-x=ipq$ la igualdad $y'-y=jps$ da $iq+\delta r'\equiv dr-b'\bmod s$. Para una lista fija con los papeles renombrados se obtiene (18), $qt_r+\delta r\equiv(z_s-x_0)/p-b'\bmod s$.

### Coste de una unión fija de $J$ condiciones

El caso $m=0$ es vacío. Con $D_0=8\lceil\sqrt m\rceil$, se separan sucesivamente curvas irreducibles complejas de grado $d_i$ con más de $d_iD_0$ puntos aún sin asignar. Se tiene $\sum d_i\le m/D_0$ y en cada parte hay $>16d_i^2$ puntos. En el resto hay interpolación de grado $O(D_0)$ por §4 de esta lectura. En su menor $\Delta$ las filas señaladas de $s$ tienen rango módulo $s$ a lo sumo $O(J_sD_0)$ por restricción a rectas, con $J_s$ condiciones en ese primo. Por eliminación, el exceso sobre ese rango cuesta a lo sumo $\operatorname{ord}_s\Delta$. Sumando y usando $\log|\Delta|\ll mD_0\log n$ se pagan $O((J+m)D_0)$ caminos. Tomo $\Delta=1$ si el resto es vacío. En las partes separadas las intersecciones no idénticas cuestan $O(J\sum d_i)$ pues $r<s$ asegura abscisas distintas en la reducción.

En una parte lineal $D_1t=A_1+B_1r$ se tiene $B_1\ne0$, $\gcd(B_1,D_1)=1$, $0<D_1<q$, $|B_1|\ll\Lambda$. Una recta entera en la reducción exige $s\mid qB_1+\delta D_1$. Si este entero fuese cero, $D_1=1$ y $|\delta|\ge q$, imposible en el intervalo permitido. Cada punto tiene $O(K_{(p,r)})$ opciones de $\delta$ con $O(1)$ primos cada una, de peso total $O(1)$ por punto.

Para grado $d_i=d\ge2$ comprobé la uniformidad de la altura. La ecuación primitiva $F$ existe por Bézout y el núcleo de dimensión uno en grado $d$. Para $H(j)=\binom{j+2}2$ el rango a grado $4d$ es $\le H(4d)-H(3d)$, a lo sumo $7/9$ de la dimensión del núcleo. Cajones en una base de filas con coeficientes hasta $n^{Cd}$ da para $C$ grande un polinomio no nulo de altura $n^{O(d)}$ que se anula en los puntos, por la cota $H(4d)n^{(C+4)d}$ de los valores en cada fila. Es múltiplo entero $FF_1$ por Bézout y Gauss. En una variable la medida $|c|\prod\max(1,|\alpha|)$ es multiplicativa, está acotada por el máximo en el círculo al reflejar raíces exteriores y acota cada coeficiente tras multiplicarla por dos elevado al grado. En $Y$ para $|X|=1$ queda acotado cada producto de coeficientes de los factores por $2^{4d}$ veces el máximo del múltiplo en el toro. Se fija un coeficiente de $F_1$ no nulo en $X$, de medida $\ge1$ por integridad, y se repite en $X$. Sale $\|F\|_\infty\le n^{O(d)}$.

Los coeficientes de $T^j$ en $F(r+T,t_r+WT)$ son polinomios en $W$ de grado $\le d$ y altura $n^{O(d)}$, sin raíz compleja común porque no hay recta contenida. Para dar uno bastan multiplicadores racionales de grado $\le d$ reduciendo los demás módulo un coeficiente no constante y ajustando el suyo, o usando un coeficiente constante no nulo. Se limpia un menor de orden $O(d)$ y queda un entero no nulo de módulo $n^{O(d^2)}$. La recta modular contenida por el punto anula todos los coeficientes en $W=-\delta/q$, por lo que su primo divide ese entero. Hay $O(d^2)$ posibles primos por punto, de peso total $O(1)$ por unicidad y $d^2\ll m\le\Lambda$.

### Unión, poda y paso a pares

El coste en peso de cualquier unión fija queda
\[
 W_{\rm lis}\le C_0(\Lambda+J\sqrt m/\Lambda), \tag{18a}
\]
incluidas listas vacías. La condición (17), $\sum_s J_{pqs}\ll\Lambda^{3/2}$, lo hace $O(\Lambda)$. Los exponentes constantes son $3k_t/2-t=0.0252$ en $t=0.369$ y $3\kappa_-/2-h=0.015618$ en la banda completa. Si se retira cada vez una condición que aún señala más de $2C_0\sqrt m/\Lambda$, se termina por finitud de los caminos. La unión de las condiciones usadas cubre exactamente lo retirado. Comparando con (18a), el peso total retirado es $\le2C_0\Lambda$. Así se obtiene (18b) simultáneamente para cada recta sujeta al intervalo de (17a). Normalizado por $n$ y sumado en consultas cuesta $O(1)$ en $D$.

Sea $b_s$ el peso retenido en $s$ y $c_s$ el máximo peso señalable por una lista permitida de tamaño $J_{pqs}$. Las listas que realizan los máximos para todos los $s$ forman **una** unión del tipo anterior, luego $\sum c_s=O(\Lambda)$. Aun eligiendo ahora una lista distinta según el primer camino se conservan pares de peso al menos $b_s(b_s-c_s)\ge(b_s-c_s)^2$. El propio camino debe figurar entre los vetados, por ejemplo mediante $(d,0)$, para asegurar llegadas distintas por unicidad. Cauchy da $(D-n^{-1}\sum c_s)^2\le(T(t)+o(1))E'$ con $E'$ la cuenta permitida, suficiente para (7). Un valor de $i$ o de $j$ identifica a lo sumo un segundo camino por las elecciones propias en $p,q$ y $p,s$. Exigir además $|i|,|j|> n^{2k_t-t}$ añade, truncando en $b_s$, $O(n^{2k_t}/\Lambda)=O(\Lambda)$ por consulta. En la subfranja el exponente es $0.1566$.

## 7. Las listas de §6.3, Fourier y el ensayo de §8.3

Se empieza en cada $s$ por **todos** los $r<s$ de los puntos de salida. Se define $c_s^*=(z_s-x_0)/p\bmod s$, $u_{r,s}=(c_s^*-qt_r)/r\bmod s$. El impacto efectivo implica $d\equiv u_{r,s}\bmod s$. Se retiran primero los puntos de partes separadas cuya recta $qT+u_{r,s}R=c_s^*$ anula la ecuación de su parte módulo $s$. Se puede decidir sin consultar la llegada. Para cobrar las pérdidas de caminos sí se usa el representante pequeño $d$ y el argumento de las rectas enteras de §6 con $b'=0$.

En lo restante, $J_s$ direcciones contienen a lo sumo $C_3\sqrt m J_s+\operatorname{ord}_s\Delta$ puntos por el rango y las intersecciones no idénticas. Las rectas en una llegada son disjuntas en estos puntos ya que $0<r<s$. Tomando todas las de más de $2C_3\sqrt m$ puntos se pierden a lo sumo $2\operatorname{ord}_s\Delta$ puntos. Al sumar son $O(m^{3/2})$, de peso $\ll m^{3/2}/\Lambda$. Las listas resultantes $\mathcal R_s$ cuestan en total $O(\Lambda)$ en caminos perdidos por consulta y tienen multiplicidad $O(\sqrt m)$ para cada dirección, antes de exigir el impacto. Pueden combinarse con §6.

Con $H=H_{r,s}=\lfloor s/(8K_{(p,r)})\rfloor\to\infty$ se tiene $H|d|/s\le1/4$ en un impacto. Por la suma geométrica, con continuidad en cero,
\[
 \frac1{sH}\left|\sum_{l=0}^{H-1}e_s(lu_{r,s})\right|^2
 \gg \frac Hs\gg\frac1{K_{(p,r)}}.
\]
En los demás candidatos el núcleo es no negativo. Su expansión da los pesos $(1-j/H)_+$ de $A_{p,q,s,j}$ en frecuencias positivas, más las conjugadas y la constante. Como $H\le s/\Lambda$, el peso $b_s$ retenido verifica
\[
 b_s\ll s^{-1}(m+\sum_{1\le j\le s/\Lambda}|A_{p,q,s,j}|),\qquad
 \sum_s s b_s^2\ll m^2+\Lambda^{-1}\sum_{s,j}|A_{p,q,s,j}|^2.
\]
La última cota usa Cauchy en $j$ y $\sum 1/s=O(1)$. La cuenta $E_0$ omite la diagonal de llegadas y se acota usando todo $b_s^2$. Multiplicando por $\sigma_{pq}/\Lambda$, sumando y normalizando, $m^2/\Lambda\le\Lambda$ da el término $O(1)$ de (18c). Se conserva la necesidad de (7) incluso en la parte permitida $E'\le E_0$. En la energía de Fourier previa a $\Lambda^{-2}$ la diagonal $r=r'$ cuesta $\ll m n^{2t}/\Lambda\ll n^{-0.0504}\Lambda^3$ para $t=0.369$. Los otros términos pueden tener signos distintos. La cota suficiente $\sum_{s,j}|A|^2=O(\Lambda^3)$ por consulta sigue sin probarse.

Comprobé además el ensayo final de la fuente. Dos direcciones iguales con $r\ne r'$ obligan a $(r'-r)c_s^*=q(r't_r-r t_{r'})\bmod s$. En la fracción reducida $A/D=(r't_r-r t_{r'})/(r'-r)$ se tiene $s\nmid D$ por $r,r'<s$ y $D<q$. Para frecuencia $l_{A/D}\le\Lambda^2/n^t$ el total de pares ponderado por $s$ queda $\le m^2\Lambda^2\le\Lambda^4$, suficiente por el número de frecuencias de Fourier. En el otro extremo, para $l_{A/D}\ge\alpha S_q$ con $\alpha>0$ fijo y $S_q$ el número de primos de (17), hay $O_\alpha(1)$ centros. En efecto $S_q\to\infty$ uniformemente por $a(1-u)<t<b(1-v)$, $|A|\ll n^t\Lambda$ y dos centros comparten a lo sumo dos primos por $2t+\kappa_+<3\ell$. Se aplica el segundo momento de §3. Un camino perdido obliga a $s\mid q(A-Dt_r)-Drd$. El entero es no nulo pues $0<|d|<q$ y $q\nmid Dr$. Sus divisores cuestan $O(1)$ primos por $d$, de peso total $O_\alpha(\Lambda)$ por consulta. En las listas originales queda el intervalo intermedio y también la cuenta con direcciones distintas.

## 8. Alta multiplicidad (19), separación de antecedentes y efecto en el problema

En $t=0.369$ se tiene $k=1-v-t=0.2628$. Se toman $p\in(n^v/C,n^v]$ y $r\in(n^t/C^5,n^t/C^4]$ en un bloque doble que retenga proporciones fijas, $s\in(n^t/C,n^t]$. Para $C$ fijo suficientemente grande hay $\gg X/\log X$ primos en $(X,CX]$ por las cotas elementales de B-350. Los auxiliares y $s$ caben en todas las $F_p$ pues $a(1-u)=0.3685143<t<0.372762=b(1-v)$. Por promedio en residuos hay $\gg n^v/(\log n)^2$ productos congruentes módulo $s$ y cada factor aparece una vez a lo sumo en esa clase. Se eligen
\[
 L=\lfloor c_0n^{v-\rho_t}/\log n\rfloor,\qquad v-\rho_t=0.1062 .
\]
Los $p_i,r_i$ pasan por $1$, $N_i=p_i r_i$, y $s$ por $x_i=1+N_i$, primer sitio de la consulta ya que $r_i<s$. El índice en $e_i$ es uno.

Se reservan $\lfloor\epsilon\Lambda_{p_i s}\rfloor+1$ sitios de cada consulta fuera de $x_i$ y de las otras filas elegidas. Caben por $\Lambda_{p_i s}\asymp n^k$ y $p_ip_js>n$, con $L=o(n^k)$. Los sitios son distintos. Para ellos se usa la reserva $Q=(n^t/C^3,n^t/C^2]$. En cada $e_i$ se preparan además $\lceil(Z+1)K_{e_i}\rceil$ encargos para $V=(n^{0.371},n^{0.372}]$ repartidos desde el índice dos con multiplicidad $O_Z(1)$. Están fuera de $X_s$ por unicidad y dos progresiones de esa lista solo se encuentran en uno por coprimalidad y $N_iN_j>n$. Ambas reservas están en todas las franjas. Por $v-\rho_t+k=t$ se usan $O_{C,Z}(c_0 n^t/\log n)$ solicitudes de cada una. Se fija $c_0>0$ suficientemente pequeño después de $C,Z$.

Las dos inyecciones uniformes e independientes asignan un primo distinto a cada solicitud de su reserva, con una clase por su sitio. Los libres de $R_0$ eligen independientemente clases que evitan todos los $x_i$. Verifiqué la simultaneidad en tres pasos.

1. Se ensayan de antemano **todas** las clases de cada $w\in F_{p_i}\setminus\{s\}$ en cada fila elegida. Para la intersección $A$ con esa fila, $|A|=\Lambda+O(1)$ con $\Lambda=M_{p_i}/w$. Una solicitud externa solo puede tocarla con $\le2|A|$ primos por divisibilidad de diferencias. Si hay $m_1$ solicitudes para $D_1$ primos la probabilidad de $j$ o más aciertos externos es a lo sumo $(2\mathrm e\,m_1|A|/(j(D_1-m_1)))^j$ por exposición sin reemplazo y unión, cero si $j>m_1$. Para $j=\lceil\epsilon\Lambda/4\rceil$ es $\le2^{-j}$ con la ocupación elegida. La unión polinómica cuesta $o(1)$. Un sitio reservado previamente en $A\cap X_s$ es único por $p_iws>n$. Los encargos de $V$ ya en $A$ solo se necesitan cuando $A$ es la progresión de $e_i$, y entonces son los propios.
2. Condicionadas las inyecciones, los sucesos de los libres distintos de $w$ son independientes, de media total $\le |A|\sum_{q\in F_{p_i}}1/(q-L)\le0.013\Lambda$ por $L=o(\min R_0)$ y $\log(b/a)<0.013$. El momento exponencial a parámetro uno da exponente $((\mathrm e-1)0.013-\epsilon/2)\Lambda<0$. Simultáneamente tocan $A$ a lo sumo $\epsilon\Lambda/2$ libres con probabilidad $1-o(1)$.
3. En **todo** $R_0$, para cada sitio se aplica el primer cálculo con un conjunto unitario y $j=\lceil10\log n\rceil$, y el segundo con media $O(1)$ y ese umbral. La unión en $n$ sitios cuesta $o(1)$. Los encargos previos en el sitio suman $O_Z(1)$ y hay $\le L+1$ clases fijas en $R_0$. Así $H$ es vacío con probabilidad $1-o(1)$.

Para $r_i$ y los $Q$ asignados en su fila, los visitantes anteriores ocupan a lo sumo $L+1+3\epsilon\Lambda/4\le\epsilon\Lambda$ sitios, pues $V$ llega después de $s$ y se aplica unicidad. Se compran todos. Hay más de $\epsilon\Lambda_{p_i s}$ sitios cubiertos al llegar $s$, que se rechaza. Los $r_j$ de otras filas no pasan por $x_i$ por factorización. Los libres lo evitan y los $Q$ son mayores que $r_i$. Por tanto el primer sitio y el menor testigo disponible conservan $x_i$ con $r_i$. Los $V$ asignados dan por sí solos $\ge(Z+1)K_{e_i}$ marcas. Las restantes y las fijas suman $O_Z(K_{e_i})$, usando los tres controles. Resulta $ZK_{e_i}<m_{e_i}\ll_Z K_{e_i}=o(B)$. El grupo de estas filas cabe en una partición con $O(n^{\rho_t})$ grupos, dejando sin señalar las demás. La casilla cuesta $1/s$, con $L(L-1)$ pares ordenados y diferencia cero para $y_{e_i}=1$.

La banda libre $(n^{0.3695},n^{0.3705}]$ tiene masa recíproca positiva límite y pertenece a todas las $F_p$. Para cada sitio distinto de los $x_i$ a lo sumo $2L$ de sus primos excluyen la clase de ese sitio, de masa $o(1)$. La probabilidad de cubrirlo es al menos $1-\exp(-\log(0.3705/0.3695)+o(1))$. Como $L|P|=o(n)$ y $\sum M_p/n\to\log(v/u)$, resulta $\mathbb E\mathcal U\gg1$ y, por acotación, cabe exigir $\mathcal U\gg1$ en el suceso favorable. Esta comprobación impide interpretar el ejemplo como una sucesión de uniones pequeñas.

### Alcance del dictamen

B-218 §6 ya usa el producto y el índice, con una pérdida admisible de orden $N_*K$ en una banda de razón fija y otra cuenta de ternas ricas. B-361 cobra la primera repetición con ahorro global en las franjas indicadas, usando pocas filas por grupo y el umbral uno. No controla el $R_\beta$ global de B-218. B-350 aporta el corte y las ventanas, su lectura y B-355 la selección con energía. A.1–A.3 son del lector de B-355 y quedan reconstruidos aquí y en §2 de la fuente. B-352 aporta contexto sin transferir hipótesis de mensajes. Los grados variables y la interpolación se apoyan en B-218 y B-353 con sus lecturas.

El ejemplo de B-355 §7 tenía $m_e\le K_e$ y quedaba fuera del corte para todo $Z\ge1$. (19) pasa ese corte para cada $Z$ fijo y excluye la propuesta puntual $D_0\le n^{0.05467665}$ de B-355 (18). No impone masa lineal de primeras ni la divergencia del ejemplo relajado de B-355. La sincronización de diferencias pequeñas o de listas comunes no alcanza (9). Faltan los choques dispersos o una cota superior para la parte restante de (7).

Bastaría en toda hipotética sucesión $\mathcal U\to0$ obtener para algún $Z$ fijo una elección permitida con $E'=O(1)$ o una agrupación de A.3 con masa fija. Cualquiera de las dos contradiría respectivamente (7) u (8) con (5). Por extracción se tendría $\mathcal U\ge d>0$ eventualmente para toda asignación. En el corte $c<u$ al añadir clases de primos de $(n^c,n]$ en orden decreciente cada incidencia en $U_p$ ya está ocupada. Se cuenta una pérdida por fila aun en el mismo sitio. El exceso de incidencias $W$ satisface $W\ge n\mathcal U$. Por la suma recíproca y los $O(\pi(n))=o(n)$ redondeos, la proporción de huecos es $1+\log c+W/n+o(1)$. Con $c=\exp(-1-d/2)<1/e<u$ habría al menos $(d/2-o(1))n$ huecos y por monotonía $\limsup\varepsilon_n\le c$, sin suponer alcanzado el supremo. **La premisa suficiente queda pendiente.**

## 9. Versión, cobertura de lectura y reproducción de §8

**Objeto exacto.** Los dos archivos de la entrega integrada en `a5fb85894fd73ac8ca1cdddcacbef984a5698652` coinciden byte a byte con los del relevo de producción y la copia leída.

| Archivo de `research/packets/choques_comunes` | SHA-256 |
| --- | --- |
| [informe.md](../../packets/choques_comunes/informe.md) | `5f0c2049e45008e52a8e320c9da9c121d4daf38c6eac59435c38b50234914269` |
| [verificar.py](../../packets/choques_comunes/verificar.py) | `8c5b1520e3be1264bbe3a77f321fd2ea73ee2eb5f79d30ea433d53ddc1099c5f` |

Mi base es `04835e783230080aad9d59889fdfec56dc8c31e2`, cabeza `6e8c952306452f9271d9a58a2464b7384060dbc6` en `r20/lectura_choques361`, versiones **160/15/336**, catálogo SHA-256 `fe60a560fb38396cf44b381c61d32cd0419db6335ca26c44edb658d92ea69d05`. Solo cambia la reserva respecto de la base. Sin remoto configurado. Contrasté también `main` local `07c31e1e9e18f8ec8234eac4941c10751983912b`, **163/15/340**, sin cambios en la ficha, relevo de producción, fuentes matemáticas de esta prueba ni controles de las carpetas citadas. La asignación y esta lectura se mantienen sobre la copia indicada.

Contrasté la base de producción `4e4b6322c2d10c889f771d61fee323a5f7ea79fe`, su cabeza `662e918540eba93e2561d31caae5e376f4aaa6e2` (**159/15/329**, catálogo `e3d302f033011c5274dc83a1333db07eae7b7bb08e3bcf03d1745bc6981ebd02`) y la referencia de §8.1 `d21d90016ecfa38dcf2d45631fe3bc83815c2fc6` (**160/15/334**). Las primeras siete entradas de la tabla son las fijadas en la ficha. Las demás son antecedentes auxiliares. Cotejé los SHA-256 con los archivos locales.

| Fuente | SHA-256 |
| --- | --- |
| [Obstáculo](../../../docs/research/bottleneck-brief.md) | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| [B-355, alcance](../../packets/cuatro_posiciones/alcance.md) | `f97749078fc0d01b36ba2422dc19b00358d5f229ebbe18dfd288fc1f7a1db26e` |
| [B-355, informe](../../packets/cuatro_posiciones/informe.md) | `c985a0eb2b517196dee93904cde30ffefe986a0d037fcd94963df5aeed9dba3a` |
| [B-355, revisión y anexo](../../reviews/lectura_cuatro355/informe.md) | `996302b85ae9a8a9b4fc64f3a89030a7a3cfc775fb983faabed126a1c9b601a2` |
| [B-350, alcance](../../packets/filas_compartidas/alcance.md) | `e1cdc97cde1ef7f0f283dba0db5be006958c97b0e4cba6543eeec289bc381eb9` |
| [B-350, informe](../../packets/filas_compartidas/informe.md) | `f1d27be6682dbdff28ff1332208b26805d0373b51e4859824f4a04ed62c03eba` |
| [B-352, alcance](../../packets/sumas_en_fila/alcance.md) | `80a5d1761ece68eb8061172799f39971e9e2ad3fe66c576a75fa92455c53e2fd` |
| [B-350, revisión y anexo](../../reviews/lectura_compartidas350/informe.md) | `2e38a872829203a5833a8cfdc53123aaadc596bf89b4af14a98015f273a459e2` |
| [B-218, informe](../../packets/incidencias_altas/informe.md) | `f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d` |
| [B-218, revisión](../../reviews/lectura_incidencias/informe.md) | `c474cc48aa90f6150d54e9d42a627be7e366197b9d59973d319191d4c573feec` |
| [B-353, informe](../../packets/anclas_rigidas/informe.md) | `811480831e07b2a49520298ee5fc415e6cf97eef7f8f3be3b31941e7b650f429` |
| [B-353, revisión](../../reviews/lectura_anclas353/informe.md) | `bea887ddb474df52885ad5e5106049a86bdd00cf06433d4e75f2261e74fbd11d` |
| [B-241, informe](../../packets/curvatura/informe.md) | `a099d78eda8fa4035fe03f360f10eaf70337dac47993683ee3377fc98796d5a6` |
| [B-241, revisión](../lectura_curvatura/informe.md) | `24c30ab53861012353f361935f6d0af88c0f350988f29383af2622fb0deb495c` |

Leí las siete entradas fijadas, incluido todo el anexo de B-355. En los antecedentes auxiliares la lectura fue parcial, centrada en la revisión de B-350 §§3, 6.4, 7 y L1–L3, B-218 §6 y apéndice con su revisión §§3.1–3.3, 5–6, B-353 §§3–6 con su revisión §3, y B-241 §§2–5 con su revisión §§2–4. Las premisas usadas de estos pasos se reconstruyen arriba. También cotejé la ficha, los relevos y la evidencia de B-361 y antecedentes, el estado, el obstáculo y las instrucciones de la ronda.

### Programas de producción y antecedentes

Python 3.12.14 y Git 2.56.1. Desde la raíz sustituí `RUTA` por cada programa y ejecuté por separado, con máximo de siete segundos de pared y CPU y espacio de direcciones de 2 000 000 000 bytes por ejecución.

```sh
python3 -B RUTA
python3 -B -O RUTA
python3 -B RUTA --self-test
python3 -B -O RUTA --self-test
```

Reproduje los diez programas de §8.2, las seis producciones `choques_comunes`, `cuatro_posiciones`, `filas_compartidas`, `sumas_en_fila`, `anclas_rigidas`, `incidencias_altas` con `research/packets/NOMBRE/verificar.py` y las cuatro lecturas `lectura_cuatro355`, `lectura_compartidas350`, `lectura_incidencias`, `lectura_anclas353` con `research/reviews/NOMBRE/control.py`. Los cuarenta modos dieron los códigos esperados 0 y 10, prefijos `CONTROL_OK` y `VIOLATION:` respectivamente, salida idéntica en bytes con y sin `-O` y error estándar vacío. Máximos observados de 2,743 s y 97 924 KiB. Coinciden los prefijos de las huellas de los nueve antecedentes de la tabla de §8.2. Para B-361 salen exactamente las dos líneas literales de §8.2, con SHA-256 `3f6efb81aa8d9c1a814c1ddf60ad830b2b828f94d7d8f21ea82a81f6247c482d` y `bf5de4b5445473198f58fb233ebb5dc2a880a59f670e2f1a5544dda037aaccc5`. El primer valor coincide con el recibo.

Revisé el alcance del ensayo del autor. Los 5289 polinomios y 5698 mallas son pruebas finitas de la aritmética. Los menores de órdenes seis y diez distinguen la rama simple de la cúbica, la mezcla de ramas y el punto triple de la cuártica. La consulta de $10^6$ ensaya (17a) y (18b) fuera de las bandas. El ejemplo de $10^{19}$ con diferencia $2890s$ comprueba las dos franjas reales, 6248 testigos, cupo 6247, grados y 105601 y 105631 marcas. La mutación detecta el olvido del segundo origen. Estos controles no prueban (13), la uniformidad de la poda ni la multiplicidad creciente de (19).

### Control independiente

Usé las mismas cuatro órdenes con `RUTA=research/reviews/lectura_choques361/control.py`. [Programa](control.py) de SHA-256 `e52fa4cefc628ce137fcc42d1694b02c645d60e94bdac4ef9794c9559794558f`. Máximos observados de 1,649 s y 32 680 KiB. Salidas respectivas de códigos 0 y 10, sin error estándar, idénticas con y sin optimización.

```text
CONTROL_OK 35640 16384 (173570, '1/2500', '6197/5000000') (2060, 13550, 28430, 95) 14707 (131418, 6174, 6267, 114832, ((115002, 1040), (114999, 16), (8245, 1040), (7256, 15)))
VIOLATION: extremos (0, 1) 0 1 0 0 1
```

SHA-256 de las salidas `fb4b12c2311bf86606e235b7c62156c5a9b512f84f5b408d3c967976b0d13bd0` y `8ce432fb47c53aca9cc9c47a8a91c8c76e72cb9f06937b406b1451ddd2df21e6`.

* Se cuentan las tiras de monomios y los márgenes de exponentes con fracciones. Para el anexo del lector se prueban 35640 casos con índices repetidos, distintas ventanas y empates, y 16384 casos de selección por entradas en grafos dirigidos. La mutación elimina el extremo derecho. Con índices $0,1$ y salida cero pierde la única llegada lejana.
* En la consulta local $p,q,s=101,5009,5011$ se prueban seis candidatos con cupo compartido, cinco impactos de desplazamientos $8,8,9,12,36$ y uno sin impacto. Hay 2060 vetos verdaderos en el ensayo de (17a). Se comprueba la expansión triangular y la separación de pares de direcciones en coeficientes exactos de $\mathbb Z[X]/(X^s-1)$, despejando denominadores. Las sumas de coeficientes 13550 y 28430 no estiman la cancelación en una raíz primitiva. Es una prueba local de identidades, sin exigir el corte. También se ensayan 14707 coeficientes del núcleo real del anexo para $2\le H,H'\le34$, por diferencias segundas.
* Para otra realización verdadera tomo $n=10^{19}$, $p,p'=9880177,9880183$, $r,r'=9988339,10071233$ y $s=10245007$. Las dos $F_p$ coinciden con 131418 primos por criba y comparaciones enteras, $p'r'-pr=79948s$. Las filas y auxiliares pasan por uno y $s$ por $x=1+pr,\ x'=1+p'r'$. Busco sitios distintos $x+ips,\ x'+jp's$ con $ip-jp'\equiv79948\bmod w$. Los testigos comunes, hasta el índice 6267 contado desde cero, se compran por $16w\cdot\#\{\text{anteriores}\}\le\min M_p$, igual que los auxiliares. Con el primer sitio hay 6175 cubiertos en cada consulta, superando el umbral de cupo 6174. En cada primer sitio el único visitante anterior es el auxiliar correspondiente.
* Para 114832 primos posteriores encuentro por Euclides $i,j$ positivos con $ipr\equiv jp'r'\bmod w$ y ambos sitios en el intervalo. Todos los libres pasan por cero. En las cuatro progresiones se recorren los primos de la franja, sumando sus grados por sitio salvo el visitante que define la progresión. Fuera de la franja en $R_0$ bastan tres divisores por sitio y las dos filas. Incluso sumando esas cinco unidades y el visitante fijo, el máximo queda bajo $n^{0.190}$. Las progresiones pasan (1) con $Z=1$ y hasta $C_1=C_2=1$ por $\log n<57$ y el bloque de extremo inferior $2^{23}$. Con orígenes en índices $7,2$, los índices relativos de las dos primeras pasan a $-6,-1$, diferencia cinco. Se cotejan (3) y una imagen cuadrática de (14). Esta realización es de dos filas y no mide $\mathcal U$.

```sh
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_choques361/control.py
git diff --no-index --check /dev/null research/reviews/lectura_choques361/informe.md
python3 tools/check_public.py
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/choques_comunes --strict-warnings
python3 -B tools/verification/packet_gate.py check --packet-dir research/reviews/lectura_choques361 --allow-no-receipt --strict-warnings
```

`git diff --check` terminó con estado 0. Las dos comparaciones de archivos nuevos dieron 1 por la diferencia, sin diagnósticos. El control público terminó con estado 0 y devolvió `3178 archivos, 531 módulos, 332 lemas y objetivos, 221 investigaciones y 5 reservas. Control local OK.` Las dos comprobaciones de formato dieron `PASS`, cero errores y avisos. Para la producción se cotejó el recibo y para la lectura solo la forma del verificador, sin recibo. En ambas se omitió el manifiesto de constantes. Son comprobaciones locales de la copia y del comportamiento finito. No se modificó ni se ejecutó Lean.

## Anexo del lector · Otra condición suficiente con direcciones separadas

**Propuesta independiente, fuera del dictamen.** El ensayo de §8.3 de la fuente deja los centros de frecuencia intermedia para las direcciones iguales. Propongo cambiar las listas de (18c). En esta variante se pueden quitar de la expansión **todos** los pares de direcciones iguales y hasta los de distancia modular $\le n^{0.020}$, independientemente de la frecuencia del centro. El coste es que las listas nuevas pueden usar información de las primeras elegidas como llegadas. También cambia el factor que multiplica a la energía en la minoración. La prueba no controla la suma de §8.3 en las listas originales.

### A. Retener pocas etiquetas de llegada por pareja

Fijo $t=0.369$, $k=k_t=0.2628$, $\eta=0.003$ y $Z\ge1$ fijo. Supongo una sucesión $\mathcal U\to0$. Tomo los caminos propios con las dos etiquetas restringidas y los recortes de §6.3, permitiendo además las podas anteriores ya fijadas. Considero caminos individuales antes de vetos dependientes de un primer camino en el segundo momento. Sea $a_e$ el número de primeras de $e$ en la subfranja antes de las podas opcionales, después de los cortes de §1. Por los cupos $\sum a_e\le(\epsilon T(t)+o(1))n$.

Si $P_e^{\circ}$ es el número de caminos retenidos en $e$ en esta etapa, de §§1, 2, 5–7 de esta lectura se obtienen $b_e,L_e'\ge0$ con
\[
 P_e^{\circ}\ge b_e^2-L_e',\qquad \sum b_e/n\ge\epsilon T(t)-o(1),\qquad
 \sum_e L_e'/K_e=O(n).
\]
En efecto, para $b_e$ tomo $b_e^*$ descontando las retiradas de primeras, el peor coste por salida cuando se usó ese método y truncando en cero. En $L_e'$ incluyo las retiradas cargadas directamente a $D$, incluidas las de las listas de §6.3. No se convierte una pérdida acotada en $D$ en una cota por salida.

En cada $e$ elijo **un solo** conjunto $B_e$ de hasta $k_e^\circ=\lceil K_e n^\eta\rceil$ etiquetas de llegada de entre sus $a_e$ primeras, común a todas sus consultas. Tomo las que reciben más caminos de los $P_e^{\circ}$, desempatando arbitrariamente. Para $a_e>0$ conservan al menos una fracción
\[
 \min(1,k_e^\circ/a_e)\ \ge\ \frac{K_e}{K_e+a_e n^{-\eta}}
\]
de esos caminos por promedio. Si $a_e=0$ se toma el vacío. Sea $D_B$ el peso normalizado de los caminos que terminan en las etiquetas elegidas. Se deduce
\[
 nD_B\ge\sum_e\frac{b_e^2}{K_e+a_e n^{-\eta}}-O(n),\qquad
 (\epsilon T(t)-o(1))^2
 \le (2\mathcal U+(\epsilon T(t)+o(1))n^{-\eta})(D_B+O(1))
\]
por Cauchy sobre las parejas compradas y (5). En particular $D_B\to\infty$. Con $E_B$ el segundo momento de esos caminos y $\sigma_{pq}$ original, la misma diagonal de §1 da
\[
 \liminf(\mathcal U+n^{-\eta})^2 E_B\ \ge\ \epsilon^4T(t)^3/4 . \tag{L1}
\]
Aquí $\epsilon T(t)<2$. También valdría para la parte permitida de estos pares por §6, pues al fijar las listas de llegadas se conserva la cota absoluta de los $c_s$ para los vetos en el segundo camino. Para el argumento siguiente basta $E_B$.

Hay una elección más simple si solo se parte de las primeras restringidas y su ventana, antes de las retiradas de coste $O(1)$ en $D$. Basta tomar las primeras y las últimas $k_e^\circ$ en orden de índice, hasta $2k_e^\circ$ en total. Fuera de una ventana centrada hay un prefijo y un sufijo, luego cada salida conserva al menos $\min(b_e^*,k_e^\circ)$ llegadas lejanas. Con al menos $b_e^*$ salidas se obtiene la misma desigualdad usando $b_e^*\le a_e$. Las retiradas de coste acotado en $D$ se pagan después. El argumento por número de entradas evita depender de esta estructura al permitir otras exclusiones por salida.

### B. Quitar de la expansión las direcciones cercanas

En cada consulta parto de las $\mathcal R_s$ originales de §6.3. Para cada $r\in\mathcal R_s$ tomo $W_{r,s}\subset\mathbb Z/s$ con $O(n^\alpha)$ direcciones, $\alpha=0.020$, incluyendo $u_{r,s}$. Puede ser el intervalo circular de radio $\lfloor n^\alpha\rfloor$ alrededor de esa dirección. Defino
\[
 h_{r,s}=\#\{r'\in\mathcal R_s:u_{r',s}\in W_{r,s}\},\qquad
 \mathcal R_s'=\{r\in\mathcal R_s:h_{r,s}\le n^{0.05}\ \text{o}\ s\in B_{(p,r)}\}.
\]
El recuento $h_{r,s}$ se hace **antes** de adelgazar las listas. Por §7 se tiene $h_{r,s}\ll n^\alpha\sqrt m$. Todo camino usado en $E_B$ sigue representado en las listas nuevas, aunque estas puedan contener candidatos sin llegada. Aplicando directamente el núcleo de §7 en ellas se obtiene
\[
 E_B\ll1+\frac1n\sum_{p,q}\Lambda^{-2}\sum_{s,j}|A'_{p,q,s,j}|^2 ,
\]
con $A'$ definido como en (18c) usando $\mathcal R'_s$. No se usa monotonía de la energía de Fourier bajo supresión de sumandos.

Expando los cuadrados y separo los pares ordenados $r,r'\in\mathcal R'_s$ para los que $u_{r',s}\in W_{r,s}$. Cada coeficiente tiene módulo a lo sumo uno y hay $\le s/\Lambda$ frecuencias por $s$. Para $h_{r,s}\le n^{0.05}$ se cuentan $\le m n^{0.05}$ pares en cada $s$. En los otros, por cada $r$ hay a lo sumo $O(n^{\kappa_++\eta})$ etiquetas $s$ por $B_{(p,r)}$ y a lo sumo $O(n^\alpha\sqrt m)$ segundos auxiliares por etiqueta. Antes de dividir por $\Lambda^2$, la suma de los módulos de **todos los términos separados por consulta** es
\[
 \ll \frac{m n^{2t+0.05}}{\Lambda}
 +\frac{m^{3/2}n^{t+\kappa_++\eta+\alpha}}{\Lambda}
 \ll n^{-0.0004}\Lambda^3 .
\]
En efecto $m\le\Lambda$, $\Lambda\gg n^k$, $3k-2t-0.05=0.0004$ y $5k/2-t-\kappa_+-\eta-\alpha=0.0012394$. Al normalizar y sumar el error es $o(1)$ por $\sum\Lambda=O(n)$.

Por tanto, si $F_{pq}$ es la **suma de las partes reales** en la expansión de $\sum_{s,j}|A'_{p,q,s,j}|^2$ solo para $u_{r',s}\notin W_{r,s}$, (L1) obliga a que $n^{-1}\sum_{p,q}\Lambda^{-2}F_{pq}$ tienda a infinito en una sucesión $\mathcal U\to0$. Bastaría una cota superior $O(1)$ para esta suma normalizada en una elección admisible. El intervalo circular elimina en particular todos los centros de frecuencia intermedia **en este criterio modificado**. No se ha acotado la parte de direcciones separadas. Tampoco se ha probado (L1) con $\mathcal U^2$ en lugar del factor ampliado.

### C. Las distancias exteriores tienen signo favorable

Para $W_{r,s}$ circular, fijo un par, $H=H_{r,s}$, $H'=H_{r',s}$, $M=\min(H,H')$, $K_*=\max(K_{(p,r)},K_{(p,r')})$ y $z$ el representante de menor módulo de $u_{r,s}-u_{r',s}$. Su contribución real tras sumar las frecuencias es
\[
 V(z)=\sum_{j=1}^{M-1}a_j\cos(2\pi jz/s),\qquad
 a_j=(1-j/H)_+(1-j/H')_+\quad(j\ge0).
\]
Con $c_l=a_{l-1}-2a_l+a_{l+1}$ para $1\le l\le M$, se tiene $c_l\ge0$ por la cuadrática convexa hasta $M$ y $c_M=a_{M-1}$. Además $\sum c_l=1-a_1\le2/M$ y $a_j=\sum_{l>j}(l-j)c_l$ por telescopado. Luego si $z\ne0$,
\[
 0\le 1+2V(z)=\sum_{l=1}^M c_l\left|\sum_{i=0}^{l-1}e_s(iz)\right|^2
 \le \frac{s^2}{2M|z|^2}\le\frac{8sK_*}{|z|^2}.
\]
La última cota usa $M\ge s/(16K_*)$ eventualmente y la anterior $\sin(\pi|z|/s)\ge2|z|/s$. Por tanto $V(z)\le-1/18$ si $|z|\ge3\sqrt{sK_*}$. En esta variante bastaría controlar la suma normalizada con signo de la zona
\[
 \lfloor n^{0.020}\rfloor< |z| < 3\sqrt{sK_*}\ll n^{0.3163803}.
\]
Las distancias exteriores pueden descartarse en una cota superior, aunque hacerlo puede perder una compensación importante. Este argumento requiere sumar primero en $j$.

**Primer paso siguiente.** Separaría en la zona pendiente los bloques de $H,H'$ comparables, con $|z|\le s/\min(H,H')$, y mediría el exceso de la suma de $1+2V(z)$ sobre el número de pares. Una cota $O(\Lambda^3)$ para ese exceso por consulta en conjunto con los demás bloques interiores bastaría. Si la parte positiva por sí sola supera ese orden, el contraste inmediato es conservar la resta del número de pares también en los bloques exteriores, donde se ha probado el signo, antes de promediar en $p,q$. La cota suficiente conjunta y el margen constante siguen abiertos.
