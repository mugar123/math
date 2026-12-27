# B-138 · La misma lista exacta de huecos desde el corte dos

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión conjunta con la construcción de B-136.

## 1. Resultado

Sean $L=\log n$, $Q=n/L$, $z_0=\lfloor\exp(L^{7/10})\rfloor$ y $g=\lfloor n\exp(-5\sqrt L)\rfloor$. Para todo entero $n$ suficientemente grande existe una sola familia de clases, una por cada primo **impar** hasta $n/2$, con la propiedad siguiente. Para **todo** corte real $y\in[2,z_0]$, si solo se usan las clases de los primos $y<p\le n/2$, el conjunto de todos los puntos que quedan es el mismo $H_0\subseteq[1,n]$ y
$$
 F(H_0)=|H_0|,\qquad F(H_0)-I(H_0)=g.
$$
Los óptimos se refieren a todos los primos de $(n/2,n]$, con una unidad por primo y crédito máximo uno por punto. Se trata de la pérdida en presencia de una asignación dada de clases inferiores. Se pueden cambiar esas clases al estudiar la cobertura óptima del #688.

La demostración adapta [B-136](../residuoexacto/informe.md), que usa el corte $z_0$. Para que al bajarlo se conserve la lista entera bastará que todos sus puntos, en las coordenadas trasladadas de la construcción, eviten la clase cero de los primos impares hasta $z_0$. Una parte de la lista ya cumple esa condición. Para el resto modificamos las etiquetas y la elección de las traslaciones.

## 2. Etiquetas sin ceros

Se mantienen los intervalos, la traslación $u=i-D$, $D=\lfloor n/200\rfloor$, y los parámetros $b=\lceil4 L^{2/5}\rceil$, $T=\lceil\exp(L^{2/5})\rceil$ y $Z=\lfloor n^{4/5}\rfloor$ de B-136. Sea $\mathcal B$ el conjunto de los primeros $b$ primos a partir de cinco y sea
$$
 M=6\prod_{p\in\mathcal B}p.
$$
Sigue siendo $\log M=o(\sqrt L)$. Como antes, elegimos la clase reducida $r$ que más primos contiene en la ventana indicada de B-136. No se prescribe $r$ antes de contar.

Para cada subconjunto $U\subset\mathcal B$ de tamaño $\lfloor b/2\rfloor$ damos al extremo bajo el residuo $t_U$ determinado por
$$
 t_U\equiv1\pmod2,\qquad t_U\equiv r\pmod3,\qquad
 t_U\equiv\begin{cases}
  2r\pmod p & p\in U,\\
  r\pmod p  & p\in\mathcal B\setminus U .
 \end{cases}
$$
El residuo alto es $t_U+r$. Los dos son no nulos en todos los divisores primos **impares** de $M$. Para etiquetas diferentes $U,V$, un primo de $U\setminus V$ divide $(t_V+r)-t_U$ y uno de $V\setminus U$ divide el cruce en sentido contrario. La paridad, disjunción y divisibilidad de los cruces de B-136 §2 se preservan. Así se aplican sin cambios las familias y ventanas del §3 de dicho informe. En particular las traslaciones permitidas para cada copia forman una progresión de paso $M$ con al menos $Z/(2M)$ términos. Cada objeto de la copia consta de $r_0\le4$ puntos que se trasladan por una misma cantidad y tienen los residuos bajo y alto prescritos.

## 3. Criba de las traslaciones

Para un objeto concreto, si el desplazamiento se elige uniformemente en la progresión de su copia, la probabilidad de que ningún punto sea múltiplo de ningún primo impar hasta $z_0$ es
$$
 \gg (\log z_0)^{-4}.                                               \tag{1}
$$
El efecto de los primos de $M$ ya se resolvió por las etiquetas. Cada otro primo $p\le z_0$ tiene $p\ge5$ y prohíbe a lo sumo cuatro clases del índice de la progresión. El producto de proporciones locales de admisión es al menos
$$
 \prod_{5\le p\le z_0}(1-4/p)\gg (\log z_0)^{-4}
$$
por Mertens y la convergencia del producto de los cocientes con $(1-1/p)^4$. Basta también la cota elemental $\sum_{p\le x}1/p\le\log\log x+O(1)$. Truncamos inclusión y exclusión en el mayor orden impar $j\le L^{3/10}/4$. El error en proporción en el producto independiente no excede $(4\sum_{p\le z_0}1/p)^{j+1}/(j+1)!$ por Bonferroni, menor que toda potencia fija de $1/L$ para $n$ grande. En los recuentos por la progresión, un producto de $k$ primos tiene error de redondeo a lo sumo $4^k$ por el teorema chino del resto. El coste total es a lo sumo $(4z_0)^{j+1}<n^{1/3}$, despreciable frente a $Z/(2M)$ dividido por cualquier potencia fija de $L$. Esto prueba (1), uniformemente en el objeto y la copia.

