# B-283 · Una entrada común y un subconjunto de filas escogido antes de la entrada

Codex, producción `filas_recortadas`, lote 150, 27 de diciembre de 2026 UTC. Base de reserva `58ca1edc99d880a4ef6d628332a7348758a30587`, copia `ab7a7d4994a955e119044b0f26e98218b149996c`, versiones 100/13/194. Prueba escrita de autor.

**Pregunta.** ¿Se puede acotar (39) de [B-279](../operador_suave/informe.md) sobre una masa recíproca fija de primos, con una sola entrada y los ceros simultáneos? El primer ensayo compara las mismas frecuencias de la entrada en varias filas. La prueba de fallo exige una sola señal, limita la amplitud **en cada sitio** y distingue dos filas de una masa fija. Busco una mejora de $1/e$, la eliminación de una hipótesis crucial o una obstrucción que distinga estos órdenes de elección.

**Resultados.**

1. Para la variante con todas las entradas acotadas que se anulan en las clases prescritas, (1) equivale a poder **elegir antes de la entrada** un conjunto de primos de masa fija, retirar sitios con un presupuesto de incidencias y sustituir el recorte por la desigualdad matricial (3). Las constantes son uniformes. El paso delicado es redondear una sola matriz de Gram controlando a la vez casi toda la masa de filas. No hay pérdida logarítmica ni condición adicional en los exponentes.
2. En los parámetros de (12), basta estudiar la estabilidad bajo una sola máscara que borra $o(n)$ simples positivos de la entrada genuina. Si la variante general falla, se puede partir incluso de asignaciones con pérdida separada de cero y energía agregada acotada **antes** del borrado. Se usa una media sobre las fases de un único primo, (13).
3. Hay un contraejemplo a cualquier control por un número fijo de filas, o incluso por ciertas cantidades que crecen como potencia. En (23), para **cualesquiera** $\lfloor n^{0{,}009}\rfloor$ filas elegidas en $R$, una sola entrada real, nula en todas las clases de $R$, satura el recorte en $1-o(1)$ de cada fila elegida. También basta borrar $o(n)$ simples positivos de la entrada genuina, ahora para cualquier elección inicial de las clases. El coste en masa recíproca del ensayo tiende a cero.
4. Si $\beta>\theta$, se puede exigir que en (26) los conjuntos de sitios sean disjuntos entre sí y las familias de primos también. Si $\beta>1/4$ y $r_0>b_0$, (28) reduce el ensayo de sexto momento a seis primos distintos. Bajo independencia uniforme de seis en seis, (29) da la cota sin recorte para todas las entradas a la vez con probabilidad tendente a uno.

**Límite común.** No establezco la existencia general del certificado matricial ni una refutación sobre masa plena. El borrado no forma parte de la entrada genuina. La cota límite permanece en $1/e$.

## 1. Parámetros y alcance

Fijo los parámetros de [B-279, §§1, 7 y 9](../operador_suave/informe.md) con
$$
  1/e<u<v<b<c<d<\alpha/2<1/2,\qquad v<3/8,\qquad
  1/e<r_0<r_1<1/2 .
$$
Sean $A,C,R$ respectivamente los primos de $(n^u,n^v],(n^c,n^d],(n^{r_0},n^{r_1}]$, con las tres franjas disjuntas. Para $S$ de primos, $s_S=\sum_{p\in S}1/p$, $X_p(x)=1_{x\equiv z_p\bmod p}$, $D_S=\sum_{p\in S}X_p$, una sola clase $z_p$ por primo. Sea $I=[1,n]\cap\mathbb Z$, $N=\lfloor n^\alpha\rfloor$, $J=[N,n+1-N]\cap\mathbb Z$, $E_p=\{x\in J:X_p(x)=1\}$, $U=\{y\in I:D_R(y)=0\}$. Se prolongan las entradas por cero. Pongo $D=D_{A\cup C\cup R}$, $H=\{x\in I:D(x)\ge2\}$, $w=n^{-1}\sum_I(D-1)_+$, $a_n=\min(s_A,s_C)$ y
$$
 f_*=a_n(D_A/s_A-D_C/s_C)1_{I\setminus H}.
$$
Así $|f_*|\le1_U$. Sus simples positivos forman $P_A=\{y\in I:D_A(y)=D(y)=1\}$.

Escribo $e(t)=\exp(2\pi i t)$, $\widehat f(\xi)=\sum_x f(x)e(-x\xi)$, $F_N(t)=N^{-2}|\sum_{j=0}^{N-1}e(jt)|^2$. Uso $W:[0,\infty)\to[-1,1]$ continua, uno en $[u,v]$ y cero en $[b,\infty)$. El operador $T$ tiene símbolo
$$
 m(\xi)=\sum_{q\le n^b}W(\log_n q)
      \sum_{0\le a<q,\ (a,q)=1} F_N(\xi-a/q).
$$
Incluye $0/1$. Su núcleo $K$ es real por simetría y nulo para $|h|\ge N$. Usaré
$$
 b_0=\sup\operatorname{supp}W,\quad \beta=\alpha-2b_0>0,\quad
 \theta=3v-1,\qquad G=\frac{n^{\theta/2}}{(\log n)^{5/2}},\qquad M=L^2G^2.
$$
Elijo $L$ fijo suficientemente grande como en §3. También sirve $L=\log n$ en los argumentos que siguen.

El problema general de la ficha con todos los ceros es hallar constantes $\lambda>0$, $B<\infty$ tales que, para todo $n$ suficientemente grande, cada tabla de $R$ y cada $|f|\le1_U$,
$$
  \sum_{\{p\in R:J_p(f)\le B\}}\frac1p\ge\lambda,\qquad
  J_p(f)=\frac pn\sum_{x\in E_p}\min(|Tf(x)|^2,M).                      \tag{1}
$$
La clase de señales puede tomarse real o compleja. La variante genuina solo pide (1) para $f_*$, con las clases de las tres franjas libres. Las implicaciones que precisan que se pueda variar $f$ se indicarán expresamente.

## 2. Selección previa y una diagonal sobre los sitios de entrada

**Teorema finito.** Basta $s_R\le1$, como sucede aquí eventualmente. En este apartado $T$ puede ser cualquier matriz real de $U$ a $J$, $M>0$ arbitrario y $E_p$ cualquier lista de subconjuntos de $J$, con $D_S(x)=\sum_{p\in S}1_{x\in E_p}$. Supongamos (1) para toda entrada **real** de módulo a lo sumo uno en $U$, con $0<\lambda\le1$. Entonces existen $S\subseteq R$, $Z\subseteq J$ y números $a_y\ge0$ para $y\in U$, todos elegidos antes de $f$, tales que
$$
  s_S\ge\lambda/2,\quad M\sum_{x\in Z}D_S(x)\le Cn,\quad
                    \sum_{y\in U}a_y\le Cn,                              \tag{2}
$$
$$
  \boxed{\quad T^*\operatorname{diag}(1_{J\setminus Z}D_S)T
                        \ \preceq\ \operatorname{diag}(a_y).\quad}        \tag{3}
$$
La desigualdad exige una forma semidefinida positiva al restar la izquierda de la derecha. En (3) se usa la matriz de $T$ restringida a las columnas de $U$. Vale
$$
 t=\lambda/16,\quad A_0=64/(t\lambda),\qquad
             C=1+\max\{1,4A_0^2 B/t^2\}.                               \tag{4}
$$
Recíprocamente, con $s_S\ge\delta>0$ en (2), para cada entrada real o compleja de módulo a lo sumo uno en $U$ se tiene
$$
                  \sum_{p\in S}\frac{J_p(f)}p\le 2C .                   \tag{5}
$$
Se aplica (3) en el complemento de $Z$, y en $Z$ se paga el tope **con multiplicidad**. Así queda (1) con masa $\delta/2$ y cota $4C/\delta$, por Markov. En particular la existencia de una masa fija con suma acotada uniforme, propuesta al final de la [revisión de B-279](../../reviews/lectura_suave/informe.md), se puede exigir con la misma selección para todas las entradas. El argumento vale también con $U=I$ si se estudia la variante sin ceros. No se intercambia la elección de las clases y la de $S$.

### 2.1. Punto fijo con los dos pesos de recorte

Sea $\mathcal K$ el compacto convexo de las matrices reales simétricas $X\succeq0$ indexadas por $U$ con diagonal $\le1$. En efecto $|X_{ij}|^2\le X_{ii}X_{jj}$. Para cada $X$ escribo
$$
 q_x=(TXT^*)_{xx},\quad
 \ell_x=\begin{cases}1&q_x\le M,\\ M/q_x&q_x>M,\end{cases}\qquad
 j_p=\frac pn\sum_{x\in E_p}\ell_x q_x,
$$
$$
 b_x=\frac{\ell_x}{n}\sum_{p:\,x\in E_p}\frac1{1+j_p},
                 \qquad B_X=T^*\operatorname{diag}(b_x)T.               \tag{6}
$$
El factor $\ell_x$ paga el recorte en cada sitio. El denominador de cada término del segundo peso paga el error de redondeo **relativo a su propia fila**, incluidas las muy grandes.

