# B-338 · Qué pueden ocultar los periodos en una unión de filas

Producción de Codex, `filas_periodicas`, lote 230 del 27 de diciembre de 2026 UTC. Prueba escrita de autor. Pendientes la revisión independiente y la decisión sobre el estado.

**Resultado.** En $M=N^3$ tomo una clase arbitraria de cada primo $N^2<p\le M$ y llamo $U$ a su unión en $[1,M]$. Para cada constante $C>0$, simultáneamente en todos los enteros $1\le H\le C N^2$, se tiene
$$
 \boxed{\quad \frac{|U\bmod H|}{H}\ \ge
 \frac1{\min(1+4H/N^2,\ 2+H/N^2)}-o(1).\quad}                         \tag{1}
$$
Por tanto una máscara periódica que contenga todas las filas ocupa al menos $1/3-o(1)$ del intervalo si $H\le N^2$ y al menos $1/7-o(1)$ si $H\le5N^2$. Para $H=o(N^2)$ ocupa $1-o(1)$. El primer resultado del §2 que alcanza la séptima parte para $H\le N^2$ es elemental para todo $N$, incluyendo $2^j$ y $j!$. En (1) uso la distribución de los primos en intervalos de razón fija arbitrariamente próxima a uno. Doy también una sucesión elemental suficiente para el traslado de tamaños de B-336.

El periodo **conjunto** puede llegar a $M$, e incluso a $C M$, si se permite cualquier combinación booleana de un número fijo de máscaras de periodos individuales $\le C N^2$. Si contiene las filas, su densidad en el intervalo tiene límite inferior positivo. El §4 incluye condiciones entre cifras que se solapan arbitrariamente y permite capturar solo una fracción fija de las incidencias del bloque de ensayo. El §5 da una prueba de eliminación por productos finitos para esta aplicación. En dos periodos que dividen $M$ hay una constante explícita para la intersección.

**Límite.** No demuestro $|U|\ge(1/7-o(1))M$ ni $|U|\gg M$ para clases libres. De hecho los dos resultados anteriores los fuerza ya una parte de las filas de longitud comparable con $N$ cuya propia unión tiene densidad decreciente. El §6 separa esta obstrucción de la construcción periódica para longitudes cortas. La cota general del #688 sigue siendo $1/e$.

## 1. Objetivo y ensayo

Se pregunta si
$$
 f(a)=\liminf_{m\to\infty}
   \min_{(z_p)}\frac1m\left|\bigcup_{m^a<p\le m}
        \{1\le x\le m:x\equiv z_p\pmod p\}\right|
$$
es al menos $1/7$ en $a=2/3$, o al menos positiva en algún $a>1/(e-1)$. Todos los sitios son enteros, se elige una clase por primo. El primer ensayo fue reducir a periodo $H$, conservando los $K\asymp N$ índices de los primos más pequeños, y contar diferencias de índices. Las pruebas de fallo fueron el centro, la elección independiente y una construcción de Kakeya aritmética. El criterio era obtener una mejora fija, eliminar una hipótesis crucial o aislar el primer fallo mediante un ejemplo.

Reconstruyo lo necesario de [B-336, §§1 y 5](../umbral_filas/informe.md) y [B-324, §1](../descuento_general/informe.md). Para exponentes en $0<\alpha\le u\le v\le1$,
$$
 \pi(m)\ll m/\log m,\qquad
 \sum_{m^u<p\le m^v}\frac1p=\log(v/u)+O_\alpha(1/\log m),\qquad
 \prod_{m^u<p\le m^v}(1-1/p)=u/v+O_\alpha(1/\log m).                   \tag{2}
$$
En efecto, $\binom{2h}h\le4^h$ contiene los primos de $(h,2h]$. La suma diádica, redondeando el extremo, da $\sum_{p\le x}\log p\le2x\log2+O(\log^2 x)$ y separar en $\sqrt x$ da la primera cota. En $\log(\lfloor x\rfloor!)$ las potencias de orden $\ge2$ cuestan $O(x)$ por la convergencia de $\sum_{j\ge2}\log(j)/(j(j-1))$ y quitar los pisos de las primeras potencias cuesta $O(x)$. Comparar con la integral da $\sum_{p\le x}\log(p)/p=\log x+O(1)$. Sumación parcial contra $1/\log x$ y después logaritmos del producto, con suma de cuadrados $O_\alpha(m^{-\alpha})$, dan el resto.

Para cualquier sucesión creciente $m_j$ con $\log m_{j+1}/\log m_j\to1$ puede tomarse el límite inferior solo sobre $m_j$. En $[1,m]$ se cortan bloques de longitud $r$ igual al último $m_j\le m/\log m$. Se tiene $r/m=o(1)$ y $\log r/\log m\to1$. En cada bloque se trasladan las clases de $m^a<p\le r$. Para completar hasta $(r^a,r]$ basta masa recíproca $o(1)$ por (2), con redondeo $O(\pi(r)/r)=o(1)$. El extremo sobrante mide menos de $r$. Esto da la desigualdad difícil. La otra es por restricción a una subsucesión.

En el #688 se ordenan de mayor a menor los primos $n^c<r\le n$. En la fila de $r=n^t$ con primer punto $s_r$ y longitud real $m=n/r+O(1)$, la clase de un primo anterior $p$ quita los índices $i\equiv 1+(z_p-s_r)r^{-1}\pmod p$, $1\le i\le m$. El número descontado, contando una sola vez por sitio de cada fila, suma exactamente $W=\sum_x(D(x)-1)_+$ para el grado original $D$. Si $f(a)\ge d>0$ con $a>1/(e-1)$, tomo $1/e<c_0<c_1<a/(1+a)$. Para todo corte fijo $c<1/e$ se pagan al menos $d-o(1)$ de las filas con $c_0<t\le c_1$, porque $m^a>r$ uniformemente. Así $W/n\ge d\log(c_1/c_0)-o(1)$ y la capacidad total es $-\log c+o(1)$ en esas unidades. Por monotonía del supremo estricto,
$\limsup\varepsilon_n\le \exp(-1-d\log(c_1/c_0))<1/e$.

Para $a=2/3,d=1/7$, en el corte $c=9/25$ se usaría $d$ hasta $t=2/5$. Entre $2/5$ y $7/16$ se completan los primos que faltan hasta $r$ con clases uniformes independientes en los índices. Si los disponibles quitan la fracción $u$, el hueco medio tras completar es $(1-u)(2/3)(1-t)/t+o(1)$ por (2), a lo sumo $6/7+o(1)$ bajo la hipótesis. Los bordes tienen error $o(1)$ uniforme porque $\log m/\log n=1-t+o(1)$. Al integrar contra $dt/t$ por (2) se obtiene
$$
 W/n\ \ge\ \frac17\log(10/9)+\log(35/32)+\frac97\log(15/16)-o(1)
 >0.02168556-o(1).                                                     \tag{3}
$$
El coste de capacidad sobre uno en $c'=0.35999$ es $-1-\log c'<0.02168$. Al bajar a $c'$ se conservan las mismas filas y $W$ no disminuye. Quedarían huecos lineales. Esto explica la hipótesis buscada. Aplicar (1) a una proyección no autoriza a usar (3) sobre la unión real.

