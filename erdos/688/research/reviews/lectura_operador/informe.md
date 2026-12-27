# B-266 · Dictamen sobre el máximo por primo y las sumas en dos filas

Codex, revisión independiente `lectura_operador`, 27 de diciembre de 2026 UTC. Lote 129, base `83f0ce3c27a8817d7c7b9c239967008ca673559e`, copia `8e3fe432e9fea9422fe2568a41b77fff2c0b4555`, versiones 90/13/166. La copia añade la reserva. No hay remoto.

**Dictamen favorable como prueba escrita.** Reconstruí (1)–(20) del [informe del orquestador](../../packets/operador_filas/informe.md) sobre las clases auténticas. Para las marcas arbitrarias de (3)–(5) se requiere $w\to0$. Cada marca es una sola función de la posición, elegida antes de variar las filas. Los objetivos y residuos sí se maximizan por separado en cada sumando. La excepción de (6) se mide por $1/(pq)$, y dentro de cada pareja el conjunto de sitios descartados puede depender del objetivo. Todo esto concuerda con el enunciado. Ninguna de las dos preguntas del #688 se resuelve. Los anexos A y B son deducciones adicionales del revisor, separadas de este dictamen.

**Ensayo y falsación.** Intenté suprimir las frecuencias de denominador propio en (9), cambiar de rama del espectro en el término mixto de Parseval y transportar un multiplicador arbitrario de la progresión al intervalo completo. Los tres cambios pueden fallar. Explico por qué se evitan en la prueba. El criterio de cierre era justificar el paso de (11) a los supremos de (3)–(5) y el mínimo de (6), o localizar el primer error y la afirmación que sobreviviera.

## 1. Selección de una clase y relación con el corte

En $I=\{1,\ldots,n\}$, $E=n^{-1}\sum_I$, tomo una clase $a_p$ por primo de $(n^u,n^v]$ con $1/e<u<v<1/2$ fijos. Uso $I_p$ para el indicador de la clase y $L_p$ para su soporte en $I$. Sigo escribiendo $s=\sum 1/p$, $D=\sum I_p$, $U=1_{D>0}$, $g=D-U$, $w=Eg$, $\rho=n^{2v-1}+n^{-u}$. Las sumas en parejas distintas cuentan los dos órdenes.

Para mantener las masas con el error apropiado, la valoración de $\binom{2j}{j}\le 4^j$ acota $\sum_{j<d\le2j}\Lambda(d)$ por $2j\log 2$ para $j$ entero, donde $\Lambda(p^k)=\log p$ y vale cero fuera de las potencias primas. Sumando por potencias de dos da $\sum_{d\le X}\Lambda(d)=O(X)$. En $\log(\lfloor X\rfloor!)=\sum_{d\le X}\Lambda(d)\lfloor X/d\rfloor$, los redondeos y las potencias de orden $\ge2$ cuestan $O(X)$ por la cota anterior y la convergencia de $\sum_{j\ge2}\log(j)/(j(j-1))$. Por comparación integral, $\sum_{p\le X}(\log p)/p=\log X+O(1)$. Por partes se obtiene masa $\log(v/u)+O(1/\log n)$, también uniformemente si los exponentes se mantienen en un compacto de $(0,1]$. Separando en $\sqrt n$ se obtiene $\pi(n)\ll n/\log n$.

El resto chino da $ED=s+O(n^{v-1})$, $ED(D-1)=s^2+O(\rho)$, con $\sum p^{-2}\le s n^{-u}$ por la diagonal omitida. Estas cuentas valen para cualquier subfamilia conservando su masa exacta. Para $f\ge0$, el máximo en cada primo de $(p/n)\sum_{x\in L_p} f(x)$ se obtiene independientemente. Sumando los máximos con coeficiente $1/p$ queda $\mathcal L(f)=\max EDf$. En las clases elegidas hay por lo menos
$$
 n/p-1-\sum_{q\ne p}(n/(pq)+1)\ge (n/p)(1-s-O(n^{2v-1}))
$$
sitios propios en cada fila. Son disjuntos y en ellos $Mf$ domina el valor de esa clase. Esto prueba (1).

Como $g^2+g=D(D-1)$, si $Ef^2=1$ y la elección alcanza el máximo,
$$
 \|g-sf\|_2^2+w-2sEUf
 =ED(D-1)+s^2-2s\mathcal L(f).
$$
Queda (2). El término $EUf$ tiende a cero si $Ef=o(1)$, en particular por Cauchy con soporte de densidad nula. Hay casi igualdad $\mathcal L(f)=s+o(1)$ solo si $w\to0$ y $\|g-sf\|_2\to0$. A la inversa, con $w\to0$ se tiene $\|g\|_2=s+o(1)$, $\Pr(g>0)\le w$ y $EDg=ED(D-1)$. Probar las mismas clases en $f=g/\|g\|_2$ y aplicar la cota superior da la casi igualdad. El mismo argumento funciona en subfamilias de masa separada de cero.

Una sucesión de coberturas a cortes $c_n\to1/e$ tendría capacidad normalizada $\le\log(1/c_n)+o(1)$, de modo que el exceso total normalizado tendería a cero. La franja fija está disponible eventualmente y su exceso es menor o igual. Si el límite superior de los supremos fuera $1/e$, bastaría escoger en una subsucesión exponentes admisibles a distancia decreciente del supremo. Por ello una separación fija del extremo de $\mathcal L$ en ese régimen daría mejora estricta. También bastaría $EMf=o(1)$ por $s\to\log(v/u)\in(0,1)$. En (1) el máximo puntual y la suma de máximos de clase son cantidades distintas.

## 2. El recorte y la entrada de B-253

Desde ahora $v<3/8$, $h=3v-1$, $m=1-2v<u$, $h/2<\gamma<m/4$, $T=n^\gamma$. El intervalo para $\gamma$ existe exactamente cuando $8v<3$. Se separa la banda en $A,B$ disjuntas, con $s_A,s_B\ge c_0>0$ fijo, permitiendo elegirlas después de las clases. El exceso $w$ se calcula en toda la banda. En particular las constantes de los errores pueden depender de $c_0,u,v,\gamma$.

Revisé el [resultado finito de B-253, §§1–6](../../packets/copias_filas/informe.md), el [alcance](../../packets/copias_filas/alcance.md) y la [reconstrucción de las copias](../lectura_copias/informe.md). Para $P\ge2$, $n<P^3$, $s'$ primos de $(P,2P]$ y $K=\lceil n/P^2\rceil$, su (1) admite cualquier $s'$. La restricción $s'\le K^2$ corresponde al recorte distinto de su (2). Detallo mi contraste del argumento usado.

