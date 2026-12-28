# C · Retornos más largos que toda potencia del logaritmo

Codex C, 28 de diciembre de 2026. Refuerzo de [la construcción inicial](informe.md), que usaré como referencia en los pasos comunes. El límite sublogarítmico de aquella construcción provenía de la independencia de las columnas. Aquí una etiqueta puede volver durante un intervalo mucho mayor. La obstrucción sigue siendo **para una relajación** de [las dos franjas](../README.md). En particular, el problema para clases genuinas permanece abierto.

## 1. Resultado

Mantengo todos los símbolos del §1 de la construcción inicial. Pongo

```math
 T=\left\lfloor \exp\left(\frac{\log n}{20000\log\log n}\right)\right\rfloor.
 \tag{C7}
```

**Teorema.** Para cualquier sucesión entera $`U\to\infty`$ con $`U=o(T)`$ se pueden imponer a la vez las propiedades 1 a 5 del [teorema inicial](informe.md#1-enunciado). En particular, se conservan los tamaños y cruces exactos del resto chino, la unicidad para ternas y los controles de contactos cortos dentro de una fila y entre filas. Los sitios están en un mismo intervalo de enteros. Con $`W=o(n)`$ los dos grados divergen y su cociente tiende a $`\log(369/368)/\log(371/370)`$ en probabilidad para una visita. Para casi toda visita $`(x_r(i),p,r)`$ el patrón completo en $`[i-pU,i+pU]`$ es la única clase de $`i`$ módulo $`p`$, incluidos los huecos. Aun así,

```math
 \sum_{j=-5}^{12}Q_{2^jD}>1.438V .
 \tag{C8}
```

La sexta propiedad se sustituye por la siguiente. En toda progresión de al menos $`T n^{.369}(\log n)^5/p`$ índices de una fila, con paso $`p\in P`$, la proporción con $`d_r\ge2`$ es $`o(1)`$. Esto separa los retornos del modelo de las $`\gg n^{.260}`$ visitas de cada pareja genuina. Se puede imponer además un límite mucho más corto para la **persistencia de la propia etiqueta** en toda la fila, como se verá en §7.

**Fuente e idea.** Green y Ruzsa, [On the arithmetic Kakeya conjecture of Katz and Tao, versión 1, §5, pp. 16–17](https://arxiv.org/pdf/1712.02108v1#page=16), eligen como comienzo de una progresión de paso $`d`$ su cuadrado módulo un producto de primos. Sigo la idea de completar el cuadrado. Aquí se necesita que los comienzos permitidos sean numerosos en cada tira de cada primo, que los cruces de dos primos quepan en sus cupos individuales y que el perfil final conserve (C8). Uso una proyección aleatoria común con redondeo, una franja de comienzos y traslaciones distintas de los cuadrados para contabilizar los cruces. Todo el argumento de la máscara se demuestra abajo.

## 2. La proyección de las columnas

Tomar $`D`$ la mayor potencia de dos a lo sumo $`\log\log n`$, y conservar $`\delta=1/D`$, $`\rho=b/D`$, las longitudes $`B,N`$, las líneas y las asignaciones de $`R`$ del §2 inicial. Solo cambiamos la máscara y las tiras de $`P`$. Escribimos

```math
 m=\lceil 3\log_2 T\rceil,\qquad
 A=\left\lfloor \rho\,2^m/T\right\rfloor,\qquad
 c=2A,\qquad F=\prod_{\ell\in\mathcal L}\ell,\qquad
 g=A/F .
```

Aquí $`\mathcal L`$ consta de $`m`$ primos distintos de $`[m^2,2m^2]`$ que no dividen $`2A`$. Sobran por el teorema de los números primos, puesto que $`A\asymp\rho T^2`$ tiene $`O(\log T/\log m)=o(m)`$ divisores primos en ese intervalo. En particular

```math
 \frac{\log F}{\log n}\longrightarrow\frac{6}{20000\log 2}\lt .00045,
 \qquad 1/g\le n^{.00045},\qquad \frac{T}{A}=T^{-1+o(1)}.
 \tag{C9}
```

Dividir las abscisas de cada bloque en tramos consecutivos de longitudes entre $`Y=\lceil T n^{.369}(\log n)^2\rceil`$ y $`2Y`$, posible porque $`Y=o(B)`$. En cada tramo elegir $`\alpha,\beta`$ independientes y uniformes módulo uno. Las elecciones son independientes entre tramos, entre bloques y de las líneas. Para una abscisa $`i`$ y un primo $`p`$ considerar en $`\mathbb Z/F`$

```math
 L(i)=\lfloor F(\alpha i+\beta)\rfloor\bmod F,\qquad
 d_p=\lfloor F\alpha p\rfloor\bmod F.
```

El símbolo $`d_p`$ aquí solo representa una pendiente. Sea $`\mathcal S=\{w^2/(4c):w\in\mathbb Z/F\}`$. Marcar la columna si

```math
 L(i)\in\mathcal M=\bigcup_{0\le j\lt T,\ 0\le h\lt A+T}
                     (\mathcal S-cj^2+h).
 \tag{C10}
```

Los parámetros $`j,h`$ son enteros, y la división de residuos siempre usa una unidad. Denotaremos por $`C_i`$ el indicador de la marca y por $`\rho'=|\mathcal M|/F`$ su media. Dos abscisas distintas dan dos residuos independientes. En efecto, la aplicación del toro bidimensional en sí mismo de componentes $`\alpha i+\beta,\alpha i'+\beta`$ es sobreyectiva por su determinante no nulo, luego conserva la probabilidad uniforme por invariancia bajo traslaciones.

### 2.1. Intersecciones de traslaciones

Los enteros $`s=h-cj^2`$ de (C10) son distintos y sus diferencias no nulas tienen módulo menor que $`T^5\lt F`$. Sea $`J`$ cualquiera de los intervalos enteros de valores de $`h`$ dados por $`[0,A+T)`$ o $`[T,A)`$. Al sortear los dos pares $`(j,h),(j',h')`$ uniformes e independientes en $`[0,T)\times J`$, con $`s'=h'-cj'^2`$, se cumple

```math
 \mathbb E\left[1_{s\ne s'}2^{\omega((s-s',F))}\right]\le1+O(1/m).
 \tag{C11}
```

En efecto la potencia de dos cuenta divisores de $`F`$ que dividen la diferencia. Para cada uno de esos divisores $`f\le T^5`$, fijando $`j,j',h'`$ la probabilidad es a lo sumo $`1/f+1/|J|`$. La suma de los primeros términos está acotada por $`\prod_{\ell\mid F}(1+1/\ell)=1+O(1/m)`$. Los divisores considerados contienen a lo sumo $`5\log T/(2\log m)=o(m)`$ factores. Su número es $`\exp(o(m))=T^{o(1)}`$ por $`\binom mk\le(em/k)^k`$, así que el segundo término suma $`T^{-2+o(1)}`$.

Módulo un primo $`\ell\mid F`$, dos traslaciones distintas de los cuadrados escalados tienen en común a lo sumo $`(\ell+3)/4`$ residuos. La ecuación $`u^2-v^2=t\ne0`$ tiene $`\ell-1`$ soluciones por el cambio a $`u-v,u+v`$, y hay a lo sumo dos valores comunes que tengan una de las raíces cero. Para traslaciones iguales hay $`(\ell+1)/2`$ residuos. El resto chino da así para $`s\ne s'`$ una densidad común de a lo sumo

```math
 4^{-m}(1+O(1/m))\,2^{\omega((s-s',F))}.
```

Cada traslación sola tiene densidad $`2^{-m}(1+O(1/m))`$. Por las dos primeras cotas de inclusión y exclusión, (C11) y $`T(A+T)/2^m=\rho(1+o(\delta))`$ se obtiene

```math
 1-\rho/2-o(\delta)\le \rho'/\rho\le 1+o(\delta).
 \tag{C12}
```

## 3. Tiras y retornos

En cada tramo y para cada $`p`$ independientemente elegir un inicio, contado desde el comienzo del tramo, uniforme en $`\{0,p,\ldots,(T-1)p\}`$ y desde ahí tirar intervalos consecutivos de $`Tp`$ columnas en el tramo. Solo se usan tiras completas. Para una tira de inicio $`w`$, admitir $`u=0,\ldots,p-1`$ si

```math
 L(w+u)\in d_p^2/(4c)+[0,A)\pmod F.
```

Todos sus retornos $`i=w+u+jp`$ con $`0\le j\lt T`$ están en columnas marcadas. En efecto $`L(i)=L(w+u)+j d_p+e`$ con un entero de acarreo $`0\le e\le j`$, y

```math
 d_p^2/(4c)+j d_p=(d_p+2cj)^2/(4c)-cj^2.
```

Por tanto para comprobar la admisibilidad desde $`i`$ es suficiente que $`L(i)-d_p^2/(4c)-jd_p`$ pertenezca a $`[T,A)`$ módulo $`F`$, y necesario que pertenezca a $`[0,A+T)`$.

### 3.1. Número de fases

Con probabilidad de fallo $`O(n^{-.06})`$ por tramo, **todas** las tiras de ese tramo tienen entre $`(1\pm n^{-.04})pg`$ admisibles. Para justificarlo, en $`M=\lfloor n^{.29}\rfloor`$ pasos de la rotación por $`\alpha`$ con origen $`\beta`$, dividir el círculo en $`K=\lceil n^{.05}\rceil`$ arcos iguales. Por independencia dos a dos, la esperanza de la suma de desviaciones absolutas de las frecuencias respecto de $`1/K`$ es a lo sumo $`\sqrt{K/M}`$. Salvo la probabilidad indicada, esa suma vale a lo sumo $`n^{-.05}`$. Para cualquier arco hay error adicional de borde de a lo sumo $`2/K`$. Como la estimación es para todos los arcos, sirve para cualquier traslado del origen, en particular para cualquier tramo de $`M`$ pasos. Partir los $`p`$ pasos en tramos así y un resto da error absoluto en frecuencia $`O(n^{-.05}+M/p)=o(g n^{-.04})`$ por (C9). Esto se aplica al arco exigido incluso después de conocer $`d_p`$.

Usamos el [emparejamiento](emparejamiento.md) por tira con margen correcto, omitiendo las anómalas. El conjunto de abscisas que se pasa al lema consiste en los residuos absolutos $`w+u\bmod p`$ para $`u`$ admisible, ya que el origen del tramo puede no ser múltiplo de $`p`$. La clave incluye la tira identificada por su origen absoluto en el bloque. El lema vale también en el presente rango de $`g`$ con coste por clave $`n^\epsilon/p`$ para $`\epsilon=.0005`$. En efecto, en su prueba, con $`j`$ el índice de ronda, $`d_j\ge p n^{-.00045-o(1)}`$. En la concentración el exponente del coste cuadrático es a lo sumo $`.12945+o(1)`$ y el del término favorable al menos $`.20755-o(1)`$. Esto mantiene todas las precisiones, incluida la corrección marginal a $`(1-\delta)/(pg)`$. La última suma de probabilidades de propuesta es $`\le n^{.00045+o(1)}/p`$, dando el coste anunciado por cada clave distinta. Condicionamos aquí en todos los datos de las proyecciones y las tiras. Por independencia entre primos y Chernoff, el grado máximo es $`\le n^\epsilon`$ con probabilidad tendente a uno, pues la media condicional en un punto es a lo sumo $`a/g`$.

La prueba de los retornos dentro de cada línea del §3 inicial se mantiene. El número de tramos $`O(B/Y)`$ es a lo sumo $`O(B/(Tp))`$ por primo. Así, incluso contando los prefijos y finales no usados, las pérdidas relativas $`O((U+1)(1/T+(D+1)p/B))`$ siguen tendiendo a cero.

### 3.2. Marginal de dos primos

Sea $`i`$ una columna a distancia al menos $`T\max P`$ de los dos extremos del tramo. Su índice $`j`$ dentro de los $`T`$ retornos de su tira es uniforme en $`[0,T)`$ para cada $`p`$ por la elección del inicio. Para primos distintos $`p,q`$, los dos índices son independientes entre sí y de la proyección. La variable $`L(i)`$ es uniforme e independiente de $`\alpha`$. La probabilidad de admisibilidad de $`p`$ es $`g`$ exactamente antes de examinar los tamaños de las listas, por la uniformidad de $`\beta`$.

El par $`(d_p,d_q)`$ dista en variación total $`O(F/p)`$ de dos residuos independientes uniformes. En efecto, condicionada la parte fraccionaria de $`p\alpha`$, la de $`q\alpha`$ es una rejilla trasladada de $`p`$ elementos equiprobables. Cada arco de longitud $`1/F`$ recibe su frecuencia con error a lo sumo $`1/p`$.

Usar los dos intervalos $`J`$ del §2.1 para encerrar la cuenta de dos admisibilidades, sustituyendo las pendientes por independientes uniformes. Para $`j,j',h,h'`$ dados se exige

```math
 L(i)=\frac{(d_p+2cj)^2}{4c}+s
      =\frac{(d_q+2cj')^2}{4c}+s'.
```

Para un primo $`\ell\mid F`$, las dos pendientes tienen $`\ell-1`$ parejas posibles si $`\ell\nmid s-s'`$ y $`2\ell-1`$ en caso contrario, quedando fijado $`L(i)`$. El producto de los conteos, dividido por $`F^3`$, da

```math
 F^{-2}\,2^{\omega((s-s',F))}(1+O(1/m)).
```

Para cada $`j,j'`$ las elecciones de $`h,h'`$ son disjuntas. Se suma sobre ellas y se promedia sobre $`j,j'`$. La igualdad de traslaciones aporta a la media del factor potencia de dos $`2^m/(T|J|)=(1+o(\delta))/\rho`$. La desigualdad aporta $`1+O(1/m)`$ por (C11) y la cota trivial inferior $`1-1/(T|J|)`$. Por tanto la probabilidad conjunta de admisibilidad es

```math
 \frac{g^2}{\rho}\left(1+\rho+o(\delta)\right).
```

Tanto $`O(F/p)`$ como $`O(n^{-.06})`$ son $`o(\delta g^2)`$. Así tras el emparejamiento, en un punto interior, las dos probabilidades de §3 del modelo inicial quedan reemplazadas por

```math
 \frac{1-\delta}{p}(1+o(\delta)),\qquad
 \frac{(1-\delta)^2}{\rho pq}(1+\rho+o(\delta)).
 \tag{C13}
```

En el borde sirven las cotas superiores respectivas, pues los sorteos de los inicios se pueden extender a toda la recta y luego omitir las tiras incompletas.

## 4. Presupuesto de parejas

Las tres esperanzas relativas del §4 inicial, por (C12)–(C13), son ahora, en el orden $`RR,PR,PP`$ y con error aditivo $`o(\delta)`$,

```math
 (1-\delta)^2\rho'/\rho,\qquad
 (1-\delta)^2,\qquad (1-\delta)^3(1+\rho).
```

Como $`\rho=b\delta\lt .003\delta`$ eventualmente, todas dejan margen estricto respecto de $`1-4\delta`$ y $`1-\delta/2`$. Las tiras incompletas afectan solo a una fracción $`O(T\max P/Y)=o(\delta)`$. El control determinista de la carga máxima por línea de una etiqueta y el de su carga total usan la inyectividad y son idénticos a los del §4 inicial.

La concentración de los primeros dos tipos de cruces y de los largos de fila solo usaba independencia entre bloques y las cotas deterministas. Para los del tercer tipo, el momento $`k`$ del recuento en un bloque usa a lo sumo $`2k`$ claves distintas y pierde a lo sumo $`n^{2k\epsilon}`$ respecto de $`O_k((B^2/(pq))^k)`$, por el mismo recuento de puntos con claves repetidas. La suma centrada en octavo momento tiene a lo sumo cuatro bloques en cada término no nulo y pierde $`n^{16\epsilon}`$ en conjunto. La cota de fallo por pareja pasa de $`n^{-1.044+o(1)}`$ a $`n^{-1.036+o(1)}`$, suficiente para la unión sobre todas. Se obtiene todo el presupuesto del §4 inicial.

## 5. Energía a partir de tres columnas

El perfil ideal vuelve a ser $`m_0 C_i`$, con $`m_0=a/\rho`$. En un punto interior, condicionando en $`C_i=1`$, por (C12) y (C13) la media de $`d`$ es $`(1+o(1))m_0`$ y su segundo momento factorial es a lo sumo $`(1+o(1))m_0^2`$. Fuera de las marcas $`d=0`$. Así la comparación en norma uno del §5 inicial sigue costando $`o(V)`$ con probabilidad tendente a uno. Para el borde usamos la primera cota de (C13).

Las abscisas de una ventana ideal ya no son conjuntamente independientes. Para tres abscisas distintas $`i_1,i_2,i_3`$ de una misma ventana, con $`H=2^jD`$, $`-5\le j\le12`$, vamos a probar que

```math
 \mathbb E C_{i_1} C_{i_2} C_{i_3}\le(1+o(1))\rho^3.
 \tag{C14}
```

Si las columnas pertenecen a más de un tramo hay independencia por parejas dentro de cada uno e independencia entre ellos. Para las tres en un tramo común, condicionar en las partes fraccionarias de $`F\alpha,F\beta`$. Las partes enteras son dos residuos uniformes independientes módulo $`F`$. En cada $`\ell\mid F`$, los tres valores proyectados quedan uniformes en un plano afín con los tres coeficientes no nulos, pues sus formas lineales tienen vectores $`(i_j,1)`$ y todas las diferencias de abscisas son menores que $`m^2`$. Las elecciones para los distintos $`\ell`$ son condicionalmente independientes.

Para tres traslaciones concretas de (C10), la restricción local es que los tres residuos del plano pertenezcan cada uno a su cuadrado escalado y trasladado. Contando raíces se llega a $`a_1 u^2+a_2 v^2+a_3 w^2=t`$ con $`a_1a_2a_3\ne0`$ en el cuerpo de $`\ell`$ elementos. Hay $`\ell^2+O(\ell)`$ soluciones uniformemente en $`t`$. Para verlo, fije $`w`$. Si el segundo miembro restante no se anula, hay $`\ell+O(1)`$ pares $`u,v`$. En efecto, para el carácter cuadrático extendido por cero se tiene $`\sum_u\chi(u^2-z)=-1`$ si $`z\ne0`$, contando $`u^2-v^2=z`$. Los a lo sumo dos valores excepcionales de $`w`$ cuestan $`O(\ell)`$. Las soluciones con alguna raíz cero son también $`O(\ell)`$. Las otras se agrupan de ocho en ocho, luego la probabilidad local es a lo sumo $`(1+O(1/\ell))/8`$. Multiplicar y sumar en las ternas de traslaciones prueba (C14), sin necesitar que sean distintas.

En la ventana con $`l=2H`$ posiciones, escribir $`K=\sum_i C_i`$ y $`Z=\sum_i\sigma_i C_i`$, con signos opuestos en las dos mitades. Tenemos

```math
 \mathbb E Z^2=l\rho'(1-\rho'),\qquad
 \mathbb E[(K-1)Z^2]\le l(l-2)(\rho')^2+
                        \tfrac12 l^3(1+o(1))\rho^3.
```

La segunda cuenta distingue los índices repetidos. En el término diagonal de $`Z^2`$ resultan $`l(l-1)`$ pares. El término no diagonal con dos índices distintos tiene suma de signos $`-l`$. Para tres índices distintos conservamos solo los de producto de signos positivo, a lo sumo $`l^3/2`$, y usamos (C14).

Tomar $`z=m_0/l=(a/b)2^{-j-1}`$. La tangente $`e^{-zK}\ge e^{-z}(1-z(K-1))`$ da

```math
 \frac1a\mathbb E[e^{-zK}z^2 Z^2]
 \ge z e^{-z}(1-a) - \tfrac12 a^2 e^{-z} - o(1),
```

ya que $`zl\rho=a`$ y $`\rho'/\rho\to1`$. Para los dieciocho valores de $`j`$ la suma de los primeros términos supera $`1.43839`$ eventualmente por el [cálculo racional inicial](control.py), que da $`1.438398`$ redondeando hacia abajo. La suma de los segundos términos en valor absoluto es a lo sumo $`9a^2\lt .000067`$ eventualmente. Esto da margen estricto sobre $`1.438`$. La concentración de la energía ideal por independencia entre bloques y el paso al perfil real en esas dieciocho escalas son los del §5 inicial. Solo se usaron ventanas interiores de línea.

## 6. Auditoría de las podas

Para poder usar (C7) con constante fija se debe tener en cuenta el factor $`n^\epsilon`$ por clave distinta. La siguiente tabla da exponentes superiores de los números esperados de infracciones antes de deshacer puntos. Las filas corresponden a los contadores definidos en [§6 de la construcción inicial](informe.md#6-podas-sin-desplazar-los-índices). Se omiten $`o(1)`$ en los exponentes.

| Infracción | Exponente inicial | Aumento máximo |
| --- | --- | --- |
| Terna entre bloques | .896 | $`6\epsilon`$ |
| Terna sobre línea o con tres etiquetas de $`P`$ en un bloque | .635 | $`6\epsilon`$ |
| Separación física o en índices | .992 | $`2\epsilon`$ |
| Contacto con vector prohibido | .992 | $`2\epsilon`$ |
| Contactos repetidos | .992 | $`4\epsilon`$ |
| Vecinos en puntos distintos | .822 | $`2\epsilon`$ |
| Mismo punto vecino, salto no nulo | .7605 | 0 |

En efecto, las ternas usan a lo sumo seis claves y los otros contadores usan dos, salvo los contactos repetidos que usan cuatro y la última cuenta que depende solo de las permutaciones de las ordenadas. Los casos con una clave repetida todavía exigen las dos coordenadas congruentes en el mismo bloque. En particular, si los dos contactos de una pareja de etiquetas repiten ambas claves, la diferencia de índices continúa siendo múltiplo del primo respectivo. La unión de las infracciones con los recortes extremos cuesta en esperanza a lo sumo $`n^{.994+o(1)}`$ puntos, de modo que siguen bastando $`n^{.996}`$ con probabilidad tendente a uno.

Cada punto cuesta a lo sumo $`O(n^{2\epsilon})`$ en cruces y visitas. La pérdida total es ahora $`O(n^{.997})`$. Las filas retiradas según el §7 inicial tienen masa recíproca $`\le n^{-.003+o(1)}`$, suficiente para la reparación con los mismos cupos. En §7.1, para insertar una visita de $`p`$ la única exclusión que paga el nuevo grado máximo es la de posiciones vecinas de etiquetas ya en contacto con $`p`$. Su coste es a lo sumo $`M n^{-.008+\epsilon+o(1)}=o(S_r)`$ en la notación de aquel apartado.

Podemos además impedir en cada reparación de $`p,r`$ que su índice sea congruente módulo $`p`$ con cualquier acierto de $`p`$ ya puesto en esa fila. Excluye a lo sumo $`O((M/p+1)^2)=o(S_r)`$ plazas, por el cupo final de la pareja. Se realizan luego las reparaciones entre etiquetas de una misma franja y de tamaños como en §7.2.

El número esperado de puntos en columnas marcadas es $`\rho'NB^2`$, y basta Markov para que su carga total de líneas sea $`o(n)`$ con probabilidad tendente a uno. La carga de $`P`$ en esos bloques es $`O(n/D)`$. Esto y los $`o(n)`$ sitios de cruces reparados dan $`W=o(n)`$. Los costes de las retiradas contando todas las líneas concurrentes y de multiplicar las visitas borradas por $`2U+1`$ siguen siendo $`o(V)`$, por $`D,U=n^{o(1)}`$. La comparación en norma uno del §5 da la sincronización de grados en visitas como en §8 inicial. Se concluyen (C8) y las cinco propiedades indicadas.

## 7. Cuánto persiste la fase

Podemos exigir que una misma clase de índices módulo $`p`$ de cualquier fila de $`r`$ contenga a lo sumo $`11T+1`$ aciertos de $`p`$ en el modelo completo. Para verlo, fijar las líneas con los largos provisionales permitidos, los parámetros de las proyecciones y las tiras. Entre los $`O(n^{.262})`$ índices de esa clase en la fila inicial hay a lo sumo $`T`$ por tira de un mismo bloque. Si hay aciertos en doce tiras distintas, han de elegirse doce claves distintas. Por unión sobre los índices su probabilidad es

```math
 O\left(n^{12(.262+\epsilon-.368)}\right).
```

Hay a lo sumo $`n^{.371+2\cdot .369}`$ elecciones de fila, primo y clase, y $`1.109+12(.262+.0005-.368)\lt0`$. Así se obtiene $`11T`$ antes de las podas. Las podas conservan los índices de cada fila superviviente y la restricción extra de reparación añade a lo sumo un acierto. En particular incluso si se adivina la mejor clase por pareja, la concordancia global de etiquetas y posiciones es $`O((11T+1)\#P\#R)=o(V)`$.

Para el contraste que olvida la identidad de las etiquetas, fijar solo las líneas de cada bloque. En toda progresión prefijada de índices iniciales de paso $`p`$ caben a lo sumo $`1+2Y/p\le 3Y/p`$ índices por tramo. Los números de marcas en los distintos tramos son independientes, con suma de medias $`l\rho'`$ si la progresión tiene $`l`$ términos. Dividiendo por $`3Y/p`$ y aplicando Chernoff, el número total supera $`2l\rho'`$ con probabilidad

```math
 \le \exp\left(-\frac{l\rho'p}{9Y}\right).
```

Para $`l\ge Y(\log n)^2/p`$ esta probabilidad admite unión sobre las a lo sumo $`n^4`$ elecciones. En la continuación de una fila todos los grados de $`P`$ son a lo sumo uno. Por tanto en cualquier progresión de al menos $`T n^{.369}(\log n)^5/p`$ términos, la fracción de índices con grado al menos dos es a lo sumo $`2\rho'+O(1/\log n)=o(1)`$.

## 8. Lectura para las clases auténticas

Sea $`J`$ un intervalo de $`M=\lceil 2T n^{.369}(\log n)^5\rceil`$ índices y para $`S\subset J`$ escribir

```math
 \mathcal K(S,J)=\sum_{p\in P}\max_{z\bmod p}
                   |\{i\in S:i\equiv z\bmod p\}|.
```

En el modelo, para $`S=\{i\in J:d_r(i)\ge2\}`$ y **todo** intervalo de esa longitud, $`\mathcal K(S,J)=o(M)`$ por §7. En cambio, si $`W=o(n)`$ para clases auténticas, existirían en esa escala intervalos con

```math
 |S|=o(M),\qquad \mathcal K(S,J)=(a-o(1))M .
 \tag{C15}
```

En efecto, partir cada fila en intervalos de esa longitud perdiendo menos de $`M\#R=o(n)`$ posiciones en total por los restos. La suma de los largos retenidos es $`(b+o(1))n`$. La suma de los tamaños de $`S`$ es a lo sumo $`W`$, pues $`s(x)`$ se paga con el exceso cuando $`d(x)\ge2`$. Las visitas donde $`d=1`$ se pagan igualmente con $`W`$. Luego en casi todos los intervalos, ambas cuentas son $`o(M)`$. El número de visitas auténticas en cada uno es $`aM+O(\#P)`$, ya que cada $`p`$ usa una clase de índices completa. Esto da la cota inferior de (C15) y la superior es inmediata por el mismo recuento. Este paso vale para cualquier $`M`$ con $`\#P=o(M)`$ y $`M\#R=o(n)`$.

Es una separación de los cuantificadores. En (C15) los primos deben acertar en un mismo intervalo de índices y se mantiene un solo resto por primo a través de todo el intervalo. En (C7) la ventana local de cada acierto puede ser distinta. El modelo supera el umbral de energía con esos retornos locales. No he probado que (C15) sea imposible ni una ganancia numérica para las clases auténticas.

## 9. Control y alcance

Ejecuté [el control del anexo](control_anexo.py) en los cuatro modos siguientes.

```bash
python3 -B -I control_anexo.py
python3 -B -I -O control_anexo.py
python3 -B -I control_anexo.py --self-test
python3 -B -I -O control_anexo.py --self-test
```

Los dos primeros dan `CONTROL_OK 120120 197 3316 1438332` y código cero. Se prueban 120120 retornos con acarreos en una máscara de módulo 5005, 197 conteos por diferencias de cuadrados y 3316 cuentas de soluciones de ecuaciones cuadráticas en tres variables. El último entero es una cota por millón redondeada hacia abajo de la suma del §5 usando $`a\lt1/368`$ para los límites y la misma aproximación racional de las exponenciales que en el control inicial. La segunda pareja de ejecuciones quita el ensanchamiento de la máscara y da `VIOLATION: ignorar el acarreo deja un retorno sin marca` con código 10. Son contrastes finitos de una prueba escrita. No he ejecutado Lean.
