# Concentración de las coberturas · B-01

**Resultado de la ronda.** Si para $c=9/25$ existen coberturas de intervalos de tamaño arbitrariamente grande, cada una de ellas debe tener al menos $\Omega(n^{1/625}\log n)$ posiciones cubiertas por diez o más primos. Además, ningún polinomio de grado acotado y de tamaño $n^{4+o(1)}$ en el intervalo puede explicar simultáneamente todos los residuos de los primos que intervienen en el recuento triangular. Este último criterio incluye cuatro centros comunes de tamaño $O(n)$.

Los resultados son condiciones necesarias. Siguen abiertas la cota uniforme de B-01 y la parte II de Erdős 688. La verificación en Lean cubre las desigualdades finitas y los dos certificados explícitos. Las estimaciones asintóticas siguientes son demostraciones escritas.

## 1. Recuento de pares y posiciones de multiplicidad alta

Sea $P$ el conjunto de primos $n^c<p\le n$. Para cada $m\in[1,n]$ escribimos $t_m$ para el número de clases elegidas que lo contienen. Si hay cobertura,

$$W=\sum_m(t_m-1)\le C-n,\qquad C=\sum_{p\in P}\lceil n/p\rceil.$$

Para un entero $z\le n$ se cuentan **pares ordenados** de primos distintos $p,q\in P$ con $pq\le z$. Sean $M_z$ su número y $F_z$ la suma de $\lfloor n/(pq)\rfloor$ sobre dichos pares. Si $B_K$ es el número de posiciones con $t_m>K$, entonces

$$F_z\le K(C-n)+M_z B_K. \tag{1}$$

En efecto, cada par tiene al menos $\lfloor n/(pq)\rfloor$ posiciones comunes por el teorema chino del resto. En una posición con $t_m\le K$ hay a lo sumo $t_m(t_m-1)\le K(t_m-1)$ pares, y en cualquier otra a lo sumo $M_z$. La suma da (1).

**Lean.** Triangle.lean cuenta los pares y sus incidencias. TriangleCRT.lean enlaza este recuento con PairCount.lean y PrimeBridge.lean. El teorema Erdos688.Triangle.concentration demuestra (1) en su versión sin resta, para todo $z,K$. El corolario tenfold_truncated convierte una desigualdad de capacidades en una cota inferior estricta sobre $B_9$.

### Paso asintótico

Elegimos $D=624/625$ y $z=\lfloor n^D\rfloor$. La cota elemental $\pi(u)\ll u/\log u$ da

$$M_z\le \sum_{n^c<p\le z/n^c}\pi(z/p)
\ll_c \frac{z}{\log n}\sum_{p\in P}\frac1p
\ll_c \frac{z}{\log n}.$$

Aquí y en adelante las letras $p,q$ recorren primos. El error por sustituir los pisos por valores reales en $F_z$ es a lo sumo $M_z=o(n)$. En la suma de recíprocos se puede añadir la diagonal con error acotado por $\sum_{p>n^c}p^{-2}=o(1)$. Por Mertens,

$$\frac{C-n}{n}=\log(1/c)-1+o(1),\qquad
\frac{F_z}{n}=I_D+o(1),\qquad
I_D=\int_c^{D-c}\log((D-x)/c)\,\frac{dx}{x}.$$

Para justificar el último límite, en cualquier subintervalo fijo $(a,b]\subset[c,1]$ se tiene $\sum_{n^a<p\le n^b}1/p\to\log(b/a)$. Para dos variables se toma el producto sobre rectángulos. La frontera del triángulo $x+y\le D$ tiene medida nula para $dx\,dy/(xy)$, de densidad acotada en este cuadrado. Aproximar por rectángulos interiores y exteriores da la fórmula sin necesidad de una estimación uniforme de Mertens en intervalos dependientes de $n$.

La holgura es estricta y puede certificarse con racionales. Al derivar la integral respecto de $D$, el extremo superior no aporta término y queda

$$I'_D=\frac{2}{D}\log((D-c)/c).$$

Como $I_{2c}=0$, la sustitución $s=1-2c/D=29/104$ da

$$I_D=\int_0^s \frac{2}{1-u}\log\frac{1+u}{1-u}\,du
\ge \sum_{i\in\{1,3,5\}}\sum_{j=0}^6
\frac{4s^{i+j+1}}{i(i+j+1)}>0.194905.$$

Se conservan términos positivos de las dos series. A su vez $\log(25/9)-1<0.021652$. Por (1) con $K=9$,

$$M_z B_9 \ge (I_D-9(\log(25/9)-1)+o(1))n \ge 0.000037n$$

para $n$ suficientemente grande. Junto con la cota de $M_z$ esto demuestra el resultado sobre $B_9$. El término de error es uniforme en los residuos. El script constantes.py comprueba el margen estricto sin redondear.

## 2. Peso logarítmico y residuos estructurados

Definimos $\alpha_p=\log p/\log n$. Sea $S_m$ el conjunto de primos incidentes en $m$ con $p\le n^{1-c}$ y $h_m=\sum_{p\in S_m}\alpha_p$. Para $z=n$ damos al par ordenado $(p,q)$ el peso $\alpha_p$. La suma de los pesos de los pares elegibles presentes en $m$ es a lo sumo $h_m(t_m-1)$ si hay cobertura. Una posición excepcional aporta a lo sumo $M_n=o(n)$.

La misma cuenta que en la sección 1 con el factor continuo $x$ da, como suma total de pesos de incidencias dividida por $n$,

