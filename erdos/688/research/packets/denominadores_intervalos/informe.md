# B-357 · Cuánto cuesta interpolar la paridad en un conjunto pequeño

Orquestador de Codex, lote 260, 28 de diciembre de 2026 UTC. Base de reserva 099f3628442beca7b3d7e95949781f6a77bf396a, copia c0a18163544500f862faf2104e189800e3854916 en la rama r20/denominadores_intervalos. Versiones 154/15/323. Prueba escrita de autor.

## 1. Cuatro preguntas que tienen la misma respuesta

Fijemos $1/2<a<b\le1$. En el intervalo entero $I=[1,M]$ se elige una clase por cada primo del conjunto $\mathcal P=(M^a,M^b]\cap\mathbb P$. Sea $f_M$ la mínima fracción de $I$ en su unión. Para un entero $D>0$ uso
$$
 D_{\mathcal P}=\prod_{p\in\mathcal P}p^{v_p(D)},\qquad
 \Omega_{\mathcal P}(D)=\sum_{p\in\mathcal P}v_p(D).
$$
Para $S\subset I$ escribo $T=I\setminus S$ y
$$
 F_T(X)=\prod_{t\in T}(X-t),\qquad
 N(T)=\gcd_{z\in\mathbb Z} F_T(z).
$$
El máximo común divisor se toma positivo. El producto vacío vale uno. Para $h:I\to\mathbb Z$ llamo $D(S,h)$ al menor entero $D\ge1$ tal que existe $A\in\mathbb Z[X]$ con $A(x)=D h(x)$ en $S$. Pongo $D(\varnothing,h)=1$. Se pueden usar por separado las dos funciones explícitas
$$
        h(x)=(-1)^x,\qquad h(x)=1_{\{x>\lfloor M/2\rfloor\}} .        \tag{1}
$$
He aquí los resultados.

* La respuesta exacta para cada $M$ viene dada por
$$
     M f_M=\min_{S\subset I}\bigl(|S|+\Omega_{\mathcal P}(N(T))\bigr).
                                                                    \tag{2}
$$
* Con cualquiera de (1) se tiene uniformemente en $M\ge2$
$$
 \left|M f_M-\min_{S\subset I}
 \left\{|S|+\sum_{p\in\mathcal P}
       \big(\lfloor M/p\rfloor-1-v_p(D(S,h))\big)_+\right\}\right|
       \le |\mathcal P| .                                            \tag{3}
$$
En particular el error relativo a $M$ tiende a cero. No hay que maximizar sobre los datos a interpolar.
* Para cualquier $0<\lambda<1$ fijo, permitamos polinomios con coeficientes racionales que toman valores enteros **en todos los enteros** y grado a lo sumo $m=\lfloor\lambda M\rfloor$. Denoto por $D_m(S,h)$ el nuevo multiplicador mínimo, definido cuando $|S|\le m+1$. Son equivalentes
$$
\begin{aligned}
 &\liminf_M f_M>0,                                                   &&\text{(A)}\\
 &\exists\eta>0\quad \log N(T)_{\mathcal P}\ge \eta M\log M,          &&\text{(B)}\\
 &\exists\eta>0\quad \log D(S,h)_{\mathcal P}
                  \le (b-a-\eta)M\log M,                           &&\text{(C)}\\
 &\exists\eta>0\quad \log D_m(S,h)_{\mathcal P}
                  \le \big((1-\lambda)(b-a)-\eta\big)M\log M .       &&\text{(D)}
\end{aligned}                                                       \tag{4}
$$
En (B)–(D) se entiende que hay un $\epsilon>0$ fijo y un $M_0$ tales que se cumple la desigualdad para todo $M\ge M_0$ y **todo** $S$ de tamaño $\le\epsilon M$. Se puede exigir $\epsilon<\lambda$. Las constantes pueden cambiar de una afirmación a otra. Hay también una fórmula exacta para el multiplicador común de todos los datos en grado $m$ (§4).

El §6 muestra qué proporción del logaritmo ya se controla al incluir todos los primos. El ensayo que motiva el trabajo es aprovechar que para una única elección de (1) basta una combinación de dos polinomios con raíces en dos partes de $S$. Un producto indiscriminado de distancias o una suma de tamaños de coeficientes puede dar un coste erróneo. Los §§3 y 7 distinguen los fallos.

**Consecuencia que se busca.** Si se prueba una de (4) para una sola franja con $1/(e-1)<a<b\le1$, se obtiene una mejora estricta en el exponente general del #688. Se comprueba el traslado en §5. No he probado ninguna de las cuatro afirmaciones sin hipótesis para esas franjas.

## 2. El divisor fijo de un factor del factorial descendente

