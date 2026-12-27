# B-275 · Fases coherentes en tramos más cortos que el producto de dos primos

Orquestador, 27 de diciembre de 2026 UTC, lote 137. Base `3a65bf05abb743224acc168ec533bdb18c73ccb7`, copia `174ae6abacddb877d7142f188890aa69c1f349da`, estado 94/13/177. Prueba escrita de autor.

**Pregunta.** En B-273 §6.3 se piden energías cerca de las fracciones con denominador primo. ¿Qué debe ocurrir en los centros exactos y al pasar de un tramo a otro si la pérdida tiende a cero? El primer ensayo exige una sola fase de traslación por primo, mientras permite cambiar las ventanas después de ver la señal. La falsación usa grupos de primos activos por turnos y comprueba la diferencia entre promediar el cuadrado y cuadrar el promedio.

**Resultado.** En una banda con extremo superior $v$, el exponente
$$
                       a_0=\frac{8v-1}{3}<2v                            \tag{1}
$$
sirve como umbral abierto para el nuevo ensayo. Por ejemplo, con $u=0{,}368$, $v=0{,}370$, se puede trabajar a longitud $n^{0{,}66}$, aunque el producto de **cualesquiera** dos primos de la banda excede $n^{0{,}736}$. Para esa elección $a_0=49/75$. La base es una estimación incondicional del cuarto momento de una matriz de cruces. Permite conservar las fases de los centros en tramos cortos, escoger distintas particiones por primo y usar marcas comunes arbitrarias. En el régimen de pérdida pequeña se obtiene incluso convergencia cuadrática de medias locales para la señal de los cruces de otra franja. Esto impone condiciones adicionales a una posible casi cobertura. **No se ha excluido su cumplimiento simultáneo.** La cota límite sigue en $1/e$.

## 1. Qué cantidades hay que comparar

Fijo $1/e<u<v<1/2$, $\mathcal P=\{p\ \text{primo}:n^u<p\le n^v\}$ y $s=\sum_{p\in\mathcal P}1/p\to s_0=\log(v/u)>0$. Se utiliza la fórmula de Mertens para primos. Las constantes pueden depender de los extremos y de las separaciones fijas entre exponentes. En $I=[1,n]\cap\mathbb Z$ escribo $E=n^{-1}\sum_{x\in I}$ y expreso las normas respecto de $E$ salvo indicación contraria. Las señales externas a $I$ se prolongan por cero. En las cuentas de cruces sin restricción explícita uso las clases periódicas en todos los enteros. Escribo $e(t)=\exp(2\pi i t)$.

Para cada $p$ y cada residuo $a$ sean $X_{p,a}(x)=1_{x\equiv a\bmod p}$. Una asignación fija elige $a_p$ por primo y abrevia $X_p=X_{p,a_p}$, $D=\sum_p X_p$, $H=\{D\ge2\}\cap I$, $w=E(D-1)_+$. Por el teorema chino de los restos,
$$
 ED=s+O(n^{v-1}),\qquad ED(D-1)=s^2+O(\rho),\qquad
                  \rho=n^{-u}+n^{2v-1}.                                \tag{2}
$$
Se usan parejas ordenadas. Por ejemplo $\sum_p1/p^2\le s n^{-u}$, hay a lo sumo $n^{2v}$ redondeos y $ED^2\ll1$.

Sea $g\ge0$, $Eg^2=1$, $m=Eg$. Para un intervalo $J\subseteq I$ pongo
$$
\begin{split}
 R_{p,a}(g,J)
  &=\sum_{j=0}^{p-1} e(-ja/p) E1_J g(x)e(jx/p)
    =p E1_J g X_{p,a},\\
 \mathcal M(g)&=\sum_{p\in\mathcal P}\frac1p\max_a R_{p,a}(g,I).
\end{split}                                                            \tag{3}
$$
La segunda igualdad es ortogonalidad. Los coeficientes son los centros exactos, con las fases de un mismo residuo. Se incluye el término $j=0$, de masa total $sm$ en $\mathcal M$.

**Equivalencia básica.** Para cualesquiera $g$,
$$
       \mathcal M(g)\le m+s+O(\rho).
$$
A lo largo de una sucesión, la existencia de clases con $w\to0$ equivale a la de señales con $m\to0$, $\mathcal M(g)\to s_0$. Se puede exigir soporte de densidad tendente a cero en esta última existencia. Es la equivalencia de [B-266, §1](../operador_filas/alcance.md), aquí escrita con las fases completas. Su utilidad aquí es que cualquier prueba de déficit puede trabajar con la señal y que las pruebas que siguen son uniformes para todos los maximizadores por primo.

En efecto, para una elección que maximiza (3), $\mathcal M=EgD$. Se tiene $0\le D-\sqrt{D(D-1)}\le1$ incluso en $D=0$. La cota superior se sigue de Cauchy. Si
$$
             d=m+(s-\mathcal M(g))_++\rho ,
$$
al desarrollar el cuadrado resulta
$$
 \|\sqrt{D(D-1)}-s g\|_2^2\ll d,\qquad
           w\le E\sqrt{D(D-1)}\ll\sqrt d.                              \tag{4}
$$
Recíprocamente, para clases con $w\to0$, $g=\sqrt{D(D-1)/ED(D-1)}$ tiene soporte en $H$, $|H|\le nw$, y $EgD\ge\sqrt{ED(D-1)}=s+o(1)$. Estas dos implicaciones se aplican también a subsucesiones.

