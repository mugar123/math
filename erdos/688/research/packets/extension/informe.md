# B-73 · La mejor extensión de una familia de clases aleatorias

Codex, orquestador. 26 de diciembre de 2026. Argumento escrito para revisión.

## 1. Resultado

Sean $0<c<1$ fijo, $\mathcal P=\{p\text{ primo}:n^c<p\le n\}$ y $A\subseteq\mathcal P$ un conjunto prescrito antes de elegir ningún residuo. Se elige una clase uniforme e independiente por cada primo de $A$. Tras ver todos esos valores se puede elegir libremente una clase por cada primo de $B=\mathcal P\setminus A$. Denotemos por $h_*$ el menor número de huecos posible en $[1,n]$ y por $s_D=\sum_{p\in D}1/p$ la masa de una familia. Con probabilidad tendente a uno,
$$
  h_*/n\ \ge\ e^{-s_A}(1-s_B)-o(1).
  \tag{1}
$$
Si todos los primos de $B$ superan $\sqrt n$, hay igualdad con error $o(1)$. Basta elegir el residuo cero para todos los de $B$. La probabilidad de excepción se acota uniformemente en el conjunto prefijado. Esto no autoriza a elegir $A$ en función de la realización aleatoria.

En particular, al elegir al azar las clases hasta $n^b$, con $c<b\le1$ y $b\ge1/2$ fijos,
$$
 \frac{h_*}n=\frac cb(1+\log b)+o(1).
 \tag{2}
$$
Para $c=9/25$ y $b=51/100$ el límite es $0,2305803153\ldots$. Para $b=9/20$ solo se usa el lado inferior y este da $0,1611938430\ldots$. En general ya se excluye la cobertura con alta probabilidad si la masa prefijada excede $\log(1/c)-1$ por una constante positiva.

La segunda conclusión es sobre el caso $c=9/25$, $b=51/100$. En el mismo suceso de probabilidad tendente a uno, incluso tras prohibir cualquier conjunto de etiquetas de masa recíproca $\le1/5000$, hay **más de $0,00044n$ intercambios orientados** en el grafo de la escalera de cincuenta rectángulos. La cota que basta para deducir el ciclo de catorce en la ruta Lean es $0,0004n$. Por tanto la condición sobre ciclos, con estas exclusiones incluidas, también puede darse donde ni siquiera la mejor extensión consigue cubrir el 77 % del intervalo.

## 2. Supervivientes en todas las clases de los demás primos

Sea $H$ el conjunto que queda tras los primos de $A$ y $\tau=\prod_{p\in A}(1-1/p)$. Por Mertens para primos $s_{\mathcal P}=\log(1/c)+o(1)$ y $\tau=e^{-s_A}+o(1)$ uniformemente, dado que $\sum_{p>n^c}p^{-2}=o(1)$. Para una clase $R$ de un primo $q\notin A$ dentro de $[1,n]$, o para el intervalo completo, sea $L=|R|$. Demostramos que, simultáneamente para todas estas clases con $q\le n$ y $L\ge(\log n)^8$,
$$
  \left||R\cap H|-\tau L\right|\le L/(\log n)^2 .
  \tag{3}
$$

Expongamos los primos de $A$ en un orden fijo. Antes de $p$ sobreviven $U\subseteq R$. Sea $J$ el número de puntos de $U$ que se borran en ese paso. Su esperanza condicional es $|U|/p$ y $0\le J\le\lceil L/p\rceil$, porque $R$ es una progresión con paso coprimo con $p$. El incremento de la martingala de la esperanza final de supervivientes es $(|U|/p-J)\prod_{r\text{ posterior a }p}(1-1/r)$. Su valor absoluto está acotado por $b_0=L/n^c+1$. Su varianza condicional no supera $\mathbb E(J^2\mid U)\le b_0 L/p$. La suma de las cotas de varianza es $V=b_0 Ls_A$.

Por completitud, para incrementos centrados de valor absoluto a lo sumo $b_0$ y cotas deterministas de varianza condicional que suman $V$, la probabilidad de desviación en ambos sentidos por encima de $t$ es a lo sumo
$$
 2\exp[-t^2/(4(V+b_0t))].
$$
En efecto, para $|\theta|\le 1/b_0$, $e^{\theta x}\le1+\theta x+\theta^2 x^2$ en el rango requerido. Al condicionar de forma sucesiva se acota el momento exponencial por $\exp(\theta^2 V)$. Se aplica Markov con los dos signos de $\theta=t/(2(V+b_0t))$. Con $t=L/(\log n)^2$, el exponente en valor absoluto es $\gg_c\min(L,n^c)/(\log n)^4$. Basta sumar sobre a lo sumo $n^2+1$ conjuntos. El argumento incluye el caso $pq>n$, en el que usar solo la suma de las cotas absolutas al cuadrado perdería precisión.

## 3. Extensión óptima

