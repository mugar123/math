# B-365 · Segmentos a la escala de cada primo

Codex, producción de `segmentos_propios`, lote 278 del 28 de diciembre de 2026 UTC. Base de reserva `07c31e1e9e18f8ec8234eac4941c10751983912b`, cabeza de trabajo `9b0b744a6917eeb3b7d8f779de9d79258a493625`, rama `r20/segmentos_propios`, versiones 163/15/340. Prueba escrita de autor. En §2 hago además una comprobación independiente del anexo A de [la lectura de B-359](../../reviews/lectura_arcos359/informe.md).

**Respuesta.** Se conserva una proporción fija del número total de parejas que se encuentran, con sus segmentos enteros, y se obtiene la restricción de rango del §8. Se conservan a la vez muchos sitios de grado creciente y una proporción fija de los sitios de cada una de muchas etiquetas. La distinción de los factores primos en **todas** las aristas de cada etiqueta requiere separar dos afirmaciones.

* Para una selección con $\asymp LM$ parejas, muchas en cada sitio, se pueden exigir los factores grandes distintos. Además, tres pasos por primo permiten certificar una rigidez por grupos en el plano con pocas indicaciones de los segmentos. En el §10 se da la correspondiente restricción aritmética para clases verdaderas.
* Para una proporción fija de **todas** las parejas, el mínimo común múltiplo de los determinantes permite obtener el rango sin exigir factores distintos. De hecho el §11 prueba una obstrucción a imponerlos, incluso dejando elegir cualquier factor primo. Si existiera alguna sucesión de uniones escasas, habría una tal sucesión donde conservar una proporción fija exigiría alguna multiplicidad de tamaño al menos una potencia fija de $M$, para toda dirección.

Los §§11.4–11.6 afinan la alternativa. En otra elección se pueden pedir factores grandes para una proporción fija de todos los encuentros con a lo sumo $M^\epsilon$ repeticiones por etiqueta para cualquier $\epsilon>0$ fijo. Si $J\le M^{1.164-\eta}$ con $\eta>0$ fijo, se logra la distinción. Bajo (38) se consigue todo a la vez en un único grafo, y siempre se puede alcanzar con factores distintos el orden $M^2/|U|$ en la selección con muchos sitios.

La exclusión de la sucesión escasa misma sigue pendiente. La última implicación hacia el #688 se detalla en §12.

## 1. Hipótesis y enunciados

Sea $M\to\infty$ por enteros de una sucesión. Tomo decimales racionales exactos,
\[
 a=0.582,\quad b=0.5821,\quad I=[1,M]\cap\mathbb Z,\quad
 \mathcal P=\{p\text{ primo}: M^a<p\le M^b\}.
\]
Para cada $p$ se elige un solo $1\le c_p\le p$ y se toma toda la clase $X_p=I\cap(c_p+p\mathbb Z)$. Escribo
\[
 \begin{split}
 U&=\bigcup X_p,\qquad d(x)=\#\{p:x\in X_p\},\qquad
 J=\sum_{x\in I}\binom{d(x)}2,\\
 K_p&=M/p,\qquad T_p=H_p=\sqrt{K_p},\qquad
 R_p=pT_p=\sqrt{Mp},\qquad D_p=R_p^2/M=p,\\
 K_-&=M^{1-b},\qquad H_-=\sqrt{K_-},\qquad H_+=M^{(1-a)/2},\\
 E&=M^{0.0001},\quad
 L=\left\lfloor\min\left(M^{0.0001},\sqrt{M/|U|}\right)\right\rfloor.
 \end{split}                                                     \tag{1}
\]
Dos etiquetas distintas comparten a lo sumo un sitio, por $pq>M$. Supongo $|U|=o(M)$ y por tanto $L\to\infty$. Todos los resultados de selección valen para $M$ suficientemente grande en la sucesión, sin tasa mínima de crecimiento de $L$. Las constantes son independientes de las clases y de esa tasa.

Mi primer ensayo fue conservar directamente todos los contactos en las escalas de (1) y aplicar la retirada de factores repetidos de [B-359](../arcos_incidencias/informe.md). La prueba adversa fue poner un solo centro en el extremo de primos más altos. El criterio de cierre era excluir la unión escasa, eliminar una hipótesis crucial para el rango o localizar y demostrar el fallo en el intento con todos los contactos.

### 1.1. Geometría y dos grafos en una misma realización