Para un primo $p$ y un resto $r$ escribo
$$
 L_r=|I\cap(r+p\mathbb Z)|,\quad k_r=|S\cap(r+p\mathbb Z)|,\quad
 g_p=\min_r(L_r-k_r).
$$
Cuando hay varias letras $p$ se sobreentiende su presencia en $L_r,k_r$. Sea $K=\lfloor M/p\rfloor$, de modo que $L_r\in\{K,K+1\}$.

Si $p^2>M$,
$$
                       v_p(N(T))=g_p.                              \tag{5}
$$
En efecto, cada valor de $F_T$ contiene al menos $g_p$ factores divisibles por $p$. Elijo una clase de mínimo. Contiene $g_p\le K<p$ elementos de $T$. De los $p$ levantamientos de esa clase módulo $p^2$ queda al menos uno sin esos elementos. Evaluando allí se obtiene igualdad. No hace falta que el mismo argumento $z$ alcance todos los mínimos.

Para cualquier $S$, completando por separado una clase de mínimo por primo bastan a lo sumo $\sum_p g_p$ sitios nuevos. Resulta $M f_M\le |S|+\sum_p g_p$. Con $S$ igual a la unión de una elección óptima, todos los $g_p$ son cero. Esto da (2).

Dos identidades permiten calcular el objeto sin buscar clases. Si $t=|T|$,
$$
 N(T)=\gcd_{0\le j\le t} F_T(j)
     =\gcd_{0\le j\le t}\big(\Delta^j F_T\big)(0),\qquad
 N(T)\mid t! .                                                      \tag{6}
$$
Aquí $\Delta F(X)=F(X+1)-F(X)$. La transformación binomial entre las dos listas es entera con diagonal uno, la fórmula de Newton con $\binom Xj$ vale en todo entero, y la última diferencia es $t!$. Si $t>0$, se puede usar igualmente cualquier tramo de $t+1$ enteros consecutivos. Para $S\ne\varnothing$ basta en particular el intervalo completo $I$ y, descartando los ceros, queda
$$
 N(T)=\gcd_{x\in S}\frac{(x-1)!(M-x)!}
                  {\prod_{y\in S\setminus\{x\}}|x-y|}.              \tag{7}
$$
Esta vez los factores en el denominador se quitan de cada factorial **antes** de tomar el máximo común divisor. Para $S=\varnothing$, $N(I)=M!$ por (6) o por los binomiales.

## 3. Dos partes de $S$ y un solo entero

Sea $d=|S|>0$. Escribo
$$
 V_x=\prod_{y\in S\setminus\{x\}}|x-y|,\qquad
 B(S)=\mathop{\rm mcm}_{x\in S}V_x,\qquad B(\varnothing)=1.
$$
Para polinomios con coeficientes enteros el multiplicador común mínimo para interpolar **todos** los datos en $S$ es $B(S)$. Lagrange da la suficiencia. Para necesidad interpolamos el dato que vale uno en $x$ y cero en los demás. El numerador se anula en los otros nodos y es divisible en $\mathbb Z[X]$ por el producto de sus factores lineales. También se puede reducir cualquier numerador módulo el polinomio mónico $F_S$, luego aumentar el grado no rebaja el coste. En particular $D(S,h)\mid B(S)\mid(M-1)!$, por (7) y la integridad de los coeficientes binomiales. Aquí se usa que los multiplicadores, incluyendo el cero y los negativos, forman un ideal de $\mathbb Z$. Para $p^2>M$ resulta
$$
              v_p(B(S))=\max_r(k_r-1)_+.                             \tag{8}
$$

Si $S=S_0\sqcup S_1$ y $h$ es el indicador de $S_1$ en $S$, entonces
$$
 (F_{S_0},F_{S_1})\cap\mathbb Z=D(S,h)\mathbb Z                      \tag{9}
$$
en el anillo $\mathbb Z[X]$. En efecto, en una escritura $D=A_0F_{S_0}+A_1F_{S_1}$ el primer sumando es el numerador buscado. Recíprocamente, si $A$ interpola $Dh$, tanto $A$ como $D-A$ admiten la factorización correspondiente sobre los enteros. Esto vale aun con una parte vacía. Para el segundo dato de (1) las partes son las ventanas contiguas de las dos mitades. Para la paridad se separan pares e impares y el cambio entre $1_{2\mid x}$ y $(-1)^x$ conserva las valuaciones de los multiplicadores en todos los primos impares. Se pasa en una dirección por $h\mapsto 2h-1$, y en la otra por $h\mapsto (1+h)/2$.

### 3.1. El coste en una progresión

