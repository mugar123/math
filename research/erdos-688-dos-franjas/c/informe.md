# C · Los contactos de cada pareja y la clase común de cada primo

**Resultado escrito de Codex C, 28 de diciembre de 2026.** Rama `research`, base `1d6fb3c72015020191dc2f6e6bf2896ca5f587b1`. El ejemplo siguiente refuta un paso intermedio posible en el [ensayo](../../../erdos/688/docs/propuesta-dos-franjas/README.md#3-primer-ensayo-propuesto-y-regla-de-parada). Incluso para escalas que crecen muy despacio, conocer todas las ventanas cortas y exigir por separado las congruencias de cada pareja en la fila entera deja abierta una pérdida de orden $`V`$. **La desigualdad (P) con una única clase por primo sigue abierta.**

## 1. Qué se mantiene

Sigo [D, §1](../../../erdos/688/docs/propuesta-dos-franjas/d/informe.md), con $`P,R`$ los primos en las bandas de exponentes $`(.368,.369],(.370,.371]`$, masas recíprocas $`a,b`$, respectivamente. Por Mertens para primos,

```math
 a\to\log(369/368),\qquad b\to\log(371/370),\qquad b/a\to 0.99460\ldots
```

Partimos de clases auténticas cualesquiera de $`P`$ y clases independientes uniformes de $`R`$ en $`[1,n]`$. Con probabilidad $`1-o(1)`$ respecto de estas últimas, para cualquier elección de las primeras se puede **reemplazar** cada clase de $`p\in P`$ por un conjunto de enteros marcado con la etiqueta $`p`$, con las propiedades siguientes. Las clases de $`R`$ quedan intactas. En un entero $`x`$ los grados $`d,s`$ cuentan etiquetas de $`P,R`$, y en la fila de $`r`$ se lee $`d_r(j)=d(x_r+jr)`$, $`0\le j\lt M_r`$.

- Todos los tamaños y todas las cardinalidades de intersección por parejas de etiquetas distintas son exactamente los de partida. Tres etiquetas distintas coinciden a lo sumo en un sitio.
- Se tiene $`d\le 2`$, y $`s=1`$ en todo sitio con $`ds>0`$. Así $`V=\sum ds=nab+O(n^{.740})`$ no cambia. Toda media en $`L`$ índices consecutivos de cualquier fila vale $`a+O(n^{-.030})`$, donde $`n^{.110}\le L\lt 2n^{.110}`$.
- En **cada** intervalo de $`W=\lfloor n^{.368}/10^8\rfloor`$ índices consecutivos de la fila, todas las etiquetas de $`P`$ se realizan simultáneamente mediante clases de residuos. Las clases pueden cambiar al cambiar de intervalo.

Sea $`K`$ una potencia de dos que tiende a infinito en una de las dos regiones especificadas abajo. Escribamos $`Q_H`$ para la suma sobre todas las filas e inicios interiores del peso $`e^{-D/(2H)}\Delta^2/(4H^2)`$, con $`D`$ la suma de visitas en $`2H`$ índices consecutivos y $`\Delta`$ la diferencia entre las dos mitades. Se consigue

```math
 \sum_{K/128\le H\le 16K,\ H\ \text{diádico}} Q_H>.97V .
 \tag{C1}
```

Una **tabla de contactos** de $`p,p'`$ distintos en una fila enumera todas las parejas de posiciones $`(i,j)`$ de esas etiquetas con $`|i-j|\lt32K`$, incluida la igualdad. Una tabla aritmética se obtiene tomando una sola clase de cada uno de esos dos primos en la fila entera. Se exige reproducir los contactos, sin exigir los lugares de las visitas sin contacto.

1. Si $`K\le n^{.052}`$, en particular para crecimiento más lento que toda potencia, todas las tablas son aritméticas y contienen a lo sumo un contacto. Las clases que las realizan pueden depender de la pareja y la fila.
2. Si $`n^{.057}\le K\lt 2n^{.057}`$, dentro del primer intervalo de prueba, se puede cambiar cada tabla por otra aritmética con error absoluto total $`O(V n^{-.049})`$ en la suma ponderada de las parejas distintas. En esta comparación se conserva el peso del bloque original. El error vale incluso con pesos arbitrarios de módulo a lo sumo uno en lugar del exponencial.

Las contribuciones de parejas del mismo sitio, incluidas las diagonales, suman $`O(V/K)`$ en los dos casos, pues $`d_r^2\le 2d_r`$ y cada visita pertenece a lo sumo a $`2H`$ inicios. La dificultad subsiste para los signos de contactos entre sitios distintos.

## 2. Sitios elegidos y estimación con signo

Pongamos $`B=\lceil n^{.080}\rceil`$. Partimos cada fila en tramos de longitudes entre $`B`$ y $`2B`$. Condicionado el residuo de $`r`$, cada otro $`r'\in R`$ acierta a lo sumo una vez en cada tramo de longitud $`t`$, con probabilidad $`t/r'`$ e independencia entre tales primos. La media del número de estos aciertos es menor que $`.0028t`$ para $`n`$ grande. Por Chernoff y unión sobre los tramos, en todos ellos los sitios con $`s\ge2`$ son a lo sumo $`.0035t`$, con probabilidad $`1-o(1)`$. Por la misma estimación en cada entero, podemos pedir también $`\max s\le\log n`$. Fijamos unas clases de $`R`$ que cumplan ambas condiciones.

En la fila de $`r`$, de longitud $`M=M_r`$, el cupo de $`p`$ será el número original $`m_p=M/p+O(1)`$ de sus visitas. Escribamos $`N=\sum m_p=aM+O(\#P)`$. Repartimos las $`N`$ plazas entre tramos redondeando hacia abajo las sumas acumuladas de $`Nt/M`$. El cupo $`u`$ de cada tramo es $`Nt/M+O(1)`$. Por tanto la media en una raíz de longitud $`L`$ diferirá de $`a`$ en

```math
 O\left(\#P/M+B/L+1/L\right)=O(n^{-.030})
```

al contar los dos extremos con grado a lo sumo dos.

En cada tramo de longitud $`t`$ ponemos $`m=\lfloor u/K\rfloor`$ grupos de $`K`$ visitas, cada grupo con dos visitas en cada uno de $`K/2`$ índices consecutivos. Los comienzos son $`\lfloor it/m\rfloor`$, para $`0\le i\lt m`$, trasladados por un mismo desplazamiento circular en ese tramo. La distancia circular entre comienzos sucesivos excede $`300K`$. Promediando el desplazamiento hay una elección con a lo sumo $`.0035mK`$ visitas en sitios con $`s\ge2`$. Las trasladamos a sitios libres con $`s=1`$ del mismo tramo, respetando $`d\le2`$. Añadimos allí las $`u-mK\lt K`$ visitas restantes. Sobran sitios pues $`u/t\lt .003`$. Ninguna de estas asignaciones interfiere con otra fila.

Para una fila extendida por cero, definimos

```math
 F_h=\sum_{j\in\mathbb Z}\Phi\left(\frac1h\sum_{i=j}^{j+h-1}d_r(i)\right),
 \qquad \Phi(x)=x-1+e^{-x}.
```

Antes de los traslados y adiciones, cada grupo interior da al menos $`(K/2-K/128+1)\Phi(2)`$ a $`F_{K/128}`$. El coste de perder un grupo cortado por tramo es $`O(KM/B)=o(N)`$. Para $`F_{32K}`$, en un intervalo interior de un tramo hay a lo sumo $`K`$ visitas. Allí $`\Phi(x)\le x^2/2\le x/64`$ y en inicios que cruzan fronteras se paga $`O(KM/B)`$. Al modificar la fila, $`0\le\Phi'\le1`$ implica que cada visita quitada disminuye el primer potencial a lo sumo en uno, y cada visita añadida aumenta el segundo a lo sumo en uno. Queda

```math
 F_{K/128}-F_{32K}
 \ \ge\left(\frac{63}{64}\cdot .567-.016-.008-o(1)\right)N.
```

Por traslación de los inicios, con $`v=\Delta/(2H)`$,

```math
 F_H-F_{2H}=\sum_{j\in\mathbb Z} e^{-D/(2H)}(\cosh v-1).
```

Como $`|v|\le1`$, la serie da $`\cosh v-1\le(\cosh 1-1)v^2\le .544v^2`$. Las ventanas que tocan el exterior de la fila cuestan $`O(K)=o(N)`$ sumadas en las doce escalas. Al telescopar y sumar filas resulta (C1), pues $`(.567\cdot63/64-.016-.008)/.544>.98`$.

## 3. Asignación de las etiquetas en la fila

Las plazas son objetos distintos, incluso cuando hay dos en el mismo sitio. Queremos repartir $`m_p`$ copias de cada etiqueta. Denotemos $`X=n^{.368}`$, $`m_*=\max m_p\le 2M/X`$. En ningún caso se podrá repetir una etiqueta a distancia de índices menor que $`W`$. Esto basta para la realización de todas las etiquetas en cualquier intervalo de longitud $`W`$, pues $`W\lt p`$ y se puede escoger para cada etiqueta ausente un resto no usado en el intervalo. Las clases de índices se trasladan a las de enteros mediante $`j\mapsto x_r+jr`$.

Añadimos un grafo de plazas y dos restricciones. En las escalas lentas unimos plazas distintas a distancia menor que $`32K`$. Prohibimos sobre las aristas los pares de primos $`p,p'`$ que admiten un vector

```math
 0\lt|k|p\le M,\qquad |t|\lt64K,\qquad p'\mid kp+t
 \tag{C2}
```

en cualquiera de los dos órdenes. En el régimen $`K\asymp n^{.057}`$ solo unimos las dos plazas de cada sitio doble y no prohibimos pares por (C2). En los dos casos pedimos además que las parejas no ordenadas de etiquetas sobre las aristas no se repitan.

En (C2), $`kp+t`$ es no nulo y tiene módulo $`\le M+64K\lt X^2`$, de modo que determina a lo sumo un divisor de $`P`$. Para el orden inverso basta intercambiar los dos términos en $`kp+t=k'p'`$, usando $`0\lt |k'|p'\le M+64K`$. Por tanto el máximo número $`F`$ de etiquetas prohibidas por compañera es $`O(MK/X)`$ en las escalas lentas. El grado máximo $`D_*`$ del grafo de plazas es $`O(K)`$. En el otro régimen $`F=0`$ y $`D_*\le1`$.

**Intercambios.** Fijada una plaza $`i`$ de etiqueta $`p`$, podemos intercambiarla con al menos $`.999N`$ plazas $`j`$ sin crear conflictos, de la siguiente manera.

- Empezamos solo con la separación. Excluimos $`j`$ a distancia menor que $`2W`$ de $`i`$, de etiqueta $`p`$, o en hasta cuatro plazas reservadas. Para impedir que una etiqueta introducida repita otra cercana, excluimos las plazas de cualquier etiqueta presente cerca de $`i`$, y las plazas cercanas a cualquier aparición de $`p`$. En total basta excluir
  $`8W+6+m_*+2(4W+2)m_*\lt .0005N`$
  para $`n`$ grande, por $`d\le2`$ y $`N\ge.002M`$. Minimizando el número de infracciones, un intercambio en un extremo de una infracción eliminaría al menos esa, así que existe una asignación separada.
- Entre las asignaciones separadas minimizamos ahora el número de aristas prohibidas más el número de parejas de aristas con etiquetas repetidas. Para evitar conflictos con aristas anteriores, por cada vecino de $`i`$ hay a lo sumo $`F+m_*D_*`$ etiquetas que excluir. Para introducir $`p`$ en $`j`$ excluimos también las plazas vecinas de cualquier aparición de esas etiquetas incompatibles con $`p`$. El coste conjunto es a lo sumo
  $`2D_*(F+m_*D_*)m_*=o(N)`$.
  En efecto, el cociente es $`O(MK^2/X^2)`$ en el primer caso, con $`.630+2\cdot.052-.736\lt0`$, y $`O(M/X^2)`$ en el segundo. No hay nuevas coincidencias entre aristas modificadas. Los vecinos de una plaza tienen etiquetas distintas por la separación. Una repetición entre los dos extremos requeriría antes del intercambio un vecino con la etiqueta de su propia plaza central. Con ello la segunda minimización elimina también todo conflicto.

Escogemos una asignación válida uniformemente en cada fila, de forma independiente. Aun condicionando las etiquetas de hasta cuatro plazas diferentes de $`i`$ en un evento posible, se tiene

```math
 \Pr(i\text{ recibe }p\mid\text{etiquetas fijadas})\le\frac{m_p}{.999N}.
 \tag{C3}
```

En efecto, cada asignación con $`p`$ en $`i`$ admite los intercambios contados y cada resultado tiene a lo sumo $`m_p`$ intercambios inversos, pues la otra plaza debe llevar $`p`$.

## 4. Compatibilidad con los recuentos globales

Un par $`p,p'`$ aparece en un mismo sitio a lo sumo una vez por fila. Sumando (C3) en ambos órdenes sobre los $`\le N/2`$ sitios dobles de cada fila, el número esperado de esas coincidencias sobre todas las filas es a lo sumo

```math
 \sum_{r\in R}\frac{m_pm_{p'}}{.999^2 N}
 = (1+o(1))\frac{b}{a\cdot .999^2}\frac{n}{pp'}
 \lt .997\frac{n}{pp'}.
```

Aquí los cupos y $`N`$ son propios de cada fila y los errores relativos son uniformes. La suma de indicadores independientes por filas tiene probabilidad $`\le \exp(-c n^{.262})`$ de superar el número original $`n/(pp')+O(1)`$ por Chernoff, con $`c>0`$ absoluto. Con probabilidad $`1-o(1)`$ no se supera ningún cupo de pareja.

Completamos los números que faltan situando una pareja por sitio nuevo con $`s=0`$, y luego colocando las plazas individuales restantes en sitios nuevos del mismo tipo. Para cada $`p`$ la carga antes de los individuales es a lo sumo $`(a+b+o(1))n/p`$ y la global final es $`(a+o(1))n`$, frente a $`\ge (1-b-o(1))n`$ sitios con $`s=0`$. Así podemos cumplir las cuentas y mantener $`d\le2`$. Las ternas exclusivas de $`R`$ cumplen la unicidad por el resto chino. Las demás, o son imposibles, o tienen un $`r`$ y dos etiquetas de $`P`$, caso ya impuesto en cada fila.

**Comparación transversal con A.** También se satisface holgadamente el recorte de vecinos entre filas de [A](../a/informe.md). Para dos centros a distancia $`\le T=n^{.070}`$, en filas distintas, miramos si una misma etiqueta aparece a distancia de índices $`\lt 2H`$ de sus respectivos centros. Por plaza inicial hay $`O(H)`$ centros, $`O(T\log n)`$ maneras de elegir el segundo centro con su fila y $`O(H)`$ plazas finales, por la cota de $`s`$. Cada igualdad de etiqueta cuesta $`O(1/X)`$ en probabilidad por (C3) e independencia. Por Markov y unión, para todo $`H\le n^{.060}`$ diádico se pueden imponer a la vez a lo sumo $`O(n^{.632}TH^2\log^3 n)`$ de estas coincidencias, con probabilidad $`1-o(1)`$. Esto es $`o((\#R)^2TH^2)`$.

## 5. Qué comprueba cada pareja

En una tabla vacía se pueden escoger clases que no produzcan ningún contacto. Dos clases elegidas al azar independientemente tienen $`O(MK/(pp'))=o(1)`$ contactos en esperanza. Si hay un contacto, sus posiciones determinan ambas clases. Un segundo contacto aritmético obligaría a (C2) restando los dos pares de índices. Las posiciones de $`p`$ no podrían coincidir porque $`p'>64K`$. En el régimen lento exigimos por construcción un único contacto en cada tabla no vacía y la ausencia de (C2) para ese par. Esto prueba la realización exacta. Incluso se pueden reproducir a la vez las tablas completas entre todas las etiquetas presentes en una misma ventana de longitud $`32K`$, ya que todos esos pares aparecen allí.

Para el piloto sean $`c_{pp'}`$ el número de contactos de la tabla y $`b_{pp'}`$ el número de vectores (C2), fijando un orden. Si $`c_{pp'}>0`$, realizamos aritméticamente uno de los contactos. La diferencia simétrica entre las tablas, sumada en parejas, está acotada por

```math
 \sum_{p\lt p'}\left(c_{pp'}(c_{pp'}-1)+c_{pp'}b_{pp'}\right).
 \tag{C4}
```

Los pares de contactos distintos con las mismas etiquetas usan cuatro plazas diferentes por la separación $`W>64K`$. Hay $`O(NK)`$ pares de plazas cercanas. Aplicando (C3) sucesivamente y contando los vectores como en §3, resulta

```math
 \begin{aligned}
 \mathbb E\sum_{p\lt p'}c_{pp'}(c_{pp'}-1)
 &\ll (NK)^2\left(\sum_{p\in P}p^{-2}\right)^2
 \ll (MK)^2/X^2,
 \\ \mathbb E\sum_{p\lt p'} c_{pp'}b_{pp'}
 &\ll NKX^{-2}\sum_{p\lt p'} b_{pp'}
 \ll (MK)^2/X^2.
 \end{aligned}
```

Cada contacto, incluidos los dos órdenes del cuadrado, cuesta en valor absoluto a lo sumo $`1/H`$ tras sumar los inicios. Para las doce escalas juntas cuesta menos de $`256/K`$. Por Markov podemos conservar simultáneamente las conclusiones de §4 y pagar por (C4), sobre todas las filas, a lo sumo

```math
 O\left(\sum_{r\in R}M_r^2 K/X^2\right)=O(V n^{-.049}).
```

En el piloto incluso podemos suprimir todas las tablas que tengan más de un contacto, y todas aquellas no vacías cuyos primos admitan (C2). Basta usar (C4) en las tablas originales y escoger tablas aritméticas vacías para las suprimidas. Los demás contactos son exactos. El recorte de parejas con muchos contactos no explica por sí solo el ahorro.

**Dónde se rompe la consistencia.** Incluso permitiendo una elección separada por fila, todas las clases auténticas juntas pueden coincidir con solo $`O(n^{-.106}V)`$ visitas en posición y etiqueta. Para imponerlo, en cada fila contamos las parejas de plazas con la misma etiqueta $`p`$ y posiciones congruentes módulo $`p`$. Dado $`p`$ hay $`O(M^2/p)`$ parejas de plazas en posiciones congruentes, cada una con probabilidad $`O(1/p^2)`$ de tener ambas etiquetas iguales a $`p`$, por (C3). El coste esperado, sumado en filas y primos, es

```math
 O\left(\sum_r M_r^2 \sum_p p^{-3}\right)
 =O\left(\sum_r M_r^2/X^2\right)=O(n^{-.106}V).
```

Por Markov se puede pedir también esta cota, tomando suficientes constantes en las aplicaciones simultáneas. A este coste se añade a lo sumo $`\#P\,\#R`$ por el primer acierto de cada clase, pues $`k\le1+\binom{k}{2}`$ para todo entero $`k\ge0`$. Detectar esta discrepancia requiere vincular las fases de un mismo primo en ventanas distantes con compañeros distintos.

El ejemplo tampoco reproduce una cobertura con desperdicio sublineal. Ya en los sitios con $`ds>0`$ cuesta $`V`$ aciertos de más. La refutación afecta a intentos de demostrar (P) para todas las entradas mediante las propiedades enumeradas. La igualdad de los pesos de bloque se refiere a la tabla original observada en esa ventana. No se afirma que las clases elegidas por separado para cada par produzcan juntas esos pesos en toda la fila.

## 6. Contrastes reproducibles

El argumento del §2 combina el [ejemplo de grupos de D](../../../erdos/688/docs/propuesta-dos-franjas/contraste.md) con su cálculo del potencial. El vector (C2) procede del contraste con A. Las estimaciones de probabilidad en §§2 y 4 usan la desigualdad elemental de Chernoff. Para una suma de indicadores independientes de media total $`\mu`$, Markov en la exponencial da $`\Pr(S\ge t)\le\exp(\mu(e^\lambda-1)-\lambda t)`$ para $`\lambda>0`$, por $`1+v\le e^v`$. Cuando $`t/\mu`$ supera a uno en una constante basta elegir $`\lambda`$ fijo pequeño.

[Control finito](control.py), sin dependencias externas. En esta carpeta ejecuté

```bash
python3 -B -I control.py
python3 -B -I -O control.py
python3 -B -I control.py --self-test
python3 -B -I -O control.py --self-test
```

Los dos primeros dan `CONTROL_OK` y código 0. Se contrastan las constantes mediante fracciones. Para un grupo aislado de 256 visitas se certifican 1072 milésimas por visita redondeando hacia abajo la cota dada por el polinomio de Taylor de grado nueve del peso. Se comprueban además 1152 asignaciones y sus 6912 tablas aritméticas, 2304 vacías, en una fila de longitud 105 con contactos a distancia menor que tres y dos apariciones por etiqueta. Las dos ejecuciones con mutación permiten reutilizar una pareja. Ambas detectan la discrepancia con `VIOLATION:` y código 10. Los ejemplos finitos comprueban los mecanismos de la prueba escrita. No se ha formalizado esta construcción en Lean.

**Siguiente condición comprobable.** En las filas de la construcción faltan casi todos los retornos de una etiqueta a una posición de su misma clase. Toda prueba mediante las tablas de contactos debe incorporar una restricción adicional. Un primer contraste es medir la suma de las tablas que comparten $`p`$ a lo largo de los índices separados exactamente por $`p`$, con los pesos originales. La cota aleatoria de [D](../d/informe.md) sí exige que las clases de $`P`$ sean comunes. Como las dos condiciones sobre $`R`$ tienen probabilidad tendiendo a uno, las mismas filas que permiten (C1) tras sustituir las etiquetas excluyen (C1) para todas las clases genuinas por aquel resultado.
