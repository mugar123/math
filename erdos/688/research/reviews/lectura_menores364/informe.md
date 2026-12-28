# B-364 · Dictamen sobre los menores centrales y el prefijo común

**Dictamen favorable como prueba escrita a los §§1–8 del [informe de B-364](../../packets/menores_centrales/informe.md), (1)–(29) incluidas las fórmulas intercaladas, con las precisiones de dominio de esta lectura.** También he reconstruido (R1)–(R3) del anexo A del [dictamen de B-360](../lectura_paridad360/informe.md). Revisé el §9 como registro de cálculos y propuesta. La pregunta final sobre órdenes a distancia dos sigue abierta.

El resultado principal distingue dos operaciones. En el conjunto dado, la envolvente de las valuaciones de los menores principales recupera todos los divisores de la matriz. Para usar directamente el máximo común divisor de los numeradores del prefijo en (2) se amplía el conjunto **una sola vez para todos los primos e índices** y se admite la excepción de (15). Incluso el primer cociente puede tener valuación negativa en una clase completa empatada antes de ampliar.

**Alcance para Erdős 688.** (23) es una equivalencia. La desigualdad superior uniforme que figura en ella sigue pendiente. (2) es una cota local en presencia de clases completas y permite probar el sentido difícil de esa equivalencia. La deducción de (24) sigue condicionada a la densidad local positiva. Se mantiene la cota general $\limsup\varepsilon_n\le 1/e$.

## 1. Fuentes y método

Codex, revisión independiente `lectura_menores364`, lote 285 del 28 de diciembre de 2026 UTC. Base de reserva `5cdbe6a310157ce1daf942f438b3229a31d7786f`, cabeza `094dec3fcd2c196a503b213b0df7c0a1d7aafe36`, rama `r20/lectura_menores364`, estado, prioridad y catálogo **165/15/350**. Solo cambia la reserva entre ambas referencias. Sin remoto. Clave de la [ficha y el relevo](../../../docs/research/priority-state.json) `b30f1413f7b5f7dcb52f8d758bdec84df673fcec55f771180e3ac6068ab955c0`.

La producción de Codex `menores_centrales`, lote 275, declara base `bac8440a9a049df43f97f18f3af19cbf43539f4c`, cabeza `8e86976025e5bccb32e4ae88d04079a79448e179` y versiones **162/15/337**. Los dos ficheros revisados se integraron en `f297ee29fc529b40c0b5823c3eb2fa1979b432ca`. Las nueve huellas coinciden con la reserva y el relevo.

| Fuente cotejada | SHA-256 |
|---|---|
| [B-364, informe](../../packets/menores_centrales/informe.md) | `d793c8cc9f86ded614a244ae19262b0110ed8ad5e2ac6748b7304198c5a3c96c` |
| [B-364, programa](../../packets/menores_centrales/verificar.py) | `f7acf7563677858670d154b8ccd220b91a99e2c9d075bf9fb8504dc009e17b07` |
| [Obstáculo](../../../docs/research/bottleneck-brief.md) | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| [B-360, alcance](../../packets/paridad_simultanea/alcance.md) | `68631e3ab6f5757aefd9a2dc01d3f57e9643560df117b00a976e1005e234544e` |
| [B-360, informe](../../packets/paridad_simultanea/informe.md) | `06af799b0aabce68fc5f9f3e9f3fae0247fc5162441263e4bd74b07f3aeafa77` |
| [B-360, dictamen y anexo](../lectura_paridad360/informe.md) | `bdbd82ef55be509b7d8498311e2f1c64224d2e7599ea2cfc09c50f90a247ddc4` |
| [B-357, alcance](../../packets/denominadores_intervalos/alcance.md) | `e3fa75d267b3f9a342da2abfdfc9e673795562f1f22e77e8bf60e30270d9e91d` |
| [B-357, informe](../../packets/denominadores_intervalos/informe.md) | `c83717b55378949d32e950fcdc3dd10bb53f79add72902515574e20a52208d3c` |
| [B-339, alcance](../../packets/union_escalas/alcance.md) | `e5b2446dd6d41dbff2722825c63565f435c0a1570c078221c6379202fd5287c5` |

Leí las instrucciones de entrada, el procedimiento, el [estado](../../../docs/STATE.md), las siete fuentes fijadas y ambos ficheros del autor. Inspeccioné los relevos, la evidencia y las discusiones pertinentes del [diario](../../journal.md). La lectura del archivo de intentos, de los demás controles y de los tres antecedentes siguientes fue selectiva.

* [B-336 §1](../../packets/umbral_filas/informe.md), `acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756`.
* [B-339 §§6.1–6.2](../../packets/union_escalas/informe.md), `6c00c92c8e8e6194e138cc21bebaad9b42820737284b073b987e51e3225f31f7`.
* [Dictamen de B-357 §§5–6](../lectura_divisor357/informe.md), `dc7763317ac2315d9b2dc0229a5017baf77cca747afdedff7439783e5f1924d4`.

Los informes de B-336, B-339 y B-357 son del orquestador de Codex, lotes 227, 230 y 260. Los dos dictámenes anteriores sobre la interpolación son de Codex, lotes 264 y 271. La producción de B-360 corresponde a Codex, lote 266. El estado v162 había dejado aparte el anexo A del lote 271. En esta revisión lo demuestro desde las definiciones. Ninguna extensión pendiente se usa como premisa aceptada.

Al cotejar `main` local en `402e42fd54ac4e775c3b6b0b2dc4a611f112ca55`, versiones **168/15/351**, la ficha, los textos de la tabla y los programas reproducidos seguían idénticos. Las decisiones de B-363, B-366 y B-368 no alteran las hipótesis de B-364. La revisión conserva la cabeza y las versiones de la reserva.

**Ensayo y criterio de cierre.** Busqué primero un fallo de la lectura de Smith en un empate y del contenido exacto en característica pequeña. Luego comprobé si las variables apartadas, los extremos de los productos y las cotas de los resultantes admitían las cuantificaciones anunciadas. La revisión exigía reconstruir cada implicación hasta (24) y la obstrucción de (25), o aislar el primer paso inválido con un caso que distinguiera las afirmaciones.

## 2. Interpolación y anexo A de B-360

En $I=\{1,\ldots,M\}$ tomo $a=7/12$, $b=59/100$, $\mathcal P=(M^a,M^b]\cap\mathbb P$, $T=\lceil M^{9/50}\rceil$. Sea $A=\{x_1<\cdots<x_n\}\subseteq I$ con saltos impares. Para el dato $h(x)=(-1)^x$, $D$ despeja los coeficientes del interpolante $P$ de grado $<n$, pues cualquier otro se reduce por el mónico $F=\prod_{x\in A}(X-x)$. Tomo $D=1$ para el vacío. Los determinantes de momentos se consideran con $n\ge1$ y $G_T$ con $n\ge T$.

Con $w_x=1/|F'(x)|$, $L(g)=\sum w_x g(x)$ y $\mu_i=L(X^i)$ hay un signo común $\epsilon$ tal que $w_x=\epsilon h(x)/F'(x)$. En efecto, $(-1)^{x_i+n-i}$ es constante. Lagrange expresa $L(g)$ como $\epsilon$ por el coeficiente de grado $n-1$ de $Pg\bmod F$. Por Cauchy–Binet,
$$
 H_j=\det(\mu_{r+s})_{0\le r,s<j}
    =\sum_{|Z|=j,\ Z\subseteq A}\prod_{x\in Z,\ y\in A\setminus Z}|x-y|^{-1}
    =H_{n-j}>0 .
$$
El cuadrado del Vandermonde cancela las distancias internas de las masas. Así $H_0=H_n=1$, $Q_j=H_{j-1}/H_j=1/Q_{n+1-j}$ y $\beta_j=Q_j/Q_{j+1}$ para $j<n$. Es exactamente B-360 (47)–(48).

En los restos módulo $p$, sean $L_r,k_r$ las poblaciones de $I,A$ y $K_p=\lfloor M/p\rfloor$, $g_p=\min_r(L_r-k_r)$. Con $p^2>M$ las distancias internas de un resto tienen valuación uno. Cada denominador de Lagrange da la cota (4), $e_p=v_pD\le\max_r(k_r-1)_+\le K_p-g_p$. Si $p$ es impar y hay una clase completa no vacía, alguna de tamaño máximo $k$ está completa, pues $L_r$ solo puede ser $K_p$ o $K_p+1$. En sus $k$ índices consecutivos la diferencia de orden $k-1$ con paso $p$ de un polinomio entero es múltiplo de $p^{k-1}$. Para $Dh$ da $D(-1)^c(-2)^{k-1}$, luego $e_p=k-1$. En la franja todas las clases de $I$ son no vacías. La convención $D=1$ del conjunto vacío no autoriza a aplicar $e_p=k-1$ con $k=0$ a una clase vacía de $p>M$.

Para (5), los primos entre $l$ y $2l$ con extremo inferior abierto dividen el binomial central. Sumando por potencias de dos da $\vartheta(x)\ll x$ y separando en $\sqrt x$, $\pi(x)\ll x/\log x$. En $\log(\lfloor x\rfloor!)$ eliminar los pisos de primer nivel y los niveles superiores cuesta $O(x)$ por esa cota y $\sum_{d\ge2}\log d/(d(d-1))<\infty$. La comparación integral da $\sum_{p\le x}\log p/p=\log x+O(1)$. La suma parcial contra $1/\log x$ recupera la masa $\log(v/u)+O_u(1/\log x)$ en $(x^u,x^v]$ para $0<u<v\le1$ fijos.