## 2. Dos maneras de medir todas las diferencias

Usaré $\kappa=10^{-6}$. Fijemos $K\asymp N$, $1\le H\le C N^2$. En el ciclo $\mathbb Z/H$ se dan progresiones
$$
                a_p+i p,\qquad 0\le i<K
$$
con $p$ unidad. Los $a_p$ son completamente libres. Se sortea la etiqueta con una ley cualquiera cuya proyección sobre las unidades satisfaga
$$
                 \max_b\Pr(p\equiv b\bmod H)\ll N^\kappa/H.             \tag{4}
$$
Se permiten etiquetas de la misma dirección con orígenes diferentes. No se necesita primalidad en este paso. Las constantes en las estimaciones pueden depender de $C$, de las comparabilidades de $K$ y de la constante de (4). Denoto por $\mu$ la ley del punto con índice uniforme. Si $H\le K$ cada progresión llena el ciclo y $H\max_x\mu(x)\le H\lceil K/H\rceil/K\le2$, que basta también para (7). En §§2.1–2.2 supongo $H>K$. Para cualquier probabilidad $\rho$ en el ciclo pongo $E_H(\rho)=H\sum_x\rho(x)^2$. El soporte relativo es al menos $1/E_H(\rho)$ por Cauchy.

### 2.1. El primer índice común

Sean $p,q$ dos sorteos independientes con reemplazo. Si sus filas comparten $m>0$ residuos, tómese el compartido de menor índice en la primera fila. Cada otro residuo común determina una pareja diferente
$$
             1\le u<K,\qquad 0<|v|<K,\qquad up\equiv vq\pmod H.
$$
Los índices de cada fila son distintos en el ciclo. Por tanto
$$
 m\le 1+\#\{(u,v)\text{ como arriba}\} .                               \tag{5}
$$
También vale para $m=0$ y en la diagonal. No se suprime el signo negativo de $v$. En el §3 pruebo para $\nu$, ley de $up$ con $u$ uniforme en $1,\ldots,K-1$ independiente de $p$, que
$$
                    E_H(\nu)=1+O(N^{-1/100000}).                      \tag{6}
$$
Los dos signos de $v$ dan sendas cuentas medias $\le (K-1)^2 E_H(\nu)/H$, por Cauchy para la reflexión. Como $E_H(\mu)=H\mathbb E m/K^2$,
$$
             E_H(\mu)\le 2+H/K^2+O(N^{-1/100000}).                    \tag{7}
$$
Por ejemplo toda máscara $B$ con masa $\mu(B)\ge\lambda$ debe satisfacer $|B|/H\ge\lambda^2/(2+H/K^2+o(1))$. Si las longitudes varían basta emplear un prefijo común. Al proyectar una clase entera se puede tomar cualquier bloque consecutivo de ese tamaño.

### 2.2. Un promedio triangular

Pongo $R=\lfloor(K+1)/2\rfloor$, $i=R-1+j-k$ para $j,k$ independientes uniformes en $0,\ldots,R-1$, y $\widetilde\mu$ la ley del sitio con ese índice. Escribo $e(t)=\exp(2\pi i t)$. Para cada $p$ el módulo del coeficiente en $h$ de la probabilidad de esa fila es
$$
           \left|\frac1R\sum_{j=0}^{R-1}e(hjp/H)\right|^2.
$$
Es no negativo y es el coeficiente mismo para la fila centrada en cero, con sitios $(j-k)p$. Por triangular y Parseval en el ciclo, $E_H(\widetilde\mu)\le E_H(\rho)$, con $\rho$ la ley de $(j-k)p$. La ortogonalidad usada aquí es $\sum_{h\bmod H}e(hx/H)=H1_{H\mid x}$. La masa en cero vale $1/R$ porque $H>K$. El resto es la mezcla de los dos signos del producto $tp$ con pesos proporcionales a $R-t$ en $1\le t<R$ y masa conjunta $1-1/R$. El §3 da (6) también para la ley con estos pesos normalizados. Así
$$
 E_H(\widetilde\mu)\le H/R^2+(1-1/R)^2(1+O(N^{-1/100000}))
                  \le 1+4H/K^2+O(N^{-1/100000}).                      \tag{8}
$$
El soporte está dentro de la unión. Las dos estimaciones (7) y (8) usan leyes distintas. Para controlar la masa de una parte de los índices uniformes mediante (8) habría que comparar los pesos.

### 2.3. Regreso al cubo

Para $B>1$ fijo uso cualquier conjunto de $\ge N^{2-\kappa}$ primos de $(N^2,B N^2]$, con ley uniforme. Cada clase en $[1,N^3]$ contiene los primeros $K=\lfloor N/B\rfloor$ puntos. Para un periodo $H$ se dejan fuera los primos divisores de $H$, en número $O_C(1)$, con coste despreciable. Un residuo se repite a lo sumo $1+B N^2/H$ veces, de donde (4). Se obtienen (7) y (8) con $H/K^2=B^2 H/N^2+O_{B,C}(1/N)$.

* Para $B=2$ hay $\gg N^2/\log N$ primos, elementalmente. En $\log\binom{2h}h\ge 2h\log 2-\log(2h+1)$ las potencias superiores cuestan $O(\sqrt h\log^2 h)$ y los primos de $(2h/3,h]$ no aportan para $h$ grande. Restando la cota de §1 para $\sum_{p\le2h/3}\log p$ queda $\sum_{h<p\le2h}\log p\ge(2\log 2/3-o(1))h$. Esto basta para $1/6-o(1)$ en $H\le N^2$ por (7).
* Para todo $N$, la entrada clásica del teorema de los números primos $\pi(x)\sim x/\log x$ da $\gg_B N^2/\log N$ para cada $B>1$ fijo. Hacer tender $B$ a uno **después** del límite da (1), uniformemente en $H$ y en las clases.
* Sin esa entrada se alcanza (1) sobre una sucesión admisible para el §1. Dividir $(4^j,2\cdot4^j]$ en $j$ partes iguales. Alguna tiene $\gg4^j/j^2$ primos por el caso diádico. Tomar $N_j$ igual al techo de la raíz del extremo izquierdo de esa parte. Se pierden $O(2^j)$ enteros al elevar de nuevo al cuadrado. Los restantes primos están en $(N_j^2,(1+O(1/j))N_j^2]$. Hay suficientes para (4), y $\log(N_{j+1}^3)/\log(N_j^3)\to1$. En realidad $\log N_j=j\log2+O(1)$ y son estrictamente crecientes.

En todos los casos una máscara de residuos $B_H$ contiene en $[1,M]$ la fracción $|B_H|/H+O(H/M)$. También se pueden ofrecer $\le N^{\kappa/2}$ máscaras de distintos periodos en el rango permitido, incluso elegidas al final. Si cada fila entera entra en alguna, una misma máscara recoge al menos $N^{2-\kappa}$ primos del bloque de ensayo, para $N$ grande. Esa máscara obedece la cota obtenida para su periodo. Con masa recortada se puede aplicar (7) a la subfamilia que acierte una fracción dada.

## 3. Por qué el producto de un índice y una dirección se distribuye