Sea $p$ impar, $p^2>M$, $L=L_r\ge1$. En el dominio de los índices escribo una clase como $c+pt$, $0\le t<L$, $1\le c\le p$. Sea $g=L-k_r$ el número de sitios ausentes. Para cualquiera de (1),
$$
 v_p(D(S,h))\ \ge\ (L-1-2g)_+.                                      \tag{10}
$$
Más generalmente, si $A\in\mathbb Q[X]$ y $A=Dh$ en $S$, $D>0$ entero, y $p^j A$ tiene coeficientes de denominador primo con $p$, entonces
$$
                      v_p(D)+j\ge L-1-2g                             \tag{11}
$$
para $j\ge0$. Escribo $R=v_p(D)+j$. Puedo suponer $R<L-1-2g$. En la expansión de $(p^j A)(c+pY)$ el coeficiente de $Y^i$ tiene valuación al menos $i$. Al reducir módulo $p^{R+1}$ solo cuentan los términos de grado $\le R$. En los $L-g>R$ índices presentes los valores son $0$ módulo $p^R$. Usando $R+1$ de ellos, la matriz de Vandermonde es invertible módulo $p$, pues $L\le p$. Se sigue que los coeficientes hasta grado $R$ son divisibles por $p^R$. Divido por $p^R$, reduzco módulo $p$ y quito el factor unidad de $D$. Queda un polinomio $Q$ sobre $\mathbb F_p$ de grado $\le R$ que representa los datos en esos índices.

Quedan al menos $L-1-2g$ parejas consecutivas con ambos extremos presentes. Para la paridad, $Q(Y)+Q(Y+1)$ se anula en sus comienzos. Es distinto de cero, pues $Q\ne0$ y el coeficiente dominante se duplica.

Para el escalón, cada mitad contiene por lo menos $\lfloor L/2\rfloor$ sitios de la clase completa. En efecto, si la primera contiene $k+1$ entonces $c+kp\le M/2$ y por ello $c+2kp\le M-c<M$. Así $L\ge 2k+1$. Si es la segunda la que contiene $k+1$, tras reflejar en $x\mapsto M+1-x$ se obtiene $c'+kp\le (M+1)/2$ y $c'+2kp\le M+1-c'\le M$ para el nuevo primer sitio $c'$. Esto da la misma cota. De aquí que $R<L-1-2g$ garantice un sitio presente en cada mitad. Por ello $Q$ no es constante y $Q(Y+1)-Q(Y)$ tiene grado exactamente $\deg Q-1$ porque $\deg Q<p$. Tiene al menos $L-2-2g$ raíces, descontando el único cambio de valor. En ambos casos se contradice $R<L-1-2g$. Esto prueba (11) y (10).

### 3.2. Exactitud para la unión óptima

Para $d>0$, por (8),
$$
 v_p(D(S,h))\le\max_r k_r-1\le K-g_p.
$$
Para $d=0$ la misma última cota es cero. Así el sumando positivo de (3) es al menos $g_p-1$. En una unión óptima, por (10) con $g=0$ en la clase elegida, el sumando es cero. Para $p=2$ con $M<p^2$ se tiene $K\le1$ y el sumando también es cero. Aplicando (2) se deduce (3), con el mínimo de (3) siempre $\le M f_M$.

El desfase de una unidad no es una errata. En $M=8$ y $p=3$, $S=\{1,4\}$, se tiene $K=2$. La clase larga de esos dos sitios carece del $7$. No hay clase completa. El multiplicador de la paridad vale $3$ porque el cociente incremental es $2/3$. De modo que el sumando de (3) vale cero aunque $g_3=1$.

## 4. Grado sobrante en la base de binomiales

Llamo $B_m(S)$ al multiplicador común mínimo para todos los datos con polinomios de grado $\le m$ que toman valores enteros en los enteros. Si $d\le m+1$ existe porque $B(S)$ sirve. Para $m\ge0$, $m<M$, $p^2>M$, defino
$$
 h_*=\max\{j\in\mathbb Z_{\ge0}:\ \sum_{r\bmod p}\max(k_r,j)\le m+1\}.
$$
Se tiene la fórmula
$$
        \boxed{\quad v_p(B_m(S))=(\max_r k_r-1-h_*)_+.\quad}           \tag{12}
$$
La reducción en el exponente depende de toda la distribución de las ocupaciones, aunque la última operación sea tomar el máximo.

**Prueba.** Basta resolver cada dato de un solo uno y los demás ceros. Los polinomios con valores enteros en $\mathbb Z$ son las combinaciones enteras de $\binom Xj$, por diferencias en cero. Podemos trabajar sobre $\mathbb Z_{(p)}$, el anillo de racionales con denominador primo con $p$. Pedir que todos los valores enteros del argumento den resultados en este anillo equivale a que los coeficientes en la base de binomiales pertenezcan al anillo. Una solución local se pasa a una solución sobre $\mathbb Z$ multiplicando por un entero no divisible por $p$. Por tanto la valuación mínima no cambia al localizar. En los datos de un solo uno los enteros posibles forman ideales. Se toma el mínimo común múltiplo de sus generadores porque al sumar las soluciones se cubren todos los datos.