**(R1)–(R3), equivalentes a (6)–(7) en su uso aquí.** Para cualquier primo, sobre $R=\mathbb Z_{(p)}$, $p^{e_p}P$ es entero local. La extracción del coeficiente anterior da $v_pH_i\ge-i e_p$ para todo $i$. Si $e_p>0$, la reducción de $p^{e_p}P$ tiene grado $n-j$ para algún $j$. Por debajo de $j-1$ se anulan los momentos escalados y en $j-1$ hay una unidad. Invertir el orden de las columnas del menor de orden $j$ deja una triangular invertible módulo $p$. Así $v_pH_j=-j e_p$ y la cota para $H_{n-j}$ obliga a $j\le n/2$. El máximo de (R1), incluido cero, da entonces $e_p$ también cuando $e_p=0$.

Para ese índice si $e_p>0$, $v_pQ_j\ge e_p$ y $\prod_{i=j}^{n-j}\beta_i=Q_j^2$. Basta el numerador reducido de este intervalo por primo para obtener $D^2\mid\prod_{i<n}\operatorname{num}\beta_i$. **El índice puede depender del primo.** Con $e_p=0$ la divisibilidad es vacua. Por ejemplo $A=\{1,2\}$ da $v_2Q_1=-1$ y $D=1$. Si $n=1$, los productos vacíos valen uno. Por el telescopado completo, para cualquier subconjunto $\mathcal Q$ de los primos impares de la franja con clase completa,
$$
 \sum_{i<n}\log\operatorname{den}\beta_i
 \ge 2\log D+2\log H_1
 \ge 2M\sum_{p\in\mathcal Q}\frac{\log p}{p}
       -4\vartheta(M^b)-2(n-1)\log M .
$$
Se usan $e_p\ge M/p-2$ y $H_1\ge M^{-(n-1)}$. Esto verifica el coeficiente dos sin separación. B-360 (50) sigue necesitando su separación para identificar los menores principales individuales.

## 3. Qué determinan los menores, (8)–(14b)

**Diagonal local y envolvente.** En $E=R[X]/(F)$, la matriz $J$ que extrae el coeficiente de grado $n-1$ de un producto es unimodular por su antidiagonal de unos. Denoto por $U$ la multiplicación por $P$ tras extender a $\mathbb Q$. En los nodos $P^2=1$, luego $U^2=1$ y la matriz completa de momentos satisface
$$
 \mathcal H=\epsilon JU,\qquad
 \mathcal H^{-1}=J^{-1}\mathcal H J^{-1}.
$$
Para diagonalizar basta separar un pivote de valuación mínima en cada paso por operaciones invertibles sobre $R$. Un denominador común permite empezar con entradas enteras locales. El mínimo de las valuaciones de los menores de cada orden se conserva en ambos sentidos por Cauchy–Binet. En la diagonal $p^{-s_i}$, ordenada con $s_i$ decrecientes en sentido amplio, la suma total es cero por $H_n=1$. Por tanto $h_j=\sum_{i\le j}s_i\ge0$ es la valuación del mínimo común múltiplo $d_j$ de los denominadores de los menores de orden $j$.

Invertir la diagonal da $s_i=-s_{n+1-i}$. Limpiar $U$ equivale a limpiar $P$, por su primera columna y la reducción mónica. Luego $s_1=e_p$, $d_1=D$ y $d_j=d_{n-j}$. En particular $C_j=d_jH_j$ es entero positivo y $c_j=v_pC_j$ mide la diferencia entre el punto principal y el mínimo.

Para verificar la igualdad en un vértice, uso $B(f,g)=L(fg)$, $s=s_j$, $U_s=\{f:B(f,E)\subseteq p^{1-s}R\}$. Es ideal porque la multiplicación se traslada al otro argumento. La reducción $V_s=E/(U_s+pE)$ es un cociente de $\mathbb F_p[X]$ de dimensión $r=\#\{i:s_i\ge s\}$. En las bases izquierda y derecha de la diagonalización solo esas coordenadas sobreviven, pues pertenecer a $U_s$ exige en la coordenada $i$ el exponente $(1-s+s_i)_+$. Por simetría el cociente es el mismo en ambos lados.

La reducción de $p^{h_j}\det(B(f_i,g_l))$ es una forma alternada en cada lista sobre $V_s$. Un argumento en $pE$ da cero por la cota de los menores. Con uno en $U_s$, desarrollar por él da valuación al menos $h_j+1-s-h_{j-1}=1$. Alguna evaluación sobre las dos listas es no nula por la diagonal. Si $s_j>s_{j+1}$, entonces $r=j$ y las potencias de cero a $j-1$ son una base de ese cociente polinómico. Evaluar en esa base dos veces da $c_j=0$. Así el polígono convexo inferior es la línea de alturas $-h_i$, con contacto en los dos extremos y en cada cambio de pendiente.

Ahora $v_pQ_j=s_j+c_{j-1}-c_j$. El entero $\Delta_j=d_j^2/(d_{j-1}d_{j+1})$ tiene exponente $s_j-s_{j+1}$. El contacto en los saltos da $\gcd(\Delta_j,C_j)=1$. En $\beta_j=\Delta_j C_{j-1}C_{j+1}/C_j^2$, todo primo de $\Delta_j$ conserva además los factores de $C_{j-1}C_{j+1}$ en el numerador. Los demás primos del numerador se eliminan por completo al dividir por el máximo común divisor de (12). El producto de los $\Delta_j$ es $d_1d_{n-1}=D^2$.

**Bloques de clases completas.** Para $p$ impar y $p^2>M$, las diferencias entre clases son unidades. La descomposición por restos de $E$ es ortogonal porque productos de bloques distintos son cero. En el bloque completo $c+pt$, $0\le t<k\le p$, la parte interna de $F'(c+pt)$ es $p^{k-1}(-1)^{k-1-t}t!(k-1-t)!$. La parte externa varía por una unidad constante módulo $p$. El factor $h(c+pt)=(-1)^{c+t}$ cancela el signo variable. Por eso las masas multiplicadas por $p^{k-1}$ reducen a un mismo múltiplo no nulo de $\binom{k-1}t$.

En las potencias de $X-c$, cada menor de orden $j$ paga la suma de los índices de filas y columnas menos $j(k-1)$, como mínimo $-j(k-j)$. El primero alcanza ese mínimo. En efecto, para $l=k-1$ los coeficientes del generador $(1+Z)^t(1-Z)^{l-t}$ tienen términos principales $2^it^i/i!$. La suma ponderada del producto de dos generadores vale $2^l(1+ZW)^l$. El determinante de los momentos en monomios es por ello $\prod_{i<j}2^l\binom li(i!/2^i)^2$, unidad incluso si $k=p$. Por diferencias queda la sublista completa $k-1,k-3,\ldots,1-k$ de (13). Una clase completa máxima ya recorre ambos extremos de la lista global, por (4) y (9). Al intercalar las demás, cada salto es a lo sumo dos y hay al menos $k-1$ saltos estrictos. Para $1\le j\le k$ se obtiene $k+1-2j\le s_j\le k-1$.

En el empate de B-360 con $M=11,p=5$, $A=\{1,2,3,6,7,10\}$, salen $s=(1,1,0,0,-1,-1)$ y $v_5 Q_2=2$ por $c_1=1$. Encontré una pérdida mayor para $M=16,p=7$, $A=\{1,4,5,6,7,8,11,12,13,16\}$. Hay tres clases completas de dos sitios en los restos 4, 5 y 6. Se tiene $H_1=28/334125$ y $H_2=116/4862521125$, luego $(e_7,v_7 Q_1,v_7 Q_2)=(1,-1,3)$. El máximo común divisor de cualquier prefijo original pierde el factor 7.

**La lectura desde el centro.** Identifico el retículo $\mathcal L$ de evaluaciones enteras con la base de monomios bajo evaluación, y $\mathcal L_+\oplus\mathcal L_-$ con las evaluaciones separadas en pares e impares. El índice de $\mathcal L$ en el segundo retículo es el producto de las distancias entre las dos partes, por el cociente de Vandermondes. Es impar. Como $1\pm h$ permiten duplicar cada parte por separado, $\mathcal L+h\mathcal L$ coincide con el retículo separado. Localmente, sumar la imagen por $U$ y tomar el cociente por el retículo inicial deja los factores de exponentes $s_i>0$. Su orden da el citado producto como $d_m$ para $m=\lfloor n/2\rfloor$. En particular cada $d_i$ es impar.

Para $m\ge1$ sea $X_0$ la parte de tamaño $m$ y $Y_0$ la restante, con polinomios mónicos $F_X,F_Y$. Hasta grado $2m-2<n-1$ la suma de Lagrange sin paridad es cero. Restar el signo de $Y_0$ en el numerador retiene el doble de las masas de $X_0$. Así $H_m=2^m/d_m$. En el cociente $2^j H_{m-j}/H_m$, la contribución al omitir $Z\subset X_0$ de tamaño $j$ es el cuadrado de su Vandermonde por $\prod_{x\in Z}|F_Y(x)/F'_X(x)|$. Esto da $R_j^*$ de (14a). El cociente sin valor absoluto tiene signo fijo por intercalación. Cada momento dual es, salvo signo, el último coeficiente del resto de $X^uF_Y\bmod F_X$, entero. Se deduce $2^i\mid C_i$ para $i\le m$ por la imparidad de $d_m/d_i$.

