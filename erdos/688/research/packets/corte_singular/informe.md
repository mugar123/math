# B-290 · La señal de los cruces y la inestabilidad del corte singular

Codex, producción `corte_singular`, lote 161, 27 de diciembre de 2026 UTC. Base de reserva `33cfde895dbfaa6a4706c3cbbec43d145c7800f5`, copia `a4720f5d5a38638b6c25a0df90fcc58318cd8fca`, versiones 104/13/208. Prueba escrita de autor, pendiente de lectura independiente.

**Pregunta y regla de parada.** Ensayé el último párrafo de [B-286 §7](../traza_filas/informe.md) para el índice $\lfloor n^{0{,}003}\rfloor$. Primero comprimí el producto a sus ondas con pesos no negativos, usando la simultaneidad de (12) en esa fuente. Busco una pérdida de proporción fija por encima de $1/e$. En caso de fallo pido una construcción que distinga las hipótesis, conserve el núcleo de los enteros, discrimine valores acotados de divergentes y permita elegir después la pareja de masa fija, los sitios y los pesos.

**Resultados.**

1. Para las clases auténticas basta controlar una media absoluta en las columnas libres. Se usa solo la señal positiva $\sqrt{D_P D_Q/(s_Ps_Q)}$, determinada por las filas de $R$. Su cuadrado cuenta exactamente las parejas. Se permite incluso una **combinación convexa elegida al final**, antes de tomar el valor absoluto, de las salidas desmoduladas para distintas ondas y parejas. El umbral suficiente de (6) supera $1/250$. En el ejemplo de B-286 (17a) mejoro también la constante a $s_{A,0}/2$. Las implicaciones sobre el corte son condicionales.
2. En los enteros, **cambiar $o(n/p)$ sitios por fila** desde la clase de cero basta para hacer fracasar las tres cotas suficientes de B-286 (17a), (5) y (29). Se conservan el tamaño exacto de cada fila, el recuento individual de cada pareja, la unicidad de ternas y la cota de operador de una fila. La conclusión vale para toda elección admisible de las dos familias de masa fija, las retiradas y los pesos. El valor singular sin grados es al menos $1/4-o(1)$ y con grados tiende a infinito. La afirmación es de inestabilidad ante cambios de las filas. El ejemplo de partida tiene pérdida lineal.
3. En una segunda construcción sobre los enteros se conservan los mismos recuentos y controles y se tiene además $w\to0$, **incluida la simultaneidad de (12) de B-286** y su onda de grados recortados. Aquí se abandona la cercanía a una clase. Las tres cotas singulares siguen fallando, mientras la media absoluta de (6) tiende a cero. La construcción identifica un paso que la comparación de todos los segundos momentos deja sin justificar.
4. El §7 excluye las señales de esos ejemplos para las clases auténticas por un cálculo en los productos de dos caracteres. El §8 da otra condición necesaria. Una sola suma con $|k|<n^{0{,}1154}$ y fases determinadas por la pareja debe crecer al menos como $1/w$. Además (47) obliga a que una proporción fija del espectro de una matriz de orden $n^{0{,}2616+o(1)}$ crezca al mismo ritmo como mínimo. (48) permite retirar una unión de intervalos de longitud total proporcional a $n$. Ninguna construcción da clases arbitrarias auténticas con $w\to0$. **Queda abierta la mejora de $1/e$.**

## 1. Parámetros, operadores y cuentas básicas

Trabajo en $I=\{1,\ldots,n\}$, con $N=\lfloor n^\alpha\rfloor$, $J=[N,n+1-N]\cap\mathbb Z$ y $\alpha=0{,}998$. Escribo $\mathbb E_I$ para la suma dividida por $n$ y $\|f\|_{2,I}^2=\mathbb E_I |f|^2$. Los vectores y matrices sin este subíndice usan norma euclídea de conteo. Las funciones en un intervalo se extienden por cero salvo indicación contraria. La inclusión de conjuntos no se exige estricta.

