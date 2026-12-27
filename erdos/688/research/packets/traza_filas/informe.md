# B-286 · Muchas direcciones en la prueba de filas y un obstáculo para la traza sexta

Codex, producción `traza_filas`, lote 155, 27 de diciembre de 2026 UTC. Base de reserva `f00aac634a89150cf40afb06fb981165d982fae4`, copia `f6f47ac20909f225f3c2eb99ec34a9f85ef79a3b`, versiones 102/13/200. Prueba escrita de autor.

**Pregunta y primer ensayo.** Busco la mejora estricta de $1/e$ por (26) o por la suma **con signo** de (28) de [B-283](../filas_recortadas/informe.md). Ensayé primero la traza después de retirar los sitios de grado extremo. La prueba de fallo exige que persista el crecimiento aunque se pueda escoger una subfamilia de masa fija, retirar sitios y poner pesos en las columnas tras ver las clases. El criterio de cierre es conseguir la separación, eliminar una exigencia del método o identificar una falsación que sobreviva a esos cambios.

**Resultados.**

1. En la matriz entre familias y sitios disjuntos basta acotar **un valor singular de índice creciente** $\lfloor n^\rho\rfloor$, para cualquier $0<\rho<1-2/e-\beta$. Pueden divergir todos los anteriores. Basta una pareja de familias de masa fija y se puede fijar la partición de sitios antes de conocer las clases, incluso usando bloques consecutivos de $\lfloor\sqrt n\rfloor$ enteros. También hay una variante periódica. El §4.4 da un ensayo sin pesos de grado con cota suficiente explícita $1/1000$. Las afirmaciones precisas están en §§2–4.
2. En la suma de séxtuplas distintas de B-283 (28), la cota $O(1)$ **es falsa**. En el ejemplo de centro común la suma es $\gg_\rho n^\rho$ para cada $0<\rho<r_0-\beta$, incluso optimizando simultáneamente todos los datos permitidos y con todos los ceros de entrada. Hay al menos ese orden de valores propios **positivos** separados de cero por (26f). El fenómeno permanece si se elimina el centro desde el principio. En ese mismo ejemplo hay una diagonal de coste acotado (§§5–7).
3. El §7 da un criterio de séxtuplas compatible con esa falsación. Comprimo cada factor a un espacio común de valores propios **positivos grandes**. Basta en ella una cota $O(n^\rho)$ con el exponente del primer resultado. Queda abierta esa cota, como la cota superior de valor singular. No he obtenido el margen incondicional del #688.

## 1. Datos comunes

Mantengo los parámetros de [B-283 §§1, 7–8](../filas_recortadas/informe.md), con
$$
 1/e<u<v<b<c<d<\alpha/2<1/2,\quad v<3/8,\qquad
 1/e<r_0<r_1<1/2 .
$$
Escribo $A,C,R$ para los primos de $(n^u,n^v],(n^c,n^d],(n^{r_0},n^{r_1}]$, con las tres franjas disjuntas. Fijo una función continua $W:[0,\infty)\to[-1,1]$, uno en $[u,v]$, cero en $[b,\infty)$, y supongo
$$
 b_0=\sup\operatorname{supp}W,\quad r_0>b_0,\quad
 \beta=\alpha-2b_0>1/4,\quad
 \theta=3v-1,\quad M=L^2 n^\theta/(\log n)^5 .
$$
Sirve cualquier $1\le L\le\log n$. Se tienen $b_0<3/8$, $\alpha>2/e+1/4$, $0<\theta<1/8$ y $1-2/e-\beta>0$.

Sea $I=[1,n]\cap\mathbb Z$, $N=\lfloor n^\alpha\rfloor$, $J=[N,n+1-N]\cap\mathbb Z$. Con una sola clase $z_p$ por primo escribo $X_p(x)=1_{x\equiv z_p\ (p)}$, $D_E=\sum_{p\in E} X_p$, $s_E=\sum_{p\in E}1/p$, $U=I\cap\{D_R=0\}$. Para funciones en $I$, $\mathbb E_I$ denota la suma dividida por $n$. Las normas de matrices y vectores son euclídeas **de conteo**, salvo mención expresa.

Pongo $e(t)=\exp(2\pi i t)$, $\widehat f(\xi)=\sum_x f(x)e(-x\xi)$,
$$
 F_N(\xi)=N^{-2}\left|\sum_{j=0}^{N-1}e(j\xi)\right|^2,\qquad
 m(\xi)=\sum_{q\le n^{b_0}} W(\log_n q)
      \sum_{\substack{0\le a<q\\(a,q)=1}}F_N(\xi-a/q).
$$
Incluyo $0/1$. $T$ multiplica por $m$ en Fourier sobre $\mathbb Z$, y tiene núcleo $K$ real, par y soportado en $|x|<N$. En efecto el núcleo de $F_N$ es $\kappa(h)=(N-|h|)_+/N^2$. Uso extensión por cero para las funciones del intervalo.

Para cada tabla de $R$ se permiten $S\subset R$, $Z\subset J$ y pesos $\omega_y\ge1$ en $U$, con inclusión no necesariamente estricta y presupuestos
$$
       s_S\ge h>0,\qquad M\sum_{x\in Z} D_S(x)\le C_0 n,\qquad
          \sum_U\omega_y\le C_0 n .                                      \tag{1}
$$
$h,C_0$ son constantes independientes de $n$ y de la tabla. También permito $U=I$ como variante. Se puede imponer $D_S\le M$ en $J\setminus Z$ aumentando el coste en $O(n)$ porque $\sum_I D_S^2=O(n)$ por parejas. Defino
$$
 F=\left(K(x-y)/\sqrt{\omega_y}\right)_{x\in J\setminus Z,\ y\in U},
 \quad B_\omega=FF^*,\quad
 H_p=F^*\operatorname{diag}(X_p-1/p)F,\qquad H_S=\sum_{p\in S}H_p.       \tag{2}
$$
Admitir vectores complejos en una matriz real no altera sus valores singulares ni los valores propios de una matriz simétrica.

### Cuentas elementales

La distancia en el círculo se denota por $\|\cdot\|_{\mathbb T}$. La serie geométrica da $F_N(\xi)\le\min(1,(2N\|\xi\|_{\mathbb T})^{-2})$. Las fracciones del símbolo están separadas por $n^{-2b_0}$. Después de la más próxima, el término en posición $j$ por distancia cuesta $O((n^{2b_0}/(Nj))^2)$. En particular $\|T\|\le 1+O(n^{-2\beta})$ por Plancherel, incluso para una sublista cualquiera. En general para $n^{O(1)}$ frecuencias separadas por $1/Q^2$ en el círculo, la matriz de sus caracteres en $l$ enteros consecutivos tiene norma al cuadrado a lo sumo $l+O(Q^2\log n)$. Basta en su Gram ordenar las distancias como antes y sumar los módulos fuera de diagonal usando la serie geométrica. La matriz adjunta cumple la misma cota.

Por Mertens, los primos de $(n^i,n^j]$ con $0<i<j$ fijos tienen masa $\log(j/i)+o(1)$ y por ello hay $\gg n^i$ de esos primos. Para recordar la prueba elemental de [B-259 §2](../espectro_farey/informe.md), el producto de los primos de $(k,2k]$ divide a $\binom{2k}k\le4^k$. Por suma diádica $\sum_{p\le x}\log p=O(x)$ y separando en $\sqrt x$ se obtiene $\pi(x)\ll x/\log x$. Las potencias $p^j\le x$ con $j\ge2$ añaden $O(\sqrt x\log x)$ a la suma de logaritmos. Contar los factores de $\lfloor x\rfloor!$ y redondear da $x\log x+O(x)=x\sum_{p^j\le x}(\log p)/p^j+O(x)$. La parte con $j\ge2$ en la última suma es acotada por convergencia absoluta. Sumación parcial por $1/\log x$ da la afirmación para la franja.

## 2. Un solo bloque entre dos familias y un índice que puede crecer