La masa dual total es el módulo de la diferencia de sumas de nodos si $n=2m$, a lo sumo $M$ por intercalación. Si $n=2m+1$, $Y_0$ comienza y termina la lista. El coeficiente de $1/X$ en $F_Y/F_X$ es negativo, y su opuesto vale
$$
 \frac{\sum y_i^2-\sum x_i^2-(\sum y_i-\sum x_i)^2}{2}\le M^2 .
$$
Se acota la diferencia de cuadrados por intercalación. Cauchy–Binet da $R_j^*\le M^{j(j+n-2m)}$. Para $m=0$ solo se requiere $R_0^*=1$.

La matriz dual difiere de la multiplicación por $F_Y$ módulo $F_X$ por una extracción unimodular y un signo. Su conúcleo $\mathbb Z[X]/(F_X,F_Y)$ identifica el cociente de los retículos mediante la diferencia de representantes. Si la diferencia es $uF_X+vF_Y$, restar $uF_X$ al primero y sumar $vF_Y$ al segundo los iguala. Esto verifica el núcleo y la sobreyectividad es inmediata. Los exponentes locales en orden creciente, completados con ceros, son $s_m,\ldots,s_1$. Por tanto el máximo común divisor de los menores duales de orden $j$ es $d_m/d_{m-j}$, como en (14b). En particular $Q_{m-j+1}=R_j^*/(2R_{j-1}^*)$ para $1\le j\le m$. La lectura del centro usa índices diferentes del prefijo de (14).

## 4. Primos excepcionales y elección de una ampliación, (15)–(21)

Sea $n=o(M)$ sin tasa prescrita, $\mathcal Q\subseteq\mathcal P$ cualquier familia con una clase completa por primo en $A$. Si es no vacía, $n\ge M^{1-b}-1>2T$ eventualmente. Las conclusiones locales para $\mathcal Q=\varnothing$ son vacuas.

**Dos umbrales distintos en §5.** En un bloque $P_0<p\le2P_0$ con $P_0\ge M^a/2$ las frecuencias reducidas no nulas se separan por $1/(4P_0^2)$ en el círculo. Para la transformada de $1_A-n/M$ en $I$, el valor cuadrado en cada centro se acota por la media en el arco de esa longitud más la variación allí. Parseval da energía $\le n$ y norma de la derivada $\le2\pi M\sqrt n$. Como en cero la suma se anula, la ortogonalidad da
$$
 \sum_{p}p\sum_r(k_r-(n/M)L_r)^2\ll P_0^2 n .
$$
Cada resto contado en $l_p=\#\{r:k_r>M/(4p)\}$ aporta $\gg M^2/P_0$ eventualmente. De $\sum l_p\ll nP_0^3/M^2$ resulta en el bloque un coste $\ll nP_0^2 M^{-1-19/100}\log M$ para $l_p>M^{19/100}$ con peso $K_p\log p$. La suma geométrica da (15) porque $2b-1-19/100=-1/100$.

Para hallar **un** índice de (6) hasta $T$ sirve el recorte más fino de B-360 (22). En los bloques de población $k_r$, la potencia $(X-c)^i$ empareja con valuación al menos $i-k_r+1$. Con $s=e_p=k-1>0$, al cociente $V_s$ solo contribuye la constante de cada bloque máximo. Así la multiplicidad inicial es $\le l_p$ y su última posición es un vértice. B-360 §§6.1–6.3 se aplica con $\lambda=1/2$, $\rho=n/M\le1/16$, $D_0=P_0^2/M$ y $0<20\eta<\min(2a-1,1-b)$. Su primera cota es
$$
 \sum_p\min(l_p,D_0 M^\eta)\ll\rho P_0D_0/\log M .
$$
Comprobé que en esa prueba se seleccionan los restos en cada primo antes de aplicar la desigualdad dual. En los arcos regulares la criba en las rectas da $O(D_0/\log M)$ frecuencias por arco de longitud $1/M$. En los excepcionales de denominador corto $s\le Y=\lfloor(M/P_0)M^\eta\rfloor$ se usa el conteo de inversos de B-339 §6.2. Para una suma de dos inversos no nula $v$, aproximar $v^{-1}$ por $r/d$ módulo $p$ con $1\le d\le\lceil\sqrt{p/Y}\rceil$, $0<|r|\ll\sqrt{pY}$ reduce la cuenta a divisores de $r^2+kd p$, $|k|\ll Y^{3/2}/\sqrt p$. El entero es no nulo módulo $p$. La suma cero es imposible por $2Y<p$. El cuarto momento y Hölder con soporte $\le D_0M^\eta$ ahorran el factor
$$
 M^{3\eta/2+o(1)}
       (P_0/M+M^{3\eta/2}/\sqrt{D_0})^{1/2}\ll M^{-\eta}
$$
respecto de Parseval en esas frecuencias. Absorbe el $\log\log M$ del recuento general. Elegir como prueba $p(k_r-\rho L_r)$ en los restos seleccionados y cero fuera da el recorte anterior. Para $l_p>T$ dividir por $\min(T,D_0M^\eta)$ y multiplicar por $(M/P_0)\log M$ cuesta $\ll n((P_0/M^b)^2+M^{-\eta})$ por bloque, en total $O(n)$. Este es el último paso propuesto en el dictamen de B-360. Para el control de **todos** los índices en (2) basta la primera cuenta elemental con la excepción de (15).

**La elección compartida.** La partición en tramos de $N=\lceil M^{49/50}\rceil$ enteros da uno con $o(N)$ sitios de $A$. Rellenarlo y corregir a lo sumo dos saltos externos da $B_0$. Hay $N-o(N)$ comienzos de pares libres de $A$. Elijo $L_0=\lceil M^{3/8}\rceil$ comienzos independientes. El coste probabilístico de un solapamiento es $O(L_0^2/N)=o(1)$. Retirar pares consecutivos disjuntos conserva la alternancia al borrar un número par de nodos entre supervivientes.

Para analizar un primo favorable fijo, cada resto de $B_0$ ha ganado $\le N/p+3=o(M/p)$ sitios. Por tanto los elevados de población $>K_p-2T$ son a lo sumo $l_p\le M^{19/100}$. Una pareja toca alguno con probabilidad $O(l_p/p)$. La cota $2^{L_0}(CM^{19/100-a})^{L_0/4}$ para apartar más de $L_0/4$ de ellas admite la unión sobre todos los primos. Fijo índices y valores apartados con pares disjuntos y retiro solo esos pares para definir $B$. Las $m\ge3L_0/4$ variables restantes se estudian en $\Omega_p$ sin condicionar todavía por la disjunción final. Quedan $\gg N$ opciones y probabilidad $O(1/p)$ por resto. **$B$ puede depender de $p$, pero es el mismo para cada $j$ de ese primo.**

Para $s=s_j(B)\ge K_p+1-2j$, la cota de las potencias de $X-c$ en cada bloque implica que el polinomio de $V_s$ divide $\prod_v(X-v)^{(k_v(B)-s)_+}$ sobre $\mathbb F_p$. Sus raíces están en los restos elevados. De aquí
$$
 j\le r=\dim V_s\le2T l_p=O(M^{37/100})=o(L_0).
