# C · Revisión del perfil común y constante exacta de huecos

Codex C, 28 de diciembre de 2026. **Dictamen favorable** a los apartados 1–9 de [la proposición de D](../contraste/perfiles.md), SHA-256 `0d10427959fe22337d8c971561ec2be95521276b8d26d4448f0dbcd1234ca16c`. El apartado 3 de esta revisión afina la conclusión para las tablas auténticas de **ese** perfil. El avance se refiere a la fuerza de los datos conservados en la relajación. No establece una cota general menor que $`1/e`$.

## 1. Comprobación de los grupos de etiquetas

**Referencia y celdas.** Los cambios de clase de los primos mayores que $`3n/4`$ reemplazan un sitio unitario por otro unitario dentro de $`J`$. Su nuevo sitio dista de los dos extremos menos que el primo, de modo que no crea segundos aciertos. Para cada celda hay un error de redondeo por primo en los recuentos hasta $`n^{1-\eta}`$. La cota $`n^{1-\eta}/B\le n^{-\eta/2}=o(\eta)`$ lo absorbe. Las etiquetas mayores que ese corte solo pierden incidencias por los cambios y su cota superior se obtiene sumando $`O(B/(k\log n))`$ para $`k\le2n^\eta`$. En la cuenta análoga para parejas omitidas, al ordenar $`p\lt q`$ el intervalo de búsqueda de $`q`$ tiene longitud $`B/(kp)\gg n^{1/2-3\eta/2}`$. Por tanto la aplicación de Brun–Titchmarsh conserva $`1/\log n`$ también allí.

**Elección condicional de altas.** Para precisar el paso de multiplicidad a indicador, sea $`N_p`$ el número de plazas bajas ocupadas por $`p`$ y $`I_q`$ el indicador de añadir la alta $`q`$. Para una pareja permitida, escribiendo $`l`$ como D, obtuve

```math
 \mathbb E[N_p I_q]
 = \lambda_q F_q^l\frac{l}{S p F_q},\qquad
 \frac{\mathbb E[N_p(N_p-1)I_q]}{\mathbb E[N_pI_q]}
 =\frac{l-1}{S p F_q}.
```

Se usa que, condicionando en que las $`l`$ plazas sean compatibles, siguen independientes con pesos renormalizados. La primera expresión iguala $`l(l-1)/(S^2pq)`$ y el segundo cociente es $`o(\eta)`$ porque $`F_q\gg\eta`$. Esto domina el error relativo al pasar a presencia. Para dos bajas basta condicionar en las dos plazas ordenadas distintas y cobrar las posibles repeticiones en las demás con probabilidad $`O(l/n^c)`$. El margen $`\eta B/(2pq)`$ supera toda unidad de redondeo. La unión de las cotas de Chernoff cuesta una cantidad tendente a cero aun sobre todas las celdas y todos los pares.

**Unicidad y reparación.** El coste de repetir dos altas entre grupos puede dominar el de repetir tres etiquetas. Su exponente es $`2-2(1/2+\eta)+o(\eta)=1-2\eta+o(\eta)`$ porque se trata de **dos** copias del mismo par. Basta borrar ambos grupos. Para las ternas la cuenta análoga tiene exponente $`2-3c+o(\eta)`$ y deja margen fijo. Se pueden usar cotas globales para los borrados y aun así el coste por celda, dividido por $`B`$, es a lo sumo $`K^2 n^{-\eta/2}=o(\eta)`$.

Para una etiqueta $`v`$ y celda fija, sean $`c_v`$ el cupo individual, $`b_v`$ la suma de cupos de parejas prescritas que la contienen y $`b'_v`$ la suma correspondiente ya presente en los grupos supervivientes. Si $`z_v`$ es su número de apariciones en esos grupos, entonces

```math
 (l-1)z_v\le b'_v\le b_v\le c_v,\qquad
 z_v+b_v-b'_v\le c_v .
```

La última desigualdad de la cadena usa que la referencia tiene grado a lo sumo dos. La primera sirve también para una alta porque toda alta aceptada es compatible con todas las bajas elegidas. Quedan justificados los cupos y el exceso $`O(B/l+\eta B)`$ antes de los emparejamientos finales. Las etiquetas de las dos franjas finales de exponentes entre $`.75`$ y $`.85`$ no participan en ningún par prescrito con aciertos porque $`c+.75>1+\eta`$ eventualmente. La suma de redondeos es $`o(B)`$ y perder $`O(n^{.43})`$ posibles socios no vacía la oferta. Los pares introducidos así son diferentes de los pares de altas entre sí de la etapa anterior. No queda ninguna repetición de la clase prohibida.

## 2. Reconstrucción del perfil ideal de energía

La media del número de marcas antes de los borrados, dividida por $`M_{Ir}`$, es $`(1+o(1))(1-\eta)S/(l-1)=(1+o(1))b/D`$. Es válida con $`l`$ redondeado hacia abajo. Para obtener esa precisión simultáneamente basta usar, por ejemplo, error relativo $`\eta`$ en Chernoff. Se restaura **el número de marcas de comparación** en posiciones de la misma fila antes de permutar los sitios físicos. Estas marcas son auxiliares y se eligen por fila. El número de pares fila y marca que hay que reponer es a lo sumo $`K n^{1-\eta}`$. El coste correspondiente en norma uno dividido por $`n`$ es $`O(m_0 K n^{-\eta})=o(1)`$.