Existe $X\in\mathcal K$ que verifica
$$
 \operatorname{tr}(B_X Y)\le\operatorname{tr}(B_X X)
         =\sum_{p\in R}\frac{j_p}{p(1+j_p)}\le1
                  \qquad(Y\in\mathcal K).                              \tag{7}
$$
En efecto, la proyección euclídea sobre $\mathcal K$ es continua en el producto escalar de traza. La distancia cuadrada tiene minimizador único por convexidad estricta y este depende continuamente del punto por compacidad y unicidad. Por el teorema de punto fijo de Brouwer aplicado al compacto convexo finito-dimensional, $X\mapsto\operatorname{proj}_{\mathcal K}(X+B_X)$ tiene punto fijo. Los pesos son continuos incluso en $q_x=0,M$. En ese punto fijo minimizar sobre el segmento de $X$ a $Y$ y tomar la derivada a la derecha da la desigualdad de (7). La identidad sale de (6). Para $U$ vacío se puede usar directamente la matriz nula.

Fijo **cualquier** tal $X$. Ya se obtiene una diagonal
$$
         a^0_y=(B_X X)_{yy},\qquad B_X\preceq\operatorname{diag}(a^0),
                 \quad a^0_y\ge0,\quad\sum_y a^0_y\le1 .                \tag{8}
$$
Escribo $X$ como Gram de vectores $u_y$ de norma $\le1$. Para $v$ real arbitrario y $h$ suficientemente pequeño los vectores
$(\sqrt{1-h^2v_y^2}\,u_y,hv_y)$ tienen norma $\le1$. Sustituyo su Gram por $Y$ en (7), resto el valor en $X$, divido por $h^2$ y hago $h\to0$. El resultado es $v^TB_Xv-\sum_y a^0_yv_y^2\le0$, por simetría. Esto implica la no negatividad de $a^0_y$ puesto que $B_X\succeq0$.

### 2.2. Una sola proyección real

Tomo $\xi_y=\langle u_y,g\rangle$ para un único vector $g$ de gaussianas normales estándar independientes. Sean $f_y=\max(-1,\min(1,\xi_y/A_0))$ y $e_y=\xi_y-A_0 f_y$. Como $\mathbb E\xi_y^4\le3$, se tiene $\mathbb E e_y^2\le3/A_0^2$. En particular, con
$$
       e_p'=\frac pn\sum_{x\in E_p}\ell_x |Te(x)|^2
