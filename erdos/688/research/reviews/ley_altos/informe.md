# B-167 · Revisión de la ley por encima de la raíz

Codex, dictamen_altos, revisor independiente de poisson_altos, 26 de diciembre de 2026. Encargo B-167:reviewer sobre [B-163](../../packets/poisson_altos/informe.md), §§4–6. Clave de reserva `abb5d9c691da6b186c6ebbd96936226651436819767aeaab2ee0bca12cedbc46`.

## Alcance fijado al inicio

Para $1/2<a<b<1$ fijos, una oferta aleatoria de clases por cada primo $n^a<p\le n^b$ en orden fijo y cota condicional uniforme (1), compruebo si (4) y (7)–(9) implican (2), (3) y (13) para **toda reselección posterior**, y las restricciones (14)–(16) sobre los huecos en el #688. Primer ensayo, reconstruir la elección de un representante de energía mínima y la transferencia en los dos sentidos con la fila propia borrada. Intento de refutación, concentrar las colisiones en puntos excepcionales, forzar dependencia entre ofertas, o gastar el margen de exponentes en el último bloque. El criterio de parada es una prueba con todos los errores uniformes y los dos umbrales certificados, o la localización del primer fallo y del alcance que sobrevive.

**Dictamen favorable dentro de las hipótesis.** En la fuente fijada no hallé un salto en los §§4–6. Bajo (1) y las entradas de §§2–3, el segundo momento en (2) es uniforme en banda interior, (3) da una ley conjunta con un perfil bajo libre y (13) da además la ley ponderada con las omisiones indicadas. En $c=9/25$, con probabilidad tendente a uno, toda asignación de hasta $n/50000$ huecos debe tener masa de aciertos altos $s_C<0{,}062107466$. Con (16) para los fallos altos, con cota fija, se obtiene $s_C<0{,}021671686$. Ninguna de las dos cotas obliga a que una elección libre acierte los menús. El §7 de este dictamen deja una variante de la codificación para revisión separada.

## 1. Fuentes, hipótesis y entradas

Reserva sobre `1d328c6fcf178428fd56e3b7dadd31b6f5f4a525`. Copia `r20/dictamen_altos` en `e88682f2ee7b8d564e8b0b478c03dd06b24a55d5`, versiones de estado, prioridades y catálogo 18/5/24. La diferencia desde la reserva solo añade registros en el catálogo. Referencia local `main` idéntica al inicio, sin remoto. Cotejé los relevos y asignaciones, y selectivamente el diario y los intentos.

| Fuente | SHA-256 |
|---|---|
| [B-163, informe](../../packets/poisson_altos/informe.md) | `64ca29e0b7791f6f7235b0c9855a1445427f892a34943caa4929231247cbb5b0` |
| [B-163, control](../../packets/poisson_altos/verificar.py) | `af6abbe044b7ec15a804b6f4e3812f50fa6c9fef22553a0a721bdee79cbc61b9` |
| [B-163, recibo](../../packets/poisson_altos/gate0_receipt.json) | `13b5b4af7a86f2ca18e081225bf03db008b2ee694113b54f794b8a0a7a552643` |
| [B-161](../../packets/marcas_exactas/informe.md) | `e1ad53ddf9806c306e6b7d940b0a5b40ea15d0bc18258c38cf7b43c270383a0d` |
| [B-162, dictamen](../ley_grado/informe.md) | `d0dcbe32decdc536386834a63f7f60c7b88d40d74b1175cdb192f12181aec2a1` |
| [B-162, alcance](../../packets/marcas_exactas/ley.md) | `93a8a4da7c1987ad51e3f64f160e8926fde1e4829fd73d5e02d1bf54915abcc6` |
| [B-79](../../packets/menus/informe.md) | `74aaed4a3720994891678a88c74c7f2460a8fcd12f1d5a0f9b24098db7e1e812` |
| [B-75](../../packets/universales/informe.md) | `b358516a0e6cc2201b08345abf5568a495cc6158fa62519ef20eef7cef39bef9` |
| [B-102](../../packets/distancia/informe.md) | `b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9` |
| [B-72, comienzo del §1](../../packets/adversaria/informe.md) | `ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1` |

Leí completos los dos ficheros sometidos a revisión, los demás informes y el alcance de la tabla, salvo B-72, donde leí la deducción de la masa y el comienzo de las estimaciones. El antecedente para el muestreo es B-161 §5.2, con B-102 §2 como comparación. Para el corolario que usa primos bajos se requiere B-161 §7 bajo B-162. B-79 §§5–7 permite contrastar los presupuestos y el ajuste por un centro. Los pasos de B-75 y B-79 de una sola escala no se suman sin más sobre las escalas.

Uso $E$ para media en $I=\{1,\ldots,n\}$ y $\mathbb P,\mathbb E$ para los sorteos. Sea $\mathcal P$ la familia completa de primos en $(n^a,n^b]$, $1/2<a<b<1$ fijos. Por cada primo se sortea un menú en un orden fijo arbitrario. Para todo $p,z$ se exige casi seguramente
$$
 \mathbb P(z\in\mathcal M_p\mid\mathcal F_{p-})\le\beta_n n/p^2,\qquad
 \beta_n=o(1)
$$
con cota determinista común y $\mathcal F_{p-}$ toda la historia anterior. Tras ver **todos** los menús se elige $C\subseteq\mathcal P$ con una sola clase ofrecida por primo elegido, permitiendo omisiones y menús vacíos. Los otros perfiles que se declaren libres también se eligen entonces. Escribo $X_{p,z}=\{x\in I:x\equiv z\bmod p\}$, $X_p$ para la clase concreta de cada perfil, $D_A=\sum_{q\in A}1_{X_q}$ y $s_A=\sum_{q\in A}1/q$. Los $o(1)$ aleatorios se entienden en probabilidad para el supremo sobre lo permitido, con los parámetros fijos indicados en cada paso. Para convertirlos en cotas deterministas con alta probabilidad se toman umbrales crecientes de $n$ a partir de los cuales la probabilidad de superar $1/j$ ya es menor que $1/j$.

