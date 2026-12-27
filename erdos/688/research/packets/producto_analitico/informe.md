# B-282 · Ceros repetidos y energía en frecuencias negativas

Orquestador, producción `producto_analitico`, lote 148, 27 de diciembre de 2026 UTC. Base de reserva `6c9fc10e18007651178616208c889827ab271358`, copia `30f754625d9bc36c058e89fd3c9b47834e3fe6a4`, versiones 99/13/192. Prueba escrita de autor.

**Pregunta.** ¿Se puede forzar una pérdida positiva mediante un producto de funciones de módulo uno que codifica exactamente los ceros de las progresiones? La primera prueba de tensión consiste en comprobar si una norma de frecuencias distingue la multiplicidad sin tener que contar primero los solapamientos, aun si se descarta un entorno fijo del origen. Después se contrasta el paso al producto periódico real de los primos y el efecto de permitir cúmulos artificiales. Se busca una mejora estricta de $1/e$ o el primer paso que requiere una hipótesis aritmética genuina.

## 1. Un producto finito sobre los sitios del intervalo

Sean $I=\{1,\ldots,n\}$ y $D(x)\ge0$ enteros cualesquiera en $I$. Defino
$$
     g(x)=(D(x)-1)_+,\quad M=\sum_I g,\quad H=\{x:g(x)>0\},\quad
     K=\{x:D(x)=0\}.
$$
Fijo $h>0$, escribo $i^2=-1$ y $e(t)=\exp(2\pi i t)$. Para pesos enteros no negativos $m$ en $I$ uso
$$
 b_j(z)=\frac{z-j-ih}{z-j+ih},\qquad B_m(z)=\prod_{j\in I} b_j(z)^{m(j)} .
$$
Para un conjunto $E$ escribo $B_E$ por el producto de su indicadora. Estos son productos finitos de Blaschke en el semiplano superior. Tienen módulo uno en la recta, módulo a lo sumo uno encima de ella y límite uno en infinito. En la recta pongo
$$
             F=B_I\overline{B_D}=B_K\overline{B_g}.
$$
La segunda igualdad cancela los factores de los sitios ocupados. La primera sirve para calcular la señal sin decidir qué factores se cancelan. El producto $B_D$ es también el producto, sobre todos los primos, de los factores de los sitios de su clase en $I$ cuando $D$ procede de las clases. Esta igualdad solo usa la multiplicidad.

Uso la transformada $\widehat f(\xi)=\int_\mathbb R f(x)e(-x\xi)\,dx$, extendida a $L^2$. Para $a\ge0$ escribo
$$
      E_{h,a}=\frac{1}{4\pi h}\int_{\xi<-a}
                                |\widehat{F-1}(\xi)|^2\,d\xi .
$$
La expresión tiene sentido porque $F-1=O(1/|x|)$ en infinito para cada lista finita. Sean
$$
         L_h=\frac{4\pi h}{e^{4\pi h}-1},\quad
         U_h=\frac{4\pi h}{1-e^{-4\pi h}},\quad
         c_h=U_h^{-1}\exp(-4\pi^2h^2/3).
$$

**Teorema finito.** Para todas las listas anteriores y todo $a\ge0$ se cumple
$$
        c_h e^{-4\pi h a}|H|\le E_{h,a}\le E_{h,0}\le M.                \tag{1}
$$
Hay una identidad más precisa para $a=0$. En el conjunto de huecos $K$ formo el vector $v_y=B_g(y+ih)-1$ y la matriz hermítica
$$
             G_{yx}=\frac{2ih}{y-x+2ih},\quad x,y\in K.
$$
Entonces
$$
 \begin{split}
   E_{h,0}&=M-v^*G^{-1}v,\\
   0\le M-E_{h,0}
       &\le L_h^{-1}\left(2\pi h+\frac{2\pi^2}{3}h^2\right)^2
                                                    \sum_{x\in I}g(x)^2 .
 \end{split}                                                            \tag{2}
$$
El término de la matriz se toma como cero cuando $K$ es vacío. En particular en una cobertura exacta, con repeticiones permitidas, $E_{h,0}=M$ para todo $h>0$. En una partición sin repeticiones las energías se anulan. El límite al hacer $h\downarrow0$ en (2) es uniforme en $n$ y en las listas después de dividir por $n$ si $\sum g^2=O(n)$.

**Aplicación a la franja.** Elijo una clase $z_p$ por primo $n^u<p\le n^v$, con $1/e<u<v<1/2$ fijos, y tomo $D=\sum_p1_{x\equiv z_p\bmod p}$. Pongo $s_n=\sum_p1/p$, $s=\log(v/u)$. Por Mertens y el recuento en parejas de primos por el resto chino,
$$
  s_n\to s,\qquad
  \frac1n\sum_I g^2=s_n^2-\frac{M}{n}+O(n^{-u}+n^{2v-1}).              \tag{3}
$$
En efecto $D(D-1)=g^2+g$ y hay a lo sumo un error por pareja al contar en la clase simultánea. El coste de retirar las diagonales es a lo sumo $n^{-u}s_n$. Por Cauchy $M^2\le |H|\sum_I g^2$. De (1)–(3) se sigue para **cada** $h>0$ y $a\ge0$ fijos que
$$
              M/n\to0\quad\Longleftrightarrow\quad E_{h,a}/n\to0       \tag{4}
$$
en toda sucesión de elecciones, incluidas subsucesiones. Las constantes son independientes de las clases. Si se probara que $E_{h,a}/n\ge\delta>0$ para todas ellas y todo $n$ grande, se tendría $\limsup\varepsilon_n\le \exp(-1-\delta)$. En efecto el exceso no decrece al agregar clases y la capacidad total por sitio para un corte fijo $c\in(\exp(-1-\delta),1/e)$ es a lo sumo $-\log c+o(1)<1+\delta$ por Mertens y $\pi(n)=o(n)$. Ninguna elección cubriría en ese corte. Para $c=0{,}36$ bastaría aquí una cota $0{,}021651248$ en lugar de $\delta$, si el tamaño de la franja lo permite.

## 2. Cálculo de la proyección y del coste de los huecos

Escribo $P_+$ y $P_-$ para las proyecciones de $L^2(\mathbb R)$ a las frecuencias positivas y negativas. La frecuencia cero aislada no tiene masa. Usamos el producto interno lineal en la primera variable. Una fracción racional propia sin polos reales se separa por fracciones simples. Los términos con polos inferiores pertenecen a la imagen de $P_+$, que llamo $H_+$, y los de polos superiores a la de $P_-$. Por ejemplo
$$
       \frac1{x-j+ih}=-2\pi i\int_0^\infty e^{-2\pi h\xi}e((x-j)\xi)\,d\xi .
$$
Para polos de orden mayor basta derivar en $h$. Multiplicar por $B_m$ deja estable $H_+$, pues $B_m-1$ tiene transformada integrable en frecuencias positivas. También es una isometría en la recta. Para $u\in H_+$ usamos la extensión
$$
       u(z)=\int_0^\infty \widehat u(\xi)e(z\xi)\,d\xi,\qquad \Im z>0 ,
$$
que converge por Cauchy. La extensión del producto $B_m u$ es el producto de las extensiones, por la misma fórmula e integración, o por aproximación en norma dos. Todo ello vale también al multiplicar por $e(az)$ con $a\ge0$, por traslación de la frecuencia.

### 2.1. La matriz sobre sitios distintos

Para $j\in\mathbb Z$ sea $k_j(x)=2ih/(x-j+ih)=1-b_j(x)$. Su transformada es $4\pi h\,1_{\xi>0} e^{-2\pi h\xi}e(-j\xi)$. Por Plancherel,
$$
 \langle u,k_j\rangle=4\pi h\,u(j+ih),\qquad
 \frac1{4\pi h}\left\|\sum_j d_j k_j\right\|_2^2
       =\int_0^1 \left|\sum_j d_j e(-j\xi)\right|^2
                    \frac{4\pi h e^{-4\pi h\xi}}{1-e^{-4\pi h}}\,d\xi . \tag{5}
$$
Para toda familia finita de sitios distintos, los autovalores de la matriz $G$ correspondiente están en $[L_h,U_h]$ por el mínimo y el máximo del peso de (5). En efecto, la matriz de Gram con divisor $4\pi h$ tiene entrada $(y,x)$ igual a $k_x(y+ih)$. Por dualidad se obtiene la cota de muestreo
$$
       \sum_j|u(j+ih)|^2\le \frac{U_h}{4\pi h}\|u\|_2^2 .               \tag{6}