Incluyo la cancelación en caracteres necesaria, en el apéndice A. Bastará para todo módulo $m\le C N^2$, todo carácter no principal $\chi\bmod m$ extendido por cero fuera de las unidades y $0\le X\ll N$,
$$
                    \left|\sum_{j\le X}\chi(j)\right|
                         \ll N^{1-1/40000}.                            \tag{9}
$$
La potencia no está optimizada. Trabajo con los divisores de $H$ aunque $H$ sea una potencia de dos. No se suponen primos ni el periodo ni los cocientes.

Sea $w_t$ una probabilidad sobre $1\le t<K$, con máximo y variación total $O(1/N)$, extendida por cero. Incluye la uniforme de (6) y la triangular de (8). Para $d\mid H$ pongo $m=H/d$, $G_m=(\mathbb Z/m)^\times$. La parte de la ley de $tp$ con $(tp,H)=d$ se identifica, al dividir por $d$, con la convolución multiplicativa en $G_m$ de la ley $P_m$ de $p\bmod m$ y la medida
$$
          V_d(v)=\sum_{j\equiv v\bmod m} w_{dj},\qquad v\in G_m .
$$
Aquí y en las sumas sobre índices se toman solo enteros positivos. Para $m=1$ se entiende un grupo trivial de un elemento. El rango $t<K<H$ da masa cero en $d=H$.

La masa $\alpha_d$ de $V_d$ es $\varphi(m)/H+O(\tau(m)/N)$. En efecto, $\sum_{\ell\mid t}w_t$ con divisor $\ell$ fijo, sumando en $t$, vale $1/\ell+O(1/N)$ por sumación parcial del error acotado de los pisos. Se usa inclusión y exclusión sobre $j$ con $(j,m)=1$. Aquí $\tau$ cuenta divisores y $\varphi$ unidades. Escribiré $N^{o(1)}$ para una cota por $O_\delta(N^\delta)$ para cada $\delta>0$. Uniformemente para enteros $z$ de altura polinómica en $N$ se tienen $\tau(z),A^{\omega(z)},z/\varphi(z)\le N^{o(1)}$ para cada $A>1$ fijo y $z>0$, donde $\omega$ cuenta divisores primos distintos. Basta absorber cada factor local por una potencia arbitrariamente pequeña de $p^j$ en primos grandes y permitir una constante por cada primo pequeño.

Con $\widehat V(\chi)=\sum_v V(v)\chi(v)$, la contribución de este estrato a $E_H(\nu)-1=H\sum_x(\nu(x)-1/H)^2$ es
$$
 \frac H{\varphi(m)}
   \left(\left|\alpha_d-\frac{\varphi(m)}H\right|^2+
       \sum_{\chi\ne1}|\widehat P_m(\chi)|^2|\widehat V_d(\chi)|^2\right). \tag{10}
$$
Es Parseval multiplicativo. La ortogonalidad se obtiene descomponiendo el grupo abeliano finito en cíclicos y aplicando en cada uno la suma geométrica. Por (4), cada clase módulo $m$ reúne a lo sumo $d$ de las originales, de modo que
$\sum_\chi|\widehat P_m(\chi)|^2=\varphi(m)\sum_bP_m(b)^2\ll N^\kappa$.
Por (9) y sumación parcial, $\max_{\chi\ne1}|\widehat V_d(\chi)|\ll N^{-1/40000}$.
Por conteo trivial, $\alpha_d\ll 1/d$, de modo que tanto el error de masa como ese máximo son $O(1/d)$.

Para $d\le N^{1/50000}$ se usa la primera pareja de cotas en (10) y $H/\varphi(m)\le d N^{o(1)}$. Cada sumando por $d$ cuesta a lo sumo $N^{1/50000+\kappa-2/40000+o(1)}$. Para $d>N^{1/50000}$ cuesta a lo sumo $N^{\kappa+o(1)}/d$. Hay $N^{o(1)}$ divisores. Esto da (6).

### 3.1. Escala de la hipótesis sobre direcciones

La prueba funciona para cualquier conjunto de pasos en el ciclo cuya ley proyectada cumpla (4). Para una progresión completa por cada una de las unidades de $\mathbb Z/H$, con $K\asymp\sqrt H$, se puede saltar (9) porque la ley uniforme se proyecta en la uniforme en las unidades de cada divisor, y la parte no principal de (10) es cero. En los enteros se pide una fila por primo, no por cada unidad. Aun si $H=N^2$, puede haber solo $O(H/\log N)$ direcciones en el bloque. Aquí se necesita que el ahorro absorba esa pérdida.

Como comparación de escala, al sustituir el apéndice por la cota clásica de Burgess
$\big|\sum_{j\le X}\chi(j)\big|\ll_\epsilon X^{1/2}m^{3/16+\epsilon}$
para caracteres primitivos no principales, el mismo argumento admite cualquier $\kappa<1/4$ fijo en (4) con un ahorro dependiente de él. En efecto, la reducción al conductor que detallo al final del apéndice cuesta $N^{o(1)}$ y da para $V_d$ la cota $N^{-1/8+o(1)}d^{-11/16}$ al usar $X\ll N/d$. En (10) queda $N^{\kappa-1/4+o(1)}d^{-3/8}$ para la parte no principal. Para la principal se mantiene la separación entre $d\le N^{1/50000}$ y $d$ mayores con la cota de masa, independiente de $\kappa$. Esta comparación es condicional a dicha versión de Burgess y no se usa en los teoremas del informe.

## 4. Condiciones entre cifras con periodo conjunto grande

**Proposición.** Fijados $C,B>1$, $r\in\mathbb N$ y $\lambda>0$, tómense $r$ periodos $H_j\le C N^2$ con $L=\operatorname{mcm}(H_1,\ldots,H_r)\le C M$. Sea $A\subseteq[1,M]$ cualquier combinación booleana de pruebas $x\bmod H_j\in B_j$, con $B_j$ arbitrarios. En el bloque $N^2<p\le B N^2$, tómense $\ge N^{2-\kappa}$ primos con clases libres y los primeros $K=\lfloor N/B\rfloor$ puntos de cada una. Si una fracción $\lambda$ o mayor de esas incidencias cae en $A$, entonces
$$
                       |A|\gg_{B,C,r,\lambda} M .                      \tag{11}
$$
Las pruebas, la función booleana y los primos pueden elegirse después de las clases. Basta una familia de ese tamaño que se explique de esa forma. Si se usa todo el bloque diádico, una fracción fija de sus incidencias reales también sirve. Para verlo cuando las filas tienen hasta $N$ términos, se puede recubrir cada una por a lo sumo tres bloques de longitud $\lfloor N/2\rfloor$ en ella, permitiendo solapamientos, y elegir el más cargado. En (7) valen igualmente esos bloques.

**Dos periodos.** Cuando $H_1,H_2\mid M$ y ambas máscaras contienen todas las filas, hay una cota sencilla para la intersección. Llamo $h=(H_1,H_2)$, $b_i(z)$ a la fracción permitida de la fibra de $z\bmod h$ en $\mathbb Z/H_i$, $D_i=E_{H_i}(\mu_i)$ a las energías de las proyecciones de una misma ley de incidencia uniforme $\mu$. Se quitan de una vez los primos que dividen $L$ y se aplica (7). Bajo la probabilidad uniforme en $[1,M]$, los residuos de los dos periodos, dado $z$, son independientes en sus fibras, por el resto chino. Con $g(z)=h\,\mu(x\equiv z\bmod h)$ y $\mathbb E_z$ uniforme,
$$
 \frac{|A|}M=\mathbb E_z b_1 b_2,\qquad
 \mathbb E_z\frac{g^2}{b_i}\le D_i .
