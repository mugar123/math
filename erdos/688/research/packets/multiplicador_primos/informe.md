# B-270 · Un ensayo con multiplicadores de Fourier que no depende de las clases elegidas

Orquestador, 27 de diciembre de 2026 UTC. Lote 130. Base `ae9cbb99faebfcac733f72d2f7b836e272b86813`, copia `a97754ad8e594f7f210c698ba10aff6a449be7a5`, versiones 91/13/168. Argumento de autor.

**Pregunta.** ¿Se puede excluir la pérdida sublineal separando los denominadores primos mediante un operador lineal acotado? Partí de la casi igualdad de [B-266, §1](../operador_filas/informe.md) y de las réplicas de una clase de [B-259](../espectro_farey/alcance.md). El propósito es reemplazar una estimación uniforme sobre todas las asignaciones por la construcción de **un solo núcleo** en cada tamaño, sin ofrecerle las clases. El primer ensayo fue la proyección sobre las frecuencias racionales exactas. La falsación comprueba si el cuarto momento permite interpolar en la escala del problema.

**Avance y límite.** Basta una diferencia de muestreo en el promedio de los numeradores. Incluso basta un exceso de energía sobre una fracción de los numeradores, sin condición sobre el signo ni sobre el símbolo en el resto. Doy una desigualdad cuantitativa que prueba la reducción. En la escala de soporte $o(n)$ la vía solo puede funcionar en un intervalo de exponentes estrictamente entre $2$ y $e$. En $2$ sí hay núcleos con la diferencia requerida, pero el paso desde una entrada acotada a una salida controlada sobre un conjunto pequeño ya no se sigue de la norma. No se ha construido aquí la familia necesaria en el intervalo abierto.

## 1. Resultado

Sea $2<r<\infty$ fijo y $\delta=1/2-1/r$. Un núcleo $K:\mathbb Z\to\mathbb C$ tiene soporte en $[-R,R]$, $1\le R\le n/4$. Escribo
$$
      T_K f(x)=\sum_j K(j) f(x-j),\qquad
      M=\|T_K\|_{\ell^r(\mathbb Z)\to\ell^r(\mathbb Z)},\qquad
      m(\xi)=\sum_j K(j)e(-j\xi),\quad e(t)=\exp(2\pi i t).
$$
Fijo $1/e<u<v<1/2$ y $A=\mathbb P\cap(n^u,n^v]$. Pongo
$$
 \mathcal B_A(K)=\sum_{p\in A}\frac1p
        \left|\frac1p\sum_{a=0}^{p-1}m(a/p)-\int_{\mathbb T}m\right|
   =\sum_{p\in A}\frac1p\left|\sum_{\substack{j\ne0\\p\mid j}}K(j)\right|.
$$
Las integrales en el círculo tienen masa uno. La igualdad es la ortogonalidad aditiva. El numerador cero se puede quitar, sin renormalizar, con error a lo sumo $M\sum_p1/p^2$.

Elijo $c,d$ fijos con $\max(v,1/r)<c<d<1/2$ y el conjunto auxiliar $C=\mathbb P\cap(n^c,n^d]$. En $\mathcal P=A\cup C$ escojo **una clase arbitraria** $b_p\bmod p$ por primo y defino en $I=[1,n]\cap\mathbb Z$
$$
 I_p(x)=1_{x\equiv b_p\bmod p},\quad D=\sum_{\mathcal P} I_p,\quad
 H=\{D\ge2\},\quad w=\frac1n\sum_I(D-1)_+ .
$$
Los indicadores de congruencia también se usarán en toda la recta, indicándolo en cada uso. Para algún $\sigma>0$ dependiente solo de los parámetros fijos, uniformemente en todas las clases y **todos** los núcleos,
$$
 \boxed{\quad \mathcal B_A(K)\ \ll_{u,v,c,d,r}
          M\big(w^\delta+(R/n)^\delta+n^{-\sigma}\big).\quad}           \tag{1}
$$
Para $1\le R\le n/8$ se deduce
$$
 \boxed{\quad
 \sum_{p\in A}\frac1p\left|
    \frac1p\sum_{a=0}^{p-1}|m(a/p)|^2-\int_{\mathbb T}|m|^2
       \right|
    \ll M^2\big(w^\delta+(R/n)^\delta+n^{-\sigma}\big).
 \quad}                                                               \tag{2}