No necesitamos una traslación que salve de golpe todos los objetos de una copia. Elegimos las traslaciones independientemente entre copias y grupos. Para cada objeto vamos guardando, en orden, sus versiones que pasan la prueba de (1) y cuyos soportes $B(V)$ del §4 de B-136 no tocan los de las versiones del mismo objeto ya guardadas. Se calculan esos soportes solo con los primos ordinarios **mayores** que $z_0$. La probabilidad condicional de un encuentro con soportes previos, antes de exigir que pase la criba, sigue siendo a lo sumo
$$
 O(T L^{3/10}(1/z_0+M/Z))=o(L^{-4}).
$$
En efecto se tienen a lo sumo $68TL^{3/10}$ primos previos y a lo sumo 68 enteros trasladados a comprobar, con paso invertible en todos ellos. Por tanto, dado cualquier pasado, la probabilidad de guardar la versión siguiente es al menos $a=L^{-4}$ para $n$ grande.

Si $X$ cuenta los éxitos de las $T$ copias del mismo objeto, por esperanza condicionada aplicada sucesivamente se obtiene $\mathbb E e^{-X}\le(1-(1-e^{-1})a)^T$. Luego
$$
 \Pr(X\le aT/2)\le\exp(-(1/2-e^{-1})aT).
$$
Hay $O(n)$ objetos y $aT/L\to\infty$. Se fijan las traslaciones que dan al menos $aT/2$ versiones buenas con soportes disjuntos a **cada** objeto.

## 4. Elección de las demás clases

Primero se construye la lista exacta con el corte $z_0$ sin utilizar ninguna clase de los primos menores. En la elección aleatoria de las clases ordinarias del §4 de B-136 se sustituye la probabilidad de que falte una versión superviviente por la cota
$$
 \exp(-aT\rho/2),\qquad \rho=(3L^{-4}/4)^{68 L^{3/10}}.
$$
Todavía $\log(aT\rho)\sim L^{2/5}$ y la unión de todos los fallos tiene probabilidad $o(1)$. La esperanza para los demás supervivientes y para las pérdidas de primos y dobles de primos no depende de la elección de traslaciones. Se aplican íntegramente el final del §4 y los §§5–6 de B-136. Se obtiene la misma cuenta exacta. Cada punto activo de la lista está en una versión guardada y satisface (1) en el sentido de evitación de todos los múltiplos indicados. Los únicos puntos adicionales son primos mayores que $0{,}400 n$ o sus dobles. También evitan todos los primos impares hasta $z_0$.

Por último para cada primo impar $p\le z_0$ elegimos en coordenadas originales la clase de $D$, es decir, la clase cero en las coordenadas trasladadas. Estas clases no eliminan ningún punto de $H_0$. Cualquier subfamilia deja exactamente la misma lista, pues todos los puntos ajenos a ella ya estaban cubiertos con los primos $z_0<p\le n/2$. Esto prueba el enunciado simultáneo. No afirmamos la misma conclusión al imponer también el primo dos.
## 5. Control finito

El [programa](verificar.py) comprueba primero las restricciones de los residuos no nulos y los cruces para cuatro clases y veinte etiquetas por clase. En segundo lugar utiliza los ciclos finitos de B-136 con dos desplazamientos y dos valores de $z_0$ elegidos para la prueba. En cada caso se borran con la reserva todos los lisos con signo, y también los múltiplos adicionales que no se usan de las bases de los ciclos. Los primos especiales se eligen desde el centro de la reserva para conservar las dos franjas de los extremos.

| $n$ | $D$ | $z_0$ | Lisos con signo en el intervalo | $F$ | $I$ | Lista idéntica en los cortes |
|---:|---:|---:|---:|---:|---:|---|
| 1 000 000 | 10 000 | 3 | 208 | 36 968 | 36 966 | 3 y 2 |
| 2 000 000 | 25 641 | 5 | 801 | 70 447 | 70 444 | 5, 3 y 2 |

Se recalculan las clases sobre las posiciones originales y se comprueba la igualdad de las listas al añadir cada primo. La enumeración de todas las diferencias candidatas usa la paridad y el hecho de que los puntos están en $[1,n]$ en coordenadas originales. En las coordenadas trasladadas, el programa comprueba que todos los bajos de la lista son positivos impares. Para los primos altos las diferencias útiles solo pueden ir de esos bajos a pares de la mitad superior. Se comprueba la igualdad del grafo con el de ciclos y el óptimo de cada bloque por enumeración. El control adversario altera la clase de un primo pequeño para que toque un punto protegido. Los parámetros finitos no proceden de las fórmulas asintóticas.