$$
La segunda desigualdad es Cauchy dentro de cada fibra. Si $b_i=0$ se tiene $g=0$ y el cociente se pone a cero. Cauchy primero y Hölder con exponentes $3,3,3$ después dan
$$
 1=(\mathbb E_z g)^4 \le (\mathbb E_z g^{4/3})^3
   \le D_1 D_2\,\mathbb E_z b_1 b_2 .                                   \tag{12}
$$
Con $H_i\le N^2$ y el bloque de razón tendente a uno de §2.3 resulta al menos $1/9-o(1)$. Si $(2+H_1/N^2)(2+H_2/N^2)\le7$ se alcanza la séptima parte. En particular sí se pueden combinar dos condiciones cuyos periodos individuales sean mucho menores que el cubo y cuyo mínimo común múltiplo sea el cubo.

**Prueba de (11).** Se descartan los $O_{B,C}(1)$ primos que dividan $L$, conservando al menos la mitad de la masa señalada. En la partición de $A$ por los $2^r$ patrones de respuestas, una celda recibe una fracción fija de la ley $\mu$ de incidencia. Se sustituye cada máscara por ella o su complemento según esa respuesta. Al condicionar por un suceso de probabilidad $\tau>0$, la densidad de una proyección aumenta como mucho por el factor $1/\tau$ punto por punto. Por (7), las marginales módulo cada $H_j$ de la ley condicionada tienen segundo momento acotado respecto de la uniforme. Usaré el siguiente hecho en el §5.

> En un producto de un número fijo de espacios finitos con ley producto uniforme, considérese una cantidad fija de condiciones, cada una dependiente de un subconjunto de las coordenadas. Si una ley conjunta satisface todas y sus marginales en las coordenadas de cada condición tienen densidad de segundo momento acotado respecto de la uniforme, la probabilidad uniforme de satisfacer todas está separada de cero. La cota es uniforme en los tamaños de los espacios, dados esos parámetros.

En $\mathbb Z/L$ uso el resto chino en potencias de primos y las cifras ordinarias empezando por la de menor peso en cada potencia. Son independientes bajo la ley uniforme. Cada residuo módulo $H_j$ equivale exactamente al conocimiento de ciertas cifras. Agrupo las cifras por **qué pruebas las leen**, obteniendo a lo sumo $2^r$ coordenadas independientes. Las marginales en las coordenadas de la prueba $j$ son, salvo biyección, las ya acotadas. El hecho citado da densidad positiva de la celda en un periodo. Para $L\le M$ basta sumar periodos completos, que ocupan al menos la mitad de $[1,M]$.

Si $M<L\le C M$ hay que asegurar que las soluciones se encuentren en el intervalo. Antes del condicionamiento de la celda retiro $x<\sigma M$ y $x>(1-\sigma)M$, con $\sigma>0$ fijo suficientemente pequeño. El coste en la ley inicial es $O_B(\sigma+1/N)$, pues cada fila aporta a cada extremo $\le \sigma M/p+1$ posiciones y $K\asymp N$. Se conserva una fracción fija. Usando los idempotentes del resto chino para las potencias primas y después expandiendo las cifras, se escribe
$$
                x/L=\sum_{\ell=1}^{d}\theta_\ell(y_\ell)\pmod1
$$
para las $d\le2^r$ coordenadas agrupadas $y_\ell$. Cada una participa en alguna prueba por la definición de $L$. Se divide el círculo en un número fijo de arcos de longitud $\le \sigma/(2Cd)$ y se retiene una combinación de esos arcos con probabilidad positiva fija en la parte conservada. Se condiciona por todo ello. Las condiciones unarias de arco heredan la cota de segundo momento de cualquier prueba que lea la coordenada, por Cauchy. Ahora se aplica el hecho del §5 también con esos arcos. Todas sus soluciones tienen fase a distancia $\le\sigma/(2C)$ de la de una solución retenida, que está entre $\sigma M/L$ y $(1-\sigma)M/L$. Luego están en el intervalo original. Esto prueba (11).

**Ejemplo de uso.** Sean $a,b,c$ enteros coprimos dos a dos con $abc=M$ y cada uno comparable con $N$. Eligiendo tres relaciones cualesquiera sobre los pares de cifras del resto chino, la intersección de las condiciones módulo $ab,bc,ac$ no puede tener tamaño $o(M)$ y contener las filas. Los tres periodos llegan a escala $N^2$ y el producto de todos los alfabetos es $M$. Por ejemplo se puede tomar $N=h(h+1)(2h+1)$ y como $a,b,c$ los cubos de los tres factores, que son coprimos dos a dos.

## 5. Eliminación en un producto de alfabetos

Doy la prueba para no necesitar como premisa una versión cuantitativa del lema de eliminación de hipergrafos. La idea es generar las leyes límite a partir de uniformes independientes, una por subconjunto de coordenadas. Se conserva la relación de continuidad absoluta en las coordenadas de cada condición. Entonces basta aproximar por cubos diádicos. Es una versión del método de regularidad y eliminación infinitaria, con incremento de energía para las pruebas que intervienen.

Supongamos que en una sucesión de productos de $d$ espacios hay $s$ condiciones como en §4. Sean $P_n$ la ley uniforme producto, $Q_n$ la ley testigo que las satisface y $C_0$ la cota de los segundos momentos de las densidades marginales. Supongo por contradicción que la probabilidad de cumplirlas todas bajo $P_n$ tiende a cero. Paso a una subsucesión con los mismos subconjuntos de coordenadas $e_1,\ldots,e_s\subseteq[d]$. Omito condiciones de conjunto vacío, necesariamente ciertas.

### 5.1. Añadir indicadores que controlan cada subconjunto

Parto de los $s$ indicadores. Cada indicador lleva una etiqueta $S\subseteq[d]$ de las coordenadas de las que depende. Se añadirán a lo sumo numerables indicadores, siempre con las mismas etiquetas para todos los $n$. Una etiqueta vacía representa constantes, que pueden tomarse fijas al extraer subsucesión. Llamo cilindro a especificar los valores de un número finito de indicadores.

Para cada $S\ne\varnothing$ y cada cilindro de indicadores de etiqueta $S$, sea $F$ su indicador. Para cada entero $k>0$ añado indicadores con etiquetas contenidas estrictamente en $S$ para conseguir una partición finita $\mathcal A_k$ por esos indicadores tal que, con $G_k=\mathbb E_{P_n}(F\mid\mathcal A_k)$,
$$
  \left|\mathbb E_{P_n}(F-G_k)\prod_{i\in S}1_{A_i}\right|\le 1/k         \tag{13}