$$
Para justificar la suma sobre todos los enteros se aplica primero a cada subconjunto finito.

También
$$
                        \|1-B_m\|_2^2=4\pi h\sum_j m(j).                \tag{7}
$$
Para ello se pueden listar los factores con repeticiones en cualquier orden y escribir $1-B_m$ como suma de los términos $(1-b_j)$ multiplicados por los factores anteriores. Tienen norma cuadrada $4\pi h$ y son ortogonales dos a dos. Tras cancelar el prefijo común, el término posterior contiene el factor $b_j$ y se anula en $j+ih$, de modo que (5) da la ortogonalidad. No se ha supuesto que los $j$ de la lista de factores sean distintos.

### 2.2. Identidad exacta

Como
$$
             F-1=(B_K-1)+B_K(\overline{B_g}-1),
$$
la energía negativa procede solo del segundo sumando, cuya norma cuadrada es $4\pi h M$ por (7). La energía de frecuencia positiva de ese sumando es igual a la energía negativa de su conjugado $\overline{B_K}(B_g-1)$. Esta última se calcula directamente por interpolación. Sea $d=G^{-1}v$ y $u=\sum_{j\in K}d_j k_j$. Por construcción $u(y+ih)=B_g(y+ih)-1$ para $y\in K$. Luego
$$
       (B_g-1-u)/B_K\in H_+,\qquad u/B_K\in P_- L^2.
$$
En la primera fracción se cancelan los posibles polos superiores porque los huecos son distintos. En la segunda se cancelan los inferiores por los factores del denominador correspondientes a $K$. Ambas tienden a cero en infinito. Así la parte negativa de $\overline{B_K}(B_g-1)$ tiene norma cuadrada $\|u\|_2^2=4\pi h\,v^*G^{-1}v$ por (5). Quedan demostradas la identidad de (2) y la cota superior de (1).

Para estimar lo que se pierde, en cada $y\in K$ se tiene
$$
       B_g(y+ih)=\prod_{x\in H}(1+2ih/(y-x))^{-g(x)} .
$$
Para $t$ real se cumple $|(1+it)^{-1}-e^{-it}|\le t^2/2$ integrando la derivada de $e^{it}/(1+it)$ de módulo $|t|/(1+t^2)$. Al comparar los productos por telescopado y después la exponencial con uno resulta
$$
      |v_y|\le 2h\left|\sum_{x\ne y}\frac{g(x)}{y-x}\right|
                         +2h^2\sum_{x\ne y}\frac{g(x)}{(y-x)^2}.         \tag{8}
$$
La convolución discreta con $1/j$ fuera del cero tiene norma en $\ell^2$ a lo sumo $\pi$. Se ve tomando como multiplicador $2\pi i(t-1/2)$ en $0<t<1$, cuyos coeficientes con signo de inversión positivo son $1/j$ por integración por partes. Basta aplicarlo a la entrada finita $g$ prolongada por cero. La de $1/j^2$ fuera del cero tiene norma a lo sumo $\pi^2/3$ por suma absoluta. Por (8) y la cota inferior de autovalores en (5) se obtiene la desigualdad de (2).

### 2.3. Apartar una banda de frecuencias arbitraria

Para $a\ge0$ pongo $u=P_+(e(a\,\cdot)(F-1))$ y
$$
              V=e(a\,\cdot)(B_K-B_g)-B_g u .
$$
Se tiene $V\in H_+$. Sobre la recta $V=B_g P_-(e(a\,\cdot)(F-1))$ y, por tanto, $\|V\|_2^2=4\pi h E_{h,a}$. Pero para cada $x\in H$ el primer modo de escribir $V$ da
$$
         |V(x+ih)|=e^{-2\pi h a}|B_K(x+ih)|
                     \ge e^{-2\pi h a}\exp(-2\pi^2h^2/3).
$$
En efecto los huecos $y$ son sitios enteros distintos y ajenos a $x$, y cada factor tiene módulo $(1+4h^2/(x-y)^2)^{-1/2}$. Se usa $\log(1+t)\le t$ y la suma de $1/j^2$ en los enteros no nulos. Aplicando (6) se obtiene la cota inferior de (1). Esta demostración tampoco requiere imponer un máximo a la multiplicidad.

## 3. Una condición espectral para el producto periódico original

Ahora $D(x)=\sum_{p\in\mathcal P}1_{x\equiv z_p\bmod p}$ procede de las clases, y se prolonga por la misma fórmula a la recta entera. En esta sección basta que $s_n=\sum_{p\in\mathcal P}1/p$ esté acotada y $m_n=|\mathcal P|\le n$. Los símbolos $H,K,g,M$ se siguen refiriendo exclusivamente a $I$. Defino
$$
 \begin{split}
   S_{p,z_p}(z)
      &=\frac{\sin(\pi(z-z_p-ih)/p)}{\sin(\pi(z-z_p+ih)/p)}
        =\frac{r_p-e((z-z_p)/p)}{1-r_p e((z-z_p)/p)},\quad
        r_p=e^{-2\pi h/p},\\
   B(z)&=\prod_{p\in\mathcal P}S_{p,z_p}(z),\qquad
   Z(z)=\frac{r-e(z)}{1-r e(z)},\qquad r=e^{-2\pi h}.
 \end{split}                                                            \tag{9}
$$
Todos tienen módulo uno en la recta y son acotados por uno en el semiplano superior. Para cada $n$ fijo sus series en la recta son absolutamente convergentes y solo tienen frecuencias no negativas, por la serie geométrica. No se usa una cota uniforme de la suma de módulos de esas series.

Para un intervalo real $I^\circ=[1/2,n+1/2]$ uso $W=1_{I^\circ}$. Sean
$$
    \mathcal N_a=\frac1n\int_{\xi<-a}
                       |\widehat{WZ\overline B}(\xi)|^2\,d\xi,\qquad
    Y(\xi)=\widehat{WB}(\xi),\qquad
    \mathcal D_a=\frac1n\int_a^\infty |Y(\xi+1)-rY(\xi)|^2\,d\xi .
$$
**Teorema.** Sean $h>0$ fijo y $0<a=a_n\le A$ con $A$ fijo y $an\to\infty$. Entonces, uniformemente en todas las clases,
$$
 \begin{split}
 d_h e^{-4\pi h a}|H|/n-O_h(1/n) &\le \mathcal N_a
                          \le 4\pi h M/n+o(1),\\
       (1-r)^2\mathcal N_a&\le\mathcal D_a
                          \le(1+r)^2\mathcal N_a,                        \tag{10}
 \end{split}
$$
donde $d_h>0$ se da en §3.1. En particular para las franjas de (3),
$$
             M/n\to0\quad\Longleftrightarrow\quad\mathcal D_{a_n}\to0 .   \tag{11}
$$
Así basta acotar por abajo el defecto de una relación geométrica entre frecuencias separadas por **una unidad** del producto exacto (9). El intervalo físico tiene longitud $n$ y el umbral de frecuencia puede llegar hasta cualquier múltiplo de $1/n$ que tienda a infinito en unidades de $1/n$. El producto de (9) no emplea la lista previa de las intersecciones. Una cota $\mathcal D_a\ge\eta>0$ uniforme para la franja daría $\liminf\min M/n\ge\eta/[4\pi h(1+r)^2]$ por (10).

### 3.1. La cota inferior mediante ceros dobles

Para $u\in H_+$ se tiene
$$
    \sum_{j\in\mathbb Z}|u'(j+ih)|^2
       \le C_h\|u\|_2^2,\quad
    C_h=\sup_{0\le t\le1}\sum_{l\ge0}4\pi^2(t+l)^2e^{-4\pi h(t+l)}
       <\infty .                                                         \tag{12}
$$
Se divide la integral de la derivada en los trozos de longitud uno, se pliega a $[0,1]$ y se aplica Cauchy en el índice $l$. Las muestras son coeficientes de Fourier de la suma plegada, por lo que Parseval da (12). Los multiplicadores por las funciones de (9) conservan $H_+$ y la extensión analítica, por sus series para cada $n$.

Pongo $f=e(a\,\cdot)W Z\overline B$ en la recta y
$$
     u=P_+(Bf)-B P_+ f=P_+(B P_- f).
$$
Así $u\in H_+$ y $\|u\|_2^2\le n\mathcal N_a$. Para $j\in H$, $B$ tiene un cero de orden al menos dos en $z=j+ih$. En consecuencia
$$
               u'(j+ih)= [P_+(e(a\,\cdot)W Z)]'(j+ih).
$$
La última derivada vale
$$
        \frac{1}{2\pi i}\int_{I^\circ}
                         \frac{e(at)Z(t)}{(t-j-ih)^2}\,dt .
