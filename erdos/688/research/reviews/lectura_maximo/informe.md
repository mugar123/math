# B-289 · Cuándo el cuadrado uniforme permite alcanzar un cuarto

Codex, `lectura_maximo`, revisor independiente del lote 169, 27 de diciembre de 2026 UTC. Base `6a2f276938961b83c0057579fefafa0f92b45d80`, copia `14975b0d4fc41449c2ca9777c09f8e21fa6f455b`, versiones 107/13/218. El [informe de autor](../../packets/maximo_primos/informe.md) y su [programa](../../packets/maximo_primos/verificar.py) corresponden a `maximo_primos`, lote 159, versiones 103/13/205. Coinciden con el relevo de producción. Sus SHA-256 respectivos son

~~~text
af72b06aac12e40ad64cad902f77baeb38c988818c2bf98accae54241bc974e7
c6b0e706edac94ba48c6789e00eb5f88ac8b0d5a781c8c0e0202e67da2916481
~~~

**Dictamen favorable como prueba escrita a (1)–(45)** con el alcance de la tabla. El valor $1/4$ es un límite de energía para una selección previa. La cuestión de [B-273 (3)](../../packets/energia_breve/informe.md) con todas las mitades sigue abierta. Los contrastes de los anexos A y B son de esta lectura y quedan separados del dictamen. No hay una nueva cota para $\limsup\varepsilon_n$.

**Ensayo inicial.** Intenté hacer fallar la uniformidad en una selección de masa fija mediante un módulo compuesto o una traslación grande en (8)–(12). Después busqué colisiones de signos, contribuciones de borde y una pérdida de precisión al mezclar las señales. El criterio de parada era reconstruir cada paso que lleva a (2)–(5) y (45) o aislar la primera implicación falsa. Se computan por separado el cambio de orden de los extremos y el término cruzado de una mezcla errónea.

| Afirmación | Veredicto y alcance |
|---|---|
| (1)–(3), (6), §5 | Favorable. Con $s_A\ge\zeta$ para $0<\zeta<s_0$ fijo, la señal puede depender de $A$. Los máximos de norma tienden a $1/2$ en el orden de (3). Bastan signos reales para la entrada y una señal dual no negativa. Con entradas indicadoras la energía límite es $1/16$. |
| (7)–(12) | Favorable bajo el teorema 3.1 de Conlon, Fox y Zhao. Por etapa, la forma del patrón y el exponente del paso son fijos. El paso puede tener cualquiera de los signos y se elige con la progresión. |
| (13)–(22), (4) | Favorable. Una misma $S$ logra al menos $1/4-o(1)$ en **media absoluta** para cada mitad de una lista previa con $\log\#\mathcal L_n=o(n^{1-\alpha})$. |
| (23)–(34), (5) | Favorable, incluida (24a). Otra señal $g$ cumple la cuota por ventanas y da una media absoluta de al menos $\sqrt{1-s_0}/4-o(1)$ en esa lista. El umbral para $u>1/e$ se supera con margen. |
| §§6.4–6.5 | Favorables por separado. El tamaño $\exp(a_* n^{1-\alpha})$ con $a_*>0$ pequeño se da en $I$ con margen fijo sobre $s_0/2$ para $u>1/e$. La versión en todos los tramos macroscópicos conserva el régimen de logaritmo sublineal en $n^{1-\alpha}$. Se mantienen las etiquetas de primos de $n$. |
| (35)–(37) | Favorable. Una mitad libre derrota a ambas señales construidas. Falla la cuota exacta. La condición de soporte en $J$ excluye incluso $\delta=1-\alpha$. |
| (38)–(45) | Favorable. El control local de las clases es incondicional en (41). El soporte escaso y (45) usan la pérdida relativa tendente a cero. La mejora del exponente exige una cota superior aún pendiente. |

## 1. Selección previa, signos y techo

Trabajo con $1/3<u<v<1/2$, $2v<\alpha<1$, $N=\lfloor n^\alpha\rfloor$, $0<\delta<1-\alpha$ fijos salvo $N,n$. Son $I=[1,n]$ y $J=[N,n+1-N]$ de enteros. Las entradas se extienden por cero a la recta. La media $E$ divide por $n$. Escribo $e(t)=\exp(2\pi i t)$, $\|g\|_2^2=E|g|^2$ y $\widehat g(t)=E g(x)e(-tx)$. Pongo $\mathcal P=\mathbb P\cap(n^u,n^v]$, $s_A=\sum_{p\in A}1/p$, $s=s_{\mathcal P}\to s_0=\log(v/u)$. Para verificar los extremos basta sumar $\Lambda$ en intervalos $(l,2l]$ mediante $\log\binom{2l}l$, que cuenta al menos todas esas potencias primas con peso $\log p$. Se obtiene $\sum_{j\le x}\Lambda(j)=O(x)$ y $\pi(x)\ll x/\log x$. En la factorización de $\lfloor x\rfloor!$ se pueden quitar los suelos a coste $O(x)$ y la contribución de potencias superiores es $O(x\sum_p\log p/(p(p-1)))=O(x)$. Por integración del logaritmo y sumación parcial resulta la masa indicada con error $O_{u,v}(1/\log n)$.

Para $A\subseteq\mathcal P$, $T_A$ tiene núcleo $(N-|j|)_+N^{-2}\sum_{p\in A}(p1_{p\mid j}-1)$. Por ortogonalidad aditiva su símbolo suma los triángulos de Fourier $F_N(t)=|N^{-1}\sum_{j<N,\ j\ge0}e(jt)|^2$ trasladados a $a/p$, $1\le a<p$. Las fracciones están a distancia circular mutua $\ge n^{-2v}$. Desde cualquier punto, salvo la más próxima, la $j$-ésima distancia es $\ge j n^{-2v}/2$. Así la cola es $O(\gamma)$ para $\gamma=n^{4v}/N^2=o(1)$ por $F_N(t)\le(2N\|t\|_{\mathbb T})^{-2}$. La no negatividad y el techo $1+O(\gamma)$ dan (6) por Parseval en $\mathbb Z$.

Para $|f|\le1$ real o compleja y $D\subseteq J$, $|D|\le hn$, se sigue
$$
 \|1_DT_Af\|_2\le 1/2+\sqrt h/2+O(\gamma).
$$
La misma cota para $L_A(g)=E|T_Ag|$ se obtiene restando $g/2$ si $\|g\|_2=1$ y su soporte tiene a lo sumo $hn$ sitios. A la inversa, con $g\ge0$ basta una pareja real $EgT_A f\ge1/2-o(1)$ en soporte $o(n)$. La condición $\Delta(g)\le n^{-\delta}$ se impone sobre el cuadrado de esta señal dual. Para los signos $f$ se tiene además $f^2=1$ en $I$. Por Cauchy la pareja minora la primera norma usando ese soporte para $D$. Por simetría minora $L_A(g)$, que se alcanza en la pareja tomando $f=\operatorname{sgn}(T_Ag)$ y $+1$ en los ceros. No se identifica la dualidad real con la compleja a tamaño finito. En [B-270 §5.2](../../packets/multiplicador_primos/informe.md) el cambio a norma de conteo manda $g$ a $g/\sqrt n$. Recortar la salida en $O(N)$ sitios cuesta $O(\sqrt{N/n})$ en $L_A$. En $J$, $T_A1_I=m_A(0)=O(\gamma)$ por separación de cero. La correspondencia entre indicadoras y signos reduce a la mitad la norma límite, de donde el $1/16$.

## 2. La progresión corta y la entrada externa

### 2.1. Hipótesis exactas

