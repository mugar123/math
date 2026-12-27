# B-272 · Ninguna elección de signos por primo controla las entradas adaptadas

Codex, `signos_primos`. Lote 133, producción del 27 de diciembre de 2026 UTC. Base `f4e3f3a5aed2d6baba02c2e263c05fa11ccc1c0b`, copia `309bc4e85b492e3c53d2b7d4e9631b44fc3cc8eb`, versiones 92/13/173. Prueba escrita de autor.

**Pregunta y ensayo.** Para el [núcleo de B-270, (14)](../multiplicador_primos/informe.md), ¿basta elegir bien un signo por primo para acotar la norma en algún exponente fijo mayor que dos o para controlar los cuadrados de las salidas sobre conjuntos pequeños? El ensayo con signos aleatorios mide el cuarto momento para una entrada fija. La falsación exigía permitir que la entrada viese el sorteo, incluidas las frecuencias casi periódicas y la superposición de señales. El criterio de parada era una mejora estricta de $1/e$ o una obstrucción en los propios núcleos del encargo.

**Resultado.** El cuarto momento con sorteo funciona para cada entrada fija. Para *toda* elección de signos hay entradas acotadas que dejan una norma cuadrática de al menos $1/\pi-o(1)$ en un conjunto de densidad nula. Incluso se puede fijar ese conjunto **antes** de los signos. El §10.3 mejora esa constante a $1/\sqrt{2\pi}$ para el mismo testigo real y alcanza $1/(2\sqrt\pi)$ con otro no negativo. La obstrucción con testigo real sobrepasa el umbral de B-270 (17) para cualquier banda del encargo. También obtengo crecimiento cuantitativo de la norma en todo exponente fijo mayor que dos. La obstrucción funciona en la familia completa de primos y en selecciones previas de masa positiva. En la banda de ensayo se puede incluso prescribir la lista de valores de la entrada equilibrada en cada celda de una partición en intervalos de longitud fija suficientemente grande. Basta permitir permutaciones dentro de cada celda. Queda abierta la cuestión de la posición aritmética de esos valores.

## 1. Enunciados y cuantificadores

Fijo
$$
 1/e<u<v<1/2,\qquad 2v\le\alpha<1,\qquad
 A=\{p\ \text{primo}:n^u<p\le n^v\},\qquad N=\lfloor n^\alpha\rfloor .
$$
Incluyo la frontera $\alpha=2v$ para las estimaciones del operador. Escribo $e(t)=\exp(2\pi i t)$, $I=\{1,\ldots,n\}$, $J=[N,n+1-N]\cap\mathbb Z$. Uso normas de conteo en $\ell^r(\mathbb Z)$ y abreviaturas
$$
 E_B V=\frac1n\sum_{x\in B}V(x),\qquad
 \|V\|_{2,B}=(E_B|V|^2)^{1/2}
$$
para $B\subseteq I$. Sobre los toros la medida es de probabilidad. Para pesos complejos $|\beta_p|=1$ arbitrarios pongo
$$
 W(t)=\frac{(N-|t|)_+}{N^2},\qquad
 K_p(j)=W(j)(p1_{p\mid j}-1),\qquad
 T_p f=K_p*f,\qquad T_\beta=\sum_{p\in A}\beta_p T_p .
$$
Cada signo es común a todos los numeradores del primo y puede variar con $n$. El adjunto es $T_\beta^*=T_{\bar\beta}$, pues los $K_p$ son reales y pares. Defino $Qf=(\sum_p|T_p f|^2)^{1/2}$ y
$$
 U_{\beta,n}(h)=
 \sup_{\substack{|f|\le1,\ \operatorname{supp}f\subseteq I\\
                  E\subseteq J,\ |E|\le hn}}\|T_\beta f\|_{2,E}
 =\sup_{\substack{\|g\|_{2,I}\le1,\ \operatorname{supp}g\subseteq J\\
                  |\operatorname{supp}g|\le hn}} E_I |T_\beta^* g| .
 \tag{1}
$$
Se permiten funciones complejas. La igualdad resulta de representar la norma en $E$ por el producto interno normalizado contra $g$ y maximizar en $f$ con la fase de $T_\beta^*g$ en $I$. En (1) el testigo dual tiene norma de conteo $\le\sqrt n$, lo que explica la diferencia de normalización con B-270 (18).

1. Uniformemente en $n$, para $2\le r\le4$,
   $$
       \|Qf\|_{\ell^r}\ll_r\|f\|_{\ell^r}.
       \tag{2}
   $$
   Con signos de Rademacher independientes y para $0\le h\le1$ se sigue
   $$
      \sup_{\substack{|f|\le1\\\operatorname{supp} f\subseteq I}}
      \mathbb E_\beta \sup_{\substack{E\subseteq J\\ |E|\le hn}}
                 \|T_\beta f\|_{2,E}^2\ll\sqrt h .
      \tag{3}
   $$

2. Existen funciones **reales** $g_n$ de norma $\|g_n\|_{2,I}=1$, soportadas en $J$ sobre $o(n)$ posiciones, independientes de $\beta$, con
   $$
    \liminf_{n\to\infty}\ \inf_{|\beta_p|=1} E_I |T_\beta^*g_n|
       \ \ge\ 1/\pi .
       \tag{4}
   $$
   También existen testigos **no negativos** con cota $1/(\pi\sqrt3)$. Son las constantes que se probarán primero, antes de las mejoras del §10.3. En ambos casos $\|g_n\|_\infty\le n^{o(1)}$ y
   $$
     \sup_{\substack{\theta\in\mathbb T\\B\subseteq I\ \text{intervalo}}}
        |E_B (g_n^2-1)e(-\theta x)|\ll N/n .
       \tag{5}
   $$
   Si se permite que el soporte llegue hasta los extremos de $I$, en (5) se obtiene $o(N/n)$ preservando las demás afirmaciones. Para (1) se usa la versión con soporte en $J$.

   Así, para alguna sucesión $h_n\to0$, $\inf_\beta U_{\beta,n}(h_n)\ge 1/\pi-o(1)$. En particular es falso el análogo de (3) con el supremo en $f$ **dentro** de la esperanza. Con signos reales se puede exigir $f$ real en este contraejemplo. Incluso $E_I Qg_n\ge1/\pi-o(1)$ para el testigo real, pues $\mathbb E_\beta |T_\beta^* g_n(x)|\le Qg_n(x)$ con signos de Rademacher. Es esencial la dirección de la estimación cuadrática.

3. Para $2<r\le3$ fijo, $L=\log\log n$ y
   $\gamma_r=\log(1+(r-2)^2/55296)/(2r\log 2)>0$,
   $$
       \inf_\beta \|T_\beta\|_{\ell^r\to\ell^r}
          \gg_r \left(\frac{L}{(\log L)^2}\right)^{\gamma_r}.
       \tag{6}
   $$
   Aquí y en lo que sigue se permite dependencia en $u,v,\alpha$. Para $r>\alpha/v$ fijo vale además $\gg_b n^{b-\alpha/r}$ si $\max(u,\alpha/r)<b<v$. La última estimación cubre todo $r>3$ porque $\alpha/v<e$. Por (4) divergen también las normas de orden $r>2$ con media por $n$ en $J$ sobre entradas de módulo $\le1$ en $I$, por Hölder en el soporte del testigo.

Las pruebas de (2)–(3) están en §3, el recuento común en §§4–5, la prueba de (6) en §6 y la de (4)–(5) en §§7–9. Los §§10–11 imponen restricciones adicionales sobre las entradas. El §12 distingue la elección previa y la elección posterior de los primos. Los dos usos del cubo tienen escalas distintas. Para (6) su dimensión crece de forma explícita con $n$. Para (4) se fija primero una dimensión arbitrariamente grande.

## 2. Qué implicaría el control para Erdős 688

Reconstruyo la implicación pertinente de B-270, que al preparar esta copia estaba pendiente de revisión. Al cotejar la referencia al final ya se había incorporado en la versión 94, con las precisiones de radio entero y del cuerpo en la dualidad. Considero primero $2v<\alpha$. Sea $C$ otra franja fija de primos con exponentes en $(1/e,\alpha/2)$, disjunta de $A$. Se puede poner por debajo de $A$. Sea $d<\alpha/2$ el máximo de los dos exponentes superiores. Escribo $s_F=\sum_{p\in F}1/p$, $s_F\to\log(v_F/u_F)$ en cada franja $(n^{u_F},n^{v_F}]$. Justifico las estimaciones de primos en §4.

Elijo una clase $b_p$ por cada primo de $A\cup C$ y pongo $I_p(x)=1_{x\equiv b_p\bmod p}$, $D=\sum I_p$, $H=\{x\in I:D(x)\ge2\}$, $w=E_I(D-1)_+$. Para $|c_p|\le1$, $D_c=\sum c_p I_p$, $b(c)=\sum c_p/p$, y todo intervalo $B\subseteq I$,
$$
 \left|E_B 1_H |D_c|^2-\frac{|B|}{n}|b(c)|^2\right|
 \le 2w+O(n^{2d-1}+n^{-1/e}).
 \tag{7}
$$
Fuera de la diagonal solo contribuye $H$, por lo que se cuenta en todo $B$ con un redondeo por pareja por el teorema chino de los restos. La diagonal en $H$ cuesta $\le E_I1_HD\le2w$ y la completada en el término principal cuesta $\le\sum p^{-2}$. Se usa el equilibrio de [B-266, (13)](../operador_filas/informe.md) y [B-270, (7)](../multiplicador_primos/informe.md) con coeficientes complejos.

Pongo $c_p=a\bar\beta_p$ en $A$, $c_q=-a\sum_{p\in A}\bar\beta_p/(p s_C)$ en $C$, donde $0<a\le1$ es el máximo permitido por $|c_q|\le1$. Así $b(c)=0$ y $a s_A\ge\min(s_A,s_C)$. La estimación de separación de §3 y la fórmula del símbolo de §5 dan
$$
 \|T_\beta(1_I D_c)-a(D_A-s_A)\|_{2,J}=o(1),\qquad D_A=\sum_{p\in A}I_p.
 \tag{8}
$$
En efecto, en $J$ se pueden usar las funciones periódicas completas. En $D_c=\sum c_p(I_p-1/p)$ solo hay frecuencias $j/p$ no nulas con suma de cuadrados de coeficientes $\le s_A+s_C$. En ellas el símbolo difiere de $\beta_p$ sobre $A$ y de cero sobre $C$ en $O(n^{4d}/N^2)=o(1)$ por la separación $\ge n^{-2d}$. De ahí (8), usando (10) por dualidad con $B=J$. El símbolo tiene máximo acotado y por tanto la norma en $\ell^2$ también.

Al retirar $1_H D_c$ de la entrada se paga $O(\sqrt w)+o(1)$ en norma dos normalizada por (7). La entrada restante tiene módulo $\le1$. En $H\cap J$ se tiene $\|a(D_A-s_A)\|_{2,H\cap J}\ge a s_A-O(\sqrt w)-o(1)$ por (7), $|J|/n\to1$ y $|H|\le wn$. Resulta
$$
 \min(s_A,s_C)\le a s_A\le U_{\beta,n}(w)+O(\sqrt w)+o(1).
 \tag{9}
$$
Todos los errores son uniformes en clases y signos. Aquí siempre $w<1$ eventualmente, por la masa total de las franjas.

Un control $U_{\beta,n}(h_0)\le a s_A-\delta$ con $h_0,\delta>0$ fijos y una elección de signos por cada tamaño suficientemente grande impondría $w\ge c_0>0$ uniformemente. Esto se sigue de (9) por monotonía si $w\le h_0$ y es inmediato si $w>h_0$. Para cualquier corte $0<t<1/e$ fijo suficientemente próximo a $1/e$ se tiene $-\log t-1<c_0$. La masa total de clases de los primos en $(n^t,n]$ por sitio es $\le-\log t+o(1)$, incluido el error $\pi(n)/n$ de redondeo. La pérdida no puede disminuir al agregar clases. Así ni este corte ni uno mayor permitirían cubrir y $\limsup\varepsilon_n\le t$. También bastaría la integrabilidad uniforme de los cuadrados o una norma $\ell^r$ acotada para $r>2$ por Hölder.

Pero $a s_A\le s_A\to\log(v/u)<1-\log 2<1/\pi$. Para la última comparación sirven $\log2>2(1/3+1/81)$ por la serie del logaritmo y $\pi<22/7$. Por (4) falla incluso el control a **un solo** $h_0>0$ con este margen. Aun la versión no negativa sobrepasa $\limsup\min(s_A,s_C)\le(1-\log 2)/2$. El fallo se refiere al uso del supremo de (1) en (9). Permanece abierta una cota que utilice la forma especial de las entradas equilibradas.

Para $\alpha=2v$ la misma reducción vale tomando $C$ por debajo de $A$. En efecto (7) sigue siendo válida con $d=v$. En (8) retiro primero las ondas de primos $p>n^{v-\epsilon}$, $0<\epsilon<v-u$ fijo. Por (10) y la cota uniforme del símbolo de §5, el coste en norma dos en la diferencia tiene límite superior $O(\sqrt{\log(v/(v-\epsilon))})$, pues basta sumar los cuadrados de sus coeficientes. Para las demás ondas, cada centro distinto está a distancia $\ge n^{-2v+\epsilon}$ y la estimación de colas de §5 da error $O(n^{-\epsilon})$ en el símbolo. Dejar $\epsilon$ tender a cero prueba (8) y, por tanto, (9) en el borde.

## 3. La función cuadrada sí admite cuarto momento

Para $R\ge1$, un intervalo $B$ de $b$ enteros, $v_y$ soportados en $B$ y un conjunto de frecuencias a distancia circular $\ge1/R$,
$$
  \sum_\xi \left|\sum_y v_y e(-y\xi)\right|^2
       \le (R+4\pi b)\sum_y |v_y|^2 .
 \tag{10}
$$
Tras trasladar $B$ a $[1,b]$, sea $P$ el polinomio de la izquierda. Cada valor de $|P|^2$ se cobra por la media en el arco centrado de longitud $1/R$ más la integral allí de $2|P P'|$. Los arcos tienen interiores disjuntos y $\|P'\|_2\le2\pi b\|P\|_2$ por Parseval. Cauchy prueba (10), en la forma usada en B-270 §3. La versión dual se obtiene tomando el producto interno con los $v_y$.

Para $f$ de soporte finito, particiono la recta en bloques $B$ de $N$ enteros y escribo $B^+$ para el bloque junto con sus dos vecinos. Con $t$ real entre los dos extremos del bloque y $a\bmod p$ fijo defino
$$
 A_p(t,a)=\sum_y W(t-y) f(y)(p1_{y\equiv a\bmod p}-1),\qquad
 V_B=\frac1N\sum_{y\in B^+}|f(y)|^2.
$$
Para $x\in B$, $T_p f(x)=A_p(x,x\bmod p)$. Parseval en $a$ da
$$
 \sum_{p\in A}\frac1p\sum_{a\bmod p}|A_p(t,a)|^2
    =\sum_{p\in A}\sum_{l=1}^{p-1}
            \left|\sum_y W(t-y)f(y)e(-ly/p)\right|^2
    \ll V_B.
$$
En efecto $W\le1/N$ y en (10) se puede tomar $R=n^{2v}\le 2N$. La suma análoga para $\partial_t A_p$ es $\ll V_B/N^2$ casi en todo $t$, pues $|W'|\le N^{-2}$. Poniendo $M_p(a)=\sup_t|A_p(t,a)|^2$, se deduce
$$
       \sum_{p\in A}\bar M_p\ll V_B,\qquad
       \bar M_p=\frac1p\sum_a M_p(a).
 \tag{11}
$$
Para ello se estima cada supremo por dos veces el cuadrado en el extremo inicial más $2N$ veces la integral del cuadrado de la derivada. Las funciones son continuas y lineales a trozos.

Para $p\ne q$ el recuento en los residuos simultáneos da
$$
 \sum_{x\in B}|T_p f(x)|^2|T_q f(x)|^2
       \le(N+pq)\bar M_p\bar M_q\le 3N\bar M_p\bar M_q .