$$
para todos los $A_i$ que dependan solo de $S\setminus\{i\}$. Se comienza con la partición de $k-1$, trivial al inicio. Si hay una violación se añaden esos $|S|$ indicadores. El nuevo promedio condicional menos el anterior tiene norma dos mayor que $1/k$ por Cauchy, ya que el producto de los indicadores es medible en la nueva partición. Por ortogonalidad el segundo momento aumenta en más de $1/k^2$ y no pasa de uno. Se permiten $k^2$ pasos, rellenando en cada $n$ con ceros si sobran. Así $\mathcal A_k$ está descrita por una lista finita común, aunque sus indicadores sean funciones distintas en cada producto.

Se hace esto para todas las solicitudes, por etapas numerables. En cada etapa se atienden todos los cilindros de las listas acumuladas hasta entonces, y todos los $k$ en orden creciente para cada cilindro. Cualquier cilindro de la lista final queda atendido porque usa un número finito de indicadores. En (13) el producto puede sustituirse por cualquier cilindro de indicadores cuyas etiquetas **no contienen** a $S$. En efecto, se fijan las coordenadas externas a $S$ bajo la ley producto. Cada factor restante deja libre algún $i\in S$ y se agrupan los que dejen libre el mismo índice. Se integra después sobre las coordenadas fijadas. Este cambio no exige incluir dichos factores adicionales en la partición.

### 5.2. Dos leyes de secuencias binarias

Extraigo una subsucesión en la que las probabilidades de todos los cilindros convergen simultáneamente bajo las dos leyes, por diagonalización. Los límites consistentes dan dos leyes $P,Q$ en las listas de bits. Para construir cada una basta partir $[0,1)$ sucesivamente en dos subintervalos con las longitudes de los dos prefijos siguientes. Una uniforme en ese intervalo da los bits requeridos. Denoto por $X_S$ el registro de los bits de etiqueta exactamente $S$.

Para un $e=e_j$, todo suceso $A$ que dependa solo de $X_S$ con $S\subseteq e$ cumple
$$
                         Q(A)\le\sqrt{C_0P(A)}.                         \tag{14}
$$
Primero se pasa al límite en uniones finitas de cilindros, usando Cauchy bajo la hipótesis marginal. Luego se aproxima en la medida finita $P+Q$ por esas uniones. La clase de sucesos aproximables contiene el álgebra y es cerrada bajo complementos y uniones numerables, truncando primero la unión.

Para $P$ se tiene la propiedad
$$
 \mathbb E_P(F\mid X_T,\ T\not\supseteq S)
        =\mathbb E_P(F\mid X_T,\ T\subsetneq S)                         \tag{15}
$$
para todo cilindro de $X_S$ con indicador $F$. En efecto, los promedios $G_k$ en las particiones finitas pasan a los correspondientes promedios bajo $P$, al integrar contra cualquier cilindro. En una celda de masa límite positiva basta pasar al límite en el cociente, y las celdas que se anulan cuestan $o(1)$ por acotación. Por tanto se conserva (13) con los cilindros de etiquetas que no contienen a $S$. Los $G_k$ límite forman una sucesión de Cauchy en norma dos porque los espacios son crecientes y el cuadrado de la norma de una diferencia es la diferencia de los segundos momentos. Su límite es medible en las etiquetas estrictamente menores, y tiene las mismas integrales que $F$ contra todos los cilindros del lado izquierdo de (15). Esto prueba (15) por aproximación.

### 5.3. Generar y volver a sortear las uniformes

Ordeno los subconjuntos no vacíos por tamaño creciente, rompiendo los empates arbitrariamente. La ley $P$ se genera con variables $U_S$ independientes uniformes en $[0,1)$, una por subconjunto. En el turno de $S$, la probabilidad condicional de cada prefijo de $X_S$ dado lo anterior es función solo de los registros $X_T$ para $T\subsetneq S$, por (15). Se usan las versiones medibles dadas por límites de promedios de cilindros. Como hay solo numerables prefijos, pueden imponerse a la vez la no negatividad, la masa uno y la consistencia, modificando un conjunto nulo de registros previos y poniendo allí la ley de ceros. Se parten intervalos por prefijos como en §5.2 y se usa $U_S$ para determinar $X_S$. Por inducción el registro final tiene ley $P$. En cualquier familia cerrada por subconjuntos se puede efectuar la misma generación sin las demás variables.

Para usar la ley $Q$ del testigo conviene describir la operación inversa. Dado el registro $X$, para cada $S$ se reconstruyen los intervalos de sus prefijos, con los registros estrictamente inferiores. Se vuelve a sortear $U_S$ uniformemente en la intersección de las **clausuras** de esos intervalos anidados. Si el intervalo límite es un punto se toma ese punto. Se hacen independientes los nuevos sorteos dado $X$. Se puede dar un valor arbitrario en el caso imposible para $P$ de un prefijo de probabilidad condicional cero. Los extremos de cada intervalo límite son medibles por ser límites de los extremos de prefijos.

Bajo $P$ esta operación recupera la ley conjunta original de registros y uniformes. En un turno, dado el pasado pertinente, los prefijos de masa positiva corresponden a intervalos. Si el registro tiene masa positiva su preimagen es el intervalo límite salvo extremos, y si tiene masa cero su uniforme original se recupera por los intervalos de longitud tendente a cero. Los extremos de los intervalos de prefijos son un conjunto nulo dado el pasado. De ahí que el sorteo inverso dé la ley condicional correcta. Para los varios turnos, los sorteos posteriores dependen del pasado solo por los registros, sin información adicional de las uniformes anteriores. Iterar la identidad de un turno prueba la afirmación conjunta. El mismo argumento funciona en cada familia cerrada por subconjuntos.

Se toma ahora $X$ con ley $Q$ y se ejecuta la operación inversa. Para cada $e_j$, en el grupo de variables con $S\subseteq e_j$ se emplea exactamente el mismo sorteo inverso que bajo $P$, dependiente solo de los registros de ese grupo. Por (14) la ley resultante de esas uniformes y registros es absolutamente continua respecto de la anterior, pues un suceso de probabilidad cero tiene probabilidad condicional cero para casi todo registro y esta última propiedad se conserva por (14). En particular, la marginal de las uniformes de ese grupo es absolutamente continua respecto del producto de Lebesgue y la generación directa vuelve a dar los registros en ese grupo casi seguramente. No se está suponiendo continuidad absoluta en el conjunto de todas las variables.

### 5.4. Un solo cubo con todas las condiciones

En las uniformes, cada condición original es ahora un suceso medible $V_j$ de las variables $U_S$ con $\varnothing\ne S\subseteq e_j$. Bajo el producto de Lebesgue la probabilidad de cumplirlas todas es cero por la hipótesis de contradicción y la convergencia de cilindros. La nueva ley certifica que todas se cumplen y tiene la continuidad absoluta local recién probada.

En el espacio de cada condición se aproxima $1_{V_j}$ por sus medias en cubos diádicos de lado $2^{-l}$. Convergen en norma dos, por aproximación por uniones finitas de tales cubos y contracción del promedio en norma dos. Elijo una misma subsucesión de niveles en la que los errores cuadráticos sumados sobre las condiciones y los niveles sean sumables. Así las medias convergen puntualmente casi en todas partes en cada espacio local. Por continuidad absoluta puede elegirse un punto de la nueva ley donde todas las condiciones valen uno y todas esas medias convergen a uno. En el cubo producto completo de ese punto a un nivel suficientemente avanzado, cada condición tiene fracción de fallo $<1/(2s)$ bajo la uniforme, pues solo usa su proyección del cubo. La unión de los fallos no cubre el cubo. Esto contradice la probabilidad cero y prueba el hecho usado en (11).