$$
vale por (8)
$$
      \mathbb E\sum_{p\in R}\frac{e_p'}{p(1+j_p)}
          =\mathbb E\, e^T B_X e\le 3/A_0^2.                            \tag{9}
$$
No se exige independencia entre los errores de los sitios.

En $q_x>0$ la variable $T\xi(x)/\sqrt{q_x}$ es normal estándar. La probabilidad de $|T\xi(x)|<t\sqrt{q_x}$ es $\le t$ por la densidad. Llamo $h_p$ a la parte de $j_p$ aportada por esos sitios. Entonces $\mathbb E h_p\le t j_p$. Por Markov y (9), la masa esperada de los primos en que
$$
          2h_p>j_p\quad\text{o}\quad
            64e_p'>t^2(1+j_p)
$$
es a lo sumo $2t+192/(A_0^2t^2)<\lambda/2$. Escojo una realización con masa excepcional menor que $\lambda/2$.

Fuera de la excepción y con $j_p\ge1$ se tiene
$$
 \begin{split}
 A_0\sqrt{J_p(f)}
 &\ge\left(\frac pn\sum_{x\in E_p}
             \ell_x\min(|A_0 Tf(x)|^2,A_0^2 q_x)\right)^{1/2}\\
 &\ge t\sqrt{j_p/2}-\sqrt{e_p'}
       \ \ge\ (t/2)\sqrt{j_p}.                                         \tag{10}
 \end{split}
$$
La primera desigualdad usa $\ell_x\le1$ y $\ell_xq_x\le M$. Para la segunda, limitar el módulo a $A_0\sqrt{q_x}$ es una contracción, y en los sitios conservados el módulo limitado de $T\xi$ es $\ge t\sqrt{q_x}$. La última usa $1+j_p\le2j_p$.

Por (1) para esa **misma** realización, el conjunto $S=\{p:j_p\le C-1\}$ tiene masa $\ge\lambda/2$. Se elige $Z=\{x:q_x>M\}$. Entonces
$$
 \frac Mn\sum_{x\in Z}D_S(x)\le\sum_{p\in S}j_p/p\le C-1,\qquad
            1_{J\setminus Z}(x)D_S(x)\le Cn b_x.
$$
Con $a_y=Cn a^0_y$ se obtienen (2)–(3). En particular, fijado $X$ de (7), la pregunta de acotación uniforme se reduce a la masa con $j_p$ acotado en **esa sola matriz**. La vuelta no requiere (1) si esa masa se conoce directamente. Para la entrada genuina aislada, (10) no permite invocar (1) solo en $f_*$.

## 3. Qué implica para el exponente y qué ocurre en un centro

Recupero la transferencia de [B-279, (3)–(5) y (37)–(39)](../operador_suave/informe.md) para especificar la consecuencia de (2)–(3). Uso las fórmulas clásicas de Mertens para primos y Chebyshev en el sentido elemental del [comienzo de B-259 §2](../espectro_farey/informe.md). Así $s_{A\cup C\cup R}\le\log(e/2)+o(1)<1$, $s_R\to\log(r_1/r_0)>0$, $a_n\to a_*=\min(\log(v/u),\log(d/c))>0$.

Sea $j_0=\min(u,r_0)$, $h_0=\max(d,r_1)$. Si $w\to0$, entonces $|H|\le nw$ y $\sum_H D\le2nw$. Para subfamilias $F,F'$ de las tres franjas, las parejas distintas se cuentan en todo $I$ pues toda su contribución pertenece a $H$. Cada una cuesta un redondeo por el teorema chino y la diagonal real en $H$ se paga con $2w$. Resulta
$$
       n^{-1}\sum_H D_F D_{F'}=s_F s_{F'}+O(w+n^{-j_0}+n^{2h_0-1}).
$$
La diagonal en el producto de masas cuesta $O(n^{-j_0})$. En la norma local $\|g\|_{2,V}^2=n^{-1}\sum_V|g|^2$, se deduce $\|D_F/s_F-D_{F'}/s_{F'}\|_{2,H}=o(1)$ uniformemente si las dos masas están separadas de cero. En particular recortar $a_n(D_A/s_A-D_C/s_C)$ en $H$ cuesta $o(1)$ en norma dos.

Las fracciones de $m$ están separadas por $n^{-2b_0}$. Como $F_N(t)\le\min(1,(2N\|t\|_{\mathbb T})^{-2})$, las contribuciones tras la más próxima suman $O(n^{4b_0}/N^2)=o(1)$ en módulo por distancias ordenadas. Por eso $\|m\|_\infty\le1+o(1)$ y en las fracciones no nulas de primos de $A$ vale $1+o(1)$. En las de $C$ el primer centro dista al menos $n^{-b_0-d}$, luego allí $m=o(1)$. Para convertir errores en los centros a norma dos se usa el siguiente cálculo, que también servirá después. En una lista de $O(n^k)$ frecuencias separadas por $1/Q^2$ en el círculo y $l$ enteros consecutivos, las sumas fuera de diagonal de la matriz de Gram de caracteres tienen módulo absoluto sumado por fila $\ll_k Q^2\log(2n)$, por la misma ordenación y la serie geométrica. Así la suma de cuadrados de la síntesis difiere de $l$ veces la suma de cuadrados de los coeficientes en a lo sumo $O_k(Q^2\log(2n))$ veces esta última. El operador adjunto tiene la misma norma por dualidad euclídea.

En $J$ cabe el núcleo entero. En los caracteres de $a_n(D_A/s_A-D_C/s_C)$ la constante es cero y la suma de cuadrados de los restantes coeficientes es $O(1)$, pues cada uno tiene módulo $\le1/p$. Aplicando el cálculo con $Q=n^d$ y pagando el recorte por Plancherel,
$$
            \|Tf_*-a_n(D_A/s_A-1)\|_{2,J}=o(1).
$$
El borde $I\setminus J$ aporta $O(N/n+n^{2d-1})$ al segundo momento de $D_A$ por la cuenta de parejas y simples en los dos intervalos.

Para el coste de amplitud se usa el [resultado finito (1) de B-253](../copias_filas/informe.md) con [su alcance](../copias_filas/alcance.md). En $(P_i,2P_i]\cap A$, $P_i=2^{-i-1}n^v\ge n^u/2$, sean $d_i$ el grado y $K_i=\lceil n/P_i^2\rceil$. Se cumple $n<P_i^3$ eventualmente. Con $\ll P_i/\log n$ primos, la estimación de las ternas **truncadas** da
$$
 n^{-1}\sum_I d_i(d_i-1)\min((d_i-2)_+,2K_i)
    \ll n^{-1}(P_i/\log n)^{5/2}\sqrt{K_i}\ll 2^{-3i/2}G .
$$
Para $T_i=2^{-i}LG/4$ se tiene $4\le T_i\le K_i$, por $v+2u>1$ y $7v<3$. Por tanto $\|d_i1_{d_i>T_i}\|_{2,I}^2\ll 2^{-i/2}/L$. Donde $D_A>LG$ el grado no supera el doble de la suma de los términos que exceden sus topes, pues $\sum_i T_i\le LG/2$. La desigualdad triangular da $\|D_A1_{D_A>LG}\|_{2,I}^2\le C_0/L$.

Fijo $L$ con $\sqrt{C_0/L}<a_*/4$. Para cualquier $S'\subseteq R$ con $s_{S'}\ge h>0$ fijo, la comparación en $H$ con $D_{S'}/s_{S'}$ deja fuera de su unión energía $o_h(1)$ de $D_A/s_A$ en $H$. En $H$ la constante del símbolo cuesta $O(\sqrt w)$ en norma y el recorte es una contracción. Resulta
$$
 \left\|\min(|Tf_*|,LG)\right\|_{2,H\cap\bigcup_{p\in S'}E_p}
                       \ge 3a_*/4-o_h(1).                              \tag{11}
$$
Si (1) vale siquiera para $f_*$, tomo $0<h<\lambda/2$ con $2hB<(3a_*/4)^2$. Sumando sucesivamente primos favorables puedo pedir $s_{S'}\in[h,2h]$, pues los saltos son $o(1)$. La suma de sus energías individuales acota por arriba el cuadrado de (11) por $2hB$, imposible. Luego el mínimo de $w$ tiene límite inferior estrictamente positivo. Si $\delta>0$ es menor que ese límite inferior, en el corte $\exp(-1-\delta)$ hay a lo sumo $(1+\delta+o(1))n$ incidencias por Mertens y $\pi(n)=o(n)$. El exceso no disminuye al añadir clases. Así el corte no cubre eventualmente y por monotonía $\limsup\varepsilon_n\le \exp(-1-\delta)<1/e$. La existencia del certificado de (2)–(3) sigue siendo una hipótesis.

**Centro común.** Si todas las clases de $R$ pasan por $x_0\in I$, elijo $S=R$, $Z=\{x_0\}\cap J$. Fuera de ese sitio a lo sumo dos de esos primos dividen $x-x_0$ porque $3r_0>1$. Basta $a_y=2\|m\|_\infty^2$ y el coste de $Z$ dividido por $n$ es $\le Mn^{r_1-1}=o(1)$. Esto incluye la elección de [B-279, (33)–(36)](../operador_suave/informe.md). Allí el valor en el centro se construye comparando los divisores de $pj$ y $p'j$ hasta $n^b$, con $n^b/2<p\le3n^b/4<p'$, $p'>n^b$, $p\nmid j$. Solo cambia el divisor $p$. El pico sin limitar se cobra en todas las filas. Esa construcción no refuta (1) con el tope.

## 4. La estabilidad frente a borrar simples positivos

Supongo en este apartado
$$
                   b_0<r_0,\qquad
                   r_1\le\beta+\min(u,\beta).                          \tag{12}
$$
En particular se admiten las bandas originales del ejemplo de [B-279 §1](../operador_suave/informe.md) con $0{,}373<r_0<r_1<0{,}378$.

**Teorema.** En (12), (1) sobre todas las entradas acotadas con los ceros de $R$ equivale a la existencia de constantes $\eta>0$, $B'<\infty$, $\lambda'>0$ para las que se cumpla la misma conclusión, con cota $B'$ y masa $\lambda'$, para todas las clases de $A,C,R$ y todas las entradas $f_*1_{I\setminus Z'}$ con $Z'\subseteq P_A$, $|Z'|\le\eta n$. Incluso basta exigirla cuando el $w$ de partida está separado de cero y la energía agregada de $f_*$ sin borrar está acotada, con los umbrales precisados en la prueba.

Más precisamente, si (1) general falla, en una sucesión de tamaños y clases hay tales máscaras con $|Z'|=o(n)$, con $w\ge c_0>0$ y $\sum_{p\in R}J_p(f_*)/p\le C_1$ antes del borrado, y para cada $B'$ fijo la masa de los primos con $J_p(f_*1_{I\setminus Z'})\le B'$ tiende a cero. Las constantes $c_0,C_1$ solo dependen de los parámetros y el perfil. Una refutación con esas máscaras refutaría la variante general de inmediato por inclusión.

### 4.1. Promediar las fases de un solo primo

Para cada $p\in A\cup C$, cada tabla de $R$ y cada $g$ de soporte finito en la recta,
$$
 \boxed{\quad
   \frac1p\sum_{a=0}^{p-1}
         \sum_{x\in\mathbb Z}D_R(x)\,|T(e(a\,\cdot/p)g)(x)|^2
             \ll\sum_y |g(y)|^2 .\quad}                                \tag{13}
$$
Las clases de $R$ se toman periódicas en todos los enteros. Descompongo $m=m_0+m_1$ según $p\nmid q$ o $p\mid q$. Para un subsímbolo $m_i$ y una modulación $\eta$, la correspondiente suma espacial de la izquierda se acota por
$$
 \int_{\mathbb T}|\widehat g(\xi)|^2 |m_i(\xi+\eta)|
       \sum_{r\in R}\frac1r\sum_{j=0}^{r-1}|m_i(\xi+\eta+j/r)|\,d\xi .    \tag{14}
$$
En efecto, desarrollar $X_r$ y usar Plancherel da dos frecuencias de diferencia $j/r$. Tras tomar módulos uso $2|\widehat g(\xi)\widehat g(\xi+j/r)|\le|\widehat g(\xi)|^2+|\widehat g(\xi+j/r)|^2$. El segundo término da la misma integral cambiando $\xi$ y el signo de $j$.

Para un primo $r$ coprimo con los denominadores considerados, multiplicar los centros por $r$ permuta los numeradores de cada denominador. Si la lista de imágenes en el círculo tiene separación $\delta_0$, las $r$ réplicas a paso uno de cada imagen en el círculo de longitud $r$ conservan esa separación. Sumando las cotas $\min(1,(r/(2N\,\mathrm{distancia}))^2)$ desde la segunda réplica más próxima se obtiene
$$
          \sum_{j=0}^{r-1}|m_i(\xi+j/r)|\ll 1+r/(N\delta_0).
$$
Esta es la cuenta de [B-279, (25)](../operador_suave/informe.md), que permite usar otra separación para cada lista. Para $m_0$ se usa $\delta_0=n^{-2b_0}$ tanto con $r\in R$ como con $p$. En (14), al promediar en $\eta=a/p$, los factores junto a $|\widehat g|^2$ se acotan por
$$
           O\big((p^{-1}+n^{-\beta})(s_R+n^{r_1-\beta})\big)=O(1).
$$
Para $m_1$ los denominadores tienen factor común $p$, así que con $r\in R$ se puede usar $\delta_0=p n^{-2b_0}$ por el mínimo común múltiplo si la lista no está vacía. El primer factor $|m_1|$ está acotado y la suma restante es $O(s_R+n^{r_1-\beta}/p)=O(1)$. Ambas cotas usan (12). Sumando por $|a+b|^2\le2|a|^2+2|b|^2$ se obtiene (13).

### 4.2. Clases independientes en dos franjas

Fijo las clases de $R$ y sorteo las de $A\cup C$ independientemente y uniformemente. Sea $Y(x)$ cualquier función de módulo $\le1$ de la lista de indicadores $(X_p(x))_{p\in A\cup C}$, usando la misma función en cada $x$. Con $\pi_Y=\mathbb E Y(x)$ independiente de $x$,
$$
 \mathbb E\sum_{x\in J} D_R(x)|T((Y-\pi_Y)g)(x)|^2
                  \ll\sum_y |g(y)|^2                                  \tag{15}
$$
para $g$ fijo con soporte finito. En el grupo producto de residuos se expande en caracteres la función de $(x-z_p)_p$ que da $Y$. Sus coeficientes son constantes para una misma lista de coordenadas no nulas, por invariancia bajo unidades en cada factor. Tras centrar se quita la lista vacía. La media sobre las clases elimina los términos cruzados. En el cuadrado de cada coeficiente queda el coste de modular $g$ por la suma de las fracciones de su carácter. En cada lista no vacía, fijados todos los numeradores salvo uno, se aplica (13) promediando sobre los $p-1$ no nulos, con factor $\le p/(p-1)$. La suma de cuadrados de los coeficientes es $\le1$ por Parseval. Así se prueba (15) incluso con muchos factores primos en la lista.

Para $Y_A,Y_C$ indicadores de simples de $A,C$ **en $A\cup C$**, sus medias son
$$
 \pi_F=\prod_{p\in A\cup C}(1-1/p)\sum_{p\in F}\frac1{p-1},
                              \qquad F=A,C.
$$
Son uniformemente positivas para $n$ grande y $\pi_A/s_A-\pi_C/s_C=O(n^{-u})$. Escribo $\sigma_A=a_n\pi_A/s_A$, $\sigma_C=a_n\pi_C/s_C$. Se cumple $\mathbb E f_*=(\sigma_A-\sigma_C)1_U$ y $P_A=U\cap\{Y_A=1\}$. Con (15), Plancherel y $\max D_R\le n^{r_1}$,
$$
               \mathbb E\, n^{-1}\sum_J D_R|Tf_*|^2\ll1 ,               \tag{16}
$$
pues $r_1<2u$.

También hay con probabilidad tendente a uno pérdida de al menos
$c_0=(s-1+\exp(-s))/2>0$, donde $s=\log(v/u)+\log(d/c)$. Basta usar $A\cup C$. La media del exceso por sitio en esas dos franjas es $s_A+s_C-1+\prod_{p\in A\cup C}(1-1/p)$, que tiende a $2c_0$. Cambiar una sola clase altera su media espacial en $\le2/p+2/n$. Al revelar las clases sucesivamente, las diferencias de esperanzas condicionales tienen módulo a lo sumo esas cotas por acoplamiento con las demás clases iguales. Son ortogonales por la propiedad de torre. Así la varianza es $O(\sum_p1/p^2)=o(1)$ y se concluye por Chebyshev.

### 4.3. Un solo parámetro de borrado y una sola máscara

Si (1) falla, por §2 falla para entradas reales. Para cada entero $k\to\infty$ escojo $n$ arbitrariamente grande en orden creciente, una tabla de $R$ y una entrada real $|f|\le1_U$ tal que, salvo masa $<1/k$, todas las filas tienen $J_p(f)>k^8$. Tomo $\delta=1/k$, un único $t$ uniforme en $[-1,1]$ e independiente de las clases sorteadas de §4.2. En los simples de $P_A$ borro el sitio $y$ con probabilidad $\delta(1-t f(y))$, independientemente por sitio condicionando en las clases y en $t$. Denoto la entrada resultante por $F$. Por esperanza condicionada en $t$,
$$
         \mathbb E(F\mid t)=
          (\sigma_A-\sigma_C-\delta\sigma_A)1_U+\delta\sigma_A t f .
$$
Con $\|V\|_R^2=n^{-1}\sum_J D_R|V|^2$, se tiene
$$
              \mathbb E\|T(F-\mathbb E(F\mid t))\|_R^2\ll1 .             \tag{17}
$$
En la media previa al último redondeo se usa (15) con $1_U$ y $f$. Para el propio redondeo, centrado tras conocer las clases y $t$, la varianza de cada salida es $\le\sum_h|K(h)|^2\ll1$ por independencia y Plancherel. Se suma con $\sum_J D_R/n\le s_R+|R|/n=O(1)$.

Para cada sitio con $Tf(x)\ne0$, la probabilidad en $t$ de que $|T\mathbb E(F\mid t)(x)|<k^{-1}\delta\sigma_A|Tf(x)|$ es $\le1/k$ por longitud de un intervalo. Por ello, salvo masa de primos de esperanza $\le2s_R/k$, sobrevive al menos la mitad de la energía recortada inicial de cada fila al quitar los sitios de ese suceso. En las filas supervivientes con $J_p(f)>k^8$ resulta
$$
               J_p(\mathbb E(F\mid t))\ge \sigma_A^2 k^4/2 .
$$
Se usó $\min(a^2 z,M)\ge a^2\min(z,M)$ para $0\le a\le1$. Por (17) la masa esperada donde el error sin recortar en media cuadrática de la fila excede $k^2$ es $O(k^{-2})$. Fuera de esa excepción, el error en la raíz de la media recortada es $\le k$ por contracción. Se concluye que $J_p(F)\to\infty$ uniformemente fuera de una masa que tiende a cero en probabilidad. El número esperado de borrados es $\le 2n/k$. Por Markov se puede pedir que sean $\le n/\sqrt{k}$ con probabilidad tendente a uno. Por (16) hay una constante $C_1$ tal que la energía agregada previa es $\le C_1$ con probabilidad al menos $3/4$. Junto con $w\ge c_0$ y tomando, por ejemplo, un umbral de masa excepcional $O(k^{-1/2})$, quedan realizaciones que cumplen todo simultáneamente. Esto termina el teorema.

Esta equivalencia no afirma que la máscara pueda codificarse eligiendo otras clases enteras. Identifica una obligación adicional de cualquier argumento que admita errores arbitrarios de soporte $o(n)$ en la señal de los simples.

## 5. Frecuencias reutilizadas en muchas filas con una sola entrada

**Teorema.** Retiro (12). Sean $b_p'\ge0$ amplitudes objetivo, una por cada $p\in R$, y $\varepsilon>0$ fijo. Si
$$
                 \sum_{p\in R}\frac{(b_p')^2}{p}
                             \le n^{-\beta-\varepsilon},               \tag{18}
$$
existe una sola entrada real $|f|\le1_U$ tal que, simultáneamente para **todo** $p\in R$,
$$
         \#\{x\in E_p: |Tf(x)|\ge b_p'\}\ \ge\ (1-o(1))n/p.             \tag{19}
$$
En particular $J_p(f)\ge(1-o(1))\min((b_p')^2,M)$ para cada $p$. El error es uniforme en las clases, primos y amplitudes. Si además
$$
                 2(v+h_0)+r_1<1+\alpha,\qquad h_0=\max(d,r_1),           \tag{20}
$$
para **cualesquiera** clases iniciales de $A,C,R$ se puede tomar $f=f_*1_{I\setminus Z'}$ con $Z'\subseteq P_A$, $|Z'|=o(n)$.

El ejemplo sin recorte de [B-279 §8](../operador_suave/informe.md) concentra en un sitio. En el anexo C del [dictamen sobre B-279](../../reviews/lectura_suave/informe.md), pendiente de revisión separada, se ensaya el adjunto con una onda por fila y una entrada que cambia con el primo, respetando los demás ceros. Aquí se usa el adjunto con variables independientes **por sitio** y se conserva la misma variable en una intersección. No se usa el anexo como lema.

### 5.1. La energía del núcleo fuera de cero

Sea $P=n^{b_0}$. Para $h\ne0$, inversión de Möbius en las raíces primitivas da
$$
 K(h)=\frac{(N-|h|)_+}{N^2}
       \sum_{\substack{d'\le P\\d'\mid h}} d'
              \sum_{j\le P/d'}\mu(j) W(\log_n(jd')) .
$$
En efecto la suma sobre todas las raíces de orden divisor de $q$ vale $q1_{q\mid h}$. En consecuencia
$$
 \max_{h\ne0}|K(h)|\le n^{b_0-\alpha+o(1)},\qquad
       H_K=\sum_{h\ne0}K(h)^2=n^{-\beta+o(1)} .                       \tag{21}
$$
La primera cota usa que el número de divisores de $1\le |h|\le N$ es $n^{o(1)}$. Para todo $\delta'>0$ se obtiene la cota $O_{\delta'}(|h|^{\delta'})$ multiplicando $a+1\le p^{a\delta'}$ en potencias de primos suficientemente grandes y absorbiendo los supremos finitos de $(a+1)/p^{a\delta'}$ para los demás. Al sumar la primera cota al cuadrado queda la superior para $H_K$.

Para la inferior, escojo $t<b_0$ arbitrariamente próximo a $b_0$, $t>0$, con $W(t)\ne0$. En un pequeño intervalo fijo de exponentes $(t,t+\eta]$ el módulo del peso está separado de cero. Hay $\gg n^t$ primos allí por la masa recíproca de Mertens. Por tanto los cuadrados de los pesos de **todos los centros** suman $\gg n^{2t}$ contando los numeradores. La síntesis de esos pesos en los enteros $1\le h\le\lfloor N/2\rfloor$, incluyendo toda la lista del símbolo, tiene suma de cuadrados $\gg N n^{2t}$ por la cuenta de Gram del §3, con $Q=P$ y $P^2\log n=o(N)$. El factor triangular vale $\ge1/(2N)$ en ese tramo. Esto prueba (21) al acercar $t$ a $b_0$. También $|K(0)|\ll P^2/N$ directamente. Así $\sum_h K(h)^2=n^{-\beta+o(1)}$. Apartar $h=0$ antes de acotar el máximo en (21) es esencial.

### 5.2. Una estimación del efecto de los sitios prohibidos

Defino la probabilidad $\nu(h)=1_{h\ne0} K(h)^2/H_K$. Se cumple $\sum_h\nu(h)^2\le\max_h\nu(h)\le n^{-\alpha+o(1)}$. Para $V=U$ afirmo que, salvo $o(n/p)$ sitios de **cada** fila $E_p$, se tiene
$$
               \sum_{y\in V} K(x-y)^2\ \ge\ c_V H_K                      \tag{22}
$$
con $c_V>0$ fijo. En (20) lo mismo vale para $V=P_A$.

Para probarlo trato primero $D_R$ y, en el segundo caso, $D_A$ y $D_A(D-1)$, como funciones periódicas en todos los enteros. Sus coeficientes constantes son $s_R,s_A,s_A s_{A\cup C\cup R}-\sum_{p\in A}p^{-2}$ respectivamente. En la última función cada pareja distinta da la serie de un solo residuo módulo el producto, con coeficientes de módulo el recíproco del producto. En denominador reducido $q>1$ los coeficientes agrupados son $O(1/q)$. Para dos factores hay a lo sumo dos órdenes y para un factor se suma el recíproco del otro, de suma acotada. Los denominadores son $\ge n^{j_0}$ y $\le n^{v+h_0}$, con $j_0=\min(u,r_0)$. Para $D_R$ solo hacen falta los de $R$.

Sea un bloque $Q<q\le2Q$ de términos no constantes. Sobre sus fracciones reducidas la suma de $|\widehat\nu|^2$ es $\ll(N+Q^2\log n)\sum_h\nu(h)^2$ por la cuenta dual de Gram del §3 en el soporte de $\nu$. Tras convolucionar con $\nu$, la media de cuadrados en $I$ de la parte de ese bloque es por la cuenta directa
$$
  \ll (1+Q^2\log n/n) Q^{-2} (N+Q^2\log n)n^{-\alpha+o(1)}.
$$
Al sumar en norma dos sobre los $O(\log n)$ bloques y cuadrar, el error cuadrático respecto de la constante es $\le n^{-\rho+o(1)}$ con
$$
 \rho=\min(2j_0,\alpha,1+\alpha-2(v+h_0)).
$$
Al tratar solo $D_R$ se puede tomar $\rho_R=\min(2r_0,\alpha)$ porque $2r_1<1$. Se cumple $\rho_R>r_1$, y (20) garantiza $\rho>r_1$. Por Chebyshev el número de sitios con error mayor que cualquier constante fija positiva es $o(n^{1-r_1})$, simultáneamente suficiente para todas las filas.

En $J$ no faltan retardos por los extremos de $I$. Para $U$ uso $1_U\ge1-D_R$ en $I$. Para los simples positivos uso $1_{P_A}\ge D_A-D_A(D-1)$ en $I$, válida grado por grado. Ambas minoraciones tienen término constante separado de cero por $s_{A\cup C\cup R}<1$ con margen y $s_A\to\log(v/u)>0$. Se obtiene (22).

### 5.3. Construcción simultánea

En $Y=\bigcup_{p\in R}E_p$ pongo $b(x)=\max_{p:x\in E_p}b_p'$ y fuera de $Y$ pongo $b(x)=0$. Sean $\epsilon_x$, $x\in Y$, variables independientes uniformes en $[-1,1]$. Para $V=U$ o $P_A$ según el caso, defino
$$
    v_y=\frac{n^{\varepsilon/4}}{H_K}\,1_V(y)
                    \sum_{x\in Y}\epsilon_x b(x)K(x-y).
$$
Podemos disminuir $\varepsilon$ hasta que $0<\varepsilon\le1$. Para todo $y\in V$ la suma de $b(x)^2$ en $|x-y|<N$ es a lo sumo
$$
       \sum_{p\in R}(2N/p+1)(b_p')^2
                      \le3N n^{-\beta-\varepsilon}
$$
por (18) y $p<N$. No aparece $K(0)$ pues $V\cap Y=\varnothing$. Por (21) la suma de cuadrados de los coeficientes de las variables independientes en $v_y$ es a lo sumo
$$
 \frac{n^{\varepsilon/2}}{H_K^2}\,
          n^{2b_0-2\alpha+o(1)}3N n^{-\beta-\varepsilon}
                       \le n^{-\varepsilon/2+o(1)}.
$$
Por la cota exponencial para sumas independientes acotadas y unión en $y$, con probabilidad tendente a uno $\max |v_y|\le\delta=n^{-\varepsilon/8}$. En todos los usos de esta cota basta observar que para una variable centrada en $[-a,a]$ la convexidad da $\mathbb E\exp(tX)\le\cosh(ta)\le\exp(t^2a^2/2)$. Al multiplicar y optimizar se obtiene para el módulo de la suma la cola $2\exp(-z^2/(2\sum a^2))$ a umbral $z$.

Para $V=U$ la entrada provisional es $f'=v$. Para $V=P_A$ tomo
$$
         f'=f_*+(a_n/s_A)(v-2\delta 1_{P_A}).
$$
En cada $x$ que cumple (22), con $b(x)>0$, el coeficiente de $\epsilon_x$ en $Tf'(x)$ es al menos $c n^{\varepsilon/4}b(x)$ con $c>0$ fijo por (22) y $a_n/s_A$ separado de cero. Condicionando en las otras variables, la probabilidad de $|Tf'(x)|<n^{\varepsilon/8}b(x)$ es $O(n^{-\varepsilon/8})$, por longitud del intervalo. La estimación precede a la condición sobre $\max|v_y|$.

Para que la fracción de fallos sea $o(1)$ simultáneamente en todas las filas, parto $J$ en tramos consecutivos de $5N$ sitios salvo el último. Cada valor de salida en un tramo usa variables aleatorias a distancia $<2N$ del tramo. Los recuentos en los tramos de índice par son independientes entre sí y también lo son los de índice impar entre sí. Para un primo $p$, cada recuento en un tramo es $\le 5N/p+1$ y la suma de cuadrados de estas cotas es $O(nN/p^2)$. Una desviación de $(N/n)^{1/4}n/p$ en cada paridad cuesta probabilidad $\le 2\exp(-c'\sqrt{n/N})$. Cabe la unión en ambas paridades y en todos los primos. Las excepciones de (22) y la diferencia entre $|E_p|$ y $n/p$ cuestan $o(n/p)$ uniformemente. Así se puede fijar una realización con los recuentos indicados y $\max|v_y|\le\delta$.

En el primer caso esto prueba (19). En el segundo, en cada simple de $P_A$ se tiene la amplitud original multiplicada por $1-2\delta+v_y\in[1-3\delta,1-\delta]$. Borro cada uno independientemente con probabilidad $2\delta-v_y$ para que la entrada final $f$ tenga esperanza $f'$. En cada sitio de $Y$ que cumple (22), la varianza de $Tf(x)$ para este último sorteo es comparable con $\delta H_K$ por independencia, la positividad uniforme de $a_n/s_A$ y la exclusión de $h=0$. Pongo $s_0=\sqrt{\delta H_K}$.

Si $b(x)\ge n^{-\varepsilon/32}s_0$ y el sitio pasó la prueba provisional, para que $|Tf(x)|<b(x)$ haría falta un error $\ge \tfrac12 n^{3\varepsilon/32}s_0$, de probabilidad $O(n^{-3\varepsilon/16})$ por Chebyshev. Para $0<b(x)<n^{-\varepsilon/32}s_0$ uso la siguiente cota elemental. Si una suma $Z=\sum_j c_j B_j$ de Bernoulli independientes de parámetros $p_j$ y coeficientes reales tiene varianza $s^2>0$ y $r=\max(a,\max_j|c_j|)$ con $a>0$, entonces
$$
                     \sup_z\Pr(|Z-z|\le a)\ll r/s .
$$
En efecto $\int_{-1}^1(1-|t|)e(tu)\,dt=(\sin(\pi u)/(\pi u))^2$ por integración, con valor uno en cero, y esta función es $\ge4/\pi^2$ para $|u|\le1/2$. La aplico a $u=(Z-z)/(2r)$. Para $|\xi|\le1/(2r)$, el módulo de la función característica en convención $e$ está acotado por
$$
 \prod_j (1-4p_j(1-p_j)\sin^2(\pi c_j\xi))^{1/2}
                  \le \exp(-8s^2\xi^2).
$$
La integral tras $\xi=t/(2r)$ cuesta $O(r/s)$. En nuestra aplicación $a=b(x)$, $s\asymp s_0$ y $\max |c_j|/s_0\ll n^{-\alpha/2+\varepsilon/16+o(1)}=o(1)$ por (21). Así la probabilidad de fallo también es $o(1)$ para las amplitudes pequeñas, uniformemente en el valor previo.

Los recuentos del segundo sorteo tienen de nuevo independencia entre tramos de la misma paridad, ahora por el radio $N$ del núcleo, condicionando en toda la entrada provisional ya fijada. La misma cota de desviación conserva (19) a la vez en todas las filas. El número esperado de borrados es $\le3\delta n$. Por Markov se puede pedir $\le6\delta n$ simultáneamente. Esto termina la construcción.

### 5.4. Tamaño de las familias y contraste con la elección por separado

Tomemos $b_p'=LG$ en $S$ y cero fuera. Sirve cualquier $S$ con $M s_S\le n^{-\beta-\varepsilon}$. Por ejemplo
$$
\begin{gathered}
 (u,v,b,c,d,\alpha,r_0,r_1)
    =(0{,}368,0{,}370,0{,}372,0{,}38,0{,}39,0{,}998,0{,}374,0{,}377),\\
 b_0=b,\quad \beta=0{,}254,\quad\theta=0{,}110,\quad
      r_0-\beta-\theta=0{,}010,\qquad \rho=0{,}478 .                    \tag{23}
\end{gathered}
$$
Puede usarse $W$ de (33) de B-279. Se cumplen (12) y (20). Para $|S|\le n^{0{,}009}$ vale (18) con $\varepsilon=0{,}001$ incluso con $L=\log n$. Se obtiene $J_p(f)\ge(1-o(1))M$ para **todos** los primos de $S$ con la misma máscara binaria, sobre cualquier sistema de partida. En particular, eligiendo las clases de $R$ con centro común, la suma total sigue siendo $O(1)$ por §3. La saturación en este conjunto y la acotación para una masa fija coexisten.

Tomando un solo $p$, la variante sin máscara da amplitud $\sqrt{p n^{-\beta-\varepsilon}}$ en $1-o(1)$ de la fila, incluso con todos los ceros y para todo primo. Para comparar, si $p>n^{b_0}$, la cuenta de (14) con una sola fila y toda la lista da
$$
 \sum_{x\equiv z_p\ (p)}|Tf(x)|^2
                   \ll (1/p+n^{-\beta})\sum_y|f(y)|^2 .
$$
Para $p=n^{\sigma+o(1)}$ con $\sigma>\beta$ y todavía $p>n^{b_0}$ coinciden las potencias de la máxima raíz media sin recorte al hacer $\varepsilon\downarrow0$. Esto recupera en ese caso el exponente de [B-279, (23)–(24)](../operador_suave/informe.md) sin excepciones y sin separar entradas complejas. El anexo C citado al comienzo de §5 solo exige una parte de la fila y permite cambiar la entrada con el primo. Aquí se pueden atender varias filas a la vez en el presupuesto (18). Ese presupuesto es suficiente, sin afirmación de necesidad.

## 6. Una consecuencia sobre los grados intermedios

Supongo $2r_1<\alpha$ en este apartado. Si (1) general vale, entonces para cada tabla de $R$ hay un $S$ de masa fija elegido previamente tal que para todo $\varepsilon>0$ fijo
$$
 \frac1n\sum_{x\in J} D_S(x)
   \min\big(D_S(x)(D_S(x)-1),\ M n^{\beta+\varepsilon}\big)
                                \ll_\varepsilon n^{\beta+\varepsilon}. \tag{24}
$$
En efecto se toma $S$ de (2), para el que debe valer (5). En la construcción del §5.3 con $V=U$ pongo en cada sitio de $J$
$$
 b(x)^2=\min\big(M,n^{-\beta-\varepsilon}D_S(x)(D_S(x)-1)\big).
$$
Su suma en cada intervalo de longitud $2N$ es $O(N n^{-\beta-\varepsilon})$, pues contar parejas de $S$ cuesta $O(Ns_S^2+|S|^2)=O(N)$ por el teorema chino y $2r_1<\alpha$. Es la única cota de presupuesto usada al construir $v$. En los sitios que cumplen (22), el suceso $|Tv(x)|\ge b(x)$ tiene probabilidad $1-o(1)$ uniforme incluso en intersección con $\max |v_y|\le1$, por la cota de la unión. Sobre ese último suceso la suma de (5) no excede $2C$. Tomando esperanza y usando positividad se obtiene
$$
              n^{-1}\sum_{x\text{ que cumplen (22)}} D_S(x)b(x)^2
                  \le (1+o(1))\,2C .
$$
La suma se restringe a $x\in J$. En los demás sitios el coste es $\ll M n^{-\rho_R/2+o(1)}=o(1)$ por Cauchy, ya que el segundo momento de $D_S$ es $O(1)$ por parejas y $\rho_R/2>1/e>\theta$. Esto prueba (24).

El exponente de (24) se puede hacer tan pequeño como se quiera al fijar las bandas si $R$ está por debajo de $A$ y se toman $b<c<d<\alpha/2$ suficientemente próximos con $b_0=b$. No se toman bandas móviles en una aplicación a (1). Esta es una **necesidad** para la variante de todas las entradas. No se deduce de (24) el certificado (2)–(3), ni se ha probado (24) en general con $\beta$ arbitrariamente pequeño.

## 7. El certificado se puede comprobar solo entre familias y sitios disjuntos

Supongo $\beta>\theta$, lo que incluye (23). La estricta desigualdad evita usar tasas en (21). La afirmación (1) equivale a la siguiente, con constantes uniformes. Para cada elección de clases de $R$ y todo $n$ grande, se pueden fijar $S\subseteq R$, $Z\subseteq J$, $\omega_y\ge1$ en $U$, con
$$
     s_S\gg1,\quad M\sum_Z D_S\ll n,\quad
      \sum_U\omega_y\ll n,\qquad D_S\le M\text{ en }J\setminus Z ,
$$
de modo que se cumpla (26). Conservo el significado de $S,Z$ en (2). Para $x,x'\in J\setminus Z$ pongo
$$
     B_\omega(x,x')=\sum_{y\in U}
                \frac{K(x-y)K(x'-y)}{\omega_y}.                        \tag{25}
$$
La condición es que **para todas** las parejas de subfamilias disjuntas $P,Q\subseteq S$ y **todos** los conjuntos disjuntos $V,V'\subseteq J\setminus Z$,
$$
 \boxed{\quad
   \left\|\big(\sqrt{D_P(x)D_Q(x')}\ B_\omega(x,x')
                        \big)_{x\in V,\ x'\in V'}\right\|_{2\to2}
                          \ll1 .\quad}                                \tag{26}
$$
Aquí se usan normas euclídeas de conteo. La misma suma en los sitios de entrada en (25) produce todos los productos. La familia, los sitios retirados y los pesos de entrada $S,Z,\omega$ se eligen antes de $P,Q,V,V'$.

**Demostración.** En (2)–(3) se puede agrandar $Z$ con $\{D_S>M\}\cap J$, pues el precio añadido es a lo sumo $\sum_I D_S^2=O(n)$ por parejas. Tomo $\omega_y=1+a_y$. Sea $\mathcal B$ la matriz de columnas indexadas por $y\in U$ y filas indexadas por incidencias $(p,x)$, $p\in S$, $x\in E_p\setminus Z$, con elemento $K(x-y)/\sqrt{\omega_y}$. Por (3) se tiene $\|\mathcal B\|_{2\to2}\le1$. Recíprocamente una cota $O(1)$ de esa norma da (3) con $a_y=\|\mathcal B\|_{2\to2}^2\omega_y$.

En $\mathcal B\mathcal B^*$ la entrada entre $(p,x)$ y $(q,x')$ vale $B_\omega(x,x')$. Restringirla a filas de $P,V$ y columnas de $Q,V'$ da exactamente la norma de (26). Para cada sitio se conservan las coordenadas constantes en las copias de ese sitio, normalizadas por la raíz del número de copias. Las direcciones ortogonales están en el núcleo de la matriz o de su adjunta. Los sitios de grado cero solo añaden ceros. Esto prueba la necesidad.

Para la vuelta, separo los términos con $p=q$. Su matriz forma bloques por primo de norma a lo sumo $\|m\|_\infty^2$ por Plancherel, usando $\omega_y\ge1$. Los términos con $x=x'$ y $p\ne q$ forman bloques por sitio, de norma a lo sumo
$$
    D_S(x) B_\omega(x,x)\le M\sum_h K(h)^2\le n^{\theta-\beta+o(1)}=o(1).
$$
Quedan únicamente $p\ne q$ y $x\ne x'$. Divido los primos en dos partes al azar con monedas justas independientes, y de modo independiente divido los sitios en otras dos partes. Conservo las filas de ambas primeras partes y las columnas de ambas segundas, poniendo ceros fuera. Cada término restante se conserva con probabilidad $1/16$, y ninguno de los ya separados se conserva. La matriz restante es dieciséis veces la esperanza de estas restricciones. Por (26) y la desigualdad triangular queda acotada su norma. Se obtiene la cota buscada para $\|\mathcal B\|_{2\to2}^2$. Esto prueba la equivalencia.

**Ensayo sin pesos en la entrada.** Una condición suficiente más concreta usa $U=I$, $\omega_y=1$ y permite $S=R$, $Z=\{x\in J:D_R(x)>M\}$. En esta variante la matriz de (26) puede usar en lugar de $B_\omega$ el núcleo explícito
$$
 B_0(x-x')=(\kappa_N*\kappa_N)(x-x')
  \sum_{q\le n^{b_0}} W(\log_n q)^2 c_q(x-x'),\qquad
 \kappa_N(h)=(N-|h|)_+/N^2,                                             \tag{27}
$$
donde $c_q(h)=\sum_{0\le a<q,\ (a,q)=1}e(ah/q)$. En efecto (25) en $J$ usa aquí el núcleo completo de símbolo $m^2$. Al conservar solo los cuadrados de los picos individuales se obtiene (27). El error de símbolo es $O(n^{-2\beta})$ porque, tras el pico más próximo, la suma de módulos es $O(n^{4b_0}/N^2)$ y el pico más próximo está acotado. Por Plancherel, también entre conjuntos disjuntos con ambos pesos del lado izquierdo de (26), el error de norma es $O(M n^{-2\beta})=o(1)$. Esta variante basta por inclusión de las entradas con ceros en las entradas sobre $I$. Para $0<|x-x'|<2N$ la cota puntual en (27) es $n^{b_0-\alpha+o(1)}$ por el recuento de divisores de (21) con $W^2$ y $\sum_h\kappa_N(h)=1$. No da el control de norma requerido al sumar todos los términos.

**Primer ensayo siguiente.** En (23), tomar (27) con $S=R$ y ese $Z$. Para un umbral fijo grande $D_0$, basta ensayar (26) en los sitios $D_0<D_R\le M$ en ambos lados. En efecto la parte de $\mathcal B$ de grado $\le D_0$ ya tiene norma $\le\sqrt{D_0}\|m\|_\infty$, y la prueba con las particiones se aplica por separado a la parte restante. El ensayo concreto es acotar el mayor valor singular entre las dos restricciones con las sumas de Ramanujan de **diferencia no nula**, preservando la suma en $q$ y el signo en cada término. Si el máximo crece para esas elecciones, la prueba de fallo del criterio general todavía deberá resistir las elecciones de $S,Z,\omega$ de (25)–(26). El centro común y la saturación de $n^{0{,}009}$ filas por (23) son insuficientes para ese fin.

## 8. Un ensayo de traza con seis primos distintos

En este apartado $r_0>b_0$ y $\beta>1/4$, como en (23). La primera afirmación es determinista. Fijo cualquier tabla y los datos $S,Z,\omega$ de §7. También se permiten $Z$ vacío, $U=I$ y $\omega=1$ sin tope sobre $D_S$. Sea $F$ la matriz de entradas $K(x-y)/\sqrt{\omega_y}$ con una fila por $x\in J\setminus Z$ y una columna por $y\in U$. Pongo
$$
 A_p=F^*\operatorname{diag}(X_p)F,\quad A_\circ=F^*F,\quad
 H_p=A_p-p^{-1}A_\circ,\quad H_S=\sum_{p\in S}H_p .
$$
En particular $\mathcal B^*\mathcal B=\sum_{p\in S}A_p=H_S+s_S A_\circ$ en la notación de §7. Se cumple
$$
 \boxed{\quad
 \sum_{\substack{p_1,\ldots,p_6\in S\\\text{todos distintos}}}
            \operatorname{tr}(H_{p_1}\cdots H_{p_6})
        =\operatorname{tr}(H_S^6)+o(1+\operatorname{tr}(H_S^6)).
       \quad}                                                         \tag{28}
$$
La suma es ordenada, con signos, y el error uniforme. En particular una **cota superior** $O(1)$ de la izquierda basta para (3) si se respetan los presupuestos de (2) y $\sum_U\omega_y\ll n$. No se afirma la vuelta a la cota de traza desde (3).

Como segunda afirmación, si las clases de $R$ son uniformes e independientes en cada conjunto de hasta seis primos, con probabilidad $1-o(1)$ se tiene con $U=I$, $Z=\varnothing$, $\omega=1$, $S=R$,
$$
  \left\|H_R\right\|_{2\to2}=o(1),\qquad
  \sum_{x\in J}D_R(x)|Tf(x)|^2
       \le (s_R+o(1))\sum_{y\in I}|f(y)|^2
          \quad\text{simultáneamente para todo }f.                    \tag{29}
$$
Aquí el error puede tomarse tendiendo a cero con una potencia. Es un resultado sobre la ley indicada. No vale como conclusión determinista para todas las clases, como muestra el centro común sin recortar de B-279.

### 8.1. Una cuenta matricial

Por la cota de una clase del §5.4 y $r_0>\beta$ (pues $\beta<1-2/e<1/e$), $0\preceq A_p\preceq C n^{-\beta}\operatorname{Id}$ y $\|A_\circ\|_{2\to2}\ll1$. Escribo $\|\cdot\|$ para la norma de operador. Los cuadrados de normas de las filas de $F$ son $\le n^{-\beta+o(1)}$ por (21). Así, para $B=\sum_{p\in S} A_p+s_S A_\circ$,
$$
   \operatorname{tr} B\le n^{1-\beta+o(1)},\qquad
   \|B\|\ll 1+\|H_S\|,\qquad
   \sum_{p\in S}H_p^2\preceq C' n^{-\beta}B .                           \tag{30}
$$
Se usa $\sum_J D_S\ll n$ y $(X-Y)^2\preceq2X^2+2Y^2$ para matrices simétricas.

Doy la desigualdad de momentos necesaria. Para matrices simétricas reales deterministas $C_i$, con signos justos independientes $\epsilon_i$ y $V=\sum_i C_i^2$,
$$
        \mathbb E\operatorname{tr}\big[(\textstyle\sum_i\epsilon_i C_i)^6\big]
                       \ll \|V\|^2\operatorname{tr} V .                 \tag{31}
$$
La aplicación $X\mapsto\operatorname{tr}(X^6)$ es convexa. En una base propia de la combinación, cada entrada diagonal a la sexta se acota por la combinación de las sextas de las entradas diagonales. A su vez $(X_{jj})^6\le(X^6)_{jj}$ por Jensen en una base propia de $X$. Se puede reemplazar el signo por una normal estándar $g_i$ a coste absoluto en (31), por Jensen condicionando en los signos y usando $\mathbb E|g_i|>0$.

Sea $G_1=\sum_i g_i C_i$. Para $l=2,3$, integración por partes contra la densidad normal en cada coordenada da
$$
 \mathbb E\operatorname{tr}G_1^{2l}
 =\sum_i\sum_{j=0}^{2l-2}\mathbb E
     \operatorname{tr}(C_i G_1^j C_i G_1^{2l-2-j})
 \le(2l-1)\|V\|\mathbb E\operatorname{tr}G_1^{2l-2}.
$$
En la base propia de $G_1$ se usa
$|\lambda_a|^j|\lambda_b|^{m-j}\le(j|\lambda_a|^m+(m-j)|\lambda_b|^m)/m$
para $m=2l-2$ en los términos con coeficientes $|(C_i)_{ab}|^2$. Al sumar por simetría se obtiene $\operatorname{tr}(V G_1^m)$. Como $\mathbb E\operatorname{tr}G_1^2=\operatorname{tr}V$, resulta (31).

Para matrices simétricas aleatorias independientes $C_i$ con momentos sextos finitos se deduce
$$
    \mathbb E\operatorname{tr}\big[(\textstyle\sum_i(C_i-\mathbb E C_i))^6\big]
            \ll\mathbb E\big(\|V\|^2\operatorname{tr} V\big).           \tag{32}
$$
En efecto, por Jensen se sustituye $\mathbb E C_i$ por una copia independiente $C_i'$ dentro del momento. La ley de la diferencia permite insertar signos justos independientes. Por convexidad en la semisuma con factores dos se separan las dos colecciones con coste absoluto y se aplica (31) condicionando en ellas.

### 8.2. Extraer las etiquetas distintas

Fijo $t\in[0,1]$ y tomo selectores de Bernoulli $\delta_p$ independientes de media $t$. Las matrices $H_p$ permanecen fijas, aun si $Z,\omega$ se habían elegido viendo las clases. Por (32) con $C_p=\delta_p H_p$ y (30),
$$
 R_6=\mathbb E\operatorname{tr}\left[\left(\sum_{p\in S}(\delta_p-t)H_p\right)^6\right]
 \ll n^{1-4\beta+o(1)}(1+\|H_S\|)^2
 \ll n^{1-4\beta+o(1)}(1+\operatorname{tr}H_S^6).
$$
La convexidad de la traza de la sexta potencia da, para $0<\eta<1$,
$$
 t^6\operatorname{tr}H_S^6
 \le\mathbb E\operatorname{tr}\left[\left(\sum_{p\in S}\delta_p H_p\right)^6\right]
 \le(1-\eta)^{-5}t^6\operatorname{tr}H_S^6+\eta^{-5}R_6.
$$
Para la última desigualdad se separan la media y el error como combinación de pesos $1-\eta,\eta$. Con $\eta=n^{-(4\beta-1)/10}$, la diferencia con el primer miembro es $o(1+\operatorname{tr}H_S^6)$. La expresión central es un polinomio en $t$ de grado a lo sumo seis. El coeficiente de $t^j$ es la suma sobre las palabras con exactamente $j$ primos distintos. Interpolando en $t=0,1/6,\ldots,1$ se obtiene (28). Esto descarta los términos con repeticiones **en suma con signo**, sin acotar la suma de sus módulos.

Para (29) supongo primero independencia completa de las clases, con $F$ fijo como en (29). Se cumple $\mathbb E A_p=A_\circ/p$. Por (32) con $C_p=A_p$, $\sum_p A_p^2\preceq C n^{-\beta}B$ y (30),
$$
  \mathbb E\operatorname{tr} H_R^6
      \ll n^{1-4\beta+o(1)}(1+\mathbb E\operatorname{tr} H_R^6)
      \quad\Longrightarrow\quad
  \mathbb E\operatorname{tr} H_R^6\le n^{1-4\beta+o(1)} .
$$
La esperanza de la izquierda es la misma con independencia y uniformidad hasta seis etiquetas, al desarrollar el producto. El resto se sigue de $\|H_R\|^6\le\operatorname{tr}H_R^6$, Markov y $\|m\|_\infty\le1+o(1)$. Esta prueba no da (29) condicionando en elecciones excepcionales. En (28) queda precisamente la suma de séxtuplas distintas para las tablas que se pueden adaptar a la concentración.

## 9. Relevo, procedencia y controles

**Alcance.** Son pruebas escritas de autor a la espera de revisión independiente. El único criterio que se usa para la mejora del #688 es el de §3 y su hipótesis sigue abierta. El avance de §2 es eliminar la dependencia del subconjunto respecto de la entrada y el recorte de amplitud del operador a costa de una diagonal y un presupuesto de sitios. Por §§5 y 7 no basta introducir dos filas, ni una potencia pequeña de filas, ni basta descartar un centro común. El primer obstáculo concreto es controlar entre familias distintas los productos de (25) con diferencias no nulas, o detectar una concentración que sobreviva a toda selección admisible. El ensayo propuesto al final de §7 especifica el núcleo, la elección de las franjas, las dos restricciones y qué descartaría un fallo. El de §8 conserva la suma con signos y señala qué parte no detecta una prueba basada solo en clases independientes.

**Antecedentes.** Partí del [autor de B-279](../operador_suave/informe.md), el orquestador, y de su [revisión por Codex](../../reviews/lectura_suave/informe.md), con el [alcance adoptado](../operador_suave/alcance.md). Leí íntegramente esa prueba y esa revisión, incluida la propuesta de masa recíproca seleccionable y el ensayo del anexo C. No tomo los anexos del revisor como premisas. Para la aplicación de §3 cotejé la prueba finita de [B-253](../copias_filas/informe.md) y el argumento elemental sobre primos del comienzo de [B-259 §2](../espectro_farey/informe.md). Los apoyos clásicos restantes son el teorema chino del resto, Plancherel, Brouwer en dimensión finita y desigualdades elementales de integración y probabilidad. El redondeo, la comparación de máscaras y la reducción de trazas se justifican aquí.

Para contraste consulté los alcances de la ficha y las partes pertinentes de las pruebas sobre análisis de filas y ondas. [B-278](../todos_denominadores/alcance.md) descarta una norma fuerte de convolución, ausente de (3). [B-273](../energia_breve/alcance.md) trata otra clase de señales y otro operador, por lo que su obstrucción a una selección previa no decide §2. [B-266](../operador_filas/alcance.md) usa un recorte de grado y sumas de sitios con marcas. [B-275](../ondas_exactas/alcance.md) mide cruces en ventanas, con normalización y entradas distintas de (28). Ninguno de estos contrastes añade una hipótesis de independencia a las afirmaciones deterministas. Para el reparto se cotejaron las instrucciones locales, el estado, el resumen del obstáculo, la ficha, los relevos y los antecedentes del diario y de la tabla de intentos. No hay revisión externa, intervención en el catálogo, uso de servicios externos ni formalización en Lean.

**Cálculo.** [verificar.py](verificar.py) usa enteros y fracciones de la biblioteca estándar, con fallos explícitos. Verifica los exponentes racionales de (23) usando una suma inferior para $e$. En dos ejemplos de Gram se contrastan 525 formas sobre vectores de prueba, 424 con holgura, y 468 casos de selección y entradas ternarias. Hay un caso de energía cero, topes por debajo, encima e iguales a la energía positiva y filas que comparten todos sus sitios. En 5000 combinaciones de malla, tope y fila, las cuatro ramas del criterio determinista de redondeo aparecen 625, 301, 2464 y 1610 veces. La malla no simula una ley gaussiana.

Se comprueban la covarianza sobre las 105 tablas de clases para $3,5,7$, las cuentas de simples y parejas con un núcleo aritmético en $n=1507$, 1404 identidades del adjunto y cotas de intervalo condicional con una sola variable en sitios compartidos, las 256 máscaras de ocho simples positivos y la cuenta de parejas en un centro de cinco primos. En 1024 particiones se verifica la separación de las dos diagonales de §7. Para §8 se comparan las $6^6$ palabras de seis matrices simétricas de orden dos con los 64 selectores en los siete valores de interpolación. La suma de las trazas en las palabras de seis etiquetas distintas es $-2064$, frente a $5976$ en módulos. Este caso finito solo comprueba la extracción de coeficientes con signo. Ninguno de los ensayos numéricos certifica estimaciones asintóticas.

La falsación elimina el factor de recorte de sitio al construir el peso de (6), en dimensión dos, con vectores coordenados, filas $(1,1),(2/3,-2/3)$, $n=8$, etiquetas $3,2$ y $M=1$. Las energías $2,8/9$ quedan a ambos lados del umbral. La diagonal falla ya en $(-2,-2)$.

**Reproducción desde la raíz de la copia**, con Python 3.12.14 y Git 2.56.1, en Bash sin salida automática al primer código no nulo.

```bash
for f in research/packets/{operador_suave,todos_denominadores,energia_breve,operador_filas,ondas_exactas,copias_filas,espectro_farey,filas_recortadas}/verificar.py research/reviews/lectura_suave/control.py
do
  python3 -B "$f"
  python3 -B -O "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f" --self-test
done
git diff --check
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/filas_recortadas --allow-no-receipt --strict-warnings
```

En las 36 ejecuciones comprobé la salida normal con prefijo `CONTROL_OK` y código 0, la negativa con prefijo `VIOLATION:` y código 10, la igualdad byte por byte al activar `-O` y la salida de errores vacía. Con límites de 8 segundos por ejecución y 2 000 000 000 bytes de espacio de direcciones, el máximo observado fue inferior a 3 segundos y el control propio tardó menos de un segundo. Estas fueron sus dos salidas.

```text
CONTROL_OK exponentes ('127/500', '11/100', '239/500', '1/100') Gram ((25, 0, 36), (500, 424, 432), (625, 301, 2464, 1610)) covarianza, núcleo, máscaras, centro, cortes, trazas ((36, 105, 7, 47, 2), (236, 156, 5, 127, 1404, 984), (8, 5, 7, 256), (5, 188, 84), (1024, 700, 50, 12, 82), (7, -2064, 5976, 730))
VIOLATION: diagonal del punto fijo (-2, -2) 16/11 12/11
```

Sin incidencias en `git diff --check`. El control público indicó `Control local OK` con 2591 archivos, 482 módulos, 272 lemas y objetivos, 141 investigaciones y 4 reservas. El filtro del paquete dio `RESULT: PASS (0 error(s), 0 warning(s))` sobre el verificador. Se ejecuta sin recibo y sin manifiesto de constantes. Comprueba el programa estáticamente y no valida la prueba matemática.

**Huellas SHA-256.** Sin remoto configurado. Al cotejar la referencia local `main` en `e36846d305aa3268b0a9486bd89dd57261059cbe`, versiones 102/13/198, la ficha B-283, sus fuentes y los antecedentes siguientes seguían idénticos a los de esta copia. Se incluye al final el programa nuevo, cuya huella solo corresponde a la entrega.

```text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
3f0942e52353f1958ea71a02968033673fa831ffcc8e2f9bb7714a10956b0f2c  research/packets/operador_suave/alcance.md
3a15c6757b9dd9e02d9b8675139268e96d0185d9c926bfc2d643ec104dfe88a8  research/reviews/lectura_suave/informe.md
2fc746060b0c5c1305f06a7a26f28ab3efb479526446046e7b94117a450273dc  research/packets/todos_denominadores/alcance.md
5c9108a1a6b0245bd0b8b47778ab1518462b06ba17d8d4083a11ed727b0984a4  research/packets/energia_breve/alcance.md
8a3de62451d732e9f9636c3c28465ca8aada29d8627c0117e0cccfc7a738dd2b  research/packets/operador_filas/alcance.md
8b9006a5be1f0138b1df9e48b6120adf4cae45d3d93b02fe21b98fd4d819298a  research/packets/ondas_exactas/alcance.md
eb172ecd24f4f71fb24eca11b03a08e01d578729b0a9ecd40e510f4d7ae451a7  research/packets/operador_suave/verificar.py
8036632c00a5beb36560d046b8242171ed4df13dabf4109654c8c10f7ce87dc9  research/packets/todos_denominadores/verificar.py
b31285cd43abd35e9713bb1e3027ddf372155a529c8c6c0d083684b48c2afbd2  research/packets/energia_breve/verificar.py
1ad56da9018b9b67d90b7c08ca5fd7be23b8a0eb5d75df7720d209396e3bfda1  research/packets/operador_filas/verificar.py
0c5436f387e7825dac7d218aee05c31cc10acefd05d7d4449bf0a8f0ded56c79  research/packets/ondas_exactas/verificar.py
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4  research/packets/copias_filas/verificar.py
488fca6078fef993845ff0f48a8002e24722447130463dc2123f89d3205c92b2  research/packets/espectro_farey/informe.md
d3d23c24f6b47c04d9f27c1900d39cb386002404f91c4ca70c4b940c583ca57d  research/packets/espectro_farey/alcance.md
9cbb11c121a12e7e0ee36f9f5475c116a4f9f29d99d73247b2fd36e2d51532db  research/packets/espectro_farey/verificar.py
2d9cb6b9d1093da9857d3ddbffe74399f7211e1ebd028ac37aa76d537fc49ec2  research/packets/operador_suave/informe.md
f1154041c9fb0fe99ef83c8008ada28a1f07c9f5c26b39122228544ef7a89121  research/packets/operador_filas/informe.md
cca08c0fc65dd11fc288619f20ce4701558764f8eae26e974c5322ed51259553  research/packets/ondas_exactas/informe.md
9804e8490ed9775c371766a998f946da8098835eb3154c45be82d8e57a17d5e4  research/reviews/lectura_suave/control.py
95c556cc05fcf897d31a5d1d46cfa362ea44e81b9193288f8f12bae61ed3192b  research/packets/todos_denominadores/informe.md
4bb189e5ffb3b6ef13b3f9c35a0852c2c0d1b18eb7cd2f9c3c74f77c8b76733a  research/packets/tercero_recortado/informe.md
188e5046b7ef7f5e8675ea380ae43dba00a1cf56c3de7cab85601ccb994ae9e0  research/packets/filas_recortadas/verificar.py
```