El recuento individual da $|ED_A-s_A|\le |A|/n$. Para $0<l<h\le1$ con $l$ separado de cero la masa de $(n^l,n^h]$ es $\log(h/l)+O_l(1/\log n)$. En efecto, cada potencia prima en $(m,2m]$ aporta su logaritmo del primo a $\log\binom{2m}m$, lo que por intervalos diádicos da $\psi(x)=\sum_{p^j\le x}\log p=O(x)$. Al desarrollar $\log(\lfloor x\rfloor!)=x\log x+O(x)$ por factores primos, el redondeo cuesta $O(\psi(x))$. Queda $\sum_{p\le x}(\log p)/p=\log x+O(1)$ porque las potencias de exponente al menos dos cuestan $O(1)$ tras dividir por $x$. Sumación parcial da la masa y separar en $\sqrt x$ da $\pi(x)\ll x/\log x$. En particular $ED_A\le2$ para $A\subseteq\mathcal P$ y $n$ grande.

**Entrada exacta de §§2–3, sujeta a dictamen separado en B-163.** Para $T_{p,z}g=pE(1_{X_{p,z}}g)$ se dispone de (4) para una misma función real $g$ en toda la banda,
$$
 \sum_{p\in\mathcal P}\frac n{p^3}\sum_z|T_{p,z}g-Eg|^2\ll_a Eg^2 .
$$
Es determinista. Puede evaluarse en una función elegida al final. Para listas **prefijadas** $\mathcal L_p$ en un conjunto determinista de primos $G$ con $p\ge P$, el coste es $A_{\mathcal L}=\beta_n\sum_{p\in G}n|\mathcal L_p|/p^3$. Con $H_p=1_{\mathcal M_p\cap\mathcal L_p\ne\varnothing}$ se tiene
$$
 \mathbb P\{\textstyle\sum_{p\in G}H_p/p>2A_{\mathcal L}+r\}
 \le e^{-Pr/2}.
$$
En efecto, $\mathbb E\prod(1+PH_p/p)\le\exp(PA_{\mathcal L})$ por la unión condicional, iterando en el orden fijo. Se usa $\log(1+x)\ge x/2$ para $0\le x\le1$. Esto justifica (7) incluso en el último bloque truncado. Para las listas de discrepancia $>t$ de $g$ el coste es $\ll_a\beta_n Eg^2/t^2$ por (4). Para indicadores se sigue (9) por unión sobre las máscaras prefijadas cuando $\log(1+|\mathcal Y|)\le n^{u-\gamma}$, $P=n^u$, $\gamma>0$ fijo. Se toma $r=t>0$ fijo y después arbitrariamente pequeño, usando $T_{p,z}1_Y\le2$. No se condiciona en la subfamilia seleccionada.

## 2. Palabras, mínimo y absorción de la energía

Primero tomo $G=\mathcal P\cap(n^u,n^v]$ con $a\le u<v\le b$, $v-u<1-b$, $Y=I$, $f=1_{I\setminus R}D_A$, $|R|\le1$, y $A\subseteq\mathcal P$ libre, incluso con clases distintas de las de $C$. Sean $m=Ef$, $M=Ef^2$, $K=|\mathcal P|$, $L=n^{b+v-1}$, $0<\eta<1$, $\epsilon=\eta/100$, $\eta\le t\le L$. En la consulta $f_{-p}$ se suprime solo la fila de $p$ en $f$. **La media de referencia sigue siendo $m$**. Si $K=0$ no hay nada que probar.

Elijo $q$ uniforme en $\mathcal P$. La observación de una consulta $p,z$ es cero en el símbolo vacío ($q\notin A$) y si $q=p$. En otro caso vale $(Kp/n)|(X_q\setminus R)\cap X_{p,z}|$. Su esperanza auxiliar es $y=T_{p,z}f_{-p}$ y está en $[0,L]$, ya que $pq>n$ impide dos coincidencias. Para $|s|\le1/2$, convexidad de la exponencial entre cero y $L$ da
$$
 \mathbb E e^{s(V-y)/L}\le e^{y(e^s-1-s)/L}\le e^{ys^2/L}.
$$
Con $k=\lceil100\epsilon^{-2}(L/t)\log(2n)\rceil$ extracciones independientes y $s=\pm\epsilon/2$, cada cola de $|\widehat y-y|>\epsilon(t+y)$ cuesta a lo sumo $\exp(-k\epsilon^2(2t+y)/(4L))$. Basta unir sobre menos de $n^2$ consultas. Así **existe** una palabra para cada perfil, sin coste probabilístico en el sorteo real.

El registro contiene la palabra con las etiquetas necesarias, $R$ y $\lfloor16m/\eta\rfloor$. La fibra de perfiles compatibles con (11) y ese registro es finita. En cada fibra no vacía se escoge de antemano un minimizador de $Ef^2$ y se fija cualquier desempate. Si el perfil real utiliza tal palabra, pertenece a esa fibra, luego $M'\le M$ y $|m'-m|<\eta/16$. No se exige que las clases del minimizador hayan sido ofrecidas. Por (11) a ambos lados,
$$
 (1-\epsilon)|y-y'|\le2\epsilon(t+y'),\qquad
 |y-y'|\le4\epsilon(t+y').
