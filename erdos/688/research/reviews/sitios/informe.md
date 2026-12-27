# B-164 · Dictamen independiente sobre grupos, posiciones y pérdida

**Favorable para las cinco filas del teorema completo.** La primera obliga a más de $n^{0{,}59987}$ posiciones con cuatro primos de un lado y siete del otro, y a una pérdida superior a $n^{0{,}81801}$ en esas posiciones. El mismo corte sirve para ambos recuentos y para los grupos. La elección se hace **después** de conocer las clases. El resultado es una condición necesaria en el régimen de pocos huecos de Erdős #688. La pérdida exigida sigue siendo sublineal y la cota general $1/e$ se mantiene.

## 1. Objeto y alcance

Revisión de Codex `dictamen_sitios`, lote 17, independiente del autor `orquestador`. La copia `5edaf3586e0db08bdc1dc85749a86fc72f217a0b` parte de `54ad194789bbb0e32ec50f788822e68577b3e2a6` con estado 16, prioridad 5 y catálogo 21. Sin remoto. He leído íntegramente los tres archivos siguientes en `research/packets/sitios/`.

| Fichero | SHA-256 |
|---|---|
| `teorema.md`, §§1–3 | `ad3cbd074f1a245fe0d6adab09ac0dedb942be92f62b6d4571445bafeb946ce8` |
| [informe.md](../../packets/sitios/informe.md), §§4–5 | `d0c05415b580dbb4815ae3f410ae4ec8e8357e3ed4e9724dc90d32685c553c99` |
| [verificar.py](../../packets/sitios/verificar.py) | `6fcd562d179d281a345bc47d56af70778dfe1df8d0fa089d2f17ed933682cb36` |

El relevo inicial solo incluía los §§4–5, el programa y su recibo. Señalé la ausencia de las definiciones y de (1)–(4) y reconstruí el prefijo, las columnas y el descuento por franjas antes de recibir los §§1–3. Después cotejé esa reconstrucción con el complemento del autor en `ea16c439d506944cbe46b78d552a985fc0c6589b`, integrado en `fcd6987edc2eed2fc22d8e9197938b0b82c984ed`. El dictamen **requiere** las dos partes de la prueba con las huellas anteriores.

Fijo $c=9/25$, $I=[1,n]\cap\mathbb Z$. Se toma una clase por cada primo $n^c<p\le n$. En $x$ escribo $D_x$ para el número total de aciertos, $w_x=(D_x-1)_+$ y $h$ para el número de puntos sin aciertos en $I$. Para cada fila, todo $n$ suficientemente grande y toda elección con $h\le n/50000$, existe $i\in\{1,\ldots,N\}$ tal que, con $b_i=c(b/c)^{i/N}$, se cumplen las tres conclusiones siguientes.

* Hay más de $n/D$ conjuntos distintos de $m=r+t$ primos incidentes en un mismo punto por conjunto, exactamente $r$ en $(n^c,n^{b_i}]$ y $t$ en $(n^{b_i},n]$. Cada producto entre lados es $\le n^z$.
* El conjunto $E$ de posiciones con algún grupo de ese tipo satisface $|E|>n^\gamma$.
* En ese mismo $E$ se tiene $\sum_{x\in E}w_x>n^\omega$. Se cuentan las pérdidas de todos los primos admitidos en esos puntos.

| $r+t$ | $b$ | $z$ | $N$ | $D$ | $\gamma$ | $\omega$ |
|---|---:|---:|---:|---:|---:|---:|
| $4+7$ | 0,45153 | 0,9928 | 50000 | $10^{11}$ | 0,59987 | 0,81801 |
| $3+8$ | 0,43595 | 0,98976 | 100000 | $4\cdot10^{11}$ | 0,60109 | 0,82429 |
| $5+5$ | 0,48517 | 0,99148 | 120000 | $5\cdot10^{11}$ | 0,60040 | 0,80446 |
| $4+6$ | 0,45527 | 0,97942 | 65536 | $2\cdot10^{11}$ | 0,60526 | 0,81651 |
| $4+7$ | 0,4538 | 1 | 128 | 700000 | 0,59696 | 0,81710 |

El umbral puede tomarse común a las cinco filas por finitud. Cada fila permite su propio $i$. No se demuestra la unicidad del índice, que uno prefijado funcione para todas las clases, ni que cada $x$ tenga solo $m$ aciertos. La segunda fila no exige cuatro primos por lado.

## 2. Reconstrucción de la desigualdad local

El primer ensayo consistió en probar la desigualdad aun en una columna baja larga y con los primos de una misma franja concentrados en un solo punto. El veredicto depende de tres comprobaciones distintas. Hay que pagar todas las columnas, descontar las parejas perdidas al imponer cortes comunes y obtener margen estricto tras ese descuento. Un fallo en cualquiera de ellas impediría deducir las tres conclusiones por esta vía.