$$

**Consecuencia que bastaría para el #688.** Para unos $r,u,v$ fijos como arriba bastaría construir para todo $n$ grande un $K=K_n$ con $R=o(n)$, $M\le1$ y $\mathcal B_A(K)\ge\eta>0$. También bastaría, en lugar de la última condición,
$$
 \int |m|^2=o(1),\qquad
          \sum_{p\in A}\frac1{p^2}\sum_{a=1}^{p-1}|m(a/p)|^2\ge\eta.    \tag{3}
$$
En particular sirve $|m|\ge\eta_1>0$ en cualquier conjunto de fracciones de masa $\sum_{(p,a)}1/p^2\ge\eta_2>0$, manteniendo el control de integral. La elección del operador puede ignorar las clases, las dos condiciones solo hablan de los primos y las frecuencias. Se puede reemplazar la cota 1 por cualquier constante fija reescalando $\eta$.

En efecto (1) o (2) impondría $w\ge\eta'>0$ para toda elección y todo $n$ grande. El exceso de incidencias es monótono al agregar clases. Para cualquier exponente fijo $0<t<1/e$ suficientemente próximo a $1/e$ se tiene $-\log t-1<\eta'$. Están disponibles ambas franjas y, por Mertens y el redondeo de a lo sumo una posición por primo, la capacidad por entero es $-\log t+o(1)$, insuficiente para cubrir. De ahí $\limsup\varepsilon_n\le t<1/e$. Encontrar los núcleos solo en una subsucesión arbitraria no da esa conclusión.

## 2. Dilataciones para promediar los numeradores