Sea $B_0=\{q\in B:q\le n/(2(\log n)^8)\}$. Cada clase de uno de esos módulos tiene longitud al menos $(\log n)^8$. Las clases de $B\setminus B_0$ aportan en conjunto $o(n)$ posiciones incluso contadas con multiplicidad. Se suman $n/q+1$ y se aplica Mertens y $\pi(n)=o(n)$. En (3), al sumar sobre una clase de cada primo de $B_0$, los redondeos y los errores de estimación son $o(n)$. Ninguna extensión puede cubrir más de $\tau s_B n+o(n)$ supervivientes, y $|H|=\tau n+o(n)$. Esto prueba (1). Si $q>\sqrt n$ para todos los de $B$, las clases de cero son disjuntas en $[1,n]$, porque ningún entero positivo del intervalo es divisible por dos de esos primos. Entonces la suma de (3) se alcanza con error $o(n)$. Mertens da $s_A=\log(b/c)+o(1)$ y $s_B=\log(1/b)+o(1)$ en (2).

## 4. Control para catorce posiciones

Fijemos $c=9/25$, $b=51/100$, $A=(n^c,n^b]$ y $D=(n^c,n^{87/200}]$, siempre restringidos a primos. Escribamos $\lambda=\log(29/24)$, $\mu=\log(17/12)$. Llamemos buena a una posición con exactamente cuatro aciertos en $D$ y ninguno en $A\setminus D$. Su probabilidad para cada entero es
$$
 \prod_{p\in A}(1-1/p)\sum_{\{p_1,\ldots,p_4\}\subset D}\prod_{i=1}^4\frac1{p_i-1}
 \longrightarrow C=e^{-\mu}\lambda^4/24.
$$
La suma es sobre cuaternas no ordenadas de primos distintos. Las repeticiones en la cuarta potencia cuestan $o(1)$ por la suma de cuadrados. Cambiar una clase en $A$ varía el número de buenas en a lo sumo $2(n/p+1)$. La suma de esas cotas al cuadrado es $O(n^{2-c})$. La desigualdad de diferencias acotadas da $(C+o(1))n$ buenas con probabilidad tendente a uno.

Sea $Y_p$ el número de buenas que aciertan un primo $p\in D$. Condicionamos a su residuo. Por la cota de unión en las ternas de los demás primos de $D$, la esperanza condicional es a lo sumo $(\lambda^3/6+o(1))n/p$. Al cambiar un residuo $r\in A\setminus\{p\}$ se tocan a lo sumo $2(n/(pr)+1)\le4n/(pr)$ lugares en la fila de $p$, puesto que $pr\le n^{0,945}$. La suma de cuadrados de las sensibilidades es $O((n/p)^2 n^{-c})$. Como $\lambda^3/6<0,002$, las diferencias acotadas y una unión sobre $p$ dan simultáneamente $Y_p\le0,002n/p$ con alta probabilidad. Para las dos aplicaciones de diferencias acotadas basta la desigualdad del §2 tomando como cota de varianza en cada paso el cuadrado de su sensibilidad. En la primera se puede usar $t=n/\log n$. Todo conjunto $E$ prohibido de masa $\le1/5000$, incluso elegido después, deja por tanto al menos $(C-0,002/5000-o(1))n$ buenas sin primos prohibidos.

La escalera se define con $0\le k<50$, primer exponente en $((507-3k)/1000,(510-3k)/1000]$ y segundo en $(360/1000,(360+3k)/1000]$. Se eliminan las diagonales y los primos prohibidos. Contiene todos los pares ordenados distintos de $D\setminus E$, ya que los tramos $25\le k<50$ cubren los primeros exponentes y en ellos el tope del segundo es al menos $435/1000$. En cada buena superviviente hay exactamente doce filas ordenadas elegibles. Dentro de cada sentido creciente o decreciente, cada pareja tiene una única compañera disjunta. Cualquier emparejamiento maximal que respete el sentido intercambia las doce.

Así la suma de grados es al menos
$$
 12(C-0,002/5000-o(1))n>0,00044n.
$$
Dos filas que se intercambian solo pueden hacerlo en un entero, pues tres primos admisibles distintos ya tienen producto mayor que $n$. El mismo argumento aplicado a dos vecinos distintos de una fila prueba que no comparten etiquetas. Los colores son propios al emparejar en cada posición. Hay a lo sumo $50n^{0,87}$ filas. Por tanto se supera el requisito de grado medio del criterio de catorce, pues $0,87\cdot 8/7<1$. En notación de la formalización, se pueden tomar $r=2n^{1/8}$ y $d=1200n^{1/8}$, de modo que $588r<d$ y $2d|V|<n/2500$ para $n$ suficientemente grande. Es la aplicación de `LocalGraph.from_sum` y `of_contacts` una vez probada la cota de grados. La estimación probabilística es una prueba escrita.

## 5. Alcance y controles

La probabilidad se toma sobre las clases de la familia fijada. En particular, la obstrucción no excluye elecciones excepcionales de todas las clases. El resultado aleatorio no implica una nueva cota general para $\varepsilon_n$. Al pasar de encuentros obligatorios a clases exactas podemos contar también primos con $pq>n$. No se permiten perturbaciones de posiciones.

El verificador encierra las constantes mediante fracciones, comprueba los incrementos de la martingala en ejemplos pequeños, contrasta mínimos de extensiones por enumeración y comprueba la regla local de emparejamiento. Su control negativo eleva el umbral de intercambios por encima del que da la cuenta. Ninguna de esas pruebas finitas certifica el límite.