## 6. Tres falsaciones y el punto que falta

**Unión libre frente a clausura por proyecciones.** Las clases de los primos $N^2<p\le2N^2$ por sí solas tienen a lo sumo $N\,\pi(2N^2)=O(M/\log N)$ puntos, con toda su libertad inicial y longitudes de orden $N$. Se puede tomar por ejemplo un mismo centro. Ya satisfacen (1) y (11) en sus rangos respectivos, pues contienen los bloques iniciales usados en cada prueba. Para (1) con la constante completa se toma la entrada de primos de razón arbitraria o la sucesión del §2.3. Por tanto **ni siquiera la simultaneidad de esas conclusiones sobre todos los periodos y máscaras obliga a una densidad global positiva**. La cota elemental $1/6$ y (11) valen también sin esa entrada y sin restringir $N$. Esto identifica el primer fallo al intentar deducir la misma densidad para la unión del conocimiento de sus proyecciones. Además, $o(M)$ errores de pertenencia elegidos sitio a sitio pueden contener **todo el bloque de ensayo**. El recorte de (11) se refiere a masa de incidencias.

**Centro y clases independientes.** Para la franja completa $N^2<p\le N^3$ la masa de aciertos dividida por $M$ es $\log(3/2)+o(1)$ por (2). Con un centro común en $[1,M]$ los aciertos exteriores son distintos porque dos primos tendrían que dividir una diferencia no nula menor que su producto. Se pierden a lo sumo $\pi(M)=o(M)$ al pasar al soporte. Con clases uniformes independientes, el hueco medio por sitio es el producto de (2), luego la densidad media de la unión es $1/3+o(1)$. Ninguno de los dos cálculos justifica una cota inferior uniforme de ese orden. En (5) no se puede borrar el uno. Para dos filas que coinciden en su primer índice y no vuelven a cruzarse puede no haber ninguna diferencia corta en los dos sentidos.

**Longitudes cortas.** Una construcción elemental en el espíritu de Kakeya aritmética muestra qué cambia al dejar caer la longitud. Para un entero $k\to\infty$ pongo $Y=\exp((\log k)^2)$, $H=\prod_{k<\ell\le Y}\ell$ sobre primos y permito solo las unidades módulo $H$. Para cada paso entero $p$, en cada $\ell$ se evitan como origen a lo sumo los $k$ residuos $-ip$, $0\le i<k$. El resto chino da un solo origen para el paso. La densidad permitida es
$$
          \prod_{k<\ell\le Y}(1-1/\ell)
                =(1+o(1))\log(k)/\log(Y)\longrightarrow0 .
$$
Se usa la suma parcial de §1 con error $O(1/\log k)$ al restar los dos extremos. Si $M\ge kH$ y $M/k<p\le M$, se toma el representante del origen en $[1,H]$. Como es $\le p$, da una clase **entera** en $[1,M]$ de a lo sumo $k$ puntos, todos permitidos. Se pueden usar cubos $M=2^{3j}$. Aquí $\log H\gg Y$ por el recuento en $(Y/2,Y]$ del §2.3 y $k=M^{o(1)}$. La masa recíproca de la franja tiende a cero. Si se impone $k\ge M^\theta$ para $\theta>0$ fijo y $H\le M$, los factores primos distintos de $H$ mayores que $k$ son a lo sumo $1/\theta$. Excluir una clase por factor cuesta $o(1)$ de densidad. Un factor primo $\le k$ en el que se prohíba una clase impide una sola progresión de $k$ términos con paso unidad. La versión con condiciones entre varios factores es la que motiva (11).

**Siguiente ensayo.** El ejemplo del bloque inicial obliga a usar simultáneamente primos de muchas escalas, o a incorporar una relación entre las filas que no se lea en estas proyecciones de los primeros índices. Una pregunta concreta en $M=h^3(h+1)^3(2h+1)^3$ es si bajo $|U|=o(M)$, para alguna partición en tres cifras coprimas comparables con $N$, se puede encontrar una fracción fija de las incidencias del bloque diádico en una intersección de tres condiciones por parejas de cifras de densidad conjunta $o(1)$. El §5 excluiría esa afirmación para esas incidencias. Para intentar deducirla de la hipótesis habría que usar las otras escalas. Con las del bloque solo es falsa, incluso para el centro. Estos tamaños cumplen la condición sobre los logaritmos del §1.

## Apéndice A. Cancelación a longitud raíz sin una entrada de sumas cortas

Pruebo (9) con amplio margen para la aplicación cualitativa. Uso la amplificación de Burgess y un recuento de razones dobles para acotar un cuarto momento en promedio. No necesito la estimación de Weil para cada razón individual. Los caracteres son complejos de módulo uno en las unidades y cero en los demás enteros. Un carácter primitivo no se induce desde ningún divisor propio, es decir, en las unidades no factoriza por la reducción a ese divisor.

### A.1. Cuarto momento completo

Sea $\chi$ primitivo no principal de módulo $m$ y $J=\lfloor m^{1/40}\rfloor$. Probaré
$$
       \sum_{x\bmod m}\left|\sum_{b=1}^J\chi(x+b)\right|^4
                    \le m^{1+o(1)} J^{29/10}.                         \tag{16}
$$
Al abrir se suman, para $b_i\in[1,J]$, los productos de dos caracteres en $x+b_1,x+b_2$ y dos conjugados en $x+b_3,x+b_4$. Para a lo sumo dos valores distintos entre los $b_i$ basta el coste $O(m J^2)$. Para al menos tres hay un índice $j$ con $b_j$ simple. Fijo uno. Por el resto chino la suma completa es producto de las locales primitivas. En efecto, una componente que descendiera de módulo haría descender al carácter.

**Potencias.** Sea $m_2$ el producto de las componentes $p^l\Vert m$ con $l\ge2$. Con $r=\lfloor l/2\rfloor$, en el subgrupo $1+p^{l-r}z$ el carácter vale $e(cz/p^r)$ con $p\nmid c$. Esto se debe a la ley aditiva del subgrupo y a la primitividad en $1+p^{l-1}\mathbb Z$. Se suman primero los traslados $x+p^{l-r}z$, $z\bmod p^r$. Si algún $x+b_i$ no es unidad el término se anula. En los demás casos la ortogonalidad obliga a que
$$
 R(x)=\sum_{i=1}^4\sigma_i\prod_{t\ne i}(x+b_t)\equiv0\pmod{p^r},
             \qquad (\sigma_1,\sigma_2,\sigma_3,\sigma_4)=(1,1,-1,-1).
$$
El grado es a lo sumo dos y $0<|R(-b_j)|\le J^3$. Sea $a$ el mínimo de las valuaciones de sus coeficientes, recortado a $r$. La fracción de raíces es a lo sumo $2p^{-(r-a)/2}$. Para $a<r$, tras dividir por $p^a$, las raíces módulo $p^{r-a}$ ocupan a lo sumo dos clases módulo $p^{\lceil(r-a)/2\rceil}$. Tres representantes en clases distintas harían por interpolación de Lagrange divisibles por $p$ todos los coeficientes. En efecto, cada denominador es producto de dos diferencias y tiene valuación menor que $r-a$, mientras que los tres valores son divisibles por $p^{r-a}$. Para $a=r$ basta uno como cota de la fracción.