$$
Cada $P_y=(X-y)(X-y-1)$ restante actúa invertiblemente en $V_s$. Con $g=\prod_\nu P_{Y_\nu}$, la multilinealidad en las segundas columnas prueba que (17) es entero local coeficiente a coeficiente y de grado $\le2j$ por variable. Al quitar pares disjuntos, $P_y(x)$ es positivo en todo nodo superviviente, incluso si queda a la izquierda de la pareja. Cancela exactamente las distancias retiradas. Por eso (17) toma el valor $p^{h_j(B)}H_j(A')$.

**Contenido exacto de (18).** Tomo $1\le j\le |B|$, $m\ge0$, $j+2m\le p$. El bloque de $j$ columnas de valuación determinantal mínima $-u$ existe por $H_j>0$. Premultiplicar por su inversa cambia la valuación del determinante en $u$ y da una matriz rectangular entera local por Cramer, de rango $j$ módulo $p$.

En el núcleo reducido, de dimensión $2m$ en los polinomios de grado $<j+2m$, imponer ceros en $Y,Y+1$ baja la dimensión en dos mientras queden al menos dos dimensiones. Sobre el cuerpo de funciones de las variables precedentes se eligen dos elementos de grados $d<e<p$. El término de grado $d+e-1$ de $f(Y)g(Y+1)-f(Y+1)g(Y)$ tiene coeficiente $(e-d)$ por el producto de los coeficientes principales, distinto de cero. Tras las $m$ parejas no queda núcleo en los múltiplos de $g$ de grado $<j+2m$. Las $j$ columnas $X^l g$, $0\le l<j$, son una base de esos múltiplos. Esto prueba la no anulación formal tras el cambio de filas y el contenido $-u$, también con $m=0$.

Por reducción mónica $u\le h_j(B)$. Para la igualdad si $j+2m\ge r$, en las primeras $r$ coordenadas izquierdas sobreviven $j$ monomios independientes. Además las primeras $\ell=\#\{i:s_i>s_j\}$ columnas de esa matriz de coordenadas tienen rango $\ell$, usando $V_{s_j+1}$. Se prolongan a $j$ columnas independientes dentro de las $r$. Los vectores correspondientes de la base derecha dan una evaluación no nula de (11), pues los exponentes elegidos suman $h_j(B)$. Sus imágenes en $V_s$ se representan por polinomios de grado $<r$. Al desarrollar, algún menor de la rectangular alcanza el mínimo. En §6.1, $r=o(L_0)$ y $3/8<a$ garantizan ambos extremos requeridos.

En la variante $p$ impar, $j\le m_0=\lfloor|B|/2\rfloor\le j+2m$, si $s_j>0$ ya se tiene $r\le m_0$. Si $s_j=0$, $h_j=h_{m_0}$ y los $j$ monomios generan $E/U_1$ porque lo hacen módulo $p$ y $p^{e_p}E\subset U_1$. Se pueden limpiar localmente las últimas $m_0-j$ filas del menor central restando combinaciones de las primeras $j$ hasta que sus entradas sean enteras locales. El determinante conserva valuación $-h_{m_0}$ por $H_{m_0}=2^{m_0}/d_{m_0}$. Su desarrollo por las primeras $j$ filas obliga a un menor suyo de valuación $-h_j$.

Dos fronteras se ven ya en conjuntos alternantes. Para $B=\{1,4,5,8,9,12\}$, $p=3$, $j=2,m=1$, el mínimo rectangular es $-2$ y el del polinomio es $-1$. Aquí $j+2m>p$. Para $B=\{1,2,5,6,7,8,11,12,15,16,17,18,21\}$ y $p=23$ los mínimos de las dos primeras filas en anchos $4,5,6$ son $1,0,0$. Con ancho cuatro el contenido de (18) es el correcto de la rectangular, pero todavía no alcanza el mínimo de la matriz completa.

**Sublistas y potencias altas.** Al ensayar sustituciones sucesivas en la reducción no nula, una variable se deja libre si el polinomio se anularía en las restantes. Un coeficiente no nulo excluye como máximo $2j$ restos. Para $d=36$, la probabilidad de necesitar más de $d$ variables es $O((CL_0j/p)^{37})$. Una sublista activa de tamaño menor se amplía a $d$. La probabilidad de diez repeticiones de algún resto en un primo es $O(M^b L_0^{10}M^{-9a})=o(1)$.

Dada una muestra con esa multiplicidad a lo sumo nueve, la existencia de una sublista activa de tamaño $d$ implica que al menos la mitad lo son eventualmente. En efecto, en (11) se sustituye el operador de la muestra por su producto con los $P_{Z_i}^{-1}P_{W_i}$, para posiciones antiguas y nuevas. En la potencia exterior de orden $j$ del operador inverso, al multiplicar por su determinante completo quedan los menores complementarios de tamaño $r-j$, con signo. Se obtiene por tanto grado $\le2(r-j)$ en cada variable antigua. Los factores usados para despejar son unidades en la muestra. Algún coeficiente en las nuevas variables es no nulo como polinomio en las antiguas gracias a la sublista activa. Elegir $d$ índices distintos al azar en orden anula ese coeficiente con probabilidad $\le18d(r-j)/(m-d+1)=o(1)$. Esto es una implicación sobre la muestra, sin condicionar la ley de sustitución por el buen comportamiento global.

Fijado el exterior de una sublista, la actividad queda decidida. Tras extraer el contenido al sustituir una variable, un coeficiente primitivo univariado de grado $\le2j$ puede ser múltiplo de $p^{2j+1}$ en a lo sumo $2j$ puntos del intervalo. Con $2j+1$ puntos distintos la fórmula de Lagrange tendría denominadores de valuación $\le2j$ por $p^2>M$ y todos los coeficientes serían múltiplos de $p$. Se incluye el valor cero. La suma de los aumentos es así $\le2jd$ salvo probabilidad $O(dj/N)$ en la prueba de una sublista fija activa. Promediar una sublista independiente cuesta un factor a lo sumo dos cuando al menos la mitad son activas. No se pierde un factor $L_0$.

En la unión de (20) sobre $p,j$ los exponentes son $b+2(9/50)-49/50=-3/100$ y $b+9/50+37(3/8+9/50-a)=-167/600$. Queda la misma muestra disjunta para todo el prefijo, con $0\le v_pH_j(A')+h_j(B)\le72j$, también en $j=0$. Restando índices y usando $K_p+1-2j\le s_j(B)\le K_p$ se obtiene (2). Forzar que todos los menores normalizados sean unidades sería una hipótesis adicional.

## 5. Qué margen bastaría y qué elecciones admite, (22)–(24g)

**Cuantificadores y traslado.** Con $G_T=\gcd_{1\le j\le T}\operatorname{num}Q_j$, el primer término da $G_T\mid\operatorname{den}H_1\mid D$. Primo a primo, $G_T^j$ divide el denominador de $H_j$ para $j\le T$. En los primos de $\mathcal Q$ favorables, el exponente de $G_T(A')$ es $K_p+O(T)$, positivo eventualmente por $9/50<1-b$. En los demás de $\mathcal Q$ va de cero a $K_p$ por (4). Así resulta
$$
 \log (G_T(A'))_{\mathcal Q}
   =M\sum_{p\in\mathcal Q}\frac{\log p}{p}
      +O(T M^b+nM^{-1/100}\log M).
$$
Para $m=\lfloor M/2\rfloor$ descontar $\gcd(G_T,m!)$ quita $\lfloor m/p\rfloor$ en cada primo favorable, por $p^2>M$. Se obtiene la mitad del término principal con el mismo error. Concuerda en escala con B-360 (7) para $\lambda=1/2$. Es una comparación de logaritmos en la franja.

Sea $f_M$ la mínima fracción de $I$ ocupada por una clase de cada primo de $\mathcal P$. Si $f_M\ge\delta>0$ eventualmente, para **todo** $A$ completar una clase minimizante por primo da $\sum g_p\ge\delta M-|A|$. Por (4) y (5),
$$
 \log D_{\mathcal P}
 \le (b-a)M\log M-a(\delta M-|A|)\log M+O(M).
$$
Basta $\alpha<\delta/2$ y por ejemplo $\gamma=a\delta/4$ en (23). En el sentido inverso, de $\liminf f_M=0$ sí se obtienen uniones óptimas de tamaño $o(M)$ en una sucesión. Insertar el sucesor del extremo izquierdo en cada salto par da alternancia y a lo sumo duplica el tamaño, conservando las clases completas como en B-360 §8.5. Hay primos en la franja por (5) y una clase ya contiene más de $2T$ sitios eventualmente. La ampliación de §6 sigue teniendo tamaño $o(M)$. Aplicar (22) con $\mathcal Q=\mathcal P$ contradice toda pareja fija $\alpha,\gamma>0$ de (23). Este argumento tampoco exige clases completas en un conjunto arbitrario del segundo renglón.

En el #688, sea $N_0$ el tamaño original. Se elige una clase por cada $N_0^c<p\le N_0$ con $0<c\le1/e$ fijo. La suma de la serie de $e$ hasta $1/5!$ supera $1+1/a$, así que se pueden fijar $1/e<u<v<a/(1+a)$. En la fila $x_0+(i-1)p$, $N_0^u<p\le N_0^v$, hay $M=N_0/p+O(1)$ índices. Uniformemente $M$ tiende a infinito y $M^a>p$ por $a(1-v)>v$. Recorriendo de mayor a menor, cada primo $M^a<q\le M^b$ ya eligió un resto $a_q$, que actúa en la clase $1+(a_q-x_0)p^{-1}$ de índices módulo $q$. Bajo la hipótesis de densidad, hay $\ge\delta M$ **índices distintos** antes acertados. Al recorrer todas las filas cada incidencia salvo la primera en un sitio se cuenta una vez.

Por tanto $W/N_0\ge\delta\log(v/u)-o(1)$. La capacidad total tiene error de redondeos $O(\pi(N_0))$ y los huecos divididos por $N_0$ son $1+W/N_0+\log c+o(1)$. Cada corte fijo $\exp(-1-\delta\log(v/u))<c\le1/e$ dejaría huecos para toda elección y todo tamaño suficientemente grande según $c$. Aumentar el corte solo retira primos. Tomando el límite superior de los supremos finitos y después el ínfimo en esos $c$ se recupera (24) sin exigir que el supremo finito se alcance.

**Variaciones, (24a).** Para $(\nu,\kappa)=(4/5,21/50)$ o $(49/50,3/5)$, primero se elige el tramo poco ocupado de longitud $N=\lceil M^\nu\rceil$, después una familia de hasta $M^\kappa$ configuraciones de pares disjuntos en cada una, libres de $A$, con la vacía incluida y unión de posiciones $o(N)$. Se eliminan los comienzos incompatibles antes de la retirada aleatoria común. Los solapamientos y la multiplicidad diez se controlan una vez. Los restos elevados y las variables apartadas pueden depender de cada configuración. El coste esperado de los fallos adicionales, contando cero en muestras que incumplen los requisitos globales, se acota por
$$
 O(M\log M)\,M^\kappa\big(T^2/N+T(CL_0T/M^a)^{37}\big).
$$
En ambos casos $\kappa+2(9/50)-\nu=-1/50$ y el otro exponente es $\le-161/600$. Como las muestras globalmente favorables tienen probabilidad $1-o(1)$ existe una con coste $O(M^{49/50}\log M)$. Tomar la peor configuración por primo sigue admitiendo ese error. Para el subtramo de $\lfloor M^{3/5}\rfloor$ sitios una partición da $o(M^{3/5})$ ocupados. Se pierden a lo sumo dos comienzos por ocupado y uno de borde. Cada resto tenía $(1+o(1))M^{3/5}/p$ comienzos uniformemente, de modo que faltan $o(p)$ restos.

Si $\mathcal Q=\mathcal P$, (5) da $\gg M^a/\log M$ primos en $(M^a,CM^a]$ para una constante $C$ grande. En cada uno $l_p\ge1$. La cuenta elemental por bloques da $n\gg M^{2-2a}/\log M=M^{5/6}/\log M$. Solo en el primer régimen se deduce así que la ampliación es $o(n)$ además de $o(M)$.

**Extremos comunes, (24b)–(24e).** Para $U=\lceil M^b\rceil$ y $2U\le n$, cada exponente de un bloque de tamaño $k_r$ es $\le k_r-1$ por las masas. Entre los $U$ primeros, los bloques con $k_r\le2(n/M)(K_p+1)$ cuestan a lo sumo $2(n/M)(K_p+1)U$ por primo. Los demás cuestan $\le4\sum_r(k_r-(n/M)L_r)^2$ por sus cuadrados. Sumando con peso $\log p$ por (5) y por la separación de §4 de esta lectura se obtiene (24b), $O(Un\log M)$. En (24c) el exponente del máximo común divisor es $s_T-s_U$. La sublista (13) controla $s_T$ a $O(T)$ de $K_p$, y $0\le s_U\le h_U/U$ por simetría y monotonía. Lo mismo vale con $1\le T=o(M^{1-b})$ para (24c).

En la ampliación de §6, $n'\ge N-2L_0>2U$ eventualmente. Para los primos favorables pongo $u_p=\min_{i\le T} v_pQ_i>0$, $B_{i,t}=Q_i/Q_t$ y $Z_i=\prod_{T<t\le U}B_{i,t}=Q_i^{U-T}H_U/H_T$. Aquí $v_pH_T\le0$, de modo que el exponente del denominador de cada $Z_i$ es $\le h_U(p)$ y el del máximo común divisor de sus numeradores es al menos $((U-T)u_p-h_U(p))_+$. Recortar este último en $(U-T)K_p$ aún permite la cota con $u_p$ sustituido por $K_p-74T$. Tras dividir por $U-T$, la pérdida de (24b) es $O(n'\log M)$. Para (24d) se suma
$$
 \sum_{T<t\le U}(u_p-v_pQ_t)_+
 \ \ge\ ((U-T)u_p+v_pH_U-v_pH_T)_+
$$
con pesos $\log p$ y se toma la media **después** de sumar los primos. Así se elige un mismo $t$. El recorte de los exponentes se probó para $Z_i$ y no se traslada a ese $t$. La cota real sigue de la mínima norma mónica $H_{l+1}/H_l$ y de multiplicar el minimizante anterior por $X$, dando $\beta_l\le M^2$. En la hipotética unión escasa de toda la franja, $\log B_{i,t}\le2U\log M=o(M\log M)$ obliga al denominador anunciado por inicio.

Para (24e) se prescribe el extremo desde el centro de **cada** configuración. Por (14a), numerador y denominador de $Q_{m_\sigma-j}$ son $\le 2M^{(j+1)(j+2)}$, luego el valor absoluto de la valuación es $O(T^2)$ para $p\in\mathcal P$ y $0\le j\le T$. Por (2) la valuación del intervalo es $K_p+O(T^2)>0$ en todos los primos favorables, pues $2(9/50)<1-b$. Tomar el mínimo en índices y configuraciones conserva el error por primo, que suma $O(T^2 M^b)=o(M)$. Los denominadores obligados por el tamaño real recaen en los demás primos.

**Lista prefijada, (24f)–(24g).** Con $N=o(M)$, $N\ge M^{49/50}+4n$, el tramo admite $N/2-o(N)$ pares libres disjuntos. Antes de retirar, $m_0=\lfloor|B_0|/2\rfloor\le5N/8+1$. Con $m_1=\lceil m_0/2\rceil$ se cumple $m_0\le i+2m_1<N\le q$ para $1\le i\le J_q\le T$ y $q$ de la lista. El criterio del centro de §6.2 da un producto no nulo módulo $q$ tras normalizar cada determinante por $q^{h_i(B_0)}$. Su grado individual es $\le J_q(J_q+1)$. Los comienzos son distintos módulo cada $q$ en el tramo. En cada paso de las primeras $m_1$ retiradas quedan $\gg N$ opciones y basta evitar $\sum_q J_q(J_q+1)=o(N)$ raíces. Para las $L_0$ restantes el coeficiente de grado $2i$ **simultáneamente en todas** las variables nuevas del determinante de orden $i$ es el menor normalizado ya fijado, una unidad. La misma selección sucesiva garantiza que hay listas admisibles.

La ley uniforme entre listas ordenadas admisibles ya no tiene independencia. Fijadas todas las entradas salvo una en un caso de probabilidad positiva, cada producto en esa variable sigue siendo no nulo porque admite la especialización de partida. Hay $\gg N$ opciones equiprobables incluso tras fijar los índices apartados y sus valores para un primo de la franja, pues en las otras variables solo se pierden $o(N)$ comienzos por los restos elevados. Es decisivo que el aumento desde $A$ esté acotado por $N/p+3$ incluso tras la primera retirada. Las cotas $O(1/N)$ por valor y $O(1/p)$ por resto pasan por promedio a la revelación parcial. Bastan en la primera pasada, en el conteo de repeticiones y en la prueba de una sublista activa. El argumento de los menores complementarios era determinista. Así (2) subsiste con probabilidad $1-o(1)$.

Para cada $q$ de la lista, $v_q Q_i=s_i(B_0)\ge0$. Si $q>M$, todas las distancias son unidades y los exponentes son cero. El caso de $M^{61/100}$ primos con $J_q=T$ usa $61/100+2(9/50)=97/100<49/50$. En la ventana hasta $M(\log M)^{1/2}$ con $J_q=\lfloor(\log M)^{1/16}\rfloor$ el gasto es $O(M/(\log M)^{3/8})=o(N)$ para el segundo $N$ del autor. Si $|A'|$ es par, $Q_{|A'|/2}$ es la mitad de un entero positivo $\le M$ por (14a). Esto verifica la observación sobre el extremo central en (24f). La ampliación depende de la lista. Excluir un primo por vez del máximo común divisor sobre ampliaciones deja abierta la posibilidad de factores grandes distintos en cada una.

## 6. Factores compartidos sin lista previa, (24h)–(24k)

Tomo ahora $N=\lceil M/\log M\rceil+4n$ y $L=\lceil\lfloor|B_0|/2\rfloor/2\rceil\asymp N$. En las $L$ retiradas sin reposición quedan siempre $\gg N$ pares disponibles. Para $B_*$ intermedio se tiene $n_*=|B_*|\le2N$ y $n_*\ge|B_0|/2-2$.

**Altura de los menores.** Por (3), $H_j\le2^{n_*}$, así que para (24i) basta estimar $\log d_j+n_*\log 2$. Para $p\le\sqrt M$, $h_j(p)\le j e_p$. En los productos de distancias, las potencias segundas y superiores cuestan $O(M)$ en total al acotar por $\sum_{v\ge2}\lfloor M/p^v\rfloor$ por primo. Para las primeras potencias, las frecuencias se separan por $1/M$ y la cuenta de B-357 (22) da $\sum_{p\le\sqrt M}p\sum_r(k_r-(n_*/M)L_r)^2\ll M n_*$. Por Cauchy con $\sum_{p\le\sqrt M}(\log p)^2/p\ll\log^2 M$, incluir la media cuesta en total $O((n_*+\sqrt{Mn_*})\log M)$ para la suma de las poblaciones máximas ponderadas.

En $\sqrt M<p\le j$ se vuelve a sumar por bloques el argumento de (24b) con $U=j$. **La cota superior por bloques no usa $2j\le n_*$**. Seleccionar términos de signo negativo solo reduce la suma y la separación sigue dando $O(P_0^2 n_*)$ incluso en el bloque que corta la raíz. El coste es $O(jn_*\log M)$. Para $\max(j,\sqrt M)<p\le M$ basta $jM/p$, sin coste por encima de $M$. Esto da
$$
 \log\operatorname{num}H_j(B_*)\ll
 j\big((N+\sqrt{MN})\log M+M\log(eM/j)\big).
$$
El término $jM$ de las potencias superiores cabe en el último sumando.

**Dos primeros momentos.** Para $q>M$ los momentos son enteros locales. Tras retirar $y,y+1$ pasan a $P_i(y)=y(y+1)\mu_i-(2y+1)\mu_{i+1}+\mu_{i+2}$. La aplicación de una terna de momentos a los tres coeficientes tiene determinante de módulo dos. Si $g=\min_{i<r+2}v_q\mu_i$, el nuevo mínimo $f$ sobre $i<r$ satisface $f\ge g$ y solo puede crecer en dos comienzos por primo, aplicando el conteo de raíces tras quitar $q^g$.

Para $r\ge3$, $j=\lfloor(r+3)/2\rfloor$ cumple $2j-4<r$. Reemplazar las columnas de grados $2,\ldots,j-1$ por las de $X^k(X-y)(X-y-1)$ mantiene el determinante de orden $j$ y aporta $j-2$ columnas de valuación $\ge f$. Luego $(j-2)f\le v_q H_j(B_*)$. Con probabilidad $O(1/N)$ por comienzo se obtiene (24j).

Para $r=2$, una raíz común de $P_0,P_1$ daría un cuadrático mónico ortogonal a $1,X$. Es real por unicidad usando $H_2>0$, y por el coeficiente lineal el comienzo $y$ sería real. Puesto que $2<|B_*|-1$, la suma de ese cuadrático contra las masas se anularía en cada paridad por (14a). En una de ellas no hay enteros estrictamente entre $y,y+1$, y los dos ceros no pueden tener la misma paridad. Con al menos dos nodos de esa paridad la suma es positiva. Así el resultante de $D_*P_0,D_*P_1$ es no nulo para $D_*=D(B_*,h)$. Es entero y tiene logaritmo de módulo $O(M\log M)$, por $D_*\mid(M-1)!$ y $\mu_i\le n_* M^i$ para $i\le3$. La adjunta de Sylvester muestra que $q^f$ lo divide, pues $q\nmid D_*$. Se sustituye el error de (24j) por $O(M\log M/N)$.

Se itera hacia atrás con $r=2,4,\dots,2L$. En el conjunto inicial $\mathcal C_{2L+2}=0$ porque la primera fila del menor central, unidad determinantal en $q>M$, tiene a lo sumo $2L+2$ entradas. Los demás órdenes van de 3 a $L+1$. Sumando (24i), con $\sum_{j\le L}\log(eM/j)=O(L\log(eM/L))$, resulta
$$
 \mathbb E\mathcal C_2\ll M\log M/N+R_0=o(M\log M),\qquad
 R_0=(N+\sqrt{MN})\log M+M\log(eM/N).
$$
Si $a_0=v_q\mu_0>0$ y $q$ divide el denominador de $Q_2$, entonces $v_q(\mu_0\mu_2-\mu_1^2)>a_0$ exige $2v_q\mu_1\ge a_0$. El coste común de los dos denominadores está limitado por $2\mathcal C_2$. Markov da (24h) con probabilidad $1-o(1)$. Fijando las primeras $L-L_0$ retiradas quedan $\gg N$ opciones y se aplica §6 del autor a las finales sin condicionar por ese buen suceso. Se pueden intersectar ambos sucesos. Reservar un subtramo de $M^{3/5}$ con redondeo hacia abajo quita $o(N)$ opciones. Para tres comienzos distintos válidos en él, el Vandermonde es unidad sobre $q>M$ y los tres valores de $P_0$ recuperan los tres momentos por la misma transformación invertible, dando exactamente $\mathcal C_3$. Las variaciones llevan la excepción adicional de (24a).

**Prefijo creciente.** Escribo $w_{j,m}$ para la valuación mínima rectangular en $q>M$ y $W_{j,m}$ para su suma ponderada. Se parte de $W_{j,L}(B_0)=0$ por el centro. Al fijar una pareja de (18), el nuevo contenido $w_{j,m}(B_y)$ domina a $w_{j,m+1}(B_*)$ y solo lo supera en $2j$ comienzos a lo sumo. Aquí $m=L-1,\ldots,1$ y $j+2m+2\le M$ eventualmente. Para $k=j+m+1$ caben $\lfloor(k-2)/j\rfloor$ grupos completos de $j$ filas empezando en grado dos. Cambiar sus monomios por los múltiplos de $(X-y)(X-y-1)$ es triangular con diagonal uno. Para el grupo con desplazamiento $uj$, la última columna de la rectangular requerida tiene índice
$$
 uj+k-1\le 2k-j-3=j+2m-1 .
$$
Por Laplace el producto recoge el mínimo $w_{j,m}$ al menos una vez por grupo, de modo que $\lfloor(k-2)/j\rfloor w_{j,m}\le v_q H_k(B_*)$. Se tiene $k\le L+J_0<n_*$ eventualmente, $J_0=\lfloor(M/N)^{1/10}\rfloor$. La cota $k/\lfloor(k-2)/j\rfloor\le4j$ y (24i) dan $\mathbb E W_{j,1}\ll j^2R_0$ antes del último paso.

Para ese paso sean $p_i$ mónicos ortogonales. La anulación del determinante de orden $j$ de (18) con una pareja equivale a que el espacio generado por $p_j,p_{j+1}$ contenga un múltiplo no nulo de $(X-y)(X-y-1)$. Esto equivale a
$$
 V_j=p_j(y)p_{j+1}(y+1)-p_{j+1}(y)p_j(y+1)=0 .
$$
Se usa la extensión bilineal a $\mathbb C$. La proyección de $Xp_i$ solo usa los índices $i+1,i,i-1$, y el último coeficiente es la razón de normas $\beta_i>0$. Así no hay raíz común de dos $p_i$ consecutivos y el signo en la recurrencia de los determinantes es
$$
 V_{j+1}=p_{j+1}(y)p_{j+1}(y+1)+\beta_{j+1}V_j .
$$
Si ambos $V$ se anulan, ambos extremos son raíces de $p_{j+1}$. Las raíces son reales y simples porque, si el producto de los factores lineales de raíces reales de multiplicidad impar tuviera grado menor, su producto con $p_{j+1}$ tendría signo constante y sería no nulo en algún nodo, contra la ortogonalidad. Sea $f=p_{j+1}/((X-y)(X-y-1))$. El producto $fp_{j+1}$ de grado $2j<|B_*|-1$ suma cero por separado en cada paridad. En la paridad sin enteros interiores es no negativo y positivo en algún sitio, pues cada parte tiene más de $j+1$ nodos por $J_0=o(N)$. Se obtiene la contradicción.

Al multiplicar ambos polinomios por $D_*^j,D_*^{j+1}$ se tienen coeficientes enteros, grados $2j,2j+2$ y logaritmos de módulo $O(jM\log M)$ en los coeficientes no nulos. El resultante tiene logaritmo de módulo $O(j^2M\log M)$ por su determinante de orden $4j+2$. Cada potencia común en $q>M$ lo divide. Solo $2j$ comienzos pueden superar el contenido de orden $j$. El coste esperado por orden es $\ll j^2R_0+j^3 M\log M/N$. Sumar y aplicar Markov da (24k), pues $R_0/(M\log M)\ll\sqrt{N/M}$, $N\ge M/\log M$ y $N=o(M)$. El paso de numeradores de $H_j,H_{j+1}$ a denominadores de $Q_j,Q_{j+1}$ usa que **todos** los $H_i$ son enteros locales en esos primos. El ahorro se limita a factores compartidos entre vecinos.

## 7. La obstrucción en los propios nodos, (25)–(29)

El ensayo de §8 es válido como condición suficiente. Para $1\le J\le T$, $R_J=1/H_J$ cumple $G_T^J\mid\operatorname{num}R_J$ y $|\log R_J|\le Jn\log M+n\log 2$ por (3). Un coste único $o(M\log M)$ del denominador de ese producto en conjuntos de tamaño $o(M)$ acotaría $\log G_T$ tras dividir por $J$. El ejemplo refuta esa cota del denominador sin normalizar con $J=\lfloor M^{1/100}\rfloor$.

**Tamaños y concentración.** Por (5) en $(M^{9/10},C_0 M^{9/10}]$, tomando $C_0$ fijo suficientemente grande, caben $\lfloor M^{899/1000}\rfloor$ primos distintos. Llamo $\mathcal D$ a esa lista. Para todo $M$ grande está contenida en $(M^{51/100},M^{95/100}]$. Llamo $\mathcal S$ al resto de los primos de este intervalo. Así $\rho=\sum_{\mathcal D}1/q\asymp M^{-1/1000}$, $\tau=\rho/\log M$, $K(p)=M/p\ge M^{1/20}$ en ambas familias. Todos los productos de dos primos distintos de esas familias superan $M$.

Para (26) tomo centros en una clase de $p$ o una parte fija, de cardinal $l$. A cada desplazamiento, los centros tienen restos distintos módulo $q$ por $pq>M$. Revelar el resto de $q$ afecta a lo sumo $2w+1$ centros y dos valores posibles difieren en $O(w)$ en la esperanza condicional de la suma. Se puede estimar la varianza usando dos copias independientes del resto. Solo si alguna de ellas toca una ventana, suceso de probabilidad $\le 2(2w+1)l/q$, pueden diferir las esperanzas. La varianza condicional es $O(w^3l/q)$. Sumando y usando $e^z\le1+z+2z^2$ en $|z|\le1$ para los incrementos centrados resulta $\mathbb E e^{u(X-\mathbb E X)}\le e^{2u^2 V}$ con $V$ una cota determinista de la suma de varianzas y $|u|\le1/B$ si los incrementos son $\le B$ en módulo. Las dos elecciones de signo con $|u|=\min(t/(4V),1/B)$ prueban (26). Para sumandos independientes en $[0,C]$ sirve $V\le C\mathbb EX$.

**Primera etapa.** Sea $S$ la unión en la recta entera de los restos independientes uniformes de $\mathcal D$. Tiene densidad en esperanza $\rho+O(\rho^2)$. Condicionado por un acierto del primo $q$, la distancia al próximo es el mínimo de $q$ y uniformes independientes entre uno y los demás primos. La masa puntual del mínimo de las uniformes es decreciente en sentido amplio. Al distinguir quién alcanza el mínimo con desempate fijo, cada término es una masa constante en su soporte inicial multiplicada por colas decrecientes. El truncamiento en $q$ solo acumula masa en un índice impar. Por tanto el salto par tiene probabilidad $\le1/2$. Añadir el sucesor izquierdo en cada salto par da un alternante $A_0\subset S\cup(S+1)$ con probabilidad de ocupación
$$
 \rho-O(\rho^2)\le d\le 3\rho/2 .
$$
En cada hueco quedan pares libres consecutivos. Por estacionariedad las dos orientaciones tienen probabilidad $(1-d)/2$, con pérdida de a lo sumo dos sitios al cortar por $I$.

Con $w=\lceil M^{2/1000}\rceil$, la presencia de aciertos de $S$ a ambos lados en la ventana permite reconocer ocupación y orientación. El error de truncar los indicadores es $O(\exp(-c\rho w))$ incluso tras fijar un primo de $\mathcal D$ porque la masa restante sigue siendo $(1+o(1))\rho$. Para $t=\rho K(p)/(\log M)^2$ en (26), el primer exponente es al menos de orden $M^{43/1000}/(\log M)^4$ y el segundo de orden $M^{47/1000}/(\log M)^2$. Basta para la unión sobre todas las clases, también separadas por paridad. Se obtiene (28) con error $o(\tau)K(p)$ y en cada paridad $\gg\rho K(p)$ sitios ocupados. Para $q\in\mathcal D$ se fija su resto y se aplica la misma concentración en los otros. El resto siguiente tiene media de ocupación $\le1/2+O(\rho)$ por el salto par y los demás, aparte del completo, $O(\rho)$ por la inclusión anterior.

**Segunda etapa.** Una vez fijados esos datos se elige un resto distinguido independiente por $p\in\mathcal S$. La probabilidad de que un par evite los de otros primos es $\prod_{q\in\mathcal S\setminus\{p\}}(1-2/q)\gg1$ por (5). En el distinguido se esperan $\gg K(p)$ pares privados. En cada otro resto, incluso vecino, una orientación evita la distinción de $p$ y deja en media $\gg K(p)$ sitios de pares no admisibles. Tras condicionar por el resto propio, (26) con $w=1$ permite fijar ambos recuentos simultáneamente con una constante inferior $c_1>0$. Al añadir pares admisibles independientemente con probabilidad $\tau$, cada par aporta a lo sumo un sitio a una clase. La tolerancia $\tau K(p)/\log M$ funciona uniformemente por concentración. En el distinguido el incremento esperado es $(1-d+o(1))\tau K(p)$, y en los otros a lo sumo $(1-c_1+o(1))\tau K(p)$. El tamaño total pasa a $(d+O(\tau))M$. Quedan $\gg K(p)$ candidatos privados libres y las separaciones en $\mathcal D$ persisten.

**Dos menores simultáneos.** En el distinguido de $p$ escribo los $k\asymp\rho K(p)$ sitios existentes en índices $t\in B$, con $x=c+pt$. Hay $\gg K(p)$ candidatos libres con un mismo signo $\delta=(-1)^t$ y $\gg\rho K(p)$ índices ya ocupados de signo opuesto en $E_0$. Para los $J$ candidatos nuevos $Y$ y los órdenes $i=J-1,J$, restar $\delta$ en las masas $(-1)^t/F'_{B\cup Y}(t)$ no altera los momentos necesarios, pues $2J-2<k+J-1$. Quedan en $E_0$ los numeradores $-2\delta$ y el factor adicional $\prod_{y\in Y}(t-y)$ en el denominador. Cauchy–Binet usa cada índice seleccionado una sola vez. Multiplicar por $\prod_{t\in E_0,y\in Y}(t-y)$ da exactamente (29), con los factores de $E_0\setminus U$ en cada sumando.

Evaluando las $J$ variables en los $i$ puntos de un $U$ fijo, repitiendo uno para $i=J-1\ge1$, solo sobrevive ese sumando y es una unidad. La repetición se usa en el polinomio después de despejar los denominadores. El producto de los dos polinomios es no nulo y tiene grado individual $\le2k=o(K(p))$. En cada paso se descartan a lo sumo $2k$ ceros de un coeficiente y $J$ sitios usados. Elegir uniformemente entre los restantes deja probabilidad condicional $O(1/K(p))$ por índice.

Estas elecciones se hacen independientemente entre primos una vez fijadas las etapas previas. Un par privado de otro primo no toca el resto distinguido de $p$. En una clase de $q$ cada sitio puede venir de un único dueño privado y su probabilidad de incorporación por ese dueño distinto de $q$ es $O(J/K(p))=O(M^{-4/100})$. Cada $p\ne q$ aporta a lo sumo tres sitios por los restos $z_p,z_p-1,z_p+1$ y $pq>M$. La concentración para sumandos independientes acotados por tres controla simultáneamente esos incrementos en $o(\tau K(q))$. La aportación propia cuesta $\le J=o(\tau K(q))$. Se conserva una ventaja $\gg\tau K(q)\gg J$ para cada máximo y el tamaño final es $n=(d+O(\tau))M\asymp M^{999/1000}$, ya que las últimas adiciones cuestan $\le2J M^{95/100}$.

En (3) la valuación de un sumando es $-\sum_v t_v(k_v-t_v)$ para ocupaciones $t_v$ del corte. Con ventaja de al menos $2i$ el único perfil máximo coloca los $i$ sitios en el resto mayor. Pasar uno desde otro resto gana al menos $k_p^*-2i+1$ y pierde a lo sumo $k_p^*-2i-1$. En el máximo, el cuadrado de Vandermonde extrae $p^{i(i-1)}$ y las masas $p^{-i(k_p^*-1)}$. Las diferencias externas son unidades constantes módulo $p$ después de usar el signo común de la alternancia. El coeficiente restante es una unidad por el cálculo binomial en $\mathcal D$ y por (29) en $\mathcal S$. Así $v_pH_i=-i(k_p^*-i)$ en ambos órdenes. El carácter incompleto de la clase distinguida en $\mathcal S$ es compatible con esta prueba.

**Costes ordinario y del producto.** Se pueden imponer a la vez los controles adicionales de §8.6. Para cada $q>\sqrt M$ ajeno a $\mathcal D$, las contribuciones de $S$ y $S+1$ a una clase están dominadas por sendas sumas independientes de media $\le\rho(K(q)+1)$ por $pq>M$. Para las incorporaciones posteriores se usan las leyes condicionales de las respectivas etapas, con medias $\le\tau(K(q)+1)$ y $O(M^{-4/100}(K(q)+1))$ sin la contribución propia. Hasta $M^{1-1/2000}$, la cota $O(\rho K(q)+\log M)$ absorbe las propias y admite la unión sobre $O(M^2)$ clases. Por encima, las medias son $O(M^{-1/2000})$, ya sin aportaciones propias. La probabilidad de al menos 6000 sumandos no nulos se acota por $(C M^{-1/2000})^{6000}/6000!=O(M^{-3})$ mediante el momento factorial. Basta una constante de ocupación.

El coste por encima de la raíz, incluso con $K_q$ en $\mathcal D$, queda en $O(\rho M\log M+M^{1-1/2000}\log M+M)=O(M)$. Por debajo se aplica la cuenta de §6 de esta lectura con el tamaño final $n$, dando $O((n+\sqrt{Mn})\log M+M)=O(M)$. Por tanto $\log D=O(M)$.

En $\mathcal S$, $k_p^*=(1+o(1))n/p$ uniformemente. En $\mathcal D$, $k_p^*=M/p+O(1)$. Al excluir $\mathcal D$ de la franja ancha la suma de $\log p/p$ pierde $O(\rho\log M)=o(\log M)$, y la propia $\mathcal D$ aporta $(0.90+o(1))\rho\log M$. El coste de los pisos y del $-J$ es $O(J(J+1)M^{95/100})=o(Jn\log M)$. Así
$$
 \log\operatorname{den}H_J
 \ge J\big((0.44-o(1))n+(0.90-o(1))\rho M\big)\log M
 \ge(1.04-o(1))Jn\log M .
$$
En la última desigualdad se usa $n\le(3/2+o(1))\rho M$. Con $H_J\ge M^{-J(n-J)}$ queda el término $1/25$ de (25) en $\log\operatorname{num}H_J=\log\operatorname{den}R_J$. El exponente $1/100+999/1000>1$ confirma la obstrucción. Las valuaciones negativas de $H_J$ excluyen de ese denominador la franja ancha.

Para los productos con extremos $t_i=m-j_i$, $0\le j_i\le J$, se multiplica $R_J$ por $\prod Q_{t_i}^{-1}$. Por (14a) el denominador puede perder a lo sumo $O(J^3\log M)$ en logaritmo. En la franja ancha se mantiene valuación positiva del producto porque $k_p^*\gg\rho M^{1/20}\gg J^2$ y $|v_pQ_{t_i}|\ll J^2$. Los intervalos se solapan. El ejemplo deja abiertas una cota normalizada por $J$, una cota en la sola franja y la estimación de $G_T$.

## 8. Reproducción, límites y primer paso siguiente

**Comandos y resultados.** En la raíz de la copia, con Python 3.12.14, ejecuté el registro de los cinco paquetes, las cuatro modalidades por programa, el control de espacios y el control público. Los siguientes comandos reproducen las ejecuciones en Linux.

~~~sh
TMPDIR="$PWD" PYTHONDONTWRITEBYTECODE=1 python3 -B research/comprobar.py --kit menores_centrales paridad_simultanea denominadores_intervalos union_escalas umbral_filas
for f in research/packets/{paridad_simultanea,denominadores_intervalos,union_escalas,umbral_filas,menores_centrales}/verificar.py research/reviews/{lectura_paridad360,lectura_divisor357,lectura_criba339,lectura_septima,lectura_menores364}/control.py
do
  for opt in '' -O
  do
    timeout 7s prlimit --as=2000000000 python3 -B $opt "$f" || exit 1
    timeout 7s prlimit --as=2000000000 python3 -B $opt "$f" --self-test
    test "$?" -eq 10 || exit 1
  done
done
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

El registro confirmó las cinco salidas exactas y sus cinco controles adversarios. Ejecuté las modalidades individuales con `subprocess.run`, `timeout=7` y `resource.RLIMIT_AS` de 2 000 000 000 bytes por hijo. Los 20 positivos dieron código 0 y los 20 negativos código 10. Cotejé los bytes de ambas modalidades, idénticos por caso, sin salida de error. El máximo de memoria residente de la serie de antecedentes y autor fue 52 844 KiB. La tabla da los primeros 16 dígitos hexadecimales de cada SHA-256.

| Programa | Fuente | Positivo | Negativo |
|---|---|---|---|
| [B-360](../../packets/paridad_simultanea/verificar.py) | `ba75ed30de1aab45` | `aae19e10b6573205` | `bcd064f72a1ab565` |
| [B-357](../../packets/denominadores_intervalos/verificar.py) | `2bb8a669247e71b8` | `7a90c9932d89c979` | `ad97bb25eea1393b` |
| [B-339](../../packets/union_escalas/verificar.py) | `6b7d434d2df8a91f` | `6ac669925184ec61` | `ac050ef74f4cd77a` |
| [B-336](../../packets/umbral_filas/verificar.py) | `9b32d61182e53175` | `5e9399b39b74ef81` | `179a8d123499e3ee` |
| [Lector B-360](../lectura_paridad360/control.py) | `90a4bb0f2e7a0cd7` | `4100134bf3a51ba5` | `bb954f8147bd21cf` |
| [Lector B-357](../lectura_divisor357/control.py) | `b1cf35be695c8c60` | `f59f87d3d126d27b` | `a95f956d7cd374fc` |
| [Lector B-339](../lectura_criba339/control.py) | `edabeab5a749a094` | `ffe33766e0347eeb` | `964400b6060a6a23` |
| [Lector B-336](../lectura_septima/control.py) | `69f7bf08aa6ada8b` | `53158865d07588b3` | `7f4d12f62f7dde80` |
| [B-364](../../packets/menores_centrales/verificar.py) | `f7acf75636778586` | `e212cb73fe3aaf5b` | `c417018ad6275329` |
| [Esta revisión](control.py) | `899fa5c1ab87cbea` | `bd6b5511ce1e3f6c` | `c675f41c6b7c044c` |

El autor reproduce los 608 alternantes, los 3040 perfiles con primo y los demás recuentos de §9.2, incluidos los seis fallos deliberados. Sus salidas tienen SHA-256 `e212cb73fe3aaf5bbd2d83880cddb62ad4a8588ef4c6408784e00832355880dc` y `c417018ad62753290f76723219950a5d1b2e8b008d1ca37bd24dff73be71c6e0`. El control de §7.2 del autor comprueba el promedio por primo. Para el extremo compartido hice también la comparación entera tras reunir varios primos.

**[Control de esta revisión](control.py).** SHA-256 `899fa5c1ab87cbeaa8051fb9ac2167ef139c6949b68c21dd1357a41f66319b49`, biblioteca estándar, sin importar otros programas. Las cuatro ejecuciones tardaron 0,492 y 0,630 segundos en los positivos y 0,143 y 0,224 en los negativos, con máximo de 14 764 KiB. SHA-256 de las salidas `bd6b5511ce1e3f6c3e3e0089eab87c660a0a79d514b5bfd7af1796f14d42717a` y `c675f41c6b7c044cbfef48c3f211bf97822af670f82778d019f81cfe044e45b5`.

~~~text
CONTROL_OK (143, (460, 494, 645, 134, 5), '28/334125', '116/4862521125') (175, 20, [(0, -1, -1), (1, 0, 0)]) ([199, 9, 2], 44, 202, (5, 7)) (342, 1, 171, 4) [[0, 2, 2, 16], [0, 0, 0, 1], [0, 1, 5, 29], [0, 0, 0, 4]] (1155, 675, 210, 135) (('-1/200', '-23/100', '-1/100', '-91/100', '-3/100', '-167/600'), '1/25')
VIOLATION: signo de la interpolación, grado sin recorte, orientación de la retirada, cancelación omitida, signo de la resta en (29), unión sobre las sublistas
~~~

* En 143 conjuntos, incluidos todos los alternantes de uno a siete nodos en $[1,9]$, se calculan **todos** los menores por expansión entera y el interpolante por Lagrange. La matriz dual se obtiene por multiplicación y reducción mónica. Se contrastan la simetría, 460 saltos, 494 índices con cancelación y 645 bloques completos, incluidos $k=p$ y las dos paridades posibles en el tamaño par. En 134 intervalos con máximo común divisor inicial mayor que uno se coteja la media de (24d) restringida a sus factores primos, multiplicando las partes enteras. En cinco de ellos el mínimo común múltiplo sobre extremos excede el máximo, de modo que elegir por primo puede alterar la cuenta.
* Para (18) se expanden directamente los coeficientes con una y dos parejas por la suma sobre cortes. Se comparan con los menores rectangulares en 175 casos, incluidos 20 de igualdad $j+2m=p$. Se verifican las dos fronteras de §4 de esta lectura. Para la interpolación de potencias, $(Y-1)(Y-p-1)$ tiene dos valores divisibles por $p^3$ en $[1,p^2-1]$ y un tercero en $p^2+1$ para $p=5,7,11,13$.
* En $M=49,p=23$ tomo $B=[1,26]\cup\{47,48,49\}$. Se quitan cuatro parejas con comienzos entre los diez enteros pares de 4 a 22. En las 210 elecciones se compara el residuo calculado en las tres clases máximas con los momentos directos. El exponente de $23^4H_2$ es cero en 199 casos, uno en nueve y al menos dos en dos. En la selección $4,14,16,20$, $v_{23}H_1=v_{23}H_2=-2$, por lo que $v_{23}Q_2=0$. En las once cancelaciones son activas las 44 sublistas de una posición. Hay 202 elecciones que evitan 53 en ambos menores. Fijados tres comienzos, quedan entre cinco y siete opciones entre las listas admisibles. Este ensayo comprueba la reducción y el condicionamiento finitos, sin imponer los tamaños asintóticos de §6.1.
* En seis conjuntos se calculan los resultantes por Sylvester y se eliminan por máximos comunes divisores con $M!$ todos los primos $\le M$. Las desigualdades de (24j) se comprueban para $2\le r\le8$. En los 342 contrastes de grupos de filas de (24k) hay un incremento de contenido, con el primo 23. En cuatro de los 171 ensayos con retiradas y órdenes vecinos hay algún factor primo común mayor que $M$, incluida la excepción del 43 al retirar $12,13$ de $[1,13]\cup\{16,17,20\}$ en orden dos.
* Para (29) se toma $B=\{0,1,3,4,5,6,7,9\}$ en índices y $J=3$. En los primos 17 y 19 se ensayan ambas paridades de los sitios nuevos y se completan los nodos $1+pt$ a un conjunto alternante por inserciones. Cada lista cuenta en orden los casos con cero determinantes unidad, solo el último, solo el anterior y ambos. Hay pérdidas en un solo orden. El periodo 1155 de $3,5,7,11$ da 675 aciertos, 210 inserciones por salto par y 135 parejas libres. Se comprueban las colas exactas de los mínimos por primo y las holguras de los exponentes por fracciones.
* La negativa cambia un signo de interpolación, aplica el contenido fuera del rango de grado, invierte el lado del vecino retirado, ignora una cancelación, invierte el signo de (29) y sustituye 36 por 25 en la unión de sucesos. Cada modificación ha de provocar el diagnóstico específico que figura en la salida.

Pasaron `git diff --check`, la comprobación separada de espacios y enlaces de los dos ficheros nuevos y el control público, con 3231 archivos, 540 módulos, 337 lemas y objetivos, 227 investigaciones y cinco reservas. Los ensayos finitos complementan la lectura matemática. No se modificó ni se ejecutó Lean. La decisión de integración y el estado del proyecto corresponden al orquestador.

**Primer paso siguiente.** En el ensayo final de §9.3 del autor, con $|B_*|\ge2j+6$, una raíz de $V_j$ no puede anular $p_{j+1}$ en ninguno de los dos extremos por la exclusión ya comprobada en §6 de esta lectura. La recurrencia permite dividir y da el cambio de $z$ a $z+1$ y la condición $z(z+1)+\beta_{j+2}=0$ para compartir la raíz con $V_{j+2}$. Probaría primero esta condición con las familias simétricas de saltos impares desiguales indicadas por el autor, calculando el máximo común divisor polinómico exacto. Los 2437 casos de su programa no resuelven la cuestión general. Aun excluyendo esa coincidencia quedarían los factores de un único orden, los primos menores y, fundamentalmente, la cota superior uniforme de (23).
