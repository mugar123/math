# A · Primos trasladados con un divisor marcado

28 de diciembre de 2026. Revisión de estrategia de Erdős 688. **Propuesta para decidir, con una implicación condicional.** Ningún resultado citado establece la nueva desigualdad.

## 1. Objetivo de criba

Para $`M`$ entero grande escribo $`L=\log M`$ y tomo dos familias de primos

```math
 {\cal Q}=(M^{.583},M^{.590}]\cap\mathbb P,\qquad
 {\cal D}=(M^{.38},M^{.39}]\cap\mathbb P.
```

Sus masas recíprocas $`s_M,t_M`$ tienden a $`s=\log(.590/.583)`$ y $`t=\log(.39/.38)`$. Sea $`E\subset (M,3M]\cap\mathbb P`$, con $`|E|\le 10^{-9}M/L`$. Para cada $`q`$ se permite una clase $`B_q\notin\{0,1\}\pmod q`$, elegida tras ver $`E`$, común a **todos** los $`d`$. Pongo

```math
 E_d=\{m:1+dm\in E\},\qquad
 R_{dq}=\frac{dqL}{M}\#\{m\in E_d:m\equiv (B_q-1)\bar d\pmod q\}.
```

La barra denota el inverso módulo $`q`$. Pido intentar la siguiente cota unilateral uniforme para $`M`$ suficientemente grande.

```math
 \frac1{s_Mt_M}\sum_{d\in{\cal D}}\sum_{q\in{\cal Q}}
       \frac{\mathbf 1_{R_{dq}\ge 1/4}}{dq}
 \le 10^{-3}. \tag{A}
```

Una entrada que alcanza el umbral exige al menos $`M/(4dqL)`$ primos reales en una progresión con $`\asymp M/(dq)`$ posiciones, entre escalas $`M^{.020}`$ y $`M^{.037}`$. Cada $`\ell\in E`$ admite a lo sumo dos marcas $`d`$, pues el producto de tres excede $`3M`$. El divisor obliga a conservar el mismo numerador $`B_q-1`$ al variar el módulo auxiliar $`d`$. Un adversario puede escoger tanto el conjunto como los numeradores. La forma con un máximo por $`q`$ **fuera** de la suma sobre $`d`$ es equivalente.

## 2. Cuánto ganaría (A)

La [transferencia B-356, §1 (1)](../../../erdos/688/research/packets/umbral_general_lean/informe.md) está probada. Para usarla aquí basta que toda unión $`U\subset[1,M]`$ de una clase $`X_q=\{x\in[1,M]:x\equiv z_q\pmod q\}`$ por cada $`q\in{\cal Q}`$ tenga al menos $`10^{-13}M`$ elementos. La cota resultante sería

```math
 \limsup_n\varepsilon_n
 \le \exp\left(-1-10^{-13}\log\left(e\cdot\frac{.583}{1.583}\right)\right)
 \lt 1/e. \tag{A1}
```

El margen es muy pequeño. La elección de constantes permite absorber una criba superior elemental.

Supóngase $`|U|\le10^{-13}M`$. Para $`M\le h\le2M-1`$ entero pongo $`E_h=(h+U)\cap\mathbb P`$, $`B_q=z_q+h\bmod q`$. Anulo las entradas con clase 0 o 1. Para las demás, contar $`m`$ equivale exactamente a contar $`x\in X_q`$ tales que $`x+h`$ es primo y $`d\mid x+h-1`$. Con medias uniformes en $`h`$,

```math
 \mathbb{E}_h |E_h|=(1+o(1))|U|/L,\qquad
 \mathbb{E}_h T_h=1+o(1),\qquad
 T_h=\frac{1}{s_M t_M}\sum_{d,q}\frac{R_{dq}(E_h,B)}{dq}. \tag{A2}
```

La primera igualdad se sigue del teorema de los números primos. Para la segunda se usa Bombieri–Vinogradov **solo en los módulos $`d`$** y sin la máscara $`E`$. Uniformemente para $`1\le x\le M`$ da