**Interés para el #688.** Si en una banda se descarta la sucesión del párrafo anterior se obtiene un mínimo $w\ge c>0$ para todo $n$ suficientemente grande. Es monótono al agregar clases. Para $t<1/e$ suficientemente próximo a $1/e$, $-\log t<1+c$. Las incidencias de todos los primos $n^t<p\le n$ suman como máximo $(-\log t+o(1))n$, contando los redondeos mediante $\pi(n)=o(n)$. Tras descontar $cn$ no alcanzan $n$. Así $\limsup\varepsilon_n\le t$. También bastaría descartar las señales que cumplen las conclusiones de §§3–5 cuando las clases son las dadas por una sucesión con $w\to0$.

## 2. Un cuarto momento con cuatro denominadores

Fijo $a_0<a<2v$. Sea $L=\lfloor n^a\rfloor$. Pongo $W_L(t)=(L-|t|)_+/L^2$ en los enteros y $K=W_L^{*k}$, la convolución $k$ veces consigo misma para un entero fijo suficientemente grande. Así $K$ es simétrica, no negativa, de suma uno, soporte en $[-kL,kL]$ y máximo $\le1/L$. Escribo $\overline E=n^{-1}\sum_{t\in\mathcal I}$, $\mathcal I=[1-kL,n+kL]\cap\mathbb Z$. En particular $\overline E 1=1+O(L/n)$. La convolución no lleva ningún divisor adicional.

Para una asignación arbitraria, no necesariamente de pérdida pequeña, defino la matriz real simétrica $B(t)$ indexada por los primos con diagonal cero y
$$
 Z_{pq}(t)=pq[K*(X_pX_q)]\,(t)-1,\qquad
                   B_{pq}(t)=\frac{Z_{pq}(t)}{\sqrt{pq}}\quad(p\ne q). \tag{5}
$$
El operador matricial usa la norma euclídea de conteo. Hay una constante $c>0$ tal que, uniformemente en todas las clases,
$$
 \boxed{\quad \overline E\,\mathrm{tr}\, B(t)^4\ll n^{-c},
       \qquad \overline E\,\|B(t)\|_{\rm op}^j\ll n^{-cj/4}
                       \quad(1\le j\le4).\quad}                        \tag{6}
$$
La segunda estimación se deduce de la primera por el teorema espectral y Hölder. No se toma el máximo sobre las clases **dentro** de la media en $t$.

### 2.1. Recorte en frecuencias

Escojo $\gamma$ con $2v-a<\gamma<(1-2v)/3$. Entonces $4\gamma<u$ porque $11/e>4$, y $3\gamma+2v<1$. Escribo $X=\lfloor n^\gamma\rfloor$. Si $z_{pq}$ es la clase común de $p,q$ módulo $pq$, la expansión exacta de (5) es
$$
 Z_{pq}(t)=\sum_{0<|h|\le(pq-1)/2}
   F_L(h/(pq))^k e\big(h(t-z_{pq})/(pq)\big),\quad
 F_L(\theta)=\left|L^{-1}\sum_{j=0}^{L-1}e(j\theta)\right|^2.            \tag{7}
$$
Solo aparecen primos impares para $n$ grande. El factor está entre cero y uno y $F_L(h/(pq))\le (pq/(2L|h|))^2$. Se elige $k$ para que $2k(\gamma-2v+a)>20$. La suma de los términos con $|h|>X$ es $O(n^{-12})$, aun contando $n^{2v}$ términos. En el producto de cuatro entradas $Z$ se puede recortar cada una con coste $O(n^{-8})$, usando $|Z|\le 1+n^{2v}$ y el mismo orden para las recortadas. El peso total de la traza al desarrollar es $\le s^4$.

### 2.2. Ciclos repetidos y ciclos con cuatro primos distintos

En la traza recorro $p,q,r,l,p$ en ese orden. No hay vecinos iguales. Si $p=r$ o $q=l$, el peso $1/(pqrl)$ sumado es $O(n^{-u})$ por (2). Las cuatro sumas recortadas cuestan juntas $O(X^4)$ por ciclo, y la contribución es $O(X^4n^{-u})$.

En el resto tengo cuatro primos distintos y cuatro enteros $0<|h_i|\le X$. La frecuencia de $t$ en el producto de (7) es
$$
 \theta=\frac{h_1}{pq}+\frac{h_2}{qr}+\frac{h_3}{rl}+\frac{h_4}{lp}
   =\frac{r(h_1l+h_4 q)+p(h_2l+h_3q)}{pqrl}.                          \tag{8}
$$
Su valor absoluto es $\le4X n^{-2u}<1/2$. Los factores de fase constantes de (7) desaparecen al tomar el módulo. Agrupo $p,q,r,l$ en intervalos diádicos $(P,2P],(Q,2Q],(R,2R],(S,2S]$. Es válido cortar los extremos a la banda de primos. Por la suma geométrica, la media temporal del exponencial está acotada, salvo constante, por
$$
            \min\left(1,\frac{P Q R S/n}{|b+p z|}\right),
   \qquad z=h_2l+h_3 q,\qquad b=r(h_1 l+h_4 q),
$$
con valor uno si se anula el denominador. Se tiene $z\ne0$, pues $l,q$ son primos distintos mayores que $X$. Con $q,r,l$ fijos sumo en $p$ con peso $1/p$, mayorando por todos los enteros del intervalo. Salvo un entero más próximo a $-b/z$, el $j$-ésimo más próximo está a distancia $\gg j$ al numerar los restantes desde uno. Obtengo a lo sumo
$$
                  O\left(\frac1P+\frac{Q R S\log n}{n|z|}\right).     \tag{9}
$$

Para terminar, con $g_0=(|h_2|,|h_3|)$, $c_i=h_i/g_0$, cada valor no nulo $z/g_0=c_2 l+c_3 q$ tiene a lo sumo
$$
              1+\min(Q/|c_2|,S/|c_3|)
