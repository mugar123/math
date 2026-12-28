# Criba de intervalos, primoriales y tuplas admisibles

[Propuesta](README.md) · [Enunciado y antecedentes](bibliografia.md) · [Cribas](cribas.md) · [Progresiones](progresiones.md) · [Lagunas](lagunas.md) · [Fuentes](fuentes.tsv)

Lectura de fuentes externas para Erdős 688, 28 de diciembre de 2026. Primera fase. Se consignan enunciados, mecanismos, cuantificadores y límites de aplicación. Referencias a páginas impresas salvo indicación expresa. Los identificadores de los PDF figuran en [el registro de fuentes](fuentes.tsv).

## Qué se optimiza

Escribo $S_a(m;\mathcal P)$ para los $0\le j<m$ que evitan la clase $a_p\bmod p$ de cada primo de $\mathcal P$. Cambiar el origen de $1$ a $0$ traslada todas las clases. Por el teorema chino del resto existe $t$ con $t\equiv-a_p\bmod p$ para todo $p\in\mathcal P$. Entonces
$$
 |S_a(m;\mathcal P)|=\#\{0\le j<m:(t+j,\prod_{p\in\mathcal P}p)=1\}.
$$
Recíprocamente cada $t$ determina una tabla de clases.

* En 688 se busca si el **mínimo** es cero para $\mathcal P=\{p:m^c<p\le m\}$.
* La función de Jacobsthal $j(D)$ es la menor longitud que garantiza al menos un coprimo con $D$ en cualquier intervalo. Así $Y(x)=j(\prod_{p\le x}p)-1$ da la mayor longitud cubierta por todos los primos hasta $x$, el objeto de 687. Para $h(k)$ se maximiza $j(D)$ sobre los $D$ con a lo sumo $k$ primos distintos. Forzar el primorial es una restricción adicional.
* El **máximo** de $|S_a(m;\{p\le m\})|$ es el cardinal máximo $\rho^*(m)$ de un conjunto admisible en $m$ enteros consecutivos. Cada superviviente evita las clases elegidas y todo conjunto admisible se incluye en una tabla de supervivientes. Los primos $p>m$ omiten automáticamente alguna clase. En una banda truncada, la omisión de clases para los primos ausentes deja de estar garantizada.

Añadir primos conserva la cobertura completa. Una cota inferior uniforme de supervivencia para una familia mayor pasa a la menor. Construir una cobertura para la familia mayor no da la recíproca.

## Coberturas por debajo de un corte superior

### El término de borde y su control inverso

[OpenAI, *A quadratic bound for Jacobsthal’s function*, 25 de septiembre de 2026](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/A-quadratic-bound-for-Jacobsthals-function-September-25-2026/paper.pdf), teoremas 1.1 y 1.2, pp. 2–5. Afirma $h(k)\ll k^2/(\log\log(3k))^2$. Para $z$ grande escribe
$$
 L=\log z,\quad w=L/(\log L)^2,\quad B=L/\log w,\quad
 V_0=\prod_{p\le w}(1-1/p),\quad Y=\lfloor z^2/L^2\rfloor.
$$
En longitud $Y$ toda tabla para $p\le z$ deja $\gg YV_0/B^2\asymp Y\log w/L^2$ enteros. El término principal usual de la función inferior de criba se anula en el umbral 2. La prueba retiene un término menor y controla la discrepancia con las progresiones reales.

La proposición 8.2, pp. 43–44, (8.3)–(8.9), precisa el control. Las elecciones $p,q,u$ son independientes en una caja completa. $p,u$ proceden de bandas usadas una vez. La escala $R$ de $p$ está entre $z^{\alpha_{\min}}$ y $z^{1/100}$, la de $u$ entre $w$ y $w^{2K_*+4}$. El producto restante $q$ tiene tamaño $z^{2-\alpha+o(1)}$, $\alpha=\log R/L$. Fuera de una excepción de medida armónica normalizada a lo sumo $\sigma$, la discrepancia
$$
 |N_{pqu}-N_{pq}/u|>\delta YV_0/(pqu)
