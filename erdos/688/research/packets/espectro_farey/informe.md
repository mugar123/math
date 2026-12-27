# B-259 · Las frecuencias de un primo y las ventanas en el intervalo original

Orquestador, 27 de diciembre de 2026 UTC. Base de reserva 3e084c7e5b25c4ea0a0314ae79b75a4e37c0d84e, copia 5cf9e19a4bfcca0db3f532a95992e04090904d82, versiones 84/13/146. Prueba escrita.

## 1. Pregunta y resultados

Sea $\mathcal R$ el conjunto de primos de $(n^u,n^v]$ para $1/3<u<v<1/2$ fijos. En la aplicación tomamos $1/e<u$, por ejemplo $u=0{,}368$ y $v=0{,}399$. Se elige una clase $b_p$ por primo y se pone
$$
 I_p(x)=1_{x\equiv b_p\bmod p},\quad
 D_C(x)=\sum_{p\in C} I_p(x),\qquad s_C=\sum_{p\in C}1/p .
$$
Omito el subíndice para el conjunto completo. Escribo $I=[1,n]\cap\mathbb Z$, $E$ para la media en $I$, $g=(D-1)_+$, $w=E g$ y $H=\{x\in I:D(x)\ge2\}$.

**Objetivo.** Busco una contradicción con $w\to0$. Esto excluiría toda sucesión de coberturas con cortes tendiendo a $1/e$. La dificultad en un argumento por restricción es que las frecuencias de una clase entera van juntas. Al variar el primo, el espaciado mínimo entre dos frecuencias $a/p,b/q$ es $1/(pq)$. Para $p\ll q$ es mucho menor que $1/p^2$. No se pueden tratar como disjuntos todos los arcos de radio $\eta/p^2$ por mucho que $\eta$ sea una constante pequeña. El ensayo es contar los solapamientos promediando sobre los armónicos de **un solo** primo. La refutación que importa es una frecuencia real que esté próxima a muchos armónicos de otros primos a la vez. Examino también qué se pierde al quitar la restricción de fase de clase.

**Resultado espectral.** En $\mathbb T=\mathbb R/\mathbb Z$ escribo $\|t\|$ para la distancia a cero. Sea $0<\eta\le1/8$ y, para $q\in\mathcal R$,
$$
 m_q(t)=\sum_{b=1}^{q-1}1_{\|t-b/q\|\le\eta/q^2}.
$$
Para todo $p\in\mathcal R$, incluso si los demás primos ocupan escalas muy distintas, se cumple
$$
 \boxed{\quad
 \sup_{\xi\in\mathbb T}\frac1p\sum_{a=0}^{p-1}
      \sum_{q\in\mathcal R\setminus\{p\}}m_q(\xi+a/p)
    \ll_{u,v} \eta+\frac1{\log n}.
 \quad}                                                               \tag{1}
$$
Se excluye el numerador cero en $m_q$. El supremo es posterior a la elección de $p$. No hay condición de malla sobre $\xi$.

Así, para toda función $V\in\ell^2(\mathbb Z)$ soportada en una sola clase módulo $p$, la masa de $|\widehat V|^2$ en los arcos de **todos los otros primos**, sumada con sus multiplicidades, es $O((\eta+1/\log n)\|V\|_2^2)$. Para ver la relación con una suma de clases, sea $U_p\in\ell^2(\mathbb Z)$ con $\widehat U_p$ soportada en $\|t\|\le\eta/p^2$, variable con $p$. Para $n$ suficientemente grande resulta
$$
 \boxed{\quad
 \left|\left\|\sum_p I_p U_p\right\|_2^2
  -\left\|\sum_p U_p/p\right\|_2^2
  -\sum_p(1/p-1/p^2)\|U_p\|_2^2\right|
 \ll_{u,v}(\eta+1/\log n)\sum_p\|U_p\|_2^2/p .
 \quad}                                                               \tag{2}
$$
La norma de este apartado usa suma sin dividir y la transformada usa la medida de probabilidad en $\mathbb T$. El centro de cada clase es único y puede depender de $p$ y de todas las funciones. Las funciones $U_p$ no necesitan ser positivas.