Uso las franjas de B-286 §4.4, llamando aquí $A$ a su $A'$. Tomo los primos en
$$
 A:(n^a,n^{a'}],\quad R:(n^{r_0},n^{r_1}],\quad C:(n^c,n^d],
 \qquad
 (a,a',r_0,r_1,c,d)=(0{,}3682,0{,}3692,0{,}374,0{,}377,0{,}38,0{,}39).
$$
En las clases auténticas $X_p(x)=1_{x\equiv z_p\bmod p}$, un solo $z_p$ por primo. Más adelante se dirá expresamente cuándo la fila es solo un subconjunto de $I$. Defino
$$
 D_E=\sum_{p\in E}X_p,\quad s_E=\sum_{p\in E}1/p,\quad
 D=D_{A\cup C\cup R},\quad H=\{D\ge2\},\quad w=\mathbb E_I(D-1)_+,
 \qquad U=I\cap\{D_R=0\}.
$$
Los límites de $s_A,s_C,s_R$ se escriben $s_{A,0},s_{C,0},s_{R,0}$. Son los logaritmos de los cocientes de exponentes superior e inferior. En particular su suma es menor que $1/10$.

Recuerdo la cuenta elemental de B-286 §1. El producto de los primos en $(l,2l]$ divide a $\binom{2l}l\le4^l$. La suma diádica da $\sum_{p\le x}\log p=O(x)$ y separar en $\sqrt x$ da $\pi(x)\ll x/\log x$. Las potencias $p^j\le x$ con $j\ge2$ añaden $O(\sqrt x\log x)$ a la suma de logaritmos. Contar los factores de $\lfloor x\rfloor!$ y redondear muestra que $\sum_{p^j\le x}(\log p)/p^j=\log x+O(1)$. Aquí $\log(\lfloor x\rfloor!)=x\log x+O(x)$ por integración. Los términos $j\ge2$ dan una serie convergente. Por sumación parcial con $1/\log x$, la masa entre $n^i$ y $n^{i'}$ es $\log(i'/i)+O(1/\log n)$ para exponentes en cualquier compacto fijo de $(0,\infty)$. Se admiten los extremos móviles que uso abajo.

Escribo $e(t)=\exp(2\pi i t)$, $\widehat f(\xi)=\sum_x f(x)e(-x\xi)$. Tomo el perfil de [B-279 (33)](../operador_suave/informe.md) igual a uno en $[0,v]$, lineal entre $v$ y $b$ y cero desde $b$, con $v=0{,}370$, $b=0{,}372$. Defino $T$ por el multiplicador
$$
 m(\xi)=\sum_{q\le n^b} W(\log_n q)
   \sum_{\substack{0\le i<q\\(i,q)=1}} F_N(\xi-i/q),
 \qquad F_N(\xi)=N^{-2}\left|\sum_{j=0}^{N-1}e(j\xi)\right|^2 .
 \tag{1}
$$
Incluye $0/1$. Su núcleo real par $K$ tiene soporte en $|h|<N$ porque el de $F_N$ es $\kappa(h)=(N-|h|)_+/N^2$. Defino $\beta=\alpha-2b=0{,}254$ y $\theta=3v-1=0{,}110$. Por la serie geométrica $F_N(\xi)\le\min(1,(2N\|\xi\|_{\mathbb T})^{-2})$. La separación circular de los centros es al menos $n^{-2b}$, luego tras el centro más próximo la suma es $O(n^{-2\beta})$ ordenando las distancias. Por Plancherel,
$$
 \|T\|\le1+O(n^{-2\beta}),\qquad \sum_h K(h)^2\le\|m\|_\infty\int m
 \ll n^{-\beta}.
$$
En una fracción de denominador $d_*\le n^{0{,}46}$, más un desplazamiento $j/n$ con $0\le j\le n/(4N\log n)$, el valor de $m$ es $W(\log_n d_*)+o(1)$ uniformemente. Si el centro figura en la lista, $F_N(j/n)=1+o(1)$ por la fórmula de senos. Si falta, la separación respecto a la lista antes del desplazamiento es al menos $n^{-b-0{,}46}$ y $b+0{,}46<\alpha$. Para convertir errores en los centros en errores de norma, los caracteres de frecuencias distintas con separación $\Delta$ y en número polinómico tienen matriz de Gram en $I$ con suma de módulos fuera de diagonal por fila $O(\Delta^{-1}\log n)$, antes de dividir por $n$. Se usa de nuevo la serie geométrica por distancias ordenadas.

Fijo
$$
 \tau=0{,}0007,\quad \epsilon_n=(\log n)^{-1/2},\qquad
 \Lambda=\left\{\frac lt+\frac jn:
 \begin{array}{c}
 n^\tau<t\le n^{\tau+\epsilon_n},\quad t\ {\rm primo},\\
 1\le l<t,\quad 0\le j\le n/(4N\log n),\quad l,j\in\mathbb Z
 \end{array}\right\}.
 \tag{2}
$$
Las fracciones base distintas se separan por $n^{-2\tau-o(1)}$. La masa de primos en ese intervalo es $\gg_\tau \epsilon_n$. Por tanto $m_\Lambda=|\Lambda|=n^{1-\alpha+2\tau+o(1)}=n^{0{,}0034+o(1)}$. Es una subfamilia de las ondas de B-286 §4.4 para $n$ grande. En lo sucesivo $T_\lambda f=e(-\lambda\,\cdot)\,T(e(\lambda\,\cdot)f)$, autoadjunto en el espacio complejo.

## 2. Un ensayo solo en la señal de los dos grados

Fijo una masa mínima $h'>0$ inferior a $s_{R,0}/2$. Para cualesquiera $P,Q\subset R$ disjuntos con $s_P,s_Q\ge h'$ defino la función no negativa
$$
             g_{P,Q}=\sqrt{\frac{D_P D_Q}{s_Ps_Q}}\,1_I .
 \tag{3}
$$
En particular no se eligen fases por primo. Para las clases auténticas, si $w\to0$, el teorema chino de los restos da en todas las subfamilias $E,E'$ de las tres franjas
$$
 \mathbb E_I 1_H D_E D_{E'}=s_E s_{E'}+O(w+n^{-a}+n^{2d-1}).
 \tag{4}
$$
Cada pareja distinta se cuenta en $H$ con un redondeo, la diagonal en $H$ cuesta $\le2w$ y la de las masas $\le n^{-a}\sum 1/p$. En particular $\|g_{P,Q}\|_{2,I}=1+o(1)$ y $g_{P,Q}$ se aproxima en esa norma a $1_HD_E/s_E$ para toda subfamilia de masa separada de cero. Para esto último se desarrolla el cuadrado de la diferencia de dos grados normalizados en $H$ por (4) y se usa que la media geométrica queda entre los dos valores. Las estimaciones son uniformes, también si se elige la pareja tras conocer todas las clases. Fuera de $J$ se pierde $O(N/n+n^{2d-1})$ de la media del cuadrado de (3), por la cuenta de parejas en ambos bordes.

Sea $S_E$ el indicador de los sitios simples de $E$ en el total, o sea $D_E1_{I\setminus H}$. Escribo $g=g_{P,Q}$. Se tiene
$$
 S_E=D_E-s_Eg+o_{L^2(I)}(1),\qquad E=A,C,R .
$$
En $J$ cabe el núcleo entero. En los armónicos no constantes de $X_p$ la modulación $l/t$ produce denominador reducido $pt$. Por (1)–(2) se conserva el de $p\in A$ y se suprime el de $p\in C\cup R$ con errores $o(1)$. La constante se conserva. Los coeficientes no constantes de cada $X_p$ tienen módulo $1/p$, la suma de cuadrados sobre todos ellos es $O(1)$ y la separación antes de modular es al menos $n^{-2d}$. Por la cuenta de Gram, en la norma con divisor $n$ sobre $J$,
$$
 T_\lambda D_A=D_A+o_{L^2}(1),\qquad
 T_\lambda D_E=s_E+o_{L^2}(1)\quad(E=C,R),\qquad
 T_\lambda 1_I=1+o_{L^2}(1).
 \tag{5}
$$
Son fórmulas uniformes en $\lambda$. Las normas de los grados en $I$ son acotadas por simples y parejas. Al probar (5) contra $g$ se puede ignorar el borde por Cauchy y la norma de $T$.

**Criterio.** Para cada tabla auténtica de $R$ se permiten cualesquiera probabilidades $\nu$ sobre ternas $(\lambda,P,Q)$ como en (2)–(3). Si una sucesión de tablas en las tres franjas tiene $w\to0$, para toda elección de esas probabilidades
$$
 \boxed{\quad
 \mathbb E_I 1_U
 \left|\sum_{\lambda,P,Q}\nu(\lambda,P,Q)
          \Re T_\lambda g_{P,Q}\right|
 \ \ge\ \frac{s_{A,0}(2s_{C,0}+s_{R,0})}{s_{A,0}+s_{C,0}+s_{R,0}}-o(1)
 \ >\ \frac1{250}
 \quad}
 \tag{6}
$$
eventualmente. En particular basta hallar una sola elección con cota superior $1/250$ para cada tabla de $R$ y todo $n$ grande. El lado izquierdo se calcula con $R$ solo.

Para verlo pongo $s=s_A+s_C+s_R$, $c_*=(s_A-s_C)/s$ y tomo la función real
$$
 f=c_*1_I+(1-c_*)S_A-(1+c_*)S_C-c_* S_R .
$$
Se tiene $|f|\le1$. En los simples de $R$ vale cero y al multiplicarla por $1_U$ solo se altera además en $H$, con coste de norma a lo sumo $\sqrt w$. Como $(1-c_*)s_A-(1+c_*)s_C-c_*s_R=0$, por (4) se pueden reponer simultáneamente los tres grados en lugar de los indicadores simples con coste $o(1)$ en norma. Por (5), $\mathbb E_I g=o(1)$ y $\mathbb E_I g D_A=s_A+o(1)$, se obtiene
$$
  \mathbb E_I 1_U f\,\Re T_\lambda g
  =\Re\mathbb E_I g\, T_\lambda(1_U f)=(1-c_*)s_A+o(1).
$$
El mismo $1_U f$ sirve para **todas** las ternas. Esto permite promediar antes de tomar módulos y prueba (6). Para el umbral, usando $(y-x)/y<\log(y/x)<(y-x)/x$ en cada masa positiva y acotando el cociente por separado, la constante supera $2191259455/506020124142>1/250$.

El producto con pesos en columnas admite otra interpretación. Para una familia de vectores $z_\lambda$ en $U$ con probabilidades $\nu_\lambda$, escribo $b_y=(\sum_\lambda\nu_\lambda|z_\lambda(y)|^2)^{1/2}$ y $b_*=n^{-1}\sum_U b_y$. Entonces
$$
 \tfrac12 b_*^2
 \le \inf_{\omega_y\ge1,\;\sum_U\omega_y\le2n}
       \frac1n\sum_U \frac{b_y^2}{\omega_y}
 \le b_*^2 .
 \tag{7}
$$
Se aplica Cauchy y, si $b_*>0$, se usa $\omega_y=1+b_y/b_*$. Con $z_\lambda=T_\lambda g$ la media de (6) es a lo sumo $b_*$. La prueba también vale para un índice que incluya la pareja. El control de (6) solo pide cancelar una media real concreta.

**Sitios retirables.** Sean $S\subseteq R$, $P,Q\subseteq S$ como antes, $Z\subseteq J$ y
$$
 s_S\ge h>0,\quad M\sum_Z D_S\le C_0 n,\quad
 M=L^2 n^\theta/(\log n)^5,\quad 1\le L\le\log n,\quad
 Y=\{x\in J\setminus Z:D_P(x)>D_0,\ D_Q(x)>D_0\},
 \tag{8}
$$
con $C_0,D_0$ fijos no negativos. En (6) puede usarse $g_{P,Q}1_Y$ en cada sumando, incluso con elecciones distintas en (8). En efecto, en $\{D_P\le D_0\}\cap H$ se aproxima $g$ por $D_P/s_P$ y se usa $|H|\le nw$. Igual para $Q$. Para $Z$, pongo $\sigma=0{,}1085$, con $3a'-1<\sigma<\theta$. Cada terna de primos distintos de $A$ se encuentra en a lo sumo un sitio ya que $3a>1$. Las repeticiones se cuentan por simples y parejas, luego $\mathbb E_I D_A^3=O(1+n^{3a'-1})$. Así $u=1_H\min(D_A/s_A,n^\sigma)$ difiere de $g$ en $o(1)$ de norma por (4) y el coste cuadrático $O(n^{3a'-1-\sigma})$ del recorte. De (4) otra vez,
$$
 \mathbb E_I 1_Z g^2
 \le\mathbb E_I 1_Z uD_S/s_S+o(1)
 \le C_0 n^\sigma/(h M)+o(1)=o(1).
$$
La norma de $T$ permite los cambios. También se puede restringir la media exterior a $J$ por Cauchy.

**Efecto sobre el corte.** Si se prueba la cota superior propuesta en (6), no existe sucesión con $w\to0$. Tomo $\delta_*>0$ estrictamente menor que el límite inferior del mínimo de $w$. En el corte $\exp(-1-\delta_*)$ todas las franjas están disponibles eventualmente y la masa de recíprocos de los primos disponibles es $1+\delta_*+o(1)$. Con un redondeo por primo se tienen a lo sumo $(1+\delta_*+o(1))n$ incidencias. El exceso no disminuye al añadir clases, de modo que restarlo deja menos de $n$ sitios cubiertos. Subir el corte solo quita opciones y resulta $\limsup\varepsilon_n\le \exp(-1-\delta_*)<1/e$. No se ha establecido la cota superior de (6).


## 3. Del producto probado a los valores singulares

Recuerdo las matrices que se ponen a prueba. Para (8), $\omega_y\ge1$ con $\sum_U\omega_y\le C_0 n$, y $V\subseteq J\setminus Z$,
$$
 F_V=\left(\frac{K(x-y)}{\sqrt{\omega_y}}\right)_{x\in V,y\in U},
 \qquad B_V=F_V F_V^*,\qquad F=F_{J\setminus Z}.
$$
Se admite también $U=I$. Una partición previa está dada por signos $\varepsilon$, con partes $I^+,I^-$. Escribo $V^\pm=V\cap I^\pm$ y $C_V=(B_V)_{V^+,V^-}$. El bloque de B-286 (5) es
$$
 \mathcal B=\operatorname{diag}_{Y^+}\sqrt{D_P}\ C_Y\
              \operatorname{diag}_{Y^-}\sqrt{D_Q}.
 \tag{9}
$$
Para la variante de B-286 (17a) uso $U=I,\omega=1$ y llamo $C_Y^0$ a $C_Y$ sustituyendo su entrada por
$$
 B_0(x-x')=(\kappa*\kappa)(x-x')
  \sum_{q\le n^b}W(\log_n q)^2
    \sum_{0\le i<q,\;(i,q)=1}e(i(x-x')/q).
 \tag{10}
$$
En $J$ cabe cada fila completa del núcleo. La sustitución cuesta $O(n^{-2\beta})$ en norma, pues al cuadrar $m$ se quitan los productos entre centros distintos y en (1) todos salvo el centro más próximo suman $O(n^{-2\beta})$. Se aplica Plancherel y se restringen filas y columnas.

**Extracción.** Sea $v_\lambda=n^{-1/2}g e(\lambda\,\cdot)$, con $g$ real en $I$, $\|g\|_{2,I}^2=1+o(1)$ y matriz de columnas de norma $O(1)$. Al restringir a $V$ o $V^\pm$ usaré los superíndices $V$ o $\pm$. Se tiene
$$
 4\Re\langle v_\lambda^+,C_V v_\lambda^-\rangle
  =\|F_V^* v_\lambda^V\|^2-
    \|F_V^*(\varepsilon v_\lambda^V)\|^2.
 \tag{11}
$$
Sea $b_n$ la media de los lados derechos. Si $i_n=\lfloor n^{0{,}003}\rfloor$, entonces
$$
 \sigma_{i_n}(C_V)\ \ge\
   \frac{b_n-O(i_n/m_\Lambda)}{2\|g\|_{2,I}^2}.
 \tag{12}
$$
En efecto sumo (11). Los primeros $i_n-1$ sumandos en una descomposición singular de $C_V$ contribuyen $O(i_n)$ en módulo a la suma, pues cada vector singular unitario se prueba contra las dos matrices de columnas de normas acotadas y $\|C_V\|\le\|T\|^2$. En el resto, uso $\|v_\lambda^+\|\|v_\lambda^-\|\le\|g\|_{2,I}^2/2$. Si $V\subseteq Y$ y $D_P,D_Q\ge l_0>0$ en $V$, se deduce $\sigma_{i_n}(\mathcal B)\ge l_0\sigma_{i_n}(C_V)$ restringiendo el bloque y multiplicando por las diagonales inversas. Estas operaciones se justifican aplicándolas a una aproximación por una matriz de rango $<i_n$ y tomando la mejor aproximación en norma de operador.

**Para las clases auténticas.** Bajo $w\to0$, uso primero la onda de B-286
$$
 g_A=1_{D_A\ge2}\min(D_A/s_A,n^\sigma)
$$
y cualquier partición del §3 de esa fuente que satisfaga su (10). Esto último exige, en particular, $\|T(\varepsilon v_\lambda)\|_{\ell^2(\mathbb Z)}^2\le n^{-0{,}005}$ para todas las tablas auténticas de $A$ y todas las frecuencias (2), con $g=g_A$. Es una condición sobre signos previos. Recuerdo más abajo una justificación de existencia. La cuenta de §2 da $\|g_A-g_{P,Q}\|_{2,I}=o(1)$ pues quitar el grado uno dentro de $H$ cuesta $O(w)$ en el cuadrado.

La norma de la matriz de columnas con $g_A$ se acota usando la mayoración $g_A\le D_A/s_A$. En la matriz de Gram con este último peso cada entrada usa progresiones de paso $d_*=p$ o $pq$ de $A$. Con bases distintas en (2), la diferencia de fracciones tiene denominador $\le n^{2\tau+o(1)}$ coprimo con el paso y la perturbación por $d_*(j-j')/n$ es $O(n^{2a'-\alpha})$. La suma geométrica sobre cada progresión cuesta $O(n^{2\tau+o(1)})$ sin dividir. Con la misma base y $j\ne j'$ se compara con $1/d_*$ veces la suma completa, nula. Por sumación parcial y discrepancia de cada prefijo a lo sumo uno, cuesta $O(1+|j-j'|)$. La suma de módulos fuera de diagonal por fila es
$$
 \ll m_\Lambda n^{2a'-1}(n^{2\tau+o(1)}+n^{1-\alpha})=o(1).
$$
La diagonal se acota contando simples y parejas. Esto controla la norma, también tras restringir filas.

Tomo $U=I,\omega=1$, $V=Y$ y pruebo $F_Y^*v_\lambda^Y$ contra la columna $n^{-1/2}e(\lambda\,\cdot)(D_A-s_A)1_I$. La norma al cuadrado de esta columna es $s_A+o(1)$ por recuento en $I$. Por (4)–(5) y el recorte de (8), el producto vale $s_A+o(1)$. La columna no está obligada a anularse en $R$. El segundo término de (11) es $o(1)$ por la condición sobre los signos y el mismo recorte. De (10)–(12) resulta
$$
                 \liminf \sigma_{i_n}(C_Y^0)\ge s_{A,0}/2 .
 \tag{13}
$$
Si se quiere ensayar solamente el producto medio (11), se puede sustituir $g_A$ por (3) por la proximidad en norma y $\|F\|\le\|T\|$. La prueba de (13) no requiere una cota sobre todos los vectores para obtener su minoración.

**Particiones.** Para la construcción de §§4–6 bastará la condición más débil
$$
 \max_{\lambda\in\Lambda}
 n^{-1/2}\|T(\varepsilon e(\lambda\,\cdot)1_I)\|_{\ell^2(\mathbb Z)}
        \longrightarrow0 .
 \tag{14}
$$
Es consecuencia de la anterior por Jensen al promediar en clases independientes uniformes de $A$. La esperanza de $g_A(x)$ es constante y está separada de cero, pues la probabilidad de exactamente dos aciertos es
$\prod_{p\in A}(1-1/p)\sum_{p<q\in A}1/((p-1)(q-1))$ y tiene límite positivo.

Para recordar la existencia de las particiones más fuertes, en un bloque $B$ de hasta $\sqrt n$ enteros se tiene $\|T1_B\|_{2\to2}^2\ll n^{-\beta}\log n$, donde $1_B$ multiplica. Se usa $|m|^2\ll m$, se integra contra $F_N$ trasladado y en cada traslación se aplica la cota dual de Gram del §1 en el bloque con separación $n^{-2b}$ y $\int F_N=1/N$. En una clase de un primo $q>n^b$ se tiene
$$
          \|T1_{x\equiv z\bmod q}\|_{2\to2}^2\ll 1/q+n^{-\beta}.
 \tag{15}
$$
Por adjunción, desarrollo del indicador y $2|uv|\le |u|^2+|v|^2$ en las dos frecuencias de la entrada, basta acotar $\sup_\xi |m(\xi)|q^{-1}\sum_{l\bmod q}|m(\xi+l/q)|$. Multiplicar los centros por $q$ permuta los numeradores de cada denominador. Sus $q$ réplicas a paso uno en el círculo de longitud $q$ conservan la separación $n^{-2b}$. Por la cota de $F_N$, desde la segunda réplica se suma $O(\min(1,(q n^{2b}/(Nj))^2))$ para el índice $j$ en orden de distancia, dando $O(1+q n^{2b}/N)$ en total. Esto prueba (15) y la cota de la media del símbolo para cualquier sublista de denominadores coprimos con $q$, incluso si $q$ es menor.

En bloques consecutivos de $\lfloor\sqrt n\rfloor$ salvo el último o en clases de un primo $n^{0{,}49}<q\le\sqrt n$, se ponen signos justos independientes por pieza $B$. Para las columnas $z_B=T(1_B v_\lambda)$ con $g_A$ se tiene $\sum_B\|z_B\|^2\ll n^{-\beta}\log n$. La matriz de columnas tiene norma al cuadrado $\le R_*=O(n^{\sigma-0{,}49})$, por disjunción de las entradas y $g_A^2\le n^\sigma D_A/s_A$. En cada pieza la suma de $D_A$ es $O(n^{1-0{,}49})$ por la cuenta de una clase o el teorema chino. Para $t_*=1/(4R_*)$, el logaritmo de $\mathbb E\exp(t_*\|\sum_B\varepsilon_B z_B\|^2)$ es a lo sumo $2t_*\sum_B\|z_B\|^2$. En efecto, viendo el espacio como real, se introduce una normal estándar $G$ en la identidad $\exp(t_*\|z\|^2)=\mathbb E\exp(\sqrt{2t_*}\langle G,z\rangle)$. Se promedia en los signos por $\cosh x\le\exp(x^2/2)$ y se integra en una base propia, obteniendo como mayorante el producto de $(1-2t_*\lambda_i)^{-1/2}$ para los valores propios de la Gram real. Cada $2t_*\lambda_i\le1/2$. Markov da probabilidad de fallo $\le\exp(-c_1 n^{0{,}49-\sigma-0{,}005})$ por tabla y onda. Cabe la unión en $\exp(O(n^{a'}\log n))$ tablas y en las frecuencias polinómicas de B-286, pues $0{,}49-\sigma-0{,}005>a'$. Esto reproduce el paso uniforme de la partición previa.


## 4. Una señal en los enteros que distingue los dos ensayos

Ahora preparo las dos falsaciones. Se usa el operador (1) **sin cambiar sus frecuencias, su perfil ni su intervalo**. Para cada sucesión de particiones fijadas antes de las filas que cumpla (14), construiré ejemplos para tamaños arbitrariamente grandes. Tomo un entero par $k$ que tiende a infinito. Para cada $k$ fijo hago crecer $n$ tanto como sea preciso y al final tomo una diagonal creciente. Escribo $o_n(1)$ para un error con $k$ fijo. En particular se le puede exigir que sea menor que cualquier cantidad positiva fijada en función de $k$. Las potencias con exponente $o_n(1)$ se usan con esa misma convención.

### 4.1. Palabras binarias con un promedio no nulo

Pongo
$$
      h_k=\lfloor k/200\rfloor,\quad \gamma=2(v-\tau)=0{,}7386,\quad
      \zeta=0{,}010,\quad \delta=2^{-h_k-1}.
$$
Sea $M_0$ una matriz binaria de $h_k$ filas y $k$ columnas, y sea $r$ otra fila binaria. Para $c_1\in\mathbb F_2^{h_k}$ y $j_0\in\mathbb F_2$ pongo
$$
 d(c_1,j_0)=|c_1 M_0+j_0 r|,\quad
 w(c_1,j_0)=W\!\left(\tau+\gamma d(c_1,j_0)/k+\zeta j_0\right),
 \tag{16}
$$
donde $|\cdot|$ cuenta las coordenadas uno. Se pueden elegir las filas linealmente independientes con las siguientes cuatro propiedades para todo $k$ par suficientemente grande.
* Para toda palabra no nula $2k/5\le d(c_1,j_0)\le3k/5$.
* El núcleo de $M_0M_0^t$ sobre $\mathbb F_2$ tiene a lo sumo cuatro elementos.
* Para una constante $c_2>0$ independiente de $k$, con $\mathrm i^2=-1$,
$$
 2^{-h_k}\sum_{c_1}
     \Re\!\left(\mathrm i^{d(c_1,0)-k/2}\right) w(c_1,0)
         \ \ge\ c_2 k^{-3/2}.
 \tag{17}
$$
* La media de $|w(c_1,j_0)-1_{j_0=0}|^2$ en las $2^{h_k+1}$ palabras tiende a cero.

**El salto de pendiente en (17).** Sea $k=2m_0$, $J_*$ binomial de parámetros $k,1/2$, $B_l=2^{-k}\binom{k}{m_0+l}$. En función de $l=J_*-m_0$ el perfil $W(\tau+\gamma J_*/k)$ vale
$$
      1-\frac{\gamma}{k(b-v)}l_+
        +\frac{\gamma}{k(b-v)}(l-k(b-v)/\gamma)_+ .
$$
En la media contra $\mathrm i^l$ el primer término aporta en módulo $2^{-k/2}$ y el último $O(\exp(-c_3 k))$ por la cola binomial. El término central tiene parte real positiva de orden al menos $k^{-3/2}$. La identidad útil es
$$
 -2\Re\sum_{l=1}^{m_0} l\, \mathrm i^l B_l
  =2^{-m_0}\sum_{u=1}^{\lfloor m_0/2\rfloor}
     \binom{m_0}{2u}\frac{\binom{2u-2}{u-1}}{4^{u-1}}
  \ \gg\ m_0^{-1/2}.
 \tag{18}
$$
En efecto $|l|=\pi^{-1}\int_0^\pi(1-\cos(lt))/(1-\cos t)\,dt$ por el cuadrado de la serie geométrica. La función característica de $J_*-m_0$ es $\cos^{2m_0}(t/2)$. En la semisuma de sus valores en $\pi/2\pm t$ queda $2^{-m_0}((1+\sin t)^{m_0}+(1-\sin t)^{m_0})/2$. Se resta $2^{-m_0}$ y se divide por $1-\cos t$. Integrar $\sin^{2u}t/(1-\cos t)=(1+\cos t)\sin^{2u-2}t$ da el factor central de (18), por desarrollo de la potencia par en exponenciales. Para la cota inferior basta que $\binom{2j}{j}/4^j\gg1/\sqrt{j+1}$, que se obtiene por inducción desde $j=1$ con $1/(2\sqrt j)$, y sumar los binomiales pares salvo el primero.

**Elección simultánea.** Tomo todas las entradas binarias justas independientes. Cada vector de coeficientes distinto de cero da una fila uniforme de $k$ bits. Dos palabras distintas no nulas dan filas independientes porque son linealmente independientes sobre $\mathbb F_2$. La primera condición falla con probabilidad $\le 2^{h_k+2}\exp(-k/50)=o(1)$ por la cota de Hoeffding, obtenida de $\cosh x\le\exp(x^2/2)$ para signos justos. Esta condición asegura la independencia lineal de las filas. La media aleatoria en (17) tiene la esperanza calculada con $J_*$ salvo $O(2^{-h_k})$ y varianza $\le2^{-h_k}$ por la independencia de dos en dos. Se aplica Chebyshev. La esperanza en la cuarta condición es $O(1/k+2^{-h_k})$, pues $W$ es Lipschitz, $W(v)=1$, $W(v+\zeta)=0$ y la varianza de $J_*/k$ es $1/(4k)$. Por Markov se puede pedir que la media sea $\le k^{-1/2}$.

Para la segunda condición, para cada $c_1\ne0$ se hace un cambio invertible de base de las filas de $M_0$ con primera fila $c_1 M_0$. Se conservan filas independientes uniformes. Para pertenecer al núcleo esta primera fila ha de ser ortogonal a todas las filas incluida ella misma. Si es cero, el coste en probabilidad es $2^{-k}$. Si es no nula y de peso par, se paga como máximo $(1/2)2^{-(h_k-1)}$. La esperanza del número de elementos no nulos del núcleo es $\le 1+o(1)$. Un núcleo de más de cuatro elementos contiene al menos siete no nulos. Markov deja probabilidad suficiente para imponer las cuatro condiciones.

### 4.2. Realización por períodos y cálculo del operador

Elijo $k$ primos distintos $d_1,\ldots,d_k$ de exponentes entre $\gamma/k$ y $\gamma/k+\epsilon_n$, y otro $d_0$ entre $\zeta$ y $\zeta+\epsilon_n$ en exponentes. Existen por §1. Tomo $k$ suficientemente grande para que los $d_i$ sean ajenos a los $t$ de (2), a $A,C,R$ y distintos entre sí. Pongo $Q_*=\prod_{i=0}^k d_i=n^{\gamma+\zeta+o_n(1)}$. Para cada $i$ elijo una función de signos $a_i$ sobre los residuos de $d_i$. Más adelante se fijarán con media $o_n(1)$ en cada coordenada. Defino las funciones reales
$$
 \chi_{c_1,j_0}(x)=a_0(x)^{j_0}
           \prod_{i:(c_1M_0+j_0r)_i=1}a_i(x),\qquad
 g_* = 2^{-(h_k+1)/2}\sum_{c_1,j_0}\chi_{c_1,j_0},\quad
 G_* = 2^{-(h_k+1)/2}\sum_{c_1,j_0} w(c_1,j_0)\chi_{c_1,j_0}.
 \tag{19}
$$
Los signos se evalúan en sus respectivos residuos. Como el producto de dos $\chi$ es el de la suma binaria de sus índices, $g_*=\delta^{-1/2}1_{\mathcal Y}$ con $\mathcal Y\subset I$ donde todos esos caracteres valen uno, restringiendo las funciones a $I$. En un período completo las medias de caracteres no triviales son $o_n(1)$ por el teorema chino y el centrado asintótico. Se mantiene la misma conclusión en $I$ pues $Q_*=o_n(n)$, con $k$ fijo. Así los caracteres son asintóticamente ortonormales, $|\mathcal Y|/n=\delta+o_n(1)$ y $\|g_*\|_{2,I}^2=1+o_n(1)$.

El período que aparece en cada carácter no trivial es un producto de $d_i$ de exponente entre $2\gamma/5+o_n(1)$ y $3\gamma/5+\zeta+o_n(1)$, es decir, entre $0{,}29544+o_n(1)$ y $0{,}45316+o_n(1)$. Al centrar exactamente cada signo, el coste para la función en norma uniforme es $o_n(1)$ por $k$ fijo, y en el producto centrado todas las frecuencias tienen denominador reducido **exactamente** ese producto. Cada factor usa solo armónicos no nulos y los primos son distintos. Al añadir $l/t$ se multiplica ese denominador por $t$. El exponente superior, incluso tras añadir $\tau$, es menor que $0{,}46$. Por (1) y continuidad de $W$ obtenemos
$$
 \max_{\lambda\in\Lambda}\|T_\lambda g_*-G_*\|_{2,I}=o_n(1).
 \tag{20}
$$
En detalle, en $J$ aplico el símbolo a las funciones periódicas completas. En cada sumando las frecuencias antes de modular tienen separación al menos $1/Q_*$ y energía de coeficientes acotada por Parseval en el período. La cota de Gram del §1 permite sumar los errores de símbolo, y el número de sumandos es fijo para $k$ fijo. En los dos bordes se usa que $g_*,G_*$ son acotadas en función de $k$ y que $T$ solo lee sitios a distancia $<N$. Por su norma, la contribución al cuadrado con divisor $n$ es $O_k(N/n)$.

Sea $g_0=2^{-h_k/2}\sum_{c_1}\chi_{c_1,0}$. Es también no negativa, de media $2^{-h_k/2}+o_n(1)$ y norma cuadrática $1+o_n(1)$. Por la cuarta propiedad de §4.1,
$$
 \|G_*-g_0/\sqrt2\|_{2,I}^2\le k^{-1/2}+o_n(1),\qquad
 \|G_*\|_{2,I}^2\longrightarrow1/2,\qquad
 \mathbb E_I |G_*|\longrightarrow0 .
 \tag{21}
$$
Las dos flechas corresponden al paso diagonal.

Para el cálculo ponderado necesito que la última media no baje demasiado deprisa. Uso el testigo
$$
 f_*(x)=\tfrac12\, 2^{-h_k/2}
 \Re\!\left(\sum_{c_1}\mathrm i^{d(c_1,0)-k/2}\chi_{c_1,0}(x)\right).
 \tag{22}
$$
Se tiene $|f_*|\le1$ en todo punto. En efecto, en el módulo al cuadrado de la suma compleja antes del factor $\tfrac12\,2^{-h_k/2}$ agrupo los dos índices con diferencia $u$. La identidad
$$
 \mathrm i^{|z+y|-|z|}=\mathrm i^{|y|}(-1)^{z\cdot y}
 \qquad(z,y\ \text{binarios, suma en }\mathbb F_2)
$$
hace que la suma interior en $c_1$ se anule salvo que $uM_0 M_0^t=0$. En cada caso cuesta a lo sumo $2^{h_k}$. La segunda propiedad de §4.1 da la cota. Por ortogonalidad y (17),
$$
       \mathbb E_I f_*G_*
       \ \ge\ (c_2/(2\sqrt2)) k^{-3/2}+o_n(1).
 \tag{23}
$$
Esto separa una media que tiende a cero de una media menor que toda potencia de $1/k$.

### 4.3. Signos previos, columnas libres y muchas ondas

Para la primera construcción sean $X_p^0=1_{p\mid x}$ en $R$ y $U^0=I\cap\{\sum_{p\in R}X_p^0=0\}$. Se pueden fijar los signos $a_i$ de modo que, además de (19)–(23),
$$
 \begin{split}
 \mathbb E_I1_{U^0} f_* G_*&\ge c_4 k^{-3/2},\\
 \frac1{m_\Lambda}\sum_{\lambda\in\Lambda}
     \|T(\varepsilon v_\lambda)\|_{\ell^2(\mathbb Z)}^2&\le k^{-10},
          \qquad v_\lambda=n^{-1/2}g_*e(\lambda\,\cdot),\\
 |\mathcal Y\cap\{x:m'\mid x\}|&=(\delta+o_n(1))\,\lfloor n/m'\rfloor
                \quad (m'=1,\ p,\ pq,\ p\ne q\in R).
 \end{split}
 \tag{24}
$$
La última línea es uniforme en los productos indicados. Tomo cada valor de cada $a_i$ en cada residuo como signo justo independiente. Las medias de las funciones de signos son $o_n(1)$ con probabilidad tendente a uno. Para cada $x$, los $k+1$ signos son independientes uniformes, por lo que la esperanza de $f_*(x)G_*(x)$ es el término de (23) calculado por ortogonalidad exacta. La probabilidad de $x\in\mathcal Y$ es $\delta$ por independencia lineal.

Estas medias se concentran para $k$ fijo. En una progresión de $L'$ sitios de paso coprimo con $Q_*$, cambiar un signo en un residuo de $d_i$ altera una media de funciones puntuales acotadas en función de $k$ en $O_k(1/d_i+1/L')$. Esto sigue contando los sitios afectados. Sirve también con un factor fijo $1_{U^0}$ en $I$. La suma de los cuadrados de esas cotas sobre todas las variables es $O_k(\sum_i 1/d_i)$ si $L'\ge\max d_i$, como ocurre para los pasos de (24). Al revelar los signos sucesivamente, cada incremento centrado de la esperanza condicionada está acotado por la cota de cambio, por acoplamiento. La convexidad de la exponencial y $\cosh x\le\exp(x^2/2)$ dan cola $\le2\exp(-z^2/(2\sum c_i^2))$ para una desviación $z$, usando las cotas $c_i$ de cada variable. Así cabe la unión en todas las progresiones con desviación $o_n(1)$, por ejemplo $(\min d_i)^{-1/4}$. Como $|U^0|/n\ge1-s_R$, resulta la primera línea de (24) con constante absoluta positiva para los parámetros fijos.

Para la segunda línea uso (14) y la monotonía de $W$. Dado un carácter $\chi$ de (19), se promedia primero el cuadrado de la norma de $T(\varepsilon e(\lambda\,\cdot)\chi 1_I)$ sobre los signos. Es la media al trasladar el símbolo por $\sum_i l_i/d_i$, con $l_i$ uniformes en todos los residuos de los factores activos. En efecto, la esperanza de $\chi(x)\chi(y)$ es el indicador de congruencia en todos esos factores, cuya expansión da exactamente esas traslaciones. Para $\chi=1$ ya vale (14).

Sea $d_\chi$ el producto de los factores activos. En $m(\xi+\sum_i l_i/d_i)$ los centros de denominador múltiplo de $d_\chi$ se convierten al restar la traslación en centros distintos de denominador divisor del inicial. Su peso en $m(\xi)$ es mayor o igual por monotonía. Esa parte está dominada por $m(\xi)$ punto a punto. Para cada uno de los demás denominadores falta algún $d_i$. Agrupo por el primer factor ausente. Al promediar en su $l_i$, con los demás fijos, la media de ese subsímbolo es $O(1/d_i+n^{-\beta})$ por la última parte de (15). Lo mismo vale para la media de su cuadrado por la cota uniforme. Al integrar contra $|\widehat{\varepsilon e(\lambda\,\cdot)1_I}|^2/n$, la primera parte cuesta $o_n(1)$ por (14) y cada otra parte cuesta $o_n(1)$. Por Cauchy con $k$ fijo y (19), la esperanza del lado izquierdo de la segunda línea de (24) es $o_n(1)$. Markov permite imponer las tres líneas simultáneamente.

Por último la matriz de columnas $v_\lambda$ de (24) tiene norma a lo sumo $1+o_n(1)$ para $k$ fijo. En la Gram uso la periodicidad de $g_*^2$ módulo $Q_*$. Con bases distintas en (2) se suma por residuos de $Q_*$, coprimo con ambos $t$, y $Q_*|j-j'|/n\ll n^{\gamma+\zeta-\alpha+o_n(1)}=o_n(n^{-2\tau-o_n(1)})$. El coste antes de dividir por $n$ es $O_k(Q_* n^{2\tau+o_n(1)})$ por la serie geométrica. Con la misma base y $j\ne j'$ la suma completa de la onda es cero y la discrepancia de los prefijos de la función periódica respecto de su media es $O_k(Q_*)$, así que el coste es $O_k(Q_*(1+|j-j'|))$. Al multiplicar por $m_\Lambda/n$ ambas cotas tienden a cero, pues $\gamma+\zeta+0{,}0034+\max(2\tau,1-\alpha)<1$. La diagonal vale $1+o_n(1)$.


## 5. Realizar la concentración con los recuentos exactos

En este apartado $X_p$ indica un subconjunto de $I$ indexado por el primo $p$. **Se deja de exigir que sea una clase.** Para evitar confundir los dos ejemplos, la lista $\mathcal L$ de etiquetas es $R$ en el primero y $A\cup C\cup R$ en el segundo. En ambos se tendrá
$$
 \sum_I X_p=\lfloor n/p\rfloor,\qquad
 \sum_I X_pX_q=\lfloor n/(pq)\rfloor\quad(p\ne q),\qquad
 \sum_I X_pX_qX_r\le1\quad(p,q,r\ \text{distintos}).
 \tag{25}
$$
También se tendrá $\|T1_{X_p=1}\|_{2\to2}^2\ll n^{-\beta}$ en cada fila. La constante es independiente de $k$. Se imponen todas las condiciones a la vez. Escribo $B$ para la escala de grado, diferente en cada ejemplo.

### 5.1. Dos estimaciones comunes

En cada sitio de $\mathcal Y$ y para cada etiqueta añado una marca $L_p(x)$ con probabilidad $B/p$, de forma independiente para todas las incidencias. Para $k$ fijo se tiene $B/p<1$ eventualmente. Fuera de $\mathcal Y$ pongo $L_p=0$. Con probabilidad tendente a uno,
$$
 \begin{split}
 \sum_{\mathcal Y}L_p&=(1+o_n(1))\delta B n/p,\\
 \sum_{\mathcal Y}L_pL_q&=(1+o_n(1))\delta B^2 n/(pq)
                 \qquad(p\ne q).
 \end{split}
 \tag{26}
$$
Los errores relativos son uniformes pues la menor esperanza es $\gg_k n^{1-2d}$. Para una suma de Bernoulli independientes de esperanza $\mu$ se tiene $\mathbb E e^{t(X-\mu)}\le\exp(\mu(e^t-1-t))$. Con $t=\pm z/2$ esto da cola $\le2\exp(-z^2\mu/4)$ a error relativo $0<z\le1$. Se puede tomar $z=n^{-0{,}02}$ para los recuentos respecto de sus esperanzas y sumar sobre las parejas. Para $\mathcal L=R$ impongo además $\sum_{\mathcal Y} X_p^0 L_q=(1+o_n(1))\delta B n/(pq)$ por (24) y la misma cuenta. Para $k$ fijo el grado de las marcas en cada sitio tiene media acotada en función de $k$. La misma estimación exponencial con $t=3$ y unión en los sitios permite imponer grado máximo $\le\log n$ eventualmente.

Escribiendo $L_E=\sum_{p\in E}L_p$, con media sobre $\mathcal Y$ dividida por $|\mathcal Y|$,
$$
       \mathbb E_{\mathcal Y}|L_E/B-s_E|^2
                 \le s_E/B+o_n(1)\qquad(E\subseteq\mathcal L).
 \tag{27}
$$
Se expande el cuadrado en (26) y se desecha el término no positivo de la diagonal de las masas. La uniformidad se obtiene sumando los errores relativos contra masas acotadas. No se hace una unión de excepciones sobre las $2^{|\mathcal L|}$ familias.

Inicialmente tomo $X_p^0\vee L_p$ en el primer ejemplo y $L_p$ en el segundo. Si $p,q,r$ son distintos, el número $m_{pqr}$ de sitios de la terna tiene esperanza $\ll_k n/(pqr)$. En el primer ejemplo ninguna terna concurre en las clases de cero por $3a>1$ y $x\ge1$. Se cuenta el aporte de cada subconjunto de hasta dos etiquetas auténticas por el múltiplo de su producto, a lo sumo $n$ entre ese producto, y se cobra $B/p$ por cada marca adicional requerida. En el segundo ejemplo basta la cuenta con tres marcas. Hay independencia entre sitios. Por tanto
$$
 \mathbb E\sum_{p<q<r}m_{pqr}(m_{pqr}-1)
 \ll_k n^2\left(\sum_{p\in\mathcal L}p^{-2}\right)^3
 \ll_k n^{2-3a}.
$$
Fijo $0<\xi<(3a-1)/2$. Por Markov se puede pedir que la suma sea $\le n^{1-\xi}$ con probabilidad tendente a uno. Retiro **todas las marcas** de todo sitio involucrado en una terna repetida, sin borrar las clases de cero que hubiese. Hay a lo sumo $n^{1-\xi}$ de esos sitios. Se pierden $o_n(n)$ incidencias y parejas en total por el grado máximo, y queda la unicidad de ternas. Al usar (27) se pueden excluir esos sitios con coste $o_n(1)$ en proporción de $\mathcal Y$ para $k$ fijo.

**Control de operador de las adiciones.** Justifico por separado por qué se puede garantizar la cota de una fila incluso en el recuento matricial de B-286 §7. Para $x\in I$ sea $a_x$ el vector $K(x-y)$ con todas las columnas relevantes, por ejemplo $1-N\le y\le n+N$. Tenemos $\|a_x\|^2\le L_*=C_1 n^{-\beta}$ y $\|\sum_{x\in I}a_xa_x^*\|\le2$ por §1, para una constante absoluta $C_1$ suficientemente grande. Una muestra uniforme sin reemplazo de $l\le C_k n^{1-r_*}$ sitios de un conjunto fijo de al menos $c_k n$ sitios, con $r_*\ge a$, cumple
$$
  \left\|\sum_{\rm muestra}a_xa_x^*\right\|\le C_2 n^{-\beta}
 \tag{28}
$$
salvo probabilidad $O(n^{-3})$ para $n$ grande en función de $k$. La constante $C_2$ es absoluta.

En efecto, para una matriz autoadjunta $A_0$, $t\ge0$ y un vector $u$ con $\|u\|^2\le L_*$,
$$
 \operatorname{tr}\exp(A_0+t uu^*)\le
 \operatorname{tr}e^{A_0}+
 \frac{e^{tL_*}-1}{L_*}\,u^*e^{A_0}u .
$$
Para probarlo pongo $V=A_0+t uu^*$. Por la serie de la exponencial la derivada de la traza es $u^*e^Vu$. La derivada de esta última función es $\int_0^1(u^*e^{sV}u)(u^*e^{(1-s)V}u)\,ds$ por derivación término a término e integración de $s^j(1-s)^l$. Por Hölder en una base propia, el integrando es $\le\|u\|^2 u^*e^V u$. Integrando dos veces se obtiene la desigualdad. Condicionada la muestra anterior, la esperanza del siguiente $uu^*$ está dominada por $4/(c_k n)$ veces la identidad. Se itera con $A_0$ igual a $t$ por la suma anterior y $t L_*=0{,}04\log n$. La esperanza de la traza final no supera
$$
    3n\exp\!\left(\frac{4l(n^{0{,}04}-1)}{c_k nL_*}\right)
    \le 4n
$$
eventualmente, porque $\beta+0{,}04<a$. Si la norma supera $150L_*$ la traza supera $n^6$. Markov prueba (28).

Condicionado solo el número de marcas de una fila, estas se distribuyen uniformemente en $\mathcal Y$. En los tamaños permitidos por (26), (28) y unión sobre las etiquetas dan la cota simultánea para las marcas. Eliminar sitios solo disminuye la forma. En el primer ejemplo se sumará además el coste de (15) para la clase inicial. Las reparaciones fuera de $\mathcal Y$ se harán con el mismo control (28). Así, (28) se puede imponer junto con (26) y con las retiradas de ternas, sin condicionar el sorteo de marcas en los demás sucesos al probar la estimación de norma.

### 5.2. Primer ejemplo, cambiar pocas posiciones de cada clase

En $\mathcal L=R$ parto de $X_p^0$ como en (24), tomo $B=\delta^{-1/3}$ y hago las adiciones y retiradas de §5.1. El incremento en cada fila es a lo sumo $2\delta B n/p$. El incremento $\Delta_{pq}$ en una pareja es no negativo y a lo sumo $C_3\delta B^2 n/(pq)$ por (26) y los términos mixtos. Como $\delta B^2\to0$, por la última línea de (24) hay suficientes sitios de la pareja original **fuera de $\mathcal Y$** para retirar ambos indicadores en $\Delta_{pq}$ de ellos. Allí el grado es dos, luego las retiradas de parejas distintas son disjuntas y no afectan a otra pareja. Se restauran exactamente todas las parejas.

La diferencia en el tamaño de cada fila respecto del objetivo es ahora $\ll\delta B^2 n/p$ por $\sum_q1/q<1$. Si sobran sitios retiro simples originales fuera de $\mathcal Y$. Los hay en cantidad $\ge (1-s_R-\delta-o_n(1))n/p$. Si faltan, se dan sitios distintos vacíos fuera de $\mathcal Y$, como simples. Para ello basta el conjunto de huecos originales fuera de $\mathcal Y$, de tamaño $\ge(1-s_R-\delta-o_n(1))n$. Se distribuyen por permutación uniforme para que cada fila nueva de simples, marginalmente, sea una muestra de (28). Los tamaños están decididos antes de esa permutación. Se impone (28) en todas las filas por unión. No se crea ninguna terna ni se cambia ninguna pareja. Hemos probado (25) y
$$
 \sum_I |X_p-X_p^0|\ll\delta B^2 n/p=o(n/p)
 \qquad\text{uniformemente para }p\in R.
 \tag{29}
$$
Los $o$ sin subíndice se toman a lo largo de la diagonal. En las filas iniciales la pérdida por sitio tiende a $s_{R,0}^2/2$ pues el grado es a lo sumo dos. Por (29) esta pérdida cambia en $o(1)$.

Para las columnas queda $|U\triangle U^0|\ll\delta B^2 n$. Por Cauchy, (21), (22) y (24),
$$
              \mathbb E_I1_U f_*G_*\gg k^{-3/2},
 \tag{30}
$$
pues el coste $O(\sqrt\delta B)$ es exponencialmente pequeño en $k$. Con $U=I$ vale lo mismo por (23).

### 5.3. Segundo ejemplo, pérdida decreciente y todas las subfamilias

Ahora $\mathcal L=A\cup C\cup R$. Sin clases iniciales pongo
$$
             \eta=\delta^{1/8},\qquad B=(1-\eta)\delta^{-1/2}.
$$
Por (26), para $k$ fijo y $n$ suficientemente grande los recuentos de parejas antes de retirar ternas son **menores** que $\lfloor n/(pq)\rfloor$ por $\delta B^2=(1-\eta)^2<1$, uniformemente. Tras retirar las marcas prescritas, sumando los déficits de todas las parejas se obtiene un total $O(\eta n)+o_n(n)$, por la misma fórmula y el coste de las retiradas. Para cada pareja se asignan tantos sitios dobles nuevos como su déficit, todos distintos y fuera de $\mathcal Y$. Se necesitan por cada fila a lo sumo $s_{\mathcal L} n/p$ plazas dobles. La parte de la fila en $\mathcal Y$ tiene a lo sumo $2\delta B n/p$ plazas por (26). Por tanto se puede completar hasta $\lfloor n/p\rfloor$ con sitios simples nuevos. Hay espacio pues el total de incidencias es $\le s_{\mathcal L} n<n/10$ eventualmente y fuera de $\mathcal Y$ hay más de $n/2$ sitios. Esta distribución se hace por una sola permutación uniforme fuera de $\mathcal Y$ de la lista de plazas dobles, simples y vacías. Cada fila fuera de $\mathcal Y$ es marginalmente una muestra como la de (28). Se obtiene (25), (28) y
$$
       w\ \ll\ \delta B+\eta+o_n(1)\longrightarrow0 .
 \tag{31}
$$
En efecto en $\mathcal Y$ se paga a lo sumo la suma de las incidencias y en el resto solo los dobles nuevos. Por (25) y (31) vale (4) con las mismas cotas para todas las subfamilias, incluso con coeficientes reales acotados en cada grado, sumando en módulo los errores de redondeo.

La misma permutación permite imponer (30). Fuera de $\mathcal Y$ se dejan en $U$ al menos $n-|\mathcal Y|-s_R n$ sitios, que forman una muestra uniforme allí. En la media con divisor $n$ de $f_*G_*$ la esperanza de su contribución es la fracción conservada de la contribución exterior, con varianza $O_k(1/n)$. Esto se ve expandiendo el cuadrado con las probabilidades de inclusión de uno y dos sitios en una muestra sin reemplazo. La contribución en $\mathcal Y$, se conserven todos o una parte, cuesta $O(\sqrt\delta)+o_n(1)$ por Cauchy. Así (23) da (30) con probabilidad tendente a uno, compatible con (28).

En esta segunda construcción hay una identificación adicional de las ondas. Por (27), las retiradas en $\mathcal Y$ y los dobles nuevos, para toda subfamilia $E$ con masa al menos $h'>0$ fijo,
$$
 \left\|1_H D_E/s_E-g_*\right\|_{2,I}^2
       \ll_{h'} \eta+1/B+o_n(1).
 \tag{32}
$$
Para verificarlo, en $\mathcal Y$ antes de las retiradas se compara $L_E/s_E$ con $B$ usando (27) y $\delta B^2\le1$. Pasar de $B$ a $\delta^{-1/2}$ cuesta $\eta^2$ en el cuadrado salvo $o_n(1)$. Las retiradas allí cuestan $o_n(1)$ por el número de sitios y el grado máximo. Quitar el grado simple dentro de $\mathcal Y$ cuesta $O_{h'}(\delta)+o_n(1)$, y fuera solo contribuyen los dobles. Esto prueba (32). Por la media geométrica la misma conclusión, con cambio de constante, vale sustituyendo $1_H D_E/s_E$ por (3). También vale para $g_A$ de §3 porque $D\le\log n$ en $\mathcal Y$ y a lo sumo dos fuera, y porque se puede quitar $D_A=1$ en $H$ a coste cuadrático $O(w)$. La estimación permite usar la onda de B-286 sin prescribir una distribución excepcional de grados.


## 6. El fallo simultáneo en el bloque y en la traza comprimida

Fijo cualquier $h,h'>0$, $C_0<\infty$ y $D_0\ge0$. En ambos ejemplos se permite escoger después de ver las filas cualquier dato admisible de (8)–(9), incluida la pareja, y $U$ puede ser el conjunto de columnas libres o todo $I$. Para toda esa clase de elecciones se cumple
$$
 \boxed{\quad
   \sigma_{i_n}(C_Y^0)\ge 1/4-o(1),\qquad
   \sigma_{i_n}(\mathcal B)\gg_{h',C_0} B k^{-3}\longrightarrow\infty .
 \quad}
 \tag{33}
$$
La primera desigualdad usa la matriz **sin pesos** (10). Para la segunda se permiten las dos diagonales de grados y cualquier diagonal de columnas de coste admisible. Ambas cotas son para una partición previa que solo tiene que cumplir (14). El orden de elección de la construcción es el de una sucesión de particiones dada, unas filas construidas para ella, y finalmente los datos. No se afirma simultaneidad en todas las particiones con una sola tabla.

**Prueba.** En $\mathcal Y$ se mantienen las marcas salvo en los sitios de ternas repetidas. Por (27), fuera de una fracción $O_{h'}(1/B)+o_n(1)$ de $\mathcal Y$, se tiene $D_P,D_Q\ge h' B/2$. Llamo $V$ al conjunto en $\mathcal Y$ donde se dan estas dos desigualdades, restringido a $J\setminus Z$. Para $k$ grande es parte de $Y$. Quitar los bordes cuesta $O(N/(n\delta))+o_n(1)$ de la masa cuadrática de $g_*$. En los sitios considerados de $Z$ se paga al menos $h' B/2$ en $D_S$, de modo que se pierde a lo sumo $2C_0/(h' B M\delta)$ en esa masa. Por tanto
$$
    \|g_*1_{I\setminus V}\|_{2,I}^2\ll_{h',C_0}1/B+o_n(1)
 \tag{34}
$$
uniformemente. Para cada $k$ pueden hacerse arbitrariamente pequeños los términos con $n$ en el denominador antes de aumentar $k$.

Uso (11) con $v_\lambda$ de (24). El coste medio del término con signos es $O(k^{-10}+1/B)+o_n(1)$ por (24), (34), la norma de $T$ y $\omega_y\ge1$. Sin pesos y con todas las columnas, el otro término tiene media $1/2+o(1)$ por (20)–(21) y (34), pues $V\subseteq J$ y por ello el adjunto no envía masa fuera de $I$. Esto da la primera cota de (33) por (10)–(12), ampliando de $V$ a $Y$.

Para los pesos, uso en las columnas la prueba $n^{-1/2}\sqrt{\omega_y}\,e(\lambda y) f_*(y)$ de norma a lo sumo $\sqrt{C_0}$. Por (20), (30) y (34) la parte real del producto con $F_V^*v_\lambda^V$ es al menos $c_5 k^{-3/2}$ para todo $k$ suficientemente grande, uniformemente en $\lambda$. En efecto desaparecen los pesos en el producto y perder la amplitud exterior en (34) cuesta $O_{h',C_0}(B^{-1/2})+o_n(1)$. Por tanto la media del primer término de (11) es $\gg_{C_0} k^{-3}$. El coste de los signos es de orden menor. Se tiene $i_n/m_\Lambda=n^{-0{,}0004+o(1)}$ y se toma la diagonal con $i_n/m_\Lambda=o(k^{-3})$. Por (12), $\sigma_{i_n}(C_V)\gg_{C_0}k^{-3}$. Las diagonales de (9) dan la segunda conclusión de (33) con $l_0=h'B/2$. En el segundo ejemplo se pueden efectuar las pruebas de los productos medios (11) también con $g_{P,Q}$ o $g_A$ por (32), ya que sus errores son de orden menor que toda potencia de $1/k$. Para extraer los valores singulares se usó la matriz de columnas con $g_*$ y su cota de norma de §4.3.

En el segundo ejemplo (20), (21), (32) y la norma de $T$ implican
$$
    \max_{\lambda,P,Q}\mathbb E_I 1_U
        |\Re T_\lambda g_{P,Q}|=o(1).
 \tag{35}
$$
Esto sigue valiendo para cualquier combinación convexa en (6). Vale también con los sitios de (8) retirados en la señal, por (32) y (34). Por (30) el tamaño antes de multiplicar por los grados admite a la vez la minoración de orden $k^{-3/2}$ usando el mismo $f_*$. Así el paso de una cantidad que tiende a cero a una cantidad acotada tras multiplicar por el grado carece de justificación en este modelo. En particular (35) contradice (6) **en la ampliación** donde se prescinde de las clases, incluso con (4), (25) y (28). La prueba de (6) para clases usa además (5).

**La compresión de B-286 (28).** Pongo
$$
 H_p=F^*\operatorname{diag}(X_p-1/p)F,\quad H_S=\sum_{p\in S}H_p,
 \quad \Pi=1_{(4,\infty)}(H_S),\quad C_p=\Pi H_p\Pi,\quad C_S=\Pi H_S\Pi .
$$
En los dos ejemplos, uniformemente en $S,Z,\omega$ admisibles, aun sin pareja dada,
$$
 \sum_{\substack{p_1,\ldots,p_6\in S\\\text{todos distintos}}}
       \operatorname{tr}(C_{p_1}\cdots C_{p_6})
         \ \gg_{h,C_0}\ i_n (B k^{-3})^6.
 \tag{36}
$$
En efecto, se parte $S$ en dos partes de masa $\ge h/3$ eventualmente, pues cada salto es $o(1)$. Los valores propios no nulos de $F_V^*F_V$ son los de $B_V$, que en valores singulares domina a $C_V$. Se tiene
$$
 H_S\succeq (h B/6) F_V^*F_V-s_S\|T\|^2\operatorname{Id}.
$$
Así, por el principio de mínimo y máximo, al menos $i_n$ valores propios de $H_S$ son $\gg_{h,C_0} B k^{-3}$, mayores que cuatro eventualmente. La suma de sus sextas potencias está incluida en $\operatorname{tr} C_S^6$.

Recupero el paso de B-286 §7 que permite imponer las seis etiquetas distintas incluso en estas filas modificadas. Con $A_p=\Pi F^*\operatorname{diag}(X_p)F\Pi$, $A_*=\Pi F^*F\Pi$ y $B_*=\sum_{p\in S} A_p+s_S A_*$ se cumple
$$
 0\preceq A_p\preceq O(n^{-\beta})\operatorname{Id},\quad
 \|B_*\|\ll1+\|C_S\|,\quad \operatorname{tr}B_*\ll n^{1-\beta},
 \quad \sum_{p\in S} C_p^2\preceq O(n^{-\beta})B_* .
$$
En orden, se usan (15) y (28) para los subconjuntos que forman la fila, $B_*=C_S+2s_S A_*$, la suma $O(n)$ de tamaños de (25) y el cuadrado $O(n^{-\beta})$ de cada norma de fila de $F$, y $(X-Y)^2\preceq2X^2+2Y^2$ con $p^{-1}\le n^{-r_0}$. La compresión no aumenta las cotas.

Para signos justos independientes $e_j$, matrices simétricas $L_j$ y $V_*=\sum_j L_j^2$,
$$
 \mathbb E\operatorname{tr}\left(\sum_j e_j L_j\right)^6
                     \ll\|V_*\|^2\operatorname{tr} V_* .
$$
La traza de la sexta potencia es convexa por Jensen en la diagonal en una base propia de la combinación, seguido de Jensen en cada base propia de las matrices originales. Condicionando en los signos y usando la media positiva del módulo de una normal estándar, se pueden sustituir por normales independientes a coste constante. Para $G=\sum_j g_j L_j$ con esas normales, integración por partes da, para $l=2,3$ y $m'=2l-2$,
$$
 \mathbb E\operatorname{tr}G^{2l}
  =\sum_j\sum_{b'=0}^{m'}
       \mathbb E\operatorname{tr}(L_j G^{b'}L_j G^{m'-b'})
  \le (2l-1)\|V_*\|\mathbb E\operatorname{tr}G^{m'}.
$$
Se diagonaliza $G$ y se mayoran los productos de potencias de dos valores propios en módulo por la media de sus potencias $m'$ con pesos $b'/m'$ y $1-b'/m'$. Los coeficientes son los cuadrados de las entradas de $L_j$ y son simétricos. Termina $\mathbb E\operatorname{tr}G^2=\operatorname{tr}V_*$.

Para selectores Bernoulli $\delta_p$ independientes de media $t$, se sustituye la media por una copia independiente usando Jensen y se insertan signos en la diferencia por simetría. Condicionando en las dos copias y usando $V_*\preceq\sum C_p^2$, se deduce
$$
 R_6=\mathbb E\operatorname{tr}\left(\sum_p(\delta_p-t)C_p\right)^6
 \ll n^{1-4\beta}(1+\|C_S\|)^2
 \ll n^{1-4\beta}(1+\operatorname{tr} C_S^6).
$$
Para $z=n^{-(4\beta-1)/10}$, la convexidad encierra $\mathbb E\operatorname{tr}(\sum_p\delta_p C_p)^6$ entre $t^6\operatorname{tr} C_S^6$ y $(1-z)^{-5}t^6\operatorname{tr} C_S^6+z^{-5}R_6$. La diferencia es $o(1+\operatorname{tr} C_S^6)$ pues $\beta>1/4$. Se interpola en $t=0,1/6,\ldots,1$. El coeficiente de $t^6$ en la esperanza cuenta exactamente las palabras ordenadas de etiquetas distintas. Es $\operatorname{tr} C_S^6+o(1+\operatorname{tr} C_S^6)$, lo cual da (36). Como $B k^{-3}\to\infty$, tampoco basta para esta ampliación la cota $O(n^{0{,}003})$ en la suma de B-286 (29).

Todas las elecciones se pueden hacer en una sola diagonal para cada ejemplo, sin conocer $h,h',C_0,D_0$. Las estimaciones anteriores al uso de los presupuestos son independientes de ellos. Los demás errores tienen factores fijos en esos cuatro parámetros y se puede hacer que cada error que tiende a cero con $n$ para $k$ fijo sea $\le 2^{-k^2}$ antes de introducir esos factores. Se permiten datos y parejas variables con $n$ sujetos a las mismas constantes.


## 7. Para clases auténticas, un espacio donde sí se controla el bloque

El primer fallo al intentar realizar los ejemplos con una clase genuina por primo se localiza con una cota que no usa $w$. Vuelvo a clases auténticas arbitrarias en $R$. Uso los mismos signos y caracteres de §4, con las coordenadas de media $o_n(1)$. Amplío (2) a las frecuencias
$$
 \Lambda_*=\left\{\frac lt+\frac jn:
 \begin{array}{c}
 t\le n^{0{,}04}\text{ primo ajeno a }Q_*,\quad 1\le l<t,\\
 0\le j\le n/(4N),\quad l,j\in\mathbb Z
 \end{array}\right\}
 \quad\text{junto con las de base }0/1\text{ y los mismos }j .
$$
Sea $\mathcal W$ el espacio generado por $n^{-1/2}\chi_{c_1,j_0}(x)e(\lambda x)$ en $I$, con todas las palabras y $\lambda\in\Lambda_*$. Escribo $\Pi_*$ para su proyección ortogonal. En la diagonal usada antes, tomando $n$ suficientemente grande en función de $k$,
$$
 \dim\mathcal W=n^{0{,}082+o(1)},\qquad
 \max_{E\subseteq R}
 \left\|\Pi_*\operatorname{diag}(D_E-s_E)\Pi_*\right\|=o(1).
 \tag{37}
$$
La estimación es uniforme en las clases, incluso para signos elegidos después de ellas con las mismas condiciones de períodos y medias. El término $o(1)$ en la diagonal de ejemplos requiere hacer pequeños en función de $k$ los errores de centrado de las coordenadas.

**Prueba.** En el producto de dos columnas antes de dividir por $n$ y omitiendo el factor $e((j-j')x/n)$ hay una sola función periódica de módulo uno. En efecto el producto de signos se reduce por suma binaria a **un carácter**, pues los factores repetidos se cancelan. Su período $d_\chi$ divide $Q_*$ y es $\le n^{0{,}45316+o_n(1)}$, incluido el caso de la constante. La parte de las bases de las dos ondas multiplica el período a lo sumo por $tt'\le n^{0{,}08}$. El período resultante $m'$ es coprimo con cada $p\in R$.

La media en ese período es cero cuando las bases son distintas, por coprimalidad de los $t$ con $Q_*$ y suma de las raíces de la unidad. Cuando las bases coinciden, se sustituye el carácter por su media de período más un error en la suma de cada prefijo de módulo $\le2m'$. Se puede hacer la misma sustitución con media cero en el primer caso. Reponer el factor $e((j-j')x/n)$ por sumación parcial cuesta $O(m'(1+|j-j'|))$ en el error y, si $j\ne j'$, la suma completa del factor es cero. Así la Gram normalizada difiere de una diagonal de bloques, uno por frecuencia, por una matriz de suma de módulos por fila
$$
 \ll_k |\Lambda_*|\, n^{0{,}45316+0{,}08+1-\alpha-1+o_n(1)}
                =o_n(1).
$$
Cada bloque es la Gram de período de los caracteres, que tiende a la identidad para $k$ fijo. Además $|\Lambda_*|=n^{0{,}082+o_n(1)}$ por la cuenta de primos de §1 cerca de $n^{0{,}04}$, separando las bases como en (2). Las columnas son independientes y su Gram se aproxima en norma a la identidad.

Al insertar $X_p-1/p$, en cada prefijo y cada residuo de $m'$ la discrepancia de los conteos es $\le1$ por coprimalidad. Después de sumar residuos y reponer $e((j-j')x/n)$ se tiene el mismo coste $O(m'(1+|j-j'|))$ para la suma completa por primo. Sumando en $E$ la cota anterior por fila gana el factor de coste $n^{r_1}$. Queda el exponente
$$
   0{,}082+0{,}45316+0{,}08+0{,}002+0{,}377-1=-0{,}00584<0 .
$$
Esto prueba (37) al pasar de coeficientes a vectores con la estimación de la Gram. Se han usado solo propiedades de los productos de caracteres y de las progresiones originales.

**Consecuencia para (5) y (17a) de B-286.** Sea $B'$ cualquier operador sobre $I$ de norma $\le1+o(1)$, por ejemplo $F F^*$ extendido por cero, o la matriz de (10) en $J$ extendida por cero. En los sitios $Y^\pm$ de (8), con $D_0>0$,
$$
 \begin{split}
 \|1_{Y^+}\Pi_* B'\Pi_*1_{Y^-}\|&\le s_R/(2D_0)+o(1),\\
 \|1_{Y^+}\sqrt{D_P}\Pi_* B'\Pi_*\sqrt{D_Q}1_{Y^-}\|
                               &\le\sqrt{s_Ps_Q}+o(1).
 \end{split}
 \tag{38}
$$
Los grados multiplican. Para la primera se usa $D_R\ge2D_0$ en $Y$ y (37) con $E=R$ en los cuadrados de norma de las restricciones de la proyección. Para la segunda se usa (37) con $P,Q$. Con $D_0=10$ la primera cota es estrictamente menor que $1/1000$ eventualmente, pues $s_{R,0}<3/374$. En este espacio se controla incluso el primer valor singular.

Las señales $v_\lambda$ de (24) están enteramente en $\mathcal W$. Para filas genuinas, (37) impide (34) en ellas, pues la media de $D_R$ contra su masa cuadrática es $s_R+o(1)$ y en (34) se exigiría que tendiera a infinito. Aun en el primer ejemplo, la pequeña diferencia de (29) basta para destruir (37). De hecho se puede conservar la equidistribución de $\mathcal Y$ en progresiones de paso bajo sin conservar el cálculo que identifica la clase de **cada etiqueta**. Para cualquier paso $m'\le n^{0{,}29}$ y cualquier resto, el promedio de $g_*^2$ en esa progresión dentro de $I$ es $1+o_n(1)$ para $k$ fijo. Cada carácter no trivial en $g_*^2=\delta^{-1/2}g_*$ tiene $d_\chi>n^{0{,}29}$, por lo que queda algún factor primo libre en la progresión. En un ciclo completo su media es $o_n(1)$ por el signo de ese factor. El error del borde es $O(m'd_\chi/n)=o_n(1)$ por los exponentes anteriores. La misma conclusión de equidistribución en la diagonal se entiende eligiendo $n$ suficientemente grande para cada $k$.

**Dónde se detiene el ensayo.** (38) controla la compresión, sin controlar los términos con $1-\Pi_*$. El tamaño del espacio por sí solo no permite descartarlos. El primer ejemplo muestra que no bastan la proximidad por fila en media absoluta, los recuentos exactos y la cota de norma de una fila. El segundo descarta explicar una cota superior por la simultaneidad de (4) y la unicidad de las ternas. No se combinan la proximidad del primero y la pérdida del segundo. En particular no se ha falsado ninguna de las tres hipótesis suficientes para **clases auténticas**.

En la tabla de centro común auténtico $z_p=x_0\bmod p$ con $x_0\in I$, el grado fuera del centro es a lo sumo dos ya que $3r_0>1$. El centro se retira con coste $M|R|=o(n)$ y entonces (9) tiene norma acotada, como en B-286 §§5–6 y [B-279 §8](../operador_suave/informe.md). Para un número fijo de centros asignando cada primo a uno de ellos, fuera de los centros el grado es a lo sumo dos veces ese número y se retiran todos con coste $o(n)$. En la saturación de [B-283 §5.4](../filas_recortadas/informe.md) con $n^{0{,}009}$ filas el coste en masa es a lo sumo $n^{-0{,}365}$. Se pueden omitir todas esas filas a la vez. En (33) se exige en cambio resistencia a **toda** elección posterior de masa fija, con una sola señal y una sola tabla modificada. Esto distingue también el ejemplo de colocar un centro diferente sobre cada uno de varios grupos cuyos primos se puedan descartar juntos con pérdida de masa $o(1)$.


## 8. Un ensayo siguiente para clases genuinas con las fases ya determinadas

La simultaneidad de (4) permite quitar las fases desconocidas de $A$ de otro ensayo. Trabajo solo con clases genuinas. Daré una condición necesaria cuantitativa si $w\to0$. Se podrá elegir la pareja después de ver las clases de $R$, sin conocer ninguna de $A$ ni de $C$. La suma se puede probar incluso con $S$ disjunto de $P\cup Q$, si se fijan masas mínimas lo bastante pequeñas. En ese caso los coeficientes del ensayo se obtienen sin usar los residuos de $S$.

Tomo $P,Q\subseteq R$ disjuntos como en (3), $E\subseteq A$ y $S\subseteq R$ de masas separadas de cero. Para $S,Z$ bastan $Z\subseteq J$ y el presupuesto de (8), sin exigir $P,Q\subseteq S$.

Uso $g$ de (3) y defino, para $p\in E,\ 1\le i<p$,
$$
 u_{p,i}=\mathbb E_I g\,e(-ix/p),\qquad
 \eta_{p,i}\in\{1,\mathrm i,-1,-\mathrm i\}
          \quad\text{que maximiza }\Re(\overline{\eta_{p,i}}u_{p,i}),
 \qquad
 \psi_p(x)=\frac1p\sum_{i=1}^{p-1}\eta_{p,i}e(ix/p),\qquad
 \Psi=\sum_{p\in E}\psi_p .
 \tag{39}
$$
Para $i<p/2$ se toma en caso de empate la primera posibilidad en el orden escrito y se impone $\eta_{p,p-i}=\overline{\eta_{p,i}}$. Los primos son impares para $n$ grande y $\Psi$ es real. Extiendo $\Psi$ y $D_S$ por sus fórmulas periódicas a todos los enteros.

Para $p\ne q$ en $E$, $r\in S$, escribo $d_*=pqr$. Si $(k,d_*)=1$, los índices $i=i(k),l=l(k),j=j(k)$ son las soluciones no nulas en los rangos $1\le i<p,\ 1\le l<q,\ 1\le j<r$ de
$$
          iqr-lpr+jpq\equiv k\pmod{d_*}.
 \tag{40}
$$
Son únicos por el teorema chino y cada terna de índices da una unidad. Sea $x_c=\lfloor(n+1)/2\rfloor$. Para cualquier entero $m_1\ge n$ pongo
$$
 \Phi_{m_1}(x)=
   \left(\frac{\sin(\pi(x-x_c)/m_1)}{\pi(x-x_c)/m_1}\right)^2
 \quad\text{con valor }1\text{ en }x_c .
$$
Defino
$$
 \mathcal R_{m_1}=\Re\sum_{\substack{p,q\in E\\p\ne q}}\sum_{r\in S}
  \frac1{pqr}
  \sum_{\substack{1\le |k|<d_*/m_1\\(k,d_*)=1}}
   \left(1-\frac{m_1|k|}{d_*}\right)
   e\left(\frac{kx_c}{d_*}-\frac{j(k)z_r}{r}\right)
   \eta_{p,i(k)}\overline{\eta_{q,l(k)}} .
 \tag{41}
$$
El exponente de $|k|$ es a lo sumo $2a'+r_1-1=0{,}1154$. Para **cada** entero $k$ el aporte en módulo es $\le s_E^2s_S$. A pesar de ello, bajo $w\to0$ se necesita
$$
 \boxed{\quad
 \mathcal R_{m_1} + s_S\sum_{p\in E}\frac{p-1}{p^2}
 -\frac1{m_1}\sum_{x\in Z}\Phi_{m_1}(x)D_S(x)|\Psi(x)|^2
                      \ \gg\ \frac{n}{m_1 w}\quad}
 \tag{42}
$$
para todas las elecciones. La constante depende solo de las masas mínimas. Se tiene $w>0$ para $n$ grande porque alguna pareja concurre.

**Prueba.** La separación $n^{-2a'}$ y la cota de Gram dan $\|\Psi\|_{2,I}^2\le s_E+o(1)$. Por la elección de las fases y el desarrollo de cada clase auténtica,
$$
 \mathbb E_I g\Psi
 \ge \frac1{\sqrt 2}\sum_{p\in E}\frac1p\sum_{i=1}^{p-1}|u_{p,i}|
 \ge \frac1{\sqrt 2}\mathbb E_I g(D_E-s_E)
 =\frac{s_E}{\sqrt 2}+o(1).
 \tag{43}
$$
En la última igualdad se usa $\mathbb E_I g=o(1)$ y se reemplaza $g$ por $1_H D_P/s_P$ según (4). Por la prueba de (8), $\mathbb E_I1_Zg^2=o(1)$, pues para ese paso solo importa $s_S\ge h$ y el presupuesto. Se puede quitar $Z$ en (43) y luego reemplazar $g$ por $1_HD_S/s_S$ por (4). Cauchy y $\mathbb E_I1_H D_S\le2w$ dan
$$
 \left(\frac{s_E s_S}{\sqrt2}+o(1)\right)^2
 \le 2w\,\mathbb E_I1_{I\setminus Z}D_S|\Psi|^2 .
 \tag{44}
$$

Uso la identidad exacta
$$
 \frac1{m_1}\sum_{x\in\mathbb Z}\Phi_{m_1}(x)D_S(x)|\Psi(x)|^2
     = s_S\sum_{p\in E}\frac{p-1}{p^2}+\mathcal R_{m_1}.
 \tag{45}
$$
En efecto $m_1^{-1}\sum_{x\in\mathbb Z}\Phi_{m_1}(x)e(tx)
=e(x_ct)(1-m_1\|t\|_{\mathbb T})_+$. Para verlo, el triángulo es la convolución en el círculo de dos indicadores de $[-1/(2m_1),1/(2m_1)]$ multiplicada por $m_1$. La serie se obtiene integrando esos indicadores y converge absolutamente. En el desarrollo de la izquierda de (45), todo armónico no constante de denominador $\le n$ se anula exactamente. Si $p=q$ en el producto de dos sumandos de $\Psi$ o si se usa la frecuencia cero de una clase de $r$, los denominadores son $\le n$ porque $2r_1<1$. Queda la constante indicada, con $p=q$, los dos índices iguales y frecuencia cero en $r$. En el resto $p,q,r$ son distintos y todos los armónicos son no constantes, dando precisamente (40) y (41). Esto prueba (45). Como $\Phi_{m_1}\ge4/\pi^2$ en $I$ y es no negativa fuera, (44) implica (42). Incluso puede restarse en su izquierda toda la contribución exterior a $I$ en (45), si se desea evitar centros situados fuera del intervalo.

**Qué habría que estimar.** Basta acotar superiormente por una constante el lado izquierdo de (42) con $m_1=n$ para una elección admisible por tabla de $R$ y todo $n$ grande. Por §2 se deduciría un margen fijo. Se pueden descartar ya todos los índices $|k|\le K$ para cualquier $K$ fijo al precio de cambiar la constante. El siguiente ensayo es agrupar los restantes en $K<|k|\le 2K$ con $K$ diádico creciente y usar $S$ disjunto de $P,Q$. Fijados $p,q,r$, los dos índices de (39) siguen al variar $k$ las dilataciones de $k$ por los inversos de $qr$ y $-pr$ en sus respectivos primos. Probar primero si la suma real en cada grupo admite una cota $O(K^{-\rho})$ para un $\rho>0$, con $Z=\varnothing$ y exigiendo la cota solo cuando el exceso de $R$ sea pequeño, descartando así el caso de un solo centro de §7. Una tabla de residuos auténticos en que la suma total crezca sin cota para todas las elecciones con esas hipótesis serviría para refutar esta vía fuerte incluso si se mantuviese la posibilidad de acotar (6). La cota absoluta por $k$ da solo $O(K)$ por grupo. No he probado la cancelación requerida.


### 8.1. Una matriz de Toeplitz y una fracción fija de su espectro

Se puede permitir que la suma de (42) sea grande. Hay una condición más precisa en las mismas fases de (39). Tomo
$$
 m_2=\left\lfloor n^{1-2a'}/(\log n)^2\right\rfloor
     = n^{0{,}2616+o(1)},\qquad
 L_{xj}=n^{-1/2}e(jx/n)\quad(x\in I,\ 0\le j<m_2).
$$
Esta letra $L$ es una matriz local a este apartado, sin relación con el parámetro del presupuesto. Se usan todas las filas del intervalo. Pongo
$$
 \mathcal D=L^* \operatorname{diag}
       \big(1_{I\setminus Z}D_S|\Psi|^2\big)L,\qquad
 i_*=\lfloor s_E m_2/4\rfloor .
 \tag{46}
$$
La matriz es positiva semidefinida, con entradas constantes a lo largo de las diagonales. Se obtiene solo de la tabla de $R$ y de los datos elegidos, sin fases de $E$ tomadas de la asignación. Si $w\to0$, entonces para toda elección admisible
$$
       \boxed{\quad\lambda_{i_*}(\mathcal D)\gg 1/w\quad}
 \tag{47}
$$
en orden decreciente. La constante depende solo de las masas mínimas. Así, con $E=A$ se permite incluso una cota $O(1)$ en el índice $\lfloor m_2/2000\rfloor$ por tabla de $R$, sin acotar los valores propios anteriores, para deducir el margen fijo de §2. En efecto $s_{A,0}/4>1/2000$. Este ensayo utiliza ondas de (39) moduladas por $j/n$. No exige que todas estas modulaciones sean admisibles para (1).

**Prueba.** La matriz de caracteres normalizados en $I$ con frecuencias $i/p+j/n$ para $p\in E,\ 1\le i<p,\ 0\le j<m_2$, junto con las frecuencias $j/n$, tiene norma a lo sumo $1+o(1)$. Dentro de cada base $i/p$ o cero hay ortogonalidad. Las bases se separan por $n^{-2a'}$, los desplazamientos son $o(n^{-2a'})$ y la suma normalizada de módulos por fila fuera de cada base es $O(m_2 n^{2a'-1}\log n)=o(1)$ por la serie geométrica. Por tanto
$$
 \|U_1\|=\|\operatorname{diag}(\Psi)L\|\le\sqrt{s_E}+o(1),\qquad
 \|\operatorname{diag}(D_E)L\|\le\sqrt{s_E+s_E^2}+o(1).
$$
En cada columna los coeficientes no constantes antes de modular tienen módulo $1/p$, y solo en el segundo caso hay además la constante $s_E$. Las listas de coeficientes son disjuntas para índices $j$ distintos.

Escribo $X=I\setminus Z$ y uso las matrices
$$
 B_1=\operatorname{diag}(1_X\sqrt{D_S})U_1,\qquad
 V_1=\operatorname{diag}(1_X1_H\sqrt{D_S})L,\qquad
 G_F=\operatorname{diag}(1_X1_HD_F/s_F)L\quad(F=S,E).
$$
Por (4), $\|G_S-G_E\|_F=o(\sqrt{m_2})$ para la norma de Frobenius, pues las $m_2$ columnas tienen el mismo módulo en cada fila. Se tiene
$$
 B_1^*B_1=\mathcal D,\quad V_1^* B_1=s_S G_S^* U_1,\quad
 \|V_1\|_F^2\le2wm_2,\qquad
 \operatorname{tr}(V_1^* B_1)\ge m_2(s_Ss_E/\sqrt2+o(1))
$$
por la prueba de (44) antes de Cauchy. Para toda proyección ortogonal $\Pi$ en las columnas,
$$
 |\operatorname{tr}(\Pi V_1^*B_1)|
   \le s_S\operatorname{rank}(\Pi)(\sqrt{1+s_E}+o(1))+o(m_2).
$$
En efecto, al reemplazar $G_S$ por $G_E$ la diferencia cuesta $\le s_S\|G_S-G_E\|_F\|U_1\Pi\|_F=o(m_2)$ aun sin cota de operador para $G_S$. Se aplican después las dos cotas de operador anteriores.

Tomo $\Pi$ sobre los primeros $i_*-1$ vectores propios de $\mathcal D$. Por $s_E<1/10$ el resto de la traza en módulo es $\gg m_2$. Por otro lado es a lo sumo $\|V_1\|_F\|B_1(1-\Pi)\|_F\le m_2\sqrt{2w\lambda_{i_*}(\mathcal D)}$. Esto prueba (47), con cualquier elección de las masas fijas y aun si se prescribe $S$ disjunto de $P,Q$.

La prueba identifica el punto donde importa disponer de todas las subfamilias en (4). Para controlar la parte de rango pequeño se puede cambiar de franja en la norma de Frobenius, aunque el operador de partida no esté acotado. Para el siguiente ensayo se puede buscar una cota sobre la media de los valores propios de (46) tras quitar los primeros $\lfloor s_E m_2/8\rfloor$. Por monotonía bastaría para la cota superior en (47). La matriz y su retirada son de dimensión $m_2$, independiente del número de sitios de grado positivo. Sigue sin demostrarse esta cota superior.


### 8.2. Retirada localizada sin aproximar las exponenciales

Se puede probar directamente otra condición necesaria. Se permite elegir después de las clases una unión $B_2$ de a lo sumo $m_2$ intervalos de $I$ con $|B_2|\le s_E n/4$. Sin modificar el presupuesto de $Z$, si $w\to0$ se requiere
$$
 \mathbb E_I1_{I\setminus(Z\cup B_2)}D_S|\Psi|^2\gg 1/w .
 \tag{48}
$$
En efecto, para cada intervalo de longitud $l$ la cota de Gram del §1 en las frecuencias $i/p$ da $\sum |\Psi|^2\le s_E(l+O(n^{2a'}\log n))$. En el mismo intervalo, por clases y parejas, $\sum D_E^2\le l(s_E+s_E^2)+O(n^{2a'})$. Sumando en las componentes disjuntas de $B_2$ el error dividido por $n$ es $o(1)$ por el tamaño de $m_2$. Por (4) y Cauchy resulta
$$
 \left|\mathbb E_I1_{B_2\setminus Z}1_H D_S\Psi\right|
 \le s_S\sqrt{1+s_E}\,|B_2|/n+o(1).
$$
Se ha reemplazado $1_HD_S/s_S$ por $1_HD_E/s_E$ antes de Cauchy. Así, al retirar $B_2$ en la prueba de (44) queda un producto $\gg1$ y se obtiene (48). Es suficiente demostrar una cota $O(1)$ después de la retirada de tales intervalos para una elección admisible por tabla. En particular se pueden retirar los tramos con mayor contribución de una partición en $m_2$ tramos de longitudes casi iguales, hasta $\lfloor s_E m_2/8\rfloor$ tramos. En esta variante se evitan las estimaciones de aproximación de un tramo por un subespacio de frecuencias.

## 9. Relevo, alcance y controles

**Balance de B-290.** He obtenido condiciones necesarias nuevas para clases auténticas en (6), (13), (42), (47) y (48). En particular, el problema de controlar (46) admite eliminar una proporción fija del espectro con fases en cuatro valores elegidas a partir de $R$. Su aplicación al margen se prueba en §2. No he obtenido el margen incondicional ni refutado (5) o (17a) de B-286 para clases auténticas. Las construcciones (33) y (36) refutan extensiones de esas rutas que conservan las cuentas, el operador, las restricciones de coste y el orden de los cuantificadores indicados. El segundo ejemplo pierde además la cercanía a una clase. Hay que usar una propiedad aritmética que discrimine las filas originales, como en §7. Una cota de operador para una sola etiqueta no la proporciona.

**Primer ensayo de continuación.** En (46) tomar $E=A$, tres subfranjas disjuntas de $R$ de anchura fija para $P,Q,S$ y $Z=J\cap\{D_S>M\}$. Se cumple el presupuesto por el segundo momento. Aplicar (48) a la partición en $m_2$ tramos casi iguales y retirar los $\lfloor s_A m_2/8\rfloor$ con mayor suma de $D_S|\Psi|^2$ en los sitios conservados. Probar si en el resto queda una suma $O(n)$, primero separando los productos con la misma etiqueta de $A$, que cuestan $O(n)$ por período y clase de $S$. En efecto por cada $p\in E$ la suma de $|\psi_p|^2$ en un período es $(p-1)/p\le1$ y los sitios de una clase de $r\in S$ en cada residuo de $p$ son a lo sumo $n/(pr)+1$. Quedan solo los productos de etiquetas distintas. Si se ensaya en cambio el escalar de (42), los términos a controlar son exactamente (40)–(41). Una falsación del primer ensayo con partición fija de las franjas aún dejaría la opción de elegir una pareja posterior de masa fija. Una falsación de las dos cotas nuevas en las filas modificadas no decidiría su versión aritmética.

**Fuentes.** Leí las instrucciones de AGENTS.md, autoresearch.md, el procedimiento, el estado, el resumen del obstáculo, la ficha, los relevos y las fuentes de la ficha. Para los operadores y la extracción usé los informes de B-286 y B-283, y para el perfil y el contraste de centro común las partes pertinentes del informe de B-279, con lectura parcial de este último. Los tres alcances anteriores de la lista, aparte de B-279, se usan como contexto y para identificar controles previos. Contrasté también la idea de preservar las ternas con el ejemplo histórico de [campoTernas.md](../../../concentracion/ronda8/campoTernas.md) de la ronda 8. Ninguna inferencia requiere su construcción. Las cuentas asintóticas de este informe son pruebas de autor. Se conserva la distinción entre el resultado condicionado para #688 y las dos construcciones que cambian las filas. No hubo ejecución ni cambios de Lean y queda pendiente la lectura independiente.

**Controles finitos.** El [verificador](verificar.py) usa aritmética entera y racional. No es una comprobación de los límites, las estimaciones de probabilidad ni la existencia de las construcciones para todo tamaño.

* Los exponentes, los márgenes de los presupuestos, la cota racional de (6) y la constante de (47) se contrastan con fracciones. Para $1/e$ se usa la suma inferior de la serie de $e$ hasta $1/9!$.
* Para $m_0=1,\ldots,160$ se comparan las sumas de (18), con 6400 términos en las sumas positivas. La cota inferior se exige desde $m_0=2$. Se prueba además un código concreto de seis filas de longitud 64. Esta pequeña matriz ilustra las identidades de fase y la proyección en los 64 síndromes con cinco filas iniciales y una adicional, sin imponer la relación asintótica de $h_k$ con $k$. El peso mínimo no trivial es 26 y el máximo 38. El núcleo tiene un elemento. El producto con el testigo sin el factor de normalización de (22) es $5/8$ y la energía de la salida es $31/64$.
* En 4099 sitios y períodos 3, 5 y 7 se contrastan la cancelación binaria de signos y el error en los pasos coprimos. Pasan 72 casos y hay 24 fallos de la cota si se omite la coprimalidad. También se ensayan 7022 traslaciones de centros para el paso de (24).
* Para (40)–(45), con $p,q,r=5,7,11$ respectivamente, se comprueban 240 índices y se contrasta la suma del cruce en el período 385 con el núcleo de Fejér de radio cinco, correspondiente a $m_1=77$. Quedan ocho términos de (41). Se comparan coeficientes enteros tras reducir por las relaciones de raíces de la unidad en los tres primos y en la unidad imaginaria. Se controla por separado la diagonal. Para el paso de Frobenius en (47) se comprueban la sustitución y el resto de la traza en las 256 proyecciones sobre subconjuntos de una base de signos de orden ocho.
* En 35011 sitios y ocho etiquetas primas de 37 a 67 se retiran dos sitios de una terna repetida. Se restituyen 24 parejas desde la tabla de múltiplos y se reconstruye otra tabla desde las marcas solas. Se comprueba cada tamaño, pareja, terna y el histograma de subconjuntos de etiquetas de ambas tablas. Se desarrollan los 65536 productos de grados de subfamilias en $H$, incluidos 6050 pares ordenados disjuntos no vacíos. Hay 373 sitios altos y exceso total 381. El control negativo omite la restauración de la pareja 37 y 41, quedando 24 cruces en lugar de 23 aun tras recuperar cada tamaño individual.

**Reproducción.** Python 3.12.14 y Git 2.56.1, desde la raíz de la copia en Bash. Los comandos equivalentes para las ejecuciones sin detenerse en el código 10 esperado son

~~~bash
for f in research/packets/{traza_filas,filas_recortadas,operador_suave,cuadrado_uniforme,todos_denominadores,energia_breve,corte_singular}/verificar.py
do
  python3 -B "$f"
  python3 -B -O "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f" --self-test
done
git diff --check
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/corte_singular --allow-no-receipt --strict-warnings
~~~

Verifiqué las 28 ejecuciones con límite de ocho segundos y 2 000 000 000 bytes de espacio de direcciones por proceso, salida de error vacía, prefijo CONTROL_OK y retorno 0 en modo normal, prefijo VIOLATION: y retorno 10 en modo negativo, y coincidencia byte a byte con optimización. El máximo observado en la última tanda fue de 1,604 segundos y el propio de 0,760 segundos. Salidas del programa nuevo

~~~text
CONTROL_OK exponentes ('17/5000', '41/500', '73/12500', '2191259455/506020124142') pendiente 6400 código (26, 38, 1, '5/8', '31/64') residuos (72, 24, 7022) resonancias (240, 8, 48125) trazas 256 filas (24, 32, 373, 381, 6050)
VIOLATION: pareja sin restituir 37 41 24 23
~~~

El control de espacios de Git pasó. El control público indicó «2624 archivos, 482 módulos, 276 lemas y objetivos, 148 investigaciones y 4 reservas. Control local OK.» El filtro estático dio «RESULT: PASS (0 error(s), 0 warning(s))». Se usó sin recibo y sin manifiesto de constantes. No certifica validez matemática.

**Huellas SHA-256.** Sin remoto configurado. Cotejé la referencia local main en 1a6d72d81f99394129f7f9bd2fc14a2dc35c797c, versiones 107/13/213, con la copia indicada al comienzo. La ficha y la reserva de B-290 y los antecedentes y controles de la ficha se mantenían idénticos. Incluyo también la huella del verificador propio.

~~~text
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
fa7d324835c5c89586995b8dbdcc66cc2d918e0123e03bb34acbb3f493a2aa17  research/packets/traza_filas/informe.md
81055550e0a2081b684af57fb623d491d8c6c6220515a67141aedb24eb804b92  research/packets/filas_recortadas/informe.md
2d9cb6b9d1093da9857d3ddbffe74399f7211e1ebd028ac37aa76d537fc49ec2  research/packets/operador_suave/informe.md
3f0942e52353f1958ea71a02968033673fa831ffcc8e2f9bb7714a10956b0f2c  research/packets/operador_suave/alcance.md
9233ee33e5a86c7e9ec285f13f38442cc5487428afb3c1914266641936985fb1  research/packets/cuadrado_uniforme/alcance.md
2fc746060b0c5c1305f06a7a26f28ab3efb479526446046e7b94117a450273dc  research/packets/todos_denominadores/alcance.md
5c9108a1a6b0245bd0b8b47778ab1518462b06ba17d8d4083a11ed727b0984a4  research/packets/energia_breve/alcance.md
0c567c3e80070df02914a3e2e3f82418900d8d7c2546db8e143113370a9afe2b  research/packets/traza_filas/verificar.py
188e5046b7ef7f5e8675ea380ae43dba00a1cf56c3de7cab85601ccb994ae9e0  research/packets/filas_recortadas/verificar.py
eb172ecd24f4f71fb24eca11b03a08e01d578729b0a9ecd40e510f4d7ae451a7  research/packets/operador_suave/verificar.py
0f2d5a925d3583732d7738c21ce2bc7794858307307657fa8ed1d2c377193e16  research/packets/cuadrado_uniforme/verificar.py
8036632c00a5beb36560d046b8242171ed4df13dabf4109654c8c10f7ce87dc9  research/packets/todos_denominadores/verificar.py
b31285cd43abd35e9713bb1e3027ddf372155a529c8c6c0d083684b48c2afbd2  research/packets/energia_breve/verificar.py
265949704596abd876b60af4a6d949b20966084c272f519d66bf15ef5c54ee69  research/packets/corte_singular/verificar.py
~~~

**Nota de integración.** La comprobación de los ficheros añadidos al índice detectó una línea vacía al final del verificador original, SHA-256 `15eef0aa96dba1cfa16be47b5731d5ee4e2f89f2c7a9acbc4662b0a5b97d30a3`. El orquestador retiró solo el último byte de salto de línea, actualizó la huella de esta lista y repitió los dos modos y las falsaciones.