$$
fuerza alguna fracción $A/D$ de una lista de longitud acotada para esa caja que alinea $p$ y cumple $Dq_E(A/D)\le RZ^{10}$, donde $Z=\exp(L/\log L)$ y $q_E$ recoge los factores de $q$ que discrepan. La medida de la excepción se calcula respecto a **toda la caja**, de modo que podría absorber un suceso raro entero. Los ensayos con $u$ y la existencia del factor aislado son hipótesis efectivas del argumento.

La p. 3 da dos antecedentes que aquí se citan de segunda mano. Iwaniec, *On the problem of Jacobsthal* (1978), p. 226, obtuvo $h(k)\ll k^2\log^2 k$. Hajdu y Saradha, teorema 1.2, dan $j(P_{24})=234<236=h(24)$, donde $P_{24}$ es el producto de los 24 primeros primos.

### Cambiar de longitud, truncar o acelerar el corte

[Hoonseok Yoon, *Arbitrary logarithmic savings for prime coverings and Jacobsthal’s function*, 18 de diciembre de 2026](https://doi.org/10.5281/zenodo.25373124), teoremas 1.1–1.2, pp. 1–2. Para todo $a>0$ **fijo**,
$$
 Y(x)\ll_a x^2/\log^a x,\qquad h(k)\ll_a k^2/\log^a k .
$$
Para $a\ge 2$ deja $\gg NV_0/B^2$ supervivientes en $N=\lfloor z^2/L^a\rfloor$ ante todas las clases hasta $z$. El árbol de primos decrecientes decide qué ramas admite usando $N_*=\lfloor z^2/L^2\rfloor$. Los conteos se hacen en $N$, agregando progresiones de profundidad fija incluso cuando el paso excede $N$. Se fijan subconjuntos que pesan demasiado antes de muestrear factores.

El propio texto acota esta forma de extender su argumento. Proposición 9.1, p. 36, y §10, p. 37. Su condición de producto (2.7), uniforme sobre todos los subconjuntos de todo descendiente, exige $K\ge 6.5\cdot9^{a-8.76}$ para $K$ fijo. Para $N=\lfloor z^{2-\epsilon}\rfloor$, con $\epsilon>0$ fijo menor que 1, falla la condición incluso variando $K$. Esto no cuantifica la masa armónica de los fallos. La p. 38 excluye §§9–10 del alcance de la formalización que anuncia.

[Aleksei Voskresenskii, *Unconditional Separation for Relaxed Prime Coverings, an Improved Logarithmic-Power Bound for Jacobsthal’s Function, and Correlated-Sieve Normalization for Large Prime Gaps*, 20 de diciembre de 2026](https://doi.org/10.5281/zenodo.25460632), teoremas 1 y 2, pp. 3–8. Sea $R(y,x)$ el mínimo que queda en $[1,y]$ al usar todos los primos hasta $x$, y $f(y)$ el primer $x$ con $R=0$.

* (1a)–(1b), (5)–(6). Para $0\le H(y)=o(\log y)$, el mínimo $R(y,f(y)e^{-H(y)})=o(y/\log y)$. Si $f$ está muy cerca de $y$ en exponente, combina clases uniformes independientes hasta $w=y^{1/v}$ con clases cero por encima. En otro caso trunca una cobertura óptima por el extremo superior y criba las progresiones retiradas con los primos pequeños. En la p. 5, de $a=f(y)e^{-H(y)}\ge y^{1/2-o(1)}$ solo se deduce inmediatamente $Q_p\le y^{1/4+o(1)}$, y esto ya basta para $Q_p<a$.
* (1c)(iii). Para $\frac12<\alpha<1$, $0<\eta<\min((1-\alpha)/4,1/6)$ fijos, clases arbitrarias hasta $y^\eta$ y clases cero en $(y^\eta,y^\alpha]$ salvo excepciones de suma recíproca $o(1)$, quedan $\gg_{\alpha,\eta} y/\log y$ supervivientes. Usa $mP$, $m$ pequeño compuesto solo de primos con clase distinta de cero y $P$ primo grande, Bombieri–Vinogradov, criba lineal y la identidad de producto (8). No admite $\alpha=1$.
* Teorema 2, (12). $Y(x)\ll x^2/\log^{2+10/69}x$, $h(k)\ll k^2/\log^{10/69}k$, exponentes ya incluidos en la familia de Yoon. La parte (b) da un ejemplo abstracto que satura el paso desde dos cotas, una inferior del total y otra superior por clase. Las progresiones cero para $p>z$ son disjuntas en $1\le j\le N<z^2$. Poblar cada una con puntos arbitrarios permite satisfacer ambas cotas y agotar el conjunto. El ejemplo no asegura que los puntos así colocados sean supervivientes de una criba real.

En 688 se retira el **extremo inferior** de los primos. La criba de las progresiones retiradas y las elecciones aleatorias hasta $w$ dependen precisamente de primos pequeños.

### Dos manuscritos recientes con ahorro superlogarítmico

[xiao-qiu-qiu, *An effective superlogarithmic saving for Jacobsthal’s function*, versión 2.0.0, 15 de diciembre de 2026](https://github.com/xiao-qiu-qiu/jacobsthal-superlogarithmic-lean/blob/v2.0.0/paper/effective_h2_paper.pdf), teorema 1, p. 1. Para $k\ge3$,
$$
 h(k)\le Ck^2\exp[-c(\log\log k)^2].
$$
El texto atribuye la estructura al manuscrito H2 del 14 de diciembre, su [1]. La lectura aquí corresponde a la versión efectiva citada. Distingue el caso de un posible cero excepcional, que retiene en (1). Usa la cota $1-\beta\ge 1/(256f\log^2(3f))$ en el rango del lema 1, p. 7, para un carácter real no principal de módulo $f$. Este teorema no requiere una región absoluta libre de ceros $\Re s>7/8$.

* §§2–3, (3)–(8). En altura $h$ y corte $e^t$ usa defectos con signo $D_i(h,t)=i(hP_i(h/t)-h^2e^{-h}T_h(t))$, $P_-=0$ hasta 2 y $P_+=2$ hasta 3. La primera clase que alcanza un entero da una identidad de conteos exactos. El signo se invierte al pasar a $h_p=h-\log p$, con peso $(h/h_p)^2/p$. El error de (4) procede de los términos principales. Si hay cobertura completa con $k$ primos en $m=\lceil k^2e^{-\eta(\log\log k)^2}\rceil$, $\eta>0$ fijado pequeño, al completar la tabla hasta $\sqrt m$ quedan $T\ll(1+\eta\ell^2)m/L^2$ supervivientes para $p<\sqrt m$, $L=\log m,\ \ell=\log L$. Se muestrean productos finales $d\ge m^{0.9}$ con $\Pr(d)\ll L^2/d$.
* §4, (9)–(12), pp. 4–7. Una criba superior casi saturada restringe pendientes en muchas clases. Una interpolación polinómica con altura acotada, seguida de control de las componentes no lineales, deja una lista de rectas racionales. Se sincroniza la elección por sorteos independientes con potencias en $[.157,.160]$ y $[.154,.156]$, entre otras. Para $y=e^{L^{.1}}$, $Z=\sqrt m e^{\eta\ell^2}$, aparece un centro reducido $B/A$ con $1\le A\le e^{L^{.04}},\ |B/A|\le m e^{L^{.04}}$ y
$$
 \sum_{\substack{y<p\le Z\\Aa_p\not\equiv B\pmod p}}\frac1p
 \ \le\ 10\delta+C_\delta(\eta+\ell^{-2})+o(1).
$$
  Se fija $\delta$ y se ajusta $\eta$ después. El argumento usa una tabla completada y un defecto pequeño cuantificado.
* §6, (13)–(16). La prueba criba números con una factorización muy restringida respecto a ese centro y cuenta el efecto del posible cero excepcional.

[Rahil Banthia, *A quantitative lower bound for the interval sieve of Banks, Ford and Tao*, diciembre de 2026](https://github.com/anotb/erdos-687-palomar/blob/daa62c0b6124da39daa1556fbae18be797492b3b/paper/rate.pdf), pp. 1–4. Es posterior y distinto de su manuscrito del 4 de diciembre sobre una potencia logarítmica fija. Para $F(m)=m(\log\log m)^2/\log^2m$, el teorema, (1)–(3), enuncia tres cotas.

1. $W_y\gg F(y)$, donde $W_y$ es el mínimo en $[0,y]$ al excluir una clase por primo $p\le\sqrt{y/\log y}$. La ganancia en relación con la cota inferior de Banks, Ford y Tao, (1.12), es un factor de orden $\log\log y$.
2. Con todos los $p<\sqrt m\exp(\delta(\log\log m)^2)$ quedan $\ge\delta F(m)$ supervivientes en $[0,m)$, uniformemente en la tabla. El corte es estricto.
3. Dada cualquier familia de a lo sumo $k$ primos, si $m\ge k^2\exp[-c(\log\log k)^2]$, quedan $\ge cF(m)$ supervivientes. Las tres afirmaciones valen para parámetros suficientemente grandes y constantes absolutas positivas.

**Cómo obtiene el recuento.** Según pp. 2–3, (4)–(7), conserva explícitamente $T=|S_a(m;\{p<\sqrt m\})|$. Si $T\le\tau F(m)$, aplica una versión intermedia de las estimaciones anteriores para conseguir $B/A$ de la misma altura y masa recíproca de desacuerdos $\rho\le1/64000$ entre $w=\lfloor\exp(L^{1/10})\rfloor$ y $\sqrt m$. Se consideran los $j$ que evitan las clases para $p\le w$ y verifican
$$
 |Aj-B|=dP,\quad d\le e^{L^{1/5}},\quad p\mid d\Rightarrow p\le w,\quad P>m^{9/10}\text{ primo}.
$$
Este conjunto $I$ omite una clase para cada primo por debajo de $\sqrt m$. La estimación (6) permite a cualquier clase módulo $p\le m^{3/5}$ alcanzar a lo sumo $30m/(Lp)$ miembros. Solo los desacuerdos y los supervivientes contribuyen a $I$. Por eso
$$
 |I|/(m/L)\le TL/m+30\rho\le 1/1000+30/64000<1/500.
$$

Según la estimación de la capa inicial que usa Banthia, esto exige un carácter real primitivo no principal de conductor divisor de $2A$ y un cero $\beta\ge1-1/(300L)>7/8$. El manuscrito invoca una región libre de ceros de OpenAI para excluirlo. Luego aumentar el corte de $\sqrt m$ a $\sqrt m e^t$ cuesta $O(m(t+1)/L^2)$ por (6) y la estimación de Chebyshev por bandas. Para la afirmación con $k$ primos, cada primo mayor que el corte $z$ elimina $\le 2m/z$ puntos.

**Alcance del cotejo.** Se leyeron los enunciados de `BanksFordTao.survivor_count` e `IntervalRate.arbitrary_primes` en [Solution.lean](https://github.com/anotb/erdos-687-palomar/blob/daa62c0b6124da39daa1556fbae18be797492b3b/Solution.lean), de `initial_comparison` en [IntervalRate/Initial.lean](https://github.com/anotb/erdos-687-palomar/blob/daa62c0b6124da39daa1556fbae18be797492b3b/IntervalRate/Initial.lean) y de `OAI.DirichletCharacter.LFunction_ne_zero_of_seven_eighths_lt_re` en [Nonvanishing.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/DirichletL/Nonvanishing.lean). La última declaración exige $\Re s>7/8$ y excluye el caso simultáneo de carácter principal y $s=1$. Se trata de insumos bibliográficos externos. No se recompiló ni auditó la cadena de demostraciones. La versión de xiao-qiu-qiu conserva el cero posible y su teorema por sí solo no proporciona el recuento de Banthia.

**Comparación con 688.** Para $0<c<1/2$ fijo hay $k\sim m/\log m$ primos en $(m^c,m]$, así que el umbral de longitud de (3) es $m^{2-o(1)}$. En (2) sí se puede completar la tabla inferior añadiendo primos hasta $m^c$. La garantía $\delta F(m)$ es sublineal y queda por encima del corte una capacidad total $(\log 2+o(1))m$ por Mertens. Esta comparación atañe a la **garantía**, no al tamaño real de los supervivientes. Una pérdida $o(m)$ por sí sola tampoco implica $T\le \tau F(m)$.

## Paridad, supervivencia y máximos admisibles

[Andrew Granville, *Sieving intervals and Siegel zeros*, arXiv:2010.01211v1](https://arxiv.org/abs/2010.01211v1), pp. 1–3, (1)–(2) y corolario 1. En criba lineal el parámetro es $s=\log D/\log z$ para nivel $D$. En intervalos de longitud $y=z^v$, con $D=y^{1-o(1)}$, el valor límite es $v$. En la normalización por $y\prod_{p\le z}(1-1/p)$, la función inferior es cero hasta 2 y la superior es $2e^\gamma/v$ hasta 3. Conviene distinguir dos afirmaciones.

* Los ejemplos abstractos de Selberg e Iwaniec $A^\pm=\{n\le x:\lambda(n)=\mp1\}$ alcanzan las dos funciones bajo las hipótesis de criba. Para $z\ge\sqrt x$ el conjunto de paridad par deja solamente el 1. Elegir $A^-$ de antemano ya modifica el conjunto de partida.
* El corolario sobre intervalos trasladados supone infinitos ceros de Siegel. Bajo esa hipótesis, para cada $v>1$ fijo hay traslaciones arbitrariamente grandes que alcanzan uno y otro término principal. Si $1<v\le2$, el recuento pequeño es $o(y/\log y)$, que permite valores positivos. La región libre de ceros invocada por Banthia excluiría la hipótesis. No cabe inferir un recíproco del corolario.

[DHJ Polymath, *Variants of the Selberg sieve, and bounded intervals containing many primes*, arXiv:1407.4897v4](https://arxiv.org/abs/1407.4897v4), §8, (141)–(143). Los autores describen como heurística la barrera para reducir de 6 a 4 la cota de huecos entre primos con su información lineal. Señalan qué tipo de expresiones bilineales escaparían de ese argumento. Ninguna de estas dos referencias demuestra una imposibilidad general para una banda $m^c<p\le m$.

### Tuplas y signo del extremo

En el mismo texto de Polymath, teorema 3.3 y párrafo posterior, pp. 8–9, el diámetro mínimo admisible $H(k)$ satisface
$$
 (1/2+o(1))k\log k\le H(k)\le k\log k+k\log\log k-k+o(k).
$$
La cota inferior procede de Brun–Titchmarsh. Extraer de una cobertura una tupla muy numerosa contrasta con una **cota superior** en $\rho^*$, equivalente a una inferior en $H$.

[Ke Yu, *Admissible tuples of diameter less than $k\log k$*, 21 de diciembre de 2026](https://doi.org/10.5281/zenodo.25472547), teorema 1, corolario 2 y comparación, pp. 1–2. Para $g(x)=\log_4 x/(\log_2 x\log_3 x)$, con logaritmos iterados,
$$
 \liminf_{x\to\infty}\frac{\rho^*(x)-\pi(x)}{(x/\log x)g(x)}\ge\log 2.
$$
En particular $H(k)<k\log k(1-bg(k))$ eventualmente para $0<b<\log 2$ fijo. La construcción hace que enteros eliminados correspondientes a un mismo cociente compartan condiciones de residuo cuadrático. El ahorro relativo tiende a cero y la desigualdad va en el sentido de **construir** tuplas grandes.

[Ke Yu, *Pairing terms of equal least common multiple in an interval sieve*, misma fecha](https://doi.org/10.5281/zenodo.25472569), teorema, p. 1. Para $N$ suficientemente grande,
$$
 \rho^*(N)\le\frac{2N}{\log N+4.50},\qquad
 H(k)>\frac{k}{2}(\log k+\log\log k+4.50-\log 2)
$$
para $k$ grande en la segunda fórmula. Se suman con su signo términos de una misma progresión antes de tomar valores absolutos. La mejora está en la constante aditiva del denominador. El coeficiente principal 2 permanece.

[Yi Yu, *Erdős Problem 1204: Comparing the Minimum Diameter and Mean of Admissible Tuples*, 30 de noviembre de 2026](https://doi.org/10.5281/zenodo.24701308), teorema 1, pp. 1–3. Para $A(k)=H(k)$ y media mínima $B(k)$ de $k$ enteros no negativos admisibles, $A(k)/(k\log k)$ y $2B(k)/(k\log k)$ comparten límites inferior y superior. Esto establece la equivalencia de dos asintóticas, sin determinar esas constantes.

## Tres diferencias de dominio

**Densidad periódica.** [Filaseta, Ford, Konyagin, Pomerance y Yu, *Sieving by large integers and covering systems of congruences*, arXiv:math/0507374v3](https://arxiv.org/abs/math/0507374v3), pp. 4–5, teoremas A–B. $\delta^-(S)$ minimiza la densidad periódica de enteros descubiertos. El teorema A da positividad para módulos distintos $>N$ cuya suma recíproca es $\le c\log N\log_3 N/\log_2N$ con $0<c<1/3$. Para primos distintos el teorema chino ya da exactamente la densidad $\prod(1-1/p)$ en un período. Una densidad periódica positiva permite que existan intervalos específicos vacíos de supervivientes.

**Cotas superiores y gran criba.** [Zarathustra Brady, *A semidefinite framework for the sieve*, arXiv:2112.02722v1](https://arxiv.org/abs/2112.02722v1), teorema 1 y corolario 1, pp. 7–8, identifican el óptimo semidefinido cuando se retienen conjuntamente todas las particiones con el tamaño **máximo** de un subconjunto que evita una parte de cada partición. Con menos restricciones se obtienen cotas superiores. [Olivier Ramaré, *The large sieve through Parseval, Large sifted sets are regular*, arXiv:2609.25879v1](https://arxiv.org/abs/2609.25879v1), corolarios 1.1–1.2, pp. 1–2. La cuenta cuadrática suavizada tiene un coste $1+Q^2/V$, $V\le N/2$, en el numerador. El corolario 1.2 requiere un número de primos de al menos $2N/(\log N+C\log\log N)$ en el intervalo. Esa regularidad se obtiene bajo una hipótesis de proximidad al máximo.

**Tamaño de las aristas.** [Ford, Green, Konyagin, Maynard y Tao, *Long gaps between primes*, arXiv:1412.5029v3](https://arxiv.org/abs/1412.5029v3), (1.2)–(1.3) y §§3–4. Se construye una cobertura de longitud $\gg x\log x\log_3 x/\log_2 x$ con todos los primos hasta $x$. Sus selecciones de pp. 8–9 incluyen primos hasta $\log^{20}x$ y otra banda de tamaño subpotencial. Es pertinente comprobar además la dependencia cuantitativa del teorema 3 de cobertura, pp. 12–13. En su propia notación, para que (4.10) controle un vértice tras $m\ge1$ etapas se necesita $A\ge 2rm+1$, con tamaño máximo de arista $r$. Por (4.1) y (4.3),
$$
 \delta\le\left(\frac{\kappa^A}{C_0e^{AD}}\right)^{10^{m+2}},
 \qquad d_{I_j}(v)\le\delta\sqrt{|I_j|}.
$$
Para $|I_j|\le n$ y $d_{I_j}(v)\gg1$ en alguna etapa, resulta $r\ll\log n$, puesto que $D,C_0\ge1,\ \kappa\le1/2$. Esta observación restringe la aplicación literal del teorema si la arista entera tiene tamaño de potencia positiva. No constituye una barrera general para otras formas de cobertura.

## Procedencia

Las referencias con DOI de Zenodo se cotejaron con el identificador de registro y la suma MD5 del PDF en los metadatos de Zenodo. Las referencias de arXiv se identificaron en las portadas. Para los manuscritos en GitHub se fijó el archivo y la revisión o etiqueta. Se indica cuándo la fuente es secundaria. Estas son notas de lectura de páginas y enunciados concretos. Los resultados atribuidos a prepublicaciones mantienen su condición de resultados externos pendientes de la verificación que requiera cada uso.