$$
La última también vale intercambiando las primas. Si $|y'-m'|\le t/2$, entonces $|y-m|/t\le1/2+1/16+0{,}14<1$, usando $m'\le2$, $\eta\le t$ y $\eta<1$. Es la transferencia que exige (12).

Marcamos las clases con $|T_{p,z}f'-m'|>t/2$ y, para $t<4$, la clase propia del representante si la tiene. Fuera de esta clase se tiene $T_{p,z}f'=y'$. Para $t\ge4$ una desviación estricta $>t/2$ en $y'$ solo puede ser positiva, por lo que reponer una fila no negativa la conserva. El coste adicional para $t<4$ es $O(\beta_n n^{1-2a})$, absorbido en $O_a(\beta_n(1+M')/t^2)$ por $t^2<16$. El mínimo permite reemplazar $M'$ por $M$ sin acotar ninguno de los dos a priori.

El logaritmo del número de registros para $t$ fijo es $O_\eta((L/t)\log^2(2n))$, pues el alfabeto y el registro auxiliar tienen tamaño polinómico. Para $0<\kappa<1-b-(v-u)$ se aplica (7) con $P=n^u$, $r=n^{-\kappa}/t$. El cociente del exponente $Pr/2$ entre el coste logarítmico crece al menos como $n^{1-b-(v-u)-\kappa}/\log^2(2n)$ salvo constante. Incluso en $t=L$ el exponente crece como una potencia. Se unen los niveles $t=2^j\eta\le L$. El caso límite $v-u=1-b$ perdería esta justificación.

Para cualquier $J\subseteq G$ elegido en menús y cualquier perfil libre, los $p$ con $\Delta_p=|y_{p,b_p}-m|>t$ están entre los aciertos de las listas del registro, cuyo coste ya se controló simultáneamente. Esto da (12), con $M$ del perfil real. Como $\Delta_p\le L$ eventualmente,
$$
 \sum_{p\in J}\frac{\Delta_p}p
 \le\eta s_J+\sum_t2t\sum_{p\in J:\ \Delta_p>t}\frac1p
 \le\eta s_J+O_a\big(\beta_n(1+M)/\eta+n^{-\kappa}\log(2n)\big).
$$
La desigualdad cubre la igualdad en un nivel mediante el anterior o el término $\eta$. Dividir por $1+M$, fijar $\eta$ y hacerlo arbitrariamente pequeño da (10) para $Y=I$.

Parto $(a,b]$ en un número **fijo** de intervalos de ancho $<1-b$. Tomo $A=C$ con sus propias clases, $R=\varnothing$, $J=C\cap G$ en cada grupo. Para $d=D_C$ se obtiene exactamente
$$
 \sum_{p\in C}p^{-1}T_{p,b_p}f_{-p}=E[d(d-1)]
$$
porque en una posición de grado $d$ se cuentan $d$ elecciones de la primera fila y $d-1$ de la segunda. Así, con $\rho=o_{\mathbb P}(1)$ uniforme,
$$
 |M-(1+s_C)Ed|\le\rho(1+M),\qquad
 M\le\frac{(1+s_C)Ed+\rho}{1-\rho}\quad(\rho<1).
$$
En $\rho\le1/2$ resulta $M=O(1)$. Sustituir en la primera desigualdad y usar $Ed=s_C+O(n^{b-1})$ prueba $Ed^2=s_C+s_C^2+o_{\mathbb P}(1)$. La estimación ya se aplica a cualquier subgrupo elegido posteriormente, también si su masa es $o_{\mathbb P}(1)$. No se ha usado aún el paso con máscaras.

## 3. La transferencia inversa evita pagar por cada bloque

Ahora $u>a$, $Y\in\mathcal Y$ como en (9), $L_n=\log(2n)$,
$$
 f=1_{I\setminus R}\sum_{q\in A}1_{X_q\setminus Z_q},
 \qquad |R|\le n^a,\quad Z_q\subseteq X_q,\quad
 \sum_q |Z_q|\le K_1 n/L_n^4,\quad Ef^2\le K_0
$$
con $K_0,K_1$ fijos. El perfil, máscara y omisiones concretas pueden depender de todos los menús. Para $m=E(1_Yf)$, $y=T_{p,z}(1_Y f_{-p})$ basta $t=\eta$.

En $(P,2P]\cap G$ con $P=n^u2^j$ uso $L_*=2KP/n$. Como $K\ge n^a s_{\mathcal P}$ y $s_{\mathcal P}\to\log(b/a)>0$, se tiene $L_*\to\infty$ incluso al inicio. El muestreo del §2 con el nuevo techo usa $k\ll_\eta KPL_n/n$ símbolos. Se guarda $Z_q$ por aparición de $q$. El número esperado de puntos guardados es $(k/K)\sum|Z_q|\ll_{\eta,K_1}P/L_n^3$. Si es cero no hay coste. En otro caso la probabilidad de superar el doble es a lo sumo $1/2$ y (11) falla con probabilidad $o(1)$. Hay una palabra que satisface ambas cotas.

Incluidos $R$, $Y$, la media discretizada, las longitudes y las listas, el logaritmo del número de registros es
$$
 O_{\eta,K_1}\big(KPL_n^2/n+P/L_n^2+n^a L_n\big)
 +\log(1+|\mathcal Y|)=o(P/L_n^{3/2}).
$$
Los términos al dividir por $P/L_n^{3/2}$ quedan acotados salvo constantes por $n^{b-1}L_n^{7/2}$, $L_n^{-1/2}$, $n^{a-u}L_n^{5/2}$ y $n^{-\gamma}L_n^{3/2}$. La tercera cota explica el margen $u>a$. El último bloque puede contener un solo primo o ser vacío. Se usa $P$ como cota inferior, sin presuponer una longitud mínima del bloque.