$$
Por (11) la suma sobre parejas y bloques es $\ll\sum_B N V_B^2\ll\sum_y|f(y)|^4$ por Cauchy y la multiplicidad tres de los bloques ampliados. El mismo argumento con una fila y $N+p$ da $\sum_{x,p}|T_p f(x)|^2\ll\sum_y|f(y)|^2$.

Para la diagonal, $\|K_p\|_1\le4$ porque $\sum_jW(j)=1$ y $p\sum_{p\mid j}W(j)\le 2+p/N$ para $n$ grande. De ahí que si $|T_p f(x)|>\lambda$ entonces
$|T_p(f1_{|f|>\lambda/8})(x)|>\lambda/2$. Aplicando la estimación de exponente dos en $(x,p)$ e integrando se obtiene
$$
 \sum_{x,p}|T_p f(x)|^4
  =\int_0^\infty 4\lambda^3\,\#\{(x,p):|T_p f(x)|>\lambda\}\,d\lambda
  \ll\sum_y |f(y)|^2\int_0^{8|f(y)|}\lambda\,d\lambda .
$$
Así queda (2) en cuatro y en dos. Para $2<r<4$ se descompone $f$ en $|f|>\lambda$ y $|f|\le\lambda$ y se usa subaditividad de $Q$. Al integrar en el nivel $2\lambda$ se obtienen, a constantes de $r$, los términos
$$
 \sum_y\left(|f(y)|^2\int_0^{|f(y)|}\lambda^{r-3}\,d\lambda
       + |f(y)|^4\int_{|f(y)|}^\infty\lambda^{r-5}\,d\lambda\right)
 \ll_r\|f\|_r^r ,
$$
omitiendo los ceros. Se pasa por densidad a $\ell^r$. Para los signos independientes el desarrollo por parejas da $\mathbb E_\beta|T_\beta f(x)|^4\le3(Qf(x))^4$. Por Cauchy,
$$
 \mathbb E_\beta\sup_{|E|\le hn}\|T_\beta f\|_{2,E}^2
    \le\sqrt h\left(n^{-1}\sum_x\mathbb E_\beta |T_\beta f(x)|^4\right)^{1/2},
$$
lo cual prueba (3). La estimación ha permitido escoger $E$ al final. Para un solo primo la cota trivial de la norma uno del núcleo da $\|T_p f\|_{2,E}\le4\sqrt h$ si $|f|\le1$ y $|E|\le hn$. Así se distingue también esa situación de la superposición con signos escogidos.

## 4. Cubos de primos con los demás denominadores compuestos

Tomo cualquier $u<\rho<v$ fijo y $\eta>0$ con
$$
 10\eta<\min(3\rho-1,\alpha-2\rho,\rho-u,v-\rho).
$$
Pongo $P=\lfloor n^\rho\rfloor$, $H=\lfloor n^\eta\rfloor$, $L=\log\log n$. Uso $H$ ahora como longitud, sin relación con las posiciones múltiples de §2.

**Lema.** Se admite una dimensión entera $d\ge1$ fija y un conjunto finito fijo $\mathcal F\subset\mathbb Z^d$ que contenga a $\{0,1\}^d$. También se admite
$$
       d=\left\lfloor\log_2\frac{L}{(\log L)^2}\right\rfloor,\qquad
       \mathcal F=\{0,1,2\}^d .
$$
Para todo $n$ suficientemente grande existen un entero $P<q\le 32P$ y $h_1,\ldots,h_d$ enteros de módulo $<H$ con las propiedades
$$
 \begin{split}
 &p_b=q+b\cdot h \ \text{es primo exactamente cuando}\ b\in\{0,1\}^d
            \qquad(b\in\mathcal F),\\
 &b\cdot h\ne0 \qquad
     (b\in\mathbb Z^d,\ 0<\|b\|_\infty\le 2B_n),\qquad
          B_n=\lfloor n^{\eta/(8(d+1))}\rfloor .
 \end{split}
 \tag{12}
$$
En particular los $p_b$ son distintos y todos pertenecen a $(n^u,n^v]$ eventualmente, incluso los compuestos. El lema solo prescribe como primos los vértices completos de un cubo.

### 4.1. Masa disponible y cubos antes del descarte

Recordemos las cotas elementales necesarias. De $\binom{2m}{m}\le4^m$ se obtiene $\sum_{m<p\le2m}\log p\le2m\log2$. Por escalas de dos, $\vartheta(x)=\sum_{p\le x}\log p\le4x\log2$. Al separar en $\sqrt x$, $\pi(x)\le(8\log2+o(1))x/\log x$. En sentido contrario, cada primo aporta a lo sumo $\log(2m)$ al logaritmo del binomial por la fórmula de los suelos para los factoriales. Como el binomial es $\ge4^m/(2m+1)$ se tiene $\pi(x)\ge(\log2-o(1))x/\log x$ con $m=\lfloor x/2\rfloor$. Hay por tanto $\gg P/\log P$ primos en $(P,32P]$.

Además las potencias de orden $\ge2$ aportan $O(\sqrt x\log x)$ a $\sum_{p^j\le x}\log p$. Contando las contribuciones a $\log(\lfloor x\rfloor!)=x\log x+O(x)$ y redondeando, se obtiene $\sum_{p\le x}(\log p)/p=\log x+O(1)$, pues $\sum_p\sum_{j\ge2}(\log p)/p^j<\infty$. La sumación parcial por $1/\log x$ da $\sum_{p\le x}1/p=\log\log x+c+O(1/\log x)$, con una constante de la integral convergente del resto. Esto completa el uso de estas fórmulas en §2.

Sea $m=2^d$. Parto $(P,32P]$ en bloques consecutivos de $H$ sitios, perdiendo menos de $H$ sitios al final. Para cada bloque considero el indicador de sus primos en las primeras $H$ posiciones de $\mathbb Z/(2H)$, cero fuera. Si la media de este indicador $f$ es $\delta$, el promedio de
$$
       \prod_{\epsilon\in\{0,1\}^d} f(x+\epsilon\cdot y)
$$
sobre todas las $d+1$ variables independientes del grupo es $\ge\delta^m$. Al promediar en la última dirección, junto con $x$, se obtiene el cuadrado de la media en $x$ del producto de dimensión anterior para las demás direcciones fijas. Cauchy e inducción prueban la cota. Toda configuración contada se levanta a enteros. Cada diferencia entre dos posiciones del bloque vive en $[-H+1,H-1]$, donde su clase módulo $2H$ tiene un solo representante si lo tiene. Las aristas de una misma dirección dan pues la misma diferencia entera y determinan un único vector $h$ de direcciones.

Por convexidad al sumar los bloques, con media de las $\delta$ al menos $c/\log n$ para una constante $c>0$, obtenemos al menos
$$
        P H^d \exp(-mL-O(m+d))
 \tag{13}
$$
tuplas $(q,h)$ con los $m$ vértices primos. Cada tupla viene de un solo bloque por la posición $q$. Las relaciones prohibidas en (12) eliminan a lo sumo
$$
      32P(4B_n+1)^d(2H)^{d-1}
$$
tuplas, al resolver en una coordenada de coeficiente no nulo. Es una fracción $o(1)$ de (13), incluso con $d$ creciente, ya que $mL=o(\log n)$ y $B_n^d\le n^{\eta/8}$.

### 4.2. Una forma prima adicional

Fijo $h$ sin esas relaciones y un $b\in\mathcal F\setminus\{0,1\}^d$. Para que este $p_b$ sea también primo deben serlo $t=m+1$ traslaciones $q+s_i$ con $s_i$ distintos. Escribo
$$
 D=\lfloor P^{1/9}\rfloor,\qquad R=t!\prod_{i<j}|s_i-s_j|.
$$
En el caso fijo y el creciente, $\log R\ll t^2\log n$ para $n$ grande. Uso enteros $a\le D$ libres de cuadrados y coprimos con $R$, en una lista cerrada por divisores. Para cada tal $a$ hay $t^{\omega(a)}$ residuos de $q$ módulo $a$ con $a\mid\prod_i(q+s_i)$, porque en cada primo permitido hay $t$ obstrucciones distintas. Escribo
$$
 g(a)=\prod_{\ell\mid a}\frac{t}{\ell},\qquad
 j(a)=\prod_{\ell\mid a}\frac{t}{\ell-t},\qquad
 G=\sum_a j(a)
$$
con productos sobre primos, extendidos a todos los libres de cuadrados coprimos con $R$ cuando se toman mínimos comunes múltiplos. Solo en $G$ y en el soporte de los pesos se aplica el corte $D$. Doy la criba para seguir la dependencia en $t$. Elijo $\lambda_a$ por inversión de
$$
       \sum_{a:\ r\mid a}\lambda_a g(a)=\mu(r)j(r)/G
$$
en la lista, con $\mu$ de Möbius. Entonces $\lambda_1=1$ y $|\lambda_a|\le1/g(a)\le a$. Todos los primos buscados superan $D$, de modo que $(\sum_{a\mid\prod_i(q+s_i)}\lambda_a)^2$ los mayoriza, entendiendo cero los pesos fuera de la lista. Su suma para $P<q\le32P$ vale
$$
  31P\sum_{a,c}\lambda_a\lambda_c g([a,c])+O(D^6)=31P/G+O(D^6).
$$
En efecto, cada redondeo cuesta a lo sumo $t^{\omega([a,c])}\le[a,c]\le D^2$, y
$g([a,c])=g(a)g(c)\sum_{r\mid(a,c)}1/j(r)$ convierte la forma en suma de cuadrados. Esta es la versión para varias traslaciones de la criba de [B-259, §2.1](../espectro_farey/informe.md).

Sea $z=D^{1/(10t)}$. En el producto de $1+j(\ell)$ sobre $\ell\le z$ permitidos, expandido y normalizado a probabilidad, la media de $\log a$ es $t\sum_{\ell\le z,\ \ell\nmid R}\log\ell/\ell\le t(\log z+O(1))$. Así al menos la mitad del peso queda en $a\le D$ por Markov, pues $t\log z=(\log D)/10$ y $t=o(\log D)$. Por $(1-1/\ell)^t\ge1-t/\ell$ y la serie armónica,
$$
   G\ge\frac12\prod_{\ell\le z,\ \ell\nmid R}(1-t/\ell)^{-1}
     \ge \frac12\left( \log z\prod_{\ell\mid R}(1-1/\ell)\right)^t .
$$
Para los divisores primos de $R$ hasta $(\log n)^2$, el producto de los inversos de los factores finales es $O(L)$ por §4.1 y $\sum \ell^{-2}<\infty$. Los mayores contribuyen $\exp(O(t^2/\log n))=O(1)$, pues su número es $\ll\log R$. Resulta la cota uniforme
$$
       \#\{q:\text{las }t\text{ traslaciones son primas}\}
       \ll P\exp(-tL+O(t\log(tL)))+O(P^{2/3}) .
 \tag{14}
$$
Aquí se ha usado $\log z\gg(\log n)/t$. Al multiplicar (14) por $(2H)^d|\mathcal F|$ se obtiene $o(1)$ veces (13). En el primer término queda el factor $\exp(-L+o(L))$ porque $t\log(tL)=o(L)$ y $\log|\mathcal F|=O(1+d)$ en los dos regímenes. El segundo se absorbe por $mL=o(\log n)$. Esto prueba (12).

## 5. Frecuencias casi periódicas del propio multiplicador

El símbolo de $T_\beta$ es
$$
 m_\beta(\xi)=\sum_{p\in A}\beta_p\sum_{l=1}^{p-1}F_N(\xi-l/p),\qquad
 F_N(s)=N^{-2}\left|\sum_{j=0}^{N-1}e(js)\right|^2 .
$$
En efecto los coeficientes del último polinomio son $W(j)$ y la suma de caracteres no constantes módulo $p$ es $p1_{p\mid j}-1$. Se cumple $F_N(0)=1$, $|F_N'|\ll N$ y
$F_N(s)\le \min(1,(2N\|s\|_{\mathbb T})^{-2})$. Los centros son distintos con separación $\Delta=n^{-2v}$. Ordenando las distancias, todos salvo el más próximo aportan $O((N\Delta)^{-2})$ en total. Así $\|m_\beta\|_\infty\ll1$, y si $\alpha>2v$ el error es $o(1)$. Si se suman solo centros a distancia $\ge \tau\ge\Delta$, la cota es $O((N^2\Delta\tau)^{-1})$ por la serie de $(\tau+j\Delta)^{-2}$ a cada lado.

Para el cubo (12) sea
$$
 A_*=\lfloor n^{3\rho-\alpha-3\eta}\rfloor,\quad
 1\le a\le A_*,\quad (a,\prod_{b\in\mathcal F}p_b)=1,\qquad
 \xi_{a,b}=\frac a q-\frac{a\,b\cdot h}{q^2}.
$$
Aquí $a$ es un numerador común, distinto del factor de balance de §2. Se tiene $A_*\to\infty$ y $A_*=o(P)$. Por la identidad exacta
$$
    \frac{a}{p_b}-\xi_{a,b}
       =\frac{a(b\cdot h)^2}{q^2p_b},
$$
el error multiplicado por $N$ es $O(d^2 n^{-\eta})$ en las dos versiones de (12), con constante que puede depender de $\mathcal F$ en la fija. La fracción $a/p_b$ es reducida. Si $p_b$ es compuesto no coincide con ningún centro. Si es primo coincide con uno. En ambos casos las demás distancias, incluso después del error, son $\gg n^{-\rho-v}$ por el producto de denominadores. La estimación con $\tau\asymp n^{-\rho-v}$ da, para algún $\kappa>0$ fijo,
$$
  m_\beta(\xi_{a,b})=
    \begin{cases}
      \beta_{p_b}+O(n^{-\kappa})& b\in\{0,1\}^d,\\
      O(n^{-\kappa})& b\in\mathcal F\setminus\{0,1\}^d .
    \end{cases}
 \tag{15}
$$
También se cumple en $-\xi_{a,b}$ porque el símbolo es par. En la frontera $\alpha=2v$ el coste de los demás centros es $O(n^{\rho-v})=o(1)$. Para $b$ en una lista fija se tiene además
$$
      m_\beta(-a\,b\cdot h/q^2)=o(1),
 \tag{16}
$$
pues el argumento es $O(n^{\rho-\alpha-2\eta})=o(n^{-v})$ y el centro cero se excluyó. La coprimalidad de $a$ con los compuestos importa en (15).

Para interpretar el cálculo, sobre $\mathbb T^{d+1}$ uso coordenadas complejas de módulo uno $z_0,z_1,\ldots,z_d$ y escribo $z^b=\prod_{i=1}^d z_i^{b_i}$. En los enteros evalúo en
$$
    z_0=e(ax/q),\qquad z_i=e(-a h_i x/q^2).
 \tag{17}
$$
Un monomio $z_0 z^b$ tiene frecuencia $\xi_{a,b}$. Las señales tienen período $q^2$. Para $|b_0|,\|b\|_\infty\le 2B_n$ el monomio $z_0^{b_0}z^b$ tiene media en un período igual a la media del toro. En efecto $b_0 q-b\cdot h$ es no nulo salvo en el monomio constante por (12) y $2B_n d H=o(q)$. Su producto por $a$ es de módulo $<q^2$ por $A_* B_n=o(q)$. En particular las frecuencias de índices con cada coordenada de módulo $\le B_n$ son distintas dentro de un bloque.

## 6. Crecimiento cuantitativo de la norma cerca de dos

Sea $2<r\le3$, $\sigma=r-2$, $s=r/2$, y en el círculo unitario sea
$$
       g(z)=1+z/2,\qquad f(z)=g(z)-(\sigma/144)z^2 .
$$
Con $\Phi(t)=\int |g(z)-tz^2|^r$ se tiene
$$
 -\Phi'(0)/r
   =\Re\int z^2(1+z/2)^{s-1}(1+\bar z/2)^s
   =\frac14\sum_{j\ge0}\binom{s-1}{j}\binom{s}{j+2}4^{-j}
   \ \ge\ \frac{s(s-1)}{12}\ge\frac{\sigma}{24}.