Para $P,Q\subseteq S$ disjuntos y $V,V'\subseteq J\setminus Z$ disjuntos, pongo
$$
  \mathcal B(P,Q;V,V')=
    \left(\sqrt{D_P(x)D_Q(x')} B_\omega(x,x')\right)_{x\in V,x'\in V'} .
                                                                         \tag{3}
$$
Sea $\sigma_k$ el $k$-ésimo valor singular en orden decreciente, completando con ceros. Elijo
$$
      0<\rho<1-2/e-\beta,\qquad k_n=\lfloor n^\rho\rfloor .             \tag{4}
$$
Fijo $D_0\ge 0$. Existe una sucesión de particiones $I=I^+\sqcup I^-$ que se puede elegir antes de las clases, con las siguientes propiedades. Cada partición es constante por bloques consecutivos de $\lfloor\sqrt n\rfloor$ sitios excepto el último, que puede ser más corto.

**Criterio suficiente.** Bastaría que para cada $n$ grande y cada tabla de $R$ se puedan fijar los datos de (1) y **una** pareja $P,Q$ disjunta con $s_P,s_Q\ge h'>0$ fijo, de manera que
$$
 \begin{split}
 Y&=\{x\in J\setminus Z:D_P(x)>D_0,\ D_Q(x)>D_0\},\\
 \sigma_{k_n}\big(\mathcal B(P,Q;Y\cap I^+,Y\cap I^-)\big)&=O(1).
 \end{split}                                                            \tag{5}
$$
Las familias y los datos pueden depender de la partición. No se piden cotas de los primeros $k_n-1$ valores singulares. En lugar de (5) también bastaría acotar superiormente el $k_n$-ésimo mayor valor propio de $H_S$, sin elegir $P,Q$ ni partición.

Más precisamente, el §4 demuestra que si la pérdida por sitio tiende a cero en una unión de tres franjas especificada allí, **ambos valores divergen**, uniformemente sobre las elecciones admisibles. En (5) una proporción $1-o(1)$ de las particiones por signos justos e independientes por bloque sirve a la vez para todas las tablas. La prueba da una condición determinista que cumplen las particiones utilizadas, (10). Así también serviría demostrar que en cada tabla al menos una proporción fija de las particiones admite los datos y la cota (5). No se promedia sobre las tablas. La alternativa de (2) es independiente de la partición.

**Variante periódica.** Se puede usar una partición por residuos de un solo primo cercano a la raíz en el sentido de (9), una moneda por residuo. Se aplica la misma condición de alta proporción de las particiones.

**Núcleo sin pesos.** Una forma suficiente de (5) usa $U=I,\omega=1,S=R,Z=J\cap\{D_R>M\}$. En esta forma se puede sustituir $B_\omega(x,x')$ por
$$
 (\kappa*\kappa)(x-x')\sum_{q\le n^{b_0}} W(\log_n q)^2 c_q(x-x'),
 \qquad c_q(h)=\sum_{\substack{0\le l<q\\(l,q)=1}}e(lh/q).             \tag{6}
$$
En $J$ cabe el núcleo entero. En el símbolo $m^2$ quitar los productos entre picos distintos cuesta $O(n^{-2\beta})$ en norma uniforme por la cuenta tras apartar el centro más próximo. Los cuadrados restantes dan (6). Por Plancherel, tras restringir y ponderar en (3), el coste es $O(M n^{-2\beta})=o(1)$ en norma, luego en cada valor singular por la caracterización como distancia a matrices de rango menor que el índice. La fórmula conserva el signo de cada diferencia no nula y la suma en $q$.

## 3. La familia de modulaciones y la partición previa

### 3.1. Parámetros

Para (4) elijo una franja auxiliar $A'=(n^a,n^{a'}]\cap\mathbb P$ y dos exponentes $0<\eta<\eta'$ tales que
$$
 1/e<a<a'<u,\quad 1-\alpha+2\eta>\rho,\quad
 [a+\eta,a'+\eta']\subset(0,b_0),\quad
 |W|\ge\nu>0\ \text{en ese intervalo}.                                 \tag{7}
$$
En efecto, tomando un punto de peso no nulo arbitrariamente próximo a $b_0$ por la izquierda, se puede aproximar $\eta$ a $b_0-1/e$ y después reducir las dos anchuras. $W$ tiene signo constante allí. Se cumple $\eta'<3/8-1/e<0{,}008$ y $b_0+d+\eta'<\alpha$ pues $d<\alpha/2$ y $\alpha/2-b_0>1/8$. Para exigir que $A'$ sea parte de $A$ basta cambiar $1/e$ por $u$ en la cota de (4) y tomar $u<a<a'<v$. En ese caso se usa $a'$ lo bastante próximo a $u$ para dejar un margen positivo en (7).

Usaré las frecuencias distintas
$$
 \Lambda(\eta,\eta')=
 \left\{\frac lt+\frac jn:\ n^\eta<t\le n^{\eta'},\ t\ \text{primo},  1\le l<t,\quad 0\le j\le n/(4N),\quad l,j\in\mathbb Z\right\}.        \tag{8}
$$
La separación entre las fracciones base es $\ge n^{-2\eta'}$ y $2\eta'<\alpha$. Por la masa de los primos,
$m_\Lambda=|\Lambda|\gg n^{1-\alpha+2\eta}$. Además, la matriz de caracteres $n^{-1/2}e(\lambda x)$ sobre $I$ tiene norma acotada. Dentro de cada fracción base hay ortogonalidad exacta. Las sumas de módulos fuera de la fracción base, por fila del Gram normalizado, son $O((1+n/N)n^{2\eta'}\log n/n)=o(1)$ por la separación y el orden de las distancias. Este argumento de norma sirve también para (8) con otros exponentes $0<\eta<\eta'<b_0$.

Elijo $\sigma,\ell,\epsilon$ fijos de modo que
$$
 3a'-1<\sigma<\min(\theta,1/2-a'),\qquad
 a'+\sigma<\ell<1/2,\qquad 0<\epsilon<\min(\ell-\sigma-a',\beta).
                                                                         \tag{9}
$$
Es posible por $a'<v<3/8$. Para la partición periódica fijo cualquier primo $n^\ell<q\le n^{1/2}$, que existe para $n$ grande.

### 3.2. Una condición uniforme sobre los signos

Para todas las tablas de $A'$ escribo $D'=D_{A'}$, $s'=s_{A'}$ y defino
$$
 g=1_{D'\ge2}\min(D'/s',n^\sigma),\qquad
 v_\lambda(x)=n^{-1/2}g(x)e(\lambda x)1_I(x).
$$
Se tiene $\|v_\lambda\|^2\ll1$ contando parejas y simples. La condición para los signos $\varepsilon:I\to\{1,-1\}$ que determinan $I^+,I^-$ es
$$
 \boxed{\quad
   \|T^*(\varepsilon v_\lambda)\|_{\ell^2(\mathbb Z)}^2\le n^{-\epsilon}
   \quad\text{para todas las tablas de } A' \text{ y todo }\lambda\in\Lambda .
       \quad}                                                           \tag{10}
$$
Solo intervienen parámetros fijados antes de conocer las clases. Para eliminar toda elección aleatoria puede usarse la primera partición del tipo considerado que cumpla (10) en un orden prefijado. No se afirma que la búsqueda sea eficiente.

**Existencia.** Llamo $B$ a una pieza de la partición inicial, bloque de longitud a lo sumo $\lfloor\sqrt n\rfloor$ o una clase de $q$ en la variante periódica. Para el bloque, la cota de Gram del §1 integrada contra $F_N$ da
$$
   \|T^*1_B\|^2_{2\to2}
    \ll (\sqrt n+n^{2b_0}\log n)/N\ll n^{-\beta}\log n .
$$
Aquí $1_B$ como operador significa multiplicar por el indicador. En efecto $|m|^2$ está acotado por una constante veces la suma de todos los $F_N$ trasladados. Para cada traslación común adicional de la lista de fracciones se usa la cota de análisis sobre el soporte $B$ y $\int F_N=1/N$.

Para un primo $q>n^{b_0}$ se tiene en toda clase
$$
    \|1_{x\equiv z\ (q)}T\|^2_{2\to2}\ll 1/q+n^{-\beta}.               \tag{11}
$$
Para verlo, la expansión del indicador y Plancherel, tomando módulos y usando $2|uv|\le |u|^2+|v|^2$ en los dos valores de la transformada de la entrada, dan la cota
$\sup_\xi |m(\xi)|q^{-1}\sum_{j=0}^{q-1}|m(\xi+j/q)|$.
Al multiplicar los centros por $q$ se permutan los numeradores de cada denominador. Las $q$ réplicas a paso uno en el círculo de longitud $q$ conservan separación $\ge n^{-2b_0}$. Ordenar por distancia y sumar $\min(1,(q n^{2b_0}/(Nj))^2)$ desde el segundo punto da $O(1+q n^{2b_0}/N)$. La misma prueba vale para toda sublista de denominadores coprimos con el primo, aun si el primo es menor que $n^{b_0}$. En la variante periódica aplico (11) por adjunción.

En ambos casos
$$
 \sum_B\|T^*(1_B v_\lambda)\|^2\ll n^{-\beta}\log n,\qquad
 \max_B\|1_B v_\lambda\|^2\ll n^{\sigma-\ell}.
$$
Para la segunda cota uso $g^2\le n^\sigma D'/s'$. En el bloque $\sum_B D'$ entendido como suma en sus sitios vale $O(\sqrt n\,s'+n^{a'})$. En una clase módulo $q$ vale $O(ns'/q+n^{a'})$ por el teorema chino de los restos. Ambos costes son $O(n^{1-\ell})$.

Pongo $z_B=T^*(1_Bv_\lambda)$ y veo el espacio complejo como real, con la misma norma. La matriz de columnas $z_B$ tiene norma al cuadrado $\le R_*=C_1 n^{\sigma-\ell}$ por la ortogonalidad de las entradas de soportes disjuntos y la norma de $T$. Para signos independientes justos, la probabilidad de superar $n^{-\epsilon}$ en (10) es
$$
               \le \exp(-c_1 n^{\ell-\sigma-\epsilon}).
$$
En detalle, para $Z_* =\sum_B\varepsilon_B z_B$ y $s=1/(4R_*)$, la identidad
$\exp(s\|Z_*\|^2)=\mathbb E_\xi\exp(\sqrt{2s}\langle\xi,Z_*\rangle)$
usa una normal estándar real en el espacio generado por las columnas. Al promediar en los signos y usar $\cosh y\le\exp(y^2/2)$ se obtiene como cota $\prod_i(1-2s\lambda_i)^{-1/2}$, con $\lambda_i$ los valores propios del producto de la matriz de columnas por su traspuesta. La integral sale de completar cuadrados en cada coordenada normal. Como $\lambda_i\le R_*$, el logaritmo del producto es $\le 2s\sum_i\lambda_i\ll s n^{-\beta}\log n$. Markov y (9) dan la cota anunciada. El número de tablas de $A'$ es $\le\exp(O(n^{a'}\log n))$ y el número de frecuencias es polinómico. Por (9) la unión de todos los fallos tiene probabilidad $o(1)$. Así se prueba (10) para una proporción $1-o(1)$ de las particiones, sin hipótesis de pérdida.

## 4. Prueba del criterio del §2

### 4.1. El mismo conjunto de sitios para todas las ondas

Supongo una sucesión de elecciones en $A'\cup C\cup R$ con
$$
 D=D'+D_C+D_R,\qquad H=I\cap\{D\ge2\},\qquad
                   w=\mathbb E_I(D-1)_+\longrightarrow0.
$$
Se tiene $|H|\le nw$ y $\sum_H D\le2nw$. Para subfamilias cualesquiera $E,E'$ de la unión, incluso superpuestas,
$$
        \mathbb E_I1_H D_E D_{E'}=s_E s_{E'}+o(1).                      \tag{12}
$$
La diagonal real en $H$ cuesta $\le 2w$ y la de la suma de masas $O(n^{-a})$. Toda pareja de primos distintos se cuenta en $H$, con error $\le1/n$ por el teorema chino. Se pueden sumar los errores porque $2\max(d,r_1)<1$. La misma prueba admite coeficientes reales uniformemente acotados por primo en los dos grados y sus masas. En particular para cualesquiera familias de masas separadas de cero, en $H$ sus grados divididos por sus masas distan $o(1)$ en norma dos con divisor $n$, por desarrollo del cuadrado. Es uniforme en la elección de las familias.

En la franja $A'$ se tiene
$$
  \mathbb E_I(D')^3\ll1+n^{3a'-1},\qquad
          \mathbb E_I|g-1_HD'/s'|^2=o(1),\qquad
          \mathbb E_I g^2=1+o(1).                                      \tag{13}
$$
En efecto, cada terna de primos distintos de $A'$ concurre a lo sumo en un sitio por $3a>1$. Las repeticiones se pagan contando simples y parejas. Recortar el cuadrado a partir del nivel $s'n^\sigma$ de $D'$ cuesta $O(n^{3a'-1-\sigma})$ por la primera cota. Quitar el grado uno dentro de $H$ cuesta $O(w)$. Termina (12).

Para cualquier $k>D_0$ fijo pongo
$$
 X=\{x\in J\setminus Z:D_P(x)\ge k,\ D_Q(x)\ge k\}.
$$
Entonces $\mathbb E_I g^2 1_{I\setminus X}=o(1)$. En los bordes se cuentan parejas de $A'$ y simples, con coste $O(N/n+n^{2a'-1})$. En $H\cap\{D_P<k\}$ se usa la comparación de $g$ con $D_P/s_P$ y el coste $O(k^2w/(h')^2)$ de ese segundo grado en el conjunto. Igual para $Q$. Para $Z$ importa que el presupuesto de (1) cuente **incidencias**. Incluso si $Z$ incluye todos los ceros de $D_S$,
$$
 \mathbb E_I 1_Z g^2
  \le \mathbb E_I 1_Z gD_S/s_S + o(1)
  \le C_0 n^\sigma/(h M)+o(1)=o(1).                                    \tag{14}
$$
Uso (12)–(13) y Cauchy, y después $\sigma<\theta$. Para la conclusión solo sobre $H_S$, se puede dividir $S$ en dos partes de masa $\ge h/3$ para $n$ grande, pues cada salto es $o(1)$.

### 4.2. Entrada y salida

Sea $a_n^*=\min(s',s_C)$ y sea
$$
 f=1_{I\setminus H}a_n^*(D'/s'-D_C/s_C).
$$
Es la entrada aritmética de [B-279 §7](../operador_suave/informe.md) con $A'$ en lugar de $A$. Cumple $|f|\le1_U$. Para $\lambda=l/t+j/n$ de (8), escribo $w_{p,t}=W(\log_n(pt))$. Afirmo que, uniformemente en todas las modulaciones,
$$
 T(e(\lambda\,\cdot)f)(x)=
   e(\lambda x) F_N(j/n)\frac{a_n^*}{s'}
       \sum_{p\in A'}w_{p,t}(X_p(x)-1/p)+e_\lambda(x),\quad x\in J,
 \qquad \frac1n\sum_J|e_\lambda|^2=o(1).                               \tag{15}
$$
Por (12) se puede reponer $H$ con coste cuadrático $o(1)$ aun después de aplicar $T$. En $J$ cabe el núcleo entero. En la diferencia de grados sin recorte se cancela la frecuencia cero. La suma de $l/t$ y un armónico no nulo de $p\in A'\cup C$ tiene denominador reducido $tp$. Si $p\in A'$ este es un centro del símbolo por (7), con contribución $w_{p,t}F_N(j/n)$ y los demás centros cuestan $O(n^{-2\beta})$. Para $p\in C$ el denominador excede $n^{b_0}$ y la fracción está separada de cada centro por $n^{-b_0-d-\eta'}$. El desplazamiento $j/n\le1/(4N)$ deja al menos la mitad de esa distancia. El centro más próximo y toda la cola cuestan $o(1)$ por $b_0+d+\eta'<\alpha$. Las frecuencias de la entrada, tras la misma traslación, conservan separación $\ge n^{-2d}$ y sus coeficientes tienen suma de cuadrados $O(1)$. La cota de Gram del §1 concluye (15).

Defino $u_\lambda(y)=n^{-1/2}\sqrt{\omega_y}\,e(\lambda y)f(y)$ en $U$, y $F_X$ como las filas de $F$ en $X$. Por (1), $\|u_\lambda\|\le\sqrt{C_0}$. Si $v^X_\lambda$ denota la restricción de $v_\lambda$ a $X$, entonces
$$
 \left|\langle v^X_\lambda,F_Xu_\lambda\rangle\right|
   = F_N(j/n)\frac{a_n^*}{s'}\left|\sum_{p\in A'}w_{p,t}/p\right|+o(1)
   \gg 1 .                                                             \tag{16}
$$
Para la igualdad retiro la restricción a $X$ en la media contra $g$ de la parte principal de (15), por Cauchy y (13)–(14), incluyendo los bordes. El grado ponderado tiene media de cuadrados acotada al estar mayorado en módulo por $D'$. La constante cuesta $o(1)$ por $\mathbb E_I g\ll\sqrt w$. Queda (12) con pesos usando $g=1_HD'/s'+o(1)$ en la norma indicada. Para la última cota, $F_N(j/n)\ge 4/\pi^2$ por la fórmula de senos y $0\le j/n\le 1/(4N)$. Todos los $w_{p,t}$ tienen el mismo signo y módulo $\ge\nu$.

### 4.3. Muchas direcciones en el bloque y en la matriz centrada

La matriz de columnas $v_\lambda$ tiene norma acotada uniformemente. Lo demuestro antes de restringir las filas. Por $0\le g\le D'/s'$ basta trabajar con $D'$ en lugar de $g$. En la matriz de Gram la diagonal es $O(1)$. En una entrada de fuera de diagonal aparece $\mathbb E_I(D')^2 e((\lambda-\lambda')x)$. Cada sumando de $(D')^2$ es una progresión de paso $m=p$ o $pq$ para $p,q\in A'$. Si las fracciones base son distintas, el paso es coprimo con el denominador de su diferencia, que está entre 2 y $n^{2\eta'}$. La perturbación por $(j-j')m/n$ cuesta $O(n^{2a'-\alpha})=o(n^{-2\eta'})$. La suma geométrica sobre la progresión sin dividir cuesta $O(n^{2\eta'})$. Con la misma base y $j\ne j'$, los $n$ enteros completos suman cero en esa frecuencia. La progresión difiere de $1/m$ veces la suma completa en $O(1+|j-j'|)$ por sumación parcial y discrepancia de conteo $\le1$ en cada prefijo. Contando todas las progresiones, la suma de los módulos fuera de diagonal por fila es
$$
 \ll n^{1-\alpha+2\eta'} n^{2a'-1}(n^{2\eta'}+n^{1-\alpha})=o(1).
$$
Basta $a'<3/8,\eta'<0{,}008,\alpha>0{,}985$. Esto da la cota de norma. La conservan las restricciones de filas de esa matriz.

Pongo $X^\pm=X\cap I^\pm$, $B_X=F_X F_X^*$ y $C_{+-}=(B_X)_{X^+,X^-}$. De (16) se obtiene $\|F_X^*v_\lambda^X\|\gg1$ por dualidad. Por otro lado (10) y la energía $o(1)$ fuera de $X$ dan $\|F_X^*(\varepsilon v_\lambda^X)\|=o(1)$, pues quitar coordenadas de entrada o dividirlas por $\sqrt{\omega_y}$ no aumenta la norma. Si $v_\lambda^\pm$ son las dos restricciones, restar cuadrados da
$$
 4\Re\langle v_\lambda^+,C_{+-}v_\lambda^-\rangle
    =\|F_X^*v_\lambda^X\|^2-\|F_X^*(\varepsilon v_\lambda^X)\|^2\gg1.    \tag{17}
$$
La constante inferior puede tomarse independiente del umbral fijo $k$, aunque el comienzo en $n$ sí dependa de él.

Con $V^\pm$ las matrices de esas columnas, sumo (17). Por la cota de norma ya probada,
$$
 m_\Lambda\ll\Re\operatorname{tr}((V^+)^*C_{+-}V^-)
                     \ll\sum_{j=1}^{m_\Lambda}\sigma_j(C_{+-}).
$$
La traza en módulo está acotada por la suma de los valores singulares, como se ve en una descomposición singular. Multiplicar a ambos lados altera cada valor singular a lo sumo por el producto de las normas de los multiplicadores, aplicando la aproximación por matrices de rango menor que el índice. Como $\|C_{+-}\|\le\|T\|^2\le2$ eventualmente, hay $\gg m_\Lambda$ valores singulares $\gg1$, con constantes independientes de $k$. En (3), al restringir a $X^+,X^-$ se multiplica por dos diagonales con mínimos $\ge\sqrt k$. Aplicar la desigualdad anterior a las diagonales inversas da $\gg m_\Lambda$ valores singulares $\gg k$. Ampliar de nuevo a $Y\cap I^+,Y\cap I^-$ no los disminuye.

Igualmente $B_X$ domina en valores singulares a su submatriz $C_{+-}$ y sus valores propios no nulos son los de $F_X^* F_X$. Se tiene
$$
                H_S\succeq k F_X^*F_X-s_S\|T\|^2\operatorname{Id}.
$$
Por el principio de mínimo y máximo, $H_S$ tiene $\gg m_\Lambda$ valores propios $\ge c_2 k-O(1)$ con $c_2>0$ independiente de $k$. En ambos problemas $m_\Lambda/n^\rho\to\infty$ por (7)–(8). Como $k$ se fija arbitrariamente grande antes de pasar al límite, quedan probadas las dos divergencias. La partición en este argumento se rige únicamente por (10).

### 4.4. Un ensayo sin ningún peso de grado y con constante explícita

Hay una variante que evita medir el grado más allá de un umbral fijo. Tomo $U=I,\omega=1$ y escribo $B_0(x-x')$ para (6). Sirven $S=R$ y $Z=\varnothing$, o el recorte de (6). Con las particiones del §2 y sus hipótesis de pérdida pequeña, para $Y$ de (5),
$$
 \liminf_{n\to\infty}
 \sigma_{k_n}\left(\big(B_0(x-x')\big)_{x\in Y\cap I^+,\ x'\in Y\cap I^-}\right)
 \ \ge\ \frac{\nu^2}{2(1/s'_0+1/s_{C,0})},\qquad
    s'_0=\log(a'/a),\qquad s_{C,0}=\log(d/c).                           \tag{17a}
$$
También se permiten los demás $S,Z$ de (1) sin exigir un máximo del grado fuera de $Z$. El error al sustituir $B_\omega$ por (6) es ahora $O(n^{-2\beta})$ al faltar los factores de grado.

Restrinjo las modulaciones de (8) a $0\le j\le n/(4N\log n)$. Siguen siendo $m'\gg n^{1-\alpha+2\eta}/\log n$ ondas, con $k_n=o(m')$, y ahora $F_N(j/n)=1+o(1)$ por la fórmula de senos. Al contar simples y parejas en $I$, cancelando el término de masas en la diferencia de los dos grados, se obtiene
$$
     \|u_\lambda\|^2=(a_n^*)^2(1/s'+1/s_C)+o(1)
$$
por (12), que justifica quitar $H$ de esa diferencia. Por ello (16) da
$\|F_X^*v_\lambda^X\|^2\ge\nu^2/(1/s'_0+1/s_{C,0})-o(1)$. El término con los signos en (17) sigue siendo $o(1)$. Sumo (17) y separo en $C_{+-}$ los primeros $k_n-1$ términos de su descomposición singular. Juntos contribuyen $O(k_n)=o(m')$ a la traza por las normas acotadas de $C_{+-}$ y $V^\pm$. En el resto, de norma $\sigma_{k_n}(C_{+-})$, la traza en módulo está acotada por
$$
 \sigma_{k_n}(C_{+-})\sum_\lambda\|v_\lambda^+\|\|v_\lambda^-\|
   \le \tfrac12\sigma_{k_n}(C_{+-})\sum_\lambda\|v_\lambda\|^2
   = \tfrac12\sigma_{k_n}(C_{+-})m'(1+o(1)).
$$
Por el factor cuatro de (17) y la ampliación a $Y$ queda (17a). Una cota superior uniforme estrictamente menor que el miembro derecho también bastaría para la mejora del #688. Aquí la amplitud de la constante importa. La variante (5) admite cualquier constante fija.

Para un ensayo numérico concreto de (17a) mantengo las franjas principales de B-283 (23) y tomo
$$
 (a,a',\eta,\eta',\sigma,\ell,\epsilon,\rho)=
 (0{,}3682,0{,}3692,0{,}0006,0{,}0008,0{,}1085,0{,}49,0{,}005,0{,}003).
$$
Esta vez $A'\subset A$ y $\nu=1$ porque $[a+\eta,a'+\eta']\subset[u,v]$. Se cumple $1-\alpha+2\eta=0{,}0032>\rho$. Por integración de $1/t$, $s'_0>(a'-a)/a'$ y $s_{C,0}>(d-c)/d$. El miembro derecho de (17a) supera $5/4082>1/1000$ por esas dos cotas racionales. Bastaría así elegir dos franjas disjuntas de $R$ de longitud positiva y un $D_0$ fijo que permitan acotar por $1/1000$ el valor singular de índice $\lfloor n^{0{,}003}\rfloor$ en toda tabla de $R$. Las diferencias en esa matriz son todas no nulas.

### 4.5. Consecuencia para el corte

Si se verifica una de las cotas suficientes, no hay sucesión de elecciones con $w\to0$. El límite inferior del mínimo de $w$ sobre $A'\cup C\cup R$ es por tanto positivo. Tomo $\delta>0$ estrictamente menor. En el corte $c_*=\exp(-1-\delta)$ todos los primos de esas tres franjas están disponibles eventualmente. Por la suma de recíprocos y $\pi(n)=o(n)$, con un redondeo por primo, hay a lo sumo $(1+\delta+o(1))n$ incidencias usando una clase por cada $n^{c_*}<p\le n$. El exceso no disminuye al añadir clases. Restarlo deja menos de $n$ sitios cubiertos. Subir el corte solo quita opciones y resulta $\limsup\varepsilon_n\le c_*<1/e$. La deducción es condicional. No se ha demostrado la cota superior requerida en (5) ni en (17a) para todas las tablas.

## 5. El centro común refuta la cota de traza aun con los presupuestos

**Teorema.** Tomo $x_0=\lfloor n/2\rfloor$ y $z_r=x_0\bmod r$ para cada $r\in R$. Para cada
$$
                        0<\rho<r_0-\beta                                \tag{18}
$$
y para **toda** elección de $S,Z,\omega$ que satisfaga (1), $H_S$ tiene $\gg_\rho n^\rho$ valores propios de módulo $\gg_\rho1$. Las constantes pueden depender de $h,C_0$, las franjas y el perfil fijo. Sirve tanto el conjunto de columnas $U$ con todos los ceros como la variante sin restricciones. No se exige $D_S\le M$ fuera de $Z$, y se admite esa condición. En consecuencia crece al menos como $n^\rho$ la traza de toda potencia par positiva fija. En §7 se recupera el crecimiento de la suma de séxtuplas distintas.

En cambio, fuera de $x_0$ el grado de $R$ es $\le2$ por $3r_0>1$. Basta tomar $S=R$, $Z=\{x_0\}$, $\omega_y=1$ para acotar $F^*\operatorname{diag}(D_R)F$ por $2\|T\|^2\operatorname{Id}$ y tener una diagonal de coste $O(n)$ en B-283 (3). El coste $M|R|$ es $o(n)$ por $r_1+\theta<1$. Esto controla también la norma de (3) en esta elección, por restricción a filas ponderadas por grados menores o iguales. Se puede tomar $D_0=2$ para que (5) ni siquiera tenga sitios. La pérdida de $R$ por sitio tiende a $(\log(r_1/r_0))^2/2>0$. En efecto fuera del centro el exceso es $\binom{D_R}2$, y el término del centro en las parejas es $O(n^{2r_1-1})$. Así la falsación de traza no alcanza la variante que solo exige un argumento bajo pérdida sublineal.

### 5.1. Una sonda en los ceros de entrada

Para el resto del §5 y el §6 cambio los exponentes auxiliares. Tomo
$$
 \frac{1-r_0}2<i<i'<\frac13,\quad B=(n^i,n^{i'}]\cap\mathbb P,\quad
 Y_p(x)=1_{p\mid x-x_0},\quad D_B=\sum_{p\in B}Y_p,\quad
 f(x)=1_{I\setminus\{x_0\}}(x)D_B(x)(D_B(x)-1).                         \tag{19}
$$
Aquí $B$ solo construye una señal de ensayo para (2). Los primos de $B$ están por debajo del corte del problema. No se agregan a ninguna cobertura. Se cumple $0\le f\le6$ porque $4i>1$, y $f$ se anula en todas las clases de $R$ porque $2i+r_0>1$. Es crucial excluir el centro en (19).

Empleo dos familias de (8), llamadas baja y alta por el tamaño de $t$. En ambas $0<\eta<\eta'<b_0$ y pongo $d_*=b_0-\eta$. Elijo los intervalos de tal modo que
$$
 \begin{split}
 &1-\alpha+2\eta>\rho,\qquad d_*<2i,\qquad
                    2d_*+4i'+1-3\alpha<0\quad\text{en ambas},\\
 &|W|\ge\nu>0\quad\text{en }[i+\eta,i'+\eta']\ \text{en la baja},\\
 &d_*<i,\qquad |W|\ge\nu>0\quad\text{en }[\eta,\eta']\ \text{en la alta}.
 \end{split}                                                            \tag{20}
$$
Para conseguirlo, acerco $i,i'$ por arriba a $i_0=(1-r_0)/2$, elijo un punto de peso no nulo tan cerca de $b_0$ como haga falta y ajusto las anchuras por continuidad. Los límites de $\eta$ son $b_0-i_0$ y $b_0$. En la primera elección $1-\alpha+2\eta$ se acerca a $r_0-\beta$ y $2d_*+4i'+1-3\alpha$ se acerca a $4-3(r_0+\alpha)<0$, pues $r_0+\alpha>3/e+1/4>4/3$. En la segunda los dos márgenes mejoran. Pido además $\eta'<i$ en la baja y $\eta>i'$ en la alta, pues $b_0<2i_0$ y $b_0>i_0$. Así no se usa un primo de $B$ como $t$.

Escribo $s=s_B$, $s_2=s^2-\sum_{p\in B}p^{-2}$ y
$$
 \begin{split}
 b_{p,t}&=2(s-1/p)W(\log_n(pt)),\\
 c_t&=W(\log_n t)s_2-\sum_{p\in B} b_{p,t}/p,\qquad
 g_t(x)=c_t+\sum_{p\in B} b_{p,t}Y_p(x).
 \end{split}                                                            \tag{21}
$$
En la alta $b_{p,t}=0$ y $|c_t|$ está separado de cero. En la baja los $b_{p,t}$ tienen el mismo signo y módulo separado de cero. En ambas $|g_t(x)|$ está acotado fuera de $x_0$.

**Proyección de la sonda.** Para cada una de las dos familias, salvo $o(m_\Lambda)$ frecuencias,
$$
  \frac1n\sum_{x\in J}
    \left|T(e(\lambda\,\cdot)f)(x)-e(\lambda x) F_N(j/n)\,g_t(x)\right|^2
       =o(1).                                                           \tag{22}
$$
Los errores son uniformes tras el descarte. Demuestro la afirmación para todos los perfiles continuos permitidos. En particular no se eligen fases según $S,Z$ o las diagonales.

### 5.2. Restar la modulación y conservar los denominadores pequeños

Fijo $t,l$ y resto $l/t$ en frecuencia. Es decir, sobre la entrada $f_j(x)=e(jx/n) f(x)$ actúa el multiplicador $m(\xi+l/t)$. Para los términos de denominador $q$ no divisible por $t$ llamo $m_0$ a la suma original. Por la cuenta de réplicas en (11) y la cota de norma uniforme,
$$
 \frac1{t-1}\sum_{l=1}^{t-1}|m_0(\xi+l/t)|^2
                           \ll 1/t+n^{-\beta}.
$$
Luego por Plancherel esta parte cuesta $o(1)$ en suma de cuadrados con divisor $n$ y en media dentro de (8), pues $\|f_j\|^2\le36n$.

Para $q=td$, un numerador reducido $a$ da $(a-ld)/(td)$. Es coprimo con $d$ en el numerador. Si $t\mid d$, la fracción conserva el denominador $td$. Si $t\nmid d$, los puntos en que se cancela $t$ son exactamente una copia de **todos** los centros de denominador $d$, pues un numerador $a'\bmod d$ reducido se levanta a $ta'+ld\bmod td$. Los puntos restantes conservan denominador $td$. En particular la parte baja resultante es
$$
  m^{\rm baja}_t(\xi)=
  \sum_{\substack{d\le n^{b_0}/t\\t\nmid d}}
      W(\log_n(td))\sum_{\substack{0\le a'<d\\(a',d)=1}} F_N(\xi-a'/d).
                                                                         \tag{23}
$$
Incluye $d=1$. Las demás imágenes de los múltiplos de $t$ son una sublista de fracciones de denominador $\le n^{b_0}$ divisible por $t$. Su símbolo en módulo está dominado por la suma $M_t$ de los picos de esa lista completa con peso uno. Se tiene $\sum_t M_t^2\ll1$ puntualmente. En efecto $M_t\ll1$, cada denominador admite a lo sumo $b_0/\eta$ de estos factores, y la lista total tiene suma acotada. El peso relativo de cada $t$ en (8) es $(t-1)/\sum_{t'}(t'-1)=o(1)$ uniformemente, ya que el denominador es $\gg n^{2\eta''}$ para cualquier $\eta<\eta''<\eta'$ por Mertens, y puedo tomar $2\eta''>\eta'$. Para cada $j$ la transformada de $f_j$ es la misma al variar $t,l$. Así esta parte también cuesta $o(1)$ en la media cuadrática. Los dos descartes admiten una excepción de $o(m_\Lambda)$ ondas con error $o(1)$ uniforme en las demás por Markov.

### 5.3. Identificar la parte baja sin una hipótesis de distribución de primos

Para $\gamma=a'/d$ en (23) defino
$$
     A_\gamma=e(-x_0\gamma)
       \sum_{\substack{p,q\in B,\ p\ne q\\ d\mid pq}}\frac1{pq}.
$$
La suma es ordenada. Uniformemente en $d\le n^{d_*}$ y $\delta$ en el círculo,
$$
  \left|\widehat f_j(\gamma+\delta)
        - A_\gamma\,\widehat {1_I}(\delta-j/n)\right|
    \ll n^{2i'}\log(2n)(1+n\|\delta-j/n\|_{\mathbb T}).                  \tag{24}
$$
En efecto, cada producto $m'=pq$ aparece dos veces. Sobre la progresión $x\equiv x_0\bmod m'$ omito el propio centro. Si $d\mid m'$, el carácter de $\gamma$ es constante y la discrepancia en cada prefijo respecto de la densidad $1/m'$ es a lo sumo dos. Si $d\nmid m'$, los prefijos de la suma del carácter tienen módulo $O(1/\|a'm'/d\|_{\mathbb T})$ por la serie geométrica, aun quitando el centro. Cada residuo no nulo de $a'm'\bmod d$ aparece a lo sumo $2(1+n^{2i'}/d)$ veces por factorización única y por $(a',d)=1$. Sumar esos recíprocos cuesta $O((d+n^{2i'})\log(2d))=O(n^{2i'}\log(2n))$ por $d_*<2i$. El paso de los prefijos al carácter adicional de $\delta-j/n$ se hace por sumación parcial, con el factor final de (24).

Para sumar el error conservando el ahorro de norma dos, uso
$$
 \sup_\xi\sum_{\gamma}\sqrt{F_N(\xi-\gamma)}
    \ll 1+n^{2d_*}\log n/N\ll1,\quad
 \int_{\mathbb T} F_N(\delta)^{3/2}(1+n\|\delta-j/n\|_{\mathbb T})^2\,d\delta
                    \ll n^2\log(2n)/N^3 .
$$
La primera cota es la de centros separados. En la segunda se parte en $\|\delta\|_{\mathbb T}\le 1/N$ y su complemento, usando $j\le n/(4N)$. La integral restante se acota por una constante veces $n^2N^{-3}\int_{1/N}^{1/2} x^{-1}\,dx$. En el cuadrado de la suma de errores de (23) aplico Cauchy con primer peso $\sqrt{F_N}$ y segundo peso $F_N^{3/2}$. Plancherel y (24), contando $O(n^{2d_*})$ centros, dan un error cuadrático con divisor $n$ de tamaño
$$
         O\big(n^{2d_*+4i'+1-3\alpha}(\log n)^3\big)=o(1).
$$
Para el término principal, la transformada inversa de
$F_N(\xi-\gamma)\widehat{1_I}(\xi-\gamma-j/n)$ en $x\in J$ es
$e((\gamma+j/n)x) F_N(j/n)$ por el soporte de $\kappa$. Como $d\mid pq$ y $d_*<2i$, solo aparecen $1,p,q$. Para $d=p$ se suma $c_p(x-x_0)=pY_p(x)-1$. El peso está en (23) si es no nulo, y $t\notin B$. Sumando y reponiendo $e(lx/t)$ se obtiene exactamente (21)–(22).

## 6. Por qué las retiradas y los pesos no anulan la obstrucción

Fijo cualquier $S,Z,\omega$ de (1) y retiro provisionalmente $x_0$ además de $Z$. Denoto $H_S$ sin esa fila por $H^-$. Tiene norma $\le 2\|T\|^2$ eventualmente, pues $0\le D_S\le2$ fuera del centro y $s_S\le1$.

### 6.1. Dos signos posibles y una sola elección de $Z$

En $J_0=J\setminus\{x_0\}$, uniformemente en las familias y en $t$,
$$
  \frac1n\sum_{x\in J_0}(D_S(x)-s_S)\,g_t(x)^2
     =-s_S\sum_{\substack{p,q\in B\\p\ne q}}\frac{b_{p,t}b_{q,t}}{pq}+o(1).
                                                                         \tag{25}
$$
La media del término constante contra $D_S-s_S$ es $o(1)$. Lo mismo vale para los términos lineales en $Y_p$, incluidos los cuadrados $Y_p^2=Y_p$. En efecto cada par $p,r$ con $p\in B,r\in S$ se cuenta con $O(1)$ de error en $J_0$, incluso tras apartar el centro, y $i'+r_1<1$. Los términos $Y_pY_q$ con $p\ne q$ tienen media $1/(pq)$ salvo el factor $|J|/n=1-o(1)$ y el coste $O(1/n)$ por pareja. Su producto con $D_S$ es idénticamente cero en $J_0$ por (19). Los coeficientes están uniformemente acotados y $2i'<1$. Esto da (25).

Para la familia baja el miembro derecho de (25) es $\le-c_3<0$ para $n$ grande, con $c_3$ independiente de los datos admisibles. En efecto $s_S\ge h$ y los $b_{p,t}$ tienen el mismo signo y módulo separado de cero, mientras que $s_2$ tiene límite positivo. Para la alta la media es $o(1)$ y $g_t^2$ es constante $\gg1$.

Al quitar $Z$ de $J_0$, los sitios con $D_S\ge1$ alteran cualquiera de las dos medias en $O(1/M)$ por (1) y la cota de $g_t$ fuera del centro. Para los ceros de $D_S$ el coste de (1) no dice nada. Pongo $z=|Z\cap J_0\cap\{D_S=0\}|/n$. Retirarlos aumenta la media baja a lo sumo en $C_2 z$ y la alta al menos en $c_4 z$ con $c_4>0$. Si $z\le c_3/(2C_2)$ se conserva una media negativa separada de cero en la baja. En el caso restante la media alta es positiva separada de cero. Se obtiene una familia entera con signo común de la forma y margen fijo. La familia puede depender de $Z$.

### 6.2. Pasar de las formas a los valores propios

Para las modulaciones conservadas de esa familia en (22), tomo
$$
   u_\lambda(y)= n^{-1/2}\sqrt{\omega_y}\,
              1_{\omega_y\le K_0}\,f(y)e(\lambda y),\qquad y\in U .
$$
El parámetro $K_0$ es una constante grande. Al aplicarle $F$, la exclusión de los pesos mayores cuesta $O(\sqrt{C_0/K_0})$ en norma por $|f|\le6$, (1) y Plancherel. El soporte real de $f$ está en $U$. Por (22), $F_N(j/n)\ge4/\pi^2$ y (25) con la dicotomía anterior, para $K_0$ fijo suficiente existe un mismo signo $\tau\in\{1,-1\}$ tal que
$$
               \langle u_\lambda,\tau H^-u_\lambda\rangle\ge c_5>0
                    \quad\text{en todas las ondas conservadas}.         \tag{26}
$$
Al pasar al cuadrado solo se multiplica el error de norma por una constante, pues los grados fuera de $x_0$ y las normas de los perfiles con divisor $\sqrt n$ están acotados.

La matriz $V$ de columnas $u_\lambda$ tiene norma acotada por la cuenta de caracteres de (8), usando el factor puntual común acotado por $6\sqrt{K_0}$. Si quedan $m'$ ondas, $V^*(\tau H^-)V$ tiene traza $\ge c_5 m'$ y norma $O(1)$. Al menos $c_6 m'$ valores propios son $\ge c_5/2$ para algún $c_6>0$. En el subespacio que generan, $V$ es inyectiva y la forma de $\tau H^-$ en la imagen es al menos $c_5/(2\|V\|^2)$ por la norma al cuadrado del vector de la imagen. Si el centro no estaba retirado, intersecto esa imagen con el núcleo de la fila de $F$ en $x_0$, perdiendo a lo sumo una dimensión. En el subespacio obtenido coinciden las formas de $H^-$ y $H_S$. Como $m'=(1-o(1))m_\Lambda\gg n^{1-\alpha+2\eta}$ y se cumple (20), el principio de mínimo y máximo prueba el teorema del §5. No se usó ninguna cota de la magnitud de la contribución del centro.

### 6.3. Refuerzo a muchos valores propios positivos

Se puede imponer $\tau=+1$ en la conclusión espectral de §6.2 para **cada** elección de $S,Z,\omega$ de (1), con una sonda distinta. Esto descarta también usar la traza de la sexta potencia de la parte positiva de $H_S$. Conservo la prueba de §§5–6.2 porque identifica por separado un gran defecto negativo cuando no se retiran muchos ceros. En ese caso coexisten las dos familias de valores propios.

La nueva idea es situar dos franjas de primos a ambos lados de $(1-r)/2$ para una porción de $S$ de masa fija, donde $r$ denota un exponente. Al restar los dos grados normalizados se anula la parte principal de los términos de dos primos distintos sin el factor $D_S$. Al insertar $D_S$ desaparece el producto cruzado en esa porción, pero subsiste el cuadrado de la franja menor. Otros dos factores garantizan que la entrada siga anulándose en **todo** $R$.

**Elección de las franjas.** Sea $i_0=(1-r_0)/2$. Elijo $\chi>0$ arbitrariamente pequeño con $W(b_0-\chi)\ne0$, y luego parto $(r_0,r_1]$ en $m$ intervalos de igual longitud $\Delta=(r_1-r_0)/m$, con $m$ entero fijo grande. Pongo $z=b_0-\chi$. Puedo pedir
$$
 \begin{split}
 &0<\Delta<\chi/5,\quad
  |W|\ge\nu>0\quad\text{en }[z-2\Delta,z+5\Delta],\\
 &1-\alpha+2(z-i_0)>\rho,\qquad
  2(i_0+\chi)+2(2i_0+2\chi+10\Delta)+1-3\alpha<0.
 \end{split}                                                            \tag{26a}
$$
La última condición tiene margen en el límite por el cálculo de (20). Todos los demás márgenes estrictos pedidos a continuación valen para $\chi,\Delta$ suficientemente pequeños de modo uniforme en el extremo inferior $r_*\in[r_0,r_1]$ de cualquier intervalo de la partición.

Sea $\mu_j$ la masa de los primos de $S$ en el intervalo $j$. Hay un intervalo con
$$
             \mu_j\ge 4\sum_{b<j}\mu_b+h/5^m .                          \tag{26b}
$$
En otro caso las sumas sucesivas serían menores que cinco veces la anterior más $h/5^m$, y la final sería menor que $h$. Elijo uno con (26b), tomo $r_*$ su extremo inferior y defino
$$
 i_*=(1-r_*)/2,\qquad k_*=2i_0-i_*+2\chi+4\Delta,\qquad
       \eta=z-i_*,\quad\eta'=\eta+\Delta .
$$
En cuatro franjas auxiliares de primos pongo todos los primos de los siguientes intervalos de exponentes,
$$
 \begin{array}{ll}
 B_-:(i_*-2\Delta,\,i_*-3\Delta/2],&
 B_+:(i_*+3\Delta,\,i_*+7\Delta/2],\\
 C_1:(k_*/2,\, k_*/2+\Delta/3],&
 C_2:(k_*/2+\Delta,\, k_*/2+4\Delta/3].
 \end{array}                                                            \tag{26c}
$$
Estas franjas están por debajo de $R$. Las de $B_\pm$ están en $(1/4,1/3)$ y las de $C_1,C_2$ en $(1/8,1/4)$, pues $1/4<(1-r_1)/2\le i_*\le i_0<(1-1/e)/2<0{,}317$. También $0<\eta<\eta'<1/8$. El mayor exponente de $B_\pm$ más el mayor de $C_1,C_2$ más $r_1$ es $<1$, ya que en el límite cuando $\chi,\Delta\to0$ la suma se acota por $3i_0/2+r_1<1$. Dos exponentes de $C_1,C_2$ más $r_1$ también suman menos de uno.

Todas las clases auxiliares pasan por $x_0$. Con sus grados respectivos escribo
$$
 f_\pm=1_{I\setminus\{x_0\}}D_{B_\pm}
              \frac{D_{C_1}D_{C_2}}{s_{C_1}s_{C_2}},\qquad
 m_\pm(t)=\sum_{p\in B_\pm}\frac{W(\log_n(pt))}{p},\qquad
 f_t=\frac{f_-}{m_-(t)}-\frac{f_+}{m_+(t)} .                             \tag{26d}
$$
Cada función $f_\pm$ está uniformemente acotada porque los factores primos son $>n^{1/8}$ y se ha quitado $x_0$. Se anula en todas las clases de $R$, pues la suma de un exponente de $B_\pm$, uno de cada $C_l$ y uno de $R$ supera
$i_*-2\Delta+k_*+\Delta+r_0>1$. Los dos $m_\pm(t)$ están separados de cero en módulo por (26a) y Mertens. Los márgenes son uniformes porque la partición es finita.

**Proyección.** Aplico (8) con estos nuevos exponentes. En $f_\pm$ aparecen progresiones de paso $p c_1 c_2$ con $p\in B_\pm,\ c_l\in C_l$, todas de peso $1/(s_{C_1}s_{C_2})$. Son productos distintos por factorización única, de tamaño $\le n^{m_*}$, con $m_*=2i_0+2\chi+10\Delta$. Por debajo de $n^{d_*}$, $d_*=b_0-\eta=i_*+\chi$, sus únicos divisores posibles son 1 y los factores individuales. En efecto los dos exponentes menores suman más de $k_*+\Delta>d_*$. Los factores de $C_l$ son menores que $n^{d_*}$.

Las pruebas de §§5.2–5.3 se aplican por separado a $f_-$ y $f_+$. Para justificar el cambio, en (24) reemplazo $2i'$ por $m_*$ y en $A_\gamma$ sumo el recíproco del paso con su peso para los pasos divisibles por $d$. La multiplicidad por residuo no nulo es $\le 1+n^{m_*}/d$, con pesos acotados, y $d_*<m_*$. La cota cuadrática pasa a $O(n^{2d_*+2m_*+1-3\alpha}(\log n)^3)=o(1)$ por (26a). Al tomar la diferencia de (26d) se conservan las conclusiones de (22) con $f_t$ en vez de $f$ y con perfil
$$
    g_t=c'_t+
      \sum_{p\in B_-} w_{p,t} Y_p-
      \sum_{p\in B_+} w_{p,t} Y_p+
      \sum_{c\in C_1\cup C_2} b'_{c,t}Y_c,\qquad
        w_{p,t}=W(\log_n(pt))/m_\pm(t)\quad(p\in B_\pm).                  \tag{26e}
$$
Todos los coeficientes están acotados. En efecto para $f_\pm$ la constante antes de centrar las clases es $s_{B_\pm}W(\log_n t)$ y cada sumando de la proyección por un factor $p\in B_\pm$ es $W(\log_n(pt))(Y_p-1/p)$. Por un factor $c\in C_l$ el sumando es $(s_{B_\pm}/s_{C_l})W(\log_n(ct))(Y_c-1/c)$. Se combinan estos términos como en (26d). En particular $w_{p,t}>0$ y $\sum_{p\in B_\pm}w_{p,t}/p=1$ en cada franja. El perfil está uniformemente acotado fuera del centro.

**Covarianza positiva.** En la media de $(D_S-s_S)g_t^2$ en $J_0$ con divisor $n$ cuestan $o(1)$ los términos constantes, los de un solo primo y los de dos primos distintos con al menos uno de $C_1\cup C_2$. Para estos últimos la suma de los tres exponentes tiene margen bajo uno por (26c), y se puede sumar el error de $O(1/n)$ por terna. En los términos que quedan escribo $b_p=w_{p,t}$ para $B_-$ y $b_p=-w_{p,t}$ para $B_+$. La parte con $-s_S$ es
$$
      -s_S\sum_{p\ne q}\frac{b_p b_q}{pq}+o(1)=o(1)
$$
por $\sum b_p/p=0$ y $\sum b_p^2/p^2=o(1)$, usando aquí solo $B_-\cup B_+$. Los sumandos con $D_S$ de dos primos de una misma franja son no negativos. Para $r\in S$ del intervalo $j$ elegido en (26b) y $p\ne q$ de $B_-$, se cumple $pqr\le n^{1-2\Delta}$. La suma de esas contribuciones es $\mu_j+o(1)$ por conteo exacto con error agregado $O(n^{-2\Delta})$, usando $|J|/n\to1$ y la normalización de los pesos de $B_-$.

Los términos cruzados de $B_-,B_+$ con $r>n^{r_*}$ se anulan en $J_0$ porque el producto de los tres primos excede $n$. Para cada $r\in S$ anterior y toda pareja cruzada, el número de sitios fuera del centro se acota **sin redondeo hacia arriba** por $n/(pqr)$, contando múltiplos positivos y negativos de $pqr$ a ambos lados de $x_0$. Así, con ambos órdenes, el coste negativo no supera $2\sum_{b<j}\mu_b$. La media queda minorada por $h/5^m+o(1)$, uniformemente en $t$. Quitar cualquier número de ceros de $D_S$ solo la aumenta, y retirar otros sitios de $Z$ cuesta $O(1/M)$ por (1).

Concluyo por §6.2 con el signo positivo. La única modificación en la cota de norma de $V$ es que la matriz de columnas con $f_t$ se escribe como la diferencia de las dos matrices con $f_-$ y $f_+$ multiplicadas a la derecha por diagonales acotadas $1/m_-(t)$ y $1/m_+(t)$. Por (26a), $m_\Lambda\gg n^{1-\alpha+2\eta}$ con exponente mayor que $\rho$, como se necesitaba. En particular para cada $\rho$ de (18), con constantes uniformes en (1),
$$
              \#\{j:\lambda_j(H_S)\ge c_\rho\}\gg_\rho n^\rho
                         \qquad(c_\rho>0).                              \tag{26f}
$$

## 7. Consecuencia para los seis primos distintos

En la siguiente identidad se permite comprimir todos los factores con la **misma** proyección ortogonal $\Pi$ en las columnas. La elección puede depender de la tabla y los datos. Pongo $C_p=\Pi H_p\Pi$, $C_S=\sum_{p\in S}C_p$. La reducción de [B-283 §8](../filas_recortadas/informe.md) se conserva con esta compresión,
$$
 \mathcal T(\Pi)=
    \sum_{\substack{p_1,\dots,p_6\in S\\\text{todos distintos}}}
       \operatorname{tr}(C_{p_1}\cdots C_{p_6})
     =\operatorname{tr} C_S^6+o(1+\operatorname{tr} C_S^6).            \tag{27}
$$
La suma es ordenada. Se puede tomar $\Pi$ real en todas las aplicaciones. Reconstruyo la estimación de los términos repetidos para justificar la uniformidad.

Sea $A_p=\Pi F^*\operatorname{diag}(X_p)F\Pi$, $A_*=\Pi F^*F\Pi$ y $B_*=\sum_{p\in S}A_p+s_S A_*$. Por (11) y $r_0>\beta$, $0\preceq A_p\preceq O(n^{-\beta})\operatorname{Id}$ y $\|A_*\|\ll1$. Cada fila de $F\Pi$ tiene norma al cuadrado $\ll n^{-\beta}$ por
$\sum_h K(h)^2=\int |m|^2\ll n^{2b_0}/N$. Como $\sum_J D_S=O(n)$,
$$
 \operatorname{tr}B_*\ll n^{1-\beta},\qquad \|B_*\|\ll1+\|C_S\|,\qquad
                  \sum_p C_p^2\preceq O(n^{-\beta})B_* .
$$
Para la última se aplica $(X-Y)^2\preceq 2X^2+2Y^2$ a $X=A_p,Y=A_*/p$.

Para signos justos e independientes $e_i$ y matrices simétricas fijas $L_i$, escribo $V_*=\sum_iL_i^2$. Se tiene
$$
     \mathbb E\operatorname{tr}(\textstyle\sum_i e_iL_i)^6
                        \ll\|V_*\|^2\operatorname{tr}V_* .
$$
La traza de la sexta potencia es convexa. En una base propia de la combinación, se aplica Jensen a cada entrada diagonal y luego a su expresión en cada base propia original. Por ello se puede sustituir cada signo por una normal independiente de varianza uno a coste constante, condicionando en los signos y usando la media positiva del módulo de la normal. Para $G=\sum g_iL_i$ con esas normales y $l=2,3$, integración por partes da
$$
 \mathbb E\operatorname{tr}G^{2l}
  =\sum_i\sum_{j=0}^{2l-2}
       \mathbb E\operatorname{tr}(L_iG^jL_iG^{2l-2-j})
  \le (2l-1)\|V_*\|\mathbb E\operatorname{tr}G^{2l-2}.
$$
En la base propia de $G$ los coeficientes son $|(L_i)_{ab}|^2$. Con $m=2l-2$ se usa
$|\lambda_a|^j|\lambda_b|^{m-j}\le(j|\lambda_a|^m+(m-j)|\lambda_b|^m)/m$
y se suma por simetría. Termina $\mathbb E\operatorname{tr}G^2=\operatorname{tr} V_*$.

Tomo ahora selectores de Bernoulli $\delta_p$ independientes de media $t$. Jensen permite reemplazar la media por una copia independiente $\delta'_p$ dentro del momento de $\sum_p(\delta_p-t)C_p$. Por simetría se insertan signos independientes en las diferencias, y se aplica la cota anterior condicionando en ambas copias. Aquí $V_*\preceq\sum C_p^2$, luego
$$
 R_6=\mathbb E\operatorname{tr}\left(\sum_p(\delta_p-t)C_p\right)^6
      \ll n^{1-4\beta}(1+\|C_S\|)^2
      \ll n^{1-4\beta}(1+\operatorname{tr} C_S^6).
$$
Para $\xi=n^{-(4\beta-1)/10}$, la convexidad encierra
$\mathbb E\operatorname{tr}(\sum_p\delta_p C_p)^6$
entre $t^6\operatorname{tr}C_S^6$ y
$(1-\xi)^{-5}t^6\operatorname{tr}C_S^6+\xi^{-5}R_6$. La diferencia es $o(1+\operatorname{tr}C_S^6)$. El coeficiente de $t^6$ en la esperanza es precisamente la suma de las palabras de seis primos distintos. Interpolar en $t=0,1/6,\ldots,1$ prueba (27).

**Falsación y alternativa.** En el centro común, para $\Pi=\operatorname{Id}$, el §6 da $\operatorname{tr}H_S^6\gg_\rho n^\rho$ para todo $\rho$ de (18), y lo mismo vale para $\mathcal T(\operatorname{Id})$ por (27). Como $r_0>1/e$, $r_0-\beta>1-2/e-\beta$. Para un $\rho$ del §2 tomo un $\rho'$ estrictamente entre $\rho$ y $r_0-\beta$. La cota inferior con $\rho'$ descarta incluso el presupuesto $O(n^\rho)$ para la traza completa. Además de las direcciones negativas de (25) al dejar en el cálculo los ceros de grado, (26f) aporta esa misma obstrucción con direcciones positivas para todo recorte admisible. También falla la cota de traza con la proyección sobre todos los valores propios positivos.

Como prueba siguiente, elijo en cambio
$$
            \Pi=1_{(4,\infty)}(H_S).                                   \tag{28}
$$
Esta es la proyección sobre los vectores propios de valor propio mayor que cuatro. Para cada tabla se pueden ensayar $S=R$, $Z=\{D_R>M\}\cap J$, $U=I$, $\omega=1$. Bastaría también encontrar otros datos de (1) según la tabla. Para un solo $\rho$ de (4) la condición
$$
                           \mathcal T(\Pi)=O(n^\rho)                    \tag{29}
$$
implicaría la mejora estricta. Por (27) se acotaría $\sum_{\lambda_j(H_S)>4}\lambda_j(H_S)^6$ por $O(n^\rho)$, así que el valor propio de índice $k_n$ quedaría acotado superiormente. En el centro común con el centro retirado (28) es la proyección nula eventualmente. El filtro no se puede retirar por una desigualdad de signos en el desarrollo. Tampoco se sabe que (29) sea necesaria para una diagonal de coste acotado.

**Un primer ensayo concreto para (5).** Para (17a) o para (5), en los datos sin pesos de (6) y una de las particiones periódicas del §3 que cumpla (10), tomar primero $P,Q$ como dos subfranjas completas de $R$ de longitud positiva. Intentar una descomposición en una matriz de rango $<k_n$ y un resto de norma a lo sumo $1/1000$ para el ejemplo de (17a) o de norma acotada para (5), permitiendo que la primera matriz dependa de la tabla. Una cota uniforme de la suma de las sextas potencias de los valores singulares del resto por $o(n^\rho)$ también bastaría si se reserva, por ejemplo, la mitad del rango. Para atacar ese recuento en un período concreto se puede separar el bloque de denominadores divisibles por el módulo y las demás réplicas como en (11) y (23). En el módulo primo de (9) solo hay réplicas coprimas para el núcleo (6). Falta controlar el producto en los dos lados de (3) **en los sitios de grado alto**. Acotar la traza centrada completa exigiría además controlar los defectos de grado bajo de la familia (19), lo cual ya está refutado. No se ha construido una diagonal general de B-283 (3).

## 8. Relevo, procedencia y controles

**Efecto sobre el problema.** El primer fallo del ensayo pedido es la suma con signo sobre primos distintos de [B-283 (28)](../filas_recortadas/informe.md), para datos arbitrarios. El fallo persiste para todo perfil y parámetros del §1 incluso tras retirar el centro, con una selección de masa fija adaptada a la tabla y con el presupuesto entero de incidencias y de pesos. Se debe distinguir la aplicación de la traza a toda la matriz centrada de su posible uso **solo en grado alto**. La segunda queda abierta, como el ensayo del final del §7. El centro común tiene exceso de orden $n$ y una diagonal admisible. No contradice [B-279 (39)](../operador_suave/informe.md), la versión con su entrada genuina, ni el criterio (5).

Frente al control anterior de todas las particiones, todos los pares de subfamilias y el valor singular mayor, el §2 pide una sola partición, una pareja y un índice que crece como una potencia. Los signos se fijan para todas las tablas. La media sobre $t,l$ del §5 solo obtiene muchos vectores para una tabla concreta de centro común. No se sortea ninguna clase de $R$. Ninguna de las pruebas da la cota superior requerida en (5), (17a) o (29).

**Parámetros reproducibles.** Tomé los de B-283 (23), con perfil uno en $[0,v]$ y lineal hasta cero en $b$ como en B-279 (33),
$$
 (u,v,b_0,c,d,\alpha,r_0,r_1)
  =(0{,}368,0{,}370,0{,}372,0{,}38,0{,}39,0{,}998,0{,}374,0{,}377),
 \qquad b=b_0,\quad\beta=0{,}254,\quad\theta=0{,}110 .
$$
Como alternativa a los parámetros del §4.4, en (5) y (29) sirve $\rho=0{,}010$ con
$$
 (a,a',\eta,\eta',\sigma,\ell,\epsilon)
 =(0{,}36790,0{,}36792,0{,}00401,0{,}00403,0{,}106,0{,}49,0{,}005).
$$
El exponente de (8) es $0{,}01002$. En (18) tomo $\rho=0{,}119$,
$$
 (i,i')=(0{,}31304,0{,}31309),\qquad
 (\eta,\eta')=(0{,}05880,0{,}05885)\quad\text{o}\quad(0{,}368,0{,}370).
$$
En la baja el exponente de (8) es $0{,}1196$ y el del error cuadrático del §5.3 es $-0{,}11524$. En §6.3 tomo $\chi=0{,}0001$, $\Delta=0{,}00001$ y $m=300$. Para verificar los márgenes afines en $r_*$ basta mirar los dos extremos. La constante $h/5^{300}$ en (26b) puede ser muy pequeña y sigue siendo fija.

Para el ensayo de saturación de [B-283 §§5.1–5.4](../filas_recortadas/informe.md), cualquier subfamilia $E$ de a lo sumo $n^{0{,}009}$ filas tiene masa $\le n^{-0{,}365}$. Incluso con saturación completa, para toda entrada,
$$
 \sum_{p\in E}\frac{J_p(f)}p
   \le M(s_E+|E|/n)\ll n^{-0{,}255}/(\log n)^3 .
$$
Aquí $J_p(f)=(p/n)\sum_{x\in J}X_p(x)\min(|Tf(x)|^2,M)$. El redondeo por primo se incluyó en la cota. En particular $M s_E\le n^{-\beta-0{,}001}$ eventualmente. Este ensayo permite perder todas las filas de $E$ con coste de masa $o(1)$, y no produce el crecimiento de (5) para dos familias de masas fijas.

**Procedencia.** Leí la prueba de autor de [B-283, Codex](../filas_recortadas/informe.md) y el trabajo de [B-279, orquestador](../operador_suave/informe.md) con su [alcance](../operador_suave/alcance.md). Reconstruí las cuentas de Fourier, la elección de la entrada, la deducción para el corte y la extracción de séxtuplas que uso. La prueba de autor de B-283 es un antecedente y no presupongo la validación externa de sus conclusiones. En §4 uso una franja menor y el límite trivial para las ternas. Permite evitar la dependencia de la cota fina de [B-253](../copias_filas/informe.md), cotejada con [su alcance](../copias_filas/alcance.md). Reproduje la prueba elemental de primos del comienzo de [B-259 §2](../espectro_farey/informe.md). Los apoyos clásicos restantes incluyen Plancherel, álgebra lineal finita, el teorema chino de los restos e integración elemental de la normal.

También cotejé los alcances de [B-277](../cuadrado_uniforme/alcance.md), [B-278](../todos_denominadores/alcance.md) y [B-273](../energia_breve/alcance.md), las instrucciones, el estado, el resumen del obstáculo, la ficha, los relevos y los antecedentes pertinentes del diario y la tabla de intentos. Esta entrega es una prueba escrita pendiente de revisión independiente. No tuve intervención en la coordinación ni usé servicios externos. La tarea es de investigación escrita sin cambios de formalización ni ejecución de Lean.

**Aritmética.** [verificar.py](verificar.py) usa enteros y fracciones de la biblioteca estándar y fallos explícitos. Comprueba los parámetros mediante $\sum_{j=0}^9 1/j!<e<\sum_{j=0}^9 1/j!+11/(10\cdot10!)$ por la serie geométrica de la cola. Las comprobaciones restantes son finitas. No certifican estimaciones asintóticas.

* Hasta denominador 59, con $t=3,5,7,11,59$, se contrastan 238 casos de $(t,l,d)$ de la partición de (23), con 574 centros bajos, 5858 altos y 26 casos de $t\mid d$. El modo negativo omite la exclusión de $t\mid d$ del conjunto bajo. En $t=3,l=1,d=3$ predice dos centros bajos donde no hay ninguno.
* En 6577 sitios con centro 3289, $B=\{11,13,17,19\}$ y $R=\{23,29,31,37,41,43\}$, la señal de (19) ocupa 174 sitios. Con peso unitario hasta 59 y $t=3,59$ se comprueban los perfiles (21) desde las sumas por divisores. Para el primero se separan en la convolución exacta las contribuciones de $d\mid pq$ y las de $d\nmid pq$, con $N=211$ en ocho sitios y los doce pares ordenados. El resto es no nulo en los ocho. Se comprueba también el redondeo al contar la progresión sin centro.
* En el intervalo entero salvo el centro, para las 40 subfamilias $S$ de masa $\ge 2/25$ se admiten hasta seis incidencias retiradas y cualquier retirada de ceros de $D_S$. Se divide la suma de $(D_S-s_S)g_t^2$ por $6576s_S$ y para la alta también por su perfil constante al cuadrado. Se minora la alta descontando seis incidencias y se mayora la baja sin descontarlas. Para cada cantidad de ceros retirados el peor caso para la cota superior baja quita los de mayor perfil al cuadrado. Se incluyen cantidades impares y retiradas asimétricas. En las 233752 combinaciones de familia y cantidad, el máximo de la alta minorada y la opuesta de la baja mayorada supera $1/2000$. Restringir la prueba a retiradas por parejas de sitios simétricos habría dado una cota demasiado optimista.
* En 187513 sitios con $B_-=\{29,31\}$, $B_+=\{53,59\}$, auxiliares $\{11\},\{13\}$ y $R=\{61,67,71,73,79,83\}$ se verifica que los 132 sitios de la entrada evitan todas las clases de $R$. Con $t=3$ y peso unitario hasta 177 desaparecen del perfil los auxiliares y la constante. Queda $g=D_{B_-}/s_{B_-}-D_{B_+}/s_{B_+}$. Se comprueba que la media de $(rY_r-1)g^2$ fuera del centro supera $39/100$ por cada $r\in R$. Combinando con los pesos recíprocos normalizados se conserva una cota inferior de $1/100$ para la media de $(D_S/s_S-1)g^2$ con $s_S\ge1/20$, aun pagando cuatro incidencias al precio máximo en sus sitios y retirando ceros libremente. Se usa el divisor inicial sin el centro.
* Para (17), en $n=81,N=10$ con denominadores hasta tres, dos clases $1\bmod 7$ y $4\bmod 11$, catorce sitios interiores en ellas y pesos inversos $1,1/4$ en las columnas restantes, compruebo todos los signos de nueve bloques consecutivos y de cinco residuos. Tanto en los 512 como en los 32 casos se contrasta la polarización y en cada conjunto se compara la media con la suma de energías de las piezas. Aparecen ambos signos en el cruce.
* Para la interpolación de (27) se usa una matriz entera de 97 filas y dos columnas, con seis etiquetas $5,7,11,13,17,19$. En la matriz completa y con una proyección coordenada común se compara la suma de las 720 palabras de etiquetas distintas con la sexta diferencia de la suma obtenida con los 64 selectores en los siete nodos. Las dos sumas de palabras tienen signos opuestos. La prueba finita comprueba la extracción de coeficientes sin aproximar la proyección espectral de (28).

**Reproducción.** Usé Python 3.12.14 y Git 2.56.1. Desde la raíz de la copia en Bash, sin terminar automáticamente al primer código no nulo, los comandos equivalentes son

~~~bash
for f in research/packets/{filas_recortadas,operador_suave,cuadrado_uniforme,todos_denominadores,energia_breve,copias_filas,espectro_farey,traza_filas}/verificar.py
do
  python3 -B "$f"
  python3 -B -O "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f" --self-test
done
git diff --check
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/traza_filas --allow-no-receipt --strict-warnings
~~~

En las 32 ejecuciones comprobé código 0 y prefijo CONTROL_OK en modo normal, código 10 y prefijo VIOLATION: en el negativo, errores estándar vacíos y coincidencia byte a byte con optimización. Impuse un límite de ocho segundos por ejecución y 2 000 000 000 bytes de espacio de direcciones. El máximo observado en la última comprobación fue de 2,324 segundos y el del programa propio fue de 0,389 segundos. Estas fueron las salidas del programa nuevo.

~~~text
CONTROL_OK exponentes ('127/500', '11/100', '501/50000', '299/2500', '-2881/25000', '5/4082') modulaciones (238, 574, 5858, 26) centro, positivas, bloques, diferencias ((6577, 174, (12, 8, 288568), (40, 233752), '354875762041/546986956246302'), (187513, 132, '20907895327/52923386880', '631748639/52923386880'), (14, 512, 448, 56, 116240392), (14, 32, 26, 4, 97059632), ('2556271743264/1616615', '-124416/3553'))
VIOLATION: centros tras restar 1/3 q 9 denominador bajo 3 hallados 0 esperados 2
~~~

El control de espacios de Git pasó sin incidencias. El control público indicó «2606 archivos, 482 módulos, 274 lemas y objetivos, 144 investigaciones y 4 reservas. Control local OK.» El filtro estático del programa dio «RESULT: PASS (0 error(s), 0 warning(s))». Se ejecutó sin recibo y sin manifiesto de constantes. El filtro no verifica la validez matemática.

**Huellas SHA-256.** Sin remoto configurado. Cotejé la referencia local main en a4be75a6ee6a5aa6a92069d895e7a1e3398e7637, versiones 104/13/205. La ficha y la reserva de B-286, los antecedentes y los controles siguientes se mantenían idénticos a los de esta copia. La última huella corresponde al verificador de la nueva entrega.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
81055550e0a2081b684af57fb623d491d8c6c6220515a67141aedb24eb804b92  research/packets/filas_recortadas/informe.md
3f0942e52353f1958ea71a02968033673fa831ffcc8e2f9bb7714a10956b0f2c  research/packets/operador_suave/alcance.md
9233ee33e5a86c7e9ec285f13f38442cc5487428afb3c1914266641936985fb1  research/packets/cuadrado_uniforme/alcance.md
2fc746060b0c5c1305f06a7a26f28ab3efb479526446046e7b94117a450273dc  research/packets/todos_denominadores/alcance.md
5c9108a1a6b0245bd0b8b47778ab1518462b06ba17d8d4083a11ed727b0984a4  research/packets/energia_breve/alcance.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
188e5046b7ef7f5e8675ea380ae43dba00a1cf56c3de7cab85601ccb994ae9e0  research/packets/filas_recortadas/verificar.py
eb172ecd24f4f71fb24eca11b03a08e01d578729b0a9ecd40e510f4d7ae451a7  research/packets/operador_suave/verificar.py
0f2d5a925d3583732d7738c21ce2bc7794858307307657fa8ed1d2c377193e16  research/packets/cuadrado_uniforme/verificar.py
8036632c00a5beb36560d046b8242171ed4df13dabf4109654c8c10f7ce87dc9  research/packets/todos_denominadores/verificar.py
b31285cd43abd35e9713bb1e3027ddf372155a529c8c6c0d083684b48c2afbd2  research/packets/energia_breve/verificar.py
aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4  research/packets/copias_filas/verificar.py
2d9cb6b9d1093da9857d3ddbffe74399f7211e1ebd028ac37aa76d537fc49ec2  research/packets/operador_suave/informe.md
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
488fca6078fef993845ff0f48a8002e24722447130463dc2123f89d3205c92b2  research/packets/espectro_farey/informe.md
9cbb11c121a12e7e0ee36f9f5475c116a4f9f29d99d73247b2fd36e2d51532db  research/packets/espectro_farey/verificar.py
0c567c3e80070df02914a3e2e3f82418900d8d7c2546db8e143113370a9afe2b  research/packets/traza_filas/verificar.py
~~~