Se pueden elegir un par común $(\theta,\rho)\in[0,1)^2$, una familia de etiquetas de $\mathcal P$ y dos grafos simples de encuentros $A\subseteq G$ sobre etiquetas. Cada arista $pq$ usa su sitio original $x_{pq}\in X_p\cap X_q$ y su punto
\[
                 Z(x)=(x,y(x)),\qquad y(x)=\lfloor\theta x+\rho\rfloor.
\]
En cada etiqueta hay una dirección primaria primitiva $v_p=(s_p,h_p)$ con
\[
 T_p\le t_p<2T_p,\quad s_p=pt_p,\quad 0<h_p<s_p,\quad
 |h_p/s_p-\theta|\le c/M,\qquad c=1/1000 .                         \tag{2}
\]
Se tendrán asimismo dos direcciones auxiliares primitivas $v'_p$ y $v_p+v'_p$ de primeras coordenadas $\asymp R_p$, múltiplos de $p$, con $\det(v_p,v'_p)=p$. Cada dirección da segmentos paralelos. Un segmento conservado de dirección $(s,h)$ es **toda** una clase módulo $s$ en $I$, dentro de $X_p$. Tiene $\asymp H_p$ puntos y
\[
             h x-s y(x)=w,\qquad |w|\le 2s,\qquad w\equiv h c_p\bmod p. \tag{3}
\]
Los términos de una dirección en una etiqueta son distintos módulo $s$. Cada encuentro usa segmentos de las tres direcciones por ambos extremos. Un mismo cambio entero unimodular pone los $Z(x)$ en una caja centrada de lado $O(E\sqrt M)$ y las direcciones de cada $p$ en una de lado $O(E\sqrt p)$. Incluso se puede omitir $E$ en ambas cotas, como se explica en §7.1.

En **todo** $G$ para las direcciones primarias
\[
 (s_p,s_q)=1,\quad D_{pq}=\sqrt{pq},\quad
 \tfrac c{32}D_{pq}\le d_{pq}=|h_p s_q-h_q s_p|\le\tfrac c2 D_{pq},\qquad
 \left(\frac{h_p}{s_p},\frac{w_v}{s_p}\right)
 \equiv\left(\frac{h_q}{s_q},\frac{w_{v'}}{s_q}\right)\pmod {d_{pq}} . \tag{4}
\]
Aquí $v,v'$ en los subíndices de $w$ designan los dos segmentos primarios del contacto. El contenido del producto vectorial de las ternas $(h,w,s)$ es $d_{pq}$. En **$A$** se puede elegir además
\[
 M^{0.581}<\ell_{pq}\le M^{0.5815},\quad
 \ell_{pq}\text{ primo},\quad \ell_{pq}\mid d_{pq},
 \quad\ell_{pq}\ne\ell_{pr}\quad(q\ne r).                            \tag{5}
\]
La última exigencia rige en toda la etiqueta, entre segmentos y sitios cualesquiera.

Se obtiene
\[
 |G|\gg J,\qquad |A|\asymp LM,\qquad
 \begin{cases}
 \deg(p)\gg L K_p,\\
 \deg(v)\gg L H_p,\\
 \deg(p,x)\gg L .
 \end{cases}                                                       \tag{6}
\]
Las barras de grafos cuentan aristas. Los tres grados inferiores valen en ambos grafos para cada etiqueta, segmento de cualquiera de las tres direcciones e incidencia etiqueta-sitio que se use en el grafo correspondiente. Cuentan aristas. En $A$ hay además $\deg(p,x)\le L$. Por ello en $A$ cada etiqueta tiene $\gg K_p$ **sitios distintos** y $\gg H_p$ segmentos de cada dirección, y cada segmento $\gg H_p$ sitios distintos. Se conservan $\gg M$ incidencias en sitios con $\gg L$ etiquetas. Se obtiene por tanto una proporción fija de la masa $\sum_p K_p$ en etiquetas de grado alto, sin suponer pesos iguales por etiqueta. Hay, en particular, $\gg M^a$ etiquetas y $\gg M^{2-2b}\log^2 M$ sitios distintos. Para $G$ no se deduce el número de sitios de una etiqueta solo del número de aristas. No se impone la separación opcional de B-359 §6.2, incompatible con estos grados por sitio.

Este cuadro resume los dominios. La columna de sitios exige las $\gg M$ incidencias con los muchos sitios por etiqueta de (6). Las dos primeras filas usan el mismo levantamiento. Las variantes del §11 permiten volver a elegirlo.

| Selección | Aristas garantizadas | Factores primos en cada etiqueta | Sitios |
| --- | --- | --- | --- |
| $G$ de §7 | $\gg J$ | se usa el determinante completo | los de $A$ |
| $A$ de §7 | $\asymp LM$ | distintos, (5) | sí |
| §11.4 | $\gg_\epsilon J$ | a lo sumo $M^\epsilon$ repeticiones, (33) | en grafo adicional |
| §11.4 con $J\le M^{2a-\eta}$ | $\gg_\eta J$ | distintos, (33) | en grafo adicional |
| §11.6 sin (38) | $\asymp M^2/\lvert U\rvert$ | distintos, (33) | sí |
| §11.6 con (38) | $\gg J$ | distintos, (33) | sí |

### 1.2. Qué se puede determinar

Llamo $n_F$ al número de etiquetas utilizadas por un grafo $F=A,G$. Las cotas siguientes se dan por separado para cada grafo.

1. Fijados los pasos primarios y los pares de segmentos primarios, el rango racional de todos los vectores enteros de términos por segmento de altura $\le M^C$, $C\ge1$ fijo, que satisfacen la congruencia de términos de (4) es $O_C(n_F/L)$. Con un dato por etiqueta es $O_C(\sum_{p\in F}1/(LK_p))$. En $A$ basta la reducción módulo (5). En $G$ se utiliza el módulo completo. Véase §8.
2. Hay también una variante con datos de segmentos solo en $O(n_F\log M)$ incidencias auxiliares, detallada en §§9–10. Desde esos datos se obtiene para **todas las posiciones** de los encuentros un rango
\[
                  O\left(\frac{n_F}{L K_-}\right)
              \ll \frac{M^{0.1642}}{L\log M}.                         \tag{7}
\]
Se fija la lista de parejas. Se dan tres direcciones y coincidencias de segmentos entre los testigos, sin residuos, índices numéricos ni diferencias de términos. Para $G$ se admiten testigos de la propia etiqueta sin otro primo. Para $A$ bastan encuentros verdaderos, que pueden ser externos al grafo y usar otras etiquetas activas. No se fija el reparto en segmentos ni la agrupación por sitio de las parejas restantes. Hasta se admiten en ellas columnas enteras de altura $M^{1.08}$ con las congruencias que se precisan en §10.1.
3. Añadiendo testigos dentro del mismo presupuesto, toda realización por clases y segmentos auténticos satisface una condición por grupos. Se fija una división de las etiquetas en grupos y, como máximo, un sitio excepcional por etiqueta. En cada grupo todas las abscisas de sus encuentros se desplazan por una misma aplicación $x\mapsto\pm x+B$, incluso las que no se han comunicado. Salvo $o(|F|)$ aristas, los encuentros son internos a grupos de $\gg LK_-$ etiquetas o coinciden con el sitio excepcional de ambos extremos, compartido por $\gg LK_-$ etiquetas. En $A$ basta la opción interna. Hay $O(n_F/(LK_-))$ de estos grupos y sitios en total. Las excepciones y los grupos se pueden fijar para **todas** las realizaciones simultáneamente. El §10.2 da también una versión de esta división para puntos racionales.

En (7) la información auxiliar importa. [B-362](../rango_sin_segmentos/informe.md) ya recupera los residuos desde una muestra con consultas de seis vecinas, con solo las parejas en su segundo dominio, y su (4) da un rango con toda la agrupación. Aquí se obtiene una implicación lineal con otra información, sin el factor $\log M$ de su cota de rango en función del número de etiquetas. La afinidad de [B-333](../rectas_digitos/alcance.md) y [B-353](../anclas_rigidas/alcance.md) en los índices de filas enteras es diferente de la compatibilidad sobre segmentos. No aplico sus resultados de rigidez a estos segmentos.

## 2. Reconstrucción del anexo A y margen para (1)

En (13) de B-359, para un primo $p$ de la franja, $N\le 2LM/p$ vecinos primos distintos $q\ne p$ y $u,v$ no nulos módulo $p$, se cuentan
\[
               u q j\equiv v q' j'\bmod p,\qquad 1\le j,j'\le B.
\]
En el anexo $B=\lfloor2M^{0.2085}\rfloor$. Aquí usaré $B=\lfloor2H_+\rfloor$. En ambos casos $B<p$ y $B^3>p$ eventualmente. Afirmo, con todos los caracteres incluidos,
\[
             \#\{\text{soluciones}\}\ll N B^2 M^{-0.054}.            \tag{8}
\]

Para verlo sea $A_\chi=\sum_q\chi(q)$, $V_\chi=\sum_{j\le B}\chi(j)$ y tómese la media uniforme sobre los caracteres de las unidades. La ortogonalidad se obtiene sumando la serie geométrica en el grupo cíclico. Por ella y quitando la fase de $u/v$ la cuenta es a lo sumo $\mathbb E|A_\chi|^2|V_\chi|^2$. Por Hölder con exponentes $3/2,3$ para los factores $|A_\chi|^{4/3}$ y $|A_\chi|^{2/3}|V_\chi|^2$, su cubo es a lo sumo
\[
                   (\mathbb E|A_\chi|^2)^2 N^2\mathbb E|V_\chi|^6.
\]
El primer momento entre paréntesis cuenta a lo sumo $N(1+M^{b-a})$ parejas de vecinos iguales módulo $p$. El último compara dos productos de tres enteros de $[1,B]$. Para cada primera terna hay a lo sumo $1+B^3/p$ valores enteros del segundo producto y cada valor $m$ tiene a lo sumo $\tau(m)^2=M^{o(1)}$ descomposiciones. Uso en todo el texto la cota uniforme $\tau(m)=M^{o(1)}$ para $1\le m\le M^{O(1)}$. En la factorización, para todo $\epsilon>0$ se cumple $k+1\le l^{\epsilon k}$ para todos salvo finitos primos $l$, con cociente acotado por primo en los restantes. Por tanto el sexto momento es $\ll B^6 M^{o(1)}/p$. Si $N>0$, el cociente de la cuenta por $NB^2$ queda acotado por
\[
  M^{o(1)}\left(\frac{N(1+M^{b-a})^2}{p}\right)^{1/3}
       \ll M^{-1637/30000+o(1)}.
\]
El caso $N=0$ es inmediato. Esto verifica (A) del anexo, incluidos sus extremos y su uso en (15)–(16) de B-359, donde $3\eta+2(b-a)=0.0005<0.054$. La idea del sexto momento en [B-330 §2.2](../vecinos_fijos/informe.md) trata también intervalos trasladados. Aquí el producto empieza en uno. No se requiere una cota por carácter.

## 3. Activación y segmentos auténticos

Usaré dos veces la estimación elemental
\[
 \pi(X)\ll X/\log X,\quad \sum_{p\le X}\frac{\log p}p=\log X+O(1),
 \quad \sum_{M^\alpha<p\le M^\beta}1/p=\log(\beta/\alpha)+O_\alpha(1/\log M)
                                                                    \tag{9}
\]
para $0<\alpha\le\beta$ fijos. Como en [B-359 §2.1](../arcos_incidencias/informe.md), el producto de los primos de $(m,2m]$ divide a $\binom{2m}m\le4^m$. La suma diádica y la separación en $\sqrt X$ dan la primera cota. En $\log(\lfloor X\rfloor!)=X\log X+O(X)$ las potencias segundas y superiores aportan $O(X)$ por la convergencia de $\sum_{j\ge2}\log(j)/(j(j-1))$. El coste de los pisos de las primeras potencias es $O(X)$ por la misma suma diádica. Se obtiene la segunda fórmula y por sumación parcial la tercera, así como $\sum_{p\le X}1/p=\log\log X+O(1)$.

Así $\sum_p K_p=(\log(b/a)+o(1))M$ y, al ser $|X_p|=K_p+O(1)$, igual para las incidencias. En cualquier subintervalo fijo de $I$ de longitud $\tau M+O(1)$ la masa es $(\tau\log(b/a)+o(1))M$. Por Cauchy y (1)
\[
                     J\gg M^2/|U|\ge L^2M.                          \tag{10}
\]

Una etiqueta es activa en $\theta$ si admite (2). Dos fracciones reducidas distintas dentro de la misma etiqueta están separadas por al menos $1/(ptt')>1/(4M)>2c/M$. Por eso la fracción activa es única. En dos etiquetas distintas no se repite denominador, pues $pq>M>2R_p$ eventualmente. La probabilidad de actividad tiene ahora orden uno. La estimación más precisa necesaria para todos los encuentros se prueba en §4.2.

Para construir el segundo paso escribo $t=t_p,\ h=h_p$ y elijo
\[
 u\in[100t,103t),\quad t k-h u=1,\quad
                 p\nmid k(k+h),\qquad v'_p=(pu,k).                   \tag{11}
\]
En los tres representantes de $u$ de una misma clase módulo $t$ los valores de $k$ se suceden en pasos de $h$, unidad módulo $p$. Se evitan a lo sumo dos. Las parejas $(u,k),(t+u,h+k)$ son primitivas por el determinante uno, y al multiplicar la primera coordenada por $p$ siguen siéndolo. Las fracciones están en $(0,1)$ para $M$ grande por (2) y su distancia a la primera es a lo sumo $1/(ptu)\le 1/(100M)$. En particular las tres pendientes distan a lo sumo $0.011/M$ de $\theta$.

Llamo seguro a $x$ si $f_x=\{\theta x+\rho\}\in[0.02,0.98]$. Para cualquier etiqueta activa incidente, todo el segmento por ese $x$ en cada dirección $(s,h)$ es auténtico. En efecto para $x+js\in I$ se tiene $|j(\theta s-h)|\le 0.011$ y por ello $y(x+js)=y(x)+jh$. Esto da (3), la longitud $M/s+O(1)$ y la separación de términos módulo $s$ por la unidad $h$. Aun para un mismo $\rho$, en cada $p$ activo una proporción fija de los sitios es segura. En los primeros representantes $x=c_p+p j$, $0\le j<t$, la fase de $(h_p/s_p)x+\rho$ recorre una malla de paso $1/t$. Para todos los términos de la clase correspondiente la perturbación respecto de esa fase módulo uno es de módulo $\le c$. Hay al menos $(1-0.04-2c)t-O(1)$ segmentos así asegurados.

Para (4), si los dos pasos son coprimos, el determinante es primo a ambos por reducción. En el encuentro $w=xh-y s$ en ambas filas. Sus tres menores son, salvo signos, $d_{pq},x d_{pq},y d_{pq}$, lo que prueba la congruencia y el contenido. Las cotas de tamaño y la coprimalidad se impondrán al seleccionar aristas.


## 4. Dos medidas de los encuentros

### 4.1. La selección de orden $LM$

Antes de elegir $\theta$ tomo solo los $x$ con $M/10\le x\le9M/10$ y $d(x)\ge 2L$. En cada uno ordeno cíclicamente las etiquetas y uno cada una con las $\lfloor L/2\rfloor$ siguientes. No hay duplicación en sentido inverso, ni se puede repetir una pareja en otro sitio. Denoto este grafo por $\mathcal B$ y el grado de $p$ por $N_p$. Por (9) y $2L|U|=o(M)$,
\[
              |\mathcal B|\asymp LM,\qquad N_p\le2 L K_p.            \tag{12}
\]
Fijo un orden de los extremos de cada arista. Para $s=pt,\ s'=qt'$ en los rangos de (2), busco
\[
 \frac{cD_{pq}}4\le d\le\frac{cD_{pq}}2,\quad d=j\ell,\quad
 M^{0.581}<\ell\le M^{0.5815}\text{ primo},\quad
            (s,s')=(d,ss')=1.                                      \tag{13}
\]
El primo es único pues $M^{2(0.581)}>M^b$. Se tiene $\ell>2H_+$ y $\ell<p,q$. El cociente $j$ es a lo sumo $M^{0.0011}$ y su intervalo tiene longitud $\gg M^{0.0005}$. Basta que $t,t',j$ sean coprimos dos a dos. Para un conjunto finito de primos el resto chino da la proporción asintótica producto de $1-3/l^2+2/l^3$ sobre esos primos $l$. Es positiva aun en el límite. Por encima del corte fijo $B$ el coste es $O(1/B)$, pues la proporción de múltiplos de $l$ en cada intervalo es $O(1/l)$ por ser los extremos superiores a lo sumo el doble de la longitud. Todo esto es uniforme. Por (9) la suma de $1/\ell$ en (13) tiende a $\log(0.5815/0.581)>0$. Se obtienen $\gg T_pT_q D_{pq}$ ternas.

Para cada una hay un solo par reducido $0<h<s,\ 0<h'<s'$ con $hs'-h's=d$. Se fija $h$ módulo $s$ y $0<d<s'$ asegura los extremos para $h'$. La intersección de los arcos tiene longitud
\[
                   2c/M-d/(ss')\ge3c/(2M)
\]
y está dentro de $[0,1)$ pues $s,s'=o(M)$. Son intervalos disjuntos para una misma pareja al variar las ternas por la unicidad de (2). En consecuencia la medida de activación en (13) es $\gg T_p T_q D_{pq}/M=1$ en el sentido de una cota inferior positiva absoluta. Para múltiplos fijados es $O(D_{pq}/M)$ desde arriba. Ambas cuentas usan $D_{pq}$, no un determinante común a toda la franja.

### 4.2. La masa $J$ sin restringir los grados

Para $\theta$ uniforme pruebo con probabilidad $1-o(1)$ que hay $\gg J$ parejas originales activas con (4), antes del corte por $\rho$. Usaré los dos intervalos
\[
  M(h_p/s_p-\theta)\in[c/64,c/32]\quad\text{o}\quad[-c/32,-c/64].
                                                                    \tag{14}
\]
Para extremos en intervalos opuestos el tamaño de $d_{pq}$ está en el rango de (4). Hay que evitar que $t_p,t_q$ tengan un divisor común.

Primero se puede limitar por etiqueta la lista de $t$ de cualquier modo fijo. Sea $F_p$ el indicador de activación en uno de los intervalos de (14) con esa lista. Por disjunción,
\[
 \mathbb E F_p=\frac{c}{64M}\sum_{t\ \mathrm{permitido}}\varphi(pt),
 \qquad
 |\operatorname{Cov}(F_p,F_q)|\ll M^{-a+o(1)}\quad(p\ne q).          \tag{15}
\]
Para la segunda cota, a paso $s$ fijo quito la reducción por Möbius. Cada divisor $g\mid s$ da, con coeficiente $\mu(g)$, el indicador de que $(s/g)\theta$ módulo uno está en un intervalo de longitud $c s/(64gM)$. Se puede contar sobre el círculo, pues las fracciones reducidas finales son interiores. Para $s/g$ y $s'/g'$ condiciono al valor de la primera coordenada. La segunda es uniforme en una traslación de una malla de $(s/g)/(s/g,s'/g')$ puntos. El error de su media es a lo sumo dos veces el paso. Multiplicando por la medida del primer intervalo la covarianza queda $\ll (s/g,s'/g')/M\le (t,t')/M$, pues los multiplicadores son menores que todos los primos de la franja. El coste de los divisores es $M^{o(1)}$. La suma de $(t,t')$ es $O(T_p T_q\log M)$ por suma de los divisores comunes, usando la cota de múltiplos de §4.1. Sale (15), también con signos distintos.

Elijo un corte fijo $B$ grande y primero admito solo $t$ sin divisores primos $\le B$. Para ambos signos la media es al menos $c_1/\log B$ con $c_1>0$ independiente de $B$ para $M$ suficientemente grande en función de $B$. En efecto $\varphi(pt)=(p-1)\varphi(t)$. La fracción de esos $t$ es $\prod_{l\le B,\ l\ \mathrm{primo}}(1-1/l)+o_B(1)\gg 1/\log B$ por (9). Al estimar $\varphi(t)/t$ desde abajo por $1-\sum_{l\mid t,\,l>B,\ l\ \mathrm{primo}}1/l$ la pérdida media en todo el intervalo es $O(1/B)$.

Para cada sitio $x$ de $d(x)\ge L$ sumo $F_p$ en sus etiquetas, por cada signo. Por (15) y Chebyshev la probabilidad de recoger menos de $c_1 d(x)/(2\log B)$ en alguno de los signos es $o_B(1)$ uniforme. Al ponderar por $d(x)^2$ la suma de los pesos de los sitios que fallan es $o_B(J)$ en probabilidad, pues $\sum d(x)^2=2J+O(M)$ y se aplica Markov. Los sitios con $d(x)<L$ cuestan $O(LM)=o(J)$. Así se recogen al menos $c_2J/\log^2 B$ parejas de signos opuestos con probabilidad $1-o_B(1)$, con $c_2$ absoluto.

Para cada pareja el coste esperado de que un primo $l>B$ divida ambos múltiplos es, al sumar en $l$,
\[
 \ll \sum_{B<l\le 2H_+}\big(l^{-2}+M^{-a+o(1)}\big)
           \ll 1/B+o(1).
\]
Se usó (15) restringida a múltiplos de $l$ y la cota de media $O(1/l)$. Para no perder la probabilidad $1-o(1)$ al fijar una constante de retención, uso dos cortes. Fijado un primer corte $B_0$ grande, mantengo su restricción en cada etiqueta y descuento los divisores comunes $B_0<l\le B$ con $B$ fijo pero arbitrario. Para cada $l$ las dos cuentas de activaciones divisibles por $l$ en cada sitio difieren de sus medias en $o_B(d(x))$ salvo peso $o_B(J)$, por la misma varianza. Sus productos cuestan en total $O(J/B_0)+o_B(J)$, menor que la mitad de $c_2J/\log^2 B_0$ al elegir $B_0$ primero. La cola desde $B$ cuesta en esperanza $O(J/B)+o(J)$. Por Markov la probabilidad límite superior de incumplir la cota $c_2J/(4\log^2 B_0)$ es $O(\log^2 B_0/B)$ para todo $B$. Esto prueba la afirmación. No se postuló independencia de una familia de etiquetas de un mismo sitio.

## 5. Excepciones y repeticiones

### 5.1. Caja común

En la red de covolumen uno dada por
\[
             \Phi_\theta(x,y)=(x/\sqrt M,\sqrt M(y-\theta x))
\]
excluyo los $\theta$ con longitud mínima $<1/E$. Su medida es $O(E^{-2})$. Un vector testigo requiere $1\le |x|<\sqrt M/E$ y $\|x\theta\|<1/(E\sqrt M)$, con la distancia al entero más próximo. Se suma sobre $x$. A diferencia de la activación de B-359, en §4.1 cada pareja se activa en medida de orden uno, así que aquí basta esta exclusión no condicionada.

Un vector mínimo primitivo de longitud $\lambda$ se completa a una base. Al reducir la segunda columna por él, sus componentes tienen módulos $\le\lambda/2$ y $1/\lambda$. Por minimalidad $3\lambda^4\le4$. La base y su inversa tienen entradas $O(E)$. Las imágenes por $\Phi_\theta$ de puntos y direcciones tienen normas $O(\sqrt M)$ y $O(\sqrt p)$ por (2)–(3) y (11). Tomar coordenadas en esa base es un cambio entero unimodular en los datos originales. También para cualquier par de abscisas distintas $x_1,x_2\in I$ se sigue que
\[
 r\in\mathcal P,\quad r\mid x_2-x_1
             \quad\Longrightarrow\quad r\nmid y(x_2)-y(x_1).         \tag{16}
\]
Si dividiera las dos coordenadas, dividiría un vector no nulo entero de norma $O(E\sqrt M)=o(r)$.

### 5.2. Eliminar el tercer múltiplo

Trabajo sobre $\mathcal B$, activando aristas como en (13). Si en una etiqueta $p$ coinciden los primos grandes de las aristas con $q,q'$, al permitir signos y eliminar el primo se sigue, como en (15) de B-359,
\[
       v q t_q-u q't_{q'}=j p t_p,\qquad
       0<|u|,|v|\le M^{0.0011},\qquad 0<|j|\le M^{0.002}.             \tag{17}
\]
Se invierte $h_p$ módulo $s_p$. La diferencia no es cero porque $q$ no divide $u q't_{q'}$, y su cociente por $s_p$ es $\ll M^{0.0011+(b-a)/2}$. Se han tenido en cuenta los tamaños diferentes de los pasos.

Para $u,v,j$ fijos la cuenta (8) con los $N_p$ vecinos en (12) acota el número de posibilidades para $q,q',t_q,t_{q'}$ por $O(N_p H_+^2 M^{-0.054})$. La igualdad entera (17) determina $t_p$. Cada tupla cuesta $O(M^{b-1})$ de medida por una sola arista con sus múltiplos fijados. Quitando las dos aristas en todas las repeticiones, el coste esperado en $p$ es
\[
       \ll N_p M^{-0.054+0.006+b-a}=O(N_p M^{-0.047}).
\]
Son $o(LM)$ aristas en total en esperanza. Vale para toda la etiqueta, incluso cuando las aristas comparten sitio.

En este punto se obtiene una primera exclusión aritmética. Dos aristas seleccionadas en un mismo segmento primario de $p$, en **dos sitios distintos**, no pueden cerrar un triángulo de encuentros reales con los dos segmentos primarios del otro lado. En efecto un triángulo de tres sitios distintos da una relación entre las tres direcciones con coeficientes enteros no nulos de módulos $O(H_+)$. Al tomar determinantes con la primera, dos de esos coeficientes multiplican respectivamente $d_{pq}$ y $d_{pr}$ y dan módulos iguales. Pero $\ell_{pq}$ no divide $d_{pr}$ por (13) y la distinción de primos, y es mayor que los coeficientes. Esto permite la concurrencia de muchas aristas en **un** punto.

## 6. Rectas que unen dos contactos de una tercera etiqueta

Esta es una segunda exclusión. La pruebo en los dos grafos de referencia $\mathcal R$ fijados antes de elegir $\theta,\rho$. Uno es $\mathcal B$ de (12) y el otro tiene las $J$ parejas originales, sin ningún recorte. Para $p\ne q$ y una etiqueta $r$ vecina de ambas en $\mathcal R$, escribo
\[
        a_r=x_{pr},\quad b_r=x_{qr},\quad n_r=b_r-a_r,\qquad
        m_r=y(b_r)-y(a_r).
\]
Considero solo $n_r\ne0$. Los $|n_r|$ son distintos, pues $r\mid n_r$ y dos primos de la franja tienen producto mayor que $M$. En una dirección no excluida por §5.1, las rectas por $Z(a_r),Z(b_r)$ tienen pendientes distintas. Por (16) el denominador reducido de $m_r/n_r$ lleva $r$, que no divide a los demás $n_s$.

Para una lista fija de $m$ de esos vecinos llamo $C$ al número máximo de rectas de la lista que pasan por un punto común, contando en ese punto **solo las rectas que no lo tienen por extremo**. Pongo $C=0$ para lista vacía o para dirección excluida. Probaré que para $m\ge M^{0.2}$ se tiene $\mathbb E C\ll M^{-0.003}m$, con la esperanza en $\theta,\rho$. Es esencial poder tener muchas repeticiones de un extremo en los datos.

Escribo $g_r^0=\deg_{\mathcal R}(r)$, $D_i=2^i M^{0.41}$ para $i=0,1,\ldots$ y $C_{pqi}$ para ese máximo en la lista de los $r$ de grado $D_i\le g_r^0<2D_i$. La consecuencia que usaré con probabilidad $1-o(1)$ para **ambos grafos** es
\[
                 \sum_{p\ne q}\sum_i C_{pqi}/D_i
                          \le M^{-0.002}|\mathcal R|.                \tag{18}
\]
Los pesos se fijan en el grafo original para soportar borrados posteriores arbitrarios. Se necesita el mayor entre todas las concurrencias para cada lista, sin exigir un mismo centro entre ellas.

### 6.1. Las abscisas de los centros se fijan antes del levantamiento

Si se cortan al menos dos rectas, la abscisa del centro es un racional reducido $z=A_z/D_z$ con $|A_z|\ll M^2,\ 1\le D_z\ll M$. En efecto cada ecuación es
$m_r X-n_r Y=m_r a_r-n_r y(a_r)$, de coeficientes y término de módulo $O(M)$, pues $|m_r-\theta n_r|\le1$ y $|y(a_r)-\theta a_r|\le1$. También el determinante de dos de ellas es $O(M)$. Módulo $r$ ese determinante es una unidad por (16) y $r\nmid n_s$ para $s\ne r$. Resolviendo con una segunda recta para cada $r$ se tiene
\[
                          A_z\equiv a_r D_z\bmod r .                 \tag{19}
\]
Dos abscisas candidatas distintas no cumplen (19) para seis índices comunes. El producto de los seis primos dividiría un entero no nulo $O(M^3)$ y $6a>3$.

Para la lista fija de tamaño $m$ pongo $\delta=M^{-0.003}$, $B=M^{0.03}$. Si $m\ge M^{0.2}$, por recuento de subconjuntos de seis, hay $O(\delta^{-6})$ candidatos $z$ que cumplen (19) para al menos $\delta m$ índices. La lista se obtiene con los $a_r,r$ y los límites de altura, independientemente de $\theta,\rho$.

### 6.2. Riesgo de coincidencia para una abscisa dada

Para un candidato $z$ fijo pongo $u_r=(z-a_r)/n_r$ y excluyo $u_r=0,1$ por la definición de $C$. En esa abscisa las ordenadas son $y(a_r)+u_r m_r$. Voy a acotar por
\[
                       O\big(m^2/B+m B^3\big)                    \tag{20}
\]
el número esperado de pares distintos con la misma ordenada, sin condicionar el sorteo al examen de la caja.

Si $|u_r|>B$, la igualdad con la recta de $s$ implica
\[
       |u_r(m_r-\theta n_r)-u_s(m_s-\theta n_s)|\le 1 .
\]
Condiciono al valor de $\{\theta n_s\}$. Cada $m_i-\theta n_i$ tiene a lo sumo dos posibilidades conocida la parte fraccionaria correspondiente. La parte fraccionaria de $r$ se calcula en una malla trasladada de $|n_s|/(n_r,n_s)\ge s$ puntos para $\{\theta n_r\}$, pues $s\nmid n_r$. La condición restringe a una unión de a lo sumo cuatro intervalos de longitud $O(1/B)$. El coste es $O(1/B)$ aun dejando libre $\rho$.

Hay $O(B^3)$ índices restantes con $|u_r|\le B$ y denominador reducido $\le B$. Para cada valor $u_r=A/D$ el numerador tiene módulo $\le B^2$. La igualdad $(D-A)a_r+A b_r=D z$ para dos índices daría, al restar y reducir módulo $p$, que la diferencia de índices de los $b_r$ en $X_q$ es divisible por $p$. Es de módulo $<p$ y $p\nmid A q$. Los dos extremos coincidirían, imposible por la distinción de los $|n_r|$.

Para los restantes pares uso $u_r m_r-u_s m_s\in\mathbb Z$. Supongo $N=|n_r|\ge|n_s|$. La red de enteros $(i,j)$ con $u_r i-u_s j\in\mathbb Z$ tiene índice al menos $B$ por la imagen en $\mathbb Q/\mathbb Z$ de una coordenada. La transformo por
\[
                 (i,j)\longmapsto(i/N,\ j-i n_s/n_r).
\]
Su covolumen es al menos $B/N$. El par buscado está en una caja de lado acotado y cada par cuesta a lo sumo $2/N$ de medida. Si la longitud mínima es $\lambda$, la cuenta de puntos en la caja es $O(1+1/\lambda+N/B)$. En efecto las rectas de red paralelas a un vector mínimo están separadas por el covolumen dividido por $\lambda$, y los puntos en ellas por $\lambda$. Si $\lambda$ supera el diámetro basta un punto.

Para $\lambda\ge B/N$ el coste es $O(1/B)$. En otro caso hay $0<|i|\le B$, $|j|\le2B$, $|n_r j-n_s i|\le B$. El caso $i=0$ queda excluido por $B<N$. Dado $r$ hay solo $O(B^3)$ opciones de $n_s$ contando $i,j$ y el resto entero, por tanto a lo sumo ese número de $s$. Esto prueba (20).

Una concurrencia de $\delta m$ rectas en una abscisa candidata da $\gg\delta^2m^2$ pares. Para $m\ge M^{0.2}$, la unión sobre los candidatos y (20) dan probabilidad
\[
       O\left(\delta^{-8}(1/B+B^3/m)\right)=O(M^{-0.006}).
\]
Como $C\le m$, resulta $\mathbb E C\ll M^{-0.003}m$ en ese rango.

Escribo $m_{pqi}$ para los tamaños de las listas de (18). Se tiene
\[
       \sum_{p\ne q}\sum_i m_{pqi}/D_i
              \le \sum_{r:\,g_r^0\ge M^{0.41}} 2(g_r^0)^2/g_r^0
              \le 4|\mathcal R| .
\]
Las listas con $m_{pqi}<M^{0.2}$ aportan al primer miembro de (18) a lo sumo $O(M^{2b+0.2-0.41})=O(M^{0.9542})$ por la suma geométrica. Ambas referencias tienen $\gg LM$ aristas. La esperanza del primer miembro de (18) es por tanto $O(M^{-0.003}|\mathcal R|)$ y basta Markov. Los máximos de (18) dominan también el número de rectas concurrentes fuera de sus extremos de **cualquier sublista posterior** en cada franja de grados.

## 7. Una realización común

### 7.1. El corte y las primeras retiradas

Elijo $\theta$ con la caja de §5.1, la cuota de §4.2 y $\gg LM$ aristas de (12) activadas por (13) sin repeticiones de factor en toda una etiqueta. Para incorporar (18) con el mismo $\rho$, detallo el orden. Por §4.1 y §5.2 la cantidad de esas aristas antes del corte vertical es $\gg LM$ en esperanza y a lo sumo $O(LM)$ siempre. Se puede exigir la cota inferior, con constante menor, en un conjunto de $\theta$ de medida positiva fija. La caja y §4.2 solo cuestan $o(1)$ de medida. Para cada uno de esos $\theta$, exijo en ambos recuentos $1/10\le f_x\le9/10$. En cada recuento la pérdida media en $\rho$ es un quinto de su tamaño. Por Markov la probabilidad de perder más de la mitad en alguno de los dos es a lo sumo $4/5$. Queda medida conjunta positiva fija y se puede imponer (18). Esto fija $\theta,\rho$.

Las cajas admiten una mejora adicional. En §5.1 se puede usar un $E_0$ fijo en lugar de $E$ y definir con él también la excepción de §6. El riesgo $O(E_0^{-2})$ se toma menor que la mitad de la medida positiva fija lograda para las aristas de (12) antes del corte vertical. La estimación de (18) usa solo (16) fuera de la excepción y pone a cero la cuenta dentro de ella. No necesita que la propia excepción tenga medida decreciente. Quedan cajas de lados $O(\sqrt M)$ y $O(\sqrt p)$, respectivamente. En las variantes de §11 la constante se puede elegir en función de las constantes de retención de esa variante.

Las aristas de (12) así obtenidas forman $A_0$. Las reúno, sin duplicarlas, con las de §4.2 que pasaron el corte para formar $G_0$. Todos los sitios son seguros y los de $A_0$ además están en el intervalo central. No se afirma que todas las aristas de $G_0$ cumplan (5).

### 7.2. Preparar las marcas auxiliares

Para cada $p$ activo, los puntos enteros con primera coordenada $x\equiv c_p\bmod p$ son exactamente
\[
                        (c_p,0)+i v_p+j v'_p,\quad i,j\in\mathbb Z. \tag{21}
\]
La inclusión y el índice $p$ dan la igualdad. Llamaré celda a un par $(i,j)$, válido si el punto está en la gráfica levantada sobre $I$. En el dominio $0.02\le f_x\le0.98$ marco una celda válida si en el mismo sitio hay al menos $L$ etiquetas activas, incluida $p$. Esas otras incidencias se pueden usar aunque sus aristas no sean de $G_0$. En total faltan a lo sumo $L|U|=o(M)$ marcas en esos dominios seguros. En cada etiqueta la diferencia de índices entre dos celdas válidas es $O(H_p)$ en ambas coordenadas. Por ejemplo se divide $\det(Z(x)-Z(x'),v'_p)$ por $p$ y se usa $|y(x)-y(x')-\theta(x-x')|\le1$ y la cota de pendiente de §3. La otra coordenada se trata con $v_p$.

Tomo $N=\lfloor H_p/100000\rfloor$ en cada etiqueta. Primero retiro de $A_0$ las aristas con alguna incidencia sin marca, con coste a lo sumo $L^2|U|=o(LM)$ por (1) y la cota superior de grado por sitio. Después retiro las etiquetas con más de $10^{-4}N^2$ marcas ausentes en su dominio seguro. En las demás retiro las aristas en celdas donde la fila o la columna de (21) haya perdido más de $N/100$ de esas marcas. Esta cuenta de ausencias en una fila o columna se hace en todo su dominio seguro. El coste es $o(LM)$. Cada etiqueta retirada cuesta $O(L K_p)$ por al menos una constante por $K_p$ ausencias. En la otra retirada, cada fila o columna afectada tiene $O(H_p)$ sitios, de grado a lo sumo $L$ en $A_0$, y más de una constante por $H_p$ ausencias. Cada ausencia se cobra a lo sumo en una fila y en una columna. Se fijan las marcas auxiliares **antes** de hacer las retiradas. Cuando se requiera, una marca podrá obtenerse de un encuentro real en ese sitio con otra etiqueta activa. Al restringir $A_0$ no se quitan las clases originales.

### 7.3. Grados inferiores

Sobre $A_0$ ya recortado retiro repetidamente las aristas afectadas si se da alguna de las condiciones siguientes, con $\gamma>0$ fija suficientemente pequeña.

1. Una incidencia $(p,x)$ tiene grado menor que $\gamma L$.
2. Un segmento de alguna de las tres direcciones tiene grado menor que $\gamma L H_p$.
3. Una etiqueta tiene grado menor que $\gamma L K_p$.

Se retiran solo elementos con aristas. La suma de los costes de los tres tipos es $O(\gamma LM)$ por (9), pues hay a lo sumo $K_p+1$ sitios y $O(H_p)$ segmentos disponibles en $p$. Se obtiene $A$ con (5)–(6). En particular, el número de sitios distintos en cada etiqueta de $A$ es al menos $\gamma K_p$, y en cada segmento usado al menos $\gamma H_p$. Como sus longitudes son $O(H_p)$, cada etiqueta usa $\gg H_p$ segmentos de cada dirección. Sumando $\deg(p,x)\le L$ resultan $\gg M$ incidencias. Si $d_A(x)$ cuenta las etiquetas de esas incidencias en $x$, entonces $\sum d_A(x)^2\le\sum d_A(x)+n_A^2$ por la unicidad del encuentro por pareja, aun si alguna pareja en un sitio quedó sin arista. Por Cauchy y (9) hay $\gg M^{2-2b}\log^2 M$ sitios. En cada uno hay $\gg L$ etiquetas por el grado inferior por incidencia.

Partiendo de $G_0$ aplico las mismas tres reglas con umbral $\gamma'$ menor que $\gamma/4$. Aplico además la regla siguiente. Si en una etiqueta con al menos dos sitios el grado fuera del sitio de mayor grado es menor que $\gamma' L K_p$, quito de ella todas las aristas exteriores a ese sitio. Esto cuesta a lo sumo $\gamma'L K_p$ una sola vez por etiqueta. No se pierde ninguna arista de $A$, porque, mientras siga intacto, en cada una de sus etiquetas aporta al menos $\gamma L K_p-L$ aristas fuera de cualquier sitio único. Se obtiene $G$ con (6) por (10), pues el coste total $O(\gamma' LM)$ es $o(J)$. Cada etiqueta de $G$ tiene un solo sitio o conserva $\gg L K_p$ aristas fuera de cualquiera de sus sitios. Esta precisión se usará en §10.1.

## 8. Rango por mínimos comunes múltiplos

La prueba funciona con el grafo $F$ de etiquetas o con el de sus segmentos primarios, donde dos vértices están unidos por la correspondiente arista de $F$. En ambos hay a lo sumo $M$ vértices eventualmente, por $\sum_p O(H_p)\ll M^{b+(1-a)/2}$. El grado $g_i$ de un vértice $i$ es $\gg L H_-$ como mínimo, y los vecinos usan etiquetas distintas. Fijo las direcciones. En el segundo grafo fijo también el segmento de cada extremo. Para cada arista $ij$ uso el módulo $d_{pq}$ de (4) o, en $A$, el primo de (5). Considero una matriz entera de altura $\le M^C$, $C\ge1$ fijo, con filas $a_i$, tales que en cada arista
\[
                       a_i\equiv u_{ij}a_j\bmod d(ij)               \tag{22}
\]
para una unidad común a todas las columnas. Probaré
\[
                         \operatorname{rk}_{\mathbb Q}\ll_C
                                  \sum_i\frac1{g_i}.                \tag{23}
\]

Para $i$ de etiqueta $p$, un valor positivo dado de $d_{pq}$ determina $s_q$ módulo $s_p$ salvo el signo, pues $h_p$ es unidad. Por el intervalo de los pasos hay $O(M^{(b-a)/2})$ posibilidades, y cada una da una sola etiqueta por $q q'>M>s_q$. Esta es una cuenta de vecinos, aun en el grafo de segmentos. Por consiguiente para cualquier entero $D$ positivo de altura polinómica, el número de vecinos de $i$ con
\[
                        \frac{d(ij)}{(d(ij),D)}<M^{0.1}
\]
es $O(M^{0.1+(b-a)/2+o(1)})$ para los módulos completos. Hay a lo sumo $M^{0.1}\tau(D)$ valores del módulo, escribiéndolo como un divisor de $D$ multiplicado por el cociente pequeño. Para los primos de $A$ el número es incluso $O_C(1)$ para una altura con exponente fijado en función de $C$.

Tomo un orden aleatorio uniforme de todos los vértices. Sean $k=\lceil 40(C+2)\rceil$ y $b_0=k+12$. Declaro deficiente un vértice si no alcanza $b_0$ vecinos anteriores o el mínimo común múltiplo de los módulos de los primeros $b_0$ no alcanza $M^{0.1 k}$. El primer riesgo es $\le b_0/(g_i+1)$. Condicionado a tener suficientes anteriores, sus primeros $b_0$ nombres son una muestra uniforme sin reemplazo. En el paso siguiente el mínimo común múltiplo $D$ de los ya vistos es de altura polinómica. El riesgo condicional de no multiplicarlo por al menos $M^{0.1}$ es
\[
      \ll M^{0.1+(b-a)/2+o(1)}/(g_i-b_0)\le M^{-0.108}
\]
eventualmente, pues $(1-b)/2=0.20895$. Para que falle la segunda condición se necesitan al menos doce pasos fallidos. Sumando sobre sus índices, el riesgo es $O_C(M^{-1.296})=O_C(1/g_i)$. Hay un orden con $s\ll_C\sum_i1/g_i$ deficientes.

Conservo las filas que aumentan el rango al recorrer ese orden. Cada fila anterior, aunque fuera dependiente, está en el espacio racional de las elegidas antes de la fila actual. Llamo $r$ al rango y tomo un menor no nulo $\Delta$ de orden $r$ sobre la base obtenida. Para cada primo $l$, en cada fila elegida no deficiente elijo un vecino anterior que alcance la mayor valuación en $l$ de sus $b_0$ módulos. Resto el múltiplo entero de la fila vecina que da (22) si la valuación es positiva. Hago las restas en orden inverso para ese primo, sobre las mismas columnas. El determinante no cambia por pertenencia al espacio anterior y las filas resultantes son enteras, sin reducir coeficientes racionales módulo $l$. Cada fila tratada aporta al menos la potencia elegida. Repito desde el menor original para cada primo. Resulta
\[
 M^{0.1 k(r-s)}\le|\Delta|\le (M^C\sqrt r)^r\le M^{(C+1)r},
\]
que da (23), incluido el caso de rango cero.

Para las columnas de §1.2 se toma $u_{ij}=s_i/s_j$ módulo $d(ij)$, unidad por (4), donde $s_i$ es el paso de la etiqueta. Se ponen como columnas todas las soluciones enteras de la altura indicada. La suma de (23) es $O(n_F/L)$ en segmentos porque en $p$ hay $O(H_p)$ con grado $\gg L H_p$. En etiquetas se obtiene $O_C(\sum_{p\in F}1/(LK_p))$. No se sustituyó el cociente $H_+/H_-$ por una constante. Para comparar con (23) de B-359, un término por etiqueta sirve también para **diferencias** de realizaciones si se fijan las diferencias internas de los términos. La siguiente construcción evita esa última condición para las posiciones.

## 9. Certificar movimientos del plano con pocos datos de segmentos

### 9.1. Qué contiene un testigo

Un testigo en $p$ designa un punto de la realización inicial, sin comunicar sus coordenadas. Es una incidencia de una pareja o, cuando se permita, un punto auxiliar de $X_p$ sin exigir otra etiqueta. Dentro de cada $p$ se comunican para los testigos las tres particiones por segmento de las direcciones (2), (11) y su suma. Los nombres de las partes son arbitrarios. En cada nueva realización basta imponer que los puntos de una parte en la misma dirección estén en una recta paralela a esa dirección. Si el mismo encuentro se usa en los dos extremos se exige un solo punto para ambos. No se pide que la recta pase por un punto conocido. Las afirmaciones de linealidad valen aun para puntos racionales satisfaciendo solo estas ecuaciones homogéneas. Las afirmaciones sobre clases verdaderas usan además los requisitos indicados en §10.

En una etiqueta plana como en (21) fijo una lista de $q_p$ incidencias que se quieren controlar, llamadas terminales. Para $G$ pueden ser cualesquiera de sus contactos. Para $A$ se usarán los contactos que pasaron §7.2. Con $O((1+q_p)\log M)$ testigos de esa etiqueta, incluidos los terminales, se puede forzar para todos los puntos terminales originales $Z$ y sus nuevos valores $\widetilde Z$ una sola transformación
\[
                         \widetilde Z=H_p^*(Z)=\lambda_p Z+B_p,
                 \qquad B_p\in\mathbb Q^2,\quad \lambda_p\in\mathbb Q .
                                                                    \tag{24}
\]
Cuando se usa $A$, todos los auxiliares se pueden elegir entre las marcas de §7.2, por tanto en encuentros reales. En $G$ se usarán también celdas válidas seguras sin exigirles otra etiqueta. En ambos casos se pueden incluir dos testigos separados en abscisa por más de $M/2$, y tres testigos de posiciones originales $Z_0,Z_0+v_p,Z_0+v'_p$ que satisfacen también (24).

### 9.2. Un cuadrado de índices

Compruebo primero el argumento en un cuadrado de $N\times N$ índices consecutivos de (21), con todas las celdas seguras y válidas. Hay a lo sumo $10^{-4}N^2$ ausencias de marcas en el caso $A$ y en el caso $G$ se usan todas las celdas. Una fila o columna es buena si tiene a lo sumo $N/100$ ausencias. Hay a lo sumo $N/100$ malas de cada clase. Exijo terminales marcados de índices buenos en las dos coordenadas. Renumero desde cero para esta prueba.

En la base $v_p,v'_p$ las nuevas coordenadas en las celdas que se indiquen son $(U_i,V_j)$, pues la primera se mantiene al variar $j$ con $i$ fijo y la segunda al variar $i$ con $j$ fijo. En una diagonal $i-j$ fija, $U_i-V_j$ es constante. Son precisamente las tres particiones por segmento de esas celdas. En efecto las diferencias enteras en una fila, columna o diagonal son múltiplos de la dirección correspondiente, y los segmentos verdaderos por celdas seguras cumplen (3). Recíprocamente, pertenecer al mismo segmento impone la diferencia de índices correspondiente por la base de (21).

Para cada $1\le h\le N/3$ tomo como referencia dos índices buenos $i_0,i_0+h$ y escribo $\Delta_h=U_{i_0+h}-U_{i_0}$. Si $i,i+h$ son buenos, escojo $j$ con las cuatro marcas
\[
              (i,j),\ (i+h,j+h),\ (i_0,j),\ (i_0+h,j+h).
\]
Hay al menos $N-h-4N/100>0$ posibilidades antes de redondeos. Esas cuatro celdas bastan para imponer $U_{i+h}-U_i=V_{j+h}-V_j=\Delta_h$. Para dos buenos $j,j+h$ se llega a lo mismo en $V$ eligiendo primero $i,i+h$ buenos con las dos marcas, posible por la misma cota, y usando la comparación anterior.

Para $r,s\ge1$ y $r+s\le N/3$ se eligen índices buenos $i,i+r,i+r+s$ simultáneamente. Con un número acotado de celdas lo anterior certifica $\Delta_{r+s}=\Delta_r+\Delta_s$. Por las duplicaciones y sumas de uno de la expansión binaria, $O(\log N)$ celdas imponen $\Delta_h=h\Delta_1$ para cualquier $h$ solicitado. Toda distancia entre dos buenos se descompone en un número acotado de pasos de longitud $\le N/3$ por índices buenos. Por ejemplo, si la distancia supera $N/3$, se divide en cinco intervalos iguales y se llevan los puntos de división a buenos a distancia $\le N/100+1$, manteniendo el orden para $N$ grande. De esta forma se imponen para todas las coordenadas solicitadas $U_i=\mu+i\Delta_1,\ V_j=\nu+j\Delta_1$ con $O((1+q_p)\log N)$ celdas. Las referencias usadas se incluyen mediante las marcas de las propias comparaciones. Volver a la base usual da (24) en el cuadrado. Dos terminales que fueran el mismo punto inicial en una etiqueta tienen también el mismo valor nuevo por las dos primeras particiones.

### 9.3. Del cuadrado a toda la etiqueta

Doy los detalles de extremos para que los testigos de las comparaciones anteriores sean puntos verdaderos. Si se desplazan ambos índices en módulos a lo sumo $4N$, el cambio de abscisa es
\[
       \le 4N(s_p+pu)\le 4\cdot208 M/100000<0.01M
\]
y el de la fase real $\theta x+\rho-y$ es $\le0.011\cdot4\cdot208/100000<0.001$. Son cotas también para desplazamientos reales de ese tamaño.

Elijo centros auxiliares en coordenadas reales de (21) para los puntos de abscisa $M/5$ y $4M/5$ y fase $1/2$. Se pasa a centros enteros redondeando los dos índices, con errores $o(M)$ en abscisa y $o(1)$ en fase. Se usan cuadrados de lado $N$ alrededor de ellos. En cada uno hay marcas de índices buenos en ambas coordenadas, y en el primero un triple de tales marcas de la forma $(i,j),(i+1,j),(i,j+1)$. Basta excluir el borde correspondiente y las tres traslaciones de las celdas ausentes o en filas o columnas malas, una fracción menor que $1/10$ en total para $N$ grande. Los dos cuadrados proporcionan testigos de abscisas separadas por más de $M/2$.

Los terminales de $A$ se centran en cuadrados de lado $N$ y por §7.2 tienen índices buenos en ellos. Se conecta cada centro con el primero de los auxiliares por el segmento recto **en índices reales**. Se conectan así también los dos centros auxiliares. En el camino, las dos condiciones interiores sobre abscisa y fase se conservan por linealidad. Se marcan centros a distancia en norma máxima a lo sumo $N/5$ y se redondean. Se requieren $O(1)$ centros por camino porque el diámetro en índices es $O(H_p)$ y $N\asymp H_p$. Los cuadrados sucesivos de lado $N$ son seguros, válidos y se solapan en al menos $N^2/2$ celdas. En cada solape se pueden elegir dos celdas distintas marcadas y de índices buenos en ambos cuadrados. El coste de las malas y ausentes es menor que $N^2/10$. Se añaden las dos a los terminales en ambos. Dos transformaciones de (24) que coinciden en dos puntos distintos son iguales. Esto pega las comparaciones.

En $G$ un terminal puede estar en un extremo de $I$. Parto de un cuadrado con ese vértice y $4N$ pasos en ambas direcciones, positivos si $x\le M/2$ y negativos en caso contrario. Cabe entero por las cotas anteriores y la fase inicial está en $[1/10,9/10]$. Su centro está a distancia al menos $2N(s_p+pu)$ de ambos bordes de abscisas, tomando como bordes $1,M$. Aplico §9.2 en ese cuadrado completo y conecto el centro al auxiliar como antes con cuadrados de lado $N$. El margen en abscisa se conserva por convexidad y cubre el redondeo de los centros. El coste sigue siendo $O((1+q_p)\log M)$. Esto prueba (24) en sus dos dominios sin comunicar ninguna distancia.

Como contraste local, las dos primeras particiones por sí solas no bastan. En un cuadrado completo de al menos tres índices por lado se pueden permutar las columnas cero y uno y mantener las demás. Se siguen usando exactamente los mismos puntos enteros de una misma clase y se conserva la coincidencia por filas y por columnas. La permutación no es de la forma (24) y rompe las diagonales. El contraste se refiere a una etiqueta sin imponer otras relaciones exteriores.

Si los testigos son puntos enteros de una misma clase de $p$ en la nueva realización, los tres testigos vecinos exigen $\lambda_p t,\lambda_p u\in\mathbb Z$ por sus abscisas. Como $(t,u)=1$, $\lambda_p$ es entero. La separación mayor que $M/2$ da $|\lambda_p|<2$. Si las partes distintas de cada partición se realizan por **segmentos distintos** verdaderos, el triple no puede colapsar y queda $\lambda_p=\pm1$, con traslación entera. Se exige esta última condición para la afirmación con signos.


## 10. Aplicaciones de los testigos

### 10.1. Rango al olvidar casi todas las particiones

Tomo $F=A$ o $G$. Solo en esta prueba ordeno sus etiquetas al azar. Para una etiqueta con al menos dos sitios, se pueden distribuir sus vecinos en dos conjuntos de tamaños $\gg L K_p$ sin separar los vecinos de un mismo sitio. En efecto si el mayor sitio aporta al menos un tercio del grado, lo separo y uso §7.3 para el complemento. En $A$ basta la cota $L$ por sitio. Si ningún sitio alcanza un tercio, agrego sitios hasta alcanzarlo y quedan más de un tercio fuera. Si hay un solo sitio uso un solo conjunto de todos los vecinos.

En cada conjunto la probabilidad de que $p$ preceda a todos los vecinos es el inverso de uno más su tamaño. Se puede fijar un orden en el que las etiquetas que fallen en tener un anterior en cada conjunto sean
\[
             s\ll\sum_{p\in F}\frac1{L K_p}\le\frac{n_F}{L K_-}.
                                                                    \tag{25}
\]
Las llamo iniciales. Para cada otra indico una arista hacia un anterior en cada conjunto. Pido como terminales en ambos extremos estas aristas y también una arista cualquiera por etiqueta como representante, en total $O(n_F)$ incidencias. Aplico §9 a todos esos terminales, con $O(n_F\log M)$ incidencias de testigo en total. Si una arista se usa en los dos extremos se trata del mismo punto. La cuenta mide incidencias, no bits.

Las dos coordenadas de todos los terminales, como funciones de cualquier solución racional del sistema de testigos, tienen rango conjunto a lo sumo $3s$. En efecto (24) tiene tres parámetros por inicial. En una etiqueta con dos conjuntos, los dos puntos ya calculados a partir de los anteriores vienen de originales distintos, por lo que fijan linealmente los parámetros de (24). En una de un único sitio todos sus terminales valen lo mismo, ya disponible en un anterior. Esto vale aunque en una solución racional se colapsen puntos, pues se divide solo por una diferencia de coordenadas **originales** no nula. Si se piden como terminales todas las aristas con sus datos de §9, se obtiene el mismo rango para las dos coordenadas con más datos. Para la reducción de información uso solo la lista corta descrita.

Ahora añado las demás parejas de $F$, e incluso cualesquiera parejas prescritas entre sus etiquetas. Por cada una admito un entero $z_{pq}$ de módulo $\le M^{1.08}$ que coincida módulo $p$ y $q$ con las respectivas abscisas representantes de esos primos. Las abscisas terminales son enteras de esa misma altura y satisfacen las mismas congruencias en sus etiquetas. Las demás coordenadas auxiliares solo necesitan realizar las ecuaciones racionales del §9. En particular esto admite todas las realizaciones físicas en $I$ de la lista de parejas y los testigos, sin información de segmentos sobre las parejas añadidas.

Formo la matriz con filas por pareja y columnas por los vectores enteros admitidos de abscisas. Hay un número finito de vectores distintos. Empiezo por una base de las filas terminales, de tamaño $r_0\le 3s$, y la completo con las filas restantes. En un prefijo de tamaño $j\ge r_0$ tomo un menor no nulo de orden $j$. Para cada primo $p$, en todas las filas no iniciales del prefijo que usan $p$, resto su representante, entero y en el espacio de las $r_0$ primeras filas. Igual que en §8 el determinante no cambia, incluidas las restas de filas dependientes. Se multiplica la divisibilidad de los distintos primos partiendo siempre del mismo menor. Así
\[
                       M^{2a(j-r_0)}\le (M^{1.08}\sqrt j)^j .         \tag{26}
\]
Si el rango alcanzara $j=3000s$ se tendría $j\le M^{0.1644}$ eventualmente, por (9) y (25). Aquí $s\ge1$ por la primera etiqueta del orden. Pero $2a(999/1000)=1.162836>1.08+0.1644/2$. Es imposible. Se obtiene (7) por el argumento del prefijo de [B-362 §7](../rango_sin_segmentos/informe.md), ahora desde representantes lineales **anteriores a todas las parejas no indicadas**. Basta leer una base de filas para recuperar linealmente todo el vector. El coste auxiliar $O(n_F\log M)=O(M^b)$ es $o(LM)$.

### 10.2. Pocos grupos y como máximo un sitio excepcional por etiqueta

Doy una conclusión más precisa con testigos adicionales del mismo orden de tamaño. Vuelvo a tomar $F=A$ o $G$, con las referencias $\mathcal R=\mathcal B$ y todas las parejas, respectivamente. Trabajo primero en racionales. Solo al final de la prueba uso las restricciones de realizaciones por clases.

**Imponer las compatibilidades con pocos terminales.** Tomo los $3n_F$ parámetros de (24) y considero las ecuaciones
\[
           H_p^*(Z(x))=H_q^*(Z(x))
       \quad\text{si }p,q\text{ aparecen entre las incidencias de }F
                       \text{ en }x .                               \tag{27}
\]
Estas ecuaciones incluyen las aristas de $F$ y también la coincidencia entre partes disjuntas del mismo sitio. Elijo las parejas que aportan alguna ecuación escalar en una base de filas, a lo sumo $3n_F$ parejas. Añado como terminales esas parejas en ambos extremos. Son encuentros auténticos. Si $F=A$, cada celda de estos encuentros ya era una incidencia de $A$ que pasó §7.2, aunque esa pareja determinada pudiera no pertenecer al grafo. Con la lista reunida con la de §10.1 aplico §9. Por (24) y los terminales comunes valen las ecuaciones elegidas. Por linealidad valen **todas** las de (27). Ni el cálculo de la base ni las coordenadas de las ecuaciones descartadas se comunican en los testigos.

Agrupo las etiquetas que tienen la misma transformación (24) en **todas** las soluciones racionales de (27). Una arista es de cruce si sus etiquetas están en grupos diferentes. Para cada $r$ escribo $h_r^*$ para su cantidad de aristas de cruce, $b_r^*$ para el máximo de ellas en un mismo sitio, cero si no las hay, y señalo uno de esos sitios de máximo cuando hay alguno. Probaré
\[
                    \sum_{r}(h_r^*-b_r^*)\ll M^{-0.001}|F| .        \tag{28}
\]

**Dos aristas de cruce en sitios diferentes.** Fijo $p,q$. Considero todos los $r$ para los que $pr,qr$ están en $F$ y $a_r\ne b_r$ en la notación de §6. Si $p,q$ tienen la misma transformación, cada $r$ de la lista la tiene también por coincidir en dos puntos distintos. En esa situación no hay recorridos con dos aristas de cruce.

Supongo ahora que $p,q$ no están en el mismo grupo y la lista tiene al menos dos elementos. Tomo una solución de (27) que distingue las dos transformaciones. Para cada $r$ de la lista, con $P=Z(a_r)$ y $Q=Z(b_r)$ se cumple
\[
     H_p^*(P)-H_q^*(P)=H_r^*(P)-H_q^*(P)
                         =(\lambda_r-\lambda_q)(P-Q).
\]
Si $\lambda_p=\lambda_q$, el vector constante de la izquierda ha de ser cero por dos direcciones distintas de $P-Q$, imposible. Hay por tanto un único punto $V$ en el que $H_p^*(V)=H_q^*(V)$. La identidad fuerza que esté en todas las rectas $PQ$ de la lista. Su posición es independiente de la solución que distingue las dos transformaciones, porque se cortan dos rectas fijas de direcciones distintas.

Si $V=P$ para un $r$, entonces $H_r^*=H_q^*$ por coincidir en $P,Q$. Esto vale también en todas las soluciones en que $H_p^*=H_q^*$. Por tanto ese $r$ está en el grupo de $q$. Análogamente si $V=Q$, está en el de $p$. Así para los $r$ en que ambas aristas son de cruce, las rectas pasan por un punto común **fuera de sus extremos**. Si la lista de partida era de longitud uno, su recta sola se puede contar por un punto cualquiera distinto de los dos extremos. Esta es la razón de la definición de $C$ en §6.

**Contar las pérdidas.** En $r$ el número de pares ordenados de aristas de cruce en sitios distintos es al menos $h_r^*(h_r^*-b_r^*)$. Cada etiqueta usada tiene $g_r^0\ge\deg_F(r)\gg LK_-\ge M^{0.41}$ para $M$ suficientemente grande. Por lo anterior, al ponderar el par por $1/g_r^0$,
\[
   \sum_r \frac{h_r^*(h_r^*-b_r^*)}{g_r^0}
         \le \sum_{p\ne q}\sum_i C_{pqi}/D_i
         \le M^{-0.002}|\mathcal R|.
\]
Por Cauchy, con $\sum_r g_r^0\le 2|\mathcal R|$ y $|\mathcal R|\ll |F|$, se obtiene (28). En particular, en $A$ donde $b_r^*\le L$, hay solo $O(n_A L+M^{-0.001}LM)=o(M)$ aristas de cruce.

En $G$ retiro las aristas de cruce que no estén en el sitio señalado por **ambos** extremos. Cuestan $o(|G|)$ por (28). En cada sitio con aristas de cruce restantes, todas las etiquetas de esas aristas lo señalaron. Esos conjuntos son disjuntos entre sitios. Pongo $d_*=L K_-$. Retiro los cruces en los sitios señalados por menos de $d_*$ etiquetas. Cuestan a lo sumo $n_G d_*$. En $A$ retiro todos los cruces. En ambos grafos retiro también las aristas internas de grupos de tamaño $<d_*$. Cuestan a lo sumo $n_F d_*$. En efecto por (9)
\[
                     n_F d_* \ll LM/\log M=o(|F|).
\]
Quedan a lo sumo $n_F/d_*$ grupos grandes y $n_F/d_*$ sitios excepcionales grandes, que en conjunto dan todas salvo $o(|F|)$ de las aristas. La elección es independiente de la nueva realización. Si se piden de nuevo los grados de (6) se puede podar como en §7.3 con constante menor sin tocar los testigos. La afirmación de pérdida $o(|F|)$ es antes de esa poda adicional.

**De las predicciones a las posiciones reales.** En una nueva realización por clases enteras, con las tres particiones realizadas por segmentos verdaderos y distintos para partes diferentes, (24) da $\lambda_p=\pm1$ y vector entero por §9.3. Sea $B_{p,1}$ la primera coordenada de su traslación, de módulo $\le2M$ por un terminal. Por la arista representante de cada $p$,
\[
                      \widetilde c_p\equiv\lambda_p c_p+B_{p,1}\bmod p .
\]
En toda pareja de $F$, la predicción $\lambda_p x_{pq}+B_{p,1}$ coincide con la del otro extremo por (27). Coincide con la nueva abscisa módulo $p q$. La diferencia es de módulo $\le4M<pq$ eventualmente, luego las dos son iguales en los enteros. Esta conclusión incluye las parejas para las que ni siquiera se han fijado los segmentos. Todas las incidencias de un mismo sitio se desplazan a la vez por (27). Quedan excluidas las asignaciones alternativas que alteren las posiciones internas de un grupo por otro mecanismo manteniendo los datos escasos. Basta conocer la imagen de dos abscisas distintas por grupo grande y una por sitio excepcional grande para determinar las imágenes en la parte conservada. No se afirma que toda traslación de cada grupo sea realizable ni que la ordenada de una arista sin datos se traslade igual.

### 10.3. Comprobación aritmética directa para signos

Si agrupo solo por la igualdad de las aplicaciones de abscisas en **todas las realizaciones físicas** con los testigos, se obtiene la cota alternativa $\sum_r(h_r^*-b_r^*)\le n_F^{3/2}$ para estos nuevos grupos. Esta cuenta prescinde de (18) y sirve de contraste con el dominio racional de §10.2.

En efecto, para dos etiquetas $p,q$ con al menos dos caminos $p,r,q$ en sitios distintos, si sus signos coinciden en una realización, también sus traslaciones en abscisa coinciden. Al restar las dos igualdades en los extremos del camino, la diferencia de traslaciones es divisible por $r$ porque $r\mid b_r-a_r$. Hay dos tales primos y el módulo de la diferencia no excede $4M$. Si los signos son distintos, en cada camino el signo de $r$ coincide con el de uno de los extremos y por tanto las dos aplicaciones correspondientes son iguales, pues comparten una abscisa de encuentro. Las dos aplicaciones de $p,q$ se igualan en una única abscisa perteneciente a **cada** pareja $\{a_r,b_r\}$. Esa abscisa no depende de la realización con signos distintos porque dos parejas de la lista tienen $|b_r-a_r|$ distintos y se cortan a lo sumo en un elemento.

Por tanto, si $p,q$ están en el mismo grupo, $r$ lo está por las dos coincidencias. En caso contrario, en todas las realizaciones que los distinguen, cada $r$ está de acuerdo con el extremo opuesto a la abscisa de corte. En las que no los distinguen está de acuerdo con ambos. En ningún caso con dos caminos pueden ser ambas aristas de cruce en uno de ellos. Resulta $\sum_r h_r^*(h_r^*-b_r^*)\le n_F^2$ y basta Cauchy. La distinción entre sitios sobrevive a través de los números originales de los encuentros, aunque se esté examinando otra realización.

## 11. Por qué hay que separar los factores distintos de la masa $J$

Pruebo una obstrucción incluso para direcciones sin la caja de §5.1. Pongo $X=M^b$, $Z=M^{0.005}$ y admito $(\log M)^2\le Y\le Z^{1/16}$. Para cualesquiera $\theta$ y etiquetas activas por (2), **fijada cualquiera de ellas $p$**, hay
\[
             O\left(\frac{X\log Y}{(\log M)^2}\right)              \tag{29}
\]
otras etiquetas $q$ para las que $d_{pq}$ tiene un divisor primo mayor que $X/Y$. No se exige encuentro, ni coprimalidad de $s_p,s_q$, ni se imponen los intervalos de (13) o (14). Esta estimación, a diferencia de (8), mira los factores casi del tamaño de $X$ y cobra a la vez la primalidad de la etiqueta.

### 11.1. Dos formas lineales en una progresión

Necesito una criba superior elemental. En un intervalo real de longitud $J_0$ de una variable entera, sean dos formas afines de coeficientes enteros, con las dos pendientes y su resultante no nulos, todos de altura polinómica en $M$. Sea $A$ el valor absoluto de la primera pendiente. El número de entradas donde la primera forma no tiene divisores primos hasta $Z$ y la segunda no los tiene en $(Y,Z]$ es
\[
                  \ll J_0\frac{A}{\varphi(A)}
                         \frac{\log Y}{(\log M)^2}+O(Z^6).          \tag{30}
\]
Para los primos $l\le Y$ que no dividen $A$ prohíbo la única raíz de la primera forma. Para $Y<l\le Z$ que no dividen las pendientes ni el resultante prohíbo las dos raíces distintas del producto de las formas. Los demás primos se omiten. Sea $\nu_l=1$ o $2$ el número de raíces prohibidas en cada primo usado. En lo que sigue los enteros de criba son libres de cuadrados y formados por primos usados. Escribo $\alpha(d)=\prod_{l\mid d}(\nu_l/l)$. Para una entrada llamo $P_0$ al producto de los primos usados para los que cae en una raíz prohibida. El número de entradas con $d\mid P_0$ es $J_0\alpha(d)+O(2^{\omega(d)})$, donde $\omega$ cuenta divisores primos distintos. Esto es el resto chino y la cuenta de puntos enteros en un intervalo.

Para pesos reales $\lambda_d$ en esos $d\le Z$, con $\lambda_1=1$, sumo el cuadrado de $\sum_{d\mid P_0}\lambda_d$. Mayora la cuenta requerida. Defino $h(d)=\prod_{l\mid d}\frac{l-\nu_l}{\nu_l}$ y $G_*=\sum_{d\le Z}1/h(d)$ en los enteros de criba. La forma principal es
\[
 \sum_{d,e}\lambda_d\lambda_e\alpha([d,e])
    =\sum_{j\le Z} h(j)
                  \left(\sum_{j\mid d}\alpha(d)\lambda_d\right)^2 .
\]
Aquí $[d,e]$ es el mínimo común múltiplo y se usó $1/\alpha((d,e))=\sum_{j\mid(d,e)}h(j)$. Tomo la suma interior igual a $\mu(j)/(h(j)G_*)$. Por inversión hacia los múltiplos se obtiene $\lambda_1=1$ y $|\lambda_d|\le1/\alpha(d)\le d$. La forma vale $1/G_*$. El error total es $O(Z^6)$, ya que $2^{\omega([d,e])}\le de$ y se suman $d^2e^2$.

Para acotar $G_*$ por abajo uso el producto de $1+\nu_l/l$ sobre los primos usados hasta $Z^{1/8}$. Por (9) y la convergencia de $\sum 1/l^2$, su parte hasta $Y$ es $\gg\log Y\cdot\varphi(A)/A$, pues para cada divisor primo omitido se tiene $(1+1/l)^{-1}\ge 1-1/l$. Su parte por encima de $Y$ es $\gg(\log Z/\log Y)^2$. Los primos omitidos mayores que $Y$ cuestan $o(1)$ en suma de recíprocos, pues dividen un entero no nulo de altura polinómica, son $O(\log M)$ en número y $Y\ge(\log M)^2$. Al expandir y normalizar los pesos $\alpha(d)$, la media de $\log d$ es a lo sumo $\sum_{l\le Z^{1/8}}2\log(l)/l\le(\log Z)/4+O(1)$. Al menos la mitad del producto procede de $d\le Z$ y $1/h(d)\ge\alpha(d)$. Esto da $G_*\gg(\varphi(A)/A)(\log M)^2/\log Y$ y prueba (30).

### 11.2. Cortar por un vector corto, aun en una red muy estrecha

Escribo $F_p=(s_p,h_p)$ y $F=(s,h)$ para la dirección de un candidato $q$, con $s=qt$. Se tiene
\[
                      0<|\det(F_p,F)|\le 8c X<X.
\]
Si el determinante tiene un factor primo $>X/Y$, su cofactor es menor que $Y$. También $q>Z$. De ahí que se pueda aplicar (30) con $q$ como primera forma y el determinante como segunda.

Tomo $e=(u,v)$ primitivo con $\|\Phi_\theta(e)\|=\lambda$ mínima, $u>0$, pues $\lambda\le2$ como en §5.1 y $u=0$ es imposible. Ninguna dirección activa es paralela a $e$, ya que es primitiva y $u\le2\sqrt M<s_p,s$. Parto los candidatos en franjas disjuntas $P/2<q\le P$, con $P=X/2^i$, hasta cubrir la franja. Así al sumar primero dentro de una franja los múltiplos tienen intervalo de razón acotada. Pongo $T=\sqrt{M/P}$, de modo que $T\le t\le3T$. Se tiene $\|\Phi_\theta(F)\|\ll\sqrt P$. Para cada $t$ considero las rectas
\[
        z=\det(e,F),\qquad 0<|z|\le W_0=C_0\lambda\sqrt P
\]
con $C_0$ absoluto suficiente. Si $g=(u,t)$, necesariamente
\[
                     (u,z)=(u,v t q)=(u,t)=g ,
\]
pues $(u,v)=1$ y $q>u$ eventualmente. Este paso utiliza que la primera forma es un primo grande. Es importante conservar la igualdad y no solo $g\mid z$.

Fijados $z,t$ con alguna solución $F_0=(s_0,h_0)$ en la bola, todas las soluciones enteras de la recta con $t\mid s$ son $F_0+j(t/g)e$ para $j\in\mathbb Z$, por la primitividad de $e$. En la bola $\|\Phi_\theta(F)\|\le C\sqrt P$ se tiene un intervalo de $j$ de longitud $O(\sqrt P\,g/(\lambda t))$ y $F_0$ de coordenadas de altura polinómica. Las dos formas son
\[
         s_0/t+(u/g)j,\qquad
       \det(F_p,F_0)+(t/g)\det(F_p,e)j .
\]
Sus pendientes no se anulan. La primera pendiente por el segundo término constante menos la segunda pendiente por el primero es $s_p z/g\ne0$. Es aplicable (30) con $A=u/g$.

Para $g\mid u$ llamo $N_g$ al número de enteros $z$ con $0<|z|\le W_0$ y $(u,z)=g$. Entonces $\sum_{g\mid u}N_g\le2W_0$ y $N_g\le 2W_0/g$, sin sumar uno porque $z\ne0$. Al sumar las longitudes de (30) hay que cancelar el factor $A/\varphi(A)$. Para ello, por inversión de Möbius sobre $t/g$,
\[
 \frac{A}{\varphi(A)}
       \sum_{\substack{T\le t\le3T\\(u,t)=g}}\frac{g}{t}
 \le \frac{A}{\varphi(A)}\frac gT
           \left(\frac{2T}{g}\frac{\varphi(A)}A+O(\tau(A))\right)
 \ll 1+\frac gT M^{o(1)} .
\]
Se usó $A/\varphi(A)\le\tau(A)$. Así, antes del factor $\log Y/(\log M)^2$, la suma de las longitudes corregidas cuesta a lo sumo una constante por
\[
 \frac{\sqrt P}{\lambda}
       \sum_{g\mid u}N_g\left(1+\frac gT M^{o(1)}\right)
 \ll \frac{\sqrt P}{\lambda}W_0\left(1+\frac{M^{o(1)}}T\right)
 \ll P .                                                           \tag{31}
\]
Esto vale aun cuando $W_0$ sea de orden uno. Si se pidiese solo $g\mid z$ la suma de los términos principales podría perder un factor creciente.

El error de (30) cuesta $O(T W_0 Z^6)=O(M^{0.53})$ por franja. Se suma el término principal geométricamente y el error total $O(M^{0.53}\log M)$ es despreciable frente a $X\log Y/(\log M)^2$. Esto prueba (29).

### 11.3. Un solo sitio que impide la distinción global

Sea $R\ge1$ una cota para las veces que se usa un mismo factor primo entre las aristas de cada etiqueta. Si $R\le M^{0.0002}$ tomo $Y=R(\log M)^2$, dentro del rango anterior para $M$ grande. Por (29), en todo grafo de esas aristas, el grado de cualquier etiqueta es
\[
          \le R X/Y+O(X\log Y/(\log M)^2)
          \ll X\frac{\log(R(\log M)^2)}{(\log M)^2}.                 \tag{32}
\]
Los factores de hasta $X/Y$ aportan como máximo $R$ por entero. En los mayores se cuentan las etiquetas y basta (29) sin factor de repetición. Por (9) el número de etiquetas de la franja es $O(X/\log M)$. En particular ese grafo nunca puede tener $\gg X^2/\log^2 M$ aristas si $R=M^{o(1)}$. Más precisamente, para una cota inferior fija por $X^2/\log^2 M$, (32) fuerza $\log R\gg\log M$ y si $R>M^{0.0002}$ ya se tiene la misma conclusión.

Supóngase que existe una sucesión con $|U|=o(M)$. Fijo $C_0$ suficientemente grande para que $(X/C_0,X]$ tenga $\gg X/\log X$ primos. Basta (9), restando las sumas de $\log p/p$ y tomando $\log C_0$ mayor que dos veces el tope del resto más uno. El intervalo está dentro de la franja eventualmente. Cambio solo esas clases a la clase de $1$. El nuevo tamaño de la unión aumenta a lo sumo en
\[
          O((X/\log X)(M C_0/X+1))=o(M).
\]
Ahora $J\gg X^2/\log^2 M$ por el sitio $1$. Por (32) ninguna dirección con (2) permite retener una fracción fija de todas esas parejas con factores distintos, incluso sin pedir las demás propiedades. Cualquier selección de factores para esa cuota requiere alguna multiplicidad $\ge M^\delta$, con $\delta>0$ en función de la cuota. La unión escasa de partida era una hipótesis. **No se ha exhibido ninguna unión escasa.** La afirmación universal que pretendiera además factores distintos para una proporción fija de $J$ excluiría por sí sola la existencia de toda sucesión escasa. La selección de orden $LM$ evita esta obstrucción y (23) da el rango aun en el grafo amplio.

### 11.4. Hasta dónde se pueden limitar las repeticiones en la masa grande

Hay una cota en la otra dirección que distingue el coste (32) de una pérdida en potencia. En esta variante se vuelve a elegir el arco. Para **todo** $\epsilon>0$ fijo se puede conservar $\gg_\epsilon J$ aristas con (2)–(4) y (6), cada una con un factor primo
\[
           D_{pq}M^{-\beta}<\ell_{pq}\le D_{pq}M^{-\beta/2},
           \qquad 0<\beta<0.0001,                                  \tag{33}
\]
que aparece en **a lo sumo $M^\epsilon$** aristas de cada etiqueta. Si $J\le M^{2a-\eta}$ con $\eta>0$ fijo, se pueden exigir factores **distintos**. Se da en §11.6 un segundo caso de distinción, que permite además exigir los muchos sitios en el mismo grafo. En todos los casos los factores son mayores que $M^{0.581}$. La diferencia respecto de (5) es que el corte de (33) se adapta a $p,q$. Tomo $\epsilon\le0.001$ disminuyéndolo si hace falta.

Primero controlo una lista de multiplicadores para casi todos los primos de la franja. Sean $Q=X/2^i$ los extremos diádicos que cubren la franja y $B_Q=\lceil 3M^{\beta/2}\sqrt{M/Q}\rceil$. Salvo a lo sumo $M^{0.02}$ etiquetas $p$ se tiene para todos esos $Q$ y todos los caracteres no principales módulo $p$
\[
                 \left|\sum_{j=1}^{B_Q}\chi(j)\right|
                           \le B_Q M^{-0.001}.                       \tag{34}
\]
Doy una prueba para evitar una estimación individual de sumas cortas. Para $B=B_Q$ escribo la sexta potencia de la suma como $\sum_{n\le B^6}a_n\chi(n)$, con $a_n$ el número de sextuplas de producto $n$. Así $\sum a_n^2\le B^6 M^{o(1)}$ por $\sum a_n=B^6$ y $a_n\le\tau(n)^5$. Sea $f(t)=\sum a_n\exp(2\pi i n t)$. Por la ortogonalidad de caracteres
\[
       \sum_{\chi\ne1\bmod p}\left|\sum a_n\chi(n)\right|^2
               \le\sum_{b'=1}^{p-1}|f(b'/p)|^2 .
\]
En efecto, para cada $\chi$ no principal, $\sum_{b'=1}^{p-1}\overline\chi(b') f(b'/p)$ es la suma de la izquierda antes del cuadrado multiplicada por $\tau_\chi=\sum_{b'=1}^{p-1}\overline\chi(b')\exp(2\pi i b'/p)$. Al desarrollar $|\tau_\chi|^2$ y agrupar por el cociente de los dos índices, el sumando interior es $p-1$ para cociente uno y $-1$ para los demás, luego $|\tau_\chi|^2=p$. Se puede completar por el carácter principal tras dividir por $p$.

Las fracciones de la derecha para todos los $p$ son distintas y separadas en el círculo al menos por $M^{-2b}$. Los intervalos de longitud $B^{-6}$ centrados en ellas son disjuntos, pues $3(1-b)>2b$. Para cada centro $t_0$ se mayora $|f(t_0)|^2$ por la media de $|f|^2$ en el intervalo más la integral allí de $2|f f'|$. Al sumar, usar Cauchy e integrar las exponenciales, se obtiene
\[
 \sum_p\sum_{b'=1}^{p-1}|f(b'/p)|^2
    \le B^6\int_0^1|f|^2+2\left(\int_0^1|f|^2\int_0^1|f'|^2\right)^{1/2}
    \ll B^6\sum_n a_n^2\ll B^{12} M^{o(1)}.
\]
El número de fallos de (34) en todos los $Q$ es a lo sumo $M^{0.012+o(1)}$. Las etiquetas excluidas cuestan $O(M^{0.02+b})=o(M)$ aristas aun cobrando todos los vecinos.

### 11.5. Cobrar los pasos de longitudes diferentes

En cualquier subgrafo fijo de las parejas originales, escribo $N_p$ para los grados antes de elegir $\theta$ en esta prueba. Para $p$ no excluido en (34), una lista de $N$ de sus vecinos y dos enteros no nulos módulo $p$, la cuenta del §2, con $B=B_Q$, es a lo sumo
\[
                N B_Q^2\big(N/p+O(M^{-0.0019})\big).                \tag{35}
\]
Para precisar la constante del término principal, su contribución es $N^2 B_Q^2/(p-1)$, con la diferencia respecto de $N^2B_Q^2/p$ absorbida en el error porque $N\le M^b$. En los demás caracteres uso (34) y $\mathbb E|A_\chi|^2\le N(1+M^{b-a})$. Se gana $0.002-(b-a)=0.0019$.

Para cada pareja pido el intervalo de determinantes de (13), pero con el factor en (33), excluyendo los valores $p,q$. La cuenta de §4.1 sigue dando medida $\gg_\beta1$ por arista. En efecto el cociente $j=d/\ell$ recorre ahora un intervalo de longitud $\gg M^{\beta/2}$ y $j\le M^\beta$. La suma de $1/\ell$ está uniformemente acotada por abajo por (9) con exponentes en un compacto, ya que el intervalo de exponentes tiene largo $\beta/2$ y excluir $p,q$ cuesta $o(1)$. La unicidad del factor sigue de $2(a-\beta)>b$.

Para dos aristas en $p$ con el mismo factor, el mayor de sus otros dos primos está en algún $(Q/2,Q]$. El menor es $>Q/(2M^\beta)$ por (33). Uso todos los $N$ vecinos en $(Q/(2M^\beta),Q]$, de manera que **se cuentan también las repeticiones entre intervalos diádicos distintos**. Ambos multiplicadores están acotados por $B_Q$. En (17) se tiene ahora
\[
                |u|,|v|\le M^\beta,\qquad
                0<|j|\ll M^\beta\sqrt{Q/p}.
\]
En esta fórmula $j$ es el cociente entero de (17), distinto de los dos cofactores de las aristas. Se cuentan $O(M^\beta\sqrt{Q/p})$ elecciones sin sumar uno, por ser no nulo. Para cada terna de valores con sus signos, (35) cuenta los dos vecinos y sus múltiplos y la igualdad entera determina $t_p$. Se cobra $O(\sqrt{pQ}/M)$ de medida por una arista, como en §4.1. El coste en esperanza para ese $p,Q$ es por tanto
\[
 \ll M^{3\beta}\sqrt{Q/p}\,
       N B_Q^2\big(N/p+O(M^{-0.0019})\big)\frac{\sqrt{pQ}}M
 \ll N M^{4\beta}\big(N_p/p+M^{-0.0019}\big).                        \tag{36}
\]
La cancelación de las dos raíces evita pagar la razón de los extremos de la franja. Es lícito sumar los $N$ con coste $O(N_p\log M)$.

Si todos los grados cumplen $N_p\le p M^\beta$, la suma de (36) es $O(J M^{5\beta}\log M)$. Elijo $\beta<\epsilon/10$. En una multiplicidad $m>M^\epsilon$ se pueden cobrar las $m$ aristas a $O(M^{-\epsilon})$ por pareja de repeticiones. La pérdida esperada al retirarlas en todas las etiquetas es $o(J)$. Si se dispone de $N_p\le p M^{-\xi}$ para un $\xi>0$ fijo, tomo $\beta<\min(0.0001,\xi/8)$. Resulta $o(J)$ **sin** el descuento por multiplicidad. Se pueden retirar todas las repeticiones.

Compruebo ahora los grados de entrada. En el grafo original se pueden quitar las etiquetas con $N_p>p M^\beta$ a coste $o(J)$. Si son $s$, se tiene $s^2/2\le\sum_{\rm quitadas} p\le2J M^{-\beta}$. Para cualquier conjunto $S$ de $s$ etiquetas, por Cauchy y por la unicidad de la pareja en dos sitios,
\[
       \sum_{p\in S}\deg_{\rm original}(p)
          \le\sum_x d_S(x)d(x)
          \ll\sqrt{(M+s^2)J},                                      \tag{37}
\]
donde $d_S$ restringe el recuento a $S$. Uso $M=o(J)$ por (10). Si $J\le M^{2a-\eta}$, las etiquetas con $N_p>p M^{-\eta/4}$ son a lo sumo $2J/M^{a-\eta/4}\le2\sqrt J M^{-\eta/4}$, y (37) permite el segundo caso con $\xi=\eta/4$.

Queda una referencia con $\gg J$ aristas en ambos casos. Por la cota inferior de activación y la pérdida esperada hay un conjunto de $\theta$ de medida positiva fija para el que sobreviven $\gg J$ aristas. Hago el corte vertical y la poda de $G$ como en §7 sin tener que proteger $A$. Se puede imponer (18) para la referencia de todas las parejas. Resultan el grafo de §11.4, la cota de rango de §8, incluso usando solo los factores de (33), y las conclusiones de §§9–10 para el dominio de $G$. En §8, para usar (33), el número de vecinos de incremento pequeño es $O_C(M^\epsilon)$ porque el primo tendría que dividir el mínimo común múltiplo anterior. Se usó $\epsilon\le0.001$.

### 11.6. Exigir a la vez los muchos sitios

En §11.4 se puede exigir simultáneamente otra selección de orden $LM$ que tenga los muchos sitios de §1.1 en el mismo levantamiento, con (4) sin pedirle (5). En efecto, se repite §4.2 dando peso $L/d(x)$ a los sitios centrales con $d(x)\ge2L$, y cero a los restantes. La suma de los pesos por $d(x)^2$ es $\asymp LM$ por (9). Las pruebas de varianza por sitio y Markov, y la de la cola por pareja, se aplican con estos pesos fijos y esa normalización. Se recogen $\gg LM$ parejas ponderadas con probabilidad $1-o(1)$. Tomando los órdenes cíclicos de §4.1 uniformes independientes de $\theta$, cada pareja del sitio entra con probabilidad $2\lfloor L/2\rfloor/(d(x)-1)\gg L/d(x)$. Condicionando en $\theta$, la esperanza en esos órdenes es $\gg LM$ y la cota superior $O(LM)$, de modo que se puede imponer esa cuota en un conjunto de medida conjunta positiva fija junto con la de §11.4. Para (18) se condiciona en cambio en los órdenes antes de elegir $\theta,\rho$, con cota de fallo uniforme. El corte vertical simultáneo de §7.1 y los pasos de §§7.2–7.3 dan los sitios anunciados. Los dos grafos se pueden podar por separado. No se ha exigido aquí la distinción de los factores de la segunda selección.

Hay un caso en que se logra **todo en un único grafo**, incluida la distinción de factores en una proporción fija de $J$. Basta que existan constantes fijas $C,c_3>0$ tales que
\[
               \sum_{x:\,d(x)\le C J/M}\binom{d(x)}2\ge c_3 J .      \tag{38}
\]
Esta hipótesis no incluye cota superior de potencia para $J$.

Pruebo algo más general. Sea $L_*\to\infty$ y supóngase que se dispone, antes del arco, de un grafo de parejas auténticas con $\gg J_*=L_* M$ aristas y grado por incidencia a lo sumo $C L_*$. En (38) se toma $L_*=J/M$ y se usan sus parejas. La cota superior del tamaño del grafo es $O_C(J_*)$ por (9). Por el límite de grado en cada sitio y (9), se pueden quitar los $x$ fuera de $[\tau M,(1-\tau)M]$ a coste $O(C(\tau+o(1))J_*)$, con $\tau>0$ fijo arbitrariamente pequeño.

Para aplicar (37) en este grafo sin pagar $J$, se usa $\min(d(x), C L_*)$ en lugar de $d(x)$. La suma de sus cuadrados es a lo sumo $C L_* \sum_x d(x)=O_C(J_*)$. Retiro las etiquetas $p\le \sqrt{J_*}\, M^{-\nu}$, $\nu>0$ fijo pequeño, a coste $o(J_*)$ por esa versión de (37). Las de
\[
                   \sqrt{J_*}\, M^{-\nu}<p\le\sqrt{J_*}\,M^\nu
\]
cuestan $O(C(\nu+o(1))J_*)$ en las parejas recortadas. Las etiquetas excepcionales de (34) cuestan también $o(J_*)$ por el recuento al final de §11.4. Para la franja intermedia, la suma de $1/p$ en la intersección con la franja es $O(\nu+1/\log M)$ por (9) con exponentes variables en $[a,b]$. Se multiplica la masa de incidencias por $C L_*$. Tomo $\tau,\nu$ suficientemente pequeños para que queden $\gg J_*$ aristas. En cada etiqueta restante
\[
              N_p\le 2C L_* K_p=2C J_*/p\le p M^{-\nu}
\]
eventualmente. Sirve (36) con $\xi=\nu$ para retirar todas las repeticiones a coste $o(J_*)$ en media, pues se suma sobre el grafo recortado y $\sum N_p=O_C(J_*)$.

Elijo el arco y la fase como antes. Se puede imponer también la cuota de §4.2 para $J$ por su probabilidad $1-o(1)$. Los pasos de §7.2 se aplican tomando $N=\lfloor\tau H_p/100000\rfloor$ para los cuadrados. La pérdida por las marcas ausentes y por las filas o columnas malas es $o(J_*)$, pues se cobran $O_C(L_*)$ por incidencia perdida y siguen faltando $o(M)$ marcas con el umbral original $L$. La nueva constante para $N$ mantiene los cuadrados de §9.3 dentro del intervalo desde los centros de abscisa entre $\tau M$ y $(1-\tau)M$. Podo con los tres umbrales de (6) sustituyendo $L$ por $L_*$. El coste es $O(\gamma L_* M)$, admisible para $\gamma$ suficientemente pequeño. El grado superior por sitio en cada etiqueta es $C L_*$. Quedan $\gg J_*$ aristas, $\gg M$ incidencias en sitios de $\gg L_*$ etiquetas y en cada etiqueta $\gg K_p$ sitios distintos, con factores grandes distintos y las conclusiones de §§8–10 con $L_*$ en los grados. El recuento ponderado de (18) se usa con el grafo de referencia antes del arco de tamaño $\asymp J_*$, como para $\mathcal B$. La prueba es idéntica por $J_*\gg M$. Para §10.1 basta que el grado fuera de un sitio sea $\ge\gamma L_* K_p-C L_*$.

**Aplicación sin (38).** Siempre se puede usar $L_*=M/|U|$. En efecto, por (9) descartar los sitios con $d(x)<c_4 L_*$ cuesta a lo sumo $c_4 M$ incidencias con $c_4>0$ fijo tan pequeño como se desee. En los restantes repito la construcción cíclica de §4.1 con $\lfloor c_4 L_*/4\rfloor$ sucesores. Resulta el grafo de entrada, con $J_*=M^2/|U|$. El grado de las marcas auxiliares sigue usando $L$ de (1) y la selección retiene las aristas con grado de orden $L_*$ por incidencia. Se alcanza así el orden de la cota inferior de Cauchy en (10) con factores distintos. En particular se cubre una proporción fija de $J$ si $J=O(M^2/|U|)$.

La prueba discrimina el régimen de (38) de la concentración de (32). Si en una subsucesión la fracción de (38) tiende a cero para cada $C$ fijo, casi todas las parejas se pueden apoyar en incidencias de masa $o(M)$ tras un corte creciente lento. En efecto, por encima de $C J/M$ hay a lo sumo $M\sum d(x)^2/(C J)\ll M/C$ incidencias. En el ejemplo condicional del §11.3 el centro añadido por sí solo tiene masa de incidencias $o(M)$ y masa de parejas comparable a $J$. Allí (38) es imposible. La retirada anterior con $J_*=J$ exigiría que quedasen etiquetas mayores que $\sqrt J\,M^\nu>X$. No se deduce de ello una densidad positiva de la unión.


## 12. Consecuencia para el #688 y lo pendiente

### 12.1. El margen que daría la exclusión

Reconstruyo el traslado de [B-324 §1](../descuento_general/informe.md), [B-333 §1](../rectas_digitos/informe.md) y B-359 §2.1. Si se excluyese toda sucesión de uniones escasas de (1), existiría $\delta>0$ **uniforme** tal que eventualmente todas las elecciones de las clases tendrían $|U|\ge \delta M$. En efecto, de lo contrario se extraería una sucesión con cocientes tendiendo a cero.

En el intervalo original $[1,n]$ tomo un corte fijo $z<1/e$ positivo y una clase por cada primo de $(n^z,n]$. Pongo al final los primos $n^u<l\le n^v$, con
\[
 u=0.367880,\qquad v=0.367882,\qquad
 u\sum_{j=0}^9 1/j!-1=1277/907200000>0,\quad
 a(1-v)-v=2669/250000000>0.
\]
Luego $1/e<u<v<a/(1+a)$. Si $s_l\in[1,l]$ es el primer término de esa clase, su longitud entera es $M_l=1+\lfloor(n-s_l)/l\rfloor=n/l+O(1)$. Para $M_l^a<p\le M_l^b$ se tiene $p>n^v$ eventualmente de modo uniforme, y $p\le n$. La clase original $c_p$ de cada uno de esos primos anteriores marca en la fila de $l$ **toda** la clase de índices
\[
                     i\equiv 1+(c_p-s_l)l^{-1}\pmod p ,
                           \qquad 1\le i\le M_l .
\]
Por la hipótesis de densidad positiva habría al menos $\delta M_l$ aciertos de esa fila que ya se habían contado. Si $D(x)$ es el número de aciertos en $x$, el desperdicio $W=\sum_x(D(x)-1)_+$ cuenta uno por incorporación posterior a la primera en cada sitio. No hay doble descuento indebido entre filas. Por (9)
\[
 \frac Wn\ge\delta\log(v/u)-o(1)=\omega-o(1),\qquad
 \frac1n\sum_xD(x)=-\log z+o(1).
\]
Los pisos cuestan $O(\pi(n))=o(n)$ en la capacidad. Para $\exp(-1-\omega)<z<1/e$ quedaría una proporción positiva de huecos. Por monotonía respecto del extremo inferior estricto, se tendría $\limsup_n\varepsilon_n\le \exp(-1-\omega)<1/e$. En sentido inverso, en casi coberturas con $o(n)$ huecos y cortes tendiendo a $1/e$ la capacidad es $(1+o(1))n$, se tendría $W=o(n)$ y alguna fila final tendría fracción de índices marcados por esos primos anteriores tendiendo a cero, por la misma suma ponderada. La conclusión local es por tanto necesaria también para esa eventualidad.

**No se ha probado ese margen.** La exclusión de configuraciones alternativas de §10 no excluye la realización de partida. En (27) siempre sirve la identidad. El ejemplo de §11.3 depende también de la hipótesis de unión escasa. Incluso si se lograra la exclusión para esta franja, la sola estimación por estas filas con este par $u,v$ solo podría usar
\[
     \omega\le\log(b/a)\log(v/u)
         \le\frac{(b-a)(v-u)}{a u}=\frac1{1070530800}<10^{-9}
\]
porque $\delta\le\log(b/a)$. No bastaría por sí sola para el umbral de $0.36$ del [resumen del obstáculo](../../../docs/research/bottleneck-brief.md).

### 12.2. Una restricción adicional para iniciar el siguiente ensayo

La primera dificultad es forzar incompatibilidad **en la misma realización original**. Hay una cuenta más local que la del rango para ensayarlo. Fijo una arista $pq$ de $A$ en el sitio $x$. Supongo que un segmento primario de otra etiqueta activa $r$ corta a los dos segmentos de esa arista en sitios distintos de $x$ y entre sí. No exijo que esos dos contactos sean aristas elegidas. Las tres direcciones satisfacen
\[
               i v_p-j v_q=k v_r,\qquad (i,j,k)=1,\qquad ijk\ne0 .
\]
Se obtiene dividiendo las tres diferencias de índices por su máximo común divisor, luego cada coeficiente tiene módulo $O(H_+)$. Por primitividad de $v_r$, $|k|$ divide las dos coordenadas del miembro izquierdo. Al tomar determinantes con $v_p,v_q$ se ve que $k$ divide $i d_{pq}$ y $j d_{pq}$, así $|k|\mid d_{pq}$. Como $|k|<\ell_{pq}$, se tiene $|k|\le d_{pq}/\ell_{pq}\le M^{0.0011}$. Además
\[
      |i|=\frac{|k|d_{qr}}{d_{pq}}\ll |k|\sqrt{r/p},\qquad
      |j|\ll |k|\sqrt{r/q} .
\]
Aquí se usó $d_{qr}\ll\sqrt{qr}$, también sin selección, y (4). Una terna determina $v_r$ y su primera coordenada lleva un solo primo de la franja. Se puede incluso mejorar el recuento directo de las ternas. Como $|k| d_{pr}=|j|d_{pq}$, se tiene $\ell_{pq}\mid d_{pr}$. Hay $O(\sqrt{pM^b}/\ell_{pq})$ posibilidades para ese determinante positivo y para cada una $O(\sqrt{M^b/p})$ primeras coordenadas $s_r$ por el argumento del §8. Por tanto, para cada arista de $A$ hay $O(M^b/\ell_{pq})=O(M^{0.0011})$ etiquetas $r$ posibles, incluso contando todos los segmentos primarios auténticos que puedan intervenir. Con (33) se puede usar $\beta+b-a$ en el exponente. Esta cuenta deja fuera las concurrencias en el propio $x$.

El primer ensayo siguiente es contar esos terceros segmentos en los grupos grandes de §10, quitando el requisito de que los otros dos contactos sean aristas. Concretamente, para cada pareja conservada y cada otro primo activo $r$, los dos sitios originales $x_{pr},x_{qr}$, si existen, deben cumplir
\[
 s_p\mid x_{pr}-x,\qquad s_q\mid x_{qr}-x,\qquad
 s_r\mid x_{pr}-x_{qr}.
\]
En los dos primeros segmentos la pertenencia es entonces automática. Para el tercero basta tener además una de sus fases en el intervalo seguro. Una cota inferior total que supere $M^{0.0011}$ veces el número de aristas por un factor creciente contradiría la cuenta anterior. El primer control adverso es imponer las dos primeras divisibilidades antes de promediar en $r$. Cada una requiere un divisor en un intervalo corto de múltiplos y pueden fallar para índices individuales. La abundancia de sitios en (6) por sí sola no prueba esa cota inferior. El sistema es una prueba concreta para la aritmética que sigue faltando.


## 13. Relevo, procedencia y controles

**Fuentes.** Ficha B-365 del catálogo en la cabeza indicada al inicio, clave de alcance `3aea636a3b3fee9693a50051bccc3b17d77521d770e5faf4811d3a1e264c0117`. Cotejadas las siete fuentes fijadas y sus huellas, la reserva, los relevos y la evidencia de B-359 y B-362. Lectura de las fuentes fijadas, incluidos B-359, su dictamen y B-362. En los antecedentes suplementarios se hizo una lectura dirigida, parcial fuera de los pasos pertinentes. Se usaron para contraste B-330 §2.2, la transferencia de B-324 §1 y B-333 §1, la rigidez de B-353 y el dictamen de B-362 con sus anexos. No se presupone la validez de las propuestas de los anexos, ni se usa una cota externa para los caracteres. La revisión de B-362 ya estaba incorporada en `d826ecee27369dbf9bfc48489af77675374df753`. La comprobación de §2 se refiere al anexo A de la lectura de B-359, integrada en `4381dc66af139ff93935ca4bc8034f336b6e2110`.

La copia no tiene remoto configurado. Cotejé también por lectura la referencia local `main` hasta `a3cd1b2b8994bdc9eaa58ed2f1dda6fa56606bd4`, versiones 164/15/348. El cambio de estado registra B-361. La ficha y las fuentes de B-365 no cambiaron. Esta entrega es una prueba escrita de autor con cálculos de contraste, pendiente de lectura matemática por otro agente. No se ejecutó Lean ni se modificó código de Lean, el estado o la coordinación.

**Cálculos.** Para el programa propio se comprobaron quince ensayos y sus quince mutaciones. Los parámetros finitos son de prueba. No se presupone que en ellos se verifiquen las hipótesis asintóticas de una unión escasa.

* Treinta desigualdades racionales, sexto momento en $p=43$ con productos que envuelven el módulo, barrido de fracciones frente al resto chino para cinco primos y comprobación de la reducción por Möbius con 144 parejas de divisores. La prueba de (17) cuenta por dos métodos las 56 posibilidades, 28 de cociente negativo.
* Siete matrices con potencias compartidas de los módulos y un representante que requiere coeficientes racionales en la base anterior. Un cuadrado de $127^2$ puntos verifica las tres direcciones y ambos extremos de cada segmento. El certificado para cuatro terminales usa 67 celdas, con faltantes artificiales, y se comprueba por eliminación exacta que la dimensión sobre las ocho coordenadas indicadas es tres. Se prueba el certificado concreto, sin aplicar a esos faltantes la hipótesis asintótica de §9.
* Ocho rectas de conexión comprueban restos y rangos en casos concurrentes y no concurrentes. La enumeración de signos sobre parejas de caminos incluye 26 asignaciones con signos extremos opuestos. Se contrasta la partición de 320 vectores en progresiones, la igualdad $(u,z)=(u,t)$ y la partición de 900 valores de $z$, la forma cuadrática de la criba con una o dos raíces en el periodo 85085, el paso de sumas multiplicativas a aditivas en 98 fracciones y el tercer lado de un triángulo con determinante 21 y factor señalado 7.

Comandos desde la raíz de la copia y salidas completas. Repetidos insertando `-O` tras `python3`, con código 0 en la ejecución positiva y 10 en la de fallos provocados.

~~~text
python3 research/packets/segmentos_propios/verificar.py
CONTROL_OK (30, '1637/30000', '1277/907200000') (319, 14173, 195, 319) (209, 20) (144, 6) (56, 28) 7 (16129, 127, 127, 253) (67, 23, 63, 3) (19, 10, (2, 3)) (82, 26) (320, 48) (1683, 900) (12, 85085, '2376/5221') (98, 705956, 40151136, 44602316) (88, 36)
python3 research/packets/segmentos_propios/verificar.py --self-test
VIOLATION: margen de exponentes, productos congruentes, signo del determinante, reducción de Möbius, signos del cociente, producto en lugar del mínimo común múltiplo, primitividad, partición de las diagonales, resto de la abscisa del centro, dos cruces en un camino, paso de la fibra, igualdad de los divisores de la fibra, forma cuadrática de la criba, separación de la criba grande, factor del tercer paso
~~~

Las salidas ordinarias y optimizadas fueron idénticas byte por byte y el canal de error estaba vacío. Se ejecutaron además los siete programas de antecedentes de la lista final con los mismos cuatro modos, códigos y prefijos. En los 32 procesos se usaron Python 3.12.14 sobre Linux x86_64, límite de espacio de direcciones 2000000000 bytes y límites de CPU y tiempo de pared de 7 segundos por proceso. El mayor tiempo de pared observado en la serie fue 3.853 segundos. Repetidos los cuatro modos del programa propio tras reforzar la criba, el máximo en su versión final fue 1.444 segundos. Los SHA-256 de las salidas propias, incluyendo el salto final, fueron

~~~text
c968906dce2c319e577f7b50ca71db1f6b906c9bcab38eccf17a232d5a40ab94  positivo
529d3699d7aed40034c8fc38b2c1dbd5e8675ebaf30cff68b4667e1d242c3784  negativo
~~~

El control local `python3 tools/check_public.py` informó `3187 archivos, 531 módulos, 335 lemas y objetivos, 225 investigaciones y 6 reservas. Control local OK.` Se ejecutó también `git diff --check`. Como la entrega consta de dos ficheros nuevos sin añadir al índice, se revisaron asimismo los espacios de cada uno contra `/dev/null`.

**Huellas SHA-256** de las siete fuentes fijadas, los antecedentes suplementarios, los controles de entrada y el programa de esta entrega.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194 docs/research/bottleneck-brief.md
185a8a83d6d7ec806df5d82aff7d6b6bd12777f7c5054e6f4067773e6abd8196 research/packets/arcos_incidencias/alcance.md
9f9d13f9b5b21eea4dd42da558d72de15afa34a5b217c54f0a641da728d82661 research/packets/arcos_incidencias/informe.md
d54cbd560f6cf041edd68bfa4aa7c2ec73024a0cc6815809f308dd664e768f22 research/reviews/lectura_arcos359/informe.md
533910a3a20dac2f15be1c577f38afd5025a629eb32008d99d65ebd6e0a876c3 research/packets/rango_sin_segmentos/informe.md
054fa4f83205e03abad8b33c840a9dd1244e34b433e8c77f9bb2ac4b238ed57d research/packets/rectas_digitos/alcance.md
57da175473a4836da81c2b8e852c6131c5188363a77c0abae393374008e4071c research/packets/anclas_rigidas/alcance.md
76a8c49d69912f32fd5ddc974f94a6840ded26e56294f9216cae4aa8c84d9c4f research/packets/rango_sin_segmentos/alcance.md
ad677b74ae3306937fc4194d35a747e6b92b08374664958d8d83d9fabc3d40d0 research/reviews/lectura_rango362/informe.md
08000ab5b47b083833d89cded556a793503269fbe7b3f4372b6cb237ea053bb4 research/packets/vecinos_fijos/informe.md
f8bdcf914cd10e5d1a5920fe86bc694f877cfd4ca13c4f1314c2e696f7c43067 research/packets/rectas_digitos/informe.md
f1e22704163c104fb77989736a01ec5529f59079a3a8e11e2fa09a8c28762349 research/packets/descuento_general/informe.md
811480831e07b2a49520298ee5fc415e6cf97eef7f8f3be3b31941e7b650f429 research/packets/anclas_rigidas/informe.md
5ae17858078f3b4e34ce5af89112b155f033f0ce19b9a87cc5d58068500477a7 research/packets/arcos_incidencias/verificar.py
8cb7580c0d49869e6f879335a0db9f62a1ee7790cdc1c0ca7b1763242e75af13 research/packets/rango_sin_segmentos/verificar.py
210d9a4587c57ae2e50565227659a5d959cd6ac4603208fb738e7c85fee2ec6f research/packets/rectas_digitos/verificar.py
08139c536fa6cb3610c954fff737bf29d40bd2b8b34aa610705f877e7ff9edf6 research/packets/anclas_rigidas/verificar.py
f548c62464585ba65931783cc1b353936ec95dfe8ce2933ec9b7936935c27213 research/packets/vecinos_fijos/verificar.py
2460373b67ab4644d525718fcd3d25a697095fec1731a4752b29951a432a4e56 research/reviews/lectura_arcos359/control.py
7bfd1660afddb8e703ce4508855d7a9a14d1d6ac1fa85deb230443e2462f0362 research/reviews/lectura_rango362/control.py
7c05b7d0efa76fd843c999c1d5c75694967c359b98a1bec2d77987c853ce7270 research/packets/segmentos_propios/verificar.py
~~~
