# Erdős 688. Bibliografía sobre uniones de progresiones, proyecciones e incidencias

[Propuesta](README.md) · [Enunciado y antecedentes](bibliografia.md) · [Cribas](cribas.md) · [Progresiones](progresiones.md) · [Lagunas](lagunas.md) · [Fuentes](fuentes.tsv)

**Fase 1. Corte del 28 de diciembre de 2026.** Esta ficha contrasta enunciados de fuentes externas. Las páginas se cuentan desde el comienzo del PDF de la versión enlazada. El [registro de fuentes](fuentes.tsv) registra ubicación y huella SHA-256. Se han cotejado portadas, enunciados y partes pertinentes de las pruebas, sin auditar todos los artículos ni ejecutar sus verificadores. Los resultados recientes se atribuyen a los originales. Figurar en arXiv o Zenodo no acredita revisión editorial.

**Lectura de la escala.** Una clase módulo $p$ en un intervalo de $M$ enteros tiene $\lfloor M/p\rfloor$ o $\lfloor M/p\rfloor+1$ términos. En un bloque diádico $p\asymp M^\theta$, los órdenes de magnitud del número de progresiones $N$ y de su longitud común truncada $L$ son $M^\theta/\log M$ y $M^{1-\theta}$. El total de incidencias del bloque es $\asymp M/\log M$. En toda una banda fija de exponentes la suma de incidencias es $\asymp M$. Interesa una cota $\gg M$ para la unión en la banda pertinente. Una cota $M^{1-o(1)}$ todavía permite $M/\log M$. Un emparejamiento con un representante distinto por primo garantiza $\ge N$ sitios. La comparación numérica usa $\theta=0.582$ solo para situar las escalas.

## 1. Uniones de progresiones con pasos distintos y elección de representantes