Ordenemos los aciertos en $x$ como $p_1<\cdots<p_{D_x}$. Sea $j$ la cantidad hasta $n^b$, frontera auxiliar, y $X$ el número de cruces de ella con producto $\le n^z$. Se cumple $2b\le z$. Por tanto la suma ponderada es $A=a\binom j2+HX$ y **todas** las parejas bajas intervienen, incluidas las de peso negativo.

| $r+t$ | $a$ | $H$ | $B=\max(tH,(m-1)a)$ | Pares mixtos de igualdad en (1) |
|---|---:|---:|---:|---|
| $4+7$ | $1/15$ | $1/3$ | $7/3$ | $(5,5),(6,4)$ |
| $3+8$ | $-1/10$ | $2/5$ | $16/5$ | $(4,6),(5,5)$ |
| $5+5$ | $3/14$ | $1/4$ | $27/14$ | $(7,2),(8,1)$ |
| $4+6$ | $2/15$ | $1/3$ | $2$ | $(5,4),(6,3)$ |

Para el prefijo de longitud $d=\min(m-1,D_x)$, si $u$ son bajas y $v=d-u$ altas, el peso es a lo sumo $a\binom u2+Huv$ pues $H>0$. Fijado $u\ge1$, el defecto tras restar $u+v-1$ es afín en $v$, de pendiente $Hu-1$. Bastan $v=0$ y $v=m-1-u$. En el primer extremo basta $au\le2$. En el segundo, al multiplicar el defecto por $30,20,28,15$ respectivamente se obtienen los polinomios
$$
 -9(u-5)(u-6),\qquad -9(u-4)(u-5),\qquad
 -4(u-7)(u-8),\qquad -4(u-5)(u-6).
$$
Son no positivos en enteros. Con $u=0$ el peso es cero, incluido el caso vacío. El control recorre también directamente los 66 o 55 prefijos de cada tipo. Se conserva el término de signo negativo de $3+8$. En $u=4,v=6$, omitirlo daría $48/5>9$.

Para $\ell\ge m$ los bajos anteriores con $p_s p_\ell\le n^z$ forman un segmento inicial de longitud $v_\ell$. El número con $s\ge r$ es $C_\ell=(v_\ell-r+1)_+$. La pérdida disponible crece exactamente en una unidad por cada nueva columna.

* Si $\ell>j$, se tiene $Hv_\ell\le H(r-1)+HC_\ell\le1+(B/t)C_\ell$.
* Si $\ell\le j$, entonces $v_\ell=\ell-1$ y $C_\ell=\ell-r$. Si $a\le0$, el peso de la columna es no positivo. Para $a>0$, $(\ell-1)/(\ell-r)=1+(r-1)/(\ell-r)\le(m-1)/t$ prueba $a(\ell-1)\le(B/t)C_\ell$.

Sumando se obtiene (2), $A\le w_x+(B/t)\sum_{\ell\ge m}C_\ell$. La comprobación de $5+5$ necesita cuidado. En $\ell=m=10$ la columna baja pesa $27/14>5/4=HC_\ell$. El máximo de la fuente cubre este caso. Como observación adicional, si se gasta también aquí la unidad de pérdida, basta $B=tH$ en (2). En efecto $a\le H$ y $a(m-1)\le1+Ht$ en las cuatro líneas de pesos. Por monotonía $a(\ell-1)\le1+H(\ell-r)$ para toda $\ell\ge m$. Para el dictamen numérico conservo el $B$ publicado.

Al imponer $\ell-s\ge t$, si $C_\ell>0$ sobrevive $s=r$ y se pierden a lo sumo $t-1$ índices terminales. De $C_\ell\le C'_\ell+t-1\le tC'_\ell$ se sigue la fracción pretendida, también trivial si $C_\ell=0$. El paso usa el rango **global** $\ell$ aunque la columna sea baja.

Pongamos $b_0=c$. A cada $s$ superviviente se le asigna el único $i$ con $n^{b_{i-1}}<p_s\le n^{b_i}$ y se escribe $e_s=\#\{a':p_{a'}\le n^{b_i}\}$. Se pierden solo columnas del intervalo entero $[s+t,e_s+t)$ al exigir $\ell-e_s\ge t$. Cada posible pérdida se inyecta en la pareja interna de rangos $(s,\ell-t+1)$, pues $s<\ell-t+1\le e_s$. Si $j_i$ es el número de aciertos de la franja, la pérdida total de parejas es a lo sumo $\sum_i\binom{j_i}2$. Esto da (3) con $G_i(x)$ las parejas retenidas del corte $i$.
$$
 A\le w_x+B\left(\sum_iG_i(x)+\sum_i\binom{j_i}2\right).