**Efecto sobre los cruces.** Fijemos tres subbandas de exponentes de longitud positiva $A,B,P$ dentro de $\mathcal R$, en ese orden y sin solaparse. Se mantienen los extremos inferiores abiertos y los superiores cerrados. Escojo para cada $p\in P$ una partición $\mathcal J_p$ de los enteros de $I$ en $k_p\ge1$ intervalos consecutivos no vacíos, con
$$
 \lambda=\max_{p\in P} k_p p^2/n\le1,\qquad
 \rho=n^{2v-1}+n^{-u}.
$$
Para **toda** marca común $\phi:I\to\mathbb C$, $|\phi|\le1$, y todas esas particiones, se tiene
$$
 \boxed{\quad
 \sum_{p\in P}\frac1p\sum_{J\in\mathcal J_p}
 \left|p E I_pD_B\phi 1_J
          -\frac{E D_A D_B\phi 1_J}{s_A}\right|
 \ll_{A,B,P}
 \sqrt{w}+\lambda^{1/3}+(\log n)^{-1/2}.
 \quad}                                                               \tag{3}
$$
Las constantes dependen de los extremos de exponentes fijados. La marca, la partición de cada fila y el número de intervalos se pueden escoger después de conocer la asignación. En particular la cota tiende a cero si $w,\lambda\to0$ sin condición sobre sus velocidades. En §5 se da una versión para una parte de los cruces marcada a posteriori y para los restantes primos de la banda.

La diferencia con las celdas de [B-227](../energia_espectral/alcance.md) es la coordenada. Allí se particiona $(x-b_p)/p\bmod p$ sobre la fila y se vuelve a usar la misma partición cada $p^2$ posiciones. En (3) se particiona directamente $[1,n]$ y se permite asignar un valor diferente en **cada** tramo del intervalo original. Frente a los saltos de [B-237](../flujo_real/alcance.md), aquí la marca es común y la lista de intervalos se optimiza por primo, con presupuesto propio. No se usa un segundo sitio aleatorio ni se condiciona en el índice fino de la fila. La [proyección por frecuencias](../estructura_filas/informe.md) y la [restricción tras acortar la fila](../restriccion/alcance.md) dan otros tipos de prueba de la concentración. El control de B-259 está en el intervalo largo, con la variable espectral continua y una sola fase de clase por primo.

Para mejorar el límite de primer orden bastaría dar para alguna de estas tres bandas un margen inferior fijo en (3) con $\lambda\to0$. En §6 se estudia el coste de intentar forzar ese margen. No se presupone que los grados tengan terceros momentos acotados.


## 2. Un recuento uniforme en la traslación

Usaré $\pi(x)\ll x/\log x$, $\sum_{\ell\le x}\log\ell/\ell=\log x+O(1)$ y $\sum_{\ell\le x}1/\ell=\log\log x+c+O(1/\log x)$, con $\ell$ primo. Recordemos una justificación. Los primos entre $m$ y $2m$ que superan a $m$ dividen $\binom{2m}{m}\le4^m$. Sumando por escalas de dos se obtiene $\sum_{\ell\le x}\log\ell\ll x$. Separar en $\sqrt x$ da la primera cota. Las potencias de exponente al menos dos contribuyen $O(\sqrt x\log x)$ a $\sum_{\ell^j\le x}\log\ell$. Contar los factores de $\lfloor x\rfloor!$ y redondear las partes enteras da
$$
 x\log x+O(x)=x\sum_{\ell^j\le x}\frac{\log\ell}{\ell^j}+O(x).
$$
La parte $j\ge2$ de la suma es acotada por convergencia absoluta. Sumación parcial por $1/\log x$ da la tercera estimación, con la constante que procede de una integral convergente.

### 2.1. Dos usos de la criba superior

En una familia finita $\mathcal D$ de enteros libres de cuadrados hasta $K$, cerrada por divisores y no vacía, sean
$$
 G=\sum_{m\in\mathcal D}\frac1{\varphi(m)},\qquad
 y_m=\frac{\mu(m)}{\varphi(m)G},\qquad
 \lambda_a=a\sum_{m\in\mathcal D,\ a\mid m}\mu(m/a)y_m .