Fijo $x\in S$, de resto $r_0$, y escribo $W(X)=F_{S\setminus\{x\}}(X)$. Para que un polinomio $A$ con valor no nulo en $x$ y nulo en los demás nodos tome valores en $\mathbb Z_{(p)}$, escribo
$$
               A=p^{-\alpha} W H,\qquad H\in\mathbb Z_{(p)}[X],
$$
con algún coeficiente de $H$ unidad y $\alpha\in\mathbb Z$. Se obtiene dividiendo por $W$ y sacando la potencia común de $p$. Puesto que $W$ es mónico, $WH$ tampoco se anula como polinomio módulo $p$. Como $j!$ tiene valuación $\lfloor j/p\rfloor$ para $0\le j\le m<p^2$, se deduce $\alpha\le\lfloor m/p\rfloor<p$.

Si $\alpha>0$, cada resto $r$ es raíz de multiplicidad al menos $\alpha$ de $\overline{WH}$ sobre $\mathbb F_p$. En efecto, en $(WH)(r+pY)$ bastan los términos de grado $<\alpha$ para calcular módulo $p^\alpha$. Los valores son cero módulo $p^\alpha$ en los índices $0,\ldots,\alpha-1$. Vandermonde da divisibilidad de los coeficientes por $p^\alpha$, luego en $(WH)(r+Y)$ los de grado $<\alpha$ son cero módulo $p$. También está la multiplicidad procedente de $W$. De aquí
$$
     \sum_r\max\{k_r-1_{r=r_0},\alpha\}\le m .                       \tag{13}
$$
La desigualdad se cumple también para $\alpha\le0$. Si $0\le j\le k_{r_0}-1$, el lado izquierdo de (13) con $j$ en lugar de $\alpha$ es $\sum_r\max(k_r,j)-1$. Por monotonía de (13) se tiene
$$
 \min\{\max(\alpha,0),k_{r_0}-1\}\le h_* .
$$
Como $v_p(W(x))=k_{r_0}-1$ y $A(x)$ pertenece al anillo, resulta
$v_p(A(x))\ge(k_{r_0}-1-h_*)_+$.

Para alcanzar esa valuación pongo $\alpha=\min(h_*,k_{r_0}-1)$. Por cada resto $r\ne r_0$ añado a $W$ exactamente $(\alpha-k_r)_+$ factores $X-r$, repitiendo el mismo si es necesario. El grado total está permitido por (13). El nuevo producto toma valores divisibles por $p^\alpha$ en todos los enteros, y en $x$ no ha ganado ningún factor $p$. Al dividir por $p^\alpha$ se consigue la igualdad. Esto prueba (12), con el conjunto vacío tratado directamente.

En particular
$$
 \left\lfloor\frac{m+1-d}{p}\right\rfloor\le h_*
                    \le\left\lfloor\frac{m+1}{p}\right\rfloor .       \tag{14}
$$
Para la cota inferior basta usar $\max(k_r,j)\le k_r+j$. La posible unidad de diferencia entre las partes enteras $\lfloor m/p\rfloor$ y $\lfloor(m+1)/p\rfloor$ no afecta a (12). En (11) se usará exactamente $\lfloor m/p\rfloor$.

## 5. Qué margen logarítmico sería suficiente

Para $d\le m+1$ y $p\in\mathcal P$ impar se deduce de (11), (12) y (14) que
$$
 \big(K-1-2g_p-\lfloor m/p\rfloor\big)_+
 \ \le\ v_p(D_m(S,h))\
 \le\ \big(K-g_p-\lfloor(m+1-d)/p\rfloor\big)_+.                      \tag{15}
$$
La primera desigualdad usa $j=\lfloor m/p\rfloor$ por los denominadores $i!$ de la base binomial. La última usa que el multiplicador común funciona para (1). Para $D(S,h)$ valen las dos cotas suprimiendo las partes enteras que llevan $m$ o $d$.

Pongo $m=\lfloor\lambda M\rfloor$ y $\mu=1-\lambda$. Para tratar los coeficientes enteros con la misma escritura uso $\mu=1$ y omito el término en $d/p$ de la próxima fórmula. Sea $D$ el multiplicador de la modalidad correspondiente. Como $0\le g_p\le K$,
$$
  \left(\mu \frac M p-2g_p\right)_+-2
 \ \le\ v_p(D)\
 \le\ \mu\frac M p-\mu g_p+\frac d p+1.                             \tag{16}