Normalizo primero $M=1$, omitiendo el caso trivial $K=0$. Si $r'=r/(r-1)$, entonces
$$
  \|K\|_{r'}\le1,\qquad \sup_\xi|m(\xi)|\le1,\qquad \|T_K\|_{\ell^2\to\ell^2}\le1.        \tag{4}
$$
Para la primera cota evalúo en un sitio y uso dualidad en la entrada. Para la segunda pruebo la onda $e(x\xi)$ en intervalos cada vez mayores y descarto los $R$ sitios extremos de cada lado. La tercera es Parseval.

En cada $\mathbb Z/p\mathbb Z$ pongo
$$
 k_p(a)=\sum_{j\equiv a\ (p)}K(j),\qquad B_p=k_p(0)=\frac1p\sum_{a=0}^{p-1}m(a/p).
$$
El operador periódico de convolución por $k_p$ tiene norma $\le1$ en $\ell^r$ con medida de conteo. Basta repetir una entrada periódica muchas veces, cortar en un número entero de periodos y aplicar el mismo descarte de extremos para $p,K$ fijos. Por tanto
$$
                 \|k_p\|_{\ell^{r'}(\mathbb Z/p\mathbb Z)}\le1.          \tag{5}
$$
No se sustituye aquí la norma del núcleo por la suma de módulos sobre la recta.

Para $1\le t\le L<\min\mathcal P$ sustituyo $K(j)$ por una masa igual en $tj$. Sea $T^{[L]}$ la media de esas $L$ convoluciones. Su norma en $\ell^r$ y en $\ell^2$ es a lo sumo uno, pues para el dilatado individual se separan las clases módulo $t$ y se aplica $T_K$ en cada una. Si $k_{p,L}$ es el núcleo periódico resultante, entonces
$$
 k_{p,L}(0)=B_p,\qquad
 \boxed{\quad \left(\sum_{a\ne0\bmod p}|k_{p,L}(a)|^2\right)^{1/2}
             \le L^{-\delta}.\quad}                                   \tag{6}
$$
En efecto, para $a\ne0$ se obtiene $L^{-1}\sum_{1\le t\le L}k_p(t^{-1}a)$, una convolución en el grupo multiplicativo de los residuos no nulos. Por Young con medida de conteo, $1/r'+1/b=1+1/2$, el segundo factor tiene norma $L^{1/b-1}=L^{-\delta}$ en $\ell^b$. Para recordar esa desigualdad, con $j=r'$, $l=b$ se descompone $|uv|$ en $|u|^{j/2}|v|^{l/2}$, $|u|^{1-j/2}$ y $|v|^{1-l/2}$. Se aplica Hölder en la variable de convolución con exponentes de recíprocos $1/2,1/j-1/2,1/l-1/2$, se eleva al cuadrado y se suma en los resultados. El primer factor da el producto de las dos sumas de potencias, lo que junto con los otros factores prueba $\|u*v\|_2\le\|u\|_j\|v\|_l$. Esto explica el punto estricto $r>2$ en (6). No hace falta ninguna hipótesis de distribución de los enteros $1,\ldots,L$ en ese grupo.
## 3. Separar las frecuencias y las posiciones

Escribo $s_E=\sum_{p\in E}1/p$, $s=s_{\mathcal P}$. En nuestras franjas ambas masas tienen límites positivos y $s=O(1)$. Para una familia de coeficientes complejos $|\alpha_p|\le1$ pongo
$$
 D_\alpha=\sum_p\alpha_p I_p,\qquad
 b_\alpha=\sum_p\alpha_p/p,\qquad
 E_J F=\frac1n\sum_{x\in J}F(x),\qquad \rho=n^{2d-1}+n^{-u}.
$$
En particular la normalización de $E_J$ es por $n$ en todo intervalo $J\subseteq I$. Sobre $H$ las sumas se comportan en media cuadrática de una forma que no se obtiene del primer momento. Para todo tal $J$,
$$
  \left| E_J 1_H |D_\alpha|^2
       -\frac{|J|}n|b_\alpha|^2\right|\le 2w+O(\rho).                  \tag{7}
$$
La diagonal cuesta $\le E_I 1_H D\le2w$. Los términos fuera de la diagonal solo viven en $H$ y se cuentan sobre todo $J$ por el teorema chino de los restos. El total de los redondeos es $O(n^{2d-1})$. Al completar $|b_\alpha|^2$ se agrega a lo sumo $\sum1/p^2\le s n^{-u}$. Este es el cálculo de equilibrio usado en [B-196](../choque_entre_bandas/alcance.md) y en [B-266, (13)](../operador_filas/informe.md), escrito para un intervalo interior.

Elijo $L$ entero tal que $1\le L<\min\mathcal P$ y $LR\le n/4$. Pongo $J=[1+LR,n-LR]\cap\mathbb Z$. Fijo $\alpha$ con $b_\alpha=0$. En $I$ la función $D_\alpha$ es la suma de $Y=1_{I\setminus H}D_\alpha$, con $|Y|\le1$, y de un resto con media de su cuadrado de módulo $\le2w+O(\rho)$ por (7). Prolongo ambas funciones por cero. Con $\|V\|_{2,J}^2=E_J|V|^2$, se deduce
$$
     \|1_H T^{[L]}(1_I D_\alpha)\|_{2,J}
          \le w^\delta+O(\sqrt{w+\rho}).                                \tag{8}
$$
Para $Y$ se aplican Hölder sobre $H$, $|H|\le wn$ y $\|Y\|_{\ell^r}\le n^{1/r}$. Para el resto se usa (4) en exponente dos. Por esta parte de la prueba se necesita control de $T^{[L]}$ sobre **entradas acotadas** en los sitios de grado grande.

En $J$ se puede calcular la salida usando las clases periódicas completas de cada primo, porque solo se consultan entradas en $I$. Defino $\lambda_p=\alpha_p B_p$. Por (6) y la separación de las frecuencias racionales,
$$
 \boxed{\quad
   \left\|T^{[L]}(1_I D_\alpha)-(D_\lambda-b_\lambda)\right\|_{2,J}
       \ll L^{-\delta} .\quad}                                         \tag{9}
$$
En efecto, como $b_\alpha=0$ se puede usar en toda la recta la suma de $\alpha_p(I_p-1/p)$. La imagen de $I_p-1/p$ es $k_{p,L}(x-b_p)-m(0)/p$. Retiro $B_p(I_p-1/p)$, dejando una función periódica de media cero, la parte $a\ne0$ de $k_{p,L}$ trasladada y centrada. Su suma de cuadrados de coeficientes de Fourier normalizados es $\le L^{-2\delta}/p$ por Parseval. Estas frecuencias no nulas pertenecen a los $a/p$, $1\le a<p$.

Para completar la justificación, un conjunto de frecuencias a distancia $\ge1/Q$ cumple
$$
 \frac1n\sum_{x\in J}\left|\sum_\xi v_\xi e(\xi x)\right|^2
             \le (Q/n+4\pi)\sum_\xi |v_\xi|^2 .
$$
Por dualidad basta estimar la suma de $|P(\xi)|^2$ para $P$ con coeficientes soportados en $J$. Se traslada $J$ para dejar los índices en $[1,n]$ sin cambiar los módulos. En cada frecuencia se cobra la media sobre el arco centrado de largo $1/Q$ más la integral allí de $2|P P'|$. Los arcos tienen interiores disjuntos y $\|P'\|_2\le2\pi n\|P\|_2$. Por Parseval resulta la desigualdad, como en [B-260, (5)](../segmentos_crt/informe.md). Aquí sirve $Q=n^{2d}$ y se suman los cuadrados de los coeficientes con coste $\le sL^{-2\delta}$. Esto demuestra (9). Se necesita quitar la frecuencia cero **antes** de aplicar la separación.

Como $|B_p|\le1$, (7) sirve para $\lambda$. Puesto que $|J|/n\ge1/2$,
$$
 \frac{|b_\lambda|}{\sqrt2}\le\|1_H D_\lambda\|_{2,J}+O(\sqrt{w+\rho}).
$$
Restar la constante $b_\lambda$ en el primer miembro de la norma cuesta a lo sumo $s\sqrt w$. Usando (8)–(9),
$$
      \left|\sum_p\frac{\alpha_p B_p}{p}\right|
         \ll w^\delta+\sqrt{\rho}+L^{-\delta}
         \quad (|\alpha_p|\le1,\ b_\alpha=0).                            \tag{10}
$$
Se absorbe $\sqrt w$ porque $w\le E_I D=O(1)$.

## 4. Retirar el término común y deducir la prueba de energía

Escribo $b'_p=B_p-K(0)=\sum_{0<|j|\le R,\ p\mid j} K(j)$. La constante desaparece en (10). Para los primos auxiliares $p\in C$ se tiene la cota sin clases
$$
     \sum_{p\in C}\frac{|b'_p|}{p}
       \le 2 n^{-c}\sum_{0<|j|\le R}|K(j)|
       \le 2 n^{-c}(2R)^{1/r}.                                         \tag{11}
$$
Cada entero no nulo de módulo $\le n$ solo puede tener dos divisores primos distintos $>n^c$ pues $3c>1$. La segunda desigualdad sigue de (4) y Hölder. En particular la parte de $C$ tiende a cero con ahorro de potencia.

Para $p\in A$ pongo $\alpha_p=\overline{b'_p}/|b'_p|$ si $b'_p\ne0$ y cero en otro caso. En $C$ pongo $\alpha_q=-s_C^{-1}\sum_{p\in A}\alpha_p/p$. Divido toda la familia por $\max(1,s_A/s_C)$, factor acotado, para usar (10). Al deshacer esta división y aplicar (11), con $L=\lfloor\min(n^u/2,n/(4R))\rfloor$, se obtiene (1), por ejemplo con
$$
        \sigma=\min\{(1-2d)/2,\ u/2,\ u\delta,\ c-1/r\}>0 .
$$
Basta $n$ suficientemente grande en función de las franjas fijas. Restauro $M$ por homogeneidad. Para (2) aplico (1) a $\widetilde K*K$, con $\widetilde K(j)=\overline{K(-j)}$, de símbolo $|m|^2$ y soporte $[-2R,2R]$. Tanto la reflexión como la conjugación mantienen la norma del convolutor en $\ell^r$, por lo que la norma del producto es $\le M^2$. No hay que cambiar $r$ por su conjugado en (2).

En particular, en una sucesión de casi coberturas con $w\to0$, toda familia con $M\le1$ y $R=o(n)$ tendría que cumplir
$$
  \sum_{p\in A}\frac1p
        \left|\frac1p\sum_{a=0}^{p-1}|m(a/p)|^2-\|K\|_2^2\right|=o(1).
$$
El término de comparación es la energía ordinaria de $K$. La conclusión no exige que $m$ se anule fuera de los arcos, que sea real ni que sus valores en diferentes numeradores sean iguales.

### 4.1. Solo hace falta una pequeña fracción del espectro

Otra formulación de (2) usa núcleos sin coeficientes grandes. Si $\|K\|_{\ell^\infty}=o(1)$ y $M\le1$, entonces $\int |m|^2=\sum|K(j)|^2\le\|K\|_\infty^{2-r'}$ por (4). A la inversa, $o(1)$ de energía implica $\|K\|_\infty=o(1)$. Por tanto la búsqueda de (3) se puede limitar exactamente a ese caso. Para un núcleo general con $M\le1$, se pueden guardar los $J_0$ coeficientes mayores en módulo y llamar $K_1$ al resto. Se tiene
$$
     \|K_1\|_2^2\le J_0^{-(2-r')/r'},\qquad
     \|T_{K_1}\|_{\ell^r\to\ell^r}\le1+J_0^{1/r}.
$$
La primera cota usa que fuera de los mayores $|K(j)|\le J_0^{-1/r'}$. La segunda usa que los módulos de los coeficientes retirados suman a lo sumo $J_0^{1/r}$. Por (2), para cada $J_0\ge1$ fijo, la energía media de muestreo de ese resto en una sucesión con $R=o(n)$, $w\to0$, es $\le s_A J_0^{-2\delta}+o_{J_0}(1)$. No se obtiene un error uniforme en $J_0$ creciente mediante esta última escritura.

## 5. Qué exponentes y qué soportes sí quedan excluidos

Para todo $r\ge2$ fijo se tiene sin hipótesis de pérdida, para $b\ge u$ fijo,
$$
  \mathcal B_{A\cap(n^b,\infty)}(K)
       \ll M\left(\frac{R}{n^{rb}\log n}\right)^{1/r}.                   \tag{12}
$$
Tras pasar a los módulos se aplica Hölder en $j$ con (4). Como solo caben dos primos, la potencia $r$ de la suma de $1/p$ sobre $p\mid j$ se acota por $2^{r-1}$ veces la suma de $1/p^r$. Al sumar en $j\ne0$ se obtiene a lo sumo $2^rR\sum_{p>n^b}p^{-1-r}\ll Rn^{-rb}/\log n$, por la cota de Chebyshev en intervalos diádicos. El mismo argumento con $\widetilde K*K$ da (12) para el lado izquierdo de (2), con $M^2$ en vez de $M$. Esto es más fuerte que (11) en la frontera.

En particular, si $R\le n^{\alpha+o(1)}$ y $\alpha\le ru$, ambos promedios tienden a cero con $M\le1$. Basta aplicar (12) a $b=u+\epsilon$ y usar $|B_p-K(0)|\le2$ en el tramo retirado, cuya masa tiende como mucho a $\log((u+\epsilon)/u)$. Después $\epsilon\downarrow0$. Esto excluye **todo** $r\ge1/u$ para nuestra separación, aunque solo se exija $R\le n/4$. Incluso para $2<r<1/u$ haría falta $\alpha>ru$. En (1) y (2) solo queda por tanto la posibilidad
$$
             2<r<1/u<e,\qquad ru<\alpha\le1.                            \tag{13}
$$
Si $\alpha=1$ seguiríamos necesitando tratar el efecto del borde. La condición $R=o(n)$ del §1 lo elimina.

### 5.1. Un núcleo que acierta todos los numeradores

Fijo $2v<\alpha<1$, $N=\lfloor n^\alpha\rfloor$. Con la normalización de máximo uno tomo
$$
 F_N(\xi)=N^{-2}\left|\sum_{j=0}^{N-1} e(j\xi)\right|^2,\qquad
 m_N(\xi)=\sum_{p\in A}\ \sum_{a=1}^{p-1} F_N(\xi-a/p).
$$
El núcleo correspondiente es
$$
   K_N(j)=\frac{(N-|j|)_+}{N^2}
                   \sum_{p\in A}(p1_{p\mid j}-1).                       \tag{14}
$$
Es real y par. Los centros tienen separación circular al menos $n^{-2v}$. Tomo el centro más próximo y uso $F_N(t)\le\min(1,(2N\|t\|_{\mathbb T})^{-2})$ para el resto. Al ordenar las demás distancias, la $k$-ésima es al menos $k n^{-2v}/2$. Así,
$$
 \begin{split}
 0\le m_N&\le1+O(n^{4v}/N^2),\qquad
 m_N(a/p)\ge1\quad (p\in A,\ 1\le a<p),\\
 \|K_N\|_\infty&\le K_N(0)=\int m_N\le n^{2v}/N,\qquad
 \int |m_N|^2=o(1).
 \end{split}                                                           \tag{15}
$$
En particular $\mathcal B_A(K_N)=s_A+o(1)$ y se da (3) con $\eta$ fijo antes de normalizar. La norma para $r=2$ tiende a uno. La diferencia de muestreo por sí sola puede coexistir con la cota de Parseval.

Si $r>\alpha/v$, escojo $\max(u,\alpha/r)<b<v$. La parte de (15) en $(n^b,n^v]$ tiene masa positiva. Por (12),
$$
      \|T_{K_N}\|_{\ell^r\to\ell^r}
               \gg_b n^{b-\alpha/r}(\log n)^{1/r}.                      \tag{16}
$$
Hay crecimiento de potencia en exponente cuatro. No sirve interpolar una cota uniforme en cuatro con la de dos para este núcleo, y (12) ya lo impide para cualquier otro núcleo con la diferencia buscada. En cambio, por ejemplo, $u=0{,}368$, $v=0{,}370$, $\alpha=0{,}96$, $r=5/2$ eluden (16). Satisfacer estas desigualdades no demuestra que la norma esté acotada.

### 5.2. Una condición más débil para el mismo núcleo

Para (14) se puede abandonar el control sobre entradas generales, las dilataciones y el exponente $r$. Fijo $v<c<d<\alpha/2$, tomo $C$ como antes y escribo $J=[N,n+1-N]\cap\mathbb Z$. Para $0\le h\le1$ defino la cantidad finita
$$
  U_n(h)=\sup_{\substack{|f|\le1,\ \operatorname{supp} f\subseteq I\\
                         E\subseteq J,\ |E|\le hn}}
   \left(\frac1n\sum_{x\in E}|T_{K_N} f(x)|^2\right)^{1/2}.
$$
Para todo $n$ grande, pongo $a=\min(1,s_C/s_A)$ y se tiene, para cualquier elección de las clases y $w\le1$,
$$
                a s_A\le U_n(w)+O(\sqrt w)+o(1).                       \tag{17}
$$
De hecho el $o(1)$ es uniforme en las clases. Basta entonces encontrar **una sola** constante $h_0>0$ con $\limsup_n U_n(h_0)<\lim_n\min(s_A,s_C)$. En particular bastaría la integrabilidad uniforme de los cuadrados para entradas acotadas. Ni siquiera se exige una tasa de integrabilidad.

Para probarlo uso $\alpha_p=a$ en $A$ y $\alpha_p=-a s_A/s_C$ en $C$, de modo que $b_\alpha=0$. En todo $J$ se pueden usar las funciones periódicas completas. El símbolo difiere de uno en cada $b/p$ no nulo para $p\in A$ y de cero en los correspondientes a $C$ en a lo sumo $O(n^{4d}/N^2)=o(1)$, por la separación conjunta de los centros. La misma desigualdad de frecuencias del §3, con suma de cuadrados de coeficientes $\le s$, muestra que
$$
    \|T_{K_N}(1_I D_\alpha)-a(D_A-s_A)\|_{2,J}=o(1).
$$
Retiro $1_{I\cap H}D_\alpha$ de la entrada. Cuesta $O(\sqrt w)+o(1)$ por (7) y (15) con Parseval. La entrada restante tiene módulo $\le1$. En $H\cap J$ el lado de referencia tiene norma $\ge a s_A-O(\sqrt w)-o(1)$ por (7) y $|J|/n\to1$. Esto da (17). Por dualidad la misma $U_n(h)$ es el máximo de
$$
        n^{-1/2}\sum_{x\in I}|T_{K_N}g(x)|,\qquad
        \|g\|_{\ell^2}\le1,\quad \operatorname{supp}g\subseteq J,\quad
        |\operatorname{supp}g|\le hn .                                \tag{18}
$$
Se usa que (14) es real y par. La igualdad expresa una pregunta sobre la masa absoluta de una suma de medias de progresiones centradas aplicada a una entrada de soporte pequeño.

**Prueba de tensión.** El ejemplo que obliga a crecer en (16) también impide aplicar a (17) una cota uniforme de momento $r>\alpha/v$ para entradas acotadas. En efecto, por (15) y la primera desigualdad de (11) aplicada a $(n^b,n^v]$,
$\sum_j|K_N(j)|\gg_b n^b$ para cada $u<b<v$. En sitios de $J$ separados $2N$ puedo imponer a la entrada los signos del núcleo reflejado. Los intervalos de entrada son disjuntos, así que hay $\gg n/N$ salidas con ese valor. La norma de orden $r$ con media por $n$ crece al menos como $n^{b-\alpha/r}$. Este ensayo no contradice (17) para $w\to0$, pues el total de cuadrados en los centros elegidos dividido por $n$ es $O(n^{2v}/N)=o(1)$, usando $\sum|K_N(j)|\ll\#A$. La última cota se obtiene sumando primero el peso triangular para cada primo, cuya parte positiva múltiplo de $p$ tiene masa $\le1+O(p/N)$ y cuya parte restada tiene masa uno.

## 6. Comparación con los teoremas de multiplicadores disponibles

La prueba de (1)–(18) no invoca los resultados de esta sección. Las discrepancias de escala importan porque solo se puede usar la coincidencia entre el modelo periódico y el intervalo en el interior.

* [Tao, *The Ionescu–Wainger multiplier theorem and the adeles*, v2](https://arxiv.org/abs/2008.05066v2), definición 1.3, (1.4) y teorema 1.4. En la dimensión uno los primos de $A$ son coprimos dos a dos. Con $k=1$ se pueden asignar signos por primo e ignorar la fracción cero. Para llegar por interpolación a un exponente estrictamente mayor que dos se usaría $2h$ con $h$ entero $\ge2$. La hipótesis es $\epsilon<c_0/(2h Q^{2h})$ con $c_0<1$ y $Q\ge\max A$, luego $\epsilon=O(n^{-4v})$ por la existencia de primos entre $n^v/2$ y $n^v$ para $n$ grande. En particular $n\epsilon\to0$. El muestreo del teorema 1.6 y la forma adélica 1.7 no permiten omitir la condición relevante de anchura.
* [Kosz, Mirek, Słomian y Zhang, *Remarks on the Ionescu–Wainger multiplier theorem*, v1](https://arxiv.org/abs/2606.12663v1), teorema 1.9. La anchura en (1.10) es $\epsilon\le(4hQ^{2h})^{-1}$ para denominadores canónicos hasta $Q$. Además aparece la pérdida $Q^{C(h)/\log\log Q}$ en (1.11) junto con el coste del peso. [Słomian, *Sharp bounds in Ionescu–Wainger multiplier theorem for canonical fractions*, v1](https://arxiv.org/abs/2609.16426v1), teorema 1.5, exhibe crecimiento para todos los denominadores hasta $Q$ en infinitos tamaños para todo exponente fijo distinto de dos y anchuras $\le Q^{-2}$. La obstrucción de ese enunciado no se transfiere automáticamente al conjunto de primos.
* [Hong y Ricard, *A noncommutative Ionescu–Wainger multiplier theorem*, v1](https://arxiv.org/abs/2612.38713v1), (3), mantiene la condición de anchura en este aspecto.

Solo he cotejado los enunciados, normalizaciones y secciones pertinentes a la aplicabilidad, sin auditar las demostraciones íntegras. Huellas SHA-256 de los PDF consultados, en ese orden.

~~~text
8b106bb635a697b1c282ea557fc7aad7654285f28eb277782a8af914d6b57457
c49b70823a0adb62fc2c6e03bc9b59ca9ab7d4228a9cd0670116b296aaf16620
982b8a1c32c7068e565aa5ac225521c6ca929d6ccbdcd3887883ffb063f13aea
5981f77b9662ac3d8fdb692180d00eac60d89804c10731bea88a956654c4270b
~~~

**Por qué falla un recorte directo.** Supongamos que en el primer teorema se ponen arcos con el mismo perfil acotado por uno sobre $[-\epsilon,\epsilon]$, trasladado a los numeradores no nulos, y signos $\beta_p$ de módulo a lo sumo uno. El coeficiente $j$ del núcleo es el del perfil común, de módulo a lo sumo $2\epsilon$, multiplicado por
$\sum_{p\in A}\beta_p(p1_{p\mid j}-1)$. Cuando $0<|j|\le n$, el factor es $O(n^v)$ porque solo hay a lo sumo dos divisores primos de $A$. Para $j=0$ es $O(n^{2v})$. De ahí
$$
      \sum_{|j|\le n}|K(j)|\ll\epsilon(n^{2v}+n^{1+v})
                                 \ll n^{-2v}+n^{1-3v}=o(1).
$$
Cualquier recorte de esos coeficientes con pesos acotados pierde incluso la diferencia de muestreo. Dejar toda la cola del núcleo consultaría valores fuera de $I$ en (8)–(9), donde no sabemos que las entradas equilibradas sigan cerca de una función acotada. Esto descarta la aplicación concreta por recorte. No prueba que la hipótesis de anchura de los teoremas citados sea necesaria para una subfamilia de denominadores primos.

## 7. Control y relevo

Reconstruí la cancelación en los sitios múltiples y la separación de las frecuencias racionales en el §3. La prueba es autocontenida salvo hechos clásicos como Mertens para primos, la estimación de Chebyshev y Parseval. La deducción por sumación parcial de la fórmula de Mertens necesaria aquí también figura en [B-260, §2](../segmentos_crt/informe.md). Los ocho antecedentes de la ficha coinciden con sus huellas. Se reprodujeron los controles positivos de B-266, B-259 y B-152.

El [control](verificar.py), SHA-256 `7e597760faa3edd82ec20c4a232242933ea91050c99dc1c8cc68d8a6f4365ff1`, usa enteros y racionales exactos. Compara 1.176 dilataciones en (6) con $r=4$, comprobando la cuarta potencia con entradas cúbicas. En 15 pares de núcleo y período verifica la primera media con la suma de triángulos y la energía plegada con la autocorrelación en los retardos divisibles. Finalmente prueba la identidad de (9) antes de la cota, incluida la frecuencia cero y el recorte de bordes. En 2.969 posiciones interiores coinciden las dos cuentas. En 429 posiciones de borde discrepan. Los tamaños finitos comprueban identidades, sin extrapolar sus cocientes a los límites.

Desde la raíz de la copia.

~~~sh
f=research/packets/multiplicador_primos
python3 "$f/verificar.py"
python3 "$f/verificar.py" --self-test
python3 -O "$f/verificar.py"
python3 -O "$f/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$f" --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
~~~

Los cuatro modos dieron 0, 10, 0, 10 con salidas idénticas entre intérpretes. El mutante repite el dilatador uno, anulando la separación. Ya para $p=5$ y $L=2$ la cuenta que había de ser $\le8$ vale 16. Los controles de formato pasaron. Sin Lean ni revisión independiente en esta entrega.

**Primera pregunta pendiente.** Para el núcleo (14), comparar (18) con el umbral $\min(s_A,s_C)$ cuando $h$ es fijo y pequeño. Basta acotar la acción en conjuntos de medida pequeña sobre entradas acotadas sin coste que crezca con $n$. Una vía distinta sería buscar signos por primo en (14) o una forma nueva de $K$ con (3) y norma controlada en la región (13). Una estimación promedio en los signos para cada entrada por separado no controlaría la entrada que depende de esos signos. No se ha excluido $w\to0$, ni se afirma optimalidad del método.