```math
 \frac1M\sum_{M\le h\lt 2M} \mathbf 1_{x+h\in\mathbb P}
     \sum_{d\in{\cal D}:d\mid x+h-1}1
    =\frac{t_M+o(1)}{L}.
```

En [DHJ Polymath, definición 2.1, afirmación 2.2 y teorema 2.3, pp. 5–6](https://arxiv.org/pdf/1407.4897v4#page=6) basta nivel $`.4`$. Para cada extremo se descompone en intervalos diádicos hasta escala $`M^{.99}`$, donde $`.99\cdot.4\gt.39`$. El resto cuesta $`O(M^{.99}L)`$ con peso de von Mangoldt, por el máximo de dos divisores salvo en 1, cuyo peso es cero. Las potencias de exponente al menos dos cuestan $`O(\sqrt M L^2)`$. En la diferencia de extremos los primos tienen logaritmo $`L+O(1)`$ y $`\sum_d1/(d-1)=t_M+o(1)`$. Al sumar sobre $`q\in{\cal Q}`$ y $`x\in X_q`$ se usa $`\sum_q|X_q|=Ms_M+O(\#{\cal Q})`$. Las clases anuladas excluyen $`O(M/q+1)`$ traslaciones por $`q`$ y cuestan en (A2) a lo sumo

```math
 O\left(\frac{L}{M}\sum_q |X_q|(1/q+1/M)\right)=o(1).
```

Siempre $`R_{dq}\le400`$ para $`M`$ grande. En efecto, la variable $`j`$ en $`\ell=r+jdq`$ con clase reducida vive en un intervalo que puede ampliarse a longitud $`Y=\lceil 3M/(dq)\rceil+1`$. Para cada primo hasta $`Z=\sqrt Y/\log Y`$ evita una clase, pues $`Z\lt d,q,M`$. Por [Ramaré, corolario 1.1 y (1), p. 1](https://arxiv.org/pdf/2609.25879v1#page=1), con traslación del intervalo de índices para cumplir el requisito del origen y con $`V=Y/\log Y`$, el recuento es a lo sumo

```math
 \frac{(1+o(1))Y}{\sum_{k\le Z}\mu^2(k)/\varphi(k)}
 \le (2+o(1))Y/\log Y .
```

El denominador domina la suma armónica hasta $`Z`$ agrupando por radical. De $`\log Y\ge .020L`$ sale $`R_{dq}\le 300+o(1)`$.

Markov da una fracción de $`h`$ excepcionales a lo sumo $`10^{-4}+o(1)`$ para el presupuesto de $`E_h`$. En los restantes, completar arbitrariamente con clases permitidas las entradas anuladas solo aumenta la fracción de (A). Por (A) se tendría $`T_h\le1/4+400\cdot10^{-3}`$. Incluyendo los excepcionales resulta $`\mathbb E_h T_h\le .69+o(1)`$, contradicción. Basta también la variante cualitativa de (A) en que $`|E|=o(M/L)`$ implique una fracción $`o(1)`$, con una ganancia entonces sin especificar. Si la densidad mínima de unión tuviese límite inferior cero, se repetiría el argumento en la subsucesión correspondiente, tomando como umbral para $`|E_h|L/M`$ la raíz de $`|U|/M`$.

## 3. Primer ensayo refutable

Tomar **solo** $`{\cal B}=(M^{.385},2M^{.385}]\cap\mathbb P`$, con masa $`t_{\cal B}=\sum_{d\in{\cal B}}1/d`$. Se conserva toda $`{\cal Q}`$. Preguntar por

```math
 \sum_{d\in{\cal B},q\in{\cal Q}}\frac{\mathbf 1_{R_{dq}\ge1/4}}{dq}
 \le .0005\,s_M t_{\cal B}
       +\frac{40L}{M}\sum_{d\in{\cal B}}|E_d| . \tag{A3}
```

Si el mismo mecanismo fuese uniforme al mover el origen del bloque por la franja completa, sumar daría (A), pues $`.0005+80\cdot10^{-9}/(st)\lt.001`$. El último bloque incompleto pesa $`o(1)`$. Un éxito aislado en el exponente .385 no se transfiere.

Hay un control negativo para el diseño. Omitir el segundo término de (A3) sería falso. Tomar todos los primos del intervalo con algún $`d\in{\cal B}`$ dividiendo $`\ell-1`$. Por el mismo teorema de Bombieri–Vinogradov, ahora con error $`o(M/L^2)`$, este conjunto tiene tamaño a lo sumo $`(2+o(1))t_{\cal B}M/L=o(M/L)`$. Si se elige $`B_q`$ uniformemente entre las $`q-2`$ clases, la media ponderada de $`R_{dq}`$, normalizada por $`s_Mt_{\cal B}`$, es $`2+o(1)`$. En efecto cada par $`d,\ell`$ pierde solo los $`q`$ que dividen $`\ell-1`$, a lo sumo uno, de masa $`o(1)`$. Por la cota 400 se supera .0005 en la fracción de entradas al menos para una elección. Esta elección aleatoria solo prueba que el control sin presupuesto sería incorrecto.

En el otro extremo, si los $`B_q`$ proceden de a lo sumo diez centros enteros del intervalo, salvo los propios centros cada $`\ell`$ acierta a lo sumo diez clases, porque $`qq'\gt2M`$ para primos distintos. Por tanto $`\mathbf 1_{R_{dq}\ge1/4}\le4R_{dq}`$ da el coste 40. Los centros suman $`O(L\#{\cal Q}/M)=o(t_{\cal B})`$ usando las dos marcas máximas. La primera falsación que intentaría es fragmentar los centros, con una cantidad creciente y con los mismos numeradores para todos los $`d`$.

Como intento de prueba de (A3), detectar la congruencia por caracteres aditivos y buscar, para $`e_q(y)=\exp(2\pi i y/q)`$ y $`u_q=B_q-1`$, una cota para la **suma con signo**

```math
 \Re\sum_{q\in{\cal Q}}\frac1q\sum_{1\le h\lt q}
     \sum_{d\in{\cal B}} e_q(-h u_q\bar d)
          \sum_{m\in E_d}e_q(hm)
 \le (10-s_M)\sum_{d\in{\cal B}}|E_d|
       +.000125\,s_M t_{\cal B} M/L. \tag{A4}
```

Es suficiente por la cota mediante $`4R_{dq}`$ al reponer el armónico cero. El posible margen aritmético es $`M^{.385}\gg\sqrt q`$ para la suma de inversos. La traba exacta es que los $`d`$ son primos y el polinomio en $`m`$ varía con $`d`$. Completar la suma de inversos sin ese peso no prueba nada sobre (A4). Tampoco hay que exigir (A4) si solo falla por entradas por debajo del umbral de (A3). Abandonaría esta vía si solo se logra pasar a valores absolutos por $`d`$, o promediar primero en la traslación. Esa media, hecha sobre la muestra que construimos, devuelve exactamente (A2) y el problema de la unión inicial.

## 4. Qué dicen las fuentes primarias y el archivo

* [Erdős y Ruzsa, *On the Small Sieve I*, p. 386, teorema 1 y problema 2](https://users.renyi.hu/~p_erdos/1980-29.pdf#page=2) distinguen la densidad de supervivientes con clases cero del problema con clases libres. [Filaseta, Ford, Konyagin, Pomerance y Yu, teorema A, p. 5](https://arxiv.org/pdf/math/0507374v3#page=5) garantizan densidad periódica libre con mínimo $`N`$ grande y suma recíproca a lo sumo $`c\log N\log\log\log N/\log\log N`$ para $`c\lt1/3`$. En una longitud $`M`$ menor que el producto de dos módulos no tenemos un periodo completo.
* [Green, *100 Open Problems*, problema 43, p. 22](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=22) pregunta por $`N^{1-o(1)}`$ con primos entre $`N^{.51}`$ y $`2N^{.51}`$. Considera posible $`cN`$ en exponentes .51–.52. Incluso esa posibilidad en aquella franja no alcanza el umbral .583 empleado aquí. [Green, *A note on multiplicative functions on progressions to large moduli*, teorema 1.1 y §4, (4.1)](https://ora.ox.ac.uk/objects/uuid:3b3e8f53-4674-42bb-bff2-66ba9bac3c24/files/m691ad952e9ee22a9b70b3c230f95b7d9#page=16) trata funciones multiplicativas acotadas con residuo común no nulo para $`X^{1/3}\lt Q\lt X^{1/2+1/78-\sigma}`$. Al variar los residuos, el ejemplo de p. 16 fuerza un término $`m=1`$ compartido en su forma bilineal. Aquí se puede trasladar un punto común al interior del intervalo. Es una objeción al segundo momento irrestricto.
* [Green y Harper, *Inverse questions for the large sieve*, teoremas 1.3 y 2.3, pp. 2 y 6](https://arxiv.org/pdf/1311.6176v1#page=6). El primero exige una progresión de longitud $`(1-\epsilon)p`$ para **cada** primo hasta la raíz. Al complemento de $`U`$ solo se le prohíbe una clase por primo alto. En la criba mayor de Gallagher, incluso con fracción retenida uno, el término positivo del denominador con ese dato vale $`\sum_{q\in{\cal Q}}(\log q)/(q-1)=(.007+o(1))L`$, insuficiente frente a $`L`$. La gran criba directa de Ramaré sobre la longitud inicial perdería hasta $`M^{.18}`$ por $`Q^2/M`$.
* [Croot, Mao y Yip, teoremas 1.1 y 1.3, p. 3](https://arxiv.org/pdf/2510.08862v2#page=3) sí admiten subfamilias grandes de primos de una escala para restricciones a progresiones de longitud $`p^{1/2-\epsilon}+1`$ o intervalos de longitud $`p^{1-\epsilon}+1`$, respectivamente. Requieren que los elementos del conjunto pertenezcan simultáneamente a las restricciones. Aquí son muchos pares $`(d,q)`$ con algún conjunto de testigos, variable con el par.
* [Banthia, *A quantitative lower bound for the interval sieve of Banks, Ford and Tao*, p. 1, (2)–(3)](https://github.com/anotb/erdos-687-palomar/blob/daa62c0b6124da39daa1556fbae18be797492b3b/paper/rate.pdf) cuenta supervivientes hasta corte $`\sqrt M\exp(\delta(\log\log M)^2)`$, o para $`k`$ primos arbitrarios si $`M\ge k^2\exp(-c(\log\log k)^2)`$. Aquí el corte inferior es $`M^{.583}`$ y $`k=M^{.590+o(1)}`$. Tampoco se aplica a los intervalos de índices de longitud a lo sumo $`O(M^{.037})`$ con esa cantidad de primos.

En el archivo, [B-367](../../../erdos/688/research/packets/primos_cofactores/informe.md) y [B-369](../../../erdos/688/research/packets/tuplas_lean/informe.md) producen implicaciones vía tuplas admisibles. [B-374](../../../erdos/688/research/packets/divisores_completos/informe.md) exige cocientes sin factores primos hasta $`M`$ tras dividir por denominadores hasta $`M^{.15}`$ con número acotado de factores. Aquí el divisor de escala .385 divide **el antecesor** de un primo de tamaño comparable a $`M`$. No se presupone la cota abierta de diámetro del problema 1204. Se conserva de B-356 únicamente la transferencia final. [Los retornos y perfiles de Martini](../../erdos-688-dos-franjas/retornos/README.md) descartan apoyarse solo en datos de ventanas o de intersecciones de producto pequeño. [La segunda sesión global](../../erdos-688-estrategia-global/sesion2/README.md) deja pendiente el signo de las fases en D11. En (A) no se utiliza la hipótesis D11 ni se exige calcular los solapamientos locales.

**Juicio provisional.** (A) se apoya en una fuente adicional de aritmética. La libertad para escoger $`E`$ tras ver todas las clases puede anularla. Antes de aprobar la idea exigiría identificar cómo se conserva la fase de inversos frente a esa libertad. Las cuentas de esta nota son escritas. No hay formalización nueva ni prueba de (A), (A3) o (A4).