$$
representaciones enteras en el rectángulo. En efecto las diferencias avanzan por múltiplos de $(c_2,-c_3)$ en $(q,l)$. Como $X<\min(Q,S)$ eventualmente, el uno se absorbe. Sumo los recíprocos de los enteros no nulos hasta $4Xn^v$ y vuelvo a dividir por $g_0$. Resulta
$$
 \sum_{q,l}\frac1{ql |h_2l+h_3 q|}
        \ll\frac{\log n}{\max(S|h_2|,Q|h_3|)} .                       \tag{10}
$$
En esta suma solo se incluyen los pares originales con $z\ne0$. El recuento por todos los enteros se usa solo para valores no nulos.

En (9) sumo con los otros tres pesos. Uso $QRS/\max(S|h_2|,Q|h_3|)\le n^{2v}/\max(|h_2|,|h_3|)$. La suma de los recíprocos de este último máximo sobre $h_2,h_3$ cuesta $O(X)$ por coronas de radio entero. Quedan $O(X^2)$ elecciones para los otros dos. Incluidos los bloques y las repeticiones, el resultado es
$$
 \overline E\,\mathrm{tr}\,B^4
      \ll (\log n)^6\big(X^4 n^{-u}+ X^3 n^{2v-1}\big)+n^{-8}.
$$
Las dos desigualdades estrictas sobre $\gamma$ dan (6). El argumento no pide que un tramo de longitud $L$ contenga siquiera una intersección de cada pareja. El término $X^3 n^{2v-1}$ es el que impide seguir acortando con esta estimación.

## 3. Particiones escogidas tras conocer las clases

Sea $a<\alpha<1$. Para cada primo se permite una partición $\mathcal J_p$ de $I$ en a lo sumo $n^{1-\alpha}$ intervalos enteros no vacíos. No hace falta una longitud mínima de cada uno. Se admite también un factor fijo en ese presupuesto ajustando las constantes. Como se puede intercalar $a$ libremente entre $a_0$ y $\min(2v,\alpha)$, esto cubre todo $\alpha>a_0$ menor que uno. En lo sucesivo $\eta>0$ puede disminuir de una fórmula a otra y solo depende de los exponentes fijados.

### 3.1. De la media móvil a los intervalos elegidos

Sean $c_p(x),d_p(x)$ complejos de módulo a lo sumo uno, cada uno constante en su partición y cero fuera de $I$. Pueden utilizar particiones diferentes. Para
$$
 A(x)=\sum_{p\ne q}c_p(x)\overline{d_q(x)}X_p(x)X_q(x),\qquad
 A_0(t)=\sum_{p\ne q}\frac{c_p(t)\overline{d_q(t)}}{pq}
$$
afirmo que
$$
              \overline E\, |K*A(t)-A_0(t)|\ll n^{-\eta}.             \tag{11}
$$
Si dentro de la convolución se congelan los coeficientes en $t$, la diferencia respecto de $A_0$ es una forma bilineal de (5) con vectores de componentes $c_p(t)/\sqrt p$, $d_q(t)/\sqrt q$, de norma a lo sumo $\sqrt s$. Esto cuesta $\ll n^{-c/4}$ en media.

Para cada $p$ sea $b_p(t)$ uno si a distancia $\le kL+1$ de $t$ hay algún extremo de sus dos particiones, incluidos los extremos externos, y cero en otro caso. Se tiene $\overline E b_p\ll L n^{-\alpha}$. Al congelar el coste absoluto por pareja está acotado por
$$
            2(b_p(t)+b_q(t))[K*(X_pX_q)]\,(t).
$$
La suma de los términos con $b_p(t)$ se controla aplicando otra vez (6), ahora a las familias $b_p(t)$ y $1$. El principal es $\le s\sum_p b_p(t)/p$, de media $O(L n^{-\alpha})$. El de $b_q$ se trata intercambiando los índices. Esto prueba (11). Es importante estimar la masa de los cruces en los bordes, pues allí no se dispone de un redondeo pequeño por pareja.

Sumar (11) conserva la suma de $A$ porque su soporte está en $I$. En particular,
$$
        E\sum_{p\ne q}c_p\overline{d_q}(X_pX_q-1/(pq))\ll n^{-\eta}    \tag{12}
$$
en módulo. Se puede centrar $c_p$ restando $\bar c(x)=s^{-1}\sum_j c_j(x)/j$ en **todos** los primos, y lo mismo para $d_p$. Para justificarlo, en el coste de congelación de $c_p-\bar c$ se reemplaza $2b_p(t)$ por $2b_p(t)+2s^{-1}\sum_j b_j(t)/j$. Este último promedio es acotado y de media $O(Ln^{-\alpha})$, y la estimación anterior con ambas familias iguales a uno da el mismo coste. La forma congelada admite vectores de norma duplicada. Este paso evita exigir que la partición común de todas las filas tenga pocos extremos.

### 3.2. Una envolvente para cualquier señal no negativa

Para $g$ como en (3), defino $\Gamma(t)=\sqrt{[K*g^2]\,(t)}$, de modo que $\overline E\Gamma^2=1$. Entonces
$$
 \boxed{\quad\sum_p\frac1p\max_a\sum_{J\in\mathcal J_p}
          ( R_{p,a}(g,J)-E1_J\Gamma)_+
                     \le m+O(n^{-\eta}).\quad}                        \tag{13}
$$
No supongo pérdida pequeña, una cota para las transformadas de $g^2$, ni información del soporte. Las particiones pueden escogerse junto con las clases. **La misma clase se usa en todos los sumandos de una fila.**

Elijo una clase por primo que maximice su expresión y pongo $c_p(x)=1$ en los tramos con diferencia positiva para esa clase y cero en el resto. Sea $Y=\sum_p c_pX_p$, $\mu=\sum_p c_p/p$. El miembro izquierdo es $EgY-E\Gamma\mu$. Por (11) y $\sum_p1/p^2\ll n^{-u}$,
$$
          \overline E\,|K*[Y(Y-1)]-\mu^2|\ll n^{-\eta}.