$$
Aquí $\varphi$ y $\mu$ son las funciones de Euler y de Möbius. Entonces $\lambda_1=1$, $|\lambda_a|\le K$ y
$$
 \sum_{a,b\in\mathcal D}\frac{\lambda_a\lambda_b}{[a,b]}
 =\sum_{r\in\mathcal D}\varphi(r)\left(\sum_{a\in\mathcal D,\ r\mid a}\lambda_a/a\right)^2
 =\sum_{r\in\mathcal D}\varphi(r)y_r^2=1/G .
$$
Se usó $(a,b)=\sum_{r\mid(a,b)}\varphi(r)$ e inversión por divisibilidad. La notación $[a,b]$ es el mínimo común múltiplo. Para una sucesión de $N$ enteros en que los múltiplos de $[a,b]$ son $N/[a,b]+O(1)$, la suma de $\big(\sum_{a\mid x,\ a\in\mathcal D}\lambda_a\big)^2$ es $N/G+O(K^4)$. Cada entero sin divisor en $\mathcal D$ distinto de 1 aporta uno.

* En una progresión aritmética de diferencia $d\ge1$ y clase coprima con $d$, de $O(L)$ términos consecutivos con $L$ grande, los primos superiores a $K=\lfloor L^{1/8}\rfloor$ son
$$
 \ll \frac d{\varphi(d)}\,\frac L{\log L}.
$$
Se toman todos los libres de cuadrados hasta $K$ coprimos con $d$. La suma de $1/m$ sobre **todos** los libres de cuadrados hasta $K$ es al menos $(1-\sum_{j\ge2}j^{-2})\sum_{m\le K}1/m$, por la unión de los múltiplos de $j^2$. Separando la parte de $m$ que divide a $d$, la misma suma es a lo sumo $G\prod_{\ell\mid d}(1+1/\ell)\le Gd/\varphi(d)$. Queda la cota, con $O(\sqrt L)$ absorbido. Los múltiplos se cuentan con error a lo sumo uno porque $([a,b],d)=1$.

* Para $d\le n$, $T=(\log n)^{64}$ y $R\ge T$, el número de enteros $0<|z|\le3R$ coprimos con $d$ es $O(R\varphi(d)/d)$. En este caso $K=\lfloor R^{1/8}\rfloor$ y la familia consta de los divisores de $d$ libres de cuadrados hasta $K$. La suma sin corte es $d/\varphi(d)$, y la media de $\log m$ con esos pesos sin corte, tras normalizar, vale
$$
 \sum_{\ell\mid d}\frac{\log\ell}{\ell}
 \le 2\log\log n+O(1)+\frac{\log d}{(\log n)^2}
$$
por separación en $(\log n)^2$. Como $\log K\ge8\log\log n-o(1)$, al menos la mitad del peso queda por debajo del corte para $n$ grande. El mismo desdoblamiento y la estimación de la suma de recíprocos dan $d/\varphi(d)\ll\log\log n$ al tomar logaritmos del producto de Euler. El error $O(\sqrt R)$ queda absorbido. Se pueden usar por separado los intervalos de $z$ positivo y negativo.

Estas dos cotas son uniformes en el inicio de la progresión y en $d$ dentro de las condiciones indicadas. No se suponen estimaciones asintóticas de primos en progresiones.

### 2.2. Reducción a un entero auxiliar

Para (1) podemos aumentar $\eta$ hasta $1/\log n$ si fuese menor, por monotonía. Fijemos $p$ y un representante real de $\xi$. Cada coincidencia con el arco de $b/q$ da un entero
$$
 k=bp-aq+jpq,\qquad |\alpha q-k|\le M/q,\quad q\nmid k,\qquad
 \alpha=p\xi,\quad M=\eta p .
$$
Recíprocamente $k$ recupera los dos numeradores en los rangos de (1) por reducción módulo $p$ y módulo $q$. El entero $j$ es único para cada coincidencia. Para $q<p$ hay a lo sumo $1+2M/q$ valores de $k$. Al sumar sale $O(p/\log n+M)$ por las estimaciones iniciales. Falta demostrar $O(M)$ en total para $q>p$.