En cada registro se prefija un representante admisible y se marcan, como antes, su propia clase y las de discrepancia completa $>\eta/2$. Basta cualquier representante. La unión en (7) con $r=L_n^{-3/2}$ absorbe los registros y los $O(L_n)$ bloques. Una vez en este suceso, cada perfil real puede elegir en cada bloque una de sus palabras. La transferencia directa cubre las discrepancias $>\eta$. Para sumar costes hace falta la inversa. Si $|y-m|\le\eta/4$,
$$
 |y'-m'|/\eta\le1/4+1/16+(4/100)(2+5\eta/4)<1/2 .
$$
Por tanto, fuera de **las dos** clases propias, una marca implica $|T_{p,z}(1_Y f)-m|>\eta/4$. Una clase corresponde a la diferencia entre el representante y su consulta suprimida, la otra a la diferencia entre la consulta real y la función completa. El control negativo del §8 prueba que no se puede borrar esta segunda excepción en la inclusión.

Así, aunque los representantes varíen, para sumar se usa una sola $g=1_Y f$ real. Por (4),
$$
 \sum_{\text{bloques}} A_{\mathcal L}
 \ll_a\beta_n(K_0/\eta^2+n^{1-2a}),\qquad
 \sum_{\text{bloques}}r=O(L_n^{-1/2}).
$$
Para $\eta$ fijo esto da masa $s_{J_*}=o_{\mathbb P}(1)$ al subgrupo elegido con discrepancia $>\eta$. El §2 da a la vez $ED_{J_*}^2=o_{\mathbb P}(1)$ y por positividad y Cauchy la parte excepcional de (10) cuesta
$$
 E(fD_{J_*})+2s_{J_*}\le\sqrt{K_0 ED_{J_*}^2}+2s_{J_*}=o_{\mathbb P}(1).
$$
Sumar $\eta s_J$ y tomar $\eta$ arbitrariamente pequeño termina la prueba. Aplicar (4) por separado a los representantes solo daría un coste potencial de orden $\beta_n\log n$ para $\eta$ fijo.

## 4. De los grupos a las leyes (2), (3) y (13)

Sea $H$ cualquier perfil libre de primos $\le n^a$, con una clase por primo usado, $Y_0=\{D_H\in S\}$ para cualquier conjunto de niveles, incluido todo $I$. Tomo $f=1$ o el peso del §3 con $A=B\subseteq\mathcal P\setminus C$. En este último caso $f_{-p}=f$ para toda fila consultada de $C$. El objetivo es
$$
 \sum_{j\ge0}|E(f1_{Y_0}1_{D_C=j})-E(f1_{Y_0})\pi_{s_C}(j)|=o_{\mathbb P}(1),
$$
con $\pi_s$ la ley de Poisson de media $s$.