Cotejé [Conlon, Fox y Zhao, *A relative Szemerédi theorem*, arXiv:1305.5440v2](https://arxiv.org/pdf/1305.5440v2), 25 de noviembre de 2014, SHA-256 `653a46b8e4427eff014e5e18f3e8579bb2c9d0e9276621ef445623d97abf342c`. La definición 2.8, p. 5, (4), usa dos copias independientes de cada variable y exponentes arbitrarios en $\{0,1\}$. El teorema 3.1, p. 8, (8), usa homomorfismos entre grupos aditivos finitos, con diferencias que generan el grupo de llegada. Su medida puede ser cualquier función no negativa que cumpla esa condición de formas. Según la convención tras el teorema 2.4, el tamaño suficiente depende también de los errores de las formas.

En el teorema tomo $J_{\rm CFZ}=\mathcal D=D_+\cup\{a,a+1,b\}$ como en el autor, $k=|\mathcal D|\ge3$, $Z=Z'=\mathbb Z/M$, $\phi_j(t)=jt$. La diferencia entre los anclajes consecutivos es la identidad. El mapa
$$
 (x_i)\longmapsto (z,t)=\left(\sum_i i x_i,-\sum_i x_i\right)
$$
tiene exactamente $M^{k-2}$ preimágenes por par, pues las columnas de $a,a+1$ tienen determinante unidad. La forma que omite $j$ es $z+jt$. Duplicar en esa arista los $k-1$ índices da precisamente las $k2^{k-1}$ formas de (8), con todos sus subproductos, incluido el vacío. Cambiar $j$ altera el índice omitido y cambiar una copia altera el soporte. Las partes lineales son no nulas y dos cualesquiera son independientes sobre $\mathbb Q$. Ningún argumento exige $M$ primo.

Reconstruí la reducción de las pp. 8–10. En la fibra de $(z,t)$, suprimir $x_j$ es una biyección a la fibra de la forma $z+jt$, pues $t$ determina la coordenada suprimida. Si en cada arista se retuviera más de $1-1/k$ de esa fibra, habría por unión una tupla íntegra retenida. Tras la retirada relativa, las imágenes con esa fracción retenida no contienen un patrón. Con $t=0$ sus complementos cubren todo $Z'$ y las pérdidas totales menores que $\mathbb E f$ lo contradicen. Esto da (9), uniforme para una densidad fija y errores uniformes. Si fallara para una secuencia de elecciones de origen, esa misma secuencia cumpliría la condición de formas.

Leí asimismo la prueba de los §§4–6. La retirada relativa usa el lema denso 2.11, regularidad débil y recuento por sustitución de una arista cada vez. En la p. 15, demostración del lema 6.3, hay una errata de recuento. El producto de $2^r$ factores centrados, $r=|e_1|$, tiene **$2^{2^r}$** sumandos al expandir. Basta que sean finitos a dimensión fija. Cada media de la expansión entra en (4) y la suma de signos es $(1-1)^{2^r}=0$. Esto conserva el $o(1)$ usado en (28)–(29) de esa fuente. El dictamen utiliza el teorema 3.1 como entrada externa. No certifica la cadena de resultados densos anterior al artículo. La referencia de Green y Tao en el informe motiva el peso. No utilizo una estimación importada de esa referencia.

### 2.2. Densidad y mayorante trasladada

Fijados $c>0$, $0<\tau<1$, $B_0\ge1$ y dos conjuntos finitos disjuntos $D_\pm$ de enteros, se suponen $\ge cQ/\log Q$ primos dados en $[Q,2Q]$. Para $l=b-a$, $M=\lfloor Q^{\tau/2}\rfloor$, $w=\log\log M$, $W=\prod_{p\le w}p=M^{o(1)}$, se conserva una clase reducida con $\ge cQ/(\varphi(W)\log Q)$ primos. Descartar el resto final de menos de $m=\lfloor M/(4l+4)\rfloor$ índices cuesta una fracción decreciente. Hay $O(Q/(Wm))$ tramos completos. Por tanto uno de ellos, $C+Wy$ con $0\le y<m$, tiene $\gg MW/(\varphi(W)\log Q)$ primos dados. No se presupone densidad en cada intervalo corto.

Tomo $h_0=\max(k2^{k-1},k+1)$, $R_0=M^{1/(100h_0)}$, $L=\log R_0$. Con $\chi$ suave real de soporte compacto en $(-1,1)$, $\chi(0)>0$, $\int_0^\infty(\chi')^2=1$, la mayorante en representantes $0\le y<M$ es
$$
 \nu(y)=\frac{\varphi(W)}W L
 \left(\sum_{d\mid C+Wy}\mu(d)\chi(\log d/L)\right)^2.
$$
En cada primo vale $A_0=(\varphi(W)/W)L\chi(0)^2$ porque $C\ge Q>R_0$. De $W/\varphi(W)\le w$ resulta $A_0\to\infty$. La función igual a $A_0$ solo en los primos elegidos del tramo y cero fuera tiene media $\gg L/\log Q\gg1$ con parámetros fijos.

Para $h\le h_0$ formas afines de partes lineales fijas no nulas y no proporcionales por pares basta una caja de lados al menos $M^{1/2}$ y argumentos positivos. Tras expandir los cuadrados quedan a lo sumo $R_0^{2h}$ tuplas de divisores relevantes, de mínimo común múltiplo $D\le R_0^{2h}$. Reducir cada variable módulo $D$ cuesta $O(DM^{-1/2})$ en variación total. El error agregado, incluido el prefactor, es
$$
 O(L^h M^{4h/(100h_0)-1/2})=o(1).
$$
No depende del tamaño de $C$. Para $p\le w$ los argumentos son unidades. Para $p>w$ la anulación de una forma tiene probabilidad $1/p$ y la de dos formas $1/p^2$ por los menores fijos y $(W,p)=1$. Para más índices solo se usa la última cota superior. El ensayo del §7 detecta el error de imponer independencia completa.

Para detallar la normalización de (12), por Fourier de $e^t\chi(t)$ en la variable real escribo $\chi(t)=\int\rho(z)\exp(-(1+iz)t)\,dz$ con $\rho$ de Schwartz. Sean $s_i=(1+iz_i)/L$, $s_i'=(1+iz_i')/L$. Tras el reemplazo modular, la suma sobre tuplas se puede extender a todos los divisores cuadrados libres en la integral. Su producto absoluto se mayora por $\zeta(1+1/L)^{4^h}$ ya que cualquier selección local no vacía aporta como máximo $p^{-1-1/L}$. Este crecimiento polinómico en $L$ permite Fubini y descartar $|z|>\sqrt L$ a coste $o(1)$ aun con $L^h$.

Para $p>w$, los términos que afectan a un único índice son $-p^{-1-s_i}-p^{-1-s_i'}+p^{-1-s_i-s_i'}$. Los que afectan al menos a dos cuestan $O_h(p^{-2})$. Por ello el factor local coincide hasta error relativo $O_h(p^{-2})$ con
$$
 \prod_i\frac{(1-p^{-1-s_i})(1-p^{-1-s_i'})}{1-p^{-1-s_i-s_i'}} .
$$
El error del producto es $O_h(1/w)$. Al completarlo con los primos pequeños se debe **dividir** por sus factores. En cada pareja aportan $(1+o(1))W/\varphi(W)$, pues la variación de los logaritmos está acotada por $O(L^{-1/2}\sum_{p\le w}(\log p)/p)$. Para $\Re s>0$ y $|s|=o(1)$ se tiene $\zeta(1+s)=1/s+O(1)$ con error uniforme por comparación de suma e integral de $x^{-1-s}$ mediante su derivada. Se cancelan las constantes de (10), quedando por pareja
$$
 \frac{(1+iz)(1+iz')}{2+i(z+z')}(1+o(1)).
$$
El módulo crece a lo sumo polinómicamente, por lo que la integral del error absoluto es $o(1)$. La representación de $1/(2+i(z+z'))$ por la integral exponencial en $[0,\infty)$ deja dos derivadas de $\chi$ y valor uno. Se obtiene la media $1+o(1)$ uniforme incluso al variar las traslaciones.

### 2.3. De las cajas a los enteros

Al dividir cada eje en $\lfloor M^{1/4}\rfloor$ tramos casi iguales, cada caja tiene lados $\asymp M^{3/4}$. Fuera de una fracción $O(M^{-1/4})$ de cajas se ajusta una constante por forma para tomar representantes. En efecto, fijados los demás tramos, mover uno de coeficiente no nulo solo permite $O(1)$ tramos que tocan una frontera de reducción. En las cajas malas se suman por positividad los $O(1)$ productos posibles con constantes ajustadas en toda la caja. Cada uno tiene media acotada por la prueba anterior, pues $Q\gg WM$ y los argumentos siguen positivos. Esto cubre las formas de (8) y, por separado, las $k+1$ formas $x+jt$ con $j\in\mathcal D\cup\{j_0\}$, $j_0\in D_-$. Estas últimas tienen vectores $(1,j)$.

De (9) sobreviven $\gg M^2/A_0^k$ pares. El paso cero cuesta $M$ y cada posición adicional prima cuesta $O(M^2/A_0^{k+1})$ por la media de esas $k+1$ formas. Ambas pérdidas son despreciables porque $A_0\to\infty$ y $A_0=O(\log M)$. Con los representantes $y_a,y_{a+1},y_b$ en $[0,m)$, se tiene $t'=y_{a+1}-y_a\ne0$ y $y_a+lt'=y_b$ por congruencia y diferencia absoluta menor que $(l+1)m<M$. La interpolación incluye el índice cero y todas las posiciones de $D_\pm$. Así $P=C+W(y_a-at')$, $d=Wt'$ cumplen $0<|d|\le Wm\le Q^\tau$. Los valores excluidos de primalidad son mayores que uno y los divisores hasta $B_0$ están evitados por $W$ eventualmente. Esto prueba (7), incluso si uno de los dos conjuntos iniciales es vacío.

## 3. Concentración con signo y control del cuadrado

### 3.1. La proyección en el plano

Sea $q$ un primo impar. En las $q+1$ rectas por el origen de $\mathbb F_q^2$ se reparten signos $\sigma$ por mitades y se pone $\sigma(0)=0$. Para $F(i,j)=\sigma(-j,i)$ y $Y=q1_{(0,0)}$ prolongados en celdas semiabiertas de lado $1/q$ al toro, el sumatorio discreto de Fourier sobre una recta sin cero vale $q1_{\xi\perp L}-1$. Los $-1$ se cancelan por equilibrio. Queda $q\sigma(\bar\xi)$ si $\bar\xi\ne0$ y cero si $\bar\xi=0$. El factor de Fourier de la primera celda es común y da (13). La rotación envía cada recta a la ortogonal, incluso si coincide con su ortogonal.

Por $FY=0$, Parseval y $\|Y\|_2=1$, las energías de $Y$ en los signos positivo y negativo valen $(1-q^{-2})/2$ cada una. En $\bar\xi=0$ solo contribuye la constante $1/q$. La fila $r=0$ tiene energía $1/q$ por el cuadrado de la integral parcial de $Y$. Basta tomar $q^{-1}+(2q^2)^{-1}<\eta$, luego $K$ fijo grande para conservar $t_*\ge1/2-\eta$ al multiplicar por los pesos producto de Fejér. La suavización de $Y$ hacia dentro de la celda con renormalización a norma uno da $W_*\ge0$ con error $\le\eta$ en norma dos. Para cualquier sublista estable por negación la proyección parcial de $F_K$ es real y de norma a lo sumo uno. Sustituir $Y$ por $W_*$ en la pareja cuesta $\le\eta$ por Cauchy. Esto verifica (14)–(15) sin coste de tomar una parte real positiva.

### 3.2. Denominadores, numeradores y separación

Una masa recíproca $\ge\zeta'>0$ repartida en $O(\log n)$ intervalos diádicos asegura $\gg Q/\log Q$ primos en uno de ellos con $n^u/2\le Q\le n^v$. La constante puede depender de $\zeta'$. Para $D=\operatorname{mcm}(1,\ldots,K)$ las posiciones $-Dl/r$ son enteras. Dos posiciones iguales tienen determinante nulo, luego las dos reducciones no nulas reciben el mismo signo. Solo se imponen los modos de (16) con $r\ne0$ y $\bar\xi\ne0$. Se aplica (7) con $B_0=K$ y $H=Dd$. Tanto los primos seleccionados como los compuestos quedan coprimos con $r$.

Por $3u>1$ y $\alpha>2v$ cabe intercalar $1-\alpha<\beta_1<\beta_2<\min(u,3u-\alpha)$ y elegir $\kappa,\tau>0$ pequeños para (17). Divido $J$ en $B\sim n^{1-\alpha}/C_*$ bloques casi iguales con $C_*>4$ fijo en esta etapa. Para cualquier secuencia de patrones, incluso repetidos, se asignan primos $n^{\beta_1}<R_b\le n^{\beta_2}$. La frecuencia en el bloque $b$ es $\theta_{b,\xi}=R_b(rP+lH)/P^2$. Para $0<\|\xi\|_\infty\le 2n^\kappa$ el entero entre paréntesis es no nulo por $\kappa+v\tau<u$ y la frecuencia es $o(1)$ por $\beta_2+\kappa<u$. En cada bloque las diferencias no triviales de modos de radio $n^\kappa$ cuestan al menos $P^{-2}\ge n^{-2v}/4$ en distancia a cero.

Para un modo nuevo y otro previo, hacer variar $R_b$ un entero a la vez da paso absoluto al menos $P^{-2}$ dentro de un tramo $o(1)$. La prohibición de distancia menor que $n^{-2v}/8$ elimina $O(1)$ enteros. El total por bloque es $O(Bn^{4\kappa})=o(n^{\beta_1})$. Cada denominador tiene $O(1)$ divisores primos mayores que $n^{\beta_1}$ y su lista es finita a etapa fija. La masa límite $\log(\beta_2/\beta_1)>0$ da $\gg n^{\beta_1}$ candidatos. Esto deja libertad para escoger los numeradores **después** del muestreo.

Al escribir $p_\xi=P-lH/r$ se obtiene exactamente
$$
 R_br/p_\xi-\theta_{b,\xi}
 =R_br(P-p_\xi)^2/(P^2p_\xi)=O_K(n^{\beta_2}Q^{2\tau-3})=o(1/N).
$$
La fracción es reducida y $0<|R_br|<p_\xi$ eventualmente. Un denominador compuesto o un primo ausente separa la fracción de todos los centros presentes por $\ge n^{-2v}/2$. La fila $r=0$ tiene frecuencias $o(n^{-v})$ por $\beta_2+v-u(2-\tau)<u+v-\alpha-u\tau<0$. Todos los centros están a distancia $\ge n^{-v}$ de cero. Esto justifica (18)–(19), incluida la fila descartada. La precisión requerida aquí es $o(1/N)$.

### 3.3. Precisión de potencia y pareja

En cada bloque evalúo $W_*$ y $F_K$ en $(R_bx/P,R_bHx/P^2)\bmod1$ para formar $S'$ y $f$. Se ponen a cero fuera de $J$. En cada tramo de longitud $\ge N/2$ del bloque, todo carácter fijo no constante tiene media $O(n^{2v}/N)=o(1)$. Por aproximación trigonométrica hay equidistribución uniforme para funciones continuas y para la celda de frontera nula. Así $\|S'\|_2^2=1+o(1)$, su soporte tiene proporción $\le q^{-2}+o(1)$ y $|f|\le1$.

La equidistribución por sí sola no da la potencia de (20). Expando $W_*^2-1$, de media cero, con coeficientes de módulo $\le1$. Por suavidad, el truncamiento a $n^\kappa$ cuesta $O_{\rm etapa}(n^{-2})$ en norma uniforme. Tras cualquier traslación de las frecuencias, una sola onda puede costar $\max_b|I_b|$ en la suma sin dividir por $n$. El resto cuesta $O(n^{2v}\log n)$ **en total**, por la separación conjunta de los bloques y la serie geométrica. Agrego $2(N-1)$ por el exterior de $J$. Al normalizar $S=S'/\|S'\|_2$ el coste en media absoluta de los cuadrados es $|1-E(S')^2|$, ya acotado en frecuencia cero. Resulta $\Delta(S)=O(C_*N/n)$ a etapa fija, con $\Delta(S)=\sup_\theta|E(S^2-1)e(\theta x)|$. Como $\alpha>2v$ y $\delta<1-\alpha$ se obtiene $\Delta(S)\le n^{-\delta}$ eventualmente.

En el interior de cada bloque tras perder $N$ sitios por extremo, (19) conserva los modos positivos cuyos primos pertenecen a $A$. La pareja con $W_*$ vale $Y_A(\mathcal B_b)=\sum_{\xi\in\mathcal V}t_\xi1_{p_\xi\in A}$ hasta $\eta+o(1)$ por (15) y la equidistribución. El borde tiene masa de $S^2$ a lo sumo $O(1/C_*)+o(1)$, usando la misma prueba en tramos de $N$ enteros. Su coste en la pareja es $O(C_*^{-1/2})+o(1)$ por (6). Reponer la longitud y sustituir los pesos por $1/B$ cuesta $O(1/C_*+N/n+B/n)$. Esto da (21) uniformemente en $A$, con constantes absolutas en las pérdidas de borde gracias a la normalización.

Para una selección previa con $s_A\ge\zeta$ fijo se repite un patrón con todos los primos positivos en $A$ y se cambian los numeradores. La media de ganancias vale $t_*$. El techo del §1 y (21) dan (2)–(3) al enviar primero $n$ a infinito a etapa fija y después $\eta\downarrow0$, $q,K,C_*\to\infty$ con $C_*^{-1/2}\le\eta$. Los umbrales de etapa pueden ser independientes de $A$. Una diagonal creciente con todos los errores $\le\eta$ da soporte $o(n)$. Para (3) cabe en cualquier $hn$ con $h>0$ fijo antes de hacer $h\downarrow0$. Esto no controla un $h_n$ impuesto de antemano.

## 4. Una señal para muchas mitades

### 4.1. El orden de elección

Una mitad cumple $|s_A-s/2|\le n^{-u}$. Existe por suma sucesiva, ya que cada peso es $<n^{-u}$. Fijada una lista previa no vacía, para cualquier probabilidad $\pi$ sobre ella defino $\lambda_p=\Pr_\pi(p\in A)$. Como $\sum\lambda_p/p\ge s/2-n^{-u}$, los primos con $\lambda_p\ge1/2-\eta$ tienen masa $\ge(\eta s-n^{-u})/(1/2+\eta)$. A etapa fija esta masa está separada de cero. Un patrón sobre ellos da (22) por linealidad, incluso si varias pendientes usan el mismo primo.

Los vectores de ganancias posibles son finitos. Si su envolvente convexa no cortara el ortante de cotas inferiores $(1/2-\eta)t_*$ en todas las coordenadas, la separación estricta daría una forma lineal de coeficientes no negativos, no todos nulos, por acotación inferior en el ortante. Normalizar su suma a uno contradice (22). Se puede por tanto muestrear una ley común de patrones. Para cada $A$ la variable de ganancia está en $[0,1/2]$. Con la cota más laxa $[0,1]$, la segunda derivada del logaritmo de la función generadora centrada es una varianza $\le1/4$. Aplicar Markov con parámetro $4\eta$ da probabilidad $\le\exp(-2B\eta^2)$ para el defecto $\eta$. Basta la unión sobre la lista, pues $\log|\mathcal L_n|=o(B)$ a etapa fija. Elegir entonces los $R_b$ deja las ganancias intactas. Así se obtiene (4) para una misma $S$, que depende de la lista. La mitad de peor salida dentro de ella puede decidirse al final.

### 4.2. Qué ven las ventanas de la primera señal

A etapa fija, aproximo $W_*$ por un truncamiento de su serie a error uniforme $\eta$. Retiro todo primo con algún centro a distancia $\le n^{-2v}/3$ de un modo en un bloque. Como máximo hay uno por modo y bloque, de modo que el conjunto retirado $U$ cumple $s_U\ll_{\rm etapa}Bn^{-u}=o(1)$ por $1-\alpha<u$. Para $V=\mathcal P\setminus U$ y $A\subseteq V$, todos los multiplicadores del aproximante son $O(\gamma)$. El interior y el coste de borde anterior dan (24), aplicando Cauchy con la longitud retirada para $L_A(S)$ y con la masa retirada de $S^2$ para $ES T_VS$. En esa pareja coincide la convolución cíclica con la de la recta por el soporte en $J$. Escribo $e_{p,a}(G)$ para la suma de $|\widehat G(j/n)|^2$ sobre $0\le j<n$ con $\|j/n-a/p\|_{\mathbb T}\le R/n$, $R=(\log n)^3$. En cada ventana correspondiente a $p\in V$ el símbolo de $V$ vale al menos $1-o(1)$ por $NR/n=o(1)$. Son disjuntas por $Rn^{2v-1}=o(1)$. Positividad y Parseval dan (25) al diagonalizar.

Comprobé en particular (24a) para $C_*$ fijo. Se suprime la constante del aproximante a coste $\le1/q$ por Cauchy en la celda. La suma de cuadrados de coeficientes de los demás modos en todos los bloques es $\le B$. En filas $j/n$ a distancia $\le n^{-2v}/6$ de un centro de $V$, las columnas
$$
 M_{j,b,\xi}=E1_{I_b}e((\theta_{b,\xi}-j/n)x)
$$
distan en frecuencia al menos $n^{-2v}/6$ de la fila. La suma de módulos es $O(\log n)$ por columna y $O(n^{2v-1}\log n)$ por fila. Por Cauchy con pesos $|M_{j,b,\xi}|$ la norma de operador al cuadrado es a lo sumo el producto de ambas cotas. El coste en energía es $O(Bn^{2v-1}\log^2 n)=o(1)$. En el resto de filas el símbolo es $O(\gamma)$. No hay vuelta cíclica en ningún sitio de $I$ porque todo el soporte de entrada está en $J$ y el radio es $N-1$. Se sigue $\sup_{A\subseteq V}\|T_AS\|_2\ll\eta+o(1)$.

### 4.3. Reparto por grupos y mezcla

Para $k_0=\lfloor(\log n)^{1/3}\rfloor$ corto la sucesión de primos al cruzar cada múltiplo de $s/k_0$, con errores de masa $O(n^{-u})$. En cada uno de $k_0$ tramos casi iguales activo solo el grupo correspondiente en clase cero. El grado $D$ verifica (26) por una unidad de redondeo por primo o pareja ordenada distinta. Para $r_0=ED\sim s_0/k_0$, $H_0=\sqrt{D/r_0}$ tiene soporte de proporción $\le r_0$. Por $(D-\sqrt D)^2\le D(D-1)$ y la masa del grupo de cada tramo, quitar la raíz y centrar a $F_0=(D-s_{A_i})/\sqrt{r_0}$ cuesta $O(k_0^{-1/2})$ en norma dos.

Para (28) se calcula con $H_0^2=D/r_0$. En cada escala $T\le p<2T$ las fracciones no nulas están separadas por $1/(4T^2)$. El coeficiente $1/p$ más próximo a una frecuencia trasladada cuesta a lo sumo $1/T$ antes de dividir por $r_0$. Los demás cuestan juntos $O(T\log n/n)$. Sumando las escalas y contando el error de las constantes de grupo resulta
$$
 \Delta(H_0)\ll k_0(n^{-u}+n^{v-1}\log n)=o(N/n),
$$
también al insertar un indicador de intervalo con divisor $n$. Para (29) la matriz de Gram en un tramo $B'$ tiene diagonal $|B'|/n$ y sumas de módulos fuera de ella $O(n^{2v-1}\log n)$ por fila y columna. La misma norma superior sirve por dualidad para el muestreo exacto con norma de conteo.

En los interiores, sustituir el símbolo por $1_{p\in A}$ sobre las ondas de $F_0$ cuesta $O(\sqrt{k_0}\gamma)$ en norma dos por (29), dado que sus coeficientes tienen suma de cuadrados $\le s/r_0$. La salida principal tiene módulo $\le(D+s_{A_i})/\sqrt{r_0}$, de media $O(k_0^{-1/2})$. Los extremos cuestan $O(\sqrt{k_0N/n})$ por (6). Con (27) se obtiene (30) simultáneamente para todas las selecciones.

Cada columna de Fourier de $F_0$ sin coeficiente corresponde a una onda $\xi=a/p$ en su propio tramo de actividad. Fuera de su **propia** ventana, incluso dentro de las demás, las entradas tienen módulo $\ll(1+n\|\xi-j/n\|_{\mathbb T})^{-1}$. Para la matriz retirada se suman $O(\log n)$ por columna y $O(1/R+n^{2v-1}\log n)$ por fila. La pérdida de norma al aplicarla al vector de coeficientes es
$$
 O\left(\sqrt{k_0\log n(1/R+n^{2v-1}\log n)}\right)=o(1).
$$
Las columnas restantes tienen soportes disjuntos. Por Parseval y la cola cuadrática, la energía de cada una antes del coeficiente vale $1/k_0+O(1/n+1/R)$. Multiplicar por $1/(p^2r_0)$ da $(1+o(1))/(s p^2)$ uniformemente. Pasar de vectores $x,y$ a energías cuesta en norma uno a lo sumo $(\|x\|_2+\|y\|_2)\|x-y\|_2$. Esto da (31). En los centros exactos la matriz de $F_0$ tiene diagonal $O(1/k_0)$ y norma fuera de ella $O(n^{2v-1}\log n)$. Después de multiplicar por $O(\sqrt{k_0})$ y reponer $H_0$ por la dual de (29) sale (32).

El recorte a $J$ retira masa $\mu_0=O(N/n)$ de $H_0^2$ por (28). Su normalización $H_1$ cambia el cuadrado en media absoluta $2\mu_0$ y la señal en norma dos al cuadrado $2-2\sqrt{1-\mu_0}$. En
$$
 g=\sqrt{(1-s_0)S^2+s_0 H_1^2}
$$
las discrepancias se pagan con los pesos exactos, positivos de suma uno. La diferencia respecto de $\sqrt{1-s_0}\,S+\sqrt{s_0}\,H_1$ se acota puntualmente por $S1_{\operatorname{supp} H_1}$. Su norma dos tiende a cero porque $S$ está acotada a etapa fija y la densidad del soporte de $H_1$ tiende a cero. Solo se usa esta proximidad para conclusiones sin tasa. De (4), (6), (30) resulta la primera cota de (5). En las ventanas de $V$, (25) permite comparar las energías de $g$ con $s_0 e_{p,a}(H_1)$ con error total $o(1)$. Aplicar (31) y $s\to s_0$ da la cuota. En $U$ el déficit cuesta a lo sumo $s_U$. En conjunto $\sum_{p\in\mathcal P}\sum_{a=1}^{p-1}(p^{-2}-e_{p,a}(g))_+=o(1)$. Para la cuota por primo de B-273 (27) solo falta agregar $\sum_p1/p^2=o(1)$ y, en su caso, el peso de los centros borrados.

### 4.4. Las dos ampliaciones

Si $u>1/e$, entonces $s_0<1-\log 2\le1/3$ y $\sqrt{1-s_0}/4>1/6>s_0/2$. El margen es fijo. Se permite fijar $C_*$ grande y una pérdida fija $\eta_0$ pequeña en el umbral de (22) y en la desviación empírica. Con $a_*<\eta_0^2/C_*$ la unión de fallos tiende a cero para listas de tamaño $\le\exp(a_*n^{1-\alpha})$. Para las aproximaciones y el soporte se sigue enviando $\eta$ a cero. La estimación (24a) evita una pérdida fija en (25). En (20) solo el error de truncamiento requiere ajustar el tamaño por etapa. Se logra así $\Delta(g)\le C N/n$ con $C$ fijo en esta versión y una media absoluta al menos $s_0/2+b_*$, $b_*>0$. El margen se obtiene en el intervalo global con las señales recortadas a $J$.

Para los tramos $I'$ de longitud $m\ge cn$, $c>0$ fijo, la prueba de §6.5 cambia dos elecciones.

* Con $C_*\to\infty$ por etapas, se impone el control muestral en toda sucesión consecutiva de al menos $\eta B$ bloques. La unión de fallos es $\le B^2|\mathcal L_n|\exp(-2\eta^3B)=o(1)$ a etapa fija. Cada $I'$ contiene al menos $cB-O(1)$ bloques completos y a lo sumo dos fragmentos. La longitud perdida es $O(C_*N)$. La estimación (20) con divisor $m$ vale para el tramo y para sus extremos. La masa normalizada perdida es $o_c(1)$ y cambiar el radio entre $\lfloor m^\alpha\rfloor$ y $N$ conserva los errores de símbolo, pues $m^\alpha\gg_c N$. Para (25) se puede retirar temporalmente el borde exterior de longitud $N$ por lado y reponerlo por Parseval.
* Se activan los $k_0$ grupos en $k_0$ ciclos de $k_0$ piezas, con una misma clase por primo durante toda su actividad. En $I'$ el tiempo relativo activo por primo es $1/k_0+O_c(k_0^{-2}+k_0/n)$ por los dos ciclos parciales y el redondeo en los completos. Cada primo o pareja se cuenta a lo sumo $k_0$ veces. Usando la masa de cada grupo en cada pieza se obtiene $r_m=E_{I'} D=s/k_0+O_c(n^{-u}+k_0 n^{v-1})$ y $E_{I'} D(D-1)\ll_c k_0^{-2}+k_0n^{2v-1}$, con divisor $m$. La discrepancia local para $D/r_m$ es $\ll_c k_0n^{-u}+k_0^2n^{v-1}\log n=o(N/m)$ al sumar hasta $k_0$ tramos por onda. Los errores de salida siguen siendo pequeños, de órdenes $\sqrt{k_0^2 N/n}$ y $k_0\gamma$ además de la aproximación de la raíz. En las colas de Fourier el coste de norma se multiplica a lo sumo por $O_c(k_0)$. Sigue siendo $o_c(1)$ porque $k_0^3\log n/(\log m)^3\to0$. La energía perdida por una columna antes de su coeficiente es $O(k_0^2/(\log m)^3)=o(1/k_0)$. La diagonal exacta sigue siendo $O_c(1/k_0)$.

Así (31)–(32) se conservan también al recortar hasta $N$ posiciones por extremo y renormalizar. En la mezcla local los pesos efectivos son proporcionales a $(1-s_0)\|S\|_{2,I'}^2$ y $s_0\|H_1\|_{2,I'}^2$ después de los recortes. Se usan esos pesos, de suma uno tras normalizar, para la potencia $m^{-\delta}$. Sus límites bastan para las ganancias y ventanas. Se imponen los errores para $c=2\eta$ en cada etapa y así las mismas sucesiones $S,g$ sirven para cada $c>0$ fijo. Cada tramo usa su propia malla, su propio divisor $m$ y la banda de primos de $n$. El soporte en el interior **local** se obtiene al retirar el borde local. Sin retirarlo se afirma soporte escaso en el tramo.

## 5. Qué excluye a estas señales

Por $s_U=o(1)$ existe una mitad $A\subseteq V$ escogida al conocer los bloques. De (24) o (24a), (30) y (34) resulta $L_A(S)+L_A(g)=o(1)$. Esta afirmación se refiere a las señales construidas. No asegura una mitad barata para una señal arbitraria.

En (36) los inicios $2-N,\ldots,n$ suman $n+N-1$. Cada pareja de sitios a distancia $j$ ocurre $(N-j)_+$ veces y la suma de las fases para un primo da $p1_{p\mid j}-1$. La suma de los promedios en todos los inicios es $n\widehat S(\xi)$, de donde el factor $n/(n+N-1)$ por Cauchy. Como $ES T_V S=o(1)$, la energía exacta de $S$ en $V$ es $o(1)$ y lo mismo vale para $g$ por (32), (34) y la dual de (29). El déficit total de (35) queda entre $s_V-o(1)$ y $s$. Este argumento admite energía en $U$. El anexo A aporta un contraste más fuerte, sin usarlo aquí.

Para (37), $m=\lfloor(N-1)/2\rfloor$ y los triángulos de radio $m$ centrados en $0,\pm m$ viven en los enteros de distancia cíclica $\le2m-1\le N-2$ a cero. Esos sitios están fuera de $J$ al identificar $0$ con $n$. Por ortogonalidad, la media de $D(t)=E(1-G^2)e(tx)$ con pesos $P_m(j/n)/n$ vale $m/n$, y lo mismo con el factor $\cos(2\pi mt)$. La medida de esos pesos enviada por $t\mapsto mt$ converge a la uniforme. Para $k\ne0$ fijo, $km+l$ con $|l|<m$ nunca es múltiplo de $n$ eventualmente. Esto verifica cada carácter y la masa es uno. La integral de $|1+\sqrt2\cos(2\pi t)|$ es $1/2+2/\pi$ por el cambio de signo en $3/8,5/8$. Combinando las medias resulta
$$
 \Delta(G)\ge\left(\frac{1+\sqrt2}{1+4/\pi}-o(1)\right)\frac Nn
 >1{,}06\,\frac Nn .
$$
El suelo de $n^\alpha$ no afecta a la exclusión de $\delta=1-\alpha$. Queda claro por qué la precisión de [B-273 (4)](../../packets/energia_breve/informe.md), $\delta'=0{,}264$ y $1-\alpha=0{,}001$, se exige en todo $I$.

## 6. Comparación aritmética y alcance en el problema

### 6.1. El contraste local

La cantidad $\mathcal D_N$ de (38) usa hasta $\lfloor n/N\rfloor$ intervalos disjuntos y una frecuencia libre por intervalo. La suma de los módulos de los coeficientes de un intervalo en la malla de $n$ sitios es $O(\log(2n))$ por la serie geométrica. Esto prueba la primera cota de (39). La segunda usa disjunción y $E|G^2-G'^2|\le2\|G-G'\|_2$ a norma uno. Con $\theta_b=-R_b/P$ en el bloque $b$, la parte real del carácter en el soporte de $S$ es $\ge\cos(2\pi/q)$. Restar las constantes cuesta $O(Bn^v/n)=o(1)$, porque $0<R_b<P/2$. Por (28), (39) y el recorte, $\mathcal D_N(H_1)=o(1)$. La identidad de cuadrados (33) prueba (40).

Fijo ahora $1/e<b_0<b_1<u$ y $\mathcal B=\mathbb P\cap(n^{b_0},n^{b_1}]$. Para una clase completa por primo escribo $D_L$ para el grado de las clases de $L$ y $Z=D_{\mathcal B}(D_{\mathcal B}-1)$. En cualquier intervalo $I'\subset I$ el teorema chino de los restos para las parejas ordenadas distintas da
$$
 E1_{I'}Z=\frac{|I'|}{n}\left(s_{\mathcal B}^2-\sum_{p\in\mathcal B}p^{-2}\right)+O(n^{2b_1-1}).
$$
El límite de $EZ$ es positivo. Las ondas agrupadas en $Z$ tienen coeficientes de módulo $\le2s_{\mathcal B}/p$ en denominador $p$ y $\le2/(pq)$ en $pq$. La cuenta por escalas del §4.3 de esta lectura y el cambio del término constante a $EZ$ dan
$$
 \Delta(G_*)\ll n^{-b_0}+n^{2b_1-1}\log n,\qquad
 G_*=\sqrt{Z/EZ}.
$$
Así $\mathcal D_N(G_*)\ll n^{2b_1-\alpha}\log^2(2n)=o(1)$ por $b_0>1-2b_1$. La pérdida de masa de cuadrados al recortar a $J$ es $O(N/n+n^{2b_1-1})$, por lo que la discrepancia local sigue tendiendo a cero por (39). Esto separa en norma dos a $S$ y $g$ de cualquier señal así obtenida por al menos $1/2-o(1)$ y $(1-s_0)/2-o(1)$, respectivamente, aun tras ese recorte.

En (42) Cauchy sobre el soporte de densidad $\le h$ da $h E G^2|P|^2$ como cota para el cuadrado de la pareja. En cada intervalo se desarrolla $|P|^2$ y se escoge la diferencia de frecuencias de mayor discrepancia. Al sumar se paga una sola $\mathcal D_N(G)$ multiplicada por el máximo de los cuadrados de sumas de módulos. Para $G_*$ en $I$ y soporte $o(n)$ se anula la pareja si $\|P\|_2=O(1)$ y por tramo la suma de módulos es $\le n^{(\alpha-2b_1)/2-\epsilon}$, $\epsilon>0$. Si se usa la señal recortada basta comparar las parejas con la señal sin recortar por Cauchy. La mera proximidad tras el recorte no acredita la tasa original de discrepancia.

### 6.2. Una misma señal para todas las mitades

Solo aquí supongo $w=E(D_{\mathcal R}-1)_+\to0$, $\mathcal R=\mathcal B\cup\mathcal P$. En $H=\{D_{\mathcal R}\ge2\}$ hay densidad $\le w$ y masa de incidencias $\le2w$. La señal $G_*$ vive en $H$. Para coeficientes reales uniformemente acotados, $D_\lambda=\sum\lambda_p X_p$ y $s_\lambda=\sum\lambda_p/p$, la diagonal sobre $H$ cuesta $O(w)$. Los términos cruzados se cuentan en todo $I$ y redondean a coste $O(n^{2v-1})$. Reponer la diagonal de $s_\lambda^2$ cuesta $O(n^{-b_0})$. Queda (43). Aplicarla a $D_L-s_LD_{\mathcal B}/s_{\mathcal B}$, de masa cero, y usar $|D_{\mathcal B}-\sqrt Z|\le1$ en $H$ da (44) incluso para $s_L$ pequeño.

Como $EG_*\le\sqrt w$, se deduce $EG_*(D_L-s_L)=s_L+o(1)$ uniformemente. Las ondas para $L\subseteq\mathcal P$ tienen coeficientes de módulo $1/p$, de suma de cuadrados $\le s_L$. Si $E_L^*$ es la energía de las muestras exactas, Cauchy da $2s_L\le s_L+E_L^*+o(1)$. Tomar $L$ igual a los primos deficitarios da déficit $o(1)$ en (35). Las colas del §4.3 para tramos completos permiten repetirlo con la energía en ventanas de $L$, que da B-273 (27). Con esta prueba la cuota de las clases se obtiene por primo. El estimador por numerador en (5) se prueba para la construcción de §6 del autor.

Para cada mitad se permite adaptar la entrada $f_A$ de §8.2 del autor. Sus dos coeficientes, $a=\min(1,s_C/s_A)$ y $-a s_A/s_C$ con $C=\mathcal P\setminus A$, tienen módulo $\le1$, masa firmada cero y $a=1+o(1)$ uniformemente. Fuera de $H$ a lo sumo una clase incide. Reponer la parte de $H$ cuesta $o(1)$ en norma dos por (43). En $J$ se calculan las ondas completas. Por (6) y (29) el coste en norma dos de las colas del símbolo en los centros es $O(\gamma\sqrt s)$. La pareja con $G_*$ da $a s_A+o(1)$ por (44) y por la masa despreciable de los bordes. Se obtiene (45) con la misma $G_*$ para todas las mitades.

Una cota superior uniforme estrictamente menor que $s_0/2$ para el mínimo en (45), con margen fijo en el régimen indicado, excluiría toda sucesión $w\to0$. Por contradicción secuencial habría $w\ge\epsilon>0$ eventualmente para toda asignación de esas dos franjas. Para un corte $t\in(\exp(-1-\epsilon),1/e)$, completar las clases en $n^t<p\le n$ solo aumenta el exceso. La unión tendría proporción $\le-\log t-\epsilon+o(1)<1$, incluido el redondeo $O(\pi(n)/n)$. Por monotonía $\limsup\varepsilon_n\le t$. La cota superior sigue pendiente. Los ejemplos no representan una clase completa por primo y carecen tanto de la cuota exacta como del control local de las clases. Para $(b_0,b_1,u,v,\alpha,\delta')=(0{,}36790,0{,}36795,0{,}368,0{,}498,0{,}999,0{,}264)$ en B-273 (4) se tiene $\delta'<1-2b_1=0{,}2641$, $2v<\alpha$ y $s_0/2\ge130/866>0{,}148$. La cota superior $0{,}148$ para el supremo del mínimo sobre todas las mitades con esa precisión en $I$ y algún $h$ fijo sigue sin decidir.

## 7. Controles de falsación y reproducción

**Autor.** Reproduje el programa e inspeccioné las cuentas. En el plano, la prueba con raíces de la unidad es válida al comparar los coeficientes salvo una constante común. La fórmula inversa sustrae el modo cero. La comprobación de (8) distingue los soportes y los tres índices del factor local permiten dependencia. En las tres bases y los ocho numeradores, la distancia al centro virtual y la cota $8(D')^4/N^2$ cubren la cola del símbolo para los centros del ensayo. La lista de 924 subconjuntos consta de las elecciones de seis entre doce. El programa comprueba que son mitades con la tolerancia indicada. No demuestra que sean todas las mitades admitidas por esa tolerancia. Tampoco sustituye los pesos de (14) por una identidad asintótica. El cómputo de los 3 534 triángulos verifica los soportes y las sumas. La convergencia de la medida de (37) se usa en la prueba escrita.

**Lector.** El [control independiente](control.py), SHA-256 `fa3fcb40f50a7a000a66e97d3914ab59db90584f2b18b00577d7e18a1ff3f4f2`, usa enteros y fracciones de la biblioteca estándar.

* Para $\mathcal D=\{-3,-2,2\}$ verifica la proyección a $(z,t)$ y las fibras en 7 749 tuplas, en ocho módulos. En otros cuatro módulos comprueba los 24 pares no triviales que cumplen el anclaje en el tramo corto. Si se quita el anclaje consecutivo, $M=144$, $m=6$, $z=30$, $t=57$ dan representantes $(3,60,117,30,87,0)$ desde $-3$ hasta $2$. Ambos extremos están en el tramo y el índice cero queda fuera.
* En las doce formas duplicadas para esos tres índices cuento conjuntos de ceros de $31+6\psi_i$ módulo 5 y 7. Contrasto las 8 192 subfamilias mediante suma sobre superconjuntos y la cuenta directa del producto de $(1-\tfrac12 1_{p\mid31+6\psi_i})^2$. Módulo 5 fallan doce igualdades de independencia por parejas. El primo divide la diferencia entre dos anclajes. Módulo 7 todas las parejas tienen la probabilidad $1/49$ y ocho ternas tienen probabilidad mayor que $1/343$. Esto explica la necesidad de retirar los primos pequeños y el uso de una cota para órdenes mayores.
* Para $q=3,5,7$ pruebo las 96 elecciones equilibradas de rectas, incluidas las que conservan la dirección vertical. La suma de $F$ en la fibra de producto escalar $c$ de una dirección $v$ da $\sigma(v)(q1_{c=0}-1)$. Esta cuenta usa las posiciones directamente. Verifica los 3 984 valores de la proyección y la constante retirada, también al calcular la pareja omitiendo una dirección.
* Tomo $n=2^{14}$, $u=27/70$, $v=29/70$, $\alpha=6/7$, $N=4096$. Los primos son $43,47,53$. Hay seis mitades, comprobadas elevando a la quinta potencia la prueba de tolerancia. Para la familia finita $\mathcal F$ de indicadoras normalizadas de los múltiplos de cada primo en $J$ los tamaños de soporte son $190,174,154$. Si el tamaño es $m$ y la suma de módulos sobre $I$ para la indicadora sin normalizar con núcleo $N^2 K_A$ es $t$, la media absoluta normalizada al cuadrado es $t^2/(nm N^4)$. Dos cuentas por residuos y por ventanas deslizantes comprueban además (36). Se obtiene
$$
 \min_A\max_{G\in\mathcal F}L_A(G)^2
 =\frac{20864113482652517}{576460752303423488}>(0{,}19)^2,\qquad
 \max_{G\in\mathcal F}\min_A L_A(G)^2
 =\frac{9007432986805009}{44387477927363608576}<(0{,}015)^2 .
$$
La separación se refiere a $\mathcal F$ sin imponer $\Delta$. No permite intercambiar esos dos extremos en el problema límite.
* Para precisar el alcance de las 924 mitades del autor, recorro los $2^{12}$ subconjuntos de sus doce primos. Reconstruyo la multiplicidad resolviendo $r(p-P)+12l=0$ con $1\le |r|\le2$, $|l|\le2$. Comparo la diferencia de masa con el mayor peso tras multiplicar por el doble del producto de todos los primos. Hay **628, 924 y 628** mitades de tamaños cinco, seis y siete, sin otras cardinalidades. Los mínimos de modos retenidos son, respectivamente, **10, 12 y 16** sobre 36. La cota 12 se refiere a las elecciones de seis. Extenderla a todas las mitades de la colección sería falso. El teorema 2 no usa esos pesos unitarios.
* Para la mezcla compruebo quince combinaciones de soportes y pesos. En cada soporte hay $2k$ sitios, la mitad de cada paridad. Su intersección es un sitio par. En la frecuencia $1/2$ el cuadrado de cada señal normalizada y la mezcla de los cuadrados tienen coeficiente cero. La suma lineal con pesos $a,b$ normalizada antes de elevar al cuadrado tiene coeficiente $2ab/(2k(a^2+b^2)+2ab)$. El mutante de `--self-test` hace precisamente esa sustitución en el cálculo de la masa y falla en $k=4$, $a=12$, $b=5$. El anexo B trata la diferencia de escala.

**Ejecución.** Python 3.12.14. Reproducción desde la raíz de la copia, con los códigos 10 deliberados en la falsación.

~~~sh
for f in research/packets/{maximo_primos,energia_breve,ventanas_farey,multiplicador_primos,todos_denominadores,cuadrado_uniforme}/verificar.py research/reviews/{lectura_energia_breve,lectura_maximo}/control.py
do
    python3 -B "$f"
    python3 -B "$f" --self-test
    python3 -B -O "$f"
    python3 -B -O "$f" --self-test
done
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/maximo_primos --strict-warnings
python3 -B tools/verification/packet_gate.py lint-verifier research/reviews/lectura_maximo/control.py --strict-warnings
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
git diff --check
sha256sum research/reviews/lectura_maximo/{control.py,informe.md}
~~~

En la serie de 32 ejecuciones desde los directorios de los programas con rutas absolutas y topes por proceso de 8 segundos de CPU, 8 segundos de reloj y 2 000 000 000 bytes de direcciones, cada programa dio 0, 10, 0, 10. Las salidas coincidieron byte por byte con y sin optimización, sin mensajes en la salida de error. Medí menos de 1,66 segundos por proceso y hasta 19 680 KiB residentes. El recibo del autor coincide con la nueva salida positiva de 84 bytes, SHA-256 `66ddc2a214f2944efc84d4029a90ba5ab69c557da259532b274127a75b4d1b0c`. Ambas comprobaciones con `packet_gate.py` pasaron sin advertencias. Las salidas de autor y lector, en ese orden, fueron

~~~text
CONTROL_OK plano 1023 formas 6156 1024 84 progresiones 21 1344 924 12 36 borde 3534
VIOLATION: dirección de Fourier 3 (2, 1) -3 3
CONTROL_OK mezcla 15 cíclico 7749 24 (144, 30, 57, (3, 60, 117, 30, 87, 0)) factores 8192 12 8 rectas 96 3984 orden (190, 174, 154) 20864113482652517/576460752303423488 9007432986805009/44387477927363608576 donantes (628, 924, 628) (10, 12, 16)
VIOLATION: mezcla en frecuencia 1/2 4 (12, 5) 15/184
~~~

## Anexo A. Contraste de lectura para toda la banda

Aquí refuerzo la comparación del §5 para las señales del autor en el intervalo global. Este resultado adicional queda fuera del dictamen de (1)–(45). Con el mismo orden por etapas se pueden lograr
$$
 \sum_{p,a}e_{p,a}(S)=o(1),\qquad
 \sum_{p,a}|\widehat S(a/p)|^2+\sum_{p,a}|\widehat g(a/p)|^2=o(1),\qquad
 \sum_{p,a}\left|e_{p,a}(g)-\frac1{p^2}\right|=o(1).
 \tag{A}
$$
La suma incluye $U$. Esto se refiere a muestras exactas y ventanas de radio $(\log n)^3/n$. Los picos del símbolo son mucho más anchos, de escala $1/N$.

En efecto, sea $\rho=n^{-2v}$. Trunco la serie de $W_*$ como en (24a), quitando la constante y pagando $O(\eta)+o(1)$ en norma dos al aproximar $S$. Los coeficientes tienen norma de conteo $\le\sqrt B$ y las frecuencias $\theta$ están separadas por $\rho/8$ en todos los bloques. Los centros $a/p$ están separados por $\rho$. Considero simultáneamente los puntos de las ventanas y, como filas adicionales, los propios centros. La entrada de matriz de la columna $(b,\theta)$ y fila $t$ es $E1_{I_b}e((\theta-t)x)$.

Relaciono una columna con un centro si distan menos de $\rho/32$. Cada centro está relacionado con a lo sumo una columna y recíprocamente. Para la parte de la matriz que conserva en cada columna solo las filas del centro relacionado y de su ventana, las columnas tienen soportes disjuntos, con $O(1+R)$ filas y cada entrada $O(1/B)$. Su norma es $O(\sqrt{1+R}/B)$. En la parte restante toda distancia es $\gg\rho$ pues $R/n=o(\rho)$. Las sumas de módulos por fila son $O(n^{2v-1}\log n)$ por la separación de las columnas. Por columna son $O(\log n)$ por la malla y por la separación de los centros adicionales. Por tanto la norma de las muestras del aproximante en todas las filas es
$$
 \ll \sqrt{(1+R)/B}+\sqrt{Bn^{2v-1}}\log n=o(1)
$$
a etapa fija, pues $B\sim n^{1-\alpha}/C_*$ y $2v<\alpha<1$. Reponer $S$ cuesta $O(\eta)+o(1)$ por Parseval en la malla y por la dual de (29) para las filas exactas. Se incluye este error en los umbrales de etapa. Las dos afirmaciones sobre $g$ siguen de (31)–(34), del recorte de $H_0$ y de $s\to s_0$. Se obtiene (A) sin deducirlo de la mera falta de cuota de (35).

## Anexo B. Por qué la proximidad de (34) no basta para una potencia

Esta falsación general trata solo el paso de mezclar y queda fuera del dictamen. Para $k=\lfloor\log n\rfloor$, tomo etiquetas independientes $u_x$ uniformes en $\{0,\ldots,k-1\}$ para $x\in J$. Pongo $Y(x)=\sqrt k\,1_{u_x=0}$ y $Z(x)=\sqrt k\,1_{u_x=b(x)}$ con $b(x)=0$ en múltiplos de $2k$ y $b(x)=1$ fuera. En $I\setminus J$ ambas son cero. Los cuadrados tienen esperanza $1_J$ y el producto $YZ$ tiene esperanza $1_{J\cap 2k\mathbb Z}$.

Existe una realización en que todas las medias de Fourier centradas de esos tres campos son $O(k\sqrt{\log n/n})$. Para cada frecuencia y parte real o imaginaria los sumandos independientes antes de dividir por $n$ tienen recorrido $\le k$. La cota exponencial del §4.1, por reescalado, da probabilidad $\le 2\exp(-2nt^2/k^2)$ para desviación $>t$. Basta tomar $t=3k\sqrt{\log n/n}$ en una malla de $n^3$ puntos y usar la cota $O(nk)$ de la derivada para interpolar. Este error es $o(N/n)$ por $\alpha>2/3$.

Sean $Y_1,Z_1$ las señales normalizadas. Tienen densidad de soporte $O(1/k)$, sus discrepancias son $O(N/n)$ por el recorte, y $E Y_1Z_1=(1+o(1))/(2k)$, con todo el producto en sitios pares. Para $a,b>0$ fijos de $a^2+b^2=1$, la raíz de $a^2Y_1^2+b^2Z_1^2$ conserva esa discrepancia. En cambio la normalización de $aY_1+bZ_1$ tiene discrepancia $\ge(ab+o(1))/k$ en frecuencia $1/2$. Basta expandir el cuadrado y dividir por $1+2abE Y_1Z_1$, ya que los términos individuales centrados cuestan $O(N/n)=o(1/k)$. Las dos señales finales distan $O(k^{-1/2})$ en norma dos por $(aY_1+bZ_1-\sqrt{a^2Y_1^2+b^2Z_1^2})^2\le2abY_1Z_1$. Se pierde toda potencia fija pese a esa proximidad. La construcción no atribuye este fallo concreto a las señales particulares de (33).

## 8. Fuentes, comprobación final y relevo

No había remoto configurado. La única diferencia de la reserva a la copia era el registro del encargo. En el cotejo con `main` en `4a21f4514d2209288a086a8b9296609b5f960b6a`, versiones 108/13/221, habían avanzado otros paquetes y la coordinación. Contrasté con `git show` la ficha B-289, el relevo de autor y los 18 archivos de esta revisión en base, copia, árbol y esa cabeza. Coinciden. A las dos huellas de autor del encabezado se añaden los siguientes SHA-256.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194 docs/research/bottleneck-brief.md
5c9108a1a6b0245bd0b8b47778ab1518462b06ba17d8d4083a11ed727b0984a4 research/packets/energia_breve/alcance.md
75d114106043c1d71acabbdbf0a05fabc5760d8e31f7e3ba58d8568e16ce9219 research/packets/ventanas_farey/alcance.md
504c43a8669967f1409c0042c0e5d58396e09545e227875e6046648623c836a6 research/packets/multiplicador_primos/alcance.md
2fc746060b0c5c1305f06a7a26f28ab3efb479526446046e7b94117a450273dc research/packets/todos_denominadores/alcance.md
9233ee33e5a86c7e9ec285f13f38442cc5487428afb3c1914266641936985fb1 research/packets/cuadrado_uniforme/alcance.md
ef80960b4e33fc2145db74419e3caf2f64b6187d0380ab49c85000a0938d8ddb research/packets/energia_breve/informe.md
b31285cd43abd35e9713bb1e3027ddf372155a529c8c6c0d083684b48c2afbd2 research/packets/energia_breve/verificar.py
50e40dfc0bbec03c3ec3a622215d940d9666e0f7c81215ea718becf15811501b research/packets/ventanas_farey/verificar.py
7e597760faa3edd82ec20c4a232242933ea91050c99dc1c8cc68d8a6f4365ff1 research/packets/multiplicador_primos/verificar.py
8036632c00a5beb36560d046b8242171ed4df13dabf4109654c8c10f7ce87dc9 research/packets/todos_denominadores/verificar.py
0f2d5a925d3583732d7738c21ce2bc7794858307307657fa8ed1d2c377193e16 research/packets/cuadrado_uniforme/verificar.py
74aaffe58ff2b93751488a6196bfe471dc80ca28bf63e40f2f59b8b741b9477c research/reviews/lectura_energia_breve/informe.md
d24a481a3b0b12339ebda32558a65b017213987412104112e8d106bf14727a93 research/reviews/lectura_energia_breve/control.py
ad215fc288f837c48631e63f23d20718a6be0bee9d68bbcad8be0358abd07ed9 research/packets/multiplicador_primos/informe.md
ef4548035075af7a292efbf912e90a3ed154fb3211f56846d16790577a97c18b research/packets/maximo_primos/gate0_receipt.json
~~~

Leí íntegros los dos ficheros de autor revisados, el informe de B-273, la [lectura anterior](../lectura_energia_breve/informe.md) con los anexos A y B y el informe de B-270. La construcción por grupos de B-289 adapta el anexo A de esa lectura y (36) su anexo B. El reparto de crédito por progresiones, signos y uso de bloques consta en el encabezado del autor. Los alcances de B-274, B-277 y B-278 se usaron como contexto. No dictamino sus demostraciones ni las demás aportaciones de la revisión de B-273. Las búsquedas en diario e intentos fueron selectivas. El control de B-273 utilizado fue el corregido, identificado arriba. La revisión de Conlon, Fox y Zhao usó la versión exacta enlazada en §2, sin incorporar su PDF al repositorio.

Pasaron el control público y `git diff --check`, incluida la comprobación por separado de espacios y finales de los dos ficheros nuevos. Sin ejecución de Lean. Los ensayos finitos comprueban identidades y falsaciones concretas. El dictamen matemático se apoya en la prueba escrita. La decisión de integración y el estado corresponden al orquestador.

**Primer paso siguiente.** En el régimen hipotético $w\to0$, ensayar (42) con la señal auténtica y una mitad elegida tras ver las clases. En a lo sumo $\lfloor n/N\rfloor$ tramos disjuntos, buscar una aproximación $P$ de $T_Af_A$ con norma dos acotada y suma de módulos de coeficientes por tramo $\le n^{(\alpha-2b_1)/2-\epsilon}$. El punto decisivo es conseguir $|EG_*(T_A f_A-P)|\le s_0/2-\epsilon$ con $\epsilon>0$ fijo. La combinación con (42) y (45) sería contradictoria. Antes de aproximar conviene conservar las fases de las clases en los centros exactos. El desarrollo completo de $D_A-s_A$ gasta $\sum_{p\in A}(p-1)/p\gg n^u$ por tramo y excede ese presupuesto. Ni el control por ventanas anchas ni las listas previas han proporcionado el ahorro pendiente.