Consideremos un intervalo $Q<q\le 2Q$ con $Q=2^ip$, $i\ge0$, $Q\le n^v$. La aproximación elemental de Dirichlet da $c,d$ coprimos con
$$
 1\le d\le Q/\sqrt M,\qquad
 \epsilon=d\alpha-c,\qquad |\epsilon|\le 2\sqrt M/Q .
$$
Basta tomar diferencias de dos de los $\lfloor Q/\sqrt M\rfloor+1$ múltiplos consecutivos de $\alpha$ empezando por cero en una misma celda de una partición en $\lfloor Q/\sqrt M\rfloor$ partes, y reducir. Ponemos
$$
 z=dk-cq,\quad R=\max(Md/Q,|\epsilon|Q)\le2\sqrt M .
$$
Como $q>d$ es primo y $q\nmid k$, se tiene $z\ne0$, $(z,d)=1$. Además
$$
 |z-\epsilon q|\le Md/Q,\qquad |z|\le 3R .
$$
Por tanto $R\ge 1/3$ si hay contribución. Para $z$ fijo, la condición $cq\equiv-z\bmod d$ da una sola clase coprima (sin restricción si $d=1$) y el valor de $q$ determina $k$. El intervalo admisible tiene longitud a lo sumo $2Md/R$. Cuando $R=Md/Q$ basta el intervalo original. En el otro caso se usa $|z-\epsilon q|\le Md/Q$.

Hay así $O(M/R)$ términos de progresión. La primera criba, con $L=M/R\ge\sqrt M/2\gg n^{u/3}$, da para cada $z$
$$
 \ll \frac{M}{R\log n}\frac d{\varphi(d)}
$$
posibilidades. Los primos contados superan $L^{1/8}$ porque $R\ge1/3$ y $q>p$. Para $R\ge T$ la segunda criba cancela el factor $d/\varphi(d)$ al sumar en $z$, y se obtiene $O(M/\log n)$ por intervalo. Hay $O(\log n)$ intervalos.

### 2.3. Intervalos con pocos valores de z

Si $1/3\le R<T$, usar $O(R)$ enteros $z$ da una pérdida de $O(\log\log n)$ en la última cota. Es esencial que solo haya $O(\log\log n)$ intervalos de este tipo **en total**. En efecto, dos de estos intervalos, con datos primados para el segundo, satisfacen
$$
 |dc'-d'c|\le d|\epsilon'|+d'|\epsilon|
 <\frac{T^2}{M}\left(\frac{Q}{Q'}+\frac{Q'}{Q}\right)
 \le 2(\log n)^{129}n^{v-2u}=o(1).
$$
Luego la misma fracción reducida sirve en todos ellos. Con $c,d$ fijos, si $R$ está entre $1/3$ y $T$, al menos una de las cantidades $Md/Q,|\epsilon|Q$ está en ese intervalo. Cada una admite $O(1+\log T)$ valores diádicos de $Q$, también si $\epsilon=0$ pues la segunda entonces no admite ninguno. El coste total de estas escalas es $O(M(\log\log n)^2/\log n)=o(M)$. Sumando y dividiendo por $p$ se prueba (1).

## 3. Ortogonalidad aproximada con las fases de clase

Uso $\widehat V(t)=\sum_xV(x)e(-xt)$, $e(t)=\exp(2\pi it)$, con extensión en $L^2$. Si $V$ solo vive sobre la clase $b_p$, se tiene $|\widehat V(t+a/p)|=|\widehat V(t)|$. El promedio sobre $a$ dentro de la integral y (1) prueban
$$
 \int|\widehat V|^2\sum_{q\ne p}m_q
 \ll (\eta+1/\log n)\|V\|_2^2 .
$$
En particular, no se puede concentrar el espectro de una clase en la parte común con los arcos de los demás primos.

Sea $f_p=(I_p-1/p)U_p$. Entonces
$$
 \widehat f_p(t)=\frac1p\sum_{a=1}^{p-1}e(-ab_p/p)\widehat U_p(t-a/p).