$$
Aquí $Y$ es entero y no negativo. Por tanto $Y\le1+\sqrt{Y(Y-1)}$. Tras promediar y aplicar Cauchy con los pesos locales $K(t-x)$,
$$
 EgY\le m+\overline E\,\Gamma(t)\sqrt{[K*(Y(Y-1))]\,(t)}
       \le m+E\Gamma\mu+O(n^{-\eta/2}).
$$
Se usó $(\sqrt b-\sqrt c)^2\le |b-c|$ y que $\mu$ se anula fuera de $I$. Renombrar el exponente prueba (13).

Si se desea quitar el suavizado en (13), la condición de [B-273, (6)](../energia_breve/informe.md) con
$\Delta=\sup_{\theta\in\mathbb T}|E(g^2-1)e(\theta x)|$
permite
$$
          E|\Gamma-1|\ll \Delta\sqrt{n/L}+L/n.                         \tag{14}
$$
En efecto Parseval en $\mathbb Z$ acota $\overline E|K*(g^2-1_I)|^2$ por $n\Delta^2\sum_x K(x)^2\le n\Delta^2/L$. En $I$ se usa $|\Gamma-1|\le|\Gamma^2-1|$ y $K*1_I$ difiere de uno solo en los dos extremos de longitud $kL$. Aunque $\Delta$ carezca de precisión, hay otra forma de retirar $\Gamma$ en el caso de interés.

### 3.3. Si la masa alcanza el umbral

Para $d$ de (4) se tiene
$$
 \begin{split}
 \overline E(\Gamma-1_I)^2
    &\ll d+n^{-\eta},\\
 \sum_p\frac1p\sum_{J\in\mathcal J_p}
             \left|R_{p,a_p}(g,J)-|J|/n\right|
    &\ll \sqrt d+n^{-\eta},                                           \tag{15}
 \end{split}
$$
donde $a_p$ es cualquier elección maximizadora de **(3)** para todo $I$. En efecto (13) da $\mathcal M\le sE\Gamma +m+O(n^{-\eta})$. Como $\overline E(\Gamma-1_I)^2=2-2E\Gamma$, esto prueba la primera fórmula. Sustituyo $\Gamma$ por uno en (13) a coste $s E|\Gamma-1|$. Para las clases escogidas la suma de las diferencias con signo es $\mathcal M-s$. La identidad $|y|=2y_+-y$ termina la prueba. Si se trabaja con clases ya dadas, basta sustituir $\mathcal M$ por $EgD$ en $d$, pues solo se necesita esa cota inferior.

**Marcas comunes.** Aun después de escoger una función compleja arbitraria $|\phi(x)|\le1$,
$$
 \sum_p\frac1p\sum_{J\in\mathcal J_p}
      |R_{p,a_p}(g\phi,J)-E1_J g^2\phi|
                        \ll d^{1/4}+n^{-\eta}.                         \tag{16}
$$
Aquí se extiende linealmente (3) a señales complejas. Para verlo tomo $c_p$ constante por tramo de modo que al multiplicar por él cada diferencia quede igual a su módulo. Con $\bar c$ del §3.1, en $H$ se tiene
$$
 E1_H\left|\sum_p (c_p-\bar c) X_p\right|^2
                         \le 8w+O(n^{-\eta}).
$$
La diagonal cuesta $4E1_HD\le8w$. En los términos restantes la restricción a $H$ es redundante. Por (12) en su versión centrada el principal es $-E\sum_p |c_p-\bar c|^2/p^2\le0$. Al multiplicar por $g\phi$ el error en $H$ es $O(\sqrt w+n^{-\eta/2})$ por Cauchy. Fuera de $H$ la suma centrada vale a lo sumo dos en módulo y cuesta $2m$. Finalmente se debe acotar $E g\phi\bar c (D-sg)$. En $H$ se usa (4) y que $0\le D-\sqrt{D(D-1)}\le1$ para obtener $O(\sqrt d+m)$. Fuera de $H$, $Eg1_{I\setminus H}D\le m$ y $E1_{I\setminus H} g^2\ll d$ por (4). Esto da (16).

En (16) se puede dejar que cada fila escoja, en vez de un intervalo a la vez, una fase distinta de módulo uno en cada pieza de su partición. Basta aplicar el triángulo. No se permite escoger una función distinta $\phi$ por primo. Frente a [B-259, (3)](../espectro_farey/informe.md), el presupuesto de piezas puede superar $n/p^2$ por una potencia. Para $v=0{,}370$ y $u=0{,}368$ el presupuesto $n^{0{,}34}$ sirve simultáneamente para todas las filas, donde antes se necesitaba $o(n/p^2)\le o(n^{0{,}264})$.

## 4. Convergencia en media cuadrática con una sola señal de otra banda

Distingo $B$ y $A$, subfamilias disjuntas de $\mathcal P$ con $s_A,s_B$ separadas de cero, $s_F=\sum_{p\in F}1/p$, $D_F=\sum_{p\in F}X_p$. Las letras de familia se distinguen de la matriz $B(t)$ por el argumento temporal. Uso la señal concreta de B-273
$$
     b=\sqrt{E D_B(D_B-1)}=s_B+O(\rho),\qquad
                        G=\sqrt{D_B(D_B-1)}/b
$$
en $I$, cero fuera. Su elección solo consulta $B$. Pongo
$$
 R_{p,z}(t;G)=p[K*(G X_{p,z})]\,(t)
     =\sum_{j=0}^{p-1} e(-jz/p)
                     \sum_x K(t-x)G(x)e(jx/p).