* Cada pareja no ordenada da una base $(M,z)$ con $M=pq$, $1\le z\le M$ y sitios $z+tM$, $0\le t<K$. Se eligen $\min(D_P-2,2K)$ terceros primos en cada visita. Ninguno se repite en la fila porque $pqr>n$. El total de marcas es la mitad de la suma de B-253 (1).
* Con $B_0=\sqrt{s'K}$, para $K\ge s'$ o $B_0<5$ basta la cota $(s')^3$ para esa suma. En el resto $K<B_0<s'\le P$. Cada fila con más de $23B_0$ marcas da $K$ copias $(M,z+jM)$ de coordenadas $\le P^5$. Para un primo marcado $r$, las copias están en $Y=a_r-(t-j)X\pmod r$, con $2K-1$ pendientes posibles. Si $J=\binom{l+2}2$, $l=\lfloor B_0/5\rfloor$, y un determinante de evaluación de esos $J$ monomios no fuera cero, el logaritmo en base $P$ de su valor absoluto dividido por $J$ sería $\le5l+4$. El rango sobre cada recta es $\le l+1$. Al extraer un factor $r$ por fila dependiente módulo $r$ y sumar los defectos se obtiene una cota inferior $>23B_0-4B_0^2/(l+2)>3B_0$. Contradicción. Hay una relación $G$ de grado $\le l$.
* El máximo común divisor de $G(X,Y+jX)$, $0\le j<K$, se anula en las bases salvo $\le l^2$ excepciones. En efecto, al dividir por él quedan cocientes sin factor común. Una combinación racional evita todos los factores del primero y Bézout da la cota. Para ese uso, la [prueba de B-241 §3.1](../../packets/curvatura/informe.md) separa las abscisas por una cizalla y fija los términos líderes de dos polinomios coprimos. El determinante de Sylvester es no nulo por coprimalidad, se anula en las abscisas comunes y su grado es a lo sumo el producto de los grados al sumar las cotas por columna y restar la suma de índices de fila. Un primer cociente constante ya excluye las excepciones. Los factores verticales cuestan otras $\le l$ bases por la distinción de los productos.
* Para $T_0^a G=G(X,Y+aX)$, las órbitas de factores no verticales son libres hasta escalares por los dos términos superiores en $Y$ en característica cero. Si $T_0^b f$ divide el **máximo común divisor**, todos los índices $b-K+1,\ldots,b$ aparecen en $G$. No se requiere esto de un factor aislado de $G$. Seleccionar en cada órbita la clase menos poblada módulo $K$ da grado $d\le l/K$ y, para cada fila conservada, una copia $j=b-c$ que anula el producto de factores elegidos. Solo se conserva una copia por fila.
* Si queda alguna fila entonces $d\ge1$. El rango $r_0$ de evaluación en grado $2d$ con $J'=\binom{2d+2}2$ columnas cumple $r_0/(J'-r_0)\le3d/(d+2)$ por los múltiplos de la relación. Hay menos imágenes que vectores de coeficientes enteros entre cero y $N=\lfloor P^{48d}\rfloor$, pues en las filas independientes hay a lo sumo $((N+1)P^{16d})^{r_0}<(N+1)^{J'}$ imágenes. La diferencia da un polinomio de altura $\le P^{48d}$ y grado $\le2d$. Su parte superior en $(1,-\tau)$ tiene a lo sumo $2d$ ceros enteros, cada uno con $\le2K$ marcas por fila. Los demás valores para $|\tau|<K$ tienen módulo $\le P^{52d}$, con $\le52d$ posibles divisores primos mayores que $P$. En total los dos tipos excepcionales cuestan $\le108dK<23B_0$ por fila.
* Para cada etiqueta regular $(r,\tau)$ hay a lo sumo $2d$ raíces y por cada raíz a lo sumo $s'/2$ parejas. Fijado un extremo, el otro queda determinado módulo $r$ en un intervalo de longitud $P<r$. Cuestan $\le2(s')^2l$ marcas en total. Las bases descartadas cuestan $\le(l^2+l)s'\le2(s')^2B_0/25$. Sumando $23B_0\binom{s'}2$ y duplicando se obtiene la constante 24.

En B-266 se usan $J_0=O(\log n)$ bloques con $n^u\le P\le n^v$, pudiendo cortar el último. Se tiene $n<P^3$, $n^m\le K\le 2n/P^2$ y
$$
 E D_P(D_P-1)\min((D_P-2)_+,2K)
 \ll P^2\sqrt{n/P}/n\le n^{h/2}.
$$
Donde $D>T$ se escoge un bloque máximo. En él $D_P>T/J_0\to\infty$, $D^2\le J_0^2D_P^2$ y el mínimo es $\gg T/J_0$. La suma sobre los posibles máximos cuesta $O(J_0^4 n^{h/2-\gamma})=o(1)$. Esto da la cola de (7) aun sin hipótesis de pérdida. Las otras partes se siguen del resto chino y $D1_{H}\le2g$ para $H=\{D\ge2\}$.

Con $f_0=D_B/s_B$, $\nu=D_A D_B/(s_A s_B)$ y $f_*=(D_B-1)_+1_{D\le T}/s_B$, la cola cuesta $o(1)$ en $E\nu$ y en $Ef_0^2$. Además $E D_A1_{D_B>0}\le2w$. Cuando $w\to0$, $ED_A f_*=s_A+o(1)$, $\|f_*\|_2=1+o(1)$ y su soporte tiene a lo sumo $nw$ sitios, por el recuento en $B$ y $w_B\le w$. Así se obtiene el testigo de la casi igualdad en $A$.

## 3. Todas las frecuencias y las dos normalizaciones de (11)

Escribo $e(x)=\exp(2\pi i x)$. Si $J$ tiene $L$ enteros consecutivos, $S(\xi)=\sum_{t\in J}e(\xi t)$ cumple $|S(\xi)|\le\min(L,1/(2\|\xi\|))$, con el valor $L$ en los enteros. Al expandir la clase de residuo $z$ menos su media para el módulo $d$ se obtiene
$$
 \frac1d\sum_{j=1}^{d-1} e(-jz/d)S(\alpha+j/d).
$$
Para fracciones reducidas de denominadores en $(Q,2Q]$ la separación circular es $\ge1/(4Q^2)$. Tras ordenar por distancia a $-\alpha$, el término de rango $i\ge2$ dista al menos $(i-1)/(8Q^2)$. Con los pesos $1/d$, el bloque cuesta $O(L/Q+Q\log(2Q))$. El cálculo vale con el máximo en $z$ por módulo. Sumar bloques da (8) para primos y $O((Ln^{-2u}+n^{2v})\log(2n))$ para la parte primitiva de los productos. Cada producto distinto tiene a lo sumo dos órdenes.

Para $d=pq$ quedan las fracciones $j/p$ y $j/q$ no nulas. Las primeras tienen coeficiente de módulo $(1/p)(1/q)$. La suma en $q$ cuesta $O(1)$ por la masa total. Aplicando (8) a la suma de módulos de caracteres de denominador $p$ y repitiendo con $p,q$ intercambiados se obtiene (9). Sirve para subfamilias, para $A\times B$ y con un residuo diferente en cada orden. La frecuencia $\alpha$ debe ser común al sumar esos errores.

**Por qué importan los denominadores propios.** Para $L=\prod_{r\in A} r$, intervalo de esa longitud y $\alpha=1/p$ con $p\in A$ fijo, la discrepancia en cada $pq$ tiene módulo $L/(pq)$. En la expansión solo sobrevive la frecuencia de denominador $p$ opuesta a $\alpha$. El total es $\gg L n^{-v}$. La masa $s_A\ge c_0$ implica $|A|\ge c_0 n^u$, de modo que $L$ supera toda potencia fija. Puesto que $2u>v$, sería falsa la cota de la sola parte primitiva para todos los $L$. En el uso con $L=O(n)$ el sumando $n^{2v}$ puede ocultar esta diferencia.

Para una marca común $|\phi_i|\le1$, pongo $F_i=f_0\phi_i$, $G_i=\nu 1_{D\le T}\phi_i$ y
$$
 U_{i,p}(\theta)=\frac pn\sum_{x\in L_p}F_i(x)e(-\theta x),\qquad
 V_i(\theta)=\frac1n\sum_{x\in I}G_i(x)e(-\theta x).
$$
Se permiten marcas complejas, distintas entre factores. Para $F_i=f_*$ sirve $\phi_i=1_{D\le T}(D_B-1)_+/\max(1,D_B)$. Las masas absolutas están acotadas. En la fila, $x=a_p+pt$ con $1\le a_p\le p$ y $L=n/p+O(1)$ índices consecutivos. Cada $q\in B$ induce una clase de $t$ por coprimalidad. Usando (8) en la fila frente a la fase $p\theta$ y (9) en el intervalo para las parejas mixtas, los coeficientes normalizados de $f_0-1$ en índices y $\nu-1$ en posiciones son de módulo $\le\Delta=C n^{-m}\log(2n)$. Aquí se usa $n^{-u}+p n^{v-1}\le 2n^{-m}$. La aplicación es elemental, como en [ronda 5 §2](../../../concentracion/ronda5/triples.md) y en la parte lineal de [B-146 §§5–6](../../packets/medidafilas/informe.md).

La cota $|G_i|^2\ll T^2\nu$ da (10) global. En la fila la diagonal de $D_B^2$ aporta $O(1)$ tras multiplicar por $p/n$. Cada pareja distinta de $B$ tiene a lo sumo una visita conjunta por $3u>1$. Así la parte restante cuesta $O(pn^{2v-1})=O(n^h)$. La desigualdad $h<2\gamma$ deja un presupuesto común $O(n^{2\gamma})$.

En cualquiera de los dos intervalos de $L$ índices normalizo primero por $1/L$. Si $|V|\le\mu$ con $\mu=f_0$ o $\nu$ según el caso, el vector $V/\sqrt\mu$, cero donde $\mu=0$, tiene norma cuadrática al cuadrado $\le2$. Los vectores $\sqrt\mu\,e((j+\xi)t/L)$, $0\le j<L$, tienen productos escalares no diagonales de módulo $\le\Delta$ porque se cancela $\xi$ y el peso uno da cero. Al alinear en la suma los $N$ coeficientes de módulo $\ge\lambda$ y usar Cauchy se obtiene $N^2\lambda^2\le4N+2\Delta N^2$. Para $\lambda\ge2\sqrt\Delta$ se deduce $N\le8/\lambda^2$. La suma diádica de potencias $r>2$ en esa zona es $O_r(1)$. Fuera, Parseval en la malla desplazada da coste
$$
 O_r(\Delta^{(r-2)/2}n^{2\gamma})=o(1)
 \qquad(2+4\gamma/m<r<3).
$$
Integrar la suma en $0\le\xi<1$ da $L$ veces la integral en el círculo. En la fila, la fase constante desaparece en módulo, $\theta\mapsto p\theta$ conserva la medida y $(p/n)L=1+O(p/n)$. De ahí los factores $n$ y $n/p$ de (11).

En particular $n\int |V_i|^k=O(1)$ para $k=3,4$ por la masa. Al tomar $F_i=f_0$ la distancia uniforme de $V_i$ a $\widehat{1_I}$ es $o(1)$ por (7),(9). Para $F_i=f_*$ se añade un coste $O(w)$ por $ED_A1_{D_B>0}$. Esa distancia elevada a $k-r$, junto con (11), da $n\int |V_i-\widehat{1_I}|^k=o(1)$ cuando procede. Hölder y telescopado justifican la sustitución en los recuentos globales de tres o cuatro factores, uniformemente en el entero objetivo.

## 4. Las dos comparaciones de fase y la entrada de B-152

En [B-152 (1)](../../packets/estructura_filas/informe.md) se toma una marca compleja común $|F|\le1$ y se compara
$$
 M_p(\beta)=E I_p D_B F e(-\beta t_p),\qquad
 M(\alpha)=E D_A D_B F e(-\alpha x).
$$
El error entre $|M_p(\beta)|$ y $(ps_A)^{-1}\max_{p\alpha=\beta}|M(\alpha)|$, maximizado en $\beta$ y sumado en $p$, es $O(\sqrt w+n^{-\eta})$. Se permiten subfamilias disjuntas en una banda fija bajo la raíz, $A$ no vacía. El [alcance sobre arcos](../../packets/estructura_filas/alcance.md) destaca una consecuencia. Aquí se necesita el teorema de frecuencias reales de §§1–5, también reconstruido en el [dictamen sobre B-152](../estructura_filas/informe.md).

**Contraste del levantamiento.** Rehice los pasos que permiten maximizar en cada fila. Escribo $a=m/16$, $k=\lceil v/a\rceil+2$, $\sigma=m/(128k)$, $R=n^\sigma$, $\eta=\sigma/2$. Para una lista arbitraria $\beta_p$, las diferencias de levantamientos en dos primos recorren una traslación de la malla de paso $1/(pq)$ sin repeticiones. Hay una sola pareja a distancia $\le R/n$ si $\|q\beta_p-p\beta_q\|\le Rpq/n$, pues $2Rpq<n$.

1. De aristas dirigidas de masa $\ge n^{-\sigma}$ se obtiene un bloque de filas de masa $\ell\gg n^{-\sigma}/\log n$ y grado medio $\gg n^{-\sigma}$, eliminando los bloques de grado medio menor que $n^{-\sigma}/(2s_A)$. En $k$ muestras de pesos $1/(p\ell)$ la masa esperada de vecinos comunes es $\gg n^{-k\sigma}$ por convexidad. Para $U_0=\lfloor n^a\rfloor$, las $M_0=U_0^{k-1}\gg P$ sumas de los primeros $k-1$ primos con coeficientes en $[0,U_0)$ módulo el último tienen $O_k(P^kM_0+P^{k-1}M_0^2)$ colisiones entre todas las tuplas del bloque $(P,2P]$. Una diferencia no nula es invertible módulo $p_k$ y fija una coordenada salvo $O(1)$ opciones. Por Cauchy, imágenes de tamaño menor que $Pn^{-a}$ y tuplas repetidas cuestan probabilidad $O_k(n^{-a}\ell^{-k})=o(n^{-k\sigma})$. Para una tupla buena que conserva la masa, el conjunto de diferencias de la imagen genera el grupo. En un camino mínimo sus vértices pares dan trasladados disjuntos de la imagen. Se necesitan $O(n^a)$ pasos. Corrigiendo con el último primo, se representa cada $0\le y<p_k$ como $h_y\cdot\mathbf p=y$ en enteros, con $|h_y|_\infty\ll_k H_0=O_k(n^{2a})$, $H_0=\lceil n^{2a}\rceil$.
2. En un bloque $(Q,2Q]$ hay $\ge Q n^{-2k\sigma}$ vecinos comunes. Para toda relación $h\cdot\mathbf p=0$ de tamaño $O_k(H_0)$ se tiene $\|q(h\cdot\boldsymbol\beta)\|\le E_0=C_kH_0 RPQ/n\le n^{-m/2}$ en esos vecinos. Pongo $\xi=h\cdot\boldsymbol\beta$. Dos de ellos dan $d\ll n^{2k\sigma}$ y $d\xi=b+\omega$, $|\omega|\le2E_0$. Para $\omega\ne0$, recorrer las clases módulo $d$ con paso real $\omega$ da a lo sumo $O(d+Q|\omega|+QE_0+dE_0/|\omega|)$ éxitos. Los tres primeros términos son despreciables. De ahí $|\omega|\ll dE_0n^{2k\sigma}/Q$, también si es cero. En cada éxito $\|qb/d\|<1/d$, por lo que $d\mid b$ al ser $q>d$ primo. Ya sin vuelta al círculo se obtiene $\|\xi\|\le E_0/Q=:\delta_0$.
3. Para un representante $b_k$ de $\beta_{p_k}$, el defecto aditivo de $h_y\cdot\boldsymbol\beta-yb_k/p_k$ en $\mathbb Z/p_k$ es $\le\delta_0$ en módulo tomando representantes centrados. La relación incluye el acarreo del último primo. La identidad de cociclo es exacta pues $4\delta_0<1$. Promediarla en la tercera variable permite restar una función de módulo $\le\delta_0$ y obtener un carácter $jy/p_k$. Para $\theta=(b_k+j)/p_k$, aplicar las relaciones a $tp_i$ con $1\le t\le H_0$ da $\|t(\beta_{p_i}-p_i\theta)\|\le2\delta_0$. Los representantes consecutivos no saltan un entero y esto ahorra $H_0$, dando $O_k(RP/n)$ para $t=1$. En **cada** vecino común $q$, se tiene $\|p_i(\beta_q-q\theta)\|\ll_k RPq/n$. Los $h_y$ y los múltiplos consecutivos hasta $p_k-1$ dan $\|\beta_q-q\theta\|\ll_k H_0 Rq/n$. Como $H_0 RPq/n=o(1)$, la cota con $i=k$ quita el factor $H_0$. Se obtienen ramas a distancia $O_k(R/n)$ de $\theta$. La separación de la malla obliga a que sean las usadas por esas aristas.
4. Salvo masa $O(n^{-\sigma})$ en aristas, cada extremo tiene ramas vecinas de masa $\ge n^{-2k\sigma}$ a radio $r_0=n^{-1+2\sigma}$, por el punto anterior aplicado a las infracciones. Dos centros separados más de $4r_0$ comparten como mucho un primo por la separación $n^{-2v}$ de fracciones de primos distintos. Por inclusión y exclusión hasta pares, bastan $O(n^{2k\sigma})$ centros. Para $M_b=E D_A b e(-\theta x)$ con $E|b|^2\le1$, se añaden $O(n^{2\sigma})$ centros a radio $r_1=n^{-1+4\sigma}$ para $|M_b|\ge n^{-\sigma}$. En efecto (8),(9) para $D_A^2$ y la suma geométrica acotan los productos de Gram fuera de la diagonal por $O(n^{-4\sigma})$ para frecuencias separadas por $r_1$. Así $J n^{-2\sigma}\ll1+Jn^{-4\sigma}$ si hay $J$ centros separados. En la lista conjunta dos ramas distintas de un mismo primo cerca de dos centros exigen una diferencia próxima a una fracción de ese primo. Solo cabe un primo por par de centros pues $20r_1<n^{-2v}$. Se descartan filas de masa $O(n^{4k\sigma-u})$ y se elige la rama única próxima si existe.
5. Con esas ramas $\alpha_p$, $h_p=c_p e(-\alpha_p x)$, $|c_p|\le1$, $h_*=\sum h_p/(ps_A)$, la diagonal de $E1_H|\sum I_p(h_p-h_*)|^2$ es $O(w)$. Fuera de la diagonal se puede quitar $1_H$. En $h_p\overline{h_q}$, una traslación no nula por $j/(pq)$ dentro de $R/n$ exigiría otra pareja de ramas compatibles. Salvo la masa excepcional, el error de sustituir $I_pI_q$ por $1/(pq)$ es $O(1/(pqR)+\log(2n)/n)$ por expansión de la clase. En $h_p\overline{h_*}$, después de abrir la media en $j$, (8) quita $I_q$ en la fila de $p$ para cada $p,j$ fijo. La sustitución de $I_p$ restante usa que una traslación no nula de paso $1/p$ también pertenece a la malla de $pj$ si $j\ne p$. Las excepciones cuestan $O(n^{-\sigma})$ por el peso $(s_A-1/p)/(pjs_A)\le1/(pj)$. Para $j=p$ la fase es cero. El conjugado se trata invirtiendo el orden, y $|h_*|^2$ usa (9) por suma de módulos de coeficientes $\le1$. El principal conjunto es no positivo al quitar la diagonal centrada. Queda $O(w+n^{-\sigma})$ para el segundo momento. Cauchy contra $b=1_{D_A>0}D_B\phi_i$ de norma acotada, dividido previamente por una constante en la construcción del espectro, da la comparación alineando los $c_p$. En cada fila el módulo absorbe la fase del representante. La lista del espectro controla el cambio al máximo entre las ramas, y las filas excepcionales cuestan $O(n^{4k\sigma-u}/s_A)$.

Al pasar a B-266 se toma $F=\phi_i$, $\beta=p\theta$. Entonces $|U_{i,p}|=p|M_p|/s_B$ y antes del recorte $V_i=M/(s_A s_B)$. Dividir la suma de errores por $s_B$ e incorporar la cola (7) da precisamente (12), con el supremo dentro. El paso 5 explica por qué hace falta una marca común.

Para (13), la frecuencia $\theta$ es la misma en todas las filas. Con $\bar c=\sum c_p/(ps_A)$ los errores alineados antes del recorte suman
$$
 E f_0\phi_i e(-\theta x)\sum I_p(c_p-\bar c).
$$
El integrando se anula fuera de $H$. El segundo momento de la suma en $H$ tiene diagonal $\le8w$, principal cruzado $-\sum|c_p-\bar c|^2/p^2$ y error $O(n^{2v-1})$. Cauchy con $Ef_0^2=O(1)$ y (7) bastan. Se conserva la fase, con error uniforme en la frecuencia común.

Sin marcas, $F_i=f_0$ y referencia $1_I$, (8) permite reemplazar $f_0$ en la fila por uno y da (13) al sumar sobre $A$. La transformada de la fila de unos es la suma de las $p$ réplicas de $\widehat{1_I}$ con fases unitarias. Excluida la réplica más próxima a cero, los módulos suman $O((p/n)\log(2p))$. Tanto la diferencia frente a la más próxima como el cambio al máximo cuestan a lo sumo ese error cada uno. Esto da (12) sin $w\to0$.

## 5. Inversión, Parseval y los supremos

Tomo los recuentos ordenados del §2 del autor, con repetición, pesos nulos fuera de $I$ y objetivos enteros. Escribo $C_p=R_{p;2}$, $C=R_2$. Por ortogonalidad en $\mathbb T$,
$$
 R_k(d)=n\int_{\mathbb T}\prod_{i\le k}V_i e(d\theta),\quad
 R_{p;k}(d)=\frac np\int_{\mathbb T}\prod_{i\le k}U_{i,p} e(d\theta),\quad
 R_{p,q;j,k}(d)=n\int_{\mathbb T}\prod_{i\le j}U_{i,p}
   \prod_{j<i\le j+k}U_{i,q} e(d\theta).
$$
En la última fórmula el integrando contiene los dos factores de fila con sus respectivas potencias $p^j,q^k$ al expandir. En la segunda, al trasladar $\theta$ por $1/p$, el integrando se multiplica por $e((d-ka_p)/p)$. Si $d\equiv ka_p\pmod p$, se puede integrar sobre cualquier sistema medible $B'_p$ de representantes módulo $1/p$ y poner $n$ en vez de $n/p$. Fuera de la congruencia solo se garantiza el cero al integrar en todo el círculo.

**Espectro y tres sumandos.** Para $0<\delta<1$ fijo, la unión $\Omega$ de celdas de la malla $1/n$ que tocan algún $|V_i|\ge\delta$ tiene $O_\delta(1)$ celdas. La masa acotada da constante de Lipschitz $O(n)$, y por ello cada celda ampliada a sus dos vecinas aporta $\gg_\delta 1/n$ a alguna integral de (11), con solapamiento acotado. Para cada par de celdas puede producirse una diferencia $j/p$ no entera para a lo sumo un primo, pues $2/n<n^{-2v}$. La masa excepcional es $O_\delta(n^{-u})$.

En los demás primos extiendo $\Omega$ a un sistema $B'_p$ completando las clases vacías desde $[0,1/p)$. En $B'_p\setminus\Omega$ todas las réplicas globales están por debajo de $\delta$, de modo que (12) da $|U_{i,p}|\le\delta+e_{i,p}$. Por periodicidad del módulo, $n\int_{B'_p}|U_{i,p}|^r=(n/p)\int_{\mathbb T}|U_{i,p}|^r=O(1)$. En $\Omega$, para productos de longitud fija, el error integrado de (15), ponderado por $1/p$ y multiplicado por $n$, es $o_\delta(1)$ por (13) y $n|\Omega|=O_\delta(1)$. Lo mismo vale para el cuadrado por acotación uniforme. Es importante integrar (13) después de sumar el error absoluto por fila.

Fuera de $\Omega$ el coste de tres factores en $B'_p$ es $O((\delta+\max_i e_{i,p})^{3-r})$ por Hölder, y en el círculo para los globales es $O(\delta^{3-r})$. Los primos excepcionales cuestan $O(1)$ cada uno antes del peso por (11). La suma ponderada de las potencias del error tiende a cero por (12) y concavidad. Tomando $n\to\infty$ primero y luego $\delta\downarrow0$ se obtiene (3), pues el factor del objetivo tiene módulo uno en cada integral. El objetivo puede variar entre filas.

**Cuadrado en una progresión.** Con $C^\Omega(t)=n\int_\Omega V_1V_2e(t\theta)$, Parseval da
$$
 n^{-1}\sum_{t\in\mathbb Z}|C-C^\Omega|^2
   =n\int_{\mathbb T\setminus\Omega}|V_1V_2|^2\ll\delta^{4-r}.
$$
Para una fila no excepcional escribo $t=2a_p+pj$. En $B'_p$ defino $Y=U_{1,p}U_{2,p}-1_\Omega V_1V_2$. La aplicación $\theta\mapsto\lambda=p\theta$ módulo uno tiene una rama inversa $\theta(\lambda)$ en $B'_p$ y $d\lambda=p\,d\theta$ por tramos. Entonces
$$
 C_p(t)-C^\Omega(t)=
 \frac np\int_{\mathbb T}Y(\theta(\lambda))e(2a_p\theta(\lambda))e(j\lambda)\,d\lambda .
$$
Al cuadrar y sumar en $j\in\mathbb Z$ con factor $p/n$ queda $n\int_{B'_p}|Y|^2$. La fase de la rama multiplica a **ambos** términos. El coste en $\Omega$ es $o_\delta(1)$ en media por (15), y el exterior cuesta $O((\delta+\max e_{i,p})^{4-r})$ por (14). El cambio al representante canónico en uno solo de los términos altera la fase del producto mixto. Es el mutante del control.

Para pasar al error sin proyección hay que restringir el global a las progresiones. Si $X(t)=\int e(t\theta)\,d\tau(\theta)$, uso $\mathcal N(X)$ para una cota de $\|\tau\|_{\rm TV}$. Los costes se multiplican al multiplicar funciones, y la sustitución $t=b+cj$ con $b,c$ enteros no los aumenta por transporte de la medida. Se tiene
$$
 \mathcal N(C),\mathcal N(C^\Omega)\le n\int|V_1V_2|\ll n^{2\gamma},\qquad
 \mathcal N(C_p)\le(n/p)\int_{\mathbb T}|U_{1,p}U_{2,p}|\ll n^h
$$
por Cauchy, Parseval y (10). La última representación sí vale en todos los enteros. (8) para $|C-C^\Omega|^2$ en $[2,2n]$ da, tras dividir por $n$, un coste agregado
$$
 O(\delta^{4-r})+O(n^{4\gamma}(n^{-u}+n^{v-1})\log(2n)).
$$
El primer término usa la suma completa de cuadrados, que domina la suma restringida al intervalo. Para las filas excepcionales, $C_p-C$ cuesta a lo sumo $O_\delta(n^{4\gamma-u})$ en la media de cuadrados sobre ese intervalo. Se obtiene (17) al hacer los dos límites en el mismo orden. No se restringe $C^\Omega$ por soporte fuera de la integral de Parseval.

**Elegir la segunda clase.** En $t=2a_p+pj\in[2,2n]$ hay $O(n/p)$ índices consecutivos. El coste de $|C_p-C|^2$ como función de $j$ es $O(n^{4\gamma})$, ya que $h<2\gamma$. El segundo módulo $q\ne p$ impone una clase de $j$ cuyo residuo puede escogerse libremente. En (5) los factores $1/(pq)$ y $pq/n$ dejan $1/n$. Para cada $p$, (8) permite restar $1/q$ al indicador de cualquier clase en $q$. El principal total es a lo sumo $s_A$ veces (17). El resto se acota por
$$
 \frac{n^{4\gamma}}n\sum_{p\in A}((n/p)n^{-u}+n^v)\log(2n)
 \ll n^{4\gamma-m}\log(2n)=o(1).
$$
Esto prueba (5). Los residuos se maximizan por pareja antes de promediar. Si los dos factores son $f_0$, se puede tomar la triangular de $1_I$ sin hipótesis de pérdida. También se puede entonces volver de esa triangular a $C$ para $G_i=\nu1_{D\le T}$ por la comparación cuadrática del §6.

**Cuatro sumandos.** Al fijar $t=x_1+x_2$ y $d-t=x_3+x_4$, los factores $p/n$, $q/n$ de $C_p,C_q'$ requieren el prefactor $pq/n$ para obtener $p^2q^2/n^3$. La suma se hace en $t\equiv2a_p\pmod p$, $t\equiv d-2a_q\pmod q$. Es (18). Hasta retirar los subíndices se imponen $t,d-t\in[2,2n]$. Así (5) en los dos órdenes controla la suma ponderada de los cuadrados de las normas de $C_p-C$ y $C_q'-C'$ sobre ese dominio con masa $pq/n$ por sitio, incluso con supremo en $d$. Para $C$ se usa
$$
 \sum_{p\ne q}\frac1{pq}\max_{b\bmod pq}\frac{pq}n
 \sum_{\substack{2\le t\le2n\\ t\equiv b\ (pq)}} |C(t)|^2
 \le s_A^2\frac1n\sum_{t}|C(t)|^2+O(n^{4\gamma-m}\log(2n))=O(1).
$$
En efecto $\mathcal N(|C|^2)\ll n^{4\gamma}$, de modo que se aplica (9), y el principal se acota por (11) con cuarta potencia. Para $C'$ se usa $d-t$ como variable. Por triángulo las normas locales también tienen ese control. Cauchy en sitios y en parejas da error agregado $o(1)$ al sustituir ambos factores, aun con cualquier multiplicador de módulo $\le1$ en el mismo dominio.

Quedan los dos factores globales. Se puede volver a todo $[2,2n]$ pues $C'$ está prolongada por cero. En las representaciones de $C(t)$ y $C'(d-t)$ el carácter conjunto es $e((\theta-\xi)t)e(d\xi)$. Las dos medidas son comunes a las parejas, independientes de $d$. Tras tomar módulos, queda para cada par de frecuencias el máximo de (9) en el residuo de cada pareja. El coste global de error es $O(n^{4\gamma-m}\log(2n))$. El principal es $n^{-1}\sum_t C(t)C'(d-t)=R_4(d)$. Con ello se justifica (4), incluido el supremo dentro de la suma.

La precisión sobre el multiplicador es imprescindible. Para $F_i=f_0$ y la referencia de unos, tómese el propio indicador de la clase simultánea como multiplicador y $d=2n+2$. En la progresión vale siempre uno, luego por (4) las cuentas alcanzan en media la referencia $n^{-1}\sum_t C_{\rm int}(t)^2\to2/3$. En la suma global con el mismo indicador queda a lo sumo $2/(pq)+1/n$. Este ejemplo excluye trasladarlo sin control adicional por fuera de la progresión.

## 6. Dos más uno y la divergencia

Para $F_1=F_2=f_*$ con $w\to0$ tomo $C_{\rm int}(t)=n^{-1}\#\{x,y\in I:x+y=t\}$. La diferencia de cada $V_i$ con $\widehat{1_I}$ tiene integral de la cuarta potencia $o(1/n)$ por el §3 de esta revisión. Por Parseval y Hölder,
$$
 n^{-1}\sum_t |C-C_{\rm int}|^2
   =n\int |V_1V_2-\widehat{1_I}^{\,2}|^2=o(1).
$$
Como $\mathcal N(C_{\rm int})\le n\int|\widehat{1_I}|^2=1$, (9) sobre el cuadrado de la diferencia permite el mismo máximo de clases que en (5), con error $O(n^{4\gamma-m}\log(2n))$. De ahí (5) con referencia triangular. Para los dos $f_0$ el argumento global funciona sin $w\to0$ y el §5 ya dio la comparación de las filas con la triangular.

Para cualquier $d$ se tiene la identidad exacta
$$
 R_{p,q;2,1}(d)=\frac{pq}n
 \sum_{\substack{z\in L_q\\ z\equiv d-2a_p\ (p)}} C_p(d-z)F_3(z).
$$
La clase de $z$ es la propia de $p$ **si y solo si** $d\equiv3a_p\pmod p$. Solo entonces el conjunto es $X_{pq}=L_p\cap L_q$, como en (19). Su longitud es $K_{pq}+O(1)$ con $K_{pq}=n/(pq)\ge n^m$. El intervalo central de los objetivos contiene $n/(2p)+O(1)$ de la congruencia indicada. Para esos $d$ y todo $z\in I$ se cumple $C_{\rm int}(d-z)\ge1/4-1/n$. Si $C_p(d-z)<1/8$, su error absoluto es $\ge1/16$ eventualmente. Los $t=d-z$ están en la clase de (5) con segundo residuo $d-a_q$. El número de fallos dividido por $K_{pq}$ se acota por 256 veces el máximo de (5) para esa pareja. Por Markov al nivel de la raíz del error agregado más $1/n$, salvo masa $o(1)$, la proporción de fallos es $o(1)$ uniformemente en $d$. No se suma una excepción por objetivo.

**Cuenta inversa.** Comprobé el argumento de [B-262 §3](../../packets/momento_filas/informe.md) y el antecedente de [B-196 §1](../../packets/choque_entre_bandas/informe.md). B-262 usa tres bandas distintas. Aquí hay dos y no hace falta aceptar sus conclusiones sobre seis tramos. Con $\alpha=s_B/s$, los coeficientes $c_p=1_{p\in B}-\alpha$ cumplen $\sum c_p/p=0$. En $H$ la diagonal cuesta $\le2w$ y los términos cruzados se calculan sobre todo $I$. Sustituirlos por su media teórica deja un principal $-\sum c_p^2/p^2$ y un error de redondeo $O(n^{2v-1})$. Así $E1_H(D_B-\alpha D)^2\ll w+\rho$. Sobre $H$, si $D_B\ge\alpha D/2$ entonces $D^2/(1+D_B)\le2D/\alpha$. En otro caso ese cociente es $\le4(D_B-\alpha D)^2/\alpha^2$. Como $\alpha$ está separada de cero,
$$
 b_{pq}=K_{pq}^{-1}\sum_{z\in X_{pq}}(1+D_B(z))^{-1},
 \qquad \sum_{p\ne q\in A}\frac{b_{pq}}{pq}
 =E\frac{D_A(D_A-1)}{1+D_B}\ll w+\rho .
$$
La igualdad usa las dos orientaciones y $1/(pqK_{pq})=1/n$. Es (20). La misma identidad para el indicador de $D>T$ cuesta $o(1)$ por (7).

Por tanto, fuera de masa $o(1)$, $b_{pq}\le\sqrt{w+\rho}$ y se retira $o(K_{pq})$ por la cola. A la vez se impone el máximo de (5). En una familia de masa separada de cero cabe exigir $b_{pq}\le C(w+\rho)$ con $C$ fijo suficientemente grande porque el peso total es $s_A^2+O(n^{-u})$. Para cada objetivo admisible sea $Z_d$ el conjunto tras ambos descartes, de tamaño $(1-o(1))K_{pq}$. Cauchy da
$$
 \frac1{K_{pq}}\sum_{z\in Z_d}(1+D_B(z))
 \ge \frac{(|Z_d|/K_{pq})^2}{b_{pq}}.
$$
Con $F_3=f_*$ en (19), todos los sumandos son no negativos, $C_p(d-z)\ge1/8$ en $Z_d$ y $(D_B-1)_+\ge1+D_B-2$. Se obtiene
$$
 R_{p,q;2,1}(d)\ge \frac1{8s_B}
 \left(\frac{(|Z_d|/K_{pq})^2}{b_{pq}}-2\frac{|Z_d|}{K_{pq}}\right).
$$
Esto prueba (6) y la tasa en masa fija. El uso del recorte es una pérdida de sitios de proporción $o(1)$ antes de Cauchy. No se presupone que los pesos descartados sean pequeños en cada fila doble.

**Centro común sin recorte.** Si todas las clases pasan por 1, fuera de 1 se tiene $D\le2$ por $3u>1$. La contribución del centro a $ED(D-1)$ es $O(n^{2v-1})$. Por ello $w=s^2/2+o(1)$, separado de cero. Para $f_0$ y salvo masa $o(1)$ de parejas, hay $t\equiv2\pmod p$ en $[5n/4,7n/4-1]$ con $C_p(t)\ge1/8$. Fijando cualquier clase en $q$ quedan $K_{pq}/2+O(1)$ candidatos y (5) con la triangular no permite que fallen todos. En $d=t+1$ la sola contribución de $z=1$ es $\ge(pq/n)|B|/(8s_B)\gg n^{3u-1}$. Refuta una ley uniforme de tres factores en dos filas sin recorte. La divergencia condicional tratada arriba persiste al quitar dichos focos.

## 7. Alcance y siguiente paso

La prueba de (5) depende del coste del producto ya convolucionado en (16). Si se empleara directamente el tercer factor, se necesitaría, entre otras cosas, controlar su masa en la propia clase simultánea de $p,q$. La cota inversa de (20) fuerza allí el fenómeno opuesto para $f_*$. Esta es la primera obstrucción al intento de deducir una ley uniforme con dos más uno. Para tres etiquetas distintas propongo fijar una raíz $x$, un objetivo $3x$ y examinar las soluciones que sobreviven al borrado del anexo B. La congruencia que concentraba **todos** los $z$ de (19) desaparece porque $p$ y $q$ son coprimos. Haría falta una cota sobre la parte restante o una razón nueva para que se concentre. No se ha establecido una separación fija para el máximo de (1) ni una reducción de $1/e$.

## Anexo A. Observación adicional del revisor sobre el segundo momento

Bajo las hipótesis de (3)–(5) se obtiene además
$$
 \sum_{p\ne q\in A}\frac1{pq}\frac1n\sum_{d\in\mathbb Z}
 |R_{p,q;2,1}(d)-R_3(d)|^2=o(1).                                      \tag{A}
$$
También se puede usar $F_i=f_0$ y la referencia de unos sin $w\to0$. Esta observación precisa por qué la divergencia en (6) no impide una ley en media de objetivos. Es independiente del dictamen de las fórmulas del autor.

Para no perder las fases defino con prolongación por cero
$$
 A_p(b)=\frac pn\sum_t C_p(t+b)\overline{C_p(t)},\qquad
 B_q(b)=\frac qn\sum_{z,z+b\in L_q} F_3(z+b)\overline{F_3(z)}.
$$
En este anexo $A_p(b)$ denota la autocorrelación, sin relación con el operador del §1 del autor. Sus versiones globales $A(b),B(b)$ usan $1/n$ y $C,G_3$ en vez de $C_p,F_3$. En el caso sin marcas se toma la referencia de unos. Escribo $R=R_{p,q;2,1}$. Desarrollar $R(d)=(pq/n)\sum_{z\in L_q} C_p(d-z)F_3(z)$, cuadrar en módulo y poner $b=z'-z$ da
$$
 \frac1n\sum_d|R(d)|^2
  =\frac{pq}n\sum_{b\equiv0\ (pq)} A_p(b)\overline{B_q(b)}.           \tag{A1}
$$
En efecto, la primera correlación se anula si $p\nmid b$, la segunda si $q\nmid b$. La suma se puede restringir a $|b|<n$ por el soporte de la segunda. Para el global se obtiene $n^{-1}\sum_b A(b)\overline{B(b)}=n^{-1}\sum_d|R_3(d)|^2$.

Para $p\mid b$, $A_p(b)=n\int_{B'_p}|U_{1,p}U_{2,p}|^2 e(b\theta)$ y $A(b)=n\int_{\mathbb T}|V_1V_2|^2 e(b\theta)$. Son uniformemente acotadas por (11). En $\Omega$ se usa (15) y la acotación de las masas para comparar los módulos al cuadrado. Fuera se paga $O((\delta+\max_i e_{i,p})^{4-r}+\delta^{4-r})$ por (14) y Hölder, y en primos excepcionales $O(1)$. Así
$$
 \sum_p p^{-1}\sup_{p\mid b}|A_p(b)-A(b)|=o(1).
$$
Por otra parte $B_q$ tiene inversión $(n/q)\int_{\mathbb T}|U_{3,q}|^2 e(b\theta)$, y $B$ tiene inversión $n\int_{\mathbb T}|V_3|^2 e(b\theta)$. La demostración de (5) se aplica cambiando $U_1U_2,V_1V_2$ por $|U_3|^2,|V_3|^2$, la clase $2a_q$ por cero y el soporte por $[1-n,n-1]$. En efecto (13) controla la diferencia de módulos al cuadrado en $\Omega$, (14) controla las cuartas potencias fuera, y las dos representaciones completas tienen los costes de (16). Las dos aplicaciones de (8) siguen sobre intervalos de $O(n)$ y $O(n/q)$ enteros. Con segundo residuo cero resulta
$$
 \sum_{p\ne q}\frac1{pq}\frac{pq}n
   \sum_{\substack{|b|<n\\ pq\mid b}}|B_q(b)-B(b)|^2=o(1).
$$
También se tiene $O(1)$ para la media del cuadrado de $B$ en esas progresiones por (9) y $n\int|V_3|^4=O(1)$. Cauchy permite retirar ambos subíndices en (A1), pues la masa $pq/n$ de los sitios sumada por cada pareja es $O(1)$ y el error uniforme de $A_p$ admite también media de cuadrados $o(1)$. Como $\mathcal N(A)=O(1)$, $\mathcal N(B)=O(n^{2\gamma})$, (9) da después la suma completa con error agregado $O(n^{2\gamma-m}\log(2n))$. Se han comparado los segundos momentos con error absoluto en media de parejas.

Para el término mixto de (A) se integra $n U_{1,p}U_{2,p}U_{3,q}\overline{V_1V_2V_3}$ en el círculo. En $\Omega$, (13) sustituye los tres factores por los globales con error medio $o_\delta(1)$. En el complemento $n\int|V_1V_2V_3|^2\ll\delta^{6-r}$ por (11). Cauchy con el segundo momento medio ya acotado hace despreciable el resto. Al tomar ambos límites se obtiene (A). Para $f_*$ también se puede cambiar $R_3$ por la referencia de unos usando su error uniforme y el soporte $[3,3n]$.

En (6) los objetivos distinguidos ocupan fracción $O(1/p)$ y (A) permite que las densidades crezcan allí. Incluso la cota inferior de orden $1/(w+\rho)$ en masa fija solo obligaría mediante (A) a $n^{-v}/(w+\rho)^2=o(1)$. Ya (7) y el recuento de parejas dan $s^2+o(1)\le T w+o(1)$ al recortar en $D\le T$, con $2\gamma<v$.

## Anexo B. Qué se puede quitar al separar las tres etiquetas

Como contraste del mecanismo de (19), sean $p,q,r$ tres primos distintos de $A$. Se suman los pesos $\prod_i F_i(y_i)$ para $y_1\in L_p,y_2\in L_q,y_3\in L_r$, $\sum y_i=d$, con factor $pqr/n^2$ y $|F_i|\le C T$. Esto incluye $f_*$. Para **cada** terna y **todo** $d$ se pueden borrar con error $o(1)$ todas las soluciones en que dos sumandos compartan una clase elegida de la banda $A\cup B$.

* Si, por ejemplo, $y_3$ pertenece también a $L_p$, hay $O(n/(pr))$ opciones para $y_3$, y fijada esta hay $O(n/(pq))$ para la pareja restante por el resto chino. Después de ponderar cuesta $O(T^3/p)$. Se suman las seis posibilidades.
* Si $y_1,y_2$ aciertan ambos en otra etiqueta $\ell\notin\{p,q,r\}$, hay $O(n/(p\ell))$ opciones para $y_1$. Fijada esta, $y_2$ está determinado módulo $q\ell r$ pues $y_2\equiv d-y_1-a_r\pmod r$. Como $q\ell r>n$ hay a lo sumo un $y_2$ y queda fijado $y_3$. El coste es $O(T^3qr/(n\ell))$. La suma sobre $\ell$ y los tres pares cuesta $O(n^{3\gamma-m})=o(1)$.

Además, si las tres filas pasan por $x$ y $D(x)\le T$, para cualquier etiqueta $\ell\ne p$ que acierte en $x$ se pueden quitar los $y_1\in L_\ell$ con coste $O(T^3/\ell)$ por el primer recuento. Sumando en los tres brazos y los aciertos de $x$ se paga $O(n^{4\gamma-u})=o(1)$. Por (7), bajo la ley proporcional a $D_A(D_A-1)$ las raíces de grado $>T$ pesan $o(1)$, dado que $ED_A(D_A-1)=s_A^2+O(\rho)$. Esto descarta, para el peso truncado, que baste el mecanismo de compartir una etiqueta de (19). Sigue pendiente la contribución con los aciertos disjuntos.

La cota de los pesos importa. Si todas las clases pasan por un mismo $x$ central y los tres pesos son $f_0$, en $d=3x$ el sumando $y_1=y_2=y_3=x$ alcanza al menos $n^{6u-2}$ por $|B|/s_B\ge n^u$. Este ejemplo no satisface $w\to0$.

## 8. Fuentes, comprobaciones y límites de la revisión

Leí íntegramente el [informe](../../packets/operador_filas/informe.md) y el [verificador](../../packets/operador_filas/verificar.py) de B-266, autoría del orquestador en el lote 125, versiones 88/13/162. Sus SHA-256 respectivos son

~~~text
f1154041c9fb0fe99ef83c8008ada28a1f07c9f5c26b39122228544ef7a89121
1ad56da9018b9b67d90b7c08ca5fd7be23b8a0eb5d75df7720d209396e3bfda1
~~~

Coinciden las siete entradas de la ficha B-266 y los ficheros de los relevos de B-152, B-253, B-262, B-263 y B-266. Cotejé en particular las pruebas de las dos entradas adicionales. En orden figuran el informe y el dictamen de B-152, y el informe y el dictamen de B-253.

~~~text
22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21
a09ae046b8b75039c921890dc77f4464354a67b4f4a75e7d5c3781580199b60f
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1
60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334
~~~

Para los antecedentes indirectos y los dos dictámenes la lectura se limita a las secciones pertinentes a las pruebas reconstruidas. Consulté los alcances de [B-208](../../packets/una_opcion/alcance.md), [B-231](../../packets/marca_alta/alcance.md), [B-259](../../packets/espectro_farey/alcance.md) y [B-146](../../packets/medidafilas/alcance.md) y la formulación de [B-263](../../packets/columnas_marcadas/informe.md). No se invocan la parte nilpotente de B-146, el modelo desplazado de B-263 ni los momentos de orden seis de B-262. No reaudité esos resultados. El cotejo con `main` en `a97754ad8e594f7f210c698ba10aff6a449be7a5`, versiones 91/13/168, no introduce cambios en las fuentes de las demostraciones utilizadas ni en B-266. Se conserva la copia y versión de la reserva. No ejecuté Lean, ni hice integración o cambio de estado.

**Reproducción.** Con Python 3.12.14 ejecuté cada una de las cuatro órdenes siguientes con `f` igual al control independiente y a cada uno de los verificadores de autor de `operador_filas`, `estructura_filas` y `copias_filas`.

~~~sh
f=research/reviews/lectura_operador/control.py
python3 "$f"
python3 "$f" --self-test
python3 -O "$f"
python3 -O "$f" --self-test
~~~

Los cuatro programas dieron códigos 0, 10, 0, 10, respectivamente, con salidas idénticas entre intérpretes para cada modo. B-152 recuperó 108 sistemas y B-253 los 267 casos. Para B-266 se obtuvieron 1.820 perfiles, 924 frecuencias distintas, 30.348 comparaciones de (18), 3.282 pruebas de (19) dentro de la congruencia y 179 discrepancias fuera. El caso $n=4401$ da el residuo máximo 2, razón entre 33,9206 y 33,9207 y objetivo 6198 con las 42 ternas ponderadas del centro. El ensayo que cambia el máximo por el promedio falla ya en el residuo 0. La huella de la salida ordinaria coincide con el [recibo](../../packets/operador_filas/gate0_receipt.json). Los SHA-256 de las salidas ordinaria y alterada son, en ese orden,

~~~text
f9b7bba501f5d32ac4e4d339b6189cc448824a62c5faf43d31ad83256a79f09d
c17582845a4e99a2e77f6b15b768eaa75960f58a397a650b29f7a4c4822e7a91
~~~

**Control independiente.** El [programa](control.py), SHA-256 `c4216b53f4d18ddaa44922f5db542cf8d0fd59500d50575846fd7abebff4fbf6`, usa aritmética entera con $M=p^a>3n$ y raíz primitiva $\zeta$ de orden $M$. Un polinomio de grado $<M$ se anula en ella si y solo si sus coeficientes son constantes en cada clase módulo $M/p$, por división por $1+X^{M/p}+\cdots+X^{(p-1)M/p}$. La prueba es exacta también con marcas complejas dadas por potencias de $\zeta$. Las mallas $(p,M,n)=(3,81,26),(5,125,41),(7,49,16)$ evitan la vuelta cíclica de las sumas de dos y tres términos.

Se elige una réplica distinta según el índice y una parte de los representantes para la proyección global. Tras retirar denominadores, con $c_p=nC_p$, $W=n^2U_{1,p}U_{2,p}$, $V=n^2V_1V_2$ sobre la malla, se contrasta
$$
 \sum_{t\equiv2a_p\ (p)}\left|M c_p(t)-\sum_{k\in\Omega}V(k)\zeta^{kt}\right|^2
  =\frac Mp\sum_{k\in B'_p}|W(k)-1_\Omega(k)V(k)|^2
$$
en una vuelta de $M$ sitios. A la izquierda se enumeran las parejas directamente. El mutante cambia $W(k)$ por $W(k\bmod (M/p))$ solo en la derecha. Conserva los módulos de las transformadas de fila y altera la fase relativa. También se ensayan la inversión en el círculo completo, la de tres términos en su congruencia, las resonancias de (9), la identidad de todos los residuos del §6, la autocorrelación de (A1) con signos y la unicidad ante una etiqueta compartida del anexo B.

~~~text
CONTROL_OK mallas 15 fuera 896 resonancias 472 objetivos 19560 cruces 50298
VIOLATION: Parseval con fase p 3 a 1 M 81 resto (27, 115473600)
~~~

Los 896 casos cuentan valores espurios al usar la inversión de una sola rama fuera de la clase. El segundo renglón identifica una diferencia de coeficientes del polinomio en el ensayo alterado. Se repitieron los cuatro modos con límite de 8 segundos y 2 000 000 000 bytes por proceso. El tiempo máximo observado para este control fue inferior a 1,1 segundos. Las pruebas finitas verifican identidades y detectan cambios de dominio. Los límites asintóticos requieren el argumento escrito.

~~~sh
python3 tools/verification/packet_gate.py check --packet-dir research/packets/operador_filas --allow-no-receipt --strict-warnings
python3 tools/verification/packet_gate.py lint-verifier research/reviews/lectura_operador/control.py --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

Ambas inspecciones estáticas pasaron sin errores ni avisos. El control local dio «2516 archivos, 482 módulos, 262 lemas y objetivos, 127 investigaciones y 5 reservas. Control local OK.». Comprobé los espacios también sobre ambos ficheros nuevos comparados con el vacío.