$$

En $5+5$, diez bajas en una sola franja dan $A=135/14>9=w_x$ y ningún grupo retenido. Esto refuta (3) sin el coste de franja. Es un contraejemplo a esa desigualdad local. No presupone la existencia de una cobertura.

Los rangos $[s-r+1,s]$ y $[\ell-t+1,\ell]$ están respectivamente hasta y por encima del corte. Los productos cruzados son admisibles por comparación con $p_s p_\ell$. En un mismo punto y corte, el conjunto determina los dos máximos y sus rangos. Dos puntos distintos no pueden compartir siquiera tres aciertos, pues el producto de esos tres primos dividiría una diferencia positiva $<n$ y sería $>n^{3c}>n$. Así, fijado $i$, $\sum_x G_i(x)$ cuenta conjuntos distintos.

## 3. Sumas uniformes, márgenes y elección

Para $0<u<v\le1$ fijos se usa $\sum_{n^u<p\le n^v}1/p=\log(v/u)+O(1/\log n)$ y $\pi(y)\ll y/\log y$. Se pueden obtener como en [B-160, §3](../../packets/cuatro_once/informe.md#3-suma-uniforme-y-constantes). El producto de los primos de $(k,2k]$ divide $\binom{2k}k$, luego por suma diádica $\theta(y)=\sum_{p\le y}\log p\ll y$, y separar en $\sqrt y$ da la cota de $\pi$. En $\log(k!)$ la contribución de potencias de orden $\ge2$ está acotada por $k\sum_p\log p/(p(p-1))=O(k)$. Los pisos en la primera potencia cuestan $O(\theta(k))$. Comparar con la integral de $\log t$ da $\sum_{p\le y}(\log p)/p=\log y+O(1)$. La sumación parcial contra $1/\log y$ da la fórmula de franjas.

Cada primo aporta $n/p+O(1)$ aciertos, de modo que
$$
 \sum_x w_x=\sum_x D_x-n+h
 \le n(W_0+o(1)),\qquad W_0=\log(1/c)-1+1/50000 .
$$
Cada pareja distinta aporta $n/(pq)+O(1)$ por el resto chino. Entre los productos admisibles hay $O(n^z/\log n)$ parejas, pues donde existe un compañero se cumple $n^z/p>n^c$ y basta sumar $O(n^z/(p\log n))$. Es $o(n)$ **incluso para $z=1$**. Sea $S=\log(b/c)$. Al excluir la diagonal, de masa $\le\sum_{k>n^c}k^{-2}=o(1)$, y dividir entre dos por los órdenes, la suma de $\binom j2$ por $n$ tiende a $S^2/2$. En la malla cada masa límite es $S/N$, por tanto el descuento tiende a $S^2/(2N)$. La integral de los cruces es
$$
 J=\int_c^b \log((z-u)/b)\,\frac{du}{u}.
$$
En cada tramo de una partición fija se encierran las sumas de recíprocos de los altos entre las de ambos extremos de $z-u$. Aquí $b\le z-u\le1$ y la función es continua. Refinar después de pasar al límite controla también las fronteras. Son estimaciones uniformes en las clases y $N$ se mantiene fijo.

Al sumar (3), la cota inferior de $\sum_{i,x} G_i(x)/n$ es $N/D+\delta+o(1)$, con
$$
 \delta=\frac{aS^2/2+HJ-W_0}{B}-\frac{S^2}{2N}-\frac ND.
$$
Para el programa de autor confirmé la identidad $J=S\log(z/b)-\operatorname{Li}_2(b/z)+\operatorname{Li}_2(c/z)$ integrando la serie de $\log(1-u/z)$. Los restos de los sumandos impares hasta 39 y del dilogaritmo hasta 48 están mayorados por las colas geométricas indicadas. En $3+8$ hace falta el extremo **superior** de $S^2$ en el sumando con $a<0$. El descuento también toma el extremo superior en todas las variantes. Los dos factores del producto logarítmico de $J$ son positivos. El código aplica esos signos.

### Cálculo por otra integral

El [control independiente](control.py) usa racionales y no importa código de autor. Escribe $u=c(1+x)$, $y=b/c-1$ y $q=c/(z-c)$. Para $M_j=\int_0^y x^j/(1+x)\,dx$, se tiene $M_0=S$ y $M_j=y^j/j-M_{j-1}$. Entonces
$$
 J=S\log((z-c)/b)-\sum_{j=1}^{22}\frac{q^jM_j}{j}-R,
 \qquad 0\le R\le \frac{S(qy)^{23}}{23(1-qy)}.
$$
Se deduce de la serie en $qx$ con $0\le qx\le qy<1$. Para $\log v$ se usan 84 términos de $\sum_{j\ge1}a_0^j/j$ con $a_0=1-1/v$ y resto a lo sumo $a_0^{85}/(85(1-a_0))$. Los intervalos de $J$ tienen anchura inferior a $10^{-15}$. Sean $\beta=0{,}5969682832$, $d_g=1-(1-\beta)z-\gamma$ y $d_o=1-(1-\beta)b-\omega$. Las dos últimas columnas son exactas.

| Variante | Intervalo de $10^9\delta$ | $10^{15}d_g$ | $10^{15}d_o$ |
|---|---:|---:|---:|
| $4+7$, $z<1$ | $(92,93)$ | 111560960 | 9088913296 |
| $3+8$ | $(28,29)$ | 5327980032 | 8323061040 |
| $5+5$ | $(19,20)$ | 2113427136 | 1101960144 |
| $4+6$ | $(119,120)$ | 2675931744 | 1750292464 |
| $4+7$, $z=1$ | $(7742,7743)$ | 8283200000 | 4206916160 |

Queda más de $N/D+10^{-9}$ para $n$ suficientemente grande en cada fila. **Aquí se escoge el índice**. Por promedio hay uno con
$$
 \sum_xG_i(x)>(1/D+10^{-9}/N)n .
$$
Lo fijo hasta el final. Llamo $E_0$ al soporte de $G_i$, contenido en $E$. En $E_0$ la pareja de máximos $p<q$ siempre satisface $n^c<p\le n^{b_i}\le n^b$, $q>n^{b_i}$ y $pq\le n^z$. En cada punto la misma pareja puede contar a lo sumo una vez. Se puede ampliar a todas las incidencias de esas parejas en $E_0$, todavía con una sola orientación. Es esta masa lineal de incidencias la que alimenta las dos aplicaciones de proyecciones. Una cota de grupos sin distinguir los máximos no daría por sí sola el mismo paso.

## 4. De incidencias a posiciones y a pérdida

### Diferencias en una progresión

Uso la consecuencia de Katz–Tao para una longitud fija $k_0\ge3$. Si $A\subset\mathbb Z$ es finito y admite progresiones de esa longitud con $J_0$ diferencias positivas distintas, entonces $|A|\gg J_0^\beta$. El signo de $1-4\beta^2+2\beta^3$ es positivo, con valor exacto $12014115050180233/122070312500000000000000000$. El polinomio $v^3-4v+2$ es creciente de $3/2$ a $2$, así que $1/\beta$ supera su raíz en ese intervalo.

En la formulación con pendientes racionales se toma una lista finita de $s\ne-1$, eventualmente con $\infty$. Sean $U,V$ enteros distintos. Tomar $U-V$ múltiplo de los denominadores de $1/(1+s)$ y trasladar ambos por un entero común hace que $U,V$ y $j_s=V+(U-V)/(1+s)$ sean enteros no negativos para las pendientes finitas. Para $\infty$ se usa $V$. Elijamos $k_0$ mayor que todos esos índices y que 2. Por cada diferencia $d$ se toma una progresión de origen $y_d$. Los puntos $(y_d+Ud,y_d+Vd)$ tienen diferencias $(U-V)d$ distintas. Su proyección $x+sy$ vale $(1+s)(y_d+j_s d)$ y la infinita es $y_d+Vd$. Cada imagen tiene cardinal $\le |A|$. La proyección de diferencia da la conclusión, sin requerir que los $d$ llenen un intervalo.

La única entrada sobre densidad que hace falta es el **teorema finito de Szemerédi**. Dado $0<\rho\le1$ fijo, se elige $M$ de forma que cualquier parte de densidad al menos $\rho/2$ en $M$ índices contenga una progresión no constante de longitud $k_0$. Con $\rho L$ o más aciertos en $L$ índices, para cada entero $1\le s\le\rho L/(4M)$ se divide en clases módulo $s$ y cada una en bloques de $M$. Se pierden menos de $sM$ índices. Quedan al menos $3\rho L/4$ aciertos y algún bloque alcanza densidad $\rho/2$. Se elige una diferencia $as$, $1\le a\le M$, por $s$. Cada valor procede de a lo sumo $M$ elecciones. Para $L$ suficientemente grande hay $\gg_{\rho,k_0} L$ diferencias positivas distintas. Al volver a la progresión original se multiplican por su paso.

### Bloques de enteros

Con $L=\lfloor n^z\rfloor$, en cualquier intervalo de longitud $\le L$ el número de incidencias antes de restringir a $E_0$ es $\le L\sum_{p<q}1/(pq)+O(L/\log n)=O(L)$, usando solo parejas permitidas. Se desecha el resto final por $L=o(n)$ si $z<1$. Para $z=1$, $L=n$ y no se desecha nada. Quedan $\gg n/L$ bloques completos con $\gg L$ incidencias en $E_0$. En efecto, los que tienen menos de $\lambda L$ suman a lo sumo $\lambda n$ y se fija $\lambda>0$ menor que la mitad de la masa garantizada por unidad de longitud.

En cada bloque seleccionado las progresiones de las parejas tienen paso $pq$ y longitud total $\le C_0L$. Si se eliminan las de densidad de $E_0$ menor que $\rho<\lambda/(4C_0)$ se pierden menos de $\lambda L/4$ incidencias. Las de longitud inferior al umbral fijo anterior cuestan $O_{\rho,k_0}(L/\log n)=o(L)$. Las restantes suman $\gg L$ en longitudes. Cada diferencia positiva producida es $<n$ y múltiplo de $pq$. Dos parejas distintas aportarían al menos tres primos divisores $>n^c$, imposible. Hay así $\gg L$ diferencias y $\gg L^\beta$ posiciones del bloque en $E_0$. Los bloques son disjuntos, luego
$$
 |E|\ge|E_0|\gg nL^{\beta-1}\gg n^{1-(1-\beta)z}>n^\gamma
$$
eventualmente, por el margen estricto de la tabla.

### Bloques en la fila de $q$

Se toman únicamente los $q$ que sirven de máximo mayor y, para cada uno, los $p$ menores admitidos de la misma familia de parejas. Los términos de su clase son $x_q+qj$ para índices consecutivos $j$. Cada $p$ distinto induce una clase de índices módulo $p$, puesto que $q$ es invertible módulo $p$. Es crucial usar
$$
 X_q=\big\lfloor\min(n^b,n^z/q)\big\rfloor,\qquad
 n^c<p\le X_q\le\lfloor n/q\rfloor\le\#\{\text{términos de la fila}\}.
$$
La primera desigualdad con el piso se justifica por la existencia de un $p$ entero que participa. El argumento no presupone $q\le\sqrt n$ ni $q>n^b$. Se funde el resto de cada fila en el último bloque completo. Cada longitud $L'$ queda en $[X_q,2X_q)$ y el total en todas las filas es $O(n)$ por la suma individual de aciertos.

En un bloque, la cantidad de incidencias es $\le L'\sum_p1/p+\pi(X_q)=O(L')$. Además $\pi(X_q)\ll X_q/\log n$ uniformemente, ya que $X_q>n^c$. Los bloques con menos de $\lambda' L'$ incidencias en $E_0$ cuestan $O(\lambda'n)$, de modo que los restantes suman $\gg n$ en longitud para $\lambda'$ fijo pequeño. Se repiten los dos descartes anteriores, con un umbral de densidad fijo para todos los $q$. El coste de las progresiones cortas es $O_{\rho,k_0}(L'/\log n)$. Una diferencia de índices positiva es menor que $2n^b<n^{2c}$ para $n$ grande, pues $b<2c$. No puede provenir de dos $p$ distintos. Se obtienen $\gg L'$ diferencias y al menos una constante por $(L')^\beta\ge L'(2n^b)^{\beta-1}$ índices de $E_0$.

Al sumar, cada $x$ aparece a lo sumo una vez por $q$, por tanto a lo sumo $D_x$ veces. Como $D_x\ge m$ en $E_0$, se tiene $D_x\le2w_x$. De ahí
$$
 \sum_{x\in E}w_x\ge\sum_{x\in E_0}w_x\gg n^{1-(1-\beta)b}>n^\omega
$$
eventualmente. En estos dos razonamientos se pueden tomar las constantes uniformes en las clases y en el índice elegido. Se ha conservado el **mismo** corte para los grupos, las posiciones y la pérdida.

## 5. Fuentes y comprobación adicional de las pendientes racionales

Las cinco huellas de antecedentes de B-164 coinciden con la ficha en la copia. Leí [B-160](../../packets/cuatro_once/informe.md) y su [alcance](../../packets/cuatro_once/alcance.md), [altaSinPerdida](../../../concentracion/ronda6/altaSinPerdida.md), [momentobanda](../../../concentracion/ronda6/momentobanda.md) y [nucleo](../../../concentracion/ronda7/nucleo.md). Para el paso a progresiones leí [RESULTADOS](../../../concentracion/ronda2/RESULTADOS.md), [REVISION](../../../concentracion/ronda2/REVISION.md), [filas](../../../concentracion/ronda2/filas.md) y [combinado](../../../concentracion/ronda7/combinado.md). En [redundancia](../../../concentracion/ronda6/redundancia.md) la comparación de $W$ global da $(3-3c)/2=0{,}96$. La verifico como comparación con el enunciado bajo sus insumos. Las estimaciones de momentos de la sexta ronda y los ciclos de la séptima no son premisas de este dictamen. No he auditado sus dependencias externas.

Lecturas externas parciales en las extracciones de texto locales y cotejo SHA-256 de los PDF en `scratch/round10/literatura`.

* [Katz y Tao](https://arxiv.org/abs/math/0102135), `katzt.pdf`, `8190c152f75a7b4ba8c0bb9fb5f93809ca946118c86b8d44c8d887117f2ff374`. Consulté el teorema 1.1, la notación de §2, la definición 3.1, pendientes duales, lema 3.4 y corolario 3.5, y §4, en particular los teoremas 4.1 y 4.2. La definición original permite pendientes reales. El paso a índices enteros necesita una elección racional.
* [Tao](https://arxiv.org/abs/2511.15135), `2511.15135.pdf`, `178bd5df3a3ceaf966511bb2eb1dfb59e183e7610295f667383bcb13069f1800`. El §1.1 fija pendientes racionales y la desigualdad entrópica (1.1). **(1.4) es una conjetura**. Se usa la cota superior indicada en p. 3 con referencia [10]. El redondeo $1{,}67513\ldots$ por sí solo no certificaría $\beta$.
* [Green y Ruzsa](https://arxiv.org/abs/1712.02108), `1712.02108.pdf`, `06b68eca50af717a9de8beeb6f79e561e5faea6656343fdbd2c8f7475ce4f53d`. Contrasté las formulaciones de pp. 2–3, la identificación de la raíz en p. 5 y §2, especialmente pp. 10–11. La elección uniforme de una progresión por diferencia distinta funciona también para pasos arbitrarios.
* El teorema de Szemerédi se acepta en la forma finita indicada en §4. No he reproducido su demostración. Las comprobaciones que siguen no requieren la conjetura de Kakeya aritmética. No he auditado los artículos completos.

### Apéndice de verificación de la entrada de proyección

Para que la racionalidad y la precisión del exponente se puedan comprobar sin interpolar citas decimales, doy una derivación auxiliar del paso de Katz–Tao usando entropía. Se inspira en sus esquinas de §4 y en la formulación de Tao. No se reivindica novedad ni se requiere promover este apéndice para usar el resultado externo.

Sea $\pi_r(x,y)=x+ry$ y $\mathcal H$ la entropía de Shannon de variables con soporte finito. Escribo $P(e,R)$ si para cualquier espacio vectorial racional de dimensión finita y cualquier variable $X$ con valores en el cuadrado de ese espacio, con $\pi_{-1}$ inyectiva en el soporte,
$$
 \mathcal H(X)\le e\max_{r\in R}\mathcal H(\pi_rX).
$$
Tomamos $R$ finito de racionales distintos de $-1$. Basta $P(2,\{0,1\})$ para empezar, porque dos proyecciones distintas determinan $X$. La propiedad se conserva al sustituir las pendientes por $\lambda(r+1)-1$ con $\lambda\in\mathbb Q\setminus\{0\}$, aplicando el cambio $(x,y)\mapsto(x+(\lambda-1)y,\lambda y)$ que conserva la diferencia. Por ello se puede evitar cualquier lista finita de pendientes prohibidas.

La propiedad vale también condicionando ambos lados por una variable finita $T$, con el máximo **fuera** de la entropía condicional. Para pesos racionales de los valores de $T$ se forma un producto de copias independientes de las leyes condicionales con multiplicidades proporcionales a esos pesos. Se aplica $P$ en la suma directa de los espacios, pues la diferencia es inyectiva coordenada a coordenada. Las entropías suman y se divide por el total de copias. Para otros pesos se aproxima por racionales y se usa la finitud de la lista. Esto evita intercambiar gratuitamente un máximo y una media.

Dado $P(e,R)$, $1<e\le2$, y un entero $M\ge1$, construiremos otra lista finita con exponente
$$
 F_M(e)=\frac{3e^2+2e-2+4e^2/M}{e^2+3e-2}. \tag{5}
$$
Construimos un árbol de profundidad $M$ de ternas de pendientes distintas, racionales y diferentes de $-1$, desde $(0,1,2)$. En el nodo $(u,v,w)$ se toma una copia transformada $D$ de $R$ que evite $u,v,w$. Para $d\in D$, sea $s=(w-d)/(u-d)$, de modo que $\pi_w=s\pi_u+(1-s)\pi_d$. Se elige otra copia transformada $R_d$ de $R$. Para cada $r\in R_d$ se añade un hijo $(v,r,r')$ con
$$
 a=\frac{s(u-r)}{v-r},\qquad r'=\frac{av-1}{1+a}.
$$
Se excluyen $r=u,v$, $a=-1$ y $r'=r$. Esto elimina solo finitos valores, pues $u\ne v$, $s\ne0$, y la última igualdad exigiría $s(u-r)=r+1$, que no es identidad por $u\ne-1$. Además $a\ne0$ y $v\ne-1$ garantizan $r'\ne-1,v$. La nueva lista reúne todas las pendientes del árbol y las listas usadas. Se construye antes de ver la variable.

Normalicemos toda entropía por la máxima entropía de las proyecciones en la lista nueva. Si es cero, $X$ es constante. En otro caso pongamos $h_*=\mathcal H(X)\le2$. En un nodo, dados los valores de $X$, tomemos $Y,Z$ independientes entre sí con las respectivas leyes de $X$ condicionada por $\pi_u X$ y por $\pi_v X$. Ambas marginales tienen la ley de $X$. Para ese nodo definamos
$$
 \Delta=\mathcal H(X,Y\mid\pi_v X,\pi_w Y).
$$
Esta cantidad depende solo de la terna y de la ley de $X$. Está entre $0$ y $4$, y es al menos $2h_*-3$ pues $\mathcal H(X,Y)=2h_*-\mathcal H(\pi_u X)$. Existe un nodo de profundidad menor que $M$ cuyos hijos verifican todos $\Delta'\ge\Delta-4/M$. Si no, se descendería $M$ veces perdiendo en cada paso más de $4/M$, imposible.

Fijemos ese nodo. Sea $\mu=\pi_wY+\pi_{-1}Z$ y $K=\mathcal H(Y\mid\mu)$. Con $\mu,Y$ se determina $Z$ y después $X$ mediante $\pi_uX=\pi_uY$ y $\pi_vX=\pi_vZ$. Con $\mu,\pi_wY$ ya se determina $Z$ y por tanto $\pi_v X$. Resulta
$$
 K=\mathcal H(X,Y,Z\mid\mu)\le 1+\Delta .
$$
Para $d\in D$ sea $\nu=s\pi_u X+\pi_{-1}Z$. Vale $\mu=(1-s)\pi_dY+\nu$. Como $X,\nu$ determinan $Z$, se obtiene
$$
 \begin{aligned}
 \mathcal H(\pi_dY\mid\mu)
 &\le 1+\mathcal H(\nu)-\mathcal H(\mu)\\
 &=1+\mathcal H(X,Z)-\mathcal H(X\mid\nu)
       -\mathcal H(X,Y,Z)+K\\
 &\le 2-h_*+K-\mathcal H(X\mid\nu).
 \end{aligned}
$$
La última línea usa la independencia condicional, que da $\mathcal H(Y\mid X,Z)=h_*-\mathcal H(\pi_u X)$. Para $r\in R_d$ tenemos
$$
 \nu=(s-a)\pi_r X+(1+a)\pi_{r'} Z.
$$
Así, conocer $\nu,\pi_r X$ equivale a conocer $\pi_r X,\pi_{r'} Z$. La pareja $(X,Z)$ tiene justamente la ley usada en el hijo $(v,r,r')$. Luego $\mathcal H(X\mid\nu,\pi_r X)=\Delta'$, por la determinación de $Z$ a partir de $X,\nu$.

Aplicando $P$ condicional a $X$ dado $\nu$, se sigue $\mathcal H(X\mid\nu)\le e(\mathcal H(X\mid\nu)-\Delta+4/M)$. Con $A=e/(e-1)$ esto implica $\mathcal H(X\mid\nu)\ge A(\Delta-4/M)$ para **cada** $d$. Aplicamos ahora $P$ condicional a $Y$ dado $\mu$ y obtenemos
$$
 1+\Delta\ge K\ge A(h_*-2)+A^2(\Delta-4/M).
$$
Por $\Delta\ge2h_*-3$ y $A^2>1$, queda $(2A^2+A-2)h_*\le3A^2+2A-2+4A^2/M$, que da (5).

Con $M=10^{14}$, tras 16 aplicaciones desde $e=2$, redondeando cada exponente hacia arriba al múltiplo siguiente de $10^{-15}$ o conservándolo si ya es múltiplo, el [control](control.py) obtiene
$$
 e=\frac{418782717652443}{250000000000000}<1/\beta.
$$
La construcción solo necesita finitud, sin pretensión de producir una longitud manejable. Tomando $X$ uniforme en el grafo de una progresión por diferencia de §4 resulta $\log J_0\le e\log |A|$ para $J_0\ge1$. Esto comprueba por otra vía la entrada racional exacta empleada en ambos recuentos.

## 6. Reproducción y relevo

En Python 3.12.14, desde la raíz de la copia, ejecuté cada comando de este bloque. En ambos programas repetí las dos llamadas insertando `-O` después de `-B`.

~~~sh
python3 -B research/packets/sitios/verificar.py
python3 -B research/packets/sitios/verificar.py --self-test
python3 -B research/reviews/sitios/control.py
python3 -B research/reviews/sitios/control.py --self-test
~~~

* Ambos modos normales dieron `CONTROL_OK` y código 0, sin salida de error. Las salidas son idénticas con y sin optimización. Para el autor la SHA-256 de la salida es `2877ccb156410ddf56ad04b302239a07b3cf47dc5008623779a77a29e7f57943` y coincide con el recibo. El fallo provocado fue `VIOLATION: tamaño 12 rectángulo 5 6 32/3 > 10`, código 10 en ambos modos.
* [control.py](control.py), SHA-256 `b2c7d7593679bebcbf21c19681317d5bf259bdd75e3dc796491f4094a29267c2`, da una salida normal de SHA-256 `bb883cbaf1ed2cb515ba76c0dd7261b8421e4603d7d536fe695c6d7a9197bb44`. El fallo distinto es `VIOLATION: sin coste de franja 5+5, bajos=10, grado=10, cortes=[10], 135/14 > 9`, también con código 10 en ambos modos. Solo se usa la biblioteca estándar.
* El segundo programa recorre 65536 particiones en total de los rangos bajos en franjas consecutivas para los cuatro tipos de pesos hasta grado 14. Verifica los grupos distintos y la cota de eliminaciones sobre el diagrama completo. Para probar (3) en esos grados maximiza por separado en cada columna alta sobre todas las alturas iniciales posibles, permitiendo incluso que crezcan, y usa el $B=tH$ del refinamiento. En seis ensayos con $n=10000$, $b=9/20$, $z=19/20,1$ y tres elecciones de clases, recuperó las mismas 4654 incidencias por enumeración directa y por filas. Se contrastan las dos ramas del mínimo, la fusión de restos, los pasos y la separación de divisores. Estos controles finitos complementan la prueba para todos los grados y la prueba asintótica.
* Con `python3 -B` reproduje `research/packets/cuatro_once/verificar.py` y `research/reviews/cuatro_once/control.py`, ambos con `CONTROL_OK` para las cinco líneas de B-160. En la última el revisor encierra $10^9F$ entre 364148 y 364149. También reproduje `concentracion/ronda7/certificado.py`, con ocho márgenes positivos. El texto generado al pasar `pdftotext -layout` a los tres PDF tiene en cada caso la misma huella que la extracción leída.
* En la copia asignada pasaron `git diff --check` y `python3 -B tools/check_public.py`, con 1613 archivos, 314 módulos, 154 lemas y objetivos, 22 investigaciones y 3 reservas. Revisé aparte los espacios de los dos ficheros nuevos. Al cotejar `main` en `afc405a166bb56e4bedf8b64a20b60c7b3fe33c6`, versiones 17/5/22, el único cambio en las fuentes consideradas respecto de mi copia es la incorporación del complemento ya leído. La v17 trata B-161. Esta revisión escrita y aritmética no modifica los originales, el catálogo ni el estado. No he ejecutado Lean.

**Comparación y límite.** La última variante de B-160 da $\gg n^{0{,}50125}$ posiciones por su argumento elemental. Si se aplica la primera estimación de §4 a sus parejas con $z=399/400$ se obtiene $1-(399/400)(1-\beta)=0{,}597975862492$. La primera fila revisada supera también esa referencia y prescribe $4+7$ exactamente. La mejora de soporte viene con una constante de grupos mucho menor. La fila $3+8$ supera $0{,}6$ bajo una separación distinta. Ninguno de estos exponentes fuerza $W$ lineal. Siguen abiertas ambas preguntas originales.

**Consecuencia del margen.** En el corte ya elegido se pueden tachar hasta $n^\gamma$ posiciones y además cualquier otra parte de $E$ con pérdida total $\le n^\omega$. Cada una de esas dos eliminaciones borra $o(n)$ parejas retenidas, uniformemente. De lo contrario habría una sucesión con al menos $\eta n$ incidencias en la parte tachada para algún $\eta>0$. Aplicar el correspondiente argumento de §4 a su intersección con $E_0$ contradice la cota de tamaño o la de pérdida por el margen estricto respectivo. El exceso fijo $10^{-9}/N$ permite conservar más de $n/D$ grupos, sin volver a elegir el corte. Esta observación es una deducción adicional del revisor.

**Primer ensayo siguiente.** Para alcanzar $0{,}6$ en la primera fila, con el mismo $\beta$ haría falta mejorar el dominio del recuento o su uso en las proyecciones. Con la fórmula de bloques sola se necesitaría $z<0{,}4/(1-\beta)$. Probaría a separar por tamaño del máximo $q$ y a comparar la masa lineal de cada subfamilia con el segundo momento disponible de sus filas. El punto pendiente es controlar el coste de las filas por encima de la raíz dentro del mismo $E$ y corte, sin volver a sumar grupos de fronteras diferentes.