$$
La segunda expresión usa los centros exactos móviles. Se cumplen
$$
\begin{split}
 \sum_{p\in A}\frac1p\max_{z\bmod p}
         \overline E\big(R_{p,z}(t;G)-1\big)_+^2 &\ll n^{-\eta},        \tag{17}\\
 \sum_{p\in A}\frac1p
         \overline E\big|R_{p,a_p}(t;G)-1\big|^2 &\ll w+n^{-\eta}.     \tag{18}
\end{split}
$$
La primera es incondicional. La segunda usa las clases que definen $w$ y se puede emplear la pérdida de solo $A\cup B$. No se pone el máximo en $z$ dentro de $\overline E$.

Para (17) escojo los máximos en $A$ y aplico la matriz (5) con esas clases en $A$ y las de partida en $B$. Defino $V_p(t)=p[K*(X_{p,z}D_B)]\,(t)$ usando las clases periódicas en todos los enteros. Entonces
$$
 \sum_{p\in A}\frac{|V_p(t)-s_B|^2}{p}
   =\sum_{p\in A}\left|\sum_{q\in B}B_{pq}(t)\frac1{\sqrt q}\right|^2
   \le s_B\|B(t)\|_{\rm op}^2.                                         \tag{19}
$$
Por positividad $b R_{p,z}\le V_p$ aun en los bordes. Se concluye por (6). Para (18) puedo usar (19) con las clases originales. La cota cuadrática superior
$$
 \sum_{p\in A}\frac1p\overline E R_{p,a_p}^2\le s_A+O(n^{-\eta})
$$
se sigue de (19), $b=s_B+O(\rho)$, $\overline E1=1+O(L/n)$ y Cauchy. En cambio la primera potencia tiene media
$$
 \sum_{p\in A}\frac1p\overline E R_{p,a_p}
     =EG D_A\ge b^{-1}\big(E D_A D_B-E1_{\{D_B\ge1\}}D_A\big)
     \ge s_A-O(w+\rho).
$$
Se contó por parejas entre $A,B$ y se usó $E1_HD\le 2w$. Desarrollar el cuadrado da (18).

**Versión interna.** Con todas las clases, $g_0=(D-1)_+/s$ en $I$ tiene $Eg_0=w/s$ y $Eg_0^2=1-w/s^2+O(\rho)$. Para todas las asignaciones,
$$
             \sum_p\frac1p\overline E |R_{p,a_p}(t;g_0)-1|^2
                           \ll n^{-\eta}.                              \tag{20}
$$
Al no recortar en los extremos se usa $s g_0 X_p=X_p\sum_{q\ne p}X_q$. La fórmula (19) con todos los primos y el vector $1/\sqrt q$ compara el promedio periódico con $s-1/p$. Al recortar, solo cambian $O(kL)$ centros de ventana cerca de los extremos de $I$ en $\mathcal I$. La media del cuadrado del cambio allí es $O(L/n+n^{-\eta})$ porque el valor recortado está entre cero y el no recortado. Así se obtiene (20). Es una precaución para la interpretación. Por sí sola la regularidad local de estas medias se da incluso con pérdida fija. En ese caso $g_0$ ya no da la señal de norma uno y media tendente a cero.

### 4.1. El término diagonal y dos sitios distintos en una fila

Sea $P(t;x,y)=K(t-x)K(t-y)$. Para las clases de (18) se cumple
$$
 \sum_{p\in A}\frac1p\,\overline E
 \left|p^2\sum_{\substack{x,y\in I\\x\ne y}}
        P(t;x,y)G(x)G(y)X_p(x)X_p(y)-1\right|
                               \ll \sqrt w+n^{-\eta}.                 \tag{21}
$$
En efecto $|R^2-1|=|R-1||R+1|$ y se aplica (18). Para la diagonal $\sum_t K(t-x)^2\le 1/L$. Su contribución total es a lo sumo
$$
                  \frac{n^v}{L} E G^2 D_A
            \ll  \frac{n^v}{L}\left(1+n^{3v-1}\right)=O(n^{-\eta}).
$$
Para tres primos distintos el promedio de la clase común es a lo sumo el recíproco del producto más $1/n$. Son $O(n^{3v})$ ternas. Aquí $a>a_0>4v-1$. Si además $a<2u$, una pareja de sitios distintos del mismo tramo de radio $kL$ solo puede aportar a **un** primo, pues $0<|x-y|\le2kL<n^{2u}$.

### 4.2. Equivalencia con el coste de atravesar la unión de otra banda

Conservo cualesquiera clases de $B$, sin restricción de pérdida, y las hago determinar $G$. Para $p\in A$ pongo
$$
 \begin{split}
 u_{p,z}&=p E X_{p,z}1_{D_B>0},\qquad C_*=\sum_{p\in A}\frac1p\min_z u_{p,z},\\
 L_*&=\sum_{p\in A}\frac1p\min_z \overline E |1-R_{p,z}(t;G)|,\\
 Q_*&=\sum_{p\in A}\frac1p\min_z \overline E |1-R_{p,z}(t;G)|^2,\qquad
 T_*=\sum_{p\in A}\frac1p\max_z \overline E R_{p,z}(t;G)^2 .
 \end{split}
$$
Todos los residuos se optimizan **por primo y fuera de la media temporal**. Entonces, salvo errores aditivos $O(n^{-\eta})$ en las desigualdades,
$$
 \boxed{\quad
   \frac{C_*}{2b}\ \le\ L_*\ \le\ \frac{C_*}{b},\quad
   L_*\ \le\ s_A-T_*\ \le\ 2L_*,
   \qquad  \frac{L_*^2}{s_A\overline E1}\ \le\ Q_*\ \le\ L_* .\quad}     \tag{22}
$$
La primera desigualdad de $Q_*$ no requiere error aditivo. En particular las cuatro cantidades $C_*,L_*,Q_*,s_A-T_*$ tienden a cero en exactamente las mismas sucesiones, sin hipótesis de pérdida pequeña en la banda de entrada.