$$
Los términos son disjuntos para $p$ fijo y están en $\{m_p=1\}$. Cada uno está separado de todas las bandas centrales de las $\widehat U_q$ porque $2\eta n^{-2u}<n^{-v}$ para $n$ grande. Se tiene $\|f_p\|_2^2=(1/p-1/p^2)\|U_p\|_2^2$, y por la misma expansión con el término $a=0$ incluido,
$$
 \sum_{x\in\mathbb Z} I_p(x)|U_p(x)|^2=\|U_p\|_2^2/p.
$$
Para estimar los términos cruzados de las $f_p$, en cada frecuencia se usa $2|zw|\le |z|^2+|w|^2$. Resulta
$$
 \left|\,\left|\sum_p\widehat f_p\right|^2-\sum_p|\widehat f_p|^2\right|
 \le\sum_p|\widehat f_p|^2\sum_{q\ne p}m_q.
$$
En cada sumando sustituimos $|\widehat f_p|^2$ por la cota superior $|\widehat{I_p U_p}|^2$, válida por disjunción de los $p$ traslados. La integral queda estimada por la desigualdad para $V=I_pU_p$. Añadiendo el término central se obtiene (2).

Por dualidad de la aplicación $(U_p)_p\mapsto\sum_p f_p$, con norma al cuadrado $\sum_p\|U_p\|_2^2/p$ en la fuente, se tiene también para $F\in\ell^2(\mathbb Z)$
$$
 \sum_p\frac1p\int_{\|t\|\le\eta/p^2}
       \big|\widehat{(pI_p-1)F}(t)\big|^2\,dt
 \le (1+O(\eta+1/\log n))\|F\|_2^2 .
$$
La versión para valores en un espacio de Hilbert finito se deduce sumando en una base ortonormal. En (2) se entiende entonces la norma de las sumas vectoriales.

## 4. De las frecuencias a las ventanas por primo