$$
En la última desigualdad se usa $(\mu u-g)_+\le \mu(u-g)$ para $0\le g\le u$, $0\le\mu\le1$.

Recordemos las estimaciones elementales, con constantes uniformes en subfranjas fijas de exponentes positivos,
$$
 \sum_{p\le x}\log p=O(x),\qquad \sum_{p\le x}\frac{\log p}p
       =\log x+O(1),\qquad \sum_{p\in\mathcal P}\frac1p
       =\log(b/a)+O_a(1/\log M).                                    \tag{17}
$$
Como en [B-336 §1.1](../umbral_filas/informe.md), para la primera se suman los logaritmos en las franjas diádicas usando $\binom{2k}k\le 4^k$. Para la segunda se cuenta $\log(\lfloor x\rfloor!)$ por primos. Quitar las potencias de orden al menos dos cuesta a lo sumo $x\sum_{j\ge2}\log j/(j(j-1))$ y eliminar las partes enteras en el primer orden cuesta $O(x)$ por la primera estimación. Se compara con la integral de $\log t$ y se divide por $x$. Para la tercera se suma por partes contra $1/\log x$. También $\pi(x)\ll x/\log x$ separando en $\sqrt x$.

Con $H=\log D_{\mathcal P}/(M\log M)$ y $\rho=d/M$, (5), (16) y (17) dan
$$
\begin{aligned}
 \frac{\log N(T)_{\mathcal P}}{M\log M}
             &\ge a(f_M-\rho),\\
 H&\le\mu(b-a)-\mu a(f_M-\rho)+(b-a)\rho+O(1/\log M),\\
 H&\ge\mu(b-a)-\frac{2b}{M}\sum_{p\in\mathcal P} g_p-O(1/\log M).
\end{aligned}                                                        \tag{18}
$$
Todas las cotas son uniformes en $S$. En la segunda se puede omitir $(b-a)\rho$ para coeficientes enteros.

Si (A) se cumple, tomo $0<\delta<\liminf f_M$. Para $M$ grandes, (18) con $\rho\le\epsilon$ da (B), (C) y (D) tomando $\epsilon$ menor que $\lambda$ y suficientemente pequeño en función de $a,b,\delta,\mu$. En el sentido contrario, cuando $\liminf f_M=0$ tomo una sucesión de uniones óptimas con $\rho=f_M\to0$. Entonces todos los $g_p$ son cero, $N(T)_{\mathcal P}=1$ y $H\to\mu(b-a)$. Esto contradice cualquiera de (B), (C) o (D), probando (4). De hecho para una unión de clases cualesquiera se tiene la cota inferior de (18) con suma cero, siempre que $D$ esté definido. Las mismas equivalencias se obtienen sustituyendo $D,D_m$ por los multiplicadores comunes $B,B_m$, pues las cotas superiores se demostraron para estos y las inferiores valen ya para una sola función.

### Del intervalo auxiliar al original

Para $1/(e-1)<a$ elijo $1/e<u<v<a/(1+a)$. Supongo (A) y tomo $\delta$ como antes. En un corte fijo $0<c\le 1/e$ para el #688 ordeno los primos de $n^c<p\le n$ en orden decreciente. Para $n^u<p\le n^v$, la clase elegida tiene $M=n/p+O(1)$ sitios $x_0+(i-1)p$, con $1\le i\le M$, $1\le x_0\le p$. Todo primo $M^a<q\le M^b$ es mayor que $p$ para $n$ grande, pues $a(1-v)>v$. Además $q\le n$. Una clase de resto $a_q$ actúa sobre estos índices en la clase $1+(a_q-x_0)p^{-1}$ módulo $q$. Por (A) al menos $\delta M$ de los sitios tenían ya un acierto. El umbral para $M$ es uniforme.