Al multiplicar estas estimaciones, usando $r\ge l/3$ y $\prod p^a\mid R(-b_j)$, la suma completa en módulo $m$, dividida por $m$, tiene módulo a lo sumo
$$
                     m^{o(1)}m_2^{-1/6}J^{3/2}.
$$
Si $m_2\ge J^{24}$ esto ya basta para (16).

**Parte libre de cuadrados.** En el otro caso sea $n$ el producto de los primos que dividen $m$ una sola vez y no dividen ninguna diferencia no nula entre los $b_i$. Entonces $n\ge m/(m_2 J^6)>J^{10}$, y en los demás factores se usa el coste trivial. Al variar la cuaterna hay a lo sumo $\tau(m)=m^{o(1)}$ elecciones para $n$.

Si hay tres valores distintos, cada factor primo $p\mid n$ cuesta $O(\sqrt p)$ en la suma local. Al cancelar dos factores de signos opuestos queda un cociente de dos formas lineales distintas y como mucho un punto suprimido. La sustitución por el cociente da todas las clases salvo una y el carácter no principal suma cero. Si se repite un factor del mismo signo, cambiando por la inversa de ese factor lineal quedan dos formas distintas del otro signo salvo un punto. Tras un cambio afín y una constante de módulo uno basta la suma $J_\psi=\sum_y\psi(y)\psi(1-y)$ para un carácter no principal $\psi$ módulo $p$. En su cuadrado de módulo se agrupan los cocientes $s=y/z,\ t=(1-y)/(1-z)$ con $y,z\ne0,1$. Hay $p-2$ casos con $s=t=1$, un caso para cada $s\ne t$ distintos de cero y uno, y ninguno más. Por tanto $|J_\psi|^2=p-1-\sum_{s\ne0,1}\psi(s)^2\le p$ por ortogonalidad. Los tres valores distintos aportan así $\ll m^{1+o(1)}J^3 n^{-1/2}$ para cada $n$.

**Cuatro valores distintos.** Escribo $u=b_2-b_1,\ v=b_3-b_1,\ w=b_4-b_1$ y
$$
                 \lambda=\frac{v(u-w)}{w(u-v)}.
$$
Para $p\mid n$, en la variable $z=-x$ se llevan $b_1,b_2,b_3$ a $0,1,\infty$ por $y=(z-b_1)(b_2-b_3)/((z-b_3)(b_2-b_1))$. El cuarto punto va a $1/(1-\lambda)$. El cociente de los cuatro factores es entonces una constante no nula por $y(y-1)/(y-1/(1-\lambda))$, por sus ceros y polos. El punto $z=b_3$ tenía contribución cero y se omite una imagen al no usar $z=\infty$. Así la suma local cuesta a lo sumo $1+|F_p(1/(1-\lambda))|$ para
$$
 F_p(t)=\sum_{y\bmod p}\chi_p(y(y-1))\overline{\chi_p(y-t)},\qquad
                   \sum_{t\bmod p}|F_p(t)|^2\le p^2 .                  \tag{17}
$$
En el cuadrado, la correlación de dos traslaciones del carácter es $p-1$ en la diagonal y $-1$ fuera, por el mismo cambio por el cociente. De ahí (17). Sobre todos los $t\bmod n$ el segundo momento sin normalizar de $\prod_{p\mid n}(1+|F_p(t)|)$ es por tanto $\le4^{\omega(n)}n^2$. Dos razones racionales distintas que aparecen para el mismo $n$ siguen distintas módulo $n$, pues los productos cruzados difieren en a lo sumo $2J^4<n$ y todos los denominadores y $1-\lambda$ son unidades.

Sea $A(\lambda)$ la multiplicidad entre las cuaternas de enteros del intervalo. Afirmo que
$$
                  \sum_\lambda A(\lambda)^2\le J^{29/5+o(1)} .         \tag{18}
$$
En primer lugar $A(\lambda)\le J^{2+o(1)}$. Para $\lambda=a/b$ reducida, $ab(a-b)\ne0$, se tiene
$$
             ((a-b)v-au)((a-b)w+bu)=-ab u^2 .
$$
Fijados $b_1,u$ hay $J^{o(1)}$ opciones por divisores con signo. Si el máximo común divisor de $v(u-w)$ y $w(u-v)$ es $\le J^{4/5}$, para una razón dada hay a lo sumo $2J^{4/5}$ pares posibles de numerador y denominador antes de reducir. Cada par da $J^{o(1)}$ descomposiciones de sus dos productos y por tanto ternas $u,v,w$. Con la traslación se obtiene multiplicidad $\le J^{9/5+o(1)}$ en esta parte. Si el máximo común divisor es mayor, uno de los cuatro máximos comunes divisores entre un factor del numerador y otro del denominador supera $J^{1/5}$, pues su producto es múltiplo del máximo común divisor inicial. Cada pareja de factores son diferencias de dos aristas distintas entre cuatro índices. Para cada divisor $d\le J$, que ambas sean divisibles por $d$ da $O(J^4/d^2)$ cuaternas, eligiendo una raíz por componente del bosque y luego las otras posiciones en las clases prescritas. Sumando en $d>J^{1/5}$ hay $O(J^{19/5})$ cuaternas de esta última parte. Multiplicar cada cuenta por la máxima multiplicidad correspondiente y usar $(a+b)^2\le2a^2+2b^2$ prueba (18).

Cauchy con (17) y (18) da $\le m^{1+o(1)}J^{29/10}$ para la suma de módulos de las cuentas completas de cuatro valores distintos, contando también los factores omitidos y las posibilidades para $n$. Queda (16).

### A.2. Amplificación y reducción al conductor

Supongo $m^{1/2-1/2500}\le V\le m^{1/2+1/2500}$, $V$ entero. Sea $A=\lfloor V/J^{1+1/50}\rfloor$. Para cada $1\le a\le A$ coprimo con $m$ y $1\le b\le J$ traslado el intervalo $[1,V]$ por $ab$, con error $\le2AJ$. Hay $A m^{-o(1)}$ opciones de $a$ por inclusión y exclusión, con error $\le\tau(m)$. Pongo $W(x)$ igual al número de parejas $a,t$ con $a$ admisible, $1\le t\le V$ y $t a^{-1}=x\bmod m$. Se tiene
$$
 \sum W\le AV,\qquad
 \sum W^2\le AV m^{o(1)} .
$$
En la segunda, $ta'\equiv t'a$ implica igualdad entera porque $AV<m$ para $m$ suficientemente grande en el rango elegido. Los productos tienen $m^{o(1)}$ representaciones. Se usa $\chi(t+ab)=\chi(a)\chi(x+b)$, se suma en $b$ antes de tomar módulos y se aplica Hölder con $W^{1/2},W^{1/2},|\sum_b\chi(x+b)|$ de exponentes $2,4,4$. Se llega a
$$
 \frac1V\left|\sum_{t=1}^V\chi(t)\right|
 \ll \frac{AJ}V+
       m^{o(1)}\left(\frac{m}{AV J^{11/10}}\right)^{1/4}
              \ll m^{-1/5000}.                                       \tag{19}