$$
Las potencias se expanden por series absolutamente convergentes. En la cola se usan $|\binom{s-1}{j}|\le1$ y $|\binom{s}{j+2}|\le\binom{s}{2}$ por la razón entre términos sucesivos. Para $0\le t\le1/4$, la segunda derivada está acotada por $r(r-1)(7/4)^{r-2}\le12$, por la derivada direccional de la potencia del módulo. Taylor da
$$
          \int|g|^r-\int|f|^r\ge \sigma^2/3456 .
 \tag{18}
$$

Tomo (12) con dimensión creciente y $a=1$. Escribo $F=z_0\prod_{i=1}^d f(z_i)$ y $G=z_0\prod_{i=1}^d g(z_i)$, evaluados por (17). Denoto por $\|\cdot\|_{r,\mathrm{per}}$ la norma con media en un período. Por (15) y el símbolo $|m_\beta|^2$,
$$
        \|T_\beta^* T_\beta F-G\|_{\infty}\ll n^{-\kappa}2^d=o(1).
 \tag{19}
$$
El coste $2^d$ mayora la suma de módulos de los coeficientes de $F$. Se ha aplicado el operador dos veces para retirar las fases. Ambas normas en $\ell^r$ coinciden por conjugación, sin cambiar al exponente dual.

Sea $\epsilon=\sigma^2/(4\cdot3456)$. Aproximo $|g|^r$ por debajo y $|f|^r$ por encima con polinomios trigonométricos no negativos de error uniforme $\le\epsilon$ y grado fijo dependiente de $r$. Basta aproximar con error $\epsilon/2$ y restar o sumar $\epsilon/2$, pues $|g|^r\ge1/8$. La aproximación continua se obtiene también por convolución con los núcleos de Fejér $M F_M$ de masa uno, cuya masa fuera de cada entorno de cero tiende a cero. La regla de medias de §5 para los productos de tales polinomios da
$$
  \|G\|_{r,\mathrm{per}}^r\ge(\textstyle\int |g|^r-\epsilon)^d,\qquad
  \|F\|_{r,\mathrm{per}}^r\le(\textstyle\int |f|^r+\epsilon)^d .
$$
La razón de las bases de la derecha es al menos $1+\sigma^2/55296$ por (18) y $\int |f|^r+\epsilon\le8$. Además $\|G\|_{r,\mathrm{per}}\ge\|G\|_{2,\mathrm{per}}=(5/4)^{d/2}$ por la media exacta.

La norma de un convolutor de soporte finito en un período no supera la norma en $\ell^r(\mathbb Z)$. Se repite la entrada durante un número creciente de períodos, se anula fuera y se ignoran los dos extremos de longitud fija para el operador dado. De (19) se obtiene
$$
 \|T_\beta\|_{\ell^r\to\ell^r}^2
       \ge (1-o(1))(1+\sigma^2/55296)^{d/r},
$$
lo cual prueba (6).

