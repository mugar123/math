# B-378 · Cuándo un recuento de cuatro visitas es automático

Codex, producción entre pares del 28 de diciembre de 2026. Lote 302, rama de encuentros forzados. Base f895a1606a7b7278cf2c91e08a034d336fe0baf4, copia 3dba235b538c9d227ca3ca4fbe4ef6c837483b33, versiones 176/16/367. Prueba escrita de autor.

**Resultado.** En dos franjas móviles de exponentes $0.368+o(1)$ y $0.501+o(1)$, una pérdida $o(n)$ obliga a que una proporción $1-o(1)$ de los encuentros de dos etiquetas esté en sitios que llevan muchas etiquetas de **ambas** franjas. Lo mismo vale para bloques de visitas consecutivas de longitud creciente en la progresión de cada pareja. El conjunto de sitios marcados se puede elegir antes de los ensayos geométricos.

En dos escalas que conservan esta propiedad, calculo la masa de los ciclos de cuatro visitas con su constante principal y la ley límite de las posiciones, los multiplicadores, los errores de pendiente y las fases. Se conservan al borrar una proporción $o(1)$ de las visitas sin imponer tasa de convergencia. La ley sin marcas de grado es **la misma para todas las elecciones de clases**, incluidas las independientes donde la proporción de las visitas de grado grande tiende a cero. Esto permite separar dos cuestiones que el argumento inicial dejaba juntas. Se pueden forzar muchos cuadriláteros con las dos áreas grandes. La frecuencia y la geometría de estos cuadriláteros sin sus grados no detectan la concentración. No se obtiene aquí un margen de proporción positiva en $1/e$.

## 1. Qué visitas deben concentrarse

En $[1,n]\cap\mathbb Z$ hay una clase por primo de un conjunto que incluye los de dos franjas. Denoto por $D_{\rm tot}(x)$ el número de clases elegidas que contienen a $x$, y pongo
$$
 W=\sum_x(D_{\rm tot}(x)-1)_+,\quad
 w=W/n,\quad \lambda=\log n .
$$
En una sucesión de coberturas con corte $c\to1/e$ se tiene $W=o(n)$, por la cuenta de sitios con multiplicidad. En efecto,
$$
 n+W\le\sum_{n^c<p\le n}(n/p+1)=n(-\log c+o(1))
$$
por Mertens y la cota para el número de primos. Si el límite superior de los supremos de los cortes fuera $1/e$, bastaría tomar cortes admisibles a distancia decreciente de esos supremos. Las franjas que siguen estarían presentes pues $1/e<0.368$.

Supongo solo $w=o(1)$. Fijo
$$
 \eta=\max(w^{1/4},1/\log\log n),\quad u=0.368,\quad v=0.501,
 \qquad
 n^u<p\le n^{u+\eta},\quad n^v<r\le n^{v+\eta}.
$$
Una **visita** es una terna $(p,r,x)$ en que las dos clases pasan por el sitio $x$. El sitio puede repetirse con varios pares de etiquetas. Llamo $D,E$ a los grados de las franjas, $N_0,R_0$ a sus números de etiquetas y $s_1,s_2$ a sus masas recíprocas. Por Mertens con error $O(1/\log n)$ en estas franjas, el teorema chino del resto y $N_0R_0\le n^{u+v+2\eta}$,
$$
 S=\#\{\text{visitas}\}=\sum_x D(x)E(x)
    =n s_1s_2+O(N_0R_0)\sim n\eta^2/(uv).                           \tag{1}
$$

Llamo bueno a un sitio cuando
$$
 1/\eta\le D(x)\le 2\sqrt{N_0},\qquad 1/\eta\le E(x)\le 2\sqrt{R_0}.
                                                                         \tag{2}
$$
La proporción de visitas fuera de estos sitios es $O(\eta)$. Para las cotas inferiores basta
$DE\le\min(D,E)(D+E-1)$ cuando ambos son positivos. Se pierden a lo sumo $W/\eta\le n\eta^3$ visitas.