$$
El primer exponente de ahorro es $1/2000$ y el segundo antes del $o(1)$ es $((11/10-1-1/50)/40-2/2500)/4=3/10000$.

Para $V\ge m^{1/2+1/2500}$ basta la estimación $\ll\sqrt m\log(2m)$ de la suma. En efecto, para un carácter primitivo la transformada aditiva sin normalizar se anula en los índices no invertibles. Para un índice $h$ de ese tipo, alguna unidad congruente con uno módulo $m/(h,m)$ tiene carácter distinto de uno por primitividad. La reducción entre grupos de unidades es sobreyectiva por el resto chino, así que de lo contrario habría factorización. La sustitución por esa unidad conserva la fase y anula la suma. Las transformadas en las unidades tienen igual módulo y por Parseval dicho módulo es $\sqrt m$. Inversión y la suma geométrica acotada por $m/(2\min(h,m-h))$ dan la estimación. En particular se conserva el último ahorro de (19).

Para un carácter no principal módulo $m\le C N^2$, se toma el menor divisor $r\mid m$ por el que factoriza en las unidades. El carácter resultante $\chi^*$ es primitivo no principal. Por inclusión y exclusión,
$$
      \sum_{j\le X}\chi(j)
       =\sum_{d\mid m}\mu_{\rm Mob}(d)\chi^*(d)
                     \sum_{l\le X/d}\chi^*(l).
$$
Aquí $\mu_{\rm Mob}$ denota la función de Möbius. Para $V=\lfloor X/d\rfloor\le N^{1-1/20000}$ basta el tamaño. En otro caso, si $r\le N$ se usa $\sqrt r\log(2r)$, y si $r>N$ se tiene $V\ge r^{1/2-1/2500}$ para $N$ grande. El ahorro de (19) supera el necesario. Absorber los $N^{o(1)}$ divisores da (9).

## Apéndice B. Procedencia, comprobaciones y relevo

Ficha B-338 en `docs/research/priority-state.json`. Base de reserva `88ce32acbd852ea247cca50464d4af26a9974b19`. Copia de lectura `44b03c8172d06c70c504ada223ea699a385434dc` en `r20/filas_periodicas`, que coincidía con `main` al comenzar, versiones `137/15/288`. Se leyeron las instrucciones del proyecto, el estado, el obstáculo, la ficha, los relevos pertinentes y las fuentes de la ficha. Las consultas de los intentos, el diario, el catálogo general y de otros informes fueron parciales. Los antecedentes de B-333 y B-324 se usan para delimitar el alcance, sin asumir sus conclusiones técnicas sobre representaciones ni sobre familias de centros.

| Fuente de la ficha | SHA-256 cotejado |
|---|---|
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/umbral_filas/informe.md` | `acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756` |
| `research/packets/rectas_digitos/alcance.md` | `054fa4f83205e03abad8b33c840a9dd1244e34b433e8c77f9bb2ac4b238ed57d` |
| `research/packets/descuento_general/alcance.md` | `c8a68a4cbb627fd143c4c30e4dd15018886f9bfbfd103057f8fab66cdc0fb3ed` |
| `concentracion/ronda6/kakeya.md` | `a1586f015cb105e430ba6eeb000247bfddaa20367c7c8c4acbd1115c53dcc6ac` |

Los antecedentes sobre progresiones incluyen [la nota de Kakeya](../../../concentracion/ronda6/kakeya.md), [B-82](../pasos/informe.md) y [B-92](../arbol/informe.md). Una cota por el número de pasos con exponente menor que uno no se ha usado para deducir densidad. Las ideas de regularidad y eliminación del §5 pertenecen al método clásico de eliminación de hipergrafos y sus versiones infinitarias, en particular las de Tao. El apéndice A emplea la amplificación de Burgess. Las dos pruebas se detallan aquí. No se afirma prioridad. Para la forma de (1) en **todos** los tamaños se invoca el teorema clásico de los números primos de Hadamard y de la Vallée Poussin en el enunciado explícito del §2.3. La comparación opcional del §3.1 corresponde a la cota con parámetro dos de D. A. Burgess, *On character sums and L-series II*. No se cotejaron las pruebas originales de esos artículos. Las formas elementales de §§2.3 y 3 no requieren esas dos entradas.

Antes de la interrupción del entorno de ejecución se reprodujeron los controles de autor de los antecedentes con estos comandos. Los tres imprimieron `CONTROL_OK`. En B-336 se obtuvo `(98376869711, 21685562321, 114224719) (-7773, 21648047880) 30800 (33, 37, 33) 113 4`. En B-333 se obtuvo, entre otros, `rango (42, 49, 6, 49)`. En B-324 se obtuvo `diferencias (144, 45)`.

```sh
python3 research/packets/umbral_filas/verificar.py
python3 research/packets/rectas_digitos/verificar.py
python3 research/packets/descuento_general/verificar.py
```

**Estado real del control nuevo.** El cálculo auxiliar en JavaScript reprodujo las dos cuentas de colisiones para $(N,H)=(8,25),(8,64),(17,240),(17,289)$, con parejas de sumas $(150,161),(90,85),(870,1335),(752,919)$. También comprobó los signos en el caso adverso, los márgenes de (3) en coma flotante, la intersección de dos periodos, las fases del resto chino, los incrementos de energía del ejemplo, las seis filas cortas, las 123 razones distintas con suma de cuadrados 31680, los cuatro segundos momentos de (17) y 395 traslados en potencias de primos. Se revisaron los dos textos para detectar espacios finales. Estos cálculos finitos no prueban una afirmación asintótica.

El [verificador en Python](verificar.py), SHA-256 `a41eaf8a43b88d78d5ea6e64333d3e0cfc9c407b5ef4620fb1faf182d06aac2b`, incorpora aritmética racional para los márgenes. En `--self-test` omite el signo negativo en (5) para dos prefijos reales en $[1,125]$, con $H=12$, $p=37$, $q=47$, orígenes $1,3$ y $K=3$. Hay tres sitios comunes y ninguna pareja de incrementos ambos positivos. Se espera salida ordinaria `CONTROL_OK` con código 0 y detección `VIOLATION:` con código 10 en el ensayo adverso.

**Comprobación de integración por el orquestador.** Tras recuperar el entorno se cotejaron los dos archivos con las copias del productor antes de añadir este apunte. La base de trabajo es `44b03c8172d06c70c504ada223ea699a385434dc`. Las cuatro ejecuciones siguientes dieron los códigos esperados, sin salida de error. Con un límite de siete segundos y 2 GiB por proceso, el máximo observado fue inferior a 0,22 s y 14 MiB residentes. Pasaron `git diff --cached --check`, la comprobación pública y la revisión estricta del programa sin recibo. No hay ejecución de Lean ni revisión matemática independiente de este paquete.

```sh
d=research/packets/filas_periodicas
python3 "$d/verificar.py"
python3 -O "$d/verificar.py"
python3 "$d/verificar.py" --self-test
python3 -O "$d/verificar.py" --self-test
git diff --check
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir "$d" --allow-no-receipt --strict-warnings
```