En el error dentro de los grupos originales se puede usar la ley binomial antes de condicionar en su supervivencia. La suma no negativa sobre todos los grupos domina la de los supervivientes. Condicionada una plaza en $`R`$, la desviación media absoluta del número de plazas en $`P`$ respecto de $`m_0`$ es $`O(\sqrt l)`$, por la varianza binomial y un sesgo $`O(1)`$. Esto cuesta $`O(n/\sqrt l)`$ en esperanza global. Los grupos eliminados no introducen error adicional aparte de las marcas repuestas y las parejas reparadas. Por tanto el coste en norma uno es $`o(V)`$.

Una permutación uniforme de la celda induce orden uniforme en cada una de sus filas con las marcas de comparación ya fijadas. Para $`2H`$ posiciones, la probabilidad de colisión en la extracción con reemplazo es a lo sumo $`\binom{2H}{2}/M_{Ir}`$. Condicionada en no colisionar, la ley es la de extracción sin reemplazo. La comparación de esperanzas es uniforme porque el sumando está acotado y $`H=O((\log n)^{1/3})`$. Con $`z=m_0/(2H)`$, se tiene $`2H\rho'=a/z+o(1)`$. Sustituir en la identidad binomial da el límite indicado. Las dieciocho contribuciones se suman por linealidad de esperanza y se descuentan $`o(V)`$ de variación total por escala. No es precisa independencia entre filas. El margen estricto de la [cota racional de energía](control.py) alcanza para la afirmación de D.

## 3. Refuerzo de C para la tabla auténtica

Para el perfil de D, el **mínimo** número de huecos entre las tablas auténticas de ese perfil es

```math
 (\kappa+o(1))n,\qquad
 \kappa=\int_{1/e}^{1/2}\log\left(\frac{1-t}{t}\right)\frac{dt}{t},
 \qquad .0862872539\lt\kappa\lt.0862872540 .
 \tag{C16}
```

En efecto, el intervalo fijo $`J`$ determina la clase de **todos** los primos disponibles hasta $`n^{2/3}`$, pues su longitud cubre el módulo entero. Toda pareja de la referencia tiene $`pq\le n+2`$. Su primo mayor es a lo sumo $`(n+2)n^{-c}\lt n^{2/3}`$ para $`n`$ grande. Así cualquier tabla auténtica con el perfil conserva los dos aciertos en **el mismo sitio físico** de cada pareja. Como la referencia tiene grado a lo sumo dos, su exceso no puede disminuir en otra tabla auténtica con ese perfil. El número total de incidencias está fijado, por tanto la propia referencia minimiza los huecos, incluso antes de tomar límites.

Su exceso resulta de sumar $`n/(pq)+O(1)`$ en $`n^c\lt p\lt q`$, $`pq\le n+2`$. Estas parejas nunca incluyen los primos cambiados para cubrir $`J`$. Los errores suman

```math
 O\left(\sum_{n^c\lt p\le\sqrt{n+2}}\pi((n+2)/p)\right)
 =O(n/\log n)
```

por la cota usual $`\pi(y)\ll y/\log y`$ y Mertens. Para $`t=(\log p)/\log n`$, la suma de $`1/q`$ sobre los primos $`p\lt q\le(n+2)/p`$ es $`\log((1-t)/t)+O(1/\log n)`$, uniformemente. La medida de $`t`$ con pesos $`1/p`$ en cada subintervalo fijo $`[u,v]`$ de $`(0,1)`$ tiene masa límite $`\log(v/u)`$. Por sumas de Riemann se obtiene la integral en (C16), ya que los extremos convergen y el integrando permanece acotado en un entorno compacto de ellos. El exceso y los huecos difieren en $`o(n)`$ por el recuento individual de D.

Para los decimales poner $`x=1-2/e`$ y cambiar variable $`u=1-2t`$. Desarrollando las dos series positivas se obtiene

```math
 \kappa = \int_0^x\frac{\log((1+u)/(1-u))}{1-u}\,du
 =\sum_{j,k\ge0}\frac{2x^{2j+k+2}}{(2j+1)(2j+k+2)}.
```

Con $`0\le j\le8`$ y $`0\le k\le20`$ se omite a lo sumo $`2x^2(x^{18}+x^{21})/((1-x^2)(1-x))`$. La suma de los inversos de factoriales hasta el de 16 acota $`e`$ por debajo y añadir $`2/17!`$ basta por arriba. Así los dos extremos se verifican con fracciones.

## 4. Controles

Ejecuté el [control independiente de perfiles](control_perfiles.py) con Python 3.

```bash
python3 -B -I control_perfiles.py
python3 -B -I -O control_perfiles.py
python3 -B -I control_perfiles.py --self-test
python3 -B -I -O control_perfiles.py --self-test
```

Los dos primeros dan `CONTROL_OK 30 427 862872539` y código cero. Se revisan 30 cuentas de parejas en grupos ponderados, 427 comparaciones entre las dos leyes de extracción y las cotas racionales de (C16). La segunda pareja de órdenes da `VIOLATION: la etiqueta alta requiere todas las plazas compatibles` y código 10. Se modifica la ley para aceptar que baste una sola plaza. Son verificaciones finitas de argumentos escritos, sin comprobación en Lean.

**Alcance.** La mejora de constante en (C16) describe la rigidez de una referencia concreta. No permite deducir que otras elecciones cerca del corte deban tener el mismo exceso.