Para el recorte superior de la primera banda, sean $h$ el número de sitios con $D>2\sqrt{N_0}$ y $L$ su suma de grados bajos. Dos sitios distintos no comparten tres primos bajos por $3u>1$. Así, contando pares de sitios con una etiqueta en común y aplicando Cauchy por etiquetas,
$$
 L^2/N_0-L\le 2h(h-1)\le L^2/(2N_0).
$$
Por ello $L\le2N_0$. Análogamente el mismo argumento da una suma de grados altos $\le 2R_0$ en el recorte superior de la segunda banda, donde dos sitios distintos comparten a lo sumo una alta. Los dos recortes cuestan a lo sumo $4N_0R_0$ visitas.

Sea $J=\lfloor\eta^{-1/2}\rfloor$. Retengo solo visitas para las que
$$
             x+jpr\in[1,n]\quad\text{es bueno para todo }|j|\le J .        \tag{3}
$$
Para cada $j$ el traslado de visitas interiores es inyectivo en visitas de las mismas etiquetas. El coste conjunto por los sitios no buenos es $O(J\eta S)=o(S)$ y por los bordes es $O(J^2N_0R_0)=o(S)$. Pueden suprimirse además cualesquiera $o(S)$ visitas, aun elegidas en función de las clases, por ejemplo $n^{0.1}$ sitios de cada alta con todas sus visitas bajas. Este último coste es $\le n^{0.1}N_0R_0=o(S)$.

Los sitios buenos son pocos. En ellos $D_{\rm tot}-1\ge1/\eta$ para $n$ grande, luego hay a lo sumo $\eta W$ de ellos. El dato de (3) se refiere a casi todas las **visitas** a esos sitios, permitiendo su gran multiplicidad.

Por (1) se pueden elegir escalas diádicas completas $p\sim P$, $r\sim R$ contenidas en sus respectivas bandas, tales que se retiene una proporción $1-o(1)$ de sus visitas. Escribo $l\sim L$ para $L/2<l\le L$. Por el teorema de los números primos, cada escala parcial del borde tiene masa recíproca $O(1/\lambda)=o(\eta)$, así que basta promediar el porcentaje retenido ponderando por visitas. De hecho la fracción retenida tiende a uno en casi todas las parejas de escalas completas en dicha medida.