Para demostrarlo, escojo cualquier tabla $z_p$ en $A$. La identidad
$$
 b(1-\overline E R_{p,z_p})
 = b-p E X_{p,z_p}D_B+
   p E X_{p,z_p}\big(D_B-\sqrt{D_B(D_B-1)}\big)
$$
tiene primer término combinado $O(\rho)$, pues
$p E X_{p,z_p}D_B=s_B+O(p|B|/n)$.
El último término está entre $u_{p,z_p}/2$ y $u_{p,z_p}$ por racionalización. Al sustituir $1-\overline E R$ por $\overline E|1-R|$ se comete un error agregado $O(n^{-\eta})$ por la masa de los bordes y (17) con Cauchy. Este error es uniforme en la tabla. Para la segunda comparación, en $0\le R\le1$ vale $|1-R|\le 1-R^2\le2|1-R|$. En $R>1$ se pierde como máximo $3(R-1)+(R-1)^2$ en la inferior, controlado por (17). Para el último par de cotas uso Cauchy en la tabla minimizadora de $Q_*$ y $|1-R|^2\le |1-R|+(R-1)_+^2$ en la de $L_*$. Se pueden tomar los respectivos óptimos porque las comparaciones de coste de una tabla son uniformes y los primos se eligen por separado.

El coste $C_*$ ya se estudiaba en [B-196, §1](../choque_entre_bandas/informe.md) y su relación con la pérdida está formalizada en [B-210, §§1–3](../primera_lean/informe.md). Para dejar inequívoca la deducción, sea $w_*^{(B)}$ la pérdida mínima en $A\cup B$ manteniendo las clases de $B$, y $r=s_A/s_B$. Se tiene
$$
 C_*\le w_*^{(B)}\le
 \frac{C(r)}{\min(1,r^2)} C_*+O(\rho),\qquad
 C(r)=
 \begin{cases}
 r^2+r+1 & r\le1,\\
 3 & 1\le r\le2,\\
 r+1 & r\ge2.
 \end{cases}                                                          \tag{23}
$$
En la notación de B-210 las bandas $A,T$ de allí son $B,A$ de aquí. Para la primera desigualdad se usa $D_A1_{D_B>0}\le (D_A+D_B-1)_+$. Para la segunda se eligen en $A$ los mínimos de $C_*$ y se aplica [First.compare_loss](../../../FirstRatio.lean), con error de (2) pues $s_A-rs_B=0$ y $r$ está acotado y separado de cero. No se afirma que toda tabla minimizadora de $C_*$ minimice la pérdida. Como comprobación, para $r=1$ se puede ver el factor tres punto por punto. Si $i=D_A,j=D_B$, entonces
$$
       (i+j-1)_+\le 3i1_{j>0}+\tfrac12((i-j)^2-i-j).
$$
Para $j=0$ es la cota factorial, y para $j>0$ la holgura es $(j-i-1)(j-i-2)/2\ge0$. Esta parte recupera una cota anterior.

Así una separación positiva uniforme de $s_A-T_*$ sobre **todas** las clases de $B$ equivaldría a una separación de la pérdida en estas bandas, y serviría para el #688. La aportación de (22) es la sustitución por el cuadrado de las sumas con fase coherente en los tramos cortos de (1). Sigue abierta la separación para el máximo con una fase por primo.

En la hipótesis $w\to0$, esta misma $G$ satisface (15) y (16) para los primos de $A$. En efecto (2)–(16) se aplican sin cambios a una subfamilia de masa recíproca separada de cero, las hipótesis para las cotas de matrices solo han usado los extremos, y se acaba de probar $E G D_A\ge s_A-O(w+\rho)$ en (18). Además $EG\le\sqrt w$.

## 5. Falsación de la relajación a energía local sin la condición de (17)

Se puede imitar el valor de $T_*$ con señales no negativas de soporte escaso y cuadrado regular. El ejemplo da $T_*=s_A+o(1)$ **y a la vez** $\mathcal M_A(g)=o(1)$, donde el subíndice en (3) restringe la suma a $A$. Esto exige que falle (17). Se usa el ensayo de grupos cíclicos de la tarjeta y se calcula su efecto sobre los centros exactos. El anexo A de la revisión de B-273 (`research/reviews/lectura_energia_breve/informe.md` en la base de integración) estudia en paralelo grupos de este tipo para las ventanas de frecuencias, una medida distinta.

Tomo $A,B$ disjuntos como antes y elijo la clase cero en todos sus primos. Pongo $J_0=\lfloor\log n\rfloor$. Divido $I$ en $J_0$ bloques consecutivos $I_i$ de longitudes que difieren a lo sumo en uno. Reparto cada familia en $J_0$ grupos $A_i,B_i$ de masas respectivas $s_A/J_0+O(n^{-u})$ y $s_B/J_0+O(n^{-u})$. Basta cortar las sumas parciales en el primer índice donde alcanzan cada múltiplo del objetivo, con exceso a lo sumo el mayor término. Defino
$$
     c_*=\sqrt{(1-s_A)/s_B},\qquad
     h(x)=\sqrt{J_0}\,(D_{A_i}+c_*D_{B_i})(x)\quad(x\in I_i),\qquad
                            g=h/\|h\|_2 .
$$
Se tiene $s_A\le s<1$, $c_*\asymp1$. El soporte relativo es $O(1/J_0)$ por la cuenta de clases en cada bloque, con $O(n^v/n)$ de redondeos totales. En particular $Eg\to0$.

### 5.1. Regularidad del cuadrado