Contar los sitios previamente acertados en cada fila cobra una vez cada acierto salvo el primero en cada sitio. Usando (17),
$$
 \frac Wn\ge\delta\log(v/u)-o(1),\qquad
 \frac{\#\{\text{huecos}\}}n\ge1+\log c+\delta\log(v/u)-o(1).
$$
Aquí el error de redondeos en la capacidad de todas las clases es $O(\pi(n)/n)$. Por tanto se excluyen todos los cortes fijos $\exp(-1-\delta\log(v/u))<c\le1/e$ para $n$ grande según $c$. Aumentar un corte no crea una cobertura. Al tomar supremo y límite superior resulta
$$
          \limsup_n\varepsilon_n
             \le\exp(-1-\delta\log(v/u))<1/e .                       \tag{19}
$$
Es la parte directa del argumento de [B-336](../umbral_filas/informe.md). No requiere completar las clases que faltarían en otras filas.

## 6. El control incondicional y el salto que falta

Hay una identidad útil sin franja, uniforme sobre **todos** los subconjuntos,
$$
 N(T) B(S)\mid M!,\qquad 0\le \log\frac{M!}{N(T)B(S)}=O(M).          \tag{20}
$$
La divisibilidad se sigue de (7) porque $N(T)V_x\mid (M-1)!$ para todo $x\in S$, con $S=\varnothing$ tratado aparte. Para cada $p\le M$, aunque $p^2\le M$, se tiene $v_p(N(T))\ge g_p$, $v_p(B(S))\ge\max_r(k_r-1)_+$. La suma de los dos exponentes es al menos $\lfloor M/p\rfloor-1$, tomando una clase con el máximo $k_r$ en la segunda expresión y usando $k_r\ge\lfloor M/p\rfloor-g_p$ para algún resto. Basta ahora (17) y el mismo control de las potencias superiores usado allí.

### 6.1. El medio que ya se puede garantizar

Para cualquier sucesión con $|S|=o(M)$,
$$
 \log N(T)\ge(1/2-o(1))M\log M,\qquad
 \log B(S)\le(1/2+o(1))M\log M.                                    \tag{21}
$$
El control del segundo logaritmo para $p\le\sqrt M$ es incluso $o(M\log M)$. En efecto, sea $\rho=|S|/M$, $G(\theta)=\sum_{x\in I}(1_S(x)-\rho)e^{2\pi i x\theta}$. Por ortogonalidad y $G(0)=0$,
$$
 \sum_{p\le\sqrt M} p\sum_{r\bmod p}(k_r-\rho L_r)^2
    =\sum_{p\le\sqrt M}\sum_{h=1}^{p-1}|G(h/p)|^2
    \le(1+4\pi) M |S|.                                             \tag{22}
$$
Para la desigualdad, los centros $h/p$ están separados por $1/M$ en el círculo. En cada intervalo de longitud $1/M$ centrado allí acoto el valor central de $|G|^2$ por el promedio más la integral del valor absoluto de la derivada. Sumo en los intervalos disjuntos salvo extremos y aplico Cauchy. Parseval da $\|G\|_2^2\le |S|$ y $\|G'\|_2\le 2\pi M\|G\|_2$.

Por Cauchy con $\sum_{p\le\sqrt M}(\log p)^2/p\ll\log^2 M$ y (17),
$$
       \sum_{p\le\sqrt M}\max_r k_r\log p
                  \ll(\rho+\sqrt\rho)M\log M .
$$
En cada $V_x$ las potencias superiores a la primera aportan a $v_p(V_x)$ a lo sumo $\sum_{j\ge2}\lfloor M/p^j\rfloor$, aun maximizando por separado en $x$. El coste agregado es $O(M)$. Esto prueba la afirmación para los primos pequeños. En los grandes basta $v_p(B(S))\le\lfloor M/p\rfloor$, luego (17) da el segundo resultado de (21) y (20) el primero. El punto de ruptura de (22) es la separación, que para denominadores por encima de $\sqrt M$ puede ser menor que $1/M$. [B-339](../union_escalas/alcance.md) controla listas mucho más largas que un único resto en esos módulos.

Para grado $m=\lfloor\lambda M\rfloor$, $0<\lambda<1$, el mismo argumento da
$$
     \log B_m(S)\le \big((1-\lambda)/2+o(1)\big) M\log M
                    \qquad(|S|=o(M)).                               \tag{23}
$$
En los pequeños se usa $B_m(S)\mid B(S)$ y en los grandes se suma la parte superior de (16) para el multiplicador común, despreciando el término no positivo. Todo primo de los multiplicadores divide $(M-1)!$.

### 6.2. Una sola constante para polinomios casi completos

Sea
$$
 \gamma=\lim_{\epsilon\downarrow0}\liminf_{M\to\infty}
    \min_{|S|\le\epsilon M}
       \frac{\log N(I\setminus S)}{M\log M}.
$$
Existe entre $1/2$ y $1$ por monotonía, (6) y (21), que tiene error uniforme $O(\sqrt\epsilon+1/\log M)$. Se obtiene el criterio
$$
 \boxed{\quad \gamma>\frac1{e-1}
        \quad\Longrightarrow\quad\limsup_n\varepsilon_n<1/e.\quad}    \tag{24}
$$
En efecto, para $1/(e-1)<a<\gamma$ y $b=1$, si (A) fallase podría elegir $S$ de densidad decreciente, unión de las clases, en una sucesión. Por (5) todos los primos $>M^a$ hasta $M$ desaparecen del divisor fijo. En los demás, por (6) y (17), $\log N(T)\le aM\log M+O(M)$. Esto contradice la definición de $\gamma$. Basta aplicar (19). Por (20) se puede estudiar la misma constante mediante el máximo de $\log B(S)$ en conjuntos pequeños.

Para las dos funciones de (1) hay también un criterio suficiente que no usa la franja en el multiplicador. Si la cota superior para $\log D(S,h)/(M\log M)$ en sucesiones de densidad decreciente fuese uniformemente **menor** que $1-1/(e-1)$, se podría fijar $a>1/(e-1)$ con esa cota aún menor que $1-a$. Las uniones óptimas de densidad decreciente contradirían (18) con $b=1$. Para $D_m(S,h)$ el umbral correspondiente es $(1-\lambda)(1-1/(e-1))$.

Las cuentas incondicionales llegan a $1/2$ para el mínimo en (24). El umbral suficiente es $1/(e-1)=0.5819767\ldots$. Aquí la diferencia es de primer orden. Esos dos números corresponden al tamaño del divisor fijo en escala $M\log M$. No determinan qué fracción del #688 se ha resuelto.

## 7. Tres fallos que se pueden aislar

**Una combinación entera de dos ventanas.** Para el escalón, (9) muestra que todos los enteros obtenidos por combinación de los polinomios de las dos mitades son múltiplos de $D(S,h)$. En una unión de clases completas de $\mathcal P$, incluso mirando solo los factores lineales a un lado de la mitad se ve divisibilidad en la clase. El cálculo por diferencias fuerza en la constante de la combinación **la longitud completa menos uno**, por (10), sin perder un factor dos. Aumentar el grado sin permitir denominadores no ayuda. Permitir valores enteros en lugar de coeficientes enteros rebaja el coste logarítmico de la franja en una proporción $\lambda+o(1)$ en una hipotética sucesión de uniones de densidad decreciente. Queda el factor $1-\lambda$ para cada $\lambda$ fijo.

**Control por un solo nodo.** Cada $V_x\le M^{d-1}$ es pequeño cuando $d=o(M)$. No se puede sustituir el mínimo común múltiplo por el máximo. Por ejemplo, sea $M=N^2$, $S=[1,N]\cup\{N,2N,\ldots,N^2\}$. Cada distancia entre $1$ y $M-1$ se produce escribiendo $z=jN-r$ con $1\le r\le N$, $1\le j\le N$. Por tanto $B(S)$ es múltiplo del mínimo común múltiplo de $1,\ldots,M-1$, cuyo logaritmo es $\gg M$. En efecto, cada $\binom{M-1}k$ divide a ese mínimo común múltiplo, pues cada potencia de primo hasta $M-1$ aporta a lo sumo uno al exponente de su primo en el binomial. El máximo de los binomiales es al menos $2^{M-1}/M$. En cambio $\log V_x=O(\sqrt M\log M)$. El ejemplo separa las afirmaciones, pero el tamaño probado para este mínimo común múltiplo sigue siendo inferior a la escala $M\log M$ que nos interesa.

**No basta la clase más grande para el grado sobrante.** Tómese $M=23$, $p=5$, $m=9$, $d=8$. Las distribuciones $(4,1,1,1,1)$ y $(4,4,0,0,0)$, en el orden de los primeros representantes $1,\ldots,5$, se realizan tomando los primeros nodos de cada clase. Para la primera distribución $\sum_r\max(k_r,1)=8$ y para la segunda da $11$. En ambas $\sum_r\max(k_r,2)>10$. En (12) esto da $h_*=1$ y $0$ respectivamente, luego exponentes $2$ y $3$ para el mismo máximo $4$. Descontar siempre $\lfloor m/p\rfloor$ del coste (8) sería ya falso en la segunda.

## 8. Comprobaciones, atribución y siguiente ensayo

La terminología de divisor fijo y la relación con los factoriales generalizados están recogidas en [Prasad, Rajkumar y Reddy, *A Survey on Fixed Divisors*, Confluentes Math. 11 (2019), §2](https://doi.org/10.5802/cml.54). Se consultaron en concreto los teoremas 2.1 y 2.2 y la definición antes de 2.6. PDF consultado el 28 de diciembre, SHA-256 6616a210c683f0c1f42a67762f363fb655933d193d672ec23f931608ff7703b2. En la notación de esa definición, para $d\ge1$ el ideal de enteros que despejan los denominadores de los polinomios de grado $\le d-1$ con valores enteros sobre $S$ es $B(S)\mathbb Z$. En efecto, interpolar en $S$ es único en ese grado y se aplica §3. La prueba de (2)–(24) es autocontenida. No se presupone prioridad bibliográfica.

El [control](verificar.py) usa aritmética entera. Para $1\le M\le8$ incluye los conjuntos vacío y completo, todas las clases de los primos $\sqrt M<p\le M$, ambos datos de (1) y todos los grados admisibles por debajo de $M$. Aparte de (6) y (7) usa una vía independiente para (8), (10) y (12)–(15).

* Construye la matriz de evaluación de monomios o de los binomiales. Trabaja módulo $p^u$, $u=1+v_p((M-1)!)$. Los exponentes de los multiplicadores no llegan a $u$ por Lagrange.
* Elige como pivote una entrada de valuación mínima y elimina su columna por operaciones de filas. El resto de su fila se puede anular por operaciones de columnas. Esas últimas operaciones no cambian los dos segundos miembros, a los que se aplican las primeras. En la forma diagonal se obtiene el coste común como el mayor exponente de un pivote y el individual descontando el de cada término del segundo miembro. El cálculo modular da el coste exacto porque el subgrupo de valores alcanzables sobre $\mathbb Z_{(p)}$ contiene $p^{u-1}$ veces el módulo de todos los datos. Siempre se puede levantar un error divisible por $p^u$.
* Para (2) y (3) calcula literalmente el mínimo por elección de clases, también sobre subfamilias no contiguas. Los ejemplos de §7 contrastan las extrapolaciones. En el primer pase se aplicó por error la prueba de (10) al primo par. En $M=3$, $S=\{1,3\}$, los signos son constantes, con coste cero módulo $2$ en vez de uno. Se mantuvo el caso como control de la hipótesis de imparidad.

Las salidas de autor son las siguientes, iguales en el modo normal y con la opción de optimización. Se cuentan conjuntos, parejas conjunto y primo, ensayos de grados, ensayos de grado con coste común positivo y familias de primos. Las dos últimas cifras del primer renglón son los exponentes para los dos perfiles del ejemplo.
~~~text
CONTROL_OK 510 1380 6386 829 33 [2, 3]
VIOLATION: exponente, denominador común, datos fijos
~~~
Las ejecuciones positivas dan código cero y las negativas con la opción de autocontraste, diez. Las negativas introducen tres errores en los resultados de la matriz. Se reprodujeron los controles de los dos antecedentes con el registro del proyecto, en ambos casos con coincidencia de la salida positiva y detección de la negativa.
~~~sh
python3 research/comprobar.py --kit umbral_filas
python3 research/comprobar.py --kit union_escalas
dir=research/packets/denominadores_intervalos
for opt in '' -O
do
  python3 $opt "$dir/verificar.py"
  python3 $opt "$dir/verificar.py" --self-test || test "$?" -eq 10
done
python3 tools/verification/packet_gate.py check --packet-dir "$dir" --allow-no-receipt --strict-warnings
git diff --cached --check
python3 tools/check_public.py
~~~

**Primer paso siguiente.** En (6) se puede estudiar la sucesión de todos los divisores de diferencias de un producto con $M-o(M)$ raíces enteras distintas de $[1,M]$. Para un ensayo que discrimine frente a (22), fijaría un único $\lambda$ y el dato de paridad. Buscaría una extensión en la base binomial usando simultáneamente las restricciones funcionales $h(x+1)=-h(x)$ y la libertad de escoger valores fuera de $S$. La meta en (D) sería ahorrar una fracción fija del coste logarítmico de la franja. Una extensión que reproduzca la multiplicidad mínima de cada clase por separado solo justificaría (15). Otra posibilidad es una minoración directa de $\gamma$ en (24). Queda sin demostrar cualquier mejora general de $1/e$.

Huellas SHA-256 de las fuentes de los dos paquetes previos y del control.
~~~text
acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756  research/packets/umbral_filas/informe.md
da8092bc68112237c3491c71073de6ec606d1faa36501ce6d869bd79b1356d22  research/packets/umbral_filas/alcance.md
9b32d61182e53175648eddafa9f5519bf52704c7b187b46a3a6fd787876e2692  research/packets/umbral_filas/verificar.py
6c00c92c8e8e6194e138cc21bebaad9b42820737284b073b987e51e3225f31f7  research/packets/union_escalas/informe.md
e5b2446dd6d41dbff2722825c63565f435c0a1570c078221c6379202fd5287c5  research/packets/union_escalas/alcance.md
6b7d434d2df8a91f020c94b71761074618a45455a1df0b76ae275b21d381e793  research/packets/union_escalas/verificar.py
2bb8a669247e71b851d1bc43d952b2ae706c59f7d5981254dd4ed7bef6ecf7e0  research/packets/denominadores_intervalos/verificar.py
~~~