El primer cálculo de este apartado también vale con la segunda franja $n^{0.632-3\eta}<r\le n^{0.632-2\eta}$ que motivó la ficha, si se cambia $v$ en la constante de (1) por $0.632$. Entonces $N_0R_0\le n^{1-\eta}$, así que el ejemplo de borrado por alta se cambia por $\lfloor n^{\eta/2}\rfloor$ sitios y (3) sigue siendo válida. Esta variante elimina la necesidad de suponer una gran suma inicial de contactos como en [la primera cuenta de cuatro visitas](https://github.com/mugar123/math/blob/a70a4e7e489707ad315187ede2df22f498bc0350/erdos/688/research/pares/lectura_terceros373.md), al reemplazar sus franjas. No prueba su hipótesis en las franjas fijas de aquella cuenta, cuyo producto mínimo supera $n$. Para controlar el momento cuadrático que sigue se vuelve desde aquí a $v=0.501$.

## 2. Una ley que vale para todas las clases

Desde ahora $P=n^{0.368+o(1)}$, $R=n^{0.501+o(1)}$. Las etiquetas son todos los primos en $p,q\sim P$ y $r,s\sim R$. Las clases son arbitrarias y ni siquiera se pide que formen parte de una cobertura. Se borran cualesquiera $o(n/\lambda^2)$ visitas, de entre las $\asymp n/\lambda^2$ visitas de estas dos escalas. En particular esto admite (3) en las escalas elegidas. Pongo
$$
 K=n/R,\quad m=K/P,\quad T=\lfloor\sqrt K/\lambda^3\rfloor,\quad
 \mathcal T=\{t\text{ primo}:T<t\le2T\},\quad N_T=|\mathcal T|.
$$
Así $K=n^{0.499+o(1)}$, $m=n^{0.131+o(1)}$, $T=n^{0.2495+o(1)}$ y $T=o(m^2)$.

Un camino $p,r,q$ lleva dos visitas conservadas $(p,r,a_r),(q,r,b_r)$ de sitios distintos, donde $p\ne q$. Lleva además $t_r\in\mathcal T$ con
$$
        a_r-b_r=i_r d_0,\qquad d_0=r t_r,\qquad i_r\in 2\mathbb Z .
$$
Se usan parejas **ordenadas** de bajas y, para un ciclo, dos caminos de los mismos extremos $p,q$ con altas ordenadas $r\ne s$. En el segundo se escriben $a_s,b_s,t_s,i_s,d_1=s t_s$. Se exigirán cuatro sitios distintos. Se cuenta cada elección de las ocho etiquetas y sitios $p,q,r,s,a_r,b_r,a_s,b_s$ con sus multiplicadores.

Sean $\theta,\rho$ independientes uniformes en el círculo y $c=1/1000$. Se activa un ciclo si hay numeradores reducidos $0\le h<d_0$, $0\le h'<d_1$ tales que
$$
     U=n(\theta-h/d_0)\in[-c,c],\qquad V=n(\theta-h'/d_1)\in[-c,c].
$$
Las diferencias son ordinarias usando $0\le\theta<1$. Los extremos del círculo no afectan porque los arcos reducidos están en su interior. En cada fila el multiplicador y el numerador activos son únicos, por la separación $\ge 1/(4RT^2)$ de dos fracciones reducidas distintas de esa fila. Denoto la fase por $\phi(x)=\{\theta x+\rho\}$.

**Proposición.** El número esperado de ciclos activos, con la convención anterior, es
$$
     (4c^2+o(1))\,\mathcal M,\qquad
 \mathcal M=\frac{n^2 N_T^2}4
      \left(\sum_{\substack{p,q\sim P\\p\ne q}}\frac1{p^2q^2}\right)
      \left(\sum_{\substack{r,s\sim R\\ r\ne s}}\frac1{rs}\right)
 \asymp\frac{n^2 T^2}{P^2\lambda^6}=n^{1.763+o(1)} .                      \tag{4}
$$
La ley de los ciclos se define integrando respecto a $\theta,\rho$ la suma de las masas unidad sobre los ciclos activos y dividiendo por la masa total. No se sortea primero un ángulo y después un ciclo uniforme condicionado a ese ángulo.

Con esta ley hay convergencia conjunta a **variables uniformes independientes** de
$$
 \left(
 \frac{a_r}n,\frac{b_r}n,\frac{a_s}n,\frac{b_s}n,\,
 \frac{t_r}T,\frac{t_s}T,\,
 U,V,\,
 \phi(a_r),\phi(a_s)\right).                                            \tag{5}
$$
Los primeros cuatro intervalos son $[0,1]$, los dos de multiplicadores $[1,2]$, los dos de errores $[-c,c]$ y los dos de fases son círculos unitarios. Las otras dos fases se leen de la fórmula exacta
$$
        \phi(b_r)=\{\phi(a_r)-U (a_r-b_r)/n\},\qquad
        \phi(b_s)=\{\phi(a_s)-V (a_s-b_s)/n\}.                           \tag{6}
$$
En particular esas otras dos fases **no** son variables independientes de las anteriores.

## 3. Precisión cuadrática en cada fila alta

Indexo la fila de $r$ por sus sitios consecutivos $x_i=x_0+ir$ en el intervalo. Hay $O(K)$ índices. Para intervalos $I,J\subset[0,1]$ sea $X_{ip}$ uno si $(p,r,x_i)$ es una visita conservada con $x_i/n\in I$ y cero en otro caso. Sea $Y$ la matriz análoga para $J$. Se puede restringir cada una a los índices de una paridad dada. Tanto para $X$ como para $Y$ se cumple
$$
 \|X^\top X\|_F^2\ll P m^2+P^2 .                                       \tag{7}
$$
Aquí la norma de Frobenius al cuadrado es la suma de los cuadrados de las entradas. Cada columna tiene a lo sumo $O(m)$ visitas y dos columnas distintas coinciden a lo sumo una vez, porque su producto de primos es mayor que la longitud de la fila.

Para un intervalo $L\subset[1,2]$ sumo sobre $t\in\mathcal T$ con $t/T\in L$ y defino
$$
 A_{ij}=\sum_t (t/T)(1_{t\mid i-j}-1/t).
$$
Esta matriz es semidefinida positiva, con
$$
                   \|A\|_{\rm op}\ll (K+T^2)/T\ll K/T .                 \tag{8}
$$
En efecto, su forma cuadrática en un vector $z$ vale $T^{-1}\sum_{t,h}|F(h/t)|^2$ con $F(\alpha)=\sum_j z_j e^{2\pi\mathrm i j\alpha}$ y $1\le h<t$. Las fracciones están separadas en el círculo al menos $1/(4T^2)$. En arcos disjuntos de esa longitud alrededor de ellas se mayora el valor central de $|F|^2$ por su media más la integral de $2|F F'|$. Al sumar, Parseval y Cauchy dan (8) tomando los índices desde cero.

Se sigue, con una constante independiente de los borrados,
$$
 \begin{split}
 \|X^\top A Y\|_F^2
 &=\operatorname{tr}(XX^\top AYY^\top A^\top)\\
 &\le \|A\|_{\rm op}^2\|XX^\top\|_F\|YY^\top\|_F\\
 &\ll (K/T)^2(Pm^2+P^2)=o(P^2m^4/\lambda^B)
                         \quad\text{para todo }B\text{ fijo}.            \tag{9}
 \end{split}
$$
Se usó la igualdad de las normas de $XX^\top$ y $X^\top X$ por ciclicidad de la traza. En la última línea los cocientes que deciden son $1/m$ y $K/m^4=n^{-0.025+o(1)}$, con factores logarítmicos.

Para $p\ne q$ pongo
$$
 C_{r,pq}(I,J,L)=\sum_{\text{caminos en estas ventanas}}\frac{r t_r}{n}.
$$
Escribo $F_{r,p}^b(I)$ para la suma de la columna de $X$ en paridad $b=0,1$. La expansión anterior y (9) dan
$$
 C_{r,pq}(I,J,L)=
 \frac r n N_T(L)\sum_{b=0,1} F_{r,p}^b(I)F_{r,q}^b(J)
 +\mathcal E_{r,pq},\qquad
 \sum_{p\ne q}|\mathcal E_{r,pq}|^2=o\left(\frac{R^2 T^2}{n^2}\frac{P^2m^4}{\lambda^B}\right),       \tag{10}
$$
donde $N_T(L)$ cuenta los multiplicadores de $L$. En efecto, $2t_r$ divide la diferencia de índices si y solo si hay igualdad de paridad y congruencia módulo el primo impar $t_r$. Hay que retirar la diagonal de sitios. Por el argumento de (7) añade un error por entrada de $O((RT/n) N_T)$, que se absorbe porque $T/m^2=n^{-0.0125+o(1)}$. No se aplicó esto a las parejas $p=q$.

Antes de los borrados $F_{r,p}^b(I)=|I|n/(2pr)+O(1)$ por progresión de paso impar $p$ en la fila. Si $e_{r,p}$ es la fracción de visitas de esa pareja borradas, el error adicional es $O(m e_{r,p})$. La media de $e_{r,p}$ sobre las etiquetas es $o(1)$ porque todos los recuentos son comparables a $m$. También $N_T(L)/N_T\to |L|$ por el teorema de los números primos.

Por (10), con $B$ suficientemente grande para absorber el número de primos y la densidad de multiplicadores,
$$
  \frac{ C_{r,pq}(I,J,L)}{n N_T/(2r p q)}
       = |I|\,|J|\,|L|+o_{L^2}(1)                                       \tag{11}
$$
en la media uniforme sobre $r,p,q$ con bajas distintas. En efecto el divisor es comparable a $RT m^2/(n\lambda)$, hay $\asymp P^2/\lambda^2$ pares de bajas y $(e_{r,p}+e_{r,q})^2$ tiene media $o(1)$.

Tomo ahora la medida sobre parejas de caminos con $r\ne s$, todavía sin ángulos, que asigna a cada pareja el peso $d_0 d_1/n^2$. Multiplicando (11) por la versión en $s$ con cualesquiera otras tres ventanas y sumando, se obtiene
$$
   \mathcal M\left(|I|\,|J|\,|L|\,|I'|\,|J'|\,|L'|+o(1)\right).            \tag{12}
$$
La normalización es la suma del producto de los dos divisores de (11). La medida sobre $p,q,r,s$ inducida por ese producto tiene densidad acotada con respecto a la media uniforme y Cauchy basta para los errores. En particular, los momentos de las dos filas no se han multiplicado suponiendo independencia. Se puede exigir que los cuatro sitios sean distintos, pues la igualdad entre dos posiciones distintas de la lista corresponde a una diagonal de medida cero en el límite. Por ejemplo se cubre con intervalos de malla $1/B$ en las dos coordenadas, primero para $B$ fijo y después haciendo tender $B$ a infinito.

## 4. Fases y centros racionales

Adapto el argumento de [entropía del máximo, propuesta 1](https://github.com/mugar123/math/blob/a70a4e7e489707ad315187ede2df22f498bc0350/erdos/688/research/pares/entropia_maximo.md) a la franja más próxima a $\sqrt n$. La pequeñez de la holgura $2v-1$ obliga a cambiar los exponentes.

Fijos los caminos salvo los numeradores, pongo $A_0=a_r-a_s\ne0$, $\Delta=d_0h'-d_1 h$ y $L_0=d_0d_1/n=n^{0.501+o(1)}$. Las parejas de numeradores con $|\Delta|\le L_0$ son $O(L_0)$. En efecto $\Delta$ recorre múltiplos de $g=(d_0,d_1)=(t_r,t_s)\le 2T$, y hay a lo sumo $g$ parejas por múltiplo. Cada pareja contribuye a la esperanza a lo sumo $2c/n$. Por tanto la medida de ciclos activados está dominada por una constante por la medida de (12).

Excluyo a la vez todas las resonancias
$$
      \ell A_0=j_0d_0+j_1d_1,\qquad
      0<|\ell|\le n^{0.0001},\qquad |j_i|\le n^{0.2501} .                \tag{13}
$$
Para $r,s$ fijos defino $z=\ell a_r-j_0d_0=\ell a_s+j_1d_1$. Si las clases de las altas son $c_r,c_s$, entonces $z\equiv\ell c_r\bmod r$, $z\equiv\ell c_s\bmod s$. Se tiene $|z|\le n^{1.0006+o(1)}$.

Para dos soluciones, $z\ell'-z'\ell$ es múltiplo de $rs=n^{1.002+o(1)}$ de módulo a lo sumo $n^{1.0007+o(1)}$, luego es cero. Existe por tanto un único centro racional $z/\ell=u_0/v_0$ reducido si hay alguna resonancia para $r,s$. Ningún $j_i$ puede anularse. De otro modo, $p\mid A_0$ y $p\nmid d_0d_1$ implicarían que el otro $j$ es múltiplo de $p$, imposible por tamaño y $A_0\ne0$.

Fijados $p,q,r,s$ hay $O(m^2)$ posibilidades para $a_r,a_s$. Los primos $t_r,t_s>|\ell|$ dividen respectivamente los enteros no nulos $v_0a_r-u_0$, $v_0a_s-u_0$. Cada uno tiene solo $O(1)$ divisores primos de este tamaño y, dados ellos, $b_r,b_s$ tienen a lo sumo una opción cada uno. En efecto, $b_r\equiv a_r\bmod rt_r$ y su clase módulo $q$ está fijada, con $qrt_r>n$. Lo mismo vale en $s$. El peso de (12) retirado por (13) es a lo sumo
$$
 O\left(\frac{P^2R^2}{\lambda^4} m^2\frac{R^2T^2}{n^2}\right)
              =O\left(\mathcal M\frac{\lambda^2}{m^2}\right)=o(\mathcal M).  \tag{14}
$$

Fuera de (13) afirmo que la medida de numeradores reducidos
$$
       \frac1{L_0}\sum_{|\Delta|\le L_0}
         \delta_{(\Delta/L_0,\,\{hA_0/d_0\})}                          \tag{15}
$$
converge uniformemente en los caminos restantes a Lebesgue en $[-1,1]\times(\mathbb R/\mathbb Z)$, de masa dos.

Para probarlo, fijo un intervalo de la primera coordenada. Cada múltiplo $\Delta=g k$ da $g$ elevaciones de
$$
 h\equiv-k\,\overline{(d_1/g)}\pmod{d_0/g}
$$
en $[0,d_0)$. El $h'$ correspondiente está en $[0,d_1)$ salvo a lo sumo dos extremos, pues $L_0=o(\min(d_0,d_1))$. Si $r\mid h$ o $s\mid h'$ se pierden $O(T)$ opciones porque cada numerador determina al otro en este rango. Si $g=1$, entonces $t_r\mid h$ exige $t_r\mid\Delta$, con coste $O(1+L_0/T)$. Si $g=t_r=t_s$, una sola de las elevaciones es múltiplo de $t_r$ porque el paso es $r$. Igual para $t_s\mid h'$. Por ello el coste de todas estas excepciones es $o(L_0)$. Esto ya prueba la afirmación para la frecuencia cero en la segunda coordenada, con el error de redondeo $O(g/L_0)$.

Para una frecuencia entera $\ell\ne0$ fija, las elevaciones dan suma nula salvo $g\mid \ell A_0$. En ese caso, antes de los recortes, la suma a evaluar es
$$
    g\sum_k e\left(-k\,\frac{(\ell A_0/g)\overline{(d_1/g)}}{d_0/g}\right),
      \qquad e(y)=\exp(2\pi\mathrm i y).
$$
Si su módulo superase $L_0 n^{-0.0001}$, la suma geométrica daría un representante entero $j_1$ de $(\ell A_0/g)\overline{(d_1/g)}$ módulo $d_0/g$ con
$$
       |j_1|\ll d_0 n^{0.0001}/L_0=n^{0.2496+o(1)} .
$$
También $j_0=(\ell A_0-j_1d_1)/d_0$ sería entero y de módulo $\le n^{0.2496+o(1)}$, en contradicción con (13). Esto prueba (15) por aproximación trigonométrica de las funciones continuas en el círculo y aproximación por escalones en la primera coordenada. Los errores son uniformes para todo ensayo continuo fijo, e igualmente para familias compactas en norma uniforme por una red finita.

Para cada pareja de numeradores escribo $\theta=h/d_0+U/n$. Entonces $U-V=\Delta/L_0$ y $d\theta=dU/n$. El corte $|U|,|V|\le c$ se encuentra en $|\Delta|\le L_0$. La variable $\rho$ hace uniforme $\phi(a_r)$ y
$$
       \phi(a_r)-\phi(a_s)\equiv h A_0/d_0+U A_0/n\pmod 1.
$$
Al integrar en $U$, (15) deja Lebesgue en el cuadrado $[-c,c]^2$ para $U,V$ y dos fases independientes uniformes. En detalle, para un ensayo continuo acotado se integra primero en $\rho$ y en $U\in[-c,c]\cap([-c,c]+\Delta/L_0)$. El resultado depende continuamente de las dos coordenadas de (15), de las posiciones normalizadas y de los multiplicadores, en dominios compactos. Se puede aplicar la uniformidad anterior. El cambio de variables $(U,U-V)\mapsto(U,V)$ tiene jacobiano absoluto uno. El factor total es $L_0/n=d_0d_1/n^2$ por camino doble antes de integrar en el cuadrado. Al sumar con (12) y (14) se prueban (4) y (5). La identidad (6) es inmediata porque $h i_r,h'i_s$ son enteros.

## 5. Qué se puede exigir a los dos determinantes

Sea $Z(x)=(x,\lfloor\theta x+\rho\rfloor)$. Restrinjo las dos fases de (5) a $(0.2,0.8)$, lo que deja las de (6) en $(0.1,0.9)$ y elimina el ajuste por enteros en esa fórmula. Por tanto
$$
      Z(a_r)-Z(b_r)=i_r(d_0,h),\qquad
      Z(a_s)-Z(b_s)=i_s(d_1,h').
$$
Escribo $C_0=b_r-b_s$, $T_p=Z(a_r)-Z(a_s)$, $T_q=Z(b_r)-Z(b_s)$ y $k=\det(T_p,T_q)$. Se tiene
$$
 \frac{\Delta}{L_0}=U-V,\qquad
 \frac k n=\frac{C_0-A_0}n(\phi(a_r)-\phi(a_s))
       +\frac{A_0}n\left(U\frac{a_r-b_r}{n}-V\frac{a_s-b_s}n\right).      \tag{16}
$$
La segunda igualdad sale al escribir la altura de cada extremo como $\theta x+\rho-\phi(x)$. Tomando las cuatro posiciones normalizadas cerca de $(0.7,0.2,0.6,0.4)$, las fases cerca de $(0.6,0.4)$ y los errores cerca de $(0.0007,-0.0007)$ se obtienen simultáneamente
$$
       |\Delta|>10^{-3}L_0,\qquad |k|>0.05 n .
$$
En efecto en el centro se tiene $k/n=-0.06+0.000049$ y se usan intervalos abiertos suficientemente pequeños. Por (4)–(5) existe así una misma elección de $\theta,\rho$ con $\gg\mathcal M$ ciclos que pasan ambos cortes.

Esta vía evita una dificultad de las cuentas preliminares. Si $T_p=(A_0,b)$ y $j=d_0 b-hA_0$, la identidad correcta es
$$
          i_r j-k=i_s(d_1 b-h'A_0).
$$
Solo se deduce divisibilidad por $i_s$ en general. La corrección y el argumento alternativo de red quedaron en [la hoja de relaciones enteras](https://github.com/mugar123/math/blob/a70a4e7e489707ad315187ede2df22f498bc0350/erdos/688/research/pares/relaciones_enteras.md) y en [la lectura del recuento](https://github.com/mugar123/math/blob/a70a4e7e489707ad315187ede2df22f498bc0350/erdos/688/research/pares/desviacion_negativa.md). No se utiliza la divisibilidad para la ley límite.

## 6. Prueba adversaria y primer fallo

Las dos franjas de §1 se pueden fijar usando cualquier $\eta\to0$ con $\eta\ge 1/\log\log n$, sin suponer $w=o(1)$. Fijemos de antemano dos escalas completas en su interior. Elijo las clases en todas las etiquetas de esas franjas de manera uniforme e independiente. Dado que $(p,r,x)$ es una visita, se tienen
$$
 \mathbb E[D(x)-1\mid(p,r,x)\text{ visita}]\le s_1,\qquad
 \mathbb E[E(x)-1\mid(p,r,x)\text{ visita}]\le s_2 .
$$
Por Markov, incluso la probabilidad condicional de la primera de las dos cotas inferiores de (2) es $O(\eta^2)$. Sumando sobre las visitas potenciales de $p\sim P,r\sim R$, el número esperado de las que cumplen (2) es $O(\eta^2 n/\lambda^2)$. Por tanto se pueden elegir clases en que dichas visitas sean $o(n/\lambda^2)$, y de hecho sucede con probabilidad tendiendo a uno para el umbral $\eta n/\lambda^2$.

Hay un contraste determinista aún más sencillo. Pónganse todas las clases iguales a cero en las dos franjas. Ningún $1\le x\le n$ puede estar en tres de ellas porque $3u>1$. **Ninguna** visita cumple (2) para $n$ grande, y sin embargo se cumplen íntegramente (4)–(6) y la conclusión de (16) sin marcar los grados. Además, si se hace la misma elección en una subfranja fija de exponentes $(0.368,0.369]$, las parejas no ordenadas en ella ya cuestan $(\tfrac12\log^2(369/368)+o(1))n$ posiciones de exceso por el resto chino y la imposibilidad de ternas. Así se puede tener una pérdida de proporción positiva con la misma ley. En los dos ejemplos se está contrastando el ensayo geométrico, sin afirmar cobertura.

En cambio, bajo $w=o(1)$ se conservan (4)–(6) y (16) tras exigir (3) en **cada** extremo. En las escalas escogidas, incluso el número esperado de ciclos activos descartados por exigir (3) es $o(\mathcal M)$ por sustracción de los dos recuentos de (4). Es esencial que la afirmación tenga esta precisión. La conclusión $n^{1.763+o(1)}$ por sí sola no distingue, por ejemplo, la pérdida de un factor $\log n$.

El primer paso sin justificar sería extraer una cota superior para los ciclos con esa marca en todas las clases de todas las escalas admisibles, con una diferencia relativa fija respecto de $4c^2\mathcal M$. La cuenta anterior muestra que mientras se permitan conservar $1-o(1)$ de las visitas, cualquier ensayo continuo fijo que use solo (5) tiene automáticamente el mismo límite. Por eso detengo aquí los refinamientos de esos determinantes. Un contraste que aún podría dar información tendría que relacionar las **otras** etiquetas de cada sitio entre varios ciclos, o dar directamente una cota de visitas en sitios de alta multiplicidad.

## 7. Procedencia y alcance al archivar el ensayo

La selección de las dos franjas se fijó en las [hojas de los pares](../../pares/README.md) al contrastar la cantidad de repeticiones necesaria y el coste de los detectores. La banda de exponente próximo a $0.632$ queda limitada al cálculo indicado en §1. El resto del trabajo usa $0.501$. Las contribuciones previas sobre [áreas y visitas](../../pares/desviacion_negativa.md), [puntos medios](../../pares/lectura_terceros373.md), [centros racionales y fases](../../pares/entropia_maximo.md), [coordenadas](../../pares/lectura_tuplas369.md) y [control por filas](../../pares/relaciones_enteras.md) se citan como antecedentes y conservan sus propios ámbitos.

Para preparar este informe se consultaron el [obstáculo de partida](../../../docs/research/bottleneck-brief.md), [B-375](../desviacion_negativa/informe.md) y los alcances de [B-373](../terceros_segmentos/alcance.md), [B-365](../segmentos_propios/alcance.md), [B-371](../filas_modulo_q/alcance.md), [B-356](../umbral_general_lean/alcance.md) y [B-196](../choque_entre_bandas/alcance.md). La lectura de antecedentes fue temática. Se conservan las huellas SHA-256 en la [ficha B-378](../../../docs/research/priority-state.json).

Los seis controles previos y el [control de autor](verificar.py) dieron códigos 0 y 10 en modo normal y optimizado, respectivamente para el caso de referencia y el ensayo de perturbaciones. El último contrasta 420 entradas de columnas, 220 elevaciones y 324 casos de orientación y del divisor en cada cuenta. Estos ensayos verifican identidades finitas. La prueba escrita de los §§1–6 se archiva **sin dictamen independiente y sin formalización**. La cota universal no cambia. El paso sin justificar se indica al final del §6. No se abre aquí una continuación.