Para $m$ entero grande fijo pongo $\Delta=(b-a)/m<1-b$ y en cada $(w,w+\Delta]$ de exponentes retengo $(w+\Delta/m,w+\Delta]$. Los primos del grupo empiezan estrictamente por encima de $n^{w+\Delta/m}$, incluidos los del primer grupo. Los de $H$ y de los grupos anteriores retenidos son $\le n^w$. Denoto sus grados respectivos por $D_H,D_0$. Se pueden prefijar todas las máscaras $Y_0\cap\{D_0\in S'\}$ con logaritmo del número $O(n^w\log n)$, contando a lo sumo dos perfiles con $n^w$ etiquetas y dos conjuntos de niveles entre cero y $\lfloor n^w\rfloor$. Cabe $\gamma=\Delta/(2m)$ en (9). El orden de grupos sirve para analizar la ley y puede ser diferente del de exposición de los menús. Por Mertens, la masa retirada es $O_a(1/m)+o_m(1)$ y cada masa seleccionada retenida $s_i$ es $O_a(1/m)+o_m(1)$, en particular $\le1$ eventualmente.

Sean $d_i$ el grado añadido, $\nu(k)=E(f1_{Y_0}1_{D_0=k})$ y $\sigma(k)=E(f1_{Y_0}1_{D_0=k}d_i)$. En toda máscara anterior, (9) para $f=1$ o (10) del §3 para el peso dan $|\sigma(S')-s_i\nu(S')|=o_{\mathbb P}(1)$. Tomar por separado los dos signos da
$$
 \|\sigma-s_i\nu\|_1\le 2\sup_{S'}|\sigma(S')-s_i\nu(S')|=o_{\mathbb P}(1).
$$
No se multiplica el error por el número de grados posibles.

En una posición con grado anterior $k$ y añadido $j$, la medida linealizada $\nu+\tau\sigma-\sigma$ aporta, salvo el peso, $(1-j)\delta_k+j\delta_{k+1}$, con $\tau$ el desplazamiento a la derecha. Frente a $\delta_{k+j}$ el coste es cero si $j\le1$ y $2j$ en otro caso. Cambiar $\sigma$ por $s_i\nu$ cuesta a lo sumo $2\|\sigma-s_i\nu\|_1$. Se obtiene una convolución de $\nu$ con la Bernoulli de parámetro $s_i$. La distancia de esta Bernoulli a $\pi_{s_i}$ es $2s_i(1-e^{-s_i})\le2s_i^2$, pues la única diferencia positiva posible está en uno. El error de la etapa queda acotado por
$$
 2E(f d_i1_{d_i\ge2})+2\|\sigma-s_i\nu\|_1+2s_i^2 Ef .
$$
Por contracción de la convolución y el binomio para las Poisson basta sumar, empezando en $E(f1_{Y_0})\delta_0$.

**Primero sin peso.** Por el §2, $\sum_i E[d_i1_{d_i\ge2}]\le\sum_i E[d_i(d_i-1)]=\sum_i s_i^2+o_{\mathbb P,m}(1)$ para $m$ fijo. La suma de cuadrados no supera $\max_i s_i\cdot s_{\mathcal P}$. Las filas retiradas, de masa seleccionada $d_*$, alteran el grado en proporción a lo sumo $d_*+n^{b-1}$ y la norma en el doble. Cambiar el parámetro cuesta a lo sumo $2(1-e^{-d_*})\le2d_*$ por acoplamiento con una Poisson independiente. Elegir $m$ grande y luego $n$ grande prueba (13) sin peso. Con $Y_0=I$ se obtiene (2), usando para la pérdida $E(D_C-1)_+=ED_C-1+\mathbb P_I(D_C=0)$ y el primer momento ya controlado.

**Ley conjunta.** Para cada $k$ fijo, la suma sobre los niveles de $D_H$ de las diferencias absolutas entre la ley conjunta y $\mathcal L(D_H)\otimes\pi_{s_C}$ es $o_{\mathbb P}(1)$ por los dos conjuntos de signos de esos niveles en (13). Se suman primero los $k\le T$ fijos. El resto cuesta a lo sumo $(ED_C+s_C)/(T+1)$, uniforme incluso si $ED_H$ crece. Hacer grande $T$ prueba (3).

**Después con peso.** Fijado $T$, por sustracción de los primeros $T+1$ átomos en el segundo momento ya probado,
$$
 E(D_C^2 1_{D_C>T})=\sum_{j>T}j^2\pi_{s_C}(j)+o_{\mathbb P,T}(1).
$$
La cola límite es uniformemente pequeña por comparación con $\sum_{j>T} j^2\,2^j/j!$. Para $U=\bigcup_i\{d_i\ge2\}$ la cota sin peso da $E1_U\ll_a 1/m+o_{\mathbb P,m}(1)$. El primer sumando de los errores acumulados, sin el dos, es a lo sumo
$$
 E(fD_C1_U)\le\sqrt{K_0}\left(T^2E1_U+E(D_C^2 1_{D_C>T})\right)^{1/2}.
$$
Se elige $T$, después $m$ y al final $n$. El coste de reponer filas es a lo sumo $2\sqrt{K_0(d_*+n^{b-1})}+2d_*Ef$. Esto justifica (13) ponderada sin asumir un tercer momento ni independencia entre $f$ y $C$.

## 5. Extremos, huecos y las dos constantes

**Extensión de la ley.** Con $H$ de primos $\le\sqrt n$ y $C$ de primos en $(\sqrt n,n]$ basta (1) en cada banda interior fija, pudiendo depender $\beta_n$ de sus extremos. Restringir la historia a los menús de la banda conserva la cota condicional por la torre de esperanzas. Tomo $a=1/2+\delta$, $b=1-\delta$, $0<\delta<1/4$ fijo. Los extremos de $C$ retirados tienen masa $O(\delta)+o(1)$ y capacidad dividida por $n$ a lo sumo esa masa más $\pi(n)/n$. Así se cambia la ley conjunta y el parámetro por $O(\delta)+o(1)$ en norma uno. Hacer pequeña $\delta$ prueba la extensión de (3). Con solo $H,C$ los huecos tienen proporción $e^{-s_C}\mathbb P_I(D_H=0)+o_{\mathbb P}(1)$.

Para $0<c<1/2$ fijo y menús en $(n^c,n]$ con probabilidades condicionales de inclusión $\le\beta_n/\max(1,p^2/n)$, B-161 §7 da la ley marginal baja hasta $n^{1/2-\delta}$ tomando $\delta<1/2-c$. Verifiqué el paso usado allí. Para un indicador fijo y un signo de discrepancia $>\eta$, sean $L$ la suma de las clases marcadas y $t$ su coste, sumando $1/p$ por clase. Si $Q=n^{1/2-\delta}$, hay $\le Qt$ clases. El resto chino para pares de primos distintos y la disjunción en un mismo primo dan $\operatorname{Var}L\le t+3Q^2t^2/n$. La covarianza en módulo es $\ge(\eta-Q/n)t$. Cauchy da $t=O_\eta(1)$. Así (7) con las probabilidades bajas y coste $\beta_n t$ permite la misma unión sobre máscaras de niveles previos. Los pares del grado elegido en cada grupo cumplen $E[d(d-1)]\le s^2+Q^2/n$ por el resto chino. Esto basta en la prueba sin peso del §4. Se repone la tira baja restante con coste $O_c(\delta)+o(1)$. Los sucesos uniformes bajo y sobre la raíz se intersectan por unión de los fallos. Aplicar (3) con $H$ la selección baja y sumar las coordenadas contrae la norma, lo que da Poisson de la masa conjunta. No hace falta independencia entre los dos sorteos.

**Primera cota.** En $c=9/25$ se usa una clase por **cada** primo $n^c<p\le n$. Los menús altos satisfacen la hipótesis anterior de (3). Las clases hasta la raíz forman $H$, las altas ofrecidas y escogidas forman $C$, y $B$ reúne los demás primos altos con clases libres. Escribo $\ell=\log(25/18)$, $S=\log(25/9)=\ell+\log2$, $s=s_C$. Por longitudes,
$$
 \mathbb P_I(D_H=0)\ge1-\ell-o(1),\qquad
 ED_B\le\log2-s+o(1).
$$
Restar la máxima cobertura de $B$ a los supervivientes de $H,C$ da (14),
$$
 h/n\ge F(s)-o_{\mathbb P}(1),\qquad F(s)=(1-\ell)e^{-s}+s-\log2 .
$$
Se tiene $F'(s)\ge\ell>0$ para $s\ge0$. Para cortes que tienden a $1/e$ se sustituye $\ell$ por $1-\log2+o(1)$ por la masa uniforme. La función límite se anula en cero y tiene derivada $\ge1-\log2$, luego $h=o(n)$ obliga a $s=o(1)$ en el mismo sentido probabilístico.

**Cota ponderada.** En la banda interior, sean $B\subseteq\mathcal P\setminus C$ libre y $H$ libre hasta $n^a$. Bajo las omisiones y el segundo momento del §3, los supervivientes de $H,C$ que puede cubrir $B$ tienen proporción a lo sumo
$$
 \frac{|R|+\sum_q|Z_q|}{n}+E(f1_{D_H=0}1_{D_C=0})
 \le e^{-s} E(f1_{D_H=0})+o_{\mathbb P}(1)
 \le e^{-s}s_B+o_{\mathbb P}(1).
$$
Aquí (13) se usa solo en el átomo cero y cada posición de $R$ se cobra una vez, aunque tenga muchas incidencias. Resulta (15),
$$
 h/n\ge e^{-s}\big(\mathbb P_I(D_H=0)-s_B\big)-o_{\mathbb P}(1).
$$
Para extender a toda la franja alta, con $|R|\le\sqrt n$, se quitan de $B,C$ los mismos extremos de exponentes. El nuevo peso se reduce punto a punto y sus omisiones siguen admitidas. La capacidad de lo retirado controla el cambio en los huecos. Con esta hipótesis y $B$ formado por los fallos altos en $9/25$ queda
$$
 h/n\ge G(s)-o_{\mathbb P}(1),\qquad G(s)=e^{-s}(1-S+s).
$$
Aquí $G'(s)=e^{-s}(S-s)>0$ en el rango $0\le s\le\log2+o(1)$. Además $G(s)-F(s)=(\log2-s)(1-e^{-s})$. Es también la mejora que permite B-79 (2) con sus hipótesis más restrictivas de menús, tomando como retenidos solo los aciertos altos y dejando las demás clases libres. En banda interior el tope condicional $R/p$ con $R=n^{o(1)}$ implica (1) por $Rn^{b-1}=o(1)$. La variante de una sola oferta de B-79 §5 exige allí el factor $\log^{-10}n$ para su conclusión más débil.

**Certificación racional.** Para $\log r$ uso $x=1-1/r$ y $\sum_{j=1}^{55}x^j/j$, con resto en $[0,x^{56}/(56(1-x))]$. Para $e^{-s}$ invierto la suma positiva de $e^s$ hasta el orden 14 y su mayorante añadiendo $s^{15}/(15!(1-s/16))$. El control da los siguientes márgenes estrictos con $z=1/50000$.

| Función | $l$ | $r$ | $10^{12}(z-F(l))$ o $10^{12}(z-G(l))$ | $10^{12}(F(r)-z)$ o $10^{12}(G(r)-z)$ |
|---|---:|---:|---:|---:|
| $F$ | $0{,}062107465$ | $0{,}062107466$ | $>33$ | $>335$ |
| $G$ | $0{,}021671685$ | $0{,}021671686$ | $>680$ | $>297$ |

Por monotonía y los márgenes fijos, $h\le n/50000$ fuerza $s<r$ en cada régimen, uniformemente con probabilidad tendente a uno. La segunda fila exige una cota fija para la condición de (16). No se obtiene un tamaño efectivo a partir del cual valga la restricción.

## 6. Equivalencia, ajuste e intentos de refutación

Sea $T=L_n^4$, $R_*$ el conjunto de $\lfloor\sqrt n\rfloor$ mayores grados de $B$ con cualquier desempate y $g(d)=d\min(d,T)$. Entonces $\Lambda(B)=E(1_{I\setminus R_*}g(D_B))$.

* Si $\Lambda(B)\le K$, fuera de $R_*$ se quitan las incidencias de los puntos con $D_B>T$. Su número es $\le Kn/T$ y la energía normalizada del resto es $\le K$. En $D_B=T$ se puede conservar todo.
* A la inversa, $g$ es creciente, $g(d)\le d^2$ y tiene constante de Lipschitz $2T$, incluso al atravesar $T$ no entero. Fuera de cualquier $R$ admisible, reponer las incidencias individuales aumenta la media de $g$ a lo sumo en $2K_1$. Al elegir $R_*$ el resto solo baja, porque se retiran los mayores valores de $g$. Así $\Lambda(B)\le K_0+2K_1$.

La equivalencia es para la existencia de constantes acotadas, permitiendo cambiarlas. Cada aplicación probabilística conserva cotas prefijadas.

**Prueba de ajuste.** Para $H$ vacío y $B$ libre una vez elegido $C$, sea $V=\{D_C=0\}$. Se elige un centro uniforme en $I$ para todas las clases de $B$. En cada $x\in V$ la probabilidad de incidencia por $q$ es $1/q+O(1/n)$. La media del número de incidencias sobre $V$ es $s_B|V|+O(|B|)$. Dos filas altas distintas solo coinciden en el centro, porque el producto de sus módulos es $>n$. El exceso cuesta $\le |B|=o(n)$ y fuera del centro el grado es $\le1$. Algún centro alcanza $h/n\le e^{-s_C}(1-s_B)+o_{\mathbb P}(1)$ con $K_0=1$, $K_1=0$. No se obliga a que esas clases sean fallos de menú.

**Recortar posiciones y retirar primos tienen efectos distintos.** Si $q\le n^b$ en $B$ con $b<1$ fijo y $R$ tiene $r\le\sqrt n$ posiciones, la unicidad de la fila alta que puede contener dos posiciones distintas da $\sum_q m_q(m_q-1)\le r(r-1)$ para $m_q=|X_q\cap R|$. Por Cauchy, $U=\sum_q m_q$ verifica $U^2\le |B|(U+r^2)$ y $U\le|B|+r\sqrt{|B|}$. Aun multiplicando por $T$, $TU/n\ll L_n^4(n^{b-1}+n^{(b-1)/2})=o(1)$. Así el recorte de (16) es inocuo en esa banda. Si la cota fuese uniforme para cada banda interior, bastaría aplicar (15) ahí y reponer extremos por capacidad, sin exigir una misma constante para todas las bandas.

En toda la franja, el contraejemplo del autor con $n^{9/10}<q\le n$ repartidos entre $\lfloor n^{3/5}\rfloor$ centros consecutivos sí da $\Lambda(B)\gg\log^3 n$. En efecto $\pi(n)\gg n/\log n$ por $\binom{2m}m\ge4^m/(2m+1)$ y $\binom{2m}m\le(2m)^{\pi(2m)}$ para $m=\lfloor n/2\rfloor$, dado que cada potencia prima aporta a lo sumo una unidad de valoración. Quedan $\gg n^{3/5}$ centros de grado $\gg n^{2/5}/\log n>T$ aun tras el recorte. Este ensayo no contradice (15).

**Condicionamiento.** Un solo centro uniforme compartido por todas las ofertas de una banda interior da marginales $\le1/p+1/n$. Multiplicadas por $p^2/n$ tienden a cero uniformemente. Las dos primeras ofertas identifican el centro por unicidad de la intersección. Todas las posteriores son deterministas dada la historia. Al elegirlas todas, $E[D_C(D_C-1)]=|C|(|C|-1)/n\to\infty$ porque $|C|\ge n^a s_C$, y la masa de grados $\ge2$ es $1/n$ frente a un límite positivo para Poisson. Es esencial (1).

**Contraejemplo adicional al segundo momento si solo se controla cada banda interior.** Ofrezco únicamente la clase de uno en los primos $n/\log n<p\le n$ y menús vacíos en el resto. Toda banda interior fija acaba vacía y satisface (1) allí. La masa elegida al tomar esas ofertas es $o(1)$ por Mertens con extremo inferior variable. La ley converge a la masa en cero por el primer momento. Sin embargo $D_C(1)=|C|\gg n/\log n$ por las dos cotas de Chebyshev, así que $ED_C^2\gg n/\log^2 n$. La hipótesis global de (1) hasta $n$ no se cumple en este ejemplo.

**Omisiones lineales.** En dos subfranjas disjuntas de masas positivas tomo $C$ de ofertas individuales uniformes independientes y $B$ por un centro común. En la banda interior, (1) vale con $\beta_n=n^{b-1}$. Excluido el centro, $f_0=D_B1_{I\setminus R}\le1$ y $Ef_0=s_B+o(1)$. Por (13), $E(f_0 1_{D_C=0})=s_B e^{-s_C}+o_{\mathbb P}(1)$. Permitir omisiones de orden $n$ autorizaría $f=f_0 1_{D_C=0}$. Ahora $E(f1_{D_C=0})=Ef$ y la diferencia con $e^{-s_C}Ef$ queda separada de cero. Esto refuta esa ampliación de (13), pero no prueba la necesidad de (16) para (15).

## 7. Ensayo adicional del revisor, pendiente de otra revisión

Se puede economizar el registro de omisiones de §4.4. Esta variante es independiente del dictamen sobre la versión recibida. Propongo reemplazar el tope $K_1 n/L_n^4$ por $K_1 n/L_n^{2+\xi}$ para cualquier $\xi>0$ fijo y usar $T=L_n^{2+\xi}$ en la condición suficiente de (15). El resto de hipótesis de (13) y (15) se conserva.

En la fila $q$ registro el entero $d_q=|Z_q|$ con $O(L_n)$ bits y el índice de $Z_q$ entre los subconjuntos de $X_q$ de ese tamaño, en orden lexicográfico. Conocidos $q$ y el residuo, se conoce $X_q$. Sean $N_q=|X_q|$, $N=\sum_{q\in A}N_q\le2n$ y $D=\sum_{q\in A}d_q$. En una copia de todas las filas, los índices cuestan a lo sumo
$$
 |A|+\log_2\prod_{q\in A}\binom{N_q}{d_q}
 \le K+\log_2\binom ND
 \le K+D\log_2(2en/D).
$$
La primera desigualdad usa la unión disjunta de posiciones etiquetadas por su fila, incluso si coinciden en $I$. La última sigue de $D!\ge(D/e)^D$. Para $D=0$ se toma cero en el último sumando. El redondeo incluye también las filas de longitud de índice cero.

Por linealidad de la esperanza, con repeticiones, el coste esperado de los índices en la palabra es a lo sumo $k/K$ veces la cota anterior. Como $x\log(2en/x)$ crece hasta $2n$, al usar el nuevo tope y $k\ll_\eta KPL_n/n$ resulta
$$
 O_{\eta,K_1,\xi}\big(KPL_n/n+P\log L_n/L_n^{1+\xi}\big).
$$
Hay una palabra que satisface (11) y cuyos índices cuestan a lo sumo el doble de esa cota, por el mismo argumento de Markov. Los índices se decodifican con longitudes conocidas y los demás campos cuestan en total $O_\eta(KPL_n^2/n+n^aL_n)+O(\log(1+|\mathcal Y|))$. Así el logaritmo del número de registros es $o(P/L_n^{1+\xi/2})$ por los márgenes polinómicos y $\log L_n=o(L_n^{\xi/2})$. En (7) sirve $r=L_n^{-1-\xi/2}$ y la suma de los $r$ es $O(L_n^{-\xi/2})=o(1)$. No cambia la transferencia de discrepancias ni la energía de las filas tras las omisiones. Siguen el §3 de este dictamen, (13), (15) y la equivalencia del §6 con el nuevo $T$. El argumento no cubre $\xi=0$ y deja abierta la acotación para perfiles libres.

## 8. Comprobaciones y relevo

El [control independiente](control.py), SHA-256 `66ae5c1b18fc43aa1c1a3287c626bc95d4acfebbfe2a85f2715948ffbcdc84df`, usa enteros y fracciones de la biblioteca estándar. No importa funciones del productor. Examina fibras finitas de palabras, mínimos estrictos, las dos inclusiones de listas y el coste de índices incluyendo símbolos repetidos. En $n=119$ se exponen menús en el orden $19,13,17,11$ con dependencia del pasado. Se enumeran todas las historias y las elecciones posteriores distintas. Se contrastan las colas diádicas, el recuento de pares ordenados, la absorción, la transición con y sin peso, los signos, la cola de colisiones por Cauchy, los dos sentidos del recorte incluso con $T$ no entero, y el promedio para un centro común. Para la comparación de Poisson se acota su distancia por dos veces la suma de las diferencias positivas con la ley finita, usando una cota racional inferior en cada átomo de Poisson.

**Falsación discriminante.** En $n=91$ se usan las filas de residuo cero para $11,13,17,19,23,31,37$, se omite $41$ y se consulta $p=29$. Tomo $R=\{1,2\}$, $Y=\{x:5\nmid x\}$ y $\eta=2/5$. En la fila de $29$ se conserva únicamente $29$ para el representante y únicamente $3$ para el perfil real. Ambas medias enmascaradas son $29/91$. Una palabra con los siete símbolos comunes y dos vacíos da exactamente todas las consultas suprimidas para ese $p$. Se puede repetir y completar con menos de nueve vacíos para (11) a la longitud prescrita, pues el error relativo es $\le8/k<\eta/100$ para $k>2000$. En $z=3$ el representante completo vale cero y marca la clase por $29/91>\eta/2$. El perfil real completo vale $29/91$, exactamente su media. Esa clase no es la del representante. La mutación elimina la clase real de las excepciones de la transferencia inversa y falla. El ensayo del autor, en cambio, elimina la clase del representante en la transferencia directa.

En Python 3.12.14 ejecuté desde la raíz de la copia los comandos siguientes y repetí cada uno con `-O` después de `-B`.

~~~sh
python3 -B research/packets/poisson_altos/verificar.py
python3 -B research/packets/poisson_altos/verificar.py --self-test
python3 -B research/reviews/ley_altos/control.py
python3 -B research/reviews/ley_altos/control.py --self-test
~~~

En ambos modos los códigos fueron 0, 10, 0, 10, sin salida de error y con las mismas salidas estándar.

~~~text
CONTROL_OK arcos=5208 determinantes=114610 progresiones=1205 consultas=36992 mínimos_estrictos=1037 marcas_extra=48 omisiones=4455 costes=5184 energías=243 transmisiones=792 recortes=3072 historias=216 elecciones=1248 pasos=2496 múltiples=280 raíces=(12421493/200000000,31053733/500000000) (4334337/200000000,10835843/500000000)
VIOLATION: falta la clase del representante p 17 z 0 consulta 0 media 12 completa 17
CONTROL_OK consultas=371200 mínimos_estrictos=5760 directas=40572 excepciones_reales=2952 índices=1024 historias=256 selecciones=712 pasos=1424 múltiples=483 absorciones=712 recortes=1386 supervivientes=35 márgenes_1e-12=(33, 335, 680, 297)
VIOLATION: marca fuera de la lista inversa n 91 p 29 z 3 representante 0 real 3 punto 3 consulta 29 media 29 consulta_representante 0
~~~

El SHA-256 de la salida positiva del autor, `4daff635718e683a0b9bf4856d0401c7851cbd01546b1936a483d99c9c95df15`, coincide con el recibo. El del control propio es `4a17845c6fbfae77c857bc3de1d71c6a2d0beebc725f0e8e9a5b475da8a1d9b0`. Los ensayos contrastan pasos finitos y constantes. La justificación de los límites es escrita.

Pasaron `git diff --check` y `python3 -B tools/check_public.py` con «1623 archivos, 314 módulos, 156 lemas y objetivos, 25 investigaciones y 4 reservas. Control local OK.» En el cotejo de la referencia local `main` había avanzado a `103d0f4121a15e2952683581f1404d0e26ab693b`, versiones 18/5/27, con cambios de otras fichas. Se conservan las fuentes, la reserva B-167 y las huellas de esta revisión. La entrega solo añade este informe y el control. Sin Lean, verificación global ni cambio del estado.

**Siguiente ensayo.** Revisar por separado la codificación del §7. Para el obstáculo aritmético, en $1/2<a<b<2/3$ intentar controlar, para todas las clases altas libres en la banda, la suma sobre $1\le j\le\lceil T\rceil$ de $E[D_B1_{D_B\ge j}]$. Esta suma domina $\Lambda(B)$ aun sin recortar y el §6 cuantifica el efecto de los centros aislados. Sigue abierta la cota uniforme de esa suma y también la posibilidad de (15) sin (16). La cota general $1/e$ y las dos preguntas del #688 quedan como antes.