$$A+o(1)=\int_c^{1-c}\log((1-x)/c)\,dx+o(1)
=(1-c)\log((1-c)/c)-(1-2c)+o(1).$$

Por tanto, para toda cobertura y tras excluir cualquier conjunto $Z$ de cardinal acotado,

$$\sum_{m\notin Z}(h_m-4)_+(t_m-1)
\ge (A-4(\log(1/c)-1)+o(1))n > 0.0016n$$

para todo $n$ suficientemente grande. Se ha usado $A-4(\log(1/c)-1)=0.00162806\ldots$.

Supongamos que existe un polinomio no nulo $G_n\in\mathbb Z[X]$ de grado acotado independientemente de $n$, tal que $p\mid G_n(a_p)$ para todo $p\in P$ con $p\le n^{1-c}$, y que $\max_{m\le n,\,m\ge1}|G_n(m)|\le n^{4+o(1)}$. Fuera de sus ceros, el producto de los primos de $S_m$ divide $G_n(m)$ y así $h_m\le4+o(1)$ uniformemente. La suma de la izquierda es a lo sumo $o(1)W=o(n)$, contradicción. En particular se excluyen cuatro centros enteros $b_j$ con $|b_j|=O(n)$ si para cada primo del tramo su residuo es alguno de los $b_j$ módulo $p$. Basta tomar $G_n(X)=\prod_{j=1}^4(X-b_j)$.

### La cota de B-01 para tamaño cuadrático

Solo en este párrafo restringimos $S_m$ a $Q=P\cap[1,\sqrt n]$ y escribimos $d_m=|S_m|$. Si $G_n$ como antes cubre los residuos de $Q$ y tiene tamaño a lo sumo $n^{2+o(1)}$, entonces fuera de $O(1)$ ceros, $2h_m\le\min(d_m,4+o(1))$. En consecuencia,

$$(d_m-4)_+(d_m-1)_+\le (d_m-2h_m)(d_m-1)_++o(1)(d_m-1)_+.$$

El primer término de la derecha cuenta pares ordenados con pesos $1-\alpha_p-\alpha_q\ge0$. Las posiciones excepcionales aportan al exceso a lo sumo $O(|Q|^2)=o(n)$. Los errores acumulados son $o(n)$ porque $\sum d_m=O(n)$. Con $L=\log(25/18)$, Mertens en el cuadrado $[c,1/2]^2$ da

$$E_4/n \le L^2-2(1/2-c)L+o(1)<0.015934$$

para $n$ suficientemente grande. Este resultado no presupone cobertura. Para residuos arbitrarios, el producto de todos los primos da un polinomio constante que satisface la divisibilidad, pero su tamaño excede la hipótesis empleada.

## 3. Barrido exacto para residuos alineados

Para un único centro $b\in[1,n]$ y $a_p=b\bmod p$ en todo $Q$, se tiene $d_b=|Q|$. Para $m\ne b$ hay a lo sumo dos incidencias. Tres primos distintos de $Q$ tendrían producto mayor que $n^{27/25}>|m-b|$ y dividirían a $m-b$. Así, $E_4=(|Q|-4)_+(|Q|-1)_+$.

| $n$ | $\lvert Q\rvert$ | $E_4$ | $E_4/n$ |
|---:|---:|---:|---:|
| 12 769 | 20 | 304 | 0,023807659 |
| 103 399 | 48 | 2 068 | 0,020000193 |
| 103 400 | 48 | 2 068 | 0,020000000 |

**Lean.** Aligned.lean demuestra directamente $E_4(12769)\ge304$ y $50 E_4(103399)>103399$ para el residuo constante 1 y la definición PrimeBridge.excessCount. No requiere hipótesis adicionales. Si B-01 es cierta desde algún umbral $N$, este debe satisfacer $N\ge103400$.

**Cálculo exacto con Python y cota de la cola.** El máximo de la razón en esta familia se obtiene en $n=12769$ y la última violación estricta en $n=103399$. Para certificar el corte del barrido se usa $\prod_{p\le x}p\le4^x$. Para $x$ entero impar $2r+1$, los primos en $(r+1,2r+1]$ dividen $\binom{2r+1}{r}\le 4^r$, pues las dos entradas centrales son iguales y suman a lo sumo $2^{2r+1}$. Aplicar inducción a $r+1$ concluye el caso impar. Para un entero par mayor que 2 el producto no cambia, y los casos iniciales son inmediatos. Para $x$ real se toma su parte entera.

Con $x=\sqrt n\ge2^{20}$, cada primo de $Q$ supera $x^{18/25}$. Por tanto $\lvert Q\rvert/x\le\log(4)/((18/25)\log x)\le5/36$. El cuadrado de esta cota es menor que $1/50$. Para $x<2^{20}$, alineados.py recorre cada intervalo de enteros $[p_i^2,p_{i+1}^2-1]$. En él solo pueden perderse primos, de modo que el máximo de la razón se alcanza en su extremo izquierdo. La última violación posible en cada intervalo no supera el mínimo del extremo derecho y $50 E_4(p_i^2)-1$. El programa comprueba directamente que el último extremo candidato es una violación.

Para reproducir el cálculo, ejecutar desde Erdos688

~~~sh
python3 concentracion/alineados.py
python3 concentracion/constantes.py
~~~

El barrido no optimiza sobre centros distintos para cada primo. En concreto, no demuestra que $103400$ sea suficiente para el problema general.