**Shoni Gilboa y Rom Pinchasi**, [On the Union of Arithmetic Progressions](https://arxiv.org/abs/1310.4348v1), teorema 1.1 en p. 2, proposición 2.2 en p. 3. Para $N$ pasos positivos distintos, $L$ términos por progresión y comienzos libres, su cota uniforme es

$$
 |U|\gg_\varepsilon
 \begin{cases}
 N^{1/2-\varepsilon}L,&L\le N^{1/2-\varepsilon},\\
 L^2,&N^{1/2-\varepsilon}\le L\le N^{1-\varepsilon},\\
 N^{1-\varepsilon}L,&L\ge N^{1-\varepsilon}.
 \end{cases}
$$

La prueba controla los cocientes de pasos de numerador y denominador pequeños. Con los parámetros indicados el término pertinente es $L^2=M^{0.836+o(1)}$. El ejemplo de la tabla de multiplicar, pp. 1–2, muestra que con todos los pasos $1,\ldots,N$ y $L=N$ se puede obtener $o(N^2)$. Ese ejemplo contiene abundantes pasos compuestos.

**Kaizhe Chen y Samuel Korsky**, [Improved Bounds for Distinct Multiples in Intervals](https://arxiv.org/abs/2607.26450v2), lema 2.1, pp. 2–4. Para $N=|D|$ pasos enteros diferentes, $L\ge4$ par y todas las progresiones en un mismo intervalo de longitud $H$, escriben $\kappa=\max_{1\le t\le H}\#\{d\in D:d\mid t\}$. La hipótesis de la implicación importa

$$
 |U|\le N\ \Longrightarrow\ L^3\le C\kappa^2N .
$$

Separar por paridades produce puntos medios $x=(u+w)/2$ dentro de las progresiones. Cada camino de tres aristas da $(d,x,w)$ con $w\equiv 2x-a_d\bmod d$. La multiplicidad al recuperar el paso intermedio es a lo sumo $\kappa$ por $d'\mid w-u\ne0$. Si los pasos son primos mayores que $\sqrt H$, se tiene $\kappa\le1$. La conclusión citada en ese caso y escala excluye $|U|\le N$. Los teoremas 1.1–1.3, p. 2, tratan del umbral de longitud de intervalo para representantes distintos de todos los enteros hasta $N$ o solo los primos. Dan respectivamente cotas superiores $N^{4/3}\exp(O(\log N/\log\log N))$ y $O(N^{4/3}/(\log N)^{1/3})$. El umbral para primos es al menos $N\exp((\log 2/2-o(1))\log N/\log\log N)$. La sección 5 usa la construcción de Green y Ruzsa.

**Bennet Luis Koch**, [versión 1.0, 12 de diciembre](https://doi.org/10.5281/zenodo.25129822), lemas 2 y 3, pp. 2–3. Para módulos $d\in(D/2,D]$ se agrupan las progresiones de múltiplos de $d$ por las valuaciones $(v_p(d))_{p\le 2L}$. En una misma etiqueta, una diferencia no nula de dos sitios en un intervalo de $DL$ posiciones es divisible por a lo sumo un módulo de la etiqueta. El lema 3 para $\ell\le L^3$ filas de una sola etiqueta y $L$ suficientemente grande da $\gg L\ell^{2/3}$ sitios aun tras perder hasta $L/20$ por fila. Para pasos primos $>2L$ todas las etiquetas coinciden y una traslación común por el teorema chino del resto convierte comienzos arbitrarios en múltiplos. El exponente de esta cota para $\ell=N$ es $0.418+2(0.582)/3=0.806$. La robustez ante pérdidas por fila es una parte separada del enunciado. El teorema 4 y la proposición 5, pp. 4–5, relacionan la conjetura de representantes en intervalos casi lineales con la cota $s^{1-\eta}$ para $s$ pasos distintos y longitudes $\lceil s^\varepsilon\rceil$, para cada par $\eta,\varepsilon>0$.

**Actualización de Koch**, [Distinct multiples and unions of progressions, versión 2.0 del 27 de diciembre](https://doi.org/10.5281/zenodo.25695166). El servidor no entregó el PDF principal. Cotejé el original main.tex del archivo de fuentes de la misma versión, secciones 1–3, y [el suplemento de pruebas](https://zenodo.org/records/25695166/files/Koch-709-711_Proofs.pdf), pp. 1–3. La versión 2 mantiene la cota anterior por etiqueta. Ahora, entre $m$ etiquetas, predice el siguiente exponente $v_p(d)$ más frecuente entre las aún compatibles. Cada error reduce su número a la mitad o menos. Tras eliminar hasta $L/20$ términos por progresión, cada sitio ve como máximo $\exp(O((1+\log\log(3m))^2))$ etiquetas. El criterio (A) de §2, para tamaños de etiqueta $b_i$ en orden decreciente, garantiza representantes distintos si $L\ge C\sum_i b_i^{1/3}i^{-5/6}$. El teorema 1 da $f(n)\ll n^{1/3}$ para $n$ módulos arbitrarios, donde el intervalo exigido tiene longitud $f(n)$ veces el módulo mayor, y $F(N)\ll N^{4/3}/(\log(2N))^{1/3}$ para todos los enteros hasta $N$. En la familia de primos mayores que $2L$ se tiene una sola etiqueta. El control de las coincidencias entre etiquetas es entonces automático.

En §3, si $H(X)$ garantiza un representante por primo en $(X,2X]$ para todo intervalo y $KX\ge\max(n,H(X))$, cualquier familia de $s\le n$ progresiones de longitud $K$ con pasos enteros positivos distintos cubre $\gg s/(K^2\log X)$ sitios. La imagen $\lfloor T\{\alpha x+\beta\}\rfloor$ de cada progresión seleccionada es exactamente otra de paso primo. La selección aleatoria de escala $T$ y el traslado simultáneo por el teorema chino del resto aparecen en la prueba del teorema 2. El artículo identifica antecedentes y separa el control de potencias de las cuestiones de longitud fija.

**Lasu Shin**, [Distinct multiples and arithmetic Kakeya](https://github.com/La5u/erdos-709/blob/1761232efe2d719034192ec4b3cbfb6000850285/paper/erdos709.tex), teoremas 1 y 2, da $f(n)\le n^{1/3+o(1)}$ y la equivalencia del orden $f(n)=n^{o(1)}$ con la versión débil de Kakeya para todos los pasos hasta $N$, con longitud $\lceil N^\eta\rceil$ y límite inferior del cociente de logaritmos al menos uno para cada $\eta>0$. Su [On a matching problem of Erdős and Pomerance](https://github.com/La5u/erdos-711/blob/2fb09395ff8c05374229210a0979ffa41f727a47/paper/erdos711.tex) ya daba la cota de $F(N)$ del párrafo anterior. El teorema 2 de este segundo trabajo da intervalos casi lineales para comienzos de tamaño $\exp(N^{o(1)})$ o salvo un conjunto excepcional muy escaso. Un comienzo producido por clases arbitrarias mediante el teorema chino del resto no cuenta automáticamente como tal comienzo.

**Lema de filas primas con pérdidas de Shin.** [Segundo artículo, lema 2.1, líneas 149–224](https://github.com/La5u/erdos-711/blob/2fb09395ff8c05374229210a0979ffa41f727a47/paper/erdos711.tex#L149-L224). Sea $\alpha=1.67513087\ldots$ la mayor raíz de $x^3-4x+2=0$. Para $\alpha<\beta\le2$, sean $s$ primos en $(Q,2Q]$, una progresión de $\ell\ge\ell_\beta$ múltiplos consecutivos por primo, todos en un intervalo de diámetro $<Q^2$. Si $V$ contiene todos salvo a lo sumo $\eta_\beta\ell$ sitios **por fila**, entonces

$$
 |V|\gg_\beta s\min\left(\ell,\ (\ell^3/s)^{1/2},\ (\ell^3/s)^{1/(1+\beta)}\right).
$$

Para $\beta=2$ es válido $\eta_2=1/64$. Para $\beta<2$, Shin aplica las proyecciones de Katz y Tao, por la versión racional de Chen y Korsky, a pares generados por pasos $t$ desde un punto común $u$. Ya agrupa por $p$ y $c=t\bmod p$ y cuenta las imágenes $u+jt$ con $j$ en un conjunto finito de enteros positivos, luego interpola los momentos de las clases entre los órdenes uno y dos. En la escala de referencia el exponente límite al bajar $\beta$ hacia $\alpha$ es $0.582+0.672/(1+\alpha)=0.83320\ldots$. Las constantes y la fracción de borrados permitida dependen de $\beta$.

**C. Davis con OpenAI Codex**, [From prime steps to distinct multiples for arbitrary moduli](https://github.com/1337isnot1337/solved-conjectures/blob/b702ff9e56617de849103fcf6f596eb56e7eb03f/research/erdos-711-distinct-multiples/transfer.md), enunciado y apartados sobre módulos arbitrarios y paso a emparejamientos. Si $P(n)$ es el umbral para todos los primos hasta $n$ y $L=\lceil P(12n)/(4n)\rceil$, se da $F(n)\ll nL^2\log n$, $f(n)\ll L^3\log n$. Así el caso casi lineal para primos implicaría el de todos los módulos. El traslado está cuantificado para representantes. Los ficheros de los dos trabajos de Lasu Shin y este de Davis se cotejaron con las ramas públicas por defecto y coincidían en contenido a la fecha de corte.

## 2. Kakeya aritmética y proyecciones de entropía

**Ben Green e Imre Z. Ruzsa**, [On the arithmetic Kakeya conjecture of Katz and Tao](https://arxiv.org/abs/1712.02108v1), conjeturas 1–5, pp. 2–3, teoremas 1.1–1.3, pp. 4–5, proposición 4.1, p. 14. El teorema 1.1 establece equivalencias entre cinco conjeturas. En una formulación, $F_k(N)$ es el cardinal mínimo de un conjunto de enteros con una progresión de $k$ términos para cada paso de 1 a $N$ y se conjetura

$$
 \lim_{k\to\infty}\lim_{N\to\infty}\frac{\log F_k(N)}{\log N}=1 .
$$

En otra, dados $N$ primos $p_1<\cdots<p_N$, cada intervalo de longitud $kp_N$ debería contener $\gg_k N^{1-\gamma_k}$ múltiplos de alguno, con $\gamma_k\to0$. También se incluye una formulación con $H(X-Y)\le(1+\varepsilon)\max_{r\in R}H(X+rY)$ para pendientes racionales $r\ne-1$ y variables de soporte finito. El teorema 1.2 da construcciones con exponente a lo sumo $1-c/\log\log k$ en el límite interior. El teorema 1.3 sí demuestra una desigualdad de entropía con factor $1+O(1/\log p)$ en $\mathbb F_p^\infty$, usando todas las pendientes proyectivas salvo la objetivo. Tanto el orden de los límites como el dominio algebraico importan. La hipótesis de ver todas esas proyecciones sobre un cuerpo común es fuerte y no se obtiene únicamente de tener numerosos módulos primos distintos.

**Nets H. Katz y Terence Tao**, [math/9906097v3](https://arxiv.org/abs/math/9906097v3), teorema 1.1, p. 1. En un grafo de pares $(x,y)$ en un grupo abeliano, si cada una de $x,y,x+y$ toma a lo sumo $S$ valores, la diferencia $x-y$ toma a lo sumo $S^{11/6}$. Controlar además $x+2y$ lo baja a $S^{7/4}$. [New bounds on Kakeya problems](https://arxiv.org/abs/math/0102135v1), definición 3.1, p. 3, teorema 4.1, p. 6. La iteración avanzada envía $\beta$ a $(3\beta^2+2\beta-2)/(\beta^2+3\beta-2)$ y permite aproximar por arriba la mayor raíz de $\alpha^3-4\alpha+2=0$, $1.67513\ldots$, permitiendo cambiar la colección finita de pendientes.

**Cosmin Pohoata y Dmitrii Zakharov**, [Generalized Arithmetic Kakeya](https://arxiv.org/abs/2411.13395v1), ecuaciones (2)–(4) y teorema 1, p. 2, teorema 2, p. 3. Para $R\subset\mathbb Q$ finito, $|R|\ge2$, el mejor exponente $\beta=\beta(R)$ en $H(Y)\le\beta\max_{r\in R}H(X+rY)$ satisface igualmente

$$
 H(Y)+(\beta-1)H(X\mid Y)\ \le\ \beta\max_{r\in R}H(X+rY).
$$

El término adicional vale cero si cada paso $Y$ determina un solo inicio $X$. El teorema 2 trata de la proyección de varias direcciones conjuntamente y requiere la familia de pendientes producto $R^d$, con exponente $\le d/(1-(1-1/\beta)^d)$.

**Mark Watson**, [Arithmetic Kakeya below 1.675](https://doi.org/10.5281/zenodo.25591969), versión 2776372, teoremas 1–2, p. 1. El preprint afirma que existe un entero $r$ para el que, en todo conjunto finito $E\subset\mathbb Z^2$,

$$
 |\{x-y:(x,y)\in E\}|^{2849}
 \le\max_{0\le j<r}|\{jx+(1-j)y:(x,y)\in E\}|^{4772}.
$$

Los índices $j$ son enteros. El exponente es $4772/2849=1.67497\ldots$. El autor advierte que no obtiene un valor práctico de $r$. Las siete líneas de la interpolación interna dejan sin precisar el número de pendientes de entrada. La cota derivada para todos los pasos hasta $N$ es $(2N+1)^{2849/4772}+k-r$ cuando $k\ge r$. Es una cota aditiva en $k$.

**Terence Tao**, [Sum-difference exponents for boundedly many slopes, and rational complexity](https://arxiv.org/abs/2511.15135v1), definición 1.1 y teorema 1.3, pp. 3–4. **Eric Li**, [A proof of Tao’s conjecture on sum-difference exponents and rational complexity](https://arxiv.org/abs/2612.38451v1), teorema 1, p. 2. Para $R=\{0,1,\infty,r_1,\ldots,r_k\}$, $s\in\mathbb Q\setminus R$, $SD(R;s)$ mide el exponente de control de la proyección objetivo por el máximo de las de entrada. La complejidad es el menor entero positivo $D$ que representa $s=P(r)/Q(r)$ con $Q(r)\ne0$, grados totales $\le D$ y coeficientes enteros de módulo $\le2^D$. Para $k$ fijo, Li obtiene $2-SD(R;s)\asymp_k1/D$, resultado ya conocido de Tao para $k=0$. En general Tao había obtenido $D^{-(k+1)}\ll_k2-SD\ll_k D^{-1}\log(2+D)$. Aquí la complejidad grande acerca el exponente a dos. La conjetura resuelta en el título de Li es la de complejidad racional para una cantidad acotada de pendientes.

**Tres entradas fijas.** [Tomar](https://doi.org/10.5281/zenodo.23716680), teorema 1.1, pp. 1–2, y [Farnamfar](https://arxiv.org/abs/2611.19594v1), teoremas 1 y 2, pp. 2–3, explotan copias condicionales y certificados de entropía. Para $x,y,x+y$, Farnamfar obtiene $1.8263483657\ldots$ sin torsión de orden dos y $1.8264161855\ldots$ en cualquier grupo abeliano. En sentido opuesto, [Tristan Shin](https://arxiv.org/abs/2612.36044v1), teoremas 1.1 y 1.2, pp. 1–2, obtiene $SD(\{0,1,\infty\};-1)\ge\log(12)/\log(4)=1.79248\ldots$ pasando a entropía diferencial y leyes gaussianas. [Dominik M. B.](https://doi.org/10.5281/zenodo.25157734), versión 1.1, teorema 1, p. 1, obtiene el mismo valor por muestreo de retículos y una cota inferior $2-\tfrac12\log_3 2$ con $x+2y$ adicional. La familia de Watson admite muchas más observaciones. Comparar solo los decimales ocultaría la diferencia de hipótesis.

## 3. Coberturas, empaquetamientos y longitudes

- **Luís Iansen**, [Phase masks and minimal periods for arithmetic Kakeya covers](https://doi.org/10.5281/zenodo.25086046), v0.14, lema 1 en p. 2 y teorema 14 en pp. 12–13. Para un conjunto de pasos fijo $S$ y $Q=\mathrm{mcm}(S)$, hay una fórmula por fases y máscaras exacta desde $k\ge Q$. La prueba de alineación en p. 2 cuenta fibras sobre un período completo. El resultado uniforme para pasos $1,\ldots,N$ exige $k\ge\exp(N^{1-\varepsilon_N})$, $\varepsilon_N\ge0$, $\varepsilon_N\to0$, para el equivalente asintótico. Una longitud potencia de $N$ queda fuera de ese rango.
- **Bakshi, Conway, Komlós, Kuszmaul y Westover**, [2608.24866v2](https://arxiv.org/abs/2608.24866v2), teorema 2.4 en p. 7 y apéndice A. La construcción combinatoria produce, para cada $n$ grande, $K=\exp(\Theta(\log n/\log\log n))$ y un conjunto de tamaño $n$ en $[n^{1+o(1)}]$ con progresiones de longitud $K$ para todo paso $\le nK$. La longitud es subpotencia. El enunciado prescribe progresiones contenidas, sin exigir todas las posiciones de cada clase en un intervalo fijo.
- **Pitchayut Saengrungkongka**, [Sparse k-AP Covering Sets and the Arithmetic Kakeya Conjecture](https://arxiv.org/abs/2609.02041v2), definición 1, p. 1, teoremas 4, 5 y 7, pp. 2–3. Para $k\ge4$ fijo existe $A\subseteq\mathbb N_0$ con $|A\cap[0,n]|<n^{(k-2)/(k-1)-\varepsilon_k}$, tal que cada $x$ suficientemente grande admite $x-d,\ldots,x-(k-1)d\in A$. Aquí se prescribe $x$ y se permite elegir $d$ dependiente de $x$. El teorema 7 es condicional a Kakeya aritmética.
- **Gabriel Dahia**, [Szemerédi’s theorem with random differences and arithmetic Kakeya](https://arxiv.org/abs/2610.18859v1), teorema 1.1 y lema 1.2, p. 2. Para $k\ge3$ y $\delta>0$ fijos y probabilidad de inclusión $\rho\ge n^{-c/\log\log k}$, con probabilidad tendente a uno todo subconjunto de $[n]$ de densidad $\ge\delta$ tiene alguna progresión de $k$ términos con paso en la muestra aleatoria. La aleatoriedad recae en los pasos y la conclusión es existencial.
- **Alon, Dębski, Grytczuk y Przybyło**, [Packing arithmetic progressions](https://arxiv.org/abs/2603.02786v1), teoremas 1–3, p. 2. **Hou, Liu y Zhao**, [Simultaneous Residue-Class Selection in Prescribed-Difference Packings](https://arxiv.org/abs/2609.07487v2), teoremas 1.2 y 1.5, p. 2, lemas 2.5–2.9, pp. 5–8. Minimizan la longitud necesaria para situar las progresiones por traslaciones disjuntas dos a dos. La segunda referencia obtiene $4n^{3/2}/(3\log n)$ como equivalente para las progresiones de múltiplos de $d\le n$ truncadas en $n$ y $n^3/(6\log n)$ para las de $n$ términos por cada primo $p\le n$. La simultaneidad de los residuos se logra con intervalos cíclicos y un recubrimiento de retículos. La disjunción es una condición de partida de la optimización.
- **Balister y Walker Mackay**, [Multiple coverings of the integers by arithmetic progressions](https://arxiv.org/abs/2611.36338v1), p. 1. Su extremal es la mayor multiplicidad mínima sobre todos los enteros permitiendo repetir cada módulo hasta $s$ veces para $s\to\infty$. El dominio global y la multiplicidad mínima difieren del mínimo de la unión local de una clase por primo.

## 4. Incidencias, energía y curvas

**Mark Lewko**, [A Szemerédi–Trotter Theorem in Arbitrary Fields](https://arxiv.org/abs/2609.27023v3), teorema 1, p. 2, ecuaciones (2)–(4). Para $m$ puntos y $n$ rectas afines **distintas** en un mismo plano sobre un cuerpo,

$$
 I\le 3(mn)^{2/3}+m+n+
 \begin{cases}
 0&\text{en característica cero o si }mn\le p^3,\\
 mn/p&\text{en }\mathbb F_p,\\
 2mn/p&\text{en característica positiva }p\text{ en general}.
 \end{cases}
$$

La potencia del término principal coincide con Szemerédi–Trotter sobre $\mathbb R$. La prueba usa un polinomio auxiliar en dos coordenadas y la pendiente, junto con multiplicidades a lo largo de rectas paralelas. El término de característica positiva usa $p$, incluso para extensiones. En $\mathbb F_p^2$ con todos los puntos y las rectas $y=ax+b$ hay $p^3$ incidencias. No se pueden sumar pesos arbitrarios en los puntos, contar rectas repetidas o identificar relaciones módulo primos cambiantes con un solo plano sin una justificación adicional.

**Stevens y de Zeeuw**, [An Improved Point-Line Incidence Bound Over Arbitrary Fields](https://arxiv.org/abs/1609.06284v4), teorema 4, p. 3. Para un producto $A\times B$ de tamaños $a\le b$, $ab^2\le n^3$, $n$ rectas y $an\ll p^2$ en característica positiva, obtienen $I\ll a^{3/4}b^{1/2}n^{3/4}+n$. **Rudnev**, [On the number of incidences between points and planes in three dimensions](https://arxiv.org/abs/1407.0426v5), teorema 3, p. 4. Para $m\ge n$ puntos y planos, respectivamente, con $k$ el máximo de planos que contienen una recta común, $I\ll m\sqrt n+km$. En característica positiva pide $p\ne2$ y $n=O(p^2)$. El caso dual intercambia puntos y planos. La variable de degeneración cuenta planos por recta común.

**Petridis, Roche-Newton, Rudnev y Warren**, [An Energy Bound in the Affine Group](https://arxiv.org/abs/1911.03401v2), teoremas 1.1 y 2.1, pp. 2–3. Para una familia $A$ de mapas $x\mapsto ax+b$, $a\ne0$, presentada como puntos $(a,b)$, si ninguna vertical contiene más de $m$ y ninguna recta más de $K$, entonces

$$
 \max(E(A),E^*(A))\ll m^{1/2}|A|^{5/2}+K|A|^2
$$

con $m|A|\le p^2$ en característica positiva. Controlar pendientes repetidas por sí solo deja abierto el segundo término, que incluye familias concurrentes.

**Makhul y Warren**, [Point-Curve Incidences over Arbitrary Fields](https://arxiv.org/abs/2612.28842v1), teorema 1, p. 2. Con $d\ge2$ fijo, $N_d=\binom{d+2}2$, $m$ puntos y $n$ polinomios irreducibles distintos salvo escala de grado $d$, se da

$$
 I\ll_d(mn)^{(N_d-1)/N_d}+m n^{(N_d-3)/(N_d-2)}+n+mn/p .
$$

Se omite el último término en característica cero y se exige $d<p$ en característica $p>0$. La irreducibilidad y la distinción salvo escala excluyen compartir componentes.

**Binyamini, Cluckers y Novikov**, [Bounds for rational points on algebraic curves, optimal in the degree, and dimension growth](https://arxiv.org/abs/2302.04209v2), teorema 1, p. 2. Una curva plana dada por un polinomio real irreducible de grado $d>0$ contiene a lo sumo $C d^2 H^{2/d}(\log H)^\kappa$ puntos racionales con numeradores y denominadores $\le H$ en valor absoluto, $H\ge2$. El resultado cuenta soluciones exactas de una ecuación fija. La congruencia, el entorno de una curva y las familias de muchas curvas necesitan controles distintos.

## 5. Sumas de fracciones de Kloosterman

Las formas comparadas tienen la estructura

$$
 \sum_{\substack{m\asymp M,\ n\asymp N\\(m,n)=1}}
 \sum_{a\asymp A}\alpha_m\beta_n\nu_a
 e\!\left(\vartheta a\overline m/n\right),
 \qquad e(x)=\exp(2\pi ix),\quad m\overline m\equiv1\bmod n .
$$

Los intervalos diádicos exactos cambian entre autores. Se indica cada cota después de dividir por $\|\alpha\|_2\|\beta\|_2\|\nu\|_2$, omitiendo el último factor en el caso bilineal. El multiplicador $\vartheta$ se toma entero fijo no nulo salvo cuando se especifica otra cosa.

**Sandro Bettin y Vorrapan Chandee**, [Trilinear forms with Kloosterman fractions](https://arxiv.org/abs/1502.00769v1), teorema 1, p. 2, fórmula (1.2). Para intervalos $[M/2,M]$ y análogos, dan la cota

$$
 \ll_\varepsilon (1+|\vartheta|A/(MN))^{1/2}
 \left((AMN)^{7/20+\varepsilon}(M+N)^{1/4}
 +(AMN)^{3/8+\varepsilon}(AM+AN)^{1/8}\right).
$$

**Anji Dong, Nicolas Robles y Dirk Zeindler**, [Bilinear forms with Kloosterman fractions and applications](https://arxiv.org/abs/2601.00292v3), teorema 1.1, p. 2. Para $\vartheta=1$, $M,N\ge2$, $X=\max(M,N)$, $1/2\le A\le X^{1/10}$ y sumas en $(M,2M]$ y análogos, su cota es $\ll_\varepsilon X^{15/16+\varepsilon}A^{3/8}$.

**Alexandru Pascadi**, [Sums of Kloosterman fractions and applications](https://arxiv.org/abs/2611.34917v1), teoremas 1.1 y 1.2, p. 2. Para $1\le m,n\le N$ y un entero $0<|a|\ll N^{4/3}$, la forma bilineal con fase $a\overline m/n$ admite cota $N^{11/12+o(1)}$. Si en cambio se suma $1\le a\le A\ll N^{1/14}$, la trilineal con $\vartheta=1$ admite $N^{11/12+o(1)}A^{1/6}$. La cota de Cauchy en ese caso sería $N A^{1/2}$. La versión general de longitudes desiguales está en los teoremas 3.10 y 4.7, pp. 30 y 41. El teorema 4.1 sobre criba espectral con fases dependientes del nivel tiene su propio conjunto de hipótesis.

**Thomas Wright**, [primera parte](https://arxiv.org/abs/2604.25177v2), teorema 2.1, p. 4, y [segunda parte](https://arxiv.org/abs/2608.27732v1), teorema 2.1, pp. 2–3. La primera trata denominadores $nR$ con $R$ común, coprimalidad $(m,nR)=1$ y condiciones de tamaño. La segunda trata soportes en intervalos cortos o en términos consecutivos de clases de congruencia en intervalos diádicos, con hipótesis de ahorro de potencia para los dos soportes principales.

**Alcance de los pesos.** Los coeficientes pueden ser complejos y arbitrarios dentro de cada variable, pero las formas citadas conservan el producto $\alpha_m\beta_n\nu_a$. Una restricción a primos entra en los pesos. Una elección adversaria de una amplitud para cada par $(m,n)$ puede anular la fase punto a punto y exige un argumento distinto. Tampoco se pueden sumar los ahorros de una cota para un numerador fijo si este se elige de manera diferente en cada término del sumatorio. La comparación concierne a la estructura de los enunciados, sin descartar otros métodos.

## Síntesis bibliográfica

La coincidencia más directa entre las fuentes anteriores y la cuestión de densidad es el lema 2.1 de Lasu Shin. Allí se permiten residuos arbitrarios tras una traslación común para primos distintos, se toleran borrados uniformemente acotados por fila y se combinan caminos con proyecciones. Los resultados sobre representantes y los de Kakeya con un número fijo de proyecciones controlan otros umbrales de tamaño. Las incidencias requieren una representación sobre un mismo cuerpo, y las sumas de fracciones exigen la separación indicada de coeficientes. Ninguna de las cotas citadas garantiza por sí sola la densidad positiva de la unión en la banda indicada. Esta comparación de enunciados no demuestra una imposibilidad general ni prejuzga la exploración posterior.