Pongo $b_q=1$ para $q\in A$ y $b_q=c_*$ para $q\in B$, y $C_i=A_i\cup B_i$. El término constante de $h^2$ en el bloque $i$ es
$$
 J_0\left[\sum_{q\in C_i} b_q^2/q+
       \left(\sum_{q\in C_i} b_q/q\right)^2-\sum_{q\in C_i}b_q^2/q^2\right]
  =1+\frac{(s_A+c_*s_B)^2}{J_0}+O(J_0 n^{-u}).
$$
En cada denominador reducido $d>1$ de las demás frecuencias, el coeficiente por numerador es $O(J_0/d)$. Para $d$ primo se suman también los términos de las parejas que reducen a $d$, de coste $O(J_0 s/d)$. Para $d$ producto de dos primos solo importan los dos órdenes. En una escala $D\le d<2D$ la separación es $\ge1/(4D^2)$. Para cualquier frecuencia de prueba, el primer término aporta a lo sumo $O(J_0/D)$ tras promediar en $I_i$ con divisor $n$. El resto cuesta $O(J_0 D\log n/n)$ por la suma geométrica, sumando por distancia a la frecuencia de prueba. Sumando escalas y bloques, las frecuencias no constantes cuestan $O(J_0^2\log^2 n\,\rho)$. En particular $\|h\|_2^2=1+O(1/J_0)$ y, al dividir por el valor exacto,
$$
            \sup_\theta |E(g^2-1)e(\theta x)|\le n^{-\delta}
                       \quad(0<\delta<1-2v,\ n\ \text{grande}).        \tag{24}
$$
La corrección común de orden $1/J_0$ se cancela al normalizar.

### 5.2. Medir por tramos y medir en el intervalo entero

Sea $i(p)$ el grupo de $p\in A$. Para todas las clases de prueba $z$ vale
$$
 \sum_{p\in A}\frac1p\max_z\overline E
  \left|R_{p,z}(t;g)-\sqrt{J_0}\,1_{\{z=0\}}1_{I_{i(p)}}(t)\right|^2
                                    =o(1).                              \tag{25}
$$
Para comprobarlo, en (6) se puede usar una clase de prueba por primo en las filas y otra distinta en las columnas. La matriz ya no es simétrica, se anula la diagonal y se usa $\mathrm{tr}[(BB^*)^2]$. En su desarrollo aparecen las cuatro entradas $(p,q),(r,q),(r,l),(p,l)$ con conjugaciones alternas. Los denominadores son exactamente los de (8), los signos se absorben en los $h_i$, y las clases solo afectan a las fases constantes. Los vértices repetidos siguen costando $O(X^4n^{-u})$. Vale por tanto la misma prueba.

Fijo los $z_p$ que maximizan (25). Para $t$ a más de $kL$ de los bordes de $I_i$ uso primero $h$. En la parte de los $q\in C_i\setminus\{p\}$ comparo
$$
          \sum_{q\in C_i\setminus\{p\}} b_q\,p[K*(X_{p,z_p}X_{q,0})]\,(t)
          \quad\text{con}\quad
          \sum_{q\in C_i\setminus\{p\}} b_q/q .
$$
La suma ponderada en $p$ de los errores al cuadrado es $\ll\|B(t)\|_{\rm op}^2\sum_{q\in C_i}|b_q|^2/q$ por el mismo producto de (19). El principal es $O(1/J_0)$ antes de multiplicar por $\sqrt{J_0}$. Si $p\in A_i$, el término propio aparece solo para $z_p=0$ y en ese caso vale $p[K*X_{p,0}]\,(t)=1+O(p/L)$. Esta última estimación resulta de promediar sobre un intervalo de longitud $L$ y convolucionar con los demás promedios de masa uno.

En los bordes, incluidos los de $\mathcal I$ próximos a $I$, mayoro $h$ por $\sqrt{J_0}\sum_{q\in A\cup B} b_qX_{q,0}$ en todos los enteros. La misma estimación matricial con el vector completo y la parte propia dan coste cuadrático total $\ll J_0(J_0L/n+n^{-\eta})=o(1)$ allí. Fuera de estos bordes obtuve error cuadrático $O(1/J_0+J_0 n^{-\eta}+J_0 n^{2v}/L^2)=o(1)$. El modelo de la derecha de (25) tiene norma cuadrática total acotada, de modo que normalizar $h$ altera el resultado en $o(1)$.

Por Cauchy, los promedios de los cuadrados para el máximo por primo difieren en masa ponderada $o(1)$ de los del modelo. En particular
$$
 \sum_{p\in A}\frac1p\left|\max_z\overline E R_{p,z}(t;g)^2-1\right|
       =o(1),\qquad
 \sum_{p\in A}\frac1p \max_z \overline E R_{p,z}(t;g)=o(1).             \tag{26}
$$
El segundo miembro de la segunda comparación usa que la primera potencia del modelo promedia $O(1/\sqrt{J_0})$. En la primera se usa $J_0 |I_{i(p)}|/n=1+o(1)$ uniformemente. La segunda cantidad a la izquierda es precisamente $\mathcal M_A(g)$. La suma de los excesos cuadrados en (17) se aproxima en este ejemplo a $s_A$, pues en su bloque el modelo vale $\sqrt{J_0}$ y vale cero fuera. Las estimaciones (25)–(26) funcionan para cualquier exponente fijo $a_0<a<2v$ con el mismo $g$ y el correspondiente $K$.

Incluso se pierde la energía **sin fases** en los centros exactos del intervalo entero si $v<2/5$. En efecto, para cada $p\in A$ y residuo $z$, el recuento en cada bloque da
$$
 R_{p,z}(h,I)=c_p'+ O(J_0^{3/2} n^{2v-1})
       +\sqrt{J_0}\,1_{\{z=0\}} (|I_{i(p)}|/n+O(p/n)),