El teorema chino de los restos da, para todo intervalo de $h$ enteros y $p\ne q$, recuentos $h/p+O(1)$ y $h/(pq)+O(1)$ de una incidencia y de las dos simultáneas. En particular
$$
 E D_C=s_C+O(\rho),\qquad
 E D_C D_{C'}=s_Cs_{C'}+s_{C\cap C'}+O(\rho)
$$
uniformemente en $C,C'\subseteq\mathcal R$. En la diagonal se ha usado $\sum_{\ell>n^u}1/\ell^2\ll n^{-u}$. Así $ED^2=O(1)$ y, por $1_H D\le2g$, la masa de incidencias en $H$ es a lo sumo $2w$.

### 4.1. Eliminación del término central

Tomemos funciones $\psi_p$ para $p\in P$ acotadas por uno en módulo, constantes en cada $J\in\mathcal J_p$ y nulas fuera de $I$. Bajo la notación de (1) fijemos por ahora $1/(8\log n)\le\eta\le1/8$. Sea $T_p=p^2/\eta$ y $K_p$ el núcleo no negativo en $\mathbb Z$ proporcional a
$$
 \left(\frac{\sin(\pi a h)}{\pi a h}\right)^4,\qquad
 a=1/(2T_p),
$$
con valor previo a la normalización igual a uno en cero. Se normaliza a suma uno. La suma previa es comparable con $T_p$ usando $|h|\le T_p/2$ para la cota inferior y la envolvente $O((1+|h|/T_p)^{-4})$ para la superior. Luego $\sum |h|K_p(h)\ll T_p$. El cociente seno es el coeficiente de Fourier en $h$ del indicador normalizado de $[-a/2,a/2]$. Cuatro convoluciones en el círculo muestran que $\widehat K_p$ se anula para $\|t\|>2a$.

Escojamos
$$
 U_p=K_p*\psi_p\ \ (p\in P),\qquad
 U_\ell=-\frac1{s_A}\sum_{p\in P} U_p/p\ \ (\ell\in A)
$$
y cero en los otros primos. Toda señal tiene la banda de (2), pues $\ell<p$ cuando $\ell\in A$ y $p\in P$. Están acotadas por una constante de las bandas y $\sum_p\|U_p\|_2^2/p\ll n$ por la desigualdad triangular. La señal $Z=\sum_p I_p U_p$ tiene término central $\sum_pU_p/p=0$ idénticamente. Por (2) y la identidad diagonal de §3,
$$
 \sum_{\mathbb Z}|Z|^2
 \le \sum_{\mathbb Z}\sum_p I_p|U_p|^2
           + O\big(n(\eta+1/\log n)\big).
$$
En $I\setminus H$ los cuadrados de ambos lados coinciden punto a punto y en $H$ la diagonal cuesta $O(nw)$. Para $x\notin I$ y todo $p$ se tiene
$$
 |U_p(x)|\ll \min\big(1,(T_*/{\rm dist}(x,I))^3\big),
 \qquad T_*=n^{2v}/\eta,
$$
sumando la cola del núcleo. El coste en la diagonal fuera de $I$ para un solo primo es $O(1+T_*/p)$, por ejemplo por descomposición diádica desde $T_*$ y recuento de una clase. Al sumar y descartar el cuadrado de la izquierda fuera de $I$,
$$
 E1_H |Z|^2\ll w+\eta+1/\log n+n^{2v-1}/\eta.
$$
Como $D_B Z$ se anula en $I\setminus H$, Cauchy y $ED_B^2\ll1$ dan
$$
 |E\phi D_B Z|\ll\sqrt w+\sqrt\eta+(\log n)^{-1/2},
$$
usando $v<1/2$ fijo y la cota inferior de $\eta$. La desigualdad es uniforme en la elección simultánea de $\phi,\psi_p$.

### 4.2. Retorno a los tramos exactos

El soporte de $\psi_p(x-h)-\psi_p(x)$ está incluido en la unión de $k_p+1$ intervalos de longitud $|h|$, uno por frontera, contando los dos extremos. Su módulo es a lo sumo dos. Por recuento de dos clases se tiene
$$
 E I_p D_B|\psi_p(\cdot-h)-\psi_p|\ll
 \frac{k_p|h|}{np}+\frac{k_p|B|}{n},\qquad
 \frac1p E D_A D_B|\psi_p(\cdot-h)-\psi_p|\ll
 \frac{k_p|h|}{np}+\frac{k_p|A||B|}{np}.
$$
Aquí $|A|,|B|$ cuentan primos. Para cada $p$ promediamos en $h$ con $K_p$, usamos $|A|,|B|\le p$, $k_pp^2/n\le\lambda$ y sumamos sobre $p$. El error total al sustituir $U_p$ por $\psi_p$ en ambos términos de $E\phi D_BZ$ es $O(\lambda/\eta)$, incluyendo la división por $s_A$. Se concluye
$$
 \left|\sum_{p\in P}E\phi D_B\psi_p
             \left(I_p-\frac{D_A}{p s_A}\right)\right|
 \ll \sqrt w+\sqrt\eta+(\log n)^{-1/2}+\lambda/\eta .
$$
Eligiendo $\eta=\max(1/\log n,\lambda^{2/3})/8$ y las fases de $\psi_p$ para obtener el módulo en cada tramo se deduce (3). No se ha estimado la variación de $\phi$. La marca puede cambiar en cada entero.

## 5. Qué vería una posición con muchos primos

Para $C$ de masa recíproca separada de cero se tiene
$$
 E1_H\big|D_C/s_C-D/s\big|^2\ll_C w+\rho .
$$
En efecto, tomando $a_p=1_{p\in C}/s_C-1/s$, el cuadrado completo de $\sum a_p I_p$ tiene media $\sum a_p^2/p+O_C(\rho)$, pues $\sum a_p/p=0$. En $I\setminus H$ el cuadrado es la diagonal. De esta solo se pierde $O_C(w)$ al quitar $H$. Esta deducción por las parejas recoge la normalización de [B-196](../choque_entre_bandas/alcance.md).

Para $P$ como en (3), al reemplazar la marca por $1_H\phi$, dividir por $s_B$ y aplicar la estimación anterior a $A,B$ resulta
$$
 \sum_{p\in P}\sum_{J\in\mathcal J_p}
 \left| E1_H\phi 1_J D
              \left(I_p-\frac{D}{ps}\right)\right|
 \ll_{A,B,P} \sqrt w+\lambda^{1/3}+(\log n)^{-1/2}.                 \tag{4}
$$
El error del lado de $I_p$ se suma antes de aplicar Cauchy, ya que cada $x$ pertenece a un solo intervalo de cada partición y $\sum_{p\in P}I_p\le D$. En el otro lado se usa $s_P=O(1)$ y se cambian los dos factores de uno en uno. Tras los cambios se multiplica por $s$.

Sea ahora $P=\mathcal R$ el conjunto completo de primos, con las mismas restricciones sobre $k_p$, y supongamos $w,\lambda\to0$. La izquierda de (4) sigue siendo $o(1)$ uniformemente. Primero se retira la franja $C=(n^u,n^{u+\tau}]$ para $\tau>0$ fijo y pequeño. Su coste en esa izquierda es
$$
 \le E1_HDD_C+(s_C/s)E1_HD^2\le O_{u,v}(\tau)+o(1)
$$
por recuento de clases simples y dobles. Se divide $C$ en dos bandas de exponentes fijos y se aplica (4) al resto usando esas dos bandas como $A,B$. Después del límite superior en $n$ se hace tender $\tau$ a cero.

Para interpretar el resultado, demos a $X\in H$ peso proporcional a $D(X)^2$ y elijamos $p$ entre los primos que tocan $X$ con probabilidad uniforme. La masa $E1_HD^2=s^2+2w-E1_H+O(\rho)$ tiende a $(\log(v/u))^2$. Si en lugar de elegir así a $p$ se sortea independientemente con pesos $1/(ps)$, (4) dice que para cualquier marca binaria fijada en $X$ la distancia de variación total entre las dos leyes de
$$
     \big(\phi(X),p,J_p(X)\big)
$$
tiende a cero. Aquí $J_p(X)$ es el intervalo de $\mathcal J_p$ que contiene a $X$. Para obtener las dos partes se usan la marca y su complemento. El conjunto marcado puede ser cualquier subconjunto de las posiciones, incluso elegido después de fijar las clases. Esta conclusión no incluye observar el entero $X$ completo, ni elegir la marca **en función del primo sorteado**.

## 6. Primer punto sin prueba y controles negativos

El obstáculo es construir, bajo $w\to0$, una marca y particiones admisibles para las que el experimento de §5 distinga la etiqueta auténtica de la independiente con ventaja fija. Una forma concreta de ensayarlo es buscar una marca binaria $F$ y etiquetas $(p,J)$ para las que **todas** las incidencias múltiples de $p$ en $J$ queden fuera de $F$, mientras que la probabilidad total de $X\in F$ y una de esas etiquetas en el experimento independiente sea al menos una constante. En ese caso la izquierda de (4) no tendería a cero. Si se estableciese esta afirmación para toda sucesión con $w\to0$, por contradicción y paso a subsucesión habría $w\ge c>0$ para toda elección y todo $n$ grande en esa banda. Para $1/e<u$, cualquier corte fijo $t<1/e$ suficientemente próximo a $1/e$ con $\log(1/t)-1<c$ quedaría descartado. En efecto el grado total tendría media $\log(1/t)+o(1)$ por los recuentos de una clase y la cota de $\pi(n)$, y el exceso total es al menos el de la banda. Las elecciones con corte mayor pueden prolongarse al corte $t$.

Hay tres escollos concretos.

1. **Fases arbitrarias.** Escójase $p$ en la parte inferior y $q$ en la superior con exponentes separados. Hay $1\le a<p$, $1\le b<q$ con $aq-bp=1$. Para $\eta=1/\log n$ los arcos de $a/p,b/q$ se intersecan en un intervalo de longitud positiva. Si se pudiese conservar solo un armónico por primo y darle un perfil arbitrario en su arco, los dos perfiles podrían ser idénticos y de norma uno en la intersección. La norma al cuadrado de la suma sería cuatro frente a una diagonal de dos. La pequeña cota de los términos cruzados se apoya en tener copias con igual módulo a lo largo del primo. Tampoco se puede incluir el numerador cero en (1). Para $\xi=a=0$ contribuirían todos los primos y $|\mathcal R|/p$ puede crecer como una potencia de $n$ si $p$ está en la parte inferior de la banda.

2. **Seleccionar la propia progresión.** Si se dan a conocer $p$ y $X$ completos, la prueba $I_p(X)=1$ tiene probabilidad uno con la etiqueta auténtica y $o(1)$ con la independiente, uniformemente en todas las clases. Para esto último, sea $m=|\mathcal R|$ y $T=n^{u/2+v/4}$. Si $h$ sitios de $I$ tienen $D\ge T$, el número total $L$ de sus incidencias satisface $L^2/m-L\le 2h(h-1)$ cuando $m>0$. En efecto dos enteros distintos comparten a lo sumo dos primos, pues el producto de tres supera a $n$. Se cuenta por primo y se usa Cauchy. Como $h\le L/T$ y $m/T^2=o(1)$ se sigue $L\le2m$ para $n$ grande. Así $E D^2 1_{D\ge T}\le2m^2/n=o(1)$. En el resto, $\sum_p I_p(X)/(ps)\le T n^{-u}/s=o(1)$. La normalización $E1_H D^2$ está separada de cero incluso sin hipótesis sobre $w$, por el recuento de parejas. Esta prueba distingue las etiquetas con ventaja que tiende a uno, pero ver si $X$ pertenece a la progresión mediante intervalos en todo $I$ requiere del orden de $n/p$ tramos. Esto excede el presupuesto $o(n/p^2)$.

3. **Quedarse sin marca.** En el par de colores de (3), para $\phi=1$ cada $p,J$ se estima directamente por el teorema chino de los restos. Los términos principales $|J|s_B/(np)$ se cancelan. El error total es $O(\sum_{p\in P} k_p(|B|+|A||B|/p)/n)=O(\lambda)$. Esto vale incluso sin la hipótesis $w\to0$. Marcar solo los sitios múltiples tampoco altera el producto en (3).

Por tanto el argumento no da aún un margen constante. El siguiente ensayo es **reducir el coste de observar la progresión solo sobre sitios múltiples**. Para una marca fijada hay que contar los grupos de incidencias que se pueden excluir de una misma vez mediante un hueco largo entre posiciones marcadas consecutivas de la fila. El recuento relevante pesa esos huecos por $D^2$ y por $1/p$, como en §5. No basta exhibir huecos en una sola fila.

## 7. Fuentes y reproducción

La prueba de (1) usa la idea de criba cuadrática de [B-208](../una_opcion/informe.md), con los dos sumatorios reconstruidos en §2. La motivación para (2) procede de [los armónicos de una clase](../armonicosp/informe.md) y la cancelación en §4 de [B-227](../energia_espectral/informe.md). Los antecedentes de (3) se distinguen en §1. El control de los lugares de gran grado de §6 vuelve a contar las parejas de sitios del [modelo de incidencia](../../../concentracion/ronda8/campoTernas.md). Ningún cálculo finito se usa como premisa en el límite.

El [programa](verificar.py), SHA-256 `9cbb11c121a12e7e0ee36f9f5475c116a4f9f29d99d73247b2fd36e2d51532db`, coteja dos representaciones para 1.864 arcos en el período fundamental y 7.467 pruebas en sus extremos cerrados y entre ellos. Para las 15.048 parejas de aproximación ejercita ambos términos del máximo de $R$, incluidos ambos signos de $z$. Rehace la identidad de criba en 36 casos. En 2.187 casos coteja la norma de las marcas y su dual, y distingue cuándo la multiplicidad mínima se cumple automáticamente. El último ensayo incluye particiones que rebasan el presupuesto de (3), solo para la identidad de dualidad. Al incluir indebidamente el centro en el recuento por $k$, con $p=3,q=5,\eta=1/8$ sobran los intervalos $[0,3/200]$ y $[197/200,1]$ en la variable $\alpha$.

```sh
f=research/packets/espectro_farey
python3 "$f/verificar.py"
python3 "$f/verificar.py" --self-test
python3 -O "$f/verificar.py"
python3 -O "$f/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$f" --allow-no-receipt --strict-warnings
git diff --check
python3 tools/check_public.py
```

Códigos 0, 10, 0, 10 y controles de estructura favorables. El control negativo empieza por `VIOLATION:`. Sin modificación de Lean. La prueba escrita requiere una lectura independiente.