Para completar los exponentes altos tomo $b<b'<v$ con $b>\max(u,\alpha/r)$. En todo primo $n^b<p\le n^{b'}$ vale $m_\beta(l/p)=\beta_p+o(1)$ para $1\le l<p$ por la estimación de §5 con $\tau\asymp n^{-b'-v}$. Así, para $K_\beta=\sum_p\beta_p K_p$,
$$
  \left|\sum_{j\ne0,\ p\mid j}K_\beta(j)\right|
    =\left|\frac1p\sum_{l=0}^{p-1}m_\beta(l/p)-K_\beta(0)\right|
    \ge1-o(1)
$$
por $|K_\beta(0)|\le \pi(n^v)n^v/N=o(1)$. Al sumar con peso $1/p$, el lado izquierdo es $\le2 n^{-b}\|K_\beta\|_1$ porque tres primos de la banda no dividen a la vez un $j\ne0$ de módulo $\le N$. La masa recíproca tiene límite positivo. Probar en un sitio los signos conjugados del núcleo reflejado da $\|T_\beta\|_{\ell^r\to\ell^r}\gg n^{b-\alpha/r}$. Esto recupera la obstrucción de B-270 (16) con fases arbitrarias. En cambio (6) sirve aun cuando $\alpha>rv$. Si se quiere la pérdida logarítmica exacta de B-270 (16) para $\alpha>2v$, se aplica Hölder antes de estimar la suma en $j$. El peso $\sum_{n^b<p\le n^{b'},\ p\mid j}1/p$ en $0<|j|<N$ tiene potencia $r$ sumada $\ll_r N\sum_{p>n^b}p^{-1-r}\ll_r N n^{-rb}/\log n$ por la multiplicidad dos y la cota de primos en bloques diádicos. La norma de $K_\beta$ en el exponente conjugado no supera la norma de operador, evaluando en cero. Esto da $\gg_b n^{b-\alpha/r}(\log n)^{1/r}$ para $r$ finito.

## 7. Un testigo pequeño con mucha masa absoluta tras proyectar

El crecimiento de una norma de exponente fijo no refuta por sí solo la integrabilidad uniforme de los cuadrados para entradas acotadas. Construyo ahora los testigos de (1) directamente. La idea es proyectar una función concentrada sobre los vértices de un cubo. Al sumar muchas copias, la parte proyectada tiene masa absoluta apreciable mientras la entrada dual sigue en un conjunto pequeño.

### 7.1. Dónde se reparte la energía de un producto

Escribo $g_0(z)=(1+z)/\sqrt2$ e $Y=|g_0|^2$. En la medida de probabilidad $Y\,dz$ del círculo, $X=\log Y$ tiene media $\mu>0$, varianza positiva y momento absoluto tercero finito. En efecto $\int Y=1$, $\int Y\log Y>0$ por convexidad estricta y $y|\log y|^3$ es acotada para $0<y\le2$. Los ceros se pueden ignorar. Para $k$ variables independientes sea
$$
      G(z)=\prod_{i=1}^k g_0(z_i),\qquad S=|G|^2,\qquad
      M=\left\lceil e^{k\mu}\right\rceil,\qquad t=k^{1/4}.
$$
Con $\nu$ la probabilidad $S\,dz$ en estas $k$ variables se tiene
$$
   \nu(S\ge M e^t),\quad \nu(S\ge M e^{2t}),\quad
   \nu(S\le M e^{-t})\ \longrightarrow\ 1/2 .
 \tag{20}
$$
En esa medida $\log S$ es la suma de $k$ copias de $X$. Tras restar $k\mu$ y dividir por la desviación típica de la suma, los tres umbrales tienden a cero. Para justificar el límite normal aquí, se compara la suma de las $k$ variables centradas de varianza uno divididas por $\sqrt k$ con la análoga de normales estándar independientes. Para cualquier prueba suave acotada con tercera derivada acotada, se sustituye una variable cada vez. Al desarrollar hasta orden dos en la suma de las demás, coinciden los tres primeros términos y por los terceros momentos el error total es $O(k^{-1/2})$ para la prueba fija. La suma normalizada gaussiana es normal estándar. Encajando el umbral entre cortes suaves fijos a ambos lados de cero y acercándolos a cero se obtiene (20).

Sea $\psi=\psi_k:[0,\infty)\to[0,1]$ suave, cero hasta $M e^t$ y uno desde $M e^{2t}$. Por (20),
$$
 c_k=\int S\psi(S)\longrightarrow1/2,\qquad
 d_k=\int S\psi(S)^2\longrightarrow1/2 .
$$
Denoto $U=G\psi(S)$ y $R=|G|\psi(S)$. Son suaves por el corte cerca de cero. Ambas funciones viven en un conjunto de medida $\le e^{-t}/M$ por $\int S=1$. Al proyectar $U$ en los monomios de índices $\epsilon\in\{0,1\}^k$ se obtiene exactamente $c_k G$. En efecto $\int U\bar z^\epsilon$ no depende de $\epsilon$, pues $\bar z g_0(z)=g_0(\bar z)$ y se pueden invertir las coordenadas de índice uno sin cambiar $S$. El producto interno con $G$ vale $c_k$ y $\int |G|^2=1$.

### 7.2. Proyectar con pesos complejos

Para fases arbitrarias $|\omega_\epsilon|=1$ considero
$$
       H(z)=2^{-k/2}\sum_{\epsilon\in\{0,1\}^k}\omega_\epsilon z^\epsilon .
$$
Entonces $\int |H|^2=1$ y, para toda función convexa continua $\Phi$ en $[0,2^k]$,
$$
            \int\Phi(|H|^2)\le\int\Phi(S).
 \tag{21}
$$
La prueba es por inducción. Escribo $H=(A+z_k B)/\sqrt2$ con dos polinomios del tipo anterior en $k-1$ variables. Dados sus valores, el cuadrado tiene la ley de $r+|AB|\cos\theta$ con $r=(|A|^2+|B|^2)/2$. La media de $\Phi(r+a\cos\theta)$ es convexa y par en $a$ dentro de $[-r,r]$, de modo que está acotada por su valor en $a=r$. Esto da la media de $\Phi(rY)$. Por convexidad se puede mayorar por la semisuma de las medias de $\Phi(|A|^2Y)$ y $\Phi(|B|^2Y)$. Aplicando la inducción para cada $Y$ se obtiene (21), con igualdad en la dimensión cero.

Tomo $M$ bloques disjuntos, cada uno con $k$ variables y una variable circular adicional $\tau_j$, en total $d=(k+1)M$ variables además de $z_0$. Se pone un subíndice $j$ en las funciones que dependen de las primeras $k$ variables del bloque $j$. Cada $H_j$ admite fases propias. Escribo $(\tau,z)$ para las $d$ coordenadas que en (17) se denotaban simplemente por $z$. Para
$$
          Z_j=\min(|H_j|^2,M e^{-t})
$$
se tiene $\int Z_j\ge\int\min(S,M e^{-t})\ge1/2-o(1)$ por (21) con el negativo de la función cóncava y por (20). La varianza de $M^{-1}\sum_j Z_j$ es $\le e^{-t}$ por independencia, $Z_j^2\le M e^{-t} Z_j$ y $\int Z_j\le1$. La media del módulo de la diferencia entre la raíz de la media muestral y la raíz de su esperanza es $\le e^{-t/4}$, por $|\sqrt x-\sqrt y|\le\sqrt{|x-y|}$ y Cauchy. Por tanto
$$
       \int\left(\frac1M\sum_{j=1}^M|H_j|^2\right)^{1/2}
                  \ge 1/\sqrt2-o(1) .
 \tag{22}
$$
Todas estas cotas son uniformes en las fases, incluso si algunas de ellas se repiten en distintos bloques.

### 7.3. Superposición y portadora

Las variables $\tau=(\tau_1,\ldots,\tau_M)$ son independientes y uniformes en el círculo. Son coordenadas del toro que después se muestrean junto con las demás. Cuando se indica $\mathbb E_\tau$ de una integral, esta última corresponde a las variables restantes. Para $\delta=0,1$ uso la función **real**
$$
 V_\delta(z_0,\tau,z)=
     \frac1{\sqrt M}\sum_{j=1}^M
       \big(\delta R_j+\Re(z_0\tau_j U_j)\big).
 \tag{23}
$$
Para $\delta=1$ es no negativa. La unión de soportes tiene medida $\le e^{-t}$. Integrando sobre todas las coordenadas,
$$
          D_\delta^2=\int V_\delta^2
             =(\delta+1/2)d_k+O(e^{-t})\longrightarrow(2\delta+1)/4.
 \tag{24}
$$
La diagonal se calcula integrando en $z_0$. Para los términos cruzados se usa que el módulo de cada sumando antes de dividir por $\sqrt M$ es $\le2R_j$, que los $R_j$ son independientes y que $(\int R)^2\le e^{-t}/M$ por Cauchy. Pongo $V=V_\delta/D_\delta$ para $k$ grande.

La operación modelo del adjunto conserva $z_0(\tau,z)^b$ y $\bar z_0(\bar\tau,\bar z)^b$ para $b\in\{0,1\}^d$, con el **mismo** peso $\omega_b$ de módulo uno en ambos casos. Anula el resto. Si $H_j$ tiene los pesos de los vértices con exponente uno en $\tau_j$ e índices cero fuera del bloque $j$, la imagen de $V$ es
$$
 Y_\delta
  =\frac{c_k}{2D_\delta}\big(z_0 A_\tau+\bar z_0 B_\tau\big),\qquad
 A_\tau=\frac1{\sqrt M}\sum_j\tau_j H_j(z),\qquad
 B_\tau=\frac1{\sqrt M}\sum_j\bar\tau_j H_j(\bar z).
 \tag{25}
$$
Se usa §7.1 en las primeras $k$ variables de cada bloque y se conserva la frecuencia uno de $\tau_j$ con las frecuencias del cubo de ese bloque. El término con $R_j$ carece de $z_0$ y desaparece. Con fases complejas no se sustituye $B_\tau$ por $\bar A_\tau$.

Para valores fijos $v_j\in\mathbb C$, $Z=\sum_j\tau_j v_j$ tiene segundo momento $s=\sum|v_j|^2$ y cuarto $2s^2-\sum |v_j|^4$ por independencia y $\mathbb E\tau_j^2=0$. Hölder da $\mathbb E |Z|\ge\sqrt{s/2}$. Aplicado a (25) y (22), resulta
$$
      \mathbb E_\tau\int |A_\tau|\ge 1/2-o(1),\qquad
      \mathbb E_\tau\int |B_\tau|\ge 1/2-o(1).
$$
Para $a,b\in\mathbb C$,
$$
  \int_{|z_0|=1}|z_0 a+\bar z_0 b|\,dz_0
         \ge \frac2\pi (|a|+|b|).
$$
Tras una rotación basta considerar $a,b\ge0$ y tomar el módulo de la parte real $(a+b)\cos\theta$. Junto con (24) se deduce
$$
        \int |Y_\delta|
                \ge \frac{1}{\pi\sqrt{2\delta+1}}-o(1).
 \tag{26}
$$
La integral final incluye el promedio sobre las fases auxiliares $\tau$. La estimación vale para **cada** lista de los pesos $\omega_b$ y el error tiende a cero con $k$ de forma uniforme.

### 7.4. Coeficientes del cuadrado

Uniformemente en $\delta$,
$$
   \sup_{b'\ne0}|\widehat {V^2}(b')|
            \ll e^{-t}+M^{-1},\qquad b'\in\mathbb Z^{d+1}.
 \tag{27}
$$
En particular $k$ veces el supremo tiende a cero. Los términos cruzados completos de (23) cuestan $O(e^{-t})$ en norma uno como en (24). Cada coeficiente de la diagonal que usa una variable distinta de $z_0$ procede a lo sumo de un bloque y cuesta $O(1/M)$. Los coeficientes no constantes que solo usan $z_0$ son cero. En efecto al integrar el cuadrado en las $\tau_j$ se puede sustituir cada una por $z_0\tau_j$ y la media resultante es independiente de $z_0$.

## 8. Transferencia en todos los bloques del intervalo

### 8.1. Parámetros en su orden

Primero fijo $k$ suficientemente grande en §7, con $M$ y $d=(k+1)M$ **fijos respecto a $n$**. Tomo un entero $B(k)\ge1$ suficientemente grande y en (12) uso $\mathcal F=\{b:\|b\|_\infty\le B(k)\}$. Los signos $\omega_b$ de los vértices se tomarán iguales a $\bar\beta_{p_b}$. Para todo numerador $a$ admitido en §5, evalúo por (17). Sobre una señal periódica completa de entrada $V$ se tiene
$$
     \left\|T_\beta^* (V\big|_{\rm per})-
                  Y_\delta\big|_{\rm per}\right\|_\infty
           \le 1/k+o_{n\to\infty,\,k\ \mathrm{fijo}}(1) .
 \tag{28}
$$
La primera expresión indica que se aplica $T_\beta^*$ a la evaluación periódica de $V$. En efecto $V$ es suave y solo tiene potencias $0,\pm1$ de la portadora $z_0$. Tiene serie de Fourier absolutamente convergente por integración por partes. Como hay dos funciones para cada $k$, se puede elegir $B(k)$ para que la suma de módulos de los coeficientes exteriores, multiplicada por la cota uniforme de $\|m_\beta\|_\infty$, sea $\le1/k$. La acción sobre un monomio se calcula con el símbolo $\overline{m_\beta}$, por lo que la cola de la salida tiene ese coste también si se identifican algunas frecuencias. Dentro del corte (15)–(16) reproducen (25) salvo $o_{n\to\infty,\,k\ \mathrm{fijo}}(1)$ uniforme. Para $b_0=-1$ se usa el índice $-b$ en (15).

La media de $|Y_\delta|$ en un período difiere de su integral en el toro en $o_{n\to\infty,\,k\ \mathrm{fijo}}(1)$, uniformemente en todas las fases y $a$. La regla de medias de §5 da la igualdad para todo polinomio de grado fijo una vez que $n$ es grande. Se puede aproximar el módulo de estos polinomios por polinomios trigonométricos uniformemente sobre la familia, por ejemplo aproximando la raíz cuadrada del módulo al cuadrado por polinomios reales en el intervalo compacto de sus valores para $k$ fijo. De forma equivalente se pueden convolucionar los módulos con los núcleos de Fejér producto, pues para $k$ fijo están uniformemente acotados y son equicontinuos. Como $q^2/N=o(1)$, la aproximación de la media vale también en cualquier tramo de longitud $\ge N$, descartando los períodos incompletos.

### 8.2. Numeradores distintos para separar los cuadrados

Parto $J$ en $m_0=\lfloor |J|/(4kN)\rfloor$ bloques sucesivos de longitud $4kN$, agregando el resto al último, que queda con longitud $<8kN$. Para $k$ fijo y $n$ grande, $m_0\to\infty$. Las frecuencias de (17) se calculan en cada bloque con un numerador $a$ propio. Se evalúan todas las variables, también $\tau$, de modo que (26) se aplica en cada bloque físico por separado. Los pesos $\beta_p$ del problema son constantes en los numeradores. La proyección de (25) usa que los dos centros opuestos de cada vértice tienen el mismo peso.

Podemos fijar los $A_*/2<a\le A_*$ sin conocer los signos de forma que todos los residuos
$$
   a(b_0 q-b\cdot h)\pmod {q^2},\qquad
   0<\max(|b_0|,\|b\|_\infty)\le B_n
 \tag{29}
$$
sean distintos y no nulos, incluso entre bloques. Dentro de uno se probó en §5. Para $k$ fijo la lista $\mathcal F$ es finita, y $R_*=\prod_{b\in\mathcal F}p_b$ tiene $\log R_*=O_k(\log n)$. Por §4.2, $\varphi(R_*)/R_*\gg_k1/L$. Además $2^{\omega(R_*)}=n^{o(1)}$ para $k$ fijo porque $\omega(R_*)!\le R_*$. La inclusión y exclusión da
$$
 \#\{A_*/2<a\le A_*:(a,R_*)=1\}
   = (A_*/2)\varphi(R_*)/R_*+O(2^{\omega(R_*)})
   \gg_k A_*/L.
$$
Para un índice nuevo no nulo y uno ya usado, la coincidencia prohíbe a lo sumo un $a$, pues $A_*|b_0 q-b\cdot h|<q^2$. Así, en cada paso se pierden a lo sumo
$$
    m_0(2B_n+1)^{2(d+1)}
      \ll_k n^{1-\alpha+\eta/4}
      =o(A_*/L).
$$
La desigualdad usa $3\rho-1>10\eta$. Esto prueba la selección sucesiva. En particular no se ha supuesto independencia de los distintos arcos de longitud $1/N$.

### 8.3. Normas, bordes y signo común

Sea $V_n(x)$ la evaluación (17) de $V_\delta/D_\delta$ en cada bloque, con el $a$ propio, y cero en $I\setminus J$ y fuera de $I$. En cada período completo la fracción de posiciones del soporte es $\le e^{-t}$, pues para cada bloque de variables del toro el indicador de $S>M e^t$ se mayora por $S/(M e^t)$ y la media de $S$ en el período es exactamente uno. Vale por tanto
$$
      |\operatorname{supp} V_n|/n\le (1+o_{n\to\infty,\,k\ \mathrm{fijo}}(1))e^{-t}.
 \tag{30}
$$
Se puede cubrir cada bloque físico por períodos de largo $q^2$ con exceso de longitud $<q^2$. Además $\|V_n\|_\infty$ está acotada en función de $k$.

En cada tramo de longitud $4kN$ dejo libres $N$ sitios de cada extremo. Para los $(4k-2)N$ sitios interiores la convolución lee solo la señal propia. Aplico (28) y la regla de medias a esa longitud, tomando solo el primer tramo de $4kN$ en el último bloque. Cada media de $|Y_\delta|$ en esos interiores aproxima la integral de (26), uniformemente en los pesos y numeradores. El resto de los sitios contribuye una cantidad no negativa. Por tanto
$$
 \liminf_{n\to\infty}\inf_\beta E_I |T_\beta^*V_n|
    \ge (1-1/(2k))
       \left(\frac1{\pi\sqrt{2\delta+1}}-o_{k\to\infty}(1)-1/k\right).
 \tag{31}
$$
En esta notación, al tomar el límite en $n$, $k$ está fijo. El error que depende solo de $k$ es el de (26).

## 9. Uniformidad de Fourier y paso a una sola sucesión

En cada bloque aproximo el cuadrado de la función normalizada $V$ del toro por su suma parcial de índices $\max(|b_0|,\|b\|_\infty)\le B_n$. El error uniforme es $\le n^{-3}$ para $n$ grande según $k$. En efecto, por suavidad, para todo $D'$ fijo el módulo de cada coeficiente es $O_{k,D'}((1+\|b'\|_\infty)^{-D'})$, integrando por partes en la coordenada mayor. La cola cuesta $O_{k,D'}(B_n^{d+1-D'})$. Se elige $D'>d+1+32(d+1)/\eta$ y el máximo se toma sobre solo dos funciones para $k$ fijo. El término constante es exactamente uno. Este corte creciente solo se usa para los cuadrados. La clasificación de los compuestos en (15) solo se exigió hasta el corte fijo $B(k)$.

Por (29) todos los demás términos de todos los bloques tienen frecuencias distintas de la malla de paso $1/q^2$. Sobre la intersección con un intervalo cualquiera $B\subseteq I$, la suma de un carácter tras trasladar la frecuencia por $-\theta$ tiene módulo a lo sumo
$$
                 \min(8kN,(2\|\xi-\theta\|_{\mathbb T})^{-1}),
$$
con la convención usual cuando coinciden. El coste de la frecuencia más cercana es $\le8kN\epsilon_k$, con $\epsilon_k=\sup_{\delta,b'\ne0}|\widehat {V^2}(b')|$ y $k\epsilon_k\to0$ por (27). Para el resto uso módulos de los coeficientes $\le1$ y sumo la serie armónica en la malla. El coste es $O(q^2\log q)=o(N)$. Esto da, uniformemente en los intervalos y en $\theta$,
$$
 \left|\sum_{x\in B\cap J}(V_n(x)^2-1)e(-\theta x)\right|
      \le 8kN\epsilon_k+O(q^2\log q)+n^{-2}.
 \tag{32}
$$
La prueba incluye $\theta=0$. En particular la media del cuadrado en cada bloque se trató con el mismo término constante, sin presuponer que coincidiese exactamente con uno antes de retirar los períodos incompletos.

Para $V_n$ nula fuera de $J$ se pagan además $2(N-1)$ sitios de borde. De (32) resulta $\|V_n\|_{2,I}^2=1+O(N/n)$ para $k$ grande y $n$ grande según $k$. Dividir por $\|V_n\|_{2,I}$ mantiene (5) pues el cambio del cuadrado tiene media absoluta $O(N/n)$. Si se pone $V_n=1$ en los sitios de $I\setminus J$, la estimación (32) vale en todo $B$, el soporte crece en $o(n)$ y (31) sigue válida por los mismos interiores. En ese caso el cambio de normalización cuesta $o(N/n)$ al enviar $k$ a infinito tras $n$.

Por último elijo umbrales enteros crecientes de $n$ para cada $k$ sucesivo, de modo que desde cada umbral se cumplan (12), (28)–(32) con los errores que tienden a cero en $n$ menores que $1/k$ en sus escalas, y $\|V_n\|_\infty\le n^{1/k}$, ampliando el umbral si hace falta. Se usa ese $k$ hasta el umbral siguiente. Todo es uniforme en $\beta$ y los umbrales no dependen de él. Las estimaciones (30)–(32) para la sucesión normalizada dan (4)–(5) para **todos** los tamaños grandes. La construcción se puede llevar a cabo con los mismos bloques para las dos elecciones de $\delta$. En el paso por (1) se conserva el testigo dual con soporte en $J$. Solo el $f$ que da la fase en el producto interno precisa conocer los signos.

## 10. Tampoco basta el tamaño del soporte de la entrada en la banda de ensayo

Las entradas equilibradas de §2 gozan de dos restricciones adicionales que conviene separar.

**Presupuesto cuadrático.** Antes de aplicar el operador, la entrada $1_{I\setminus H}D_c$ satisface
$$
     \|1_{I\setminus H}D_c\|_{2,I}^2\le
        B_\beta^2+o(1),\qquad
     B_\beta^2=a^2\left(s_A+\frac{|\sum_{p\in A}\bar\beta_p/p|^2}{s_C}\right)
              \le s_A+s_C<1 .
$$
En cada sitio queda como máximo un acierto. La cota se obtiene sumando las normas de cada clase al cuadrado con su peso, con un redondeo por primo. Si en (1) se añade solo $\|f\|_{2,I}\le B_\beta$, el testigo de (4) sigue dando $B_\beta/\pi-o(1)$ como cota inferior, tomando $f$ de módulo $B_\beta$ con la fase óptima. El cociente $a s_A/B_\beta\le\sqrt{s_A}$ es estrictamente inferior a $1/\pi$ en el límite para $\log(v/u)<1/\pi^2$. Sin signos, es decir con $\beta_p=1$, se tiene incluso
$$
       (a s_A/B_\beta)^2=s_A s_C/(s_A+s_C)
          \le (s_A+s_C)/4\le (1-\log 2)/4+o(1)<1/\pi^2 .
$$
Esto excluye esa modificación de (9) en todas las bandas sin signos.

**Presupuesto de soporte.** Sea $m_n/n\to s\in(0,1)$, con $m_n$ enteros, y sea $U_{\beta,n}^{[m_n]}$ la expresión de la izquierda de (1) añadiendo $|\operatorname{supp}f|\le m_n$. Para cierta sucesión $h_n\to0$, independiente de $\beta$,
$$
  \liminf_n\inf_\beta U_{\beta,n}^{[m_n]}(h_n)
       \ge \frac{s}{2}\sqrt{\log(1/s)} .
 \tag{33}
$$
Para signos reales y entradas reales se obtiene al menos $11s/10$ si $s<e^{-4}$. En particular, tomando $m_n=\lfloor s_A n\rfloor$ y $s=\log(v/u)<e^{-4}$ quedan superados los $a s_A$ de §2 en ambos casos. Esto incluye $u=0{,}368,\ v=0{,}370$ pues $\log(185/184)<1/184<e^{-4}$. En esta variante el presupuesto es incluso menor que $(s_A+s_C+o(1))n$, el que tendrían las entradas de §2 si $w\to0$ por el recuento de clases simples. Multiplicando esas pruebas por $a$ se respeta además $\|f\|_{2,I}\le a\sqrt{s_A}\le B_\beta$ y aún se supera $a s_A$.

### 10.1. Salida de referencia para una entrada dual compleja

Uso el mismo cubo, ampliando si hace falta el corte fijo $B(k)$ y los umbrales de §9. Tomo como entrada dual del toro
$$
     V_*=z_0 M^{-1/2}\sum_j\tau_j U_j,\qquad
     D_*=\|V_*\|_2,\qquad
     Y_*=(c_k/D_*)z_0 A_\tau .
$$
Se tiene $D_*^2=d_k+O(e^{-t})\to1/2$ por los mismos términos cruzados que en (24). La proyección de $V_*/D_*$ es $Y_*$ por (25). La cota (27) vale para los coeficientes no constantes del cuadrado del módulo, pues la portadora desaparece en ese cuadrado. Se conservan (28), (30) y (32) con esta interpretación.

Denoto por $\mathcal Z$ una variable gaussiana compleja con densidad $\pi^{-1}\exp(-|z|^2)$ en el plano y por $\mathcal N$ una normal real estándar. Para $\lambda\ge0$ escribo $\Phi_\lambda(w)=(|w|-\lambda)_+$. Uniformemente en $\lambda$ y todos los pesos se cumple
$$
   \int \Phi_\lambda(Y_*)
            \ge \mathbb E\Phi_\lambda(\mathcal Z/2)-o(1).
 \tag{34}
$$
Con $\beta_p$ reales vale también
$$
   \int \Phi_\lambda(Y_0)
            \ge \mathbb E\Phi_\lambda(\mathcal N/2)-o(1).
 \tag{35}
$$

Para la prueba, en (34) se puede cambiar $c_k/D_*$ por $1/\sqrt2$ con error $o(1)$ por la convergencia uniforme, la propiedad de Lipschitz de $\Phi_\lambda$ y $\mathbb E_\tau\int|A_\tau|^2=1$. En (35) $Y_0=(c_k/D_0)\Re(z_0 A_\tau)$ y se cambia el factor por uno. Para $z,z_0$ fijos sustituyo cada $H_j$ en $A_\tau$ por el complejo de la misma dirección y módulo $\min(|H_j|,\sqrt{M e^{-t}})$, tomando cero si es cero. Este cambio solo puede reducir la esperanza en $\tau$ de cualquiera de las funciones convexas de $A_\tau$ que quedan. En efecto cada contracción radial es la media de dos cambios de signo con probabilidades apropiadas. Por Jensen e independencia el promedio inicial domina al contraído, ya que cada cambio de signo conserva la ley de $\tau$.

La suma contraída tiene sumandos de módulo $\le e^{-t/2}$ y, a $z$ fijo, la suma de sus cuadrados de módulos es $r_z^2=M^{-1}\sum_j Z_j$ con las $Z_j$ de §7.2. Fuera de una parte de medida $o(1)$ del toro se cumple $1/2-o(1)\le r_z^2\le2$, por la media y la varianza allí probadas. En esa parte buena sustituyo los sumandos independientes por gaussianas complejas centradas de la misma covarianza. Cada covarianza es la identidad real de dos por dos multiplicada por la mitad del cuadrado del módulo original, por la uniformidad de $\tau_j$ en el círculo. La suma gaussiana tiene ley $r_z\mathcal Z$.

Justifico la uniformidad de esta sustitución. Las pruebas sobre el plano, con la rotación y la eventual parte real, son de constante de Lipschitz $\le1$. Convolucionarlas con una densidad suave fija reescalada a una bola de radio $\epsilon>0$ cuesta $\le\epsilon$ uniformemente. Sus terceras derivadas después de convolucionar son $O(\epsilon^{-2})$ por la cancelación de las derivadas del núcleo y la cota de Lipschitz. Como en (20), al reemplazar de uno en uno se cancelan los términos hasta orden dos. Los terceros momentos absolutos de ambos tipos de sumando suman $O(e^{-t/2}r_z^2)$. El error es, pues, $O(\epsilon+\epsilon^{-2}e^{-t/2})=o(1)$, por ejemplo con $\epsilon=e^{-t/8}$. Por invariancia de rotación y $r_z\ge1/\sqrt2-o(1)$ se obtienen (34) y (35) usando la monotonía en el módulo y $\Re\mathcal Z$ de ley $\mathcal N/\sqrt2$. Descartar la parte mala para la minoración solo pierde $o(1)$ respecto a la media gaussiana final, acotada independientemente de $\lambda$.

### 10.2. Escoger los sitios al final

En la transferencia de §8 se puede promediar $\Phi_\lambda$ de la salida en lugar del módulo de la salida. Los errores siguen siendo uniformes en $\lambda\ge0$ por la propiedad de Lipschitz y porque las funciones sobre el toro están uniformemente acotadas y son equicontinuas para $k$ fijo. Las posiciones no usadas en (31) contribuyen cantidades no negativas. La pérdida de la fracción de bordes respecto al lado gaussiano es $O(1/k)+o(1)$ por la acotación de esos primeros momentos. La normalización final solo cuesta $o(1)$ en esas medias por la cota $\ell^2$ de $T_\beta^*$. Por tanto los testigos $g_n$ de soporte $o(n)$ y norma dos normalizada uno, complejos para (34) y reales para (35), satisfacen
$$
       E_I \Phi_\lambda(T_\beta^*g_n)
         \ge \mathbb E(X-\lambda)_+-o(1),
$$
con $X=|\mathcal Z|/2$ o $|\mathcal N|/2$ respectivamente. Se puede usar una misma sucesión de tamaños de soporte tomando el máximo de los dos. En particular, tomando $\lambda=0$ se obtiene $\sqrt\pi/4-o(1)$ como cota inferior en (1) con el testigo complejo, y $1/\sqrt{2\pi}-o(1)$ con el real si los signos son reales.

En el producto interno contra $g_n$, para maximizar sobre entradas del presupuesto indicado se eligen las fases y las $m_n$ posiciones más grandes de $|T_\beta^*g_n|$. En la versión real bastan los signos. El resultado es exactamente
$$
    \inf_{\lambda\ge0}\left\{\frac{m_n}{n}\lambda+
                        E_I\Phi_\lambda(T_\beta^*g_n)\right\}
    \le U_{\beta,n}^{[m_n]}(h_n)
$$
por (1), con $h_n n$ al menos el tamaño del soporte de $g_n$. La igualdad con la suma de los mayores valores dividida por $n$ se verifica eligiendo como umbral el último valor tomado, incluso si hay empates. Para $b>0$ la expresión entre llaves es al menos $b\min(m_n/n,\mathbb P(X\ge b))-o(1)$, distinguiendo $\lambda\le b$ y $\lambda>b$. En el caso complejo $\mathbb P(X\ge b)=e^{-4b^2}$ por integración polar. Tomando $b=\sqrt{\log(1/s)}/2$ se prueba (33).

En el caso real tomo $b=11/10$. Por integración por partes,
$\int_x^\infty e^{-y^2/2}\,dy\ge x e^{-x^2/2}/(1+x^2)$ para $x>0$. Con $x=11/5$ se obtiene $\mathbb P(|\mathcal N|\ge11/5)>e^{-4}$ usando $e^{79/50}>1+79/50+(79/50)^2/2$ y $\pi<22/7$. Resulta la cota real anunciada. El orden de los máximos importa de nuevo, ya que las posiciones elegidas para $f$ pueden depender de todos los signos.

### 10.3. Mejores constantes en las entradas duales reales y no negativas

En (34) con $\lambda=0$ se obtiene $\int|A_\tau|\ge\sqrt\pi/(2\sqrt2)-o(1)$ porque $c_k/D_*\to1/\sqrt2$. Lo mismo vale para $B_\tau$, integrando sobre todas las coordenadas del toro y usando la invariancia al invertir $\tau,z$. Son estimaciones separadas y valen incluso con dos listas de pesos de módulo uno distintas. Volviendo a la integración en $z_0$ de §7.3 se mejora (26) a
$$
      \int |Y_\delta|\ge \frac1{\sqrt{2\pi(2\delta+1)}}-o(1).
$$
En particular (4) vale con $1/\sqrt{2\pi}$ para **todo** $\beta$ complejo y el mismo testigo real, y con $1/\sqrt{6\pi}$ para el testigo no negativo de (23). En el ensayo del presupuesto cuadrático del §10 ya se supera $a s_A$ para cualesquiera pesos de módulo uno si $\log(v/u)<1/(2\pi)$, pues $a s_A/B_\beta\le\sqrt{s_A}$.

Se puede obtener con un testigo **no negativo** distinto
$$
        \liminf_n\ \inf_\beta E_I|T_\beta^*g_n|
                       \ge\frac1{2\sqrt\pi}
$$
con los demás controles de (4)–(5). En efecto para $|w|=1$ considero
$$
    \chi(w)=\tfrac12\left(\Re w+\sqrt{(\Re w)^2+k^{-2}}\right),
    \qquad
    V_+=\frac1{\sqrt M}\sum_j R_j
          \chi\left(z_0\tau_j\frac{G_j}{|G_j|}\right).
$$
Se toma el sumando cero donde $G_j=0$. La función es suave por el recorte de $R_j$ en un entorno de esos ceros y es no negativa. Como $\int\chi^2=(1+k^{-2})/4$ en el círculo, el cálculo de (24) da
$$
       D_+^2=\int V_+^2=(1+k^{-2})d_k/4+O(e^{-t})\longrightarrow1/8.
$$
Para $V_+/D_+$ se mantienen (27), (30) y (32) por las mismas pruebas. En especial los sumandos están mayorados por $2R_j$ y al integrar en $\tau$ desaparece la dependencia de $z_0$ en el cuadrado.

La parte impar bajo $z_0\mapsto-z_0$ de $V_+/D_+$ es exactamente $V_0/(2D_+)$ pues $\chi(w)-\chi(-w)=\Re w$. Sobre esa parte se usa (28) con polinomio de referencia $D_0 Y_0/(2D_+)$. La parte par puede incluir potencias altas de $z_0$, cuyas frecuencias no se clasificaron en (15). A $k$ fijo la corto a un polinomio de grado fijo en todas las coordenadas, con solo exponentes pares de $z_0$. La cola cuesta en la salida $\le1/k$ por convergencia absoluta como en (28). Multiplicar cada coeficiente del corte por el símbolo del adjunto en su frecuencia evaluada da un polinomio $P$ todavía par en $z_0$, de grado y suma de módulos de coeficientes acotados según $k$, aunque pueda depender de $n$, del numerador y de todos los signos.

Por la regla de medias de §8.1 se transfiere uniformemente a los interiores la integral
$$
    \int\left|D_0Y_0/(2D_+)+P\right|
       \ge\frac{D_0}{2D_+}\int|Y_0|
       \ge \frac1{2\sqrt\pi}-o(1).
$$
La primera desigualdad sale de promediar en $z_0$ y $-z_0$ y de la desigualdad triangular. En la segunda se usa $D_0/(2D_+)\to1/\sqrt2$. El resto de §§8–9 se aplica sin cambio, ampliando los umbrales para incluir los nuevos cortes, y prueba la afirmación.

## 11. En la banda de ensayo se puede prescribir la lista completa de valores

El siguiente ensayo distingue la distribución de los valores de la posición aritmética que ocupa cada uno. Tomo
$$
      u=0{,}368,\qquad v=0{,}370,\qquad s=\log(185/184).
$$
Sea $v_1,\ldots,v_n$ cualquier lista compleja de módulos $\le1$, de media $o(1)$. Supongo que $m=m_n$ de sus entradas, numeradas primero, tienen el mismo módulo $a_n$ separado de cero y que $m/n\to s$. No se exige igualdad de argumentos. Para el soporte $E_n$ del testigo dual complejo de §10, independiente de la lista y de $\beta$, se tiene
$$
 \liminf_n\ \frac{1}{a_n}
   \max_{\sigma\in\mathfrak S_n}
          \|T_\beta f_\sigma\|_{2,E_n}
       \ge 0{,}00546>1{,}007\,s,\qquad
       f_\sigma(x)=v_{\sigma(x)}\quad (x\in I).
 \tag{36}
$$
Las entradas se prolongan por cero y la afirmación vale para cualquier sucesión de fases y listas bajo las hipótesis. Si la lista es real se conserva esa propiedad. La prueba por producto interno con un vector complejo sigue siendo una minoración por Cauchy, sin identificar el máximo real con un dual complejo. La prueba descompone la elección de las posiciones en unas cuotas fraccionarias y un redondeo exacto para un objetivo lineal.

### 11.1. Los mayores valores en cualquier dirección compleja

Escribo $y=T_\beta^*g_n$ con el testigo complejo de (34). Para $|\gamma|=1$ sea $u_x=\Re(\gamma\bar y(x))$. Uniformemente en la dirección y $\lambda\ge0$,
$$
          E_I(u_x-\lambda)_+
               \ge \mathbb E(\mathcal N/\sqrt8-\lambda)_+-o(1).
 \tag{37}
$$
En (34)–(35) basta usar la prueba convexa de constante de Lipschitz uno $w\mapsto(\Re(\gamma\bar w)-\lambda)_+$ sobre la salida compleja. La reducción a los sumandos contraídos, el reemplazo por gaussianas y la transferencia a los bloques son uniformes en esas rotaciones. Para la sustitución $r_z\ge1/\sqrt2-o(1)$ se usa que $\mathbb E(c\mathcal N-\lambda)_+$ es creciente para $c\ge0$, por simetría y convexidad. La parte real de una rotación de $\mathcal Z/2$ tiene la ley $\mathcal N/\sqrt8$. Además $E_I y=o(1)$, pues $T_\beta^*g_n$ vive en $I$, su suma es $\overline{m_\beta(0)}\sum g_n$ y $E_I|g_n|=o(1)$.

Para $x_0=51/20$ denoto por $\varphi$ la densidad normal estándar. Se cumplen las desigualdades estrictas
$$
  \mathbb P(\mathcal N\ge x_0)<0{,}00540
       <0{,}00542<s<0{,}005421,\qquad
  \varphi(x_0)/\sqrt8>0{,}00546>1{,}007\,s .
 \tag{38}
$$
Detallo cotas racionales reproducidas en el control. Para $x>0$ pongo $I_j=\int_0^\infty t^j e^{-xt-t^2/2}\,dt$. Se tiene $I_1=1-x I_0$ e $I_{j+1}=j I_{j-1}-x I_j$ si $j\ge1$, por partes. De $I_5>0$ resulta
$$
  \frac{\mathbb P(\mathcal N\ge x)}{\varphi(x)}
         =I_0<\frac{8+9x^2+x^4}{15x+10x^3+x^5}.
$$
Para (38) basta la serie alternada de $\log(1+1/184)$ hasta grados dos y tres, $3{,}14<\pi<22/7$ y los polinomios de Taylor de grados 21 y 22 para $\exp(-x_0^2/2)$. Los términos de la cola decrecen en módulo. Se puede acotar $\pi/4$ por las series alternadas de $\arctan(1/2)+\arctan(1/3)$.

Sea $D_m(\gamma)$ la suma de los $m$ valores mayores de $u_x$ dividida por $n$. Ahora hay que permitir umbrales negativos,
$$
        D_m(\gamma)=\inf_{\lambda\in\mathbb R}
             \left(\frac mn\lambda+E_I(u_x-\lambda)_+\right).
$$
Para $\lambda\ge0$ uso (37) y cobro solo la contribución lineal en $\mathcal N\ge x_0$. La expresión entre paréntesis queda acotada inferiormente por
$$
   \frac{\varphi(x_0)}{\sqrt8}
      +\lambda\left(\frac mn-\mathbb P(\mathcal N\ge x_0)\right)-o(1)
      \ge0{,}00546-o(1)
$$
por (38) y $\mathbb E\,\mathcal N1_{\mathcal N\ge x_0}=\varphi(x_0)$. Para $-1\le\lambda\le0$ basta (37) en cero, descontando $m/n$, y queda al menos $1/(4\sqrt\pi)-s-o(1)$. Para $\lambda<-1$ se usa $E_I u_x=o(1)$ y queda al menos $1-s-o(1)$. Se ha probado la minoración uniforme $D_m(\gamma)\ge0{,}00546-o(1)$.

### 11.2. Asignación con todas las multiplicidades prescritas

Sea $b=(n-m)^{-1}\sum_{i>m} v_i$. Para cada $i\le m$ pongo una masa $1/m$ en cada una de las $m$ mejores posiciones para $\Re((v_i-b)\bar y(x))$, arbitrarias si el factor es cero. Cada fila tiene masa uno y la suma en cada posición es $\le1$. Reparto el hueco de cada posición por igual entre las $n-m$ filas restantes. También estas filas tienen masa total uno. Para la matriz obtenida $(w_{ix})$,
$$
 \begin{split}
 \frac1n\sum_{i,x}w_{ix}\Re(v_i\bar y(x))
    &\ge\Re(b E_I\bar y)+(0{,}00546-o(1))\frac1m\sum_{i\le m}|v_i-b|\\
    &\ge 0{,}00546\,a_n-o(1).
 \end{split}
$$
En la última desigualdad se usa $|v_i-b|\ge a_n-\Re(b\bar v_i)/a_n$. Si $S=\sum_{i\le m}v_i$, entonces $b=-S/(n-m)+o(1)$ por la media de la lista y el término adicional tras promediar es $|S|^2/(m(n-m)a_n)+o(1)$.

Hay una permutación que no empeora el objetivo. Si quedan entradas estrictamente entre cero y uno, cada fila o columna incidente con una de ellas contiene al menos dos, por la suma entera. El grafo bipartito de esas entradas contiene un ciclo par. Se alternan incrementos y decrementos iguales en el ciclo con la orientación que no disminuye la suma lineal y se llega hasta una nueva entrada entera. Al repetir solo quedan entradas enteras, con idénticas sumas de filas y columnas. Para la permutación resultante el objetivo es la parte real del producto interno normalizado de $T_\beta f_\sigma$ contra $g_n$, acotado superiormente por la norma de (36). Esto concluye la prueba.

**Aplicación de la distinción.** Si $w\to0$ en §2, la lista de valores de $1_{I\setminus H}D_c$ cumple exactamente las hipótesis con $a_n=a$. Las incidencias simples de $A$ son $(s_A+o(1))n$ por $E_I1_HD\le2w$. La media del total sin recortar es $o(1)$ por $b(c)=0$ y el coste de retirar la parte sobre $H$ es $\le2w$. Incluso sin esa hipótesis se pueden formar listas con $\lfloor n/p\rfloor$ copias del coeficiente de cada primo y ceros en los demás sitios. Para todas esas listas falla el margen de (9) si se permite cualquier permutación, aunque se conserven a la vez el soporte en número de sitios, todas las normas y la distribución de fases. El argumento de redondeo solo permuta valores entre posiciones. No produce una asignación de congruencias que los realice.

### 11.3. Permutar solo en intervalos cortos

La lista ni siquiera tiene que estar disponible a escala global. Fijo
$$
      \alpha-v<\ell<\alpha,\qquad D_n=\lfloor n^\ell\rfloor .
$$
Parto $I$ en celdas consecutivas de $D_n$ posiciones, con una posible celda final más corta. Supongo ahora las hipótesis de (36) por celda completa, permitiendo excepciones que ocupen $o(n)$ posiciones. Es decir, en las celdas buenas la media de los valores tiende a cero y la proporción de las entradas distinguidas de módulo $a_n$ tiende a $s$, uniformemente. En todos los sitios mantengo la cota uno. Entonces (36) vale aun restringiendo las permutaciones a las que **conservan cada celda**.

Para la prueba escojo en §4 un $\rho<v$ suficientemente próximo a $v$ y luego $\eta$ suficientemente pequeño para que $\alpha-\rho+3\eta<\ell$. Para $k$ fijo, en cada bloque de §8 y para cualquier monomio fijo no constante de las $d+1$ variables de (17), incluidas las $\tau$, la frecuencia satisface eventualmente
$$
   \left\|\frac{a(b_0q-b\cdot h)}{q^2}\right\|_{\mathbb T}
       \ge\frac{A_*}{2q^2}\gg n^{\rho-\alpha-3\eta} .
 \tag{39}
$$
En efecto el entero entre paréntesis no es cero, $a>A_*/2$ y el valor absoluto antes de reducir módulo uno es $o(1)$. Por la serie geométrica, su media en **cualquier** intervalo de $D_n$ enteros es $o(1)$. Por aproximación trigonométrica como en §8.1 se transfiere la integral en el toro de cada prueba de (37) a la media en **cada** celda contenida en un interior de bloque. La aproximación es uniforme en los parámetros por la equicontinuidad para $k$ fijo. La pérdida de (28) es $\le 1/k+o(1)$ en cada posición y la renormalización de §9 cuesta $o(1)$ para $k$ fijo, pues las salidas periódicas del modelo están acotadas en función de $k$. Se transfiere asimismo a esas celdas la media cero de $Y_*$ en la portadora. Se puede imponer todo esto en los umbrales de §9.

Descarto las celdas que no estén contenidas en los interiores a distancia $N$ de los extremos de cada bloque físico, usando todo el último bloque salvo sus bordes. Ocupan $O((m_0+1)(N+D_n))=o(n)$ al pasar por la diagonalización. En el resto (37) y la media $o(1)$ de $y$ valen con divisor $D_n$ por celda. Aplico §§11.1–11.2 con ese divisor y el número de entradas distinguidas propio de cada celda buena. Sumando con los pesos $D_n/n$ se obtiene la misma cota para el producto interno global salvo $o(1)$. En las celdas descartadas dejo la lista sin cambiar. Su coste es $o(1)$ por Cauchy, ya que el módulo de la entrada es $\le1$ y $\|y\|_{2,I}\ll1$. La última comparación usa siempre el producto interno global con $g_n$ de norma uno.

En las entradas de §2 bajo $w\to0$, la condición local es automática. Para cada celda completa $B$ escribo $\Delta_B=|B|^{-1}\sum_{x\in B}1_H D(x)$. La media del total sin recorte es $O(n^d/D_n)$ con el exponente superior $d$ de §2, por un redondeo por primo. Aquí $d\le\alpha/2<\ell$. Tras el recorte el coste adicional es $\le\Delta_B$. La proporción de simples de $A$ es $s_A+O(n^v/D_n+\Delta_B)$. Como $\sum_B |B|\Delta_B\le 2wn$, salvo $o(n)$ sitios se pueden exigir ambas aproximaciones con error $o(1)$, descartando por ejemplo las celdas con $\Delta_B>\sqrt{w+1/n}$.

Se puede tomar además $\ell=\alpha-v+o(1)$ en las entradas de §2. Para cada $k$ grande se usan $\ell_k=\alpha-v+1/k$, $\rho_k=v-1/(4k)$ y una $\eta_k>0$ con las desigualdades estrictas anteriores. Al fijar $k$, las demostraciones de §§4–5 y 7–11 tienen márgenes fijos en $n$, por lo que se pueden ampliar de nuevo los umbrales antes de pasar a $k+1$, imponiendo también $n^{d-\ell_k}\le1/k$. La cota de norma dos no depende de $\rho_k,\eta_k$. Así, en el borde $\alpha=2v$, las permutaciones mueven cada valor una distancia a lo sumo $n^{v+o(1)}$. Las posiciones se permutan una vez fijados los signos y la lista. No se garantiza que los nuevos lugares de los valores de un primo sigan en una clase suya.

### 11.4. Desplazamiento acotado, incluso al crecer el intervalo

Se puede lograr algo más fuerte para las listas de §2. Ahora $L$ designa la longitud de una celda, **un entero fijo** independiente de $n$. El símbolo $L$ de §§4 y 8 se lee allí como $\log\log n$. Sea $\mathfrak S_{n,L}$ el conjunto de permutaciones de $I$ que conservan las celdas consecutivas de $L$ sitios, dejando fijos los sitios sobrantes al final.

Para todo $a_0>0$ existen $\epsilon_0>0$ y $L_0$ con la siguiente propiedad. Para cada $L\ge L_0$ fijo hay conjuntos $E_{n,L}\subseteq J$ de tamaño $o(n)$ **independientes de las fases y de la lista**. Considérese cualquier lista de módulos $\le1$ y un $a_n\ge a_0$. Salvo en celdas que ocupen $\le\epsilon_0 n$ sitios, supongo que en cada celda completa la media compleja tiene módulo $\le\epsilon_0$ y hay al menos $0{,}00540\,L$ entradas de módulo $a_n$. Entonces, para toda sucesión de tales listas y fases,
$$
 \liminf_n\ \frac{1}{a_n}
   \max_{\sigma\in\mathfrak S_{n,L}}
          \|T_\beta f_\sigma\|_{2,E_{n,L}}
       \ge 0{,}00546 .
 \tag{40}
$$
La conclusión vale en la banda de ensayo y en cualquier otra para esas hipótesis de lista. Además se puede certificar la minoración mediante un producto interno contra una función compleja de norma dos normalizada uno, con soporte en $E_{n,L}$, que cumple (5) para el cuadrado de su módulo. Esta función dual sí puede depender de la lista y de $\beta$.

La novedad es que las fases de las distintas copias giran a velocidades diferentes dentro de una misma celda de longitud fija. Al promediar el máximo de los productos internos en cada celda se obtiene una comparación con $L$ gaussianas independientes. Se pasa después al límite en $L$ para elegir $L_0$.

### 11.5. Portadoras con distintos restos

Fijo $L$, luego $k$ grande, y uso §7 con $M,t,U,c_k,d_k$ como allí. Solo necesito $d=kM$ coordenadas lentas, en bloques de $k$. En §4 exijo además que todos los vértices sean congruentes módulo $(ML)!$. Basta usar en (13) la clase con más primos de $(P,32P]$ para ese módulo. Se pierde un factor constante, según $k,L$, dentro de la potencia $m$ y (14) sigue siendo suficiente, pues $k,L$ están fijos. Cada $h_i$ es múltiplo del módulo, de modo que **todos** los $p_b$, incluidos los compuestos de la lista fija de §8.1, son coprimos con $(ML)!$ por serlo $q$.

A cada copia $1\le j\le M$ asigno $t_j\in\{0,\ldots,L-1\}$, de modo que cada resto aparezca $M/L+O(1)$ veces. Elijo $a_j$ en $((j-1)L,jL]$ con $a_j\equiv-t_j q\bmod L$. En cada bloque físico de §8 tomo el numerador $a$ de (29) sujeto además a $a\equiv1\bmod L$. Por coprimalidad de $R_*$ con $L$, al imponer esta restricción la cuenta por inclusión y exclusión de §8.2 divide por $L$ su término principal y conserva el error. La selección sucesiva sigue funcionando.

Para las direcciones $h_{ji}$ de la copia $j$ uso las coordenadas
$$
   w_j(x)=e\left(\frac{t_jx}L+\frac{a a_j x}{Lq}\right),\qquad
   z_{ji}(x)=e\left(-\frac{a a_j h_{ji} x}{Lq^2}\right)
                 \quad(1\le i\le k).
 \tag{41}
$$
Para $b$ soportado en esa copia dentro del corte fijo, el monomio $w_j z^b$ se compara con el centro
$$
      \frac{(t_j p_b+a a_j)/L}{p_b}.
$$
El numerador es entero por las congruencias y está entre uno y $p_b-1$ por $a a_j=o(q)$. Es coprimo con $p_b$ porque $a,a_j$ lo son. El error en frecuencia es $a a_j(b\cdot h)^2/(Lq^2p_b)$ en módulo. Multiplicado por $N$ tiende a cero como en §5. Así (15) se aplica con las mismas fases por vértice, incluso si se repite el vértice $q$ en varias copias.

Tomo ahora $\tau_j$ uniformes en el círculo e independientes, **parámetros auxiliares** comunes a todos los sitios. En $J$ y por bloques físicos pongo
$$
  g_\tau(x)=\frac{1}{\sqrt{M d_k}}\sum_j\tau_j w_j(x) U_j(z(x)).
$$
Fuera de $J$ uso cero. El conjunto $E_{n,L}$ se toma como la unión de los soportes de los $U_j$ evaluados en $J$. En los interiores de cada bloque físico, excluyendo $N$ sitios en cada extremo, se tiene
$$
  y_\tau(x)=T_\beta^*g_\tau(x)
     =\frac{c_k}{\sqrt{M d_k}}
         \sum_j\tau_j w_j(x) H_j(z(x))
       +O(1/k)+o_{n\to\infty,\,k,L\ \mathrm{fijos}}(1).
 \tag{42}
$$
Se usan las fases $\bar\beta_{p_b}$ con $b$ de la copia indicada. Como en (28), se amplía antes el corte fijo hasta que la cola de la serie absolutamente convergente de las entradas cueste $\le 1/k$ en la salida. Esta elección depende de $k,L$ y no de las fases.

### 11.6. Control uniforme del soporte y de la norma dual

Las medias de todos los monomios de grado fijo en $z$ coinciden con las del toro sobre un período $Lq^2$, pues sus índices en las direcciones $h_{ji}$ son múltiplos de los $a_j\le ML$ y se aplica (12). Vale también al tomar un sitio cada $L$ enteros, con período de $q^2$ sitios elegidos. El argumento de (30) da $|E_{n,L}|/n\le(1+o(1))e^{-t}$ para $k,L$ fijos.

La estimación (32) para $|g_\tau|^2$ sigue valiendo con $O_L(q^2\log q)$ en vez de $O(q^2\log q)$ y un $\epsilon_k\ll e^{-t}+1/M$, uniformemente en todas las $\tau$. Para verlo, trunco cada producto en las variables $z$ a grado $\lfloor B_n/(ML)\rfloor$ por coordenada, con coste uniforme total $\le n^{-3}$ por §9 a $k,L$ fijos. Las frecuencias, incluida la parte de las portadoras de las copias $j,j'$, son
$$
  \frac{t_j-t_{j'}}{L}+
        \frac{a(b_0 q-b\cdot h)}{Lq^2},\qquad
  b_0=a_j-a_{j'},\qquad b_{li}=a_l m_{li},
 \tag{43}
$$
donde $m$ es el índice de Fourier en $z$. Todos los índices $(b_0,b)$ están dentro de (29). Al multiplicar por $L$ se ve que las frecuencias con índice no nulo son no nulas y no se repiten entre bloques físicos. Dentro de uno solo pueden coincidir con iguales $(b_0,b)$. El índice nulo exige $j=j'$ y $m=0$ porque los $a_j$ son distintos, de modo que el término constante es exactamente uno. Un coeficiente no constante de la diagonal solo puede venir de una copia y cuesta $\le1/M$. Para cada pareja distinta y frecuencia hay como máximo un índice $m$ y se paga $\le(\int |U|)^2/(M d_k)\ll e^{-t}/M^2$. Aun sumando todas las parejas resulta la cota anunciada. El resto de (32) usa ahora la malla de paso $1/(Lq^2)$.

Por tanto $\|g_\tau\|_{2,I}^2=1+O_L(N/n)$ uniformemente, y se conserva (5) tras normalizar. Es importante que la fase auxiliar se pueda escoger al final, sin coste en esta estimación.

### 11.7. Comparación gaussiana en una celda

Para una celda completa $B$ contenida en un interior de (42), escribo $x_B$ para su primer sitio y $v_i$ para su lista en cualquier orden. Sobre $Y\in\mathbb C^L$ considero
$$
   F_B(Y)=\max_{\sigma\in\mathfrak S_L}
        \frac1L\sum_{l=0}^{L-1}\Re(v_{\sigma(l)}\bar Y_l).
$$
Numero aquí la lista desde cero. La función es convexa y de constante de Lipschitz $\le1$ en norma euclídea, pues $|v_i|\le1$. En el lado derecho de (42), dentro de la celda se puede congelar $z$ en $z(x_B)$ y cambiar $w_j(x_B+l)$ por $w_j(x_B)e(t_j l/L)$ con error uniforme $o(1)$ para $k,L$ fijos. En efecto $a a_j/q=o(1)$ y $a a_j H/q^2=o(1)$ y los grados y las sumas de módulos de coeficientes de los $H_j$ son acotados para $k$ fijo. Cada $w_j(x_B)$ se absorbe en la ley de $\tau_j$ al tomar esperanza para esa celda.

Para cada resto $r$ defino en el toro de las variables $z$
$$
    W_r(z)=\frac1M\sum_{j:\,t_j=r}
           \min(|H_j(z)|^2,M e^{-t}).
$$
Como en §7.2, su media está entre $(1/2-o(1))/L$ y $(1+o(1))/L$ y su varianza es $\le e^{-t}(1/L+O(1/M))$ para $k\to\infty$ con $L$ fijo. Para cada $k$ fijo se transfieren las medias del primer y segundo momento a los inicios $x_B$ de celdas de cada interior de bloque físico. Basta la regla de medias cada $L$ enteros de §11.6, con error de períodos incompletos $O_{k,L}(q^2/N)=o(1)$ y aproximación uniforme de las funciones continuas a $k,L$ fijos, como en §8.1. La uniformidad en todos los signos se sigue por acotación y equicontinuidad. Así para $n$ suficientemente grande en función de $k,L$, salvo una fracción $o_{k\to\infty}(1)$ de las celdas, se tiene simultáneamente
$$
       (1/2-o(1))/L\le W_r(z(x_B))\le 2/L
                   \quad(0\le r<L).
 \tag{44}
$$
Se aplica Chebyshev, por ejemplo imponiendo desviación máxima $e^{-t/4}$ respecto a las medias del toro y error de transferencia $\le e^{-2t}$ en los dos momentos. Se descuentan las celdas que cortan los bordes de los interiores como en §11.3.

En cada celda de (44), antes de aplicar el factor $c_k/\sqrt{d_k}$, los sumandos independientes en las $L$ coordenadas son vectores de la forma
$$
       \tau_j H_j(z(x_B)) M^{-1/2}
                (e(t_j l/L))_{0\le l<L}.
$$
Por convexidad de $F_B$, para minorar su esperanza en (42) se puede contraer cada $H_j$ hasta módulo a lo sumo $\sqrt{M e^{-t}}$, como en §10.1. Es una misma contracción para todas las coordenadas del vector. Los módulos euclídeos de los vectores contraídos son $\le\sqrt L e^{-t/2}$ y la suma de sus cuadrados es $L\sum_r W_r\le2L$. Sustituyo las fases $\tau_j$ por gaussianas complejas independientes de ley $\mathcal Z$. Los vectores mantienen media cero y la misma covarianza real en dimensión $2L$, pues se obtienen por la misma aplicación lineal real de una variable plana de covarianza identidad dividida por dos. La suma de los momentos terceros de las normas antes y después de reemplazar es $O_L(e^{-t/2})$. Suavizando $F_B$ como en §10.1 y desarrollando en dimensión $2L$ el error es $o(1)$ para $k\to\infty$ con $L$ fijo, uniforme en todas las listas. El factor $c_k/\sqrt{d_k}$ está acotado y tiende a $1/\sqrt2$.

Agrupando las gaussianas de cada resto queda, antes de ese factor,
$$
         \left(\sum_{r=0}^{L-1}\sqrt{W_r}\,\mathcal Z_r e(rl/L)\right)_{0\le l<L}
$$
con $\mathcal Z_r$ independientes. Por (44), para minorar la esperanza de la función convexa se puede sustituir cada $W_r$ por el mismo $(1/2-o(1))/L$. En efecto se escribe cada gaussiana como suma de la de menor varianza y un resto independiente centrado y se aplica Jensen. La matriz de caracteres dividida por $\sqrt L$ es unitaria, por lo que transforma la ley de $L$ gaussianas complejas independientes de densidad conjunta $\pi^{-L}\exp(-\sum_r|z_r|^2)$ en sí misma. Con la cota de Lipschitz para absorber los factores que convergen y los errores de (42), queda
$$
     \mathbb E_\tau F_B\big((y_\tau(x_B+l))_{l}\big)
         \ge \mathbb E F_B\big((\mathcal Z_l/2)_{l}\big)-o(1)
 \tag{45}
$$
para $L$ fijo y $k$ creciente, tomando $n$ suficientemente grande según ambos. No se precisa independencia entre celdas, pues se promedia una suma de máximos separados.

### 11.8. El máximo de las permutaciones con $L$ fijo

En cada celda que cumple las condiciones sobre la lista distingo $m=\lceil 0{,}00540\,L\rceil$ entradas de módulo $a_n$. Para $L$ grande, $m<L/2$. En toda dirección, cada proyección de $\mathcal Z_l/2$ tiene la ley de $X=\mathcal N/\sqrt8$. La esperanza de la suma de las $m$ mayores entre $L$ copias independientes de $X$, dividida por $L$, es
$$
              \ge \frac{\varphi(x_0)}{\sqrt8}-o_{L\to\infty}(1).
$$
En efecto la cuenta de valores $\ge x_0/\sqrt8$ tiene media $pL$, $p<0{,}00540$ por (38), y varianza $\le L$. La de valores positivos tiene media $L/2$ y varianza $\le L$. Salvo un suceso de probabilidad $O(1/L)$ por Chebyshev se pueden tomar todos los primeros y completar con valores positivos. En la excepción la diferencia respecto a la suma de los primeros dividida por $L$ está acotada en módulo por dos veces la media de los módulos, de segundo momento acotado. Cauchy da el error indicado. La esperanza de esa suma de los primeros dividida por $L$ es $\varphi(x_0)/\sqrt8$.

En el redondeo de §11.2 con $n$ sustituido por $L$ y numerando ahora las entradas desde uno, la contribución del término $b$ por la media de las gaussianas tiene esperanza cero. Para $S=\sum_{i\le m}v_i$ se tiene $b=-S/(L-m)+O(\epsilon_0 L/(L-m))$ por la condición de media local. En consecuencia $m^{-1}\sum_{i\le m}|v_i-b|\ge a_n-2\epsilon_0$. Aplicando el redondeo a cada realización de las gaussianas y tomando esperanzas se obtiene
$$
     \mathbb E F_B\big((\mathcal Z_l/2)_l\big)
           \ge\left(\frac{\varphi(x_0)}{\sqrt8}-o_{L\to\infty}(1)\right)
                       (a_n-2\epsilon_0).
$$
Elijo $\epsilon_0<a_0/2$. Para todas las celdas no utilizadas y los sitios sobrantes se puede usar la identidad, con contribución esperada cero porque el $y_\tau$ **sin normalizar** depende linealmente de las $\tau_j$ centradas. Por (45), sumando con pesos $L/n$ y dejando $k$ crecer con suficiente lentitud en función de $n$, el máximo global promediado en $\tau$ del producto interno real contra $g_\tau$ es al menos
$$
 (1-\epsilon_0)\left(\frac{\varphi(x_0)}{\sqrt8}-o_{L\to\infty}(1)\right)
                      (a_n-2\epsilon_0)-o_{n\to\infty,\,L\ \mathrm{fijo}}(1).
$$
Para cada $L$ fijo los umbrales en $n$ se eligen como en §9, incluyendo las aproximaciones de (42)–(45). Alguna elección de las fases auxiliares alcanza la media. El producto interno correspondiente está acotado superiormente por la norma de (40) antes de dividir por $a_n$, multiplicada por $\|g_\tau\|_{2,I}=1+o(1)$. Por la desigualdad estricta de (38) se elige primero $\epsilon_0$ suficientemente pequeño según $a_0$ y luego $L_0$ suficientemente grande, obteniendo (40).

### 11.9. Las listas de las clases pasan la prueba local

Todavía hay que justificar que las listas concretas bajo $w\to0$ cumplen las condiciones a **longitud fija**. Para $f=D_c-b(c)$ sin recortar considero, con $R=\lfloor\sqrt L\rfloor$,
$$
        f_R(x)=\frac1R\sum_{j=0}^{R-1}f(x+j).
$$
Para $n$ grande, $R<p$ para todos los primos usados. En cada primo la suma de los cuadrados de los coeficientes de $f_R$ vale a lo sumo $1/(pR)$, pues
$$
    \sum_{l=0}^{p-1}
         \left|\frac1R\sum_{j=0}^{R-1} e(lj/p)\right|^2=p/R .
$$
Por (10) en forma dual, $\|f_R\|_{2,I}^2\ll 1/R$ y $\sum_{x\le n+R,\ x\ge1}|f(x)|^2\ll n$. En cada celda la diferencia entre las medias de $f$ y $f_R$ es una combinación de a lo sumo $2R$ valores junto a sus dos extremos, con coeficientes de módulo $\le 1/L$. Esos intervalos de borde tienen multiplicidad acotada al recorrer las celdas completas. Cauchy da
$$
      \frac Ln\sum_{B\ \mathrm{completa}}
          \left|\frac1L\sum_{x\in B} f(x)\right|^2
             \ll 1/R+R/L\ll L^{-1/2}.
 \tag{46}
$$
La misma estimación vale para $f=D_A-s_A$. Tras recortar, el coste en media absoluta de las medias locales es $\le 2w$ en ambos casos. Por tanto las desviaciones de la media compleja respecto a cero y de la proporción de simples de $A$ respecto a $s$ tienen media absoluta $O(L^{-1/4})+o_{n\to\infty}(1)$ entre las celdas completas. Se usa $b(c)=0$. Como $s>0{,}00540$, ampliando $L_0$ se satisfacen para $n$ grande las condiciones de (40) por Markov. Se puede fijar $a_0>0$ por §2, pues la franja $C$ es fija de masa límite positiva.

La condición de listas también tiene ejemplos sin suponer la existencia de clases con $w\to0$. Se pueden distribuir al azar sin reemplazo los valores con las multiplicidades enteras $\lfloor n/p\rfloor$ de §11.2 y completar con ceros. Para la media compleja y la proporción de $A$ en una celda, la esperanza es el valor global y la varianza es $\le1/L$, por expansión del cuadrado y la covarianza entre dos extracciones distintas, igual al negativo de la varianza poblacional dividido por $n-1$. Para $L$ fijo suficientemente grande existe una distribución con la proporción requerida de celdas buenas, por la misma estimación de la media de desviaciones.

En resumen, para el ensayo de (9) con $w\to0$ se pueden incluso conservar las etiquetas de cada primo y mover cada incidencia simple una distancia **acotada independientemente de $n$**, sobrepasando el umbral en la norma. Para $p>L$, cada una de esas incidencias queda a distancia circular $\le L$ de su clase módulo $p$. Cambiar los sitios por separado puede romper la pertenencia exacta a una clase común. Ese paso no está permitido en el problema de cobertura, y (40) no afirma que la lista permutada sea realizable ni que $w\to0$ sea posible.

## 12. Qué sucede al seleccionar primos antes o después del testigo

El informe paralelo B-273 se puede consultar como `research/packets/energia_breve/informe.md` en `2eef07cca28fc48ff24298caac04920dffcde347`. Las distinciones siguientes comparan los testigos de esta nota con sus §§1, 4 y 6. No dependen de su criba de esquinas arbitrarias.

### 12.1. Selección previa de masa positiva

Sea $A'\subseteq A$ de masa $\sum_{p\in A'}1/p\ge\zeta$ para una constante fija $\zeta>0$. Si se sustituye el operador por $\sum_{p\in A'}\beta_p T_p$, (2)–(6), (33), (36) y (40) se mantienen uniformemente en la selección, pero los testigos y sus soportes pueden depender de $A'$. En (36) se conservan las hipótesis sobre la lista, incluido el valor de $s$ allí indicado.

En efecto, como en la selección diádica de B-273 §4, se puede encontrar un intervalo $(P,2P]$ con $\gg_\zeta P/\log n$ primos elegidos. Para controlar también la frontera $\alpha=2v$, quito primero dos franjas de ancho fijo $2\epsilon$ junto a los extremos, con $\epsilon>0$ suficientemente pequeño según $\zeta,u,v$. Por §4.1 su masa total es inferior a $\zeta/2$ para $n$ grande. El resto se cubre por $O(\log n)$ intervalos diádicos enteros y uno contiene masa $\gg 1/\log n$. Se obtiene $P=n^\rho$ con $u+\epsilon\le\rho\le v-\epsilon$. Se puede fijar una sola $\eta$ válida para todos estos $\rho$.

En (13) uso el indicador de los primos elegidos en ese intervalo en lugar del de todos los primos. El factor constante del límite inferior dentro de la potencia $m$ puede depender de $\zeta$. Para (14) sigo mayorando por **todos** los primos, de modo que siguen quedando compuestos en cada posición adicional. Para el intervalo $(P,2P]$ se reemplaza $31P$ por $P$ en la criba. (15)–(16) valen pues los vértices pertenecen a la selección y la separación no disminuye. Todos los márgenes de exponentes y los límites a $k$ fijo son uniformes. De ahí las afirmaciones, con la misma dimensión creciente para (6). La elección de exponentes del §11.3 próxima a $\alpha-v$ no se invoca para esta extensión, pues exige poder elegir $\rho$ cerca de $v$. En cambio para (40) basta quedarse entre los primos elegidos de la clase más numerosa módulo $(ML)!$ en el intervalo diádico, siempre con $k,L$ fijos antes de $n$. Para $r>3$ basta también la cota $\gg n^{u-\alpha/r}$ probada como al final de §6 usando la masa interior elegida en vez de una subbanda final. No se presupone que una selección arbitraria conserve masa cerca de $v$.

### 12.2. Una selección posterior elimina estos ejemplos

Vuelvo a $A$ completo. Para cada $n$ sea $P_n^*$ el conjunto de primos de los vértices de (12) en la transferencia de §8. Se puede imponer $|P_n^*|=2^{(k+1)M}\le n^{1/k}$ al elegir los umbrales de §9. En particular su masa recíproca es $o(1)$. Para **cualquier** $A'\subseteq A\setminus P_n^*$ y todos los signos, la salida de $\sum_{p\in A'}\bar\beta_p T_p$ sobre el mismo $g_n$ de (4) tiene norma dos normalizada $o(1)$ en $I$. Lo mismo vale en la variante no negativa y en la compleja del §10.

En los interiores de cada bloque físico la estimación (28) tiene ahora polinomio de referencia cero, pues se han retirado todos sus centros. Solo se excluyen $N$ posiciones junto a cada extremo de bloque, también para el bloque final alargado. Para los sitios restantes basta el control de norma dos del operador aplicado a la parte de la entrada a distancia $\le 2N$ de algún extremo, incluyendo el borde exterior. Por (5) en cada uno de esos intervalos la masa del cuadrado es $O(N/n)$. Se suman $O(n/(kN)+1)$ intervalos, con coste $O(1/k+N/n)=o(1)$. Para los testigos de (40) se razona igual con el cubo de dimensión $kM$ de §11.5 y usando (42) y §11.6. La estimación sirve también para la convolución cíclica de período $n$. En efecto la misma prueba de los bordes usa en los dos extremos las posiciones próximas a ambos, y la norma dos del operador cíclico está acotada por el máximo del símbolo.

Para el testigo no negativo adicional de §10.3 se retiran también, por cada frecuencia del corte par y por cada bloque físico, los primos de los $J_k$ centros más próximos. Por la separación de §5 el resto de la suma del símbolo allí es $O(1/J_k)$, incluso para $\alpha=2v$. El entero $J_k$ se escoge suficientemente grande respecto a la suma de módulos de los coeficientes del corte para que el coste en la salida sea $\le1/k$. Como hay $O_k(1)$ frecuencias por bloque, la masa extra retirada es $O_k(n^{1-\alpha-u})=o(1)$ para $k$ fijo, pues $\alpha+u>1$. Se impone este error $\le1/k$ en la diagonalización. Se mantienen así las conclusiones de norma dos y las siguientes sobre ventanas, ampliando $P_n^*$ por esos primos.

Esto permite en particular tomar una mitad de la masa original con error $\le n^{-u}$ entre los primos no retirados, añadiéndolos uno a uno hasta alcanzar la mitad. También permite cuantificar el fallo de la condición de ventanas de B-273 (27). Para $A'=A\setminus P_n^*$ y todos los signos iguales a uno, el símbolo en $j/n$ es $\ge1-o(1)$ siempre que la distancia a algún $l/p$, $1\le l<p$, $p\in A'$, sea $\le(\log n)^3/n$. Basta el pico propio por positividad, pues $N(\log n)^3/n\to0$. Las ventanas son disjuntas por separación. Por Parseval cíclico y la norma dos recién probada,
$$
  \sum_{p\in A'} e_p(g_n)=o(1),\qquad
  e_p(g_n)=\sum_{\substack{0\le j<n\\
       \exists\,1\le l<p:\ \|j/n-l/p\|_{\mathbb T}\le(\log n)^3/n}}
        \left|\frac1n\sum_{x\in I} g_n(x)e(-jx/n)\right|^2 .
$$
Así $\sum_{p\in A}(1/p-e_p(g_n))_+=s_A-o(1)$. La obstrucción explota muy pocos primos en masa y no realiza las exigencias de todas las ventanas.

### 12.3. Precisión lograda para el cuadrado

La cota de (5) sí permite imponer $\sup_\theta|E_I(g_n^2-1)e(-\theta x)|\le n^{-\delta'}$ para cada exponente fijo $\delta'<1-\alpha$. Para los testigos reales de §§7–9 y §10.3 se puede precisar, eligiendo los umbrales de la diagonalización suficientemente grandes,
$$
   \sup_{\theta\in\mathbb T}|E_I(g_n^2-1)e(-\theta x)|
                 =n^{\alpha-1+o(1)} .
 \tag{47}
$$
Esto incluye la versión que se rellena en los extremos y usa $o(N/n)$ en (5). En efecto para $k$ fijo el cuadrado de la función normalizada $V$ en el toro tiene media uno y vive en un conjunto de medida $<1$, luego por Parseval tiene un coeficiente no constante de módulo $c_k'>0$. Elijo uno y hago crecer el umbral para que esté incluido en el corte $B_n$ y $c_k'\ge n^{-1/k}$. Al evaluar la suma de (32) en la frecuencia exacta de (29) de ese índice del primer bloque sobre todo $J$, el término propio aporta en módulo al menos $4kN c_k'$ y los demás a lo sumo $O(q^2\log q)+n^{-2}$. La frecuencia es no nula módulo uno, con denominador divisor de $q^2$. Los dos bordes exteriores y la resta de cualquier constante acotada sobre $I$ cuestan $O(q^2)$ por la serie geométrica. Así, incluso tras la normalización, se conserva $\gg kN c_k'/n$ para $n$ grande según $k$. Esto y (5) prueban (47).

En particular aquí se pueden conseguir potencias de uniformidad arbitrariamente próximas a $1-2v$ al elegir $\alpha>2v$ suficientemente próximo a $2v$. El exponente $0{,}264$ de B-273 (4) con $\alpha=0{,}999$ está fuera de este alcance. Satisfacer una uniformidad sin especificar la potencia no bastaría para el argumento con una selección previa.

### 12.4. Otras formas de los picos y fases por numerador

Para delimitar el papel del perfil triangular considero símbolos
$$
     m(\xi)=\sum_{p\in A}\sum_{l=1}^{p-1}
         \omega_{p,l} F_{p,l}(\xi-l/p),\qquad |\omega_{p,l}|=1.
$$
Los $F_{p,l}$ pueden depender de $n$. Supongo que son polinomios trigonométricos de grado $\le C N$ y que, para $C\ge1$ y $\delta>0$ fijos,
$$
     |1-F_{p,l}(s)|\le C N\|s\|_{\mathbb T},\qquad
     |F_{p,l}(s)|\le C(1+N\|s\|_{\mathbb T})^{-1-\delta}.
 \tag{48}
$$
También se puede usar una selección previa de masa positiva. Las obstrucciones (4)–(6) con las mejoras del §10.3, (33) con entradas complejas, (36) y (40) se mantienen para ese operador. Aquí se usa el interior $J$ con $\lceil C N\rceil$ sitios retirados en cada borde. Las mismas conclusiones se mantienen para una composición de cualquier número fijo positivo de estos operadores o sus adjuntos con la **misma** selección de primos, sumando los radios para definir el interior.

En efecto, al sumar sobre los centros a distancia $\ge\tau\ge\Delta$ en §5, el coste es ahora
$$
         \ll_{C,\delta} (N\Delta)^{-1}(N\tau)^{-\delta}
$$
por comparación con la integral de la potencia decreciente. El máximo del símbolo sigue siendo acotado y en (15)–(16) se conserva un error de potencia, posiblemente menor, usando el primer control de (48) para el centro propio. En cada frecuencia de vértice el valor principal tiene módulo uno y en las demás es cero. Esta propiedad se conserva al multiplicar un número fijo de símbolos o sus conjugados. El radio de la composición es $O(N)$ y se pueden retirar $O(N)$ sitios de cada extremo de los bloques de longitud $4kN$, con pérdida $O(1/k)$ en la fracción de interiores. En (19) la igualdad de las normas del operador y su adjunto en el mismo exponente vale siempre para convoluciones, pues se pasa del uno al otro conjugando por la isometría $f(x)\mapsto\overline{f(-x)}$.

En (25) ahora se usan dos listas de pesos, una para $A_\tau$ y otra para $B_\tau$, dadas por los numeradores de cada orientación en el símbolo del adjunto. Cada lista puede depender del bloque físico y ambas cumplen (21)–(22) por separado. La prueba de (26) permite esta diferencia y la transferencia (28) es uniforme en las dos listas, con los mismos soportes de las funciones de entrada duales. La prueba compleja de (34) solo usa una de las listas. El corte par de §10.3 sigue siendo par tras multiplicar sus coeficientes por los nuevos símbolos. En (42) se permiten pesos propios de cada copia y cada vértice, con los controles de (44) uniformes, por lo que también vale la comparación gaussiana. Esto justifica todas las extensiones declaradas. El argumento de (9) con una sola clase por primo requiere, en cambio, que el valor principal del símbolo sea común a los numeradores de cada primo.

El caso de un símbolo general del criterio de B-270 sigue fuera de (48). En particular, la diferencia de muestreo allí considerada no da en esta prueba ninguna cota pequeña en los puntos de denominador compuesto de (15). Aun en los denominadores primos el cálculo de las portadoras solo visita una parte de los numeradores.

## 13. Reproducción y alcance del cálculo

### 13.1. Fuentes cotejadas

La pregunta, la falsación y los cinco ficheros de entrada son los de B-272 de `docs/research/priority-state.json` en la copia indicada al principio. Leí esa ficha, los cinco ficheros, el estado, el procedimiento y los relevos pertinentes. Las cinco huellas SHA-256 coincidieron con las de la ficha y con las de `main` en `174ae6abacddb877d7142f188890aa69c1f349da`, versiones 94/13/177. No había remoto de Git. Las rutas salvo la primera son relativas a `research/packets/`.

| Entrada | SHA-256 |
| --- | --- |
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `multiplicador_primos/informe.md` | `ad215fc288f837c48631e63f23d20718a6be0bee9d68bbcad8be0358abd07ed9` |
| `operador_filas/alcance.md` | `8a3de62451d732e9f9636c3c28465ca8aada29d8627c0117e0cccfc7a738dd2b` |
| `espectro_farey/alcance.md` | `d3d23c24f6b47c04d9f27c1900d39cb386002404f91c4ca70c4b940c583ca57d` |
| `energia_espectral/alcance.md` | `81f88d9f3ecb75ee5fd60da7047aaafaa6c637a003a2defdd277507812778ed6` |
| `multiplicador_primos/verificar.py` | `7e597760faa3edd82ec20c4a232242933ea91050c99dc1c8cc68d8a6f4365ff1` |
| `espectro_farey/verificar.py` | `9cbb11c121a12e7e0ee36f9f5475c116a4f9f29d99d73247b2fd36e2d51532db` |
| `espectro_farey/informe.md` | `488fca6078fef993845ff0f48a8002e24722447130463dc2123f89d3205c92b2` |
| `operador_filas/informe.md` | `f1154041c9fb0fe99ef83c8008ada28a1f07c9f5c26b39122228544ef7a89121` |

Para B-270 reconstruí la implicación de (17) y la comparé con las estimaciones de sus §§3–5. Para B-259 usé en particular §2.1. Para B-266 la lectura adicional del informe fue parcial, en particular §§1 y 5 sobre el equilibrio que aparece en la prueba de (13). Para B-227 se leyó el alcance y solo partes del informe como contexto. No se usa un teorema sobre las marcas ni los resultados bibliográficos del §6 de B-270. El cálculo de pares, la separación, el recuento de primos y las pruebas gaussianas necesarias se han incluido aquí.

En el cotejo posterior con `main` leí `research/packets/multiplicador_primos/alcance.md`, SHA-256 `504c43a8669967f1409c0042c0e5d58396e09545e227875e6046648623c836a6`, y los pasajes pertinentes del dictamen `research/reviews/lectura_multiplicador/informe.md`, SHA-256 `8af480f1236f2d9a603da86f3d6a64dddb8b70b277a7acc135cfaaf33df892ec`. Leí para la comparación de §12 el informe paralelo B-273 en la revisión allí indicada, SHA-256 `ef80960b4e33fc2145db74419e3caf2f64b6187d0380ab49c85000a0938d8ddb`. Ninguna de sus proposiciones se necesita como premisa.

En la discusión con el orquestador propuse la linealización de los recíprocos de primos cercanos y el ensayo con polinomios de Rudin y Shapiro. Ambos propusimos cubos de primos por Cauchy y criba superior. El orquestador sugirió el factor con tres monomios de §6 y el contraste de la uniformidad del cuadrado. B-273 desarrolla la selección de esquinas arbitrarias y la prueba con Rudin y Shapiro. Aquí solo se piden cubos enteros para las construcciones, y se usan productos recortados y sumas con fases para tratar todos los signos.

### 13.2. Control determinista de la rama

[`verificar.py`](verificar.py), SHA-256 `c244cfba40ddb662f5581f9a3501d6552afc9f1f316c3e0d0f1f587ddd13bbfe`, usa enteros, pares de enteros para las fases de orden cuatro y fracciones racionales. Distingue los siguientes ensayos.

* **Criba de §4.2.** Doce combinaciones de traslaciones y cortes. Se verifican la inversión, las cotas de los pesos, la forma principal y la mayoración puntual para 14 400 tuplas, con 84 casos en que todas las traslaciones son primas.
* **Cubo de §§5 y 8.** Para $q=10\,074\,173$, $h=(6,30)$ y los 25 índices de $[-2,2]^2$, son primos precisamente los cuatro vértices. Entre 150 numeradores se retiran 105 por divisores comunes y 26 por colisiones. Quedan 19 mallas con 2356 residuos no nulos distintos y 475 cálculos de $q^2|a/p_b-\xi_{a,b}|<1/10$. En $b=(-1,1)$ el denominador compuesto con numerador siete se reduce al primo $1\,439\,171$.
* **Portadoras de §§11.5–11.7.** Con $q=100\,000\,217\,557$, $L=4$, pasos $84,252,756,2436$ y factores $3,8,9,14$ se prueban los ejes de una variable que usa la proyección, sin pedir el cubo completo ni el factorial del lema. Se comprueban directamente coprimalidades, restos y 80 fracciones para $a=1,9,21,29$. Al restar dos frecuencias de índices entre $-1$ y uno se verifican 480 residuos distintos, 48 coincidencias internas de igual índice y las 16 entradas de la covarianza de los caracteres.
* **Toro y fases de §7.** En mallas de orden cuatro, dimensiones dos y tres, se comparan 44 coeficientes proyectados de productos recortados. Entre 512 perfiles de fases, 432 cambian estrictamente alguna suma parcial de energías decrecientes. En cinco recortes se detecta un coeficiente exterior al cubo. La prueba continua de (21) se dio por separado.
* **Adjunto y orden de elección.** Para $n=170$, $N=53$, primos $3,5,7$, entradas en $74,\ldots,81$ y sitios de salida $80,81,82$ se verifican 256 identidades del adjunto complejo. Para cada entrada de signos se calculan los momentos segundo y cuarto del sorteo en cada sitio, 768 comprobaciones. Para $R_\beta=N^2T_\beta$, con esos sitios, entradas y ocho listas de signos,
  $$
     \max_f\sum_\beta\max_x |R_\beta f(x)|^2=8\,010\,992
             <12\,192\,586=\sum_\beta\max_f\max_x |R_\beta f(x)|^2 .
  $$
  La cuenta de la derecha se contrasta con una segunda evaluación por la norma uno de las filas. El modo negativo intercambia la elección de la entrada y el sorteo, dejando intacta esa segunda evaluación.
* **Márgenes y permutaciones de §§10–11.** Se acotan (38) y el margen real de §10 por racionales, con el control de que $I_3>0$ solo no da la cota elegida para la cola normal. Se ensayan doce listas de siete sitios, con 197 pasos de redondeo por ciclos. En cada caso se cotejan las cuotas, la permutación y el coste antes y después, usando también el óptimo entre las $7!$ permutaciones.

Estos casos no pretenden respetar la escala asintótica de los primos ni medir un $n$ eficaz para la prueba. No se infiere de la enumeración la divergencia de normas, la existencia de las señales, el reemplazo gaussiano ni la conclusión sobre desplazamientos acotados.

### 13.3. Comandos y salidas

Desde la raíz de la copia, Python 3.12.14, con tiempo límite de ocho segundos y límite de espacio de direcciones de 2 000 000 000 bytes por ejecución del control nuevo.

```sh
python3 research/packets/signos_primos/verificar.py
python3 research/packets/signos_primos/verificar.py --self-test
python3 -O research/packets/signos_primos/verificar.py
python3 -O research/packets/signos_primos/verificar.py --self-test
```

Códigos 0, 10, 0, 10 respectivamente. Salidas idénticas byte a byte con y sin `-O` para cada modo, sin salida de error. Una repetición de los cuatro modos tardó menos de un segundo por modo y el máximo de memoria residente de los hijos quedó por debajo de 20 MiB.

```text
CONTROL_OK criba 12 14400 84 cubo 19 105 26 2356 475 1439171 portadoras 80 480 48 16 toro 44 512 432 5 signos 256 768 8010992 12192586 márgenes 540/100000 273/50000 1007/1000 listas 12 197 12
VIOLATION: máximo de entrada tras los signos 8010992 12192586
```

También se repitieron los controles positivos señalados por la ficha y los controles de la entrega.

```sh
python3 research/packets/multiplicador_primos/verificar.py
python3 research/packets/espectro_farey/verificar.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/signos_primos --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
```

```text
CONTROL_OK dilataciones 1176 6 muestras 2351 15 30895914492848201604/44623547391194706935 interior 2969 429 92 99
CONTROL_OK arcos (1864, 7467, 14) retículo (15048, 8236, 7524, 7524) cribas 36 marcas (2187, '16351/1885218')
RESULT: PASS (0 error(s), 0 warning(s))
2534 archivos, 482 módulos, 264 lemas y objetivos, 131 investigaciones y 4 reservas. Control local OK.
```

La puerta comprobó el verificador sin recibo ni manifiesto de constantes. `git diff --check` terminó sin diagnóstico. Para los dos ficheros nuevos se cotejó además `git diff --no-index --check` contra `/dev/null`. Se entrega prueba escrita de autor y control de casos finitos, sin ejecución de Lean ni revisión matemática independiente de B-272. Las huellas de ambos ficheros finales se comunican en el relevo al orquestador.

## 14. Conclusión y primer ensayo siguiente

Queda descartado escoger signos por primo en el núcleo de B-270 (14) para satisfacer la aspiración de norma o de integrabilidad uniforme de B-272. La estimación (3) explica por qué un ensayo sobre entradas fijas puede sugerir lo contrario. En (9) solo se necesita una entrada con posiciones prescritas por los residuos. En la banda de ensayo, (40) muestra que conservar las listas en celdas de tamaño constante suficientemente grande y permitir desplazar cada incidencia simple dentro de su celda ya deja pasar la obstrucción.

### 14.1. Un criterio que queda abierto para el cuarto momento de la función cuadrada

En (2) se acota la media del cuarto momento de $Q$. Una mejora en el extremo de esa desigualdad sí serviría para el problema. Vuelvo al perfil triangular, con $2v\le\alpha<1$, y defino
$$
 \begin{split}
   B_n(h)&=\sup_{|f|\le1,\ f\ \mathrm{real},\ \operatorname{supp}f\subseteq I}
             \ \sup_{E\subseteq J,\ |E|\le hn} E_E(Qf)^4,\\
   C_n(h)&=\sup_{(F_p)}
             \ \sup_{E\subseteq J,\ |E|\le hn}
                   E_E\left(\sum_{p\in A}|T_p F_p|^2\right)^2 .
 \end{split}
$$
En la segunda línea basta tomar indicadores $F_p$ de subconjuntos de $I$ disjuntos entre sí, uno por primo. Aquí $E_E$ sigue llevando divisor $n$ y $B_n(h)$ no es el corte de Fourier de §4. Se tiene $C_n(h)\le B_n(h)\ll1$ para $0\le h\le1$. En efecto para signos reales independientes $\sigma_p$ tomo $f=\sum_p\sigma_p F_p$, de módulo $\le1$. Entonces
$$
      \mathbb E_\sigma (Qf)^2=\sum_{p,q}|T_p F_q|^2
                         \ge\sum_p|T_p F_p|^2 .
$$
Al cuadrar y aplicar Jensen se obtiene la primera desigualdad. La segunda es (2).

**Condición suficiente.** Con $s=\log(v/u)$ en esta franja, si para algún $h_0>0$ fijo se tiene
$$
                  \limsup_n C_n(h_0)<s^2 ,
 \tag{49}
$$
entonces $\limsup\varepsilon_n<1/e$. En particular bastaría la integrabilidad uniforme de $(Qf)^4$ para todas las entradas reales acotadas por uno en $I$. Una cota uniforme de $Q$ en algún exponente fijo $>4$ bastaría también, por Hölder.

Para probarlo, si en alguna sucesión las clases de $A$ tuvieran $w=o(1)$, uso §2 **solo en $A$**, con $D=D_A$, $H=\{D\ge2\}\cap I$ y $F_p=1_{I\setminus H}I_p$. Pongo $E=H\cap J$. Por (7), $\|D\|_{2,E}^2=s_A^2+o(1)$. La estimación dual de (2) en dos da
$$
 \left\|\sum_p T_p(1_H I_p)\right\|_{2,I}
          \ll\left(\sum_p\|1_H I_p\|_{2,I}^2\right)^{1/2}
          \le\sqrt{2w}\,O(1).
$$
En efecto, al probar contra una función de norma dos unitaria, los adjuntos son los mismos $T_p$ y se aplica Cauchy en posiciones y primos. Para $x\in J$ se tiene la fórmula exacta
$$
  T_p(1_I I_p)(x)=
   \begin{cases}
     (1-1/p)\,A_p' & I_p(x)=1,\\
     -\sum_{j\equiv x-b_p\bmod p} W(j) & I_p(x)=0,
   \end{cases}
   \qquad A_p'=p\sum_{p\mid j}W(j).
$$
Para todo resto $r$, $\sum_{j\equiv r\bmod p}W(j)=1/p+O(p/N^2)$ por expansión en los caracteres módulo $p$ y la cota de $F_N$ de §5. Así el error activo es $O(p^2/N^2)$ y el inactivo $O(p/N^2)$. Incluso la suma de las cotas activas sobre todos los primos es $O(n^{3v}/N^2)=o(1)$. De ahí
$$
       L(x)=\sum_p T_p F_p(x),\qquad
       \|L-(D-s_A)\|_{2,J}=o(1).
$$
En $E$ la constante $s_A$ cuesta $o(1)$ en norma dos porque $|E|\le wn$. En particular $\|L_+\|_{2,E}\ge s_A-o(1)$.

Si $I_p(x)=0$ entonces $T_p F_p(x)\le0$, por el signo del núcleo fuera de los múltiplos de $p$ y la posición exacta de $F_p$. Luego por Cauchy en los $D(x)$ primos activos,
$$
      L_+^2(x)\le D(x)\sum_p |T_p F_p(x)|^2 .
$$
Aplicando Cauchy en $E$ se obtiene $s_A^2-o(1)\le(s_A+o(1))\sqrt{C_n(h_0)}$, pues eventualmente $|E|/n\le h_0$. Esto contradice (49). La inexistencia de esa sucesión impone una pérdida $w\ge c_0>0$ para toda elección y todo $n$ grande, suficiente por el último argumento de recuento de §2.

En esta prueba bastan incluso indicadores disjuntos $F_p$ contenidos cada uno en una clase de su primo. Se puede ensayar primero la versión sin esa restricción buscando concentración de $\sum_p |T_p F_p|^2$ en las intersecciones de muchas filas. Una obstrucción en el momento cuarto de $T_\beta$ o en los cuadrados de sus salidas no decide (49), pues hay que medir los cuadrados de las contribuciones **por separado** antes de sumarlas. Aquí queda abierta esa estimación de extremo.

No se demuestra la inexistencia de otras familias de multiplicadores de B-270 ni una mejora de $1/e$. Siguen abiertas las dos preguntas de Erdős 688.