$$
donde $c_p'$ no depende de $z$. Para $q\ne p$ hay a lo sumo un redondeo por pareja al contar su intersección en el bloque activo de $q$. La cota dada permite incluso $J_0$ redondeos. Por Parseval en los $p$ residuos, suprimiendo la media en $z$ y normalizando,
$$
 \sum_{p\in A}\sum_{j=1}^{p-1}|E g(x)e(jx/p)|^2
           \ll 1/J_0+J_0^3 n^{5v-2}=o(1).                             \tag{27}
$$
Este ejemplo no da la señal de los cruces prescrita en §4. La conclusión que falla es inferir de (24) y la primera mitad de (26) una gran incidencia global con una sola clase por primo.

## 6. Antecedentes, pruebas de fallo y relevo

La [equivalencia de B-266](../operador_filas/alcance.md), los [tramos de B-259](../espectro_farey/alcance.md), la [señal de B-273](../energia_breve/informe.md) y el [criterio de B-210](../primera_lean/informe.md) se distinguen de la estimación de (6). Usé de B-270 y B-274 las definiciones de los picos y el examen de los cuantificadores. Consulté de B-152 la elección de levantamientos y las pruebas (9)–(12), y de B-227 el alcance de las estimaciones en la coordenada del índice de fila. No se suponen sus conclusiones técnicas en el cuarto momento. No hice una nueva revisión íntegra de esos antecedentes.

Huellas SHA-256 de los informes de autor cotejados con la rama de integración en la versión 96. La comparación de vigencia no sustituye el dictamen matemático.

~~~text
ef80960b4e33fc2145db74419e3caf2f64b6187d0380ab49c85000a0938d8ddb  energia_breve
488fca6078fef993845ff0f48a8002e24722447130463dc2123f89d3205c92b2  espectro_farey
f1154041c9fb0fe99ef83c8008ada28a1f07c9f5c26b39122228544ef7a89121  operador_filas
ce84edb4d1776f3ca590d52848c2c8b42ebaf87ef2fa2065c15166713ebafdb5  ventanas_farey
ad215fc288f837c48631e63f23d20718a6be0bee9d68bbcad8be0358abd07ed9  multiplicador_primos
22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21  estructura_filas
8d28340b3f9d4c1fe9a4a9799368034782ec1a564a18ab371f1c9b944b4a3b03  energia_espectral
76d422178e34b0c84fe03f46f1ede73e64c11367b5b966dea977df199db12a59  choque_entre_bandas
8bef954a4971aa9119aeff2bcd6cc90f2e9809be062ca84fe38fef567d03c29f  primera_lean
~~~

El [programa de control](verificar.py), SHA-256 `0c5436f387e7825dac7d218aee05c31cc10acefd05d7d4449bf0a8f0ded56c79`, trabaja con enteros y fracciones exactas.

* En $n=288$ y las clases cero de $7,11,13$ hay ocho posiciones de grado dos, ninguna de grado tres y $G$ vale seis en esas ocho posiciones. Se usan $5,17,19,2$ en las filas de ensayo. Se cotejan el recuento en centros exactos, la diagonal, el término de sitios distintos, los bordes y las $3230$ asignaciones. Los mínimos de coste y de pérdida sin normalizar son 62 y 104. El mutante permite cambiar el residuo en cada tramo. Para el primo 5 la energía sin dividir por los factores comunes pasa de $2734192800$ a $7115278500$. Ninguna clase fija la alcanza.
* Con tablas diferentes para filas y columnas se compara la traza de dos productos con los 84 ciclos sin diagonales vecinas a 194 tiempos. Entre 31 104 cuádruplas de frecuencias y permutaciones de los cuatro primos se encuentran **32 resonancias exactas**. Es necesario admitir en (9) el entero más próximo, cuya contribución se paga incluso si la frecuencia es cero. Se cotejan 71 408 niveles no nulos en el recuento de (10).
* La desigualdad puntual de (23) para masas iguales se prueba en la caja entera de lado 35. En un modelo de grados con solo momentos, el factor tres es alcanzable incluso con coste tendente a cero. Para $n=100k(k+1)$ se ponen un sitio $(k,k+1)$, $k$ sitios $(2,0)$ y suficientes $(1,0),(0,1)$ para que ambas medias sean $1/10$. Se completa con $(0,0)$. Los momentos factoriales y el cruzado son $1/100$ y el coste por sitio es $k/n$, la tercera parte de la pérdida. Se comprobaron $1\le k\le20$. No se afirma que se pueda realizar con clases primas.

Se ejecutaron los dos modos siguientes también con la opción de optimización de Python.

~~~sh
f=research/packets/ondas_exactas
python3 "$f/verificar.py"
python3 "$f/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$f" --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
~~~

Resultados esperados 0 y 10 en los dos modos, con iguales salidas al optimizar. Se ejecutaron asimismo los controles de B-270, B-273, B-259 y B-274 de la base del encargo. Para B-273 el programa original se conserva bajo `inicial/` y la integración usa la versión de malla corregida (`research/packets/energia_breve/alcance.md`) desde v95. Los controles de B-275 no dependen de esa malla. El argumento nuevo es escrito y requiere revisión independiente. No se ha compilado como módulo de Lean.

**Siguiente ensayo.** En (21) con $a<2u$ cada pareja de puntos tiene un solo primo posible. Para un bloque de esa longitud, clasificar los grafos de parejas con tantos vecinos dentro del mismo residuo y con el operador pequeño de (6), conservando que las etiquetas se repiten en los bloques consecutivos. Un límite superior uniforme para $T_*$ menor que $s_A$ por una cantidad fija en la señal concreta de §4 sí mejoraría el exponente. (26) impide pedirlo usando solo la energía local y la regularidad del cuadrado. No se resuelve si bastan conjuntamente el ensayo adaptativo de B-273 y su energía sin fases en centros exactos.