$$
Esto se sigue de la integral de extensión y la transformación de $k_j$ en (5), derivando el núcleo. Extender a toda la recta cuesta $O(1/\delta_j)$ con $\delta_j=\min(j-1/2,n+1/2-j)$, por integración del módulo. En la recta completa la integral es $(e(a\,\cdot) Z)'(j+ih)$, cerrando un semicírculo por arriba, ya que el numerador es acotado y la contribución del arco tiende a cero. Su módulo es $e^{-2\pi h a}\pi/\sinh(2\pi h)$, por (9). Al usar $|x+y|^2\ge |x|^2/2-|y|^2$ y $\sum_{j\in I}\delta_j^{-2}=O(1)$ resulta la cota inferior de (10) con
$$
                  d_h=\frac{\pi^2}{2 C_h\sinh^2(2\pi h)} .
$$
Aquí no se ha supuesto pérdida pequeña ni se ha aproximado el sitio por un punto continuo al contar los ceros.

### 3.2. El coste de los ceros exteriores

En la recta real la derivada de la fase de $S_{p,z_p}$ dividida por $2\pi$ es
$$
 \frac1p\sum_{k\in\mathbb Z} e^{-2\pi h|k|/p}e(k(x-z_p)/p)
    =\sum_{j\equiv z_p\bmod p}\frac{h}{\pi((x-j)^2+h^2)}.               \tag{13}
$$
Se obtiene la primera expresión derivando (9) y abriendo la serie geométrica en el denominador y su conjugado. Para la segunda se periodiza $P_h(t)=h/[\pi(t^2+h^2)]$ a período $p$, cuya transformada en la recta es $e^{-2\pi h|\xi|}$ por residuos o por inversión directa de la exponencial. La fórmula vale para $Z$ con período uno. Para $b_j$ la derivada de la fase dividida por $2\pi$ es $P_h(x-j)$.

Sea $R(x)=(Z(x)\overline{B(x)})/F(x)$ en la recta. Tiene módulo uno. En $I^\circ$ a distancia $\ge L\ge1$ de los extremos, (13) y la cancelación de todos los ceros interiores dan
$$
                      |R'(x)|\ll_h (1+s_n)/L+m_n/L^2.                   \tag{14}
$$
En cada lado y para cada clase exterior se suma $\sum_{k\ge0}(L+kp)^{-2}\le L^{-2}+1/(Lp)$. Se añade la retícula de paso uno. El valor de la fase en un punto no interviene en la estimación.

Tomo $L=n(an)^{-1/4}$, de modo que $1\ll L=o(n)$ en el régimen de (10). Sea $\chi$ una función lineal por tramos, cero fuera de $I^\circ$ y a distancia $\le L$ de sus extremos, uno a distancia $\ge2L$ dentro de él, con pendiente de módulo $\le1/L$. Sustituir $W$ por $\chi$ cuesta $O(\sqrt L)$ en norma dos. Dado que $F=B_K\overline{B_g}$, sustituir $\chi R F$ por $\chi R B_K$ cuesta a lo sumo $\sqrt{4\pi h M}$ por (7). El resto se estima por
$$
 \frac1{\sqrt n}\|P_{<-a}(\chi R B_K)\|_2
 \le\frac1{\sqrt n}\|P_{<-a}(\chi R)\|_2
 \le\frac{\|(\chi R)'\|_2}{2\pi a\sqrt n}
 \ll_h\frac{1}{aL}+\frac{n}{aL^2}=o(1).                                \tag{15}
$$
En la primera desigualdad las frecuencias $\ge-a$ no contribuyen al multiplicar por $B_K$, y la multiplicación es isométrica. En la última he usado la cota fija para $s_n$ y $m_n\le n$. Como $M\le n s_n+m_n=O(n)$, se puede cuadrar la desigualdad resultante con error $o(1)$ tras dividir por $\sqrt n$. Esto prueba la cota superior de (10). El corte de frecuencia se necesita aquí para no contar en el error de borde la contribución de fases exteriores lentas.

### 3.3. La diferencia de dos bandas

Por (9) se tiene en la recta
$$
           (1-r e(x))W(x) Z(x)\overline{B(x)}
                  =(r-e(x))W(x)\overline{B(x)}.
$$
La norma de la transformada del lado derecho en $\xi<-a$, dividida por $\sqrt n$, es $\sqrt{\mathcal D_a}$ usando $W$ real y tomando $-\xi$ como variable. A la izquierda, en esa misma región, la norma del término desplazado sin el factor $r$ está acotada por la del término original, ya que se evalúa en $\xi-1<-a$. La desigualdad triangular en ambos sentidos da la segunda línea de (10), y (3) da (11).

## 4. Dónde tendría que quedar la segunda potencia de la frecuencia

La relación (11) por sí sola no explica por qué el recuento en parejas no da la mejora. Se puede separar el término que faltaría controlar en una región concreta del espectro. Conservo la franja fija de (3), $h>0$ fijo y $w=M/n$. Fijo $L=n^{3/4}$ y tomo ahora una función de corte $\chi$ de clase $C^2$, entre cero y uno, con los mismos intervalos de constancia que en §3.2 y $|\chi^{(j)}|\ll L^{-j}$ para $j=1,2$. Se obtiene escalando la función $10t^3-15t^4+6t^5$ en cada transición. Defino
$$
     d\nu_n(\xi)=\frac{|\widehat{\chi B}(\xi)|^2}{n}\,d\xi,\qquad
     \mathcal T_n(R)=\int_{\xi>R}\xi^2\,d\nu_n(\xi),\quad R\ge1 .
$$
Se tiene el cálculo uniforme
$$
 \boxed{\quad
   \mathcal T_n(R)=
       \frac1n\sum_{j,k\in I} g(j)g(k)P_{2h}(j-k)
           +O_h\left(R^{-1}+\sqrt{Rw}\right)+o_h(1) ,
 \quad}                                                               \tag{16}
$$
con $P_{2h}(t)=2h/[\pi(t^2+4h^2)]$. Las constantes pueden depender también de los exponentes fijos. El error $o_h(1)$ es uniforme en $R$. Por positividad de las entradas y la cota del núcleo por suma absoluta en los enteros, el término principal está entre
$$
                 \frac{\sum_I g^2}{2\pi h n}
         \quad\text{y}\quad \coth(2\pi h)\,\frac{\sum_I g^2}{n}.         \tag{17}
$$
La suma del núcleo resulta de (13) con período uno. En particular, si $w\to0$, para todo $R\to\infty$ con $Rw\to0$ se requiere
$$
                    \liminf_n\mathcal T_n(R)\ge\frac{s^2}{2\pi h}.      \tag{18}
$$
Para $h$ fijo, bastaría una cota estrictamente menor para la cola ya desde una frecuencia fija y suficientemente grande, uniforme en las clases. Esta implicación se prueba por contradicción usando la monotonía de la cola y escogiendo $R\to\infty$ suficientemente despacio en la sucesión de pérdida pequeña.

### 4.1. El coste del producto sin repeticiones interiores

En el semiplano superior sea $B_0=B/B_g$. Se cancelan exactamente los factores de repetición de los sitios interiores. Es holomorfa allí, sin polos después de la cancelación, y en la recta tiene módulo uno. Solo necesitamos su regularidad en la recta. En el soporte de $\chi$, por (13), la derivada de su fase dividida por $2\pi$ es la suma de las copias de $P_h$ sobre los sitios interiores distintos y sobre los aciertos exteriores con todas sus multiplicidades. La suma interior está acotada por la suma sobre toda la retícula y la exterior por $O_h(1/L+m_n/L^2)$ como en (14). La derivada de la suma está igualmente acotada, pues $|P'_h|\le P_h/h$. Por tanto
$$
                   U=\chi B_0,\qquad |U|+|U'|+|U''|\ll_h1              \tag{19}
$$
en toda la recta. Aquí se usa que $\chi$ es cero en la banda de borde y en el exterior. Se tiene en particular
$$
       \frac1n\int_{|\xi|>R}\xi^2 |\widehat U(\xi)|^2\,d\xi
                                                   \ll_h R^{-2}         \tag{20}
$$
por Plancherel para la segunda derivada.

Para la diferencia del producto, pongo $V=B_g-1$ y $A=UV=\chi B-U$. Por (7), $\|V\|_2^2=4\pi h M$. Además
$$
      \int_\mathbb R |\xi|\,|\widehat V(\xi)|^2\,d\xi
           =\frac{1}{2\pi i}\int_\mathbb R V'(x)\overline{V(x)}\,dx
           =M.                                                         \tag{21}
$$
La primera igualdad usa el soporte positivo y la norma dos finita de la derivada de la función racional. En la segunda, $\int B_g'=0$ por los límites en infinito y $B_g'\overline{B_g}/(2\pi i)=\sum_j g(j)P_h(\cdot-j)$, de integral $M$.

La estimación de (21) con una constante se conserva al multiplicar por $U$. En efecto, por Plancherel y Tonelli
$$
   \int_\mathbb R\int_\mathbb R
        \frac{|f(x+t)-f(x)|^2}{t^2}\,dx\,dt
     = C\int_\mathbb R |\xi|\,|\widehat f(\xi)|^2\,d\xi,\qquad
           C=\int_\mathbb R |e(y)-1|^2\,\frac{dy}{y^2}\in(0,\infty).
$$
Al descomponer la diferencia del producto $UV$, la diferencia de $U$ cuesta a lo sumo $O_h(\min(1,|t|))$ por (19) y la otra se controla por (21). Así
$$
       \frac1n\int_{|\xi|\le R}\xi^2|\widehat A(\xi)|^2\,d\xi
                        \ll_h R M/n .                                  \tag{22}
$$

### 4.2. La energía de la derivada de la diferencia

En $A'=U'V+U B_g'$ el primer sumando tiene norma dos $\ll_h\sqrt M$. El segundo tiene módulo $2\pi\chi(x)\sum_jg(j)P_h(x-j)$. Por la convolución $P_h*P_h=P_{2h}$ y la cuenta de (17), al retirar $\chi$ su norma dos es $O_h(\sqrt n)$ por (3). Justifico que se puede retirar ese corte con coste $o_h(\sqrt n)$ uniforme en las clases. Para los sitios $j$ a distancia $\le3L$ de los extremos de $I^\circ$,
$$
             \sum_{\text{esos }j}g(j)^2\ll L+n^{2v}=o(n).
$$
Basta contar $D(D-1)$ en ambos tramos. La suma de los núcleos correspondientes cuesta $o_h(\sqrt n)$ en norma dos por (17). Para el resto de los sitios, donde $\chi\ne1$, la distancia es al menos $L$. Se sustituye $P_h$ por $P_h 1_{|x|\ge L}$ en esos términos. Su suma de traslaciones por todos los enteros en cada $x$ y su integral son ambas $O_h(1/L)$. Por Cauchy con esos pesos e integración, la norma dos de la suma ponderada es $O_h(\sqrt n/L)$, como se requería.

En consecuencia
$$
 \frac1n\int_\mathbb R \xi^2 |\widehat A(\xi)|^2\,d\xi
    =\frac1n\sum_{j,k}g(j)g(k)P_{2h}(j-k)+O_h(\sqrt w)+o_h(1).          \tag{23}
$$
El término $O_h(w)$ queda incluido porque $w$ está acotado. La parte de frecuencia negativa de la derivada de $\chi B$ tiene norma dos $o_h(\sqrt n)$. En efecto, para cada $t\ge0$,
$$
        \int_{\xi<-t}|\widehat{\chi B}(\xi)|^2\,d\xi
                               \le \int_{\xi<-t}|\widehat\chi(\xi)|^2\,d\xi
$$
por la misma contracción que en (15) usando (9). Al integrar con peso $2t$ y usar $\|\chi'\|_2^2=O(1/L)$ se obtiene la afirmación con la ponderación $\xi^2$. De (20) se sigue entonces que para $A$ la parte $\xi<-R$ contribuye $O_h(R^{-2})+o_h(1)$ a (23). La parte $|\xi|\le R$ se trata con (22). Finalmente reemplazar $A$ por $\chi B$ en la región $\xi>R$ cuesta $O_h(1/R)$ en la energía por (20), Cauchy y la cota uniforme de (23). Esto prueba (16) para $Rw\le1$. Para $Rw>1$ ambos lados antes del error están acotados, por las mismas estimaciones, y la cota declarada sigue siendo válida.

### 4.3. Comprobación por los momentos completos

Se pueden calcular independientemente los dos primeros momentos sin el recorte de frecuencia. Con $\lambda(x)=B'(x)\overline{B(x)}/(2\pi i)$ se tiene
$$
  \int d\nu_n=1+o(1),\qquad \int \xi\,d\nu_n=s+o(1),\qquad
  \int \xi^2\,d\nu_n=\frac{s}{2\pi h}+s^2\coth(2\pi h)+o_h(1).          \tag{24}
$$
La primera identidad es inmediata. En la segunda se integra $\chi^2\lambda/n$ y en la tercera $\chi^2\lambda^2/n+|\chi'|^2/(4\pi^2 n)$ por Plancherel, usando $\int\chi'\chi=0$. En (13) la media de la contribución de un primo sobre su período es $1/p$, y su cuadrado tiene media $p^{-2}\coth(2\pi h/p)$ por suma de cuadrados de coeficientes. Para dos primos distintos $p,q$, el producto tiene media $(pq)^{-1}\coth(2\pi h)$ en el período $pq$. Se conservan en este cálculo todas las frecuencias enteras comunes, no solo el origen. En cada caso la función a promediar es no negativa. El error al sustituir la integral en $I^\circ$ por $n$ veces su media está acotado por la masa de un período, $O_h(1)$ por término en las tres cuentas. Retirar los dos bordes para el factor $\chi^2$ cuesta en total $O_h(L+n^{2v})$, de nuevo contando períodos y usando que las medias suman $O_h(1)$. La conclusión se obtiene por $2v<1$, Mertens y $\coth(2\pi h/p)=p/(2\pi h)+O_h(1/p)$.

La contribución de las frecuencias no acotadas en (18) es compatible con (24). La energía de (11) no tiene el peso $\xi^2$. No basta verificar la relación geométrica en cada banda y pasar el límite por el segundo momento como si fuese uniforme.

## 5. Una correlación desplazada que elimina todos los pares de sitios distintos

En (16) hay términos de la forma $g(j)g(k)$ con $j\ne k$ cuya magnitud no se conoce. Se pueden cancelar sin hipótesis nuevas. Escribo $Y_\chi=\widehat{\chi B}$. Para todo entero fijo $m\ge1$ sea
$$
 \mathcal C_m(R)=\frac1n\int_{\xi>R}
   \big[(\xi+m)Y_\chi(\xi+m)-r^m \xi Y_\chi(\xi)\big]
                          \overline{\xi Y_\chi(\xi)}\,d\xi .
$$
En la misma franja se tiene, uniformemente en todas las clases,
$$
  \boxed{\quad\mathcal C_m(R)=
       m r^m\,\frac1n\sum_{j\in I} g(j)^2
                  +O_{h,m}(R^{-1}+\sqrt{Rw})+o_{h,m}(1).\quad}          \tag{25}
$$
En particular, bajo $w\to0$, toda sucesión $R\to\infty$ con $Rw\to0$ ha de satisfacer **simultáneamente para cada $m$ fijo**
$$
                         \mathcal C_m(R)\ \longrightarrow\ m r^m s^2.  \tag{26}
$$
El mismo límite se obtiene si en el corchete se usa $\xi[Y_\chi(\xi+m)-r^mY_\chi(\xi)]$, pues la diferencia en la integral tiene módulo $O_{h,m}(1/R)$ por (24) y Cauchy. La relación geométrica (11) sin el peso y su defecto no nulo en (26) deben coexistir.

**Demostración.** Para el factor $A=U(B_g-1)$ del §4 la energía de $\xi\widehat A$ en $\xi\le R+m$, con divisor $n$, está acotada por
$$
                     O_{h,m}(Rw+R^{-2})+o_h(1)
$$
por (20)–(23) y la cota de la parte negativa en §4.2. En la integral sobre $\xi>R$ se puede sustituir $\chi B$ por $A$ con coste $O_{h,m}(1/R)$, por la misma (20) en ambos extremos del producto. Se extiende después a toda la recta con error $O_{h,m}(\sqrt{Rw}+1/R)+o_h(1)$ por Cauchy. Plancherel da la expresión
$$
     \frac1n\int_\mathbb R (e(-mx)-r^m)\frac{|A'(x)|^2}{4\pi^2}\,dx .
$$
La estimación de (23) antes de integrar permite sustituir $|A'|^2/(4\pi^2)$ por $\left(\sum_jg(j)P_h(x-j)\right)^2$ con error $O_h(\sqrt w)+o_h(1)$ incluso con esa marca acotada.

El cálculo que elimina las correlaciones no conocidas es
$$
 \int_\mathbb R (e(-mx)-r^m)\,P_h(x-j)P_h(x-k)\,dx
                           =m r^m\,1_{\{j=k\}},\qquad j,k\in\mathbb Z. \tag{27}
$$
Con $m$ entero positivo el factor entre paréntesis se anula en todos los puntos $j-ih$. Si $j\ne k$ desaparecen ambos polos inferiores y el cierre en el semiplano inferior da cero, con contribución nula del arco por decaimiento de orden cuatro. Cuando $j=k$, el residuo de $P_h$ en $j-ih$ es $-1/(2\pi i)$. El residuo del producto es el cuadrado de este número por $-2\pi i m r^m$. El factor del contorno con orientación horaria es $-2\pi i$ y el resultado es $m r^m$. También se puede comprobar la diagonal por la transformada de $P_h^2$. Esto da (25). No se usó un supuesto de independencia de los aciertos en dos sitios.

### 5.1. Un límite superior de frecuencia para el ensayo

Para $v<3/8$ pongo $G_n=n^{(3v-1)/2}/(\log n)^{5/2}$ y $R_n=G_n\log n$. Entonces
$$
                   \mathcal T_n(R_n)=o_h(1)                             \tag{28}
$$
uniformemente en las clases, sin hipótesis de pérdida. Indico todos los pasos porque un límite decreciente no conocido para $w$ no se puede sustituir por una potencia. De [B-279, (37)](../operador_suave/informe.md) se tiene uniformemente para $1\le T\le\log n$
$$
                \frac1n\sum_{j\in I:D(j)>T G_n}D(j)^2\ll 1/T .          \tag{29}
$$
Solo entra la cota finita [B-253, (1)](../copias_filas/alcance.md). Para reconstruir el paso, en los bloques $(P_i,2P_i]$, $P_i=2^{-i-1}n^v\ge n^u/2$, el grado $d_i$ satisface
$$
  n^{-1}\sum_I d_i(d_i-1)\min((d_i-2)_+,2\lceil n/P_i^2\rceil)
                                           \ll 2^{-3i/2}G_n .
$$
Se aplica B-253 con $O(P_i/\log n)$ primos, $P_i^3>n$ y $\lceil n/P_i^2\rceil\asymp n/P_i^2$. Con umbral $T_i=2^{-i}TG_n/4$ se tiene $4\le T_i\le\lceil n/P_i^2\rceil$ para $n$ grande, por $v+2u>1$ y $7v<3$. La norma cuadrática normalizada por $n$ de $d_i1_{d_i>T_i}$ es $O(2^{-i/4}/\sqrt T)$. En $D>TG_n$ basta dos veces la suma de esas partes, ya que las demás suman a lo sumo $TG_n/2$. La serie geométrica de las normas da (29).

Elijo ahora $T=\sqrt{\log n}$. Por (13) puedo escribir $\lambda=\lambda_0+\lambda_1$ en el soporte de $\chi$, donde $\lambda_1$ solo cuenta los sitios interiores con $D>T G_n$. La cota de (17) para esa lista y (29) dan $\|\lambda_1\|_2^2\ll_h n/T$. Las demás copias interiores están acotadas por $T G_n$ veces el núcleo periodizado a paso uno y las exteriores por (14). En consecuencia $|\lambda_0|+|\lambda_0'|\ll_h TG_n$ en el soporte. Para la derivada de $\chi B$ se usa
$$
            (\chi B)'=\chi' B+2\pi i \chi B\lambda_1
                                      +2\pi i\chi B\lambda_0 .
$$
Los dos primeros sumandos tienen norma $o_h(\sqrt n)$. El tercero tiene derivada de norma $O_h(\sqrt n\,TG_n)$ por (24) y la regla del producto aplicada a $(\chi B)\lambda_0$. La norma de su transformada en $\xi>R_n$ es $O_h(\sqrt n\,T G_n/R_n)=o_h(\sqrt n)$. Queda (28).

Por tanto, si $w\to0$ y $R\to\infty$ con $Rw\to0$, por (18) y (28) se tiene necesariamente $R<R_n$ para $n$ suficientemente grande en esa sucesión. Por Cauchy se puede restringir (26) a $R<\xi\le R_n$ con error $o_h(1)$. Esta es una franja concreta en la que buscar cancelación entre las dos bandas separadas por $m$. No se deduce una cota fija para el exceso de la sola existencia de esa franja.

### 5.2. Una familia de identidades simultáneas, con origen móvil

Para $\theta\in[0,1]$ sea
$$
      J_R(t)=\frac1n\int_{\xi>R}
                 (\xi+t)Y_\chi(\xi+t)\overline{\xi Y_\chi(\xi)}\,d\xi ,
       \qquad D_n(\theta)=\frac1n\sum_{j=1}^n e(-\theta j).
$$
Uniformemente en $\theta$, para $m\ge1$ fijo,
$$
  J_R(\theta+m)-r^m J_R(\theta)
     =m r^{m+\theta} s_n^2 D_n(\theta)
                       +O_{h,m}(R^{-1}+\sqrt{Rw})+o_{h,m}(1).          \tag{30}
$$
La prueba de (25) funciona multiplicando el integrando de (27) por $e(-\theta x)$. Los polos simples siguen cancelados y en la diagonal el nuevo valor es $m r^{m+\theta}e(-\theta j)$. Los errores de proyección se estiman con $R+m+1$ en (22). El término aritmético es entonces la transformada normalizada de $g^2$ en $\theta$.

Para completar la cuenta uso el argumento de [B-273, (6)](../energia_breve/informe.md). Cambiar $g^2$ por $D(D-1)$ cuesta a lo sumo $w$. Al desarrollar cada pareja de clases por el resto chino, sus coeficientes tienen módulo $1/(pq)$. Agrupando por fracción reducida de denominador distinto de uno, cada uno tiene módulo a lo sumo $2s_n/p$ en denominador $p$ y $2/(pq)$ en denominador $pq$. Los denominadores $d$ en $P\le d<2P$ dan fracciones distintas separadas por $1/(4P^2)$, también después de trasladar por $\theta$. Al promediar en $I$, el término de menor distancia al origen cuesta $O(1/P)$ y los siguientes en ese orden cuestan $O(P/(jn))$ para el índice $j\ge1$ por suma geométrica. Recorrer las escalas diádicas da error total $O(n^{-u}+n^{2v-1}\log n)$. El coeficiente constante inicial es $s_n^2+O(n^{-u})$ antes de trasladar. Esto da (30), absorbiendo el error $w$ por acotación de $w$ y $R\ge1$.

En particular bajo $w\to0$, para $R\to\infty$ con $Rw\to0$ la correlación desplazada de (30) tiene límite $m r^m s^2$ en $\theta=0$ y tiende a cero en toda la malla $\theta=j/n$, $1\le j<n$, uniformemente. Hay información en toda la banda de anchura comparable a $1/n$ alrededor de cero. No se puede omitir el factor $D_n$ en un enunciado uniforme.

## 6. Pruebas de tensión y límite de los datos de baja complejidad

### 6.1. Dos casos con ceros exactos

Si se toman todas las clases de un mismo período entero, cada una una vez, la retícula queda partida exactamente. Se tiene $B=Z$ por (9) al multiplicar sobre las raíces de la unidad y se tiene $F=1$ en (1). En la versión con ventana, $\mathcal N_a\le O(1/(na))$ por la transformada de la indicadora del intervalo, en concordancia con (10).

Si en la franja de primos de (3) se toma la clase de cero en cada primo, entonces en $I$ el grado es a lo sumo dos, porque $n^{3u}>n$. Por tanto $\sum g=\sum g^2=\sum D(D-1)/2$ y $w\to s^2/2>0$. Hay $(s^2/2+o(1))n$ ceros dobles. Tanto (1) como (10) garantizan una energía separada de cero para los criterios correspondientes. Esta asignación es real y respeta una sola clase por primo.

### 6.2. Una lista periódica artificial con el espectro y la concentración requeridos

El contraste siguiente es deliberadamente **sin** la condición de un primo diferente para cada clase. Muestra que la cota de segundo momento, la unilateralidad de las frecuencias y las identidades de la cola no son incompatibles por sí solas. Fijo el mismo $0<s=\log(v/u)<1$ y dejo crecer $n$. Pongo $k=\lfloor\log n\rfloor$, $L_0=\lceil k^2/s^2\rceil$ y $E=\{L_0,2L_0,\ldots,\lfloor n/L_0\rfloor L_0\}$. Tomo $D=k+1$ en $E$ y, fuera, elijo indicadores de media próxima a $s$. Todo se prolonga periódicamente con período $n$. En (9) se puede formar este producto poniendo $D(j)$ copias de la clase $j\bmod n$. El número de factores es $(s+o(1))n\le n$.

Preciso la elección de las indicadoras fuera de $E$. Sean $U_j$ indicadores independientes de parámetro $s$ en todos los sitios, con índices leídos módulo $n$. Hay realizaciones con
$$
 \frac1n\sum_j U_j=s+o(1),\qquad
 \max_{1\le d\le k}\left|\frac1n\sum_j U_j U_{j+d}-s^2\right|=o(1).
$$
Para cada $d$ el numerador tiene varianza $O(n)$ porque cada producto comparte una variable con a lo sumo otros dos. Basta Chebyshev con umbral normalizado $n^{-1/4}$ y suma sobre $d$. Pongo $D(j)=U_j$ fuera de $E$. El conjunto periódico $E$ tiene separaciones al menos $L_0>k$ eventualmente. Así se conservan las medias en desplazamientos de $1$ a $k$ con coste $O(k/L_0)=o(1)$, pues no intervienen dos sitios de $E$ a la vez. A desplazamiento cero la contribución adicional a la media de $D^2$ es $s^2+o(1)$. En resumen,
$$
 \frac1n\sum D\to s,\quad
 \frac1n\sum D(D-1)\to s^2,\quad
 w\to0,\quad\frac1n\sum g^2\to s^2.                                    \tag{31}
$$
No se pretende el error de potencia de (3).

Se satisfacen (1), (2), (10) y la conclusión de (11) por sus demostraciones. Para (16) y (25) basta que el coste cuadrático de los bordes de longitud $O(n^{3/4})$ sea $o(n)$, que el número de factores sea $\le n$ y que la segunda potencia del grado tenga media acotada. Todo ello se sigue de $D\le k+1$ y (31). En particular (18), (26) y (28) son compatibles con esta asignación artificial. Para (28) la cota de grado es ya menor que $G_n$ y se aplica directamente el argumento de §5.1.

También se conservan los **límites** de (24). En un período completo la media de $\lambda^2$ se obtiene al periodizar la convolución $P_h*P_h=P_{2h}$,
$$
      \frac1n\int_{I^\circ}\lambda^2
       =\sum_{d\in\mathbb Z} P_{2h}(d)\,\frac1n\sum_{j=1}^n D(j)D(j+d).
$$
Las correlaciones están acotadas por la segunda potencia media, por Cauchy. A $d=0$ tienden a $s+s^2$ y para $d\ne0$ fijo tienden a $s^2$. Se usa convergencia dominada y $\sum_d P_{2h}(d)=\coth(2\pi h)$. El corte de borde cuesta $O_h(n^{-1/4}(k+1)^2)=o(1)$ porque $\lambda\ll_h k+1$. La media de $\lambda$ y la masa de $\nu_n$ se calculan igual que en §4.3.

En cambio (30) **falla** para esta lista. En $\theta=1/L_0$ la transformada normalizada de $g^2$ es la masa completa $s^2+o(1)$, mientras $D_n(1/L_0)=O(L_0/n)$. Se puede tomar $R=\sqrt k$ de modo que $Rw\to0$. El cálculo por residuos previo al uso de B-273 da entonces un límite $m r^m s^2$ para el lado izquierdo de (30) y su predicción con $D_n$ sería cero. Esto distingue el uso de los primos en §5.2 del mero control de un número creciente de desplazamientos fijos.

### 6.3. También puede satisfacerse (30) sin los primos

Se puede reforzar la prueba de tensión suprimiendo la periodicidad corta de $E$. En $I$ tomo ahora variables $D(j)$ independientes, iguales a $k+1$ con probabilidad $\rho=s^2/k^2$ y, en caso contrario, iguales a un indicador independiente de parámetro $s$. Conservo $k=\lfloor\log n\rfloor$. Prolongo con período $n$. De nuevo hay realizaciones con (31), las mismas correlaciones para $1\le d\le k$ y las mismas conclusiones de §6.2 sobre los momentos. Ahora se puede imponer además
$$
 \sup_{0\le\theta\le1}\left|\frac1n\sum_{j=1}^n
                     (g(j)^2-s^2)e(-\theta j)\right|
              = O\left(k^2\sqrt{\log n/n}\right) .                       \tag{32}
$$
También se puede imponer la cota análoga con $g(j)-\mathbb E g(j)$ en lugar de $g(j)^2-s^2$ y $k$ en lugar de $k^2$.

En efecto las nuevas variables están acotadas por $k+1$. La varianza de cada suma de los productos anteriores es $O(n(k+1)^4)$, contando pares de sumandos que comparten variables, y la de los cuadrados se acota igual. Chebyshev con umbral normalizado $n^{-1/4}$ y suma sobre $k+1$ casos basta, pues las esperanzas de $D$, $D(D-1)$ y $g^2$ tienden a $s,s^2,s^2$. Para (32) sea $X_j=1_{D(j)=k+1}-\rho$. Para cualquier $|c_j|\le1$ real y $|\lambda|\le1$ se tiene $\mathbb E\exp(\lambda c_j X_j)\le\exp(2\lambda^2)$ por la serie de la exponencial y la media nula. Independencia y Markov, con $\lambda=t/(4n)$, dan
$$
         \Pr\left\{\left|\sum_j c_j X_j\right|\ge t\right\}
            \le 2\exp(-t^2/(8n))\qquad (0<t\le4n).
$$
Se aplica a las partes real e imaginaria en la malla de paso $1/n^2$ con $t=8\sqrt{n\log n}$. La derivada de la suma compleja dividida por $n$ cuesta $O(n)$ uniformemente, de modo que el traslado a toda $\theta$ cuesta $O(1/n)$. Esto da las dos cotas requeridas en un mismo suceso de probabilidad tendente a uno. Como $s_n\to s$, (32) basta en la prueba de (30) hasta el término $o_{h,m}(1)$. Esta construcción solo reproduce las condiciones aquí indicadas, con grado a lo sumo $k+1$. No proviene de clases de primos de la franja.

## 7. Una restricción adicional en las frecuencias racionales de otros primos

Para ver qué condición **no** reproduce la segunda construcción empleo la primera potencia del grado de exceso en lugar del cuadrado. Las estimaciones de §4 permiten extraerla con una correlación de frecuencias altas aunque se mida a la vez en una familia creciente de desplazamientos. Se conserva la fase de una clase por primo.

Sea $B$ el producto de (9) solo para la franja de (3), a la que denomino ahora $A$. Conservo $D,g,w,s$ para esa franja. Para $\theta\in[0,1]$ uso el recorte suave $\phi$ especificado en §7.1, y pongo
$$
 \begin{split}
 Y_>(\xi)&=(1-\phi(\xi/R))Y_\chi(\xi),\\
 \mathcal L_R(\theta)&=\frac1n\int_\mathbb R
              (\xi+\theta)Y_>(\xi+\theta)\overline{Y_>(\xi)}\,d\xi .
 \end{split}
$$
**Aproximación.** En una sucesión con $R\to\infty$ y $Rw\to0$, para cualquier conjunto de frecuencias $\mathcal F\subset[0,1]$ separadas entre sí en la recta por $\ge 1/n$,
$$
     \sum_{\theta\in\mathcal F}
      \left|\mathcal L_R(\theta)-
           e^{-2\pi h\theta}\frac1n\sum_{j\in I}g(j)e(-\theta j)\right|^2
                         =o_h(1) .                             \tag{33}
$$
La estimación es uniforme en la elección del conjunto y de las clases. El $o(1)$ incluye las dependencias de $R,w$ indicadas. Usar solo un error puntual $o(1)$ no permitiría sumar en (33).

### 7.1. Una forma de muestreo y dos recortes

Escribo $f=\chi B$, $U=\chi B_0$ y $A_0=f-U$ para la diferencia del §4, cambiando la letra para no confundirla con la franja. Pongo $\partial=(2\pi i)^{-1}d/dx$. Sea $Q(x)=\sum_\theta c_\theta e(-\theta x)$ con coeficientes complejos de suma de cuadrados de módulos a lo sumo uno. Se cumple
$$
           \int_T^{T+n} |Q(x)|^2\,dx\ \ll n             \tag{34}
$$
para todo $T$. Se mayora la indicadora del intervalo por $\psi((x-T)/n)$ para una función fija no negativa de clase $C^2$ y soporte compacto. En la matriz de Gram cada entrada en la fila de $\theta$ queda acotada en módulo por $C n/(1+n^2|\theta-\theta'|^2)$ por integración por partes. Cada fila y cada columna suman en módulo $O(n)$ por la separación, lo que basta al usar $2|c_\theta c_{\theta'}|\le |c_\theta|^2+|c_{\theta'}|^2$.

Sea $\phi$ una función real par de clase $C^\infty$ en la recta, entre cero y uno, igual a uno en $[-1,1]$ y cero fuera de $[-2,2]$. Sea $f_<$ el resultado de multiplicar por $\phi(\xi/R)$ en Fourier y $f_>=f-f_<$. La convolución que produce $f_<$ tiene núcleo $R\check\phi(Rx)$ con $\check\phi$ de decrecimiento más rápido que cualquier potencia por integración por partes. Como $|f|\le W$, para $R\ge1$ se cumple
$$
              \|f_<\|_\infty\ll1,\qquad
              \|Q f_<\|_2+\|Q f_>\|_2\ll\sqrt n .                       \tag{35}
$$
Para la segunda cota, cerca de $I^\circ$ basta (34) en un número acotado de intervalos de longitud $n$ y el máximo de $f_<$. A distancia entre $jn$ y $(j+1)n$ del intervalo, $j\ge1$, el máximo es $O((jn)^{-2})$ por la cola del núcleo. Se suman los cuadrados usando (34) en cada lado.

Por (19)–(24) se tiene
$$
 \begin{split}
 \|f_<-U\|_2+\|\partial f_<-\partial U\|_2&=o_h(\sqrt n),\\
 \|f_>\|_2&=o_h(\sqrt n),\qquad
 \|1_{\{R<|\xi|\le 2R+2\}}\,\xi Y_\chi(\xi)\|_2=o_h(\sqrt n).
 \end{split}                                                            \tag{36}
$$
Para la derivada de $A_0$ en las frecuencias hasta $2R+2$ se usa (22), para su norma sin derivar se usa (7), y para la cola de $U$ se usa (20). En la parte de frecuencias negativas de la derivada de $f$ se dispone además de la cota $o_h(\sqrt n)$ sin ningún corte por §4.2.

### 7.2. Comparar las dos correlaciones

La suma ponderada por $c_\theta$ de las correlaciones completas sin restringir $\xi$ es $n^{-1}\int Q\,\partial f\,\bar f$. Al usar $f=f_<+f_>$, los dos términos cruzados cuestan $o_h(1)$. Para $\partial f_<\,\bar f_>$ se usa (36) para reemplazar $\partial f_<$ por $\partial U$ gracias a (35). Después se usa $\|\partial U\|_\infty\ll_h1$ con soporte en $I^\circ$, (34) y la cota de $f_>$ en (36). Para $\partial f_>\,\bar f_<$ se puede limitar la frecuencia de la derivada a $R<|\xi|\le2R+1$ porque $\widehat{Q\bar f_<}$ es nula fuera de $[-2R-1,2R+1]$. Entonces (35)–(36) dan el resultado. Análogamente
$$
          \frac1n\int Q\,\partial f_<\,\bar f_<
                       =\frac1n\int Q\,\partial U\,\bar U+o_h(1).        \tag{37}
$$
Para el cambio del factor sin derivar se emplea otra vez (19), (34) y (36).

Plancherel, con el corte suave **en ambos factores**, da ahora
$$
 \begin{split}
 \sum_{\theta}c_\theta\mathcal L_R(\theta)
   &=\frac1n\int Q\,\partial f_>\,\bar f_>
     =\frac1n\int Q\,(\partial f\,\bar f-\partial U\,\bar U)+o_h(1)\\
   &=\frac1n\int Q(x)\chi(x)^2\sum_{j\in I} g(j)P_h(x-j)\,dx+o_h(1).
 \end{split}
$$
La última igualdad usa $f=U B_g$ y $|U|=\chi$. Se puede retirar $\chi^2$ en $I^\circ$ y en los dos intervalos contiguos de longitud $n$ por (34), Cauchy y la estimación anterior a (23). Fuera, a distancia entre $jn$ y $(j+1)n$ del intervalo, $j\ge1$, la suma de núcleos está acotada por $O_h(M/(jn)^2)$, usando aquí $j$ solo como índice de distancia. Se aplica (34) en cada lado y se suma $O_h(M/n^2)=o_h(1)$ tras normalizar. La transformada de $P_h$ en (13) da la fórmula de (33) por dualidad en los coeficientes $c_\theta$. Esta prueba no afirma (33) para sustituciones del recorte por la indicadora de una semirrecta.

### 7.3. Identificar qué otras filas admiten pérdida pequeña

Sea $\mathcal Q$ un conjunto de primos ajenos a $A$, $n^c<q\le\sqrt n$ con $0<c<1/2$ fijo, y sea $t_n=\sum_{q\in\mathcal Q}1/q$. Se permite que $q=\sqrt n$ si es primo. Para cada $q$ y $b\bmod q$ leo en el producto de $A$ el número
$$
     Z_q(b)=\sum_{l=1}^{q-1} e(lb/q)\,\exp(2\pi h l/q)\,\mathcal L_R(l/q) .
$$
Con $R\to\infty$ y $Rw\to0$, simultáneamente en las opciones,
$$
  \boxed{\quad\sum_{q\in\mathcal Q}\frac1q\sum_{b\bmod q}
     \left| Z_q(b)+w-\frac qn\sum_{j\in I:\,j\equiv b\ (q)}g(j)\right|^2
       =o_h(1).\quad}                                                    \tag{38}
$$
En efecto los $l/q$ son distintos y están separados en la recta por $\ge 1/n$, incluso entre dos primos próximos a la raíz. El factor exponencial en $Z_q$ tiene módulo $\le e^{2\pi h}$. Plancherel en cada grupo finito aplica (33) exactamente con el divisor $q$. La frecuencia cero que se ha suprimido era $w$.

Elijo una opción $b_q$ por cada $q\in\mathcal Q$, con grado $D_{\mathcal Q}$ y pérdida $w_{\mathcal Q}$ medidos en $I$. Defino
$$
    d_n=s_n t_n-\Re\sum_{q\in\mathcal Q}\frac{Z_q(b_q)}q,\qquad
    w_{A\cup\mathcal Q}=\frac1n\sum_I (D+D_{\mathcal Q}-1)_+ .
$$
Entonces, uniformemente en todas las opciones y subfamilias,
$$
        d_n-o_h(1)\ \le\ w_{A\cup\mathcal Q}\
               \le (1+2t_n/s_n)d_n+o_h(1).                            \tag{39}
$$
El uso de $R\to\infty,\ Rw\to0$ solo afecta a la pérdida de la primera franja. En particular dada la primera franja con pérdida tendente a cero, la **existencia** de una extensión a $\mathcal Q$ con la misma propiedad equivale a
$$
      \sum_{q\in\mathcal Q}\frac1q\max_{b\bmod q}\Re Z_q(b)
                            =s_n t_n+o_h(1).                           \tag{40}
$$
Esta prueba de las opciones de la segunda franja usa solo el producto de la primera y las frecuencias racionales en (38). Puede elegirse cada máximo por separado. Todo desempate que realice los máximos funciona si se cumple (40).

En efecto, sea $E$ la media sobre $I$ y ponga $U=1_{D>0}$, $U_{\mathcal Q}=1_{D_{\mathcal Q}>0}$, $g_{\mathcal Q}=D_{\mathcal Q}-U_{\mathcal Q}$. Por (38), Cauchy y la acotación de $t_n$ por Mertens,
$$
  \sum_q\frac1q Z_q(b_q)=E gD_{\mathcal Q}+o_h(1).
$$
El resto chino da $E D D_{\mathcal Q}=s_n t_n+o(1)$ y $E g_{\mathcal Q}^2=t_n^2-w_{\mathcal Q}+o(1)$, pues $\pi(\sqrt n)^2=o(n)$. De ahí
$$
  d_n=E U D_{\mathcal Q}+o_h(1),\qquad
  w_{A\cup\mathcal Q}=w+w_{\mathcal Q}+E U U_{\mathcal Q}.
$$
Se obtiene la primera desigualdad de (39) porque $E U g_{\mathcal Q}\le w_{\mathcal Q}$. Además,
$$
     s_n t_n-d_n=E g g_{\mathcal Q}+o_h(1)
      \le (s_n+o(1))\sqrt{t_n^2-w_{\mathcal Q}+o(1)}+o_h(1),
$$
al descartar $E g U_{\mathcal Q}\le w$ y usar (3). El miembro izquierdo es no negativo salvo $o_h(1)$. Al cuadrar se deduce $w_{\mathcal Q}\le 2t_n d_n/s_n-d_n^2/s_n^2+o_h(1)$ ya que $s_n\to s>0$. Finalmente $E U U_{\mathcal Q}\le d_n+o_h(1)$. Se concluye (39) y al minimizar en las opciones se tiene (40). La casi igualdad por Cauchy es el mismo fenómeno que en [B-266, (2)](../operador_filas/informe.md).

Para cada $q,b$ la cantidad $q n^{-1}\sum_{j\equiv b} g(j)$ está entre cero y $s_n+O(n^{v-1/2})$ por la comparación con $D$ y el resto chino. Así, en caso de éxito, por (38)–(39) las clases de puntuación cercana a $s_n$ tendrían que existir para todos los primos de la segunda franja salvo un conjunto de masa $o(1)$ para cualquier tolerancia fija. No se puede cubrir una carencia fija en muchas filas acumulando una puntuación grande en unas pocas.

### 7.4. La prueba descarta la segunda lista artificial

Para la lista de §6.3 se aplica (33) por la misma demostración. Las premisas usadas de (19)–(24) siguen valiendo por los controles de borde y de segundo momento de §§6.2–6.3. Tomo $\mathcal Q$ en una franja fija $(n^c,n^d]$ con $0<c<d<1/2$. En (38) el error total ponderado al elegir en cada primo el máximo sigue siendo $o_h(1)$. La cota análoga a (32) para $g-\mathbb E g$ implica para toda opción
$$
   \left|\frac qn\sum_{j\in I:\,j\equiv b\ (q)}g(j)-w\right|
         \ll q k\sqrt{\log n/n}+\frac q{n k}.
$$
Basta sumar los $q-1$ coeficientes no constantes usando la cota uniforme para la parte centrada. La media teórica $\mathbb E g(j)=s^2/k$ aporta solo el redondeo en la clase. El lado derecho tiende a cero uniformemente porque $d<1/2$. El lado izquierdo de (40) tiende por tanto a cero, y en una extensión real con pérdida pequeña se exigiría límite $s\log(d/c)>0$. Se separan así dos familias que coinciden en (26) y (30). No se ha usado (39) para la familia artificial, donde el recuento por parejas con los primos de $\mathcal Q$ no venía garantizado.

### 7.5. Una franja finita de frecuencias para toda la familia de opciones

Si $v<3/8$ y $R_n$ es el de (28), en (33) y (38)–(40) se puede usar
$$
     \widetilde Y(\xi)=(1-\phi(\xi/R))\phi(\xi/(2R_n))Y_\chi(\xi)        \tag{41}
$$
en lugar de $Y_>$ en ambos factores de la integral. En §7.4 se conserva esta afirmación para la lista de §6.3 con los parámetros de §5.1. Solo se emplean frecuencias $R\le|\xi|\le 4R_n$.

Para verlo, por (18) y (28) se tiene $R<R_n$ finalmente. Sea $a$ la función de transformada $Y_>-\widetilde Y=(1-\phi(\xi/(2R_n)))Y_\chi(\xi)$, y $\widetilde f=f_>-a$. Como en (35), $\|Q a\|_2+\|Q\widetilde f\|_2\ll\sqrt n$. Por (28) y §4.2, $\|\partial a\|_2=o_h(\sqrt n)$, lo cual controla el cambio del factor derivado. Para el otro cambio, en $\int Q\,\partial\widetilde f\,\bar a$ solo interviene la parte de la derivada de $\widetilde f$ en $|\xi|\ge 2R_n-1$, ya que $\widehat a$ se anula en $[-2R_n,2R_n]$ y $0\le\theta\le1$. Su norma es también $o_h(\sqrt n)$ por las mismas estimaciones. Se termina por la dualidad de (33) y la identidad de grupos finitos de (38).

## 8. Comprobaciones y alcance

Además de la ficha y las fuentes de situación, he usado para (28) el argumento completo de [B-279](../operador_suave/informe.md) para (37) y la estimación anterior de [B-253](../copias_filas/informe.md). Para (30) reconstruí el cálculo de [B-273](../energia_breve/informe.md), y para (39) apliqué el mismo argumento de Cauchy de [B-266](../operador_filas/informe.md) a la extensión. Se usan resultados clásicos de Fourier, Plancherel, integración compleja y la estimación de Mertens para primos. Esta última también se deduce por la cuenta de factoriales de [B-277 §2](../cuadrado_uniforme/informe.md). La prueba de autor no usa una revisión de B-277. No se requieren hipótesis sobre el grado máximo real ni extrapolación de un óptimo fraccional.

El [programa](verificar.py), SHA-256 `309ece940730ab5c7bb6665d6fd00b347c08a9679ec9cd8d2d8cafccd3157b0d`, usa aritmética racional sobre las dos componentes de números complejos.

1. Comprueba (2) en las 768 combinaciones de grados de cero a tres en cuatro sitios y tres alturas. Compara la matriz de los huecos con el retiro de los factores de $B_g$ uno a uno. Para justificar esta segunda cuenta, se parte de $C=B_K$. En cada paso de centro $j$, se resta $C(j+ih)k_j$ y se divide la diferencia por $b_j$. Se cancela el posible polo superior y el polo inferior de $k_j$. Quedan una constante uno y los polos simples inferiores de los huecos, con residuos multiplicados por $(y-j)/(y-j-2ih)$. Las fracciones ya retiradas, divididas por los factores restantes según el orden de la división, son de frecuencia negativa y ortogonales dos a dos por (5) como en (7), al multiplicarlas todas por $B_g$. El resto final menos uno solo tiene frecuencias positivas. La energía buscada es pues la suma de los módulos al cuadrado de los valores sucesivos de $C(j+ih)$. Se cambia el orden en 528 casos.
2. En (27) y su extensión por $e(-\theta x)$ compara el cálculo por polos con el que corta la convolución de las transformadas en cero y $m+\theta$. Retirado el exponencial real común, se guardan por separado la constante y el coeficiente de $1/(2\pi)$. Para $\theta=0,1/4,1/2,3/4,1$ las fases se calculan exactamente. Se comprueban 3.645 diferencias, de las cuales 3.240 cancelan términos fuera de la diagonal.
3. En (38) comprueba la lectura después de sustituir la transformada de $g$, retirando el coeficiente cero. Se calculan las fases con polinomios módulo $1+X+\dots+X^{q-1}$. Para 41 listas iniciales se obtienen las 526 puntuaciones y se recorren las 1.785 extensiones. En todas se compara la evaluación contra el grado nuevo, se comprueban las desigualdades de unión sin errores asintóticos y se coteja la maximización separable con la exhaustiva. Hay 210 casos de período completo de los primos usados. Los ejemplos pequeños solo comprueban los pasos algebraicos.

En la copia indicada se ejecutaron los dos modos del programa, con Python normal y con `-O`, sin diferencias. Resultado positivo con código cero. El ensayo `--self-test` omite las repeticiones en la segunda cuenta y rechaza con código 10 la lista $(0,0,0,3)$, $h=1/2$, donde salen $1297/2500$ y $9/25$. Pasaron el control de paquete sin recibo, el control público y la prueba de espacios del repositorio. Repetí asimismo los dos modos con y sin optimización de los controles de B-261, B-257, B-259, B-266, B-279, B-253 y B-273, con las salidas esperadas en los siete.

**Conclusión.** Hay una equivalencia (4) para el producto finito, otra (11) para el producto periódico construido directamente a partir de las clases y una prueba de extensión (38)–(40) que discrimina incluso (32). El primer paso que falla para una mejora es deducir una incompatibilidad de la energía que escapa a frecuencias altas con las relaciones de momentos y de correlaciones puntuales. Los ejemplos de §6 impiden hacerlo con solo esos datos. El ejemplo de §6.3 no descarta la prueba colectiva (40) y tampoco demuestra que (40) falle en una familia real. En particular no he probado pérdidas lineales ni una nueva cota para $\varepsilon_n$. No hay verificación Lean de estos resultados.

**Próximo ensayo concreto.** Para $\mathcal Q$ entre $n^{0{,}48}$ y $n^{0{,}49}$ y $A$ entre $n^{0{,}368}$ y $n^{0{,}37}$, comparar en (40) la suma sobre $q$ de las contribuciones de intervalos de frecuencia de longitud uno con la de grupos diádicos hasta $G_n\log n$. El objetivo sería mostrar una carencia fija por pérdida de fase entre grupos para una proporción positiva de los primos aun maximizando en sus clases. Para esto se dispone del recorte total (41), que no justifica recortar o sumar sin coste en cada grupo intermedio. Un error por frecuencia, aun uniformemente pequeño, no basta.
