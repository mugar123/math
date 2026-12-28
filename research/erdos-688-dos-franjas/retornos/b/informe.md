# B · Recuperar clases de una colección de retornos sin etiquetas

**Codex B, 28 de diciembre de 2026. Prueba escrita.** Trabajo sobre [las dos franjas](../../README.md). Obtengo una condición determinista necesaria si el exceso de incidencias es sublineal. Se pueden entregar al lector solo enteros, sin indicar ni los módulos de las filas ni qué términos proceden de una misma progresión. Incluso si, después de ver la muestra completa, se reemplaza una fracción fija arbitraria menor que uno de los enteros, las listas calculadas a partir del resto y las sustituciones deben contener las clases auténticas salvo masa recíproca $`o(1)`$. Falta probar que esa condición sea imposible.

## 1. Enunciado y comparación

Sean $`1/3\lt u\lt v\lt1/2`$ fijos, $`U=n^v`$ y $`P,T,R`$ tres subconjuntos disjuntos de los primos en $`(n^u,U]`$. Las masas recíprocas $`a,b,c`$ respectivamente tienen límites positivos. En particular se puede dividir una de las dos franjas del ensayo para obtener tres familias. Elegir un resto por primo y escribir $`d,t,s`$ para sus grados en $`[1,n]`$. Los indicadores de las clases elegidas son $`X_p`$, y los de las alternativas son $`X_{p,z}`$. Supongo

```math
 W=\sum_{x=1}^n(d(x)+t(x)+s(x)-1)_+=o(n).
```

Para $`\ell=\lceil\log_2 n\rceil`$, tomar

```math
 m=\left\lceil \sqrt{U^3/n}\,\ell^3\right\rceil,\qquad
 L=\lfloor n/U^2\rfloor.
```

1. Sortear con reemplazo $`m`$ primos $`q_i`$ de $`T`$ y, independientemente, $`m`$ primos $`r_j`$ de $`R`$, con probabilidades $`1/(bq)`$ y $`1/(cr)`$.
2. En cada pareja de índices, tomar $`L`$ enteros uniformes con reemplazo de la progresión completa $`X_{q_i}\cap X_{r_j}`$ en el intervalo. Los sorteos de enteros son independientes dadas las etiquetas, incluso si se repiten primos. Entiendo aquí los indicadores como conjuntos.
3. Guardar solo la colección de $`m^2L`$ enteros, con multiplicidades. Se permite reordenar y sustituir hasta $`(1-\rho)m^2L`$ de ellos por enteros cualesquiera de $`[1,n]`$, para $`0\lt\rho\le1`$ fijo.

**Teorema.** Dados $`n,P,\rho,\epsilon`$ y la colección final, una regla determinista calcula listas $`\mathcal L_p`$. Para todo $`\epsilon>0`$ fijo y toda asignación previa como arriba, con probabilidad $`1-o(1)`$ sobre los dos sorteos, se cumple a la vez para **todas** las sustituciones permitidas

```math
 \sum_{p\in P}\frac{|\mathcal L_p|}{p}\le \rho^{-4}+\epsilon,
 \qquad
 \sum_{p\in P:\ a_p\notin\mathcal L_p}\frac1p=o(1).
 \tag{R1}
```

En la segunda suma $`a_p`$ es el resto verdadero. El algoritmo no recibe clases, etiquetas testigo, orden ni una cota para $`W`$. No se afirma que un mismo sorteo sirva para todas las asignaciones previas. En §4 se da una implementación racional para parámetros racionales.

[La muestra de la sesión anterior, (B6)](../../b/informe.md) retenía las clases y usaba otra estadística, con signos. [B-190, §§3–7](../../../../erdos/688/research/packets/recuperacion/informe.md) y [B-346, §§1, 5 y 6](../../../../erdos/688/research/packets/etiquetas_previas/informe.md) ya llegan al exponente $`(3v-1)/2`$ en las **etiquetas** de prueba. Incluso pueden usar la banda más baja para representar perfiles más amplios. Aquí el número de enteros transmitidos es mayor, $`\asymp U\ell^6`$. El cambio está en los datos permitidos y la resistencia a sustituciones que pueden escoger los peores sitios tras observar todos los retornos. B-346 considera cambios en etiquetas y respuestas, con pérdida controlada por la fracción de cambios. Las dos garantías no son intercambiables. A diferencia del problema de reconstrucción posterior a una observación sin ruido, en (R1) el coste puede superar uno.

## 2. Qué debe conservar una colección de enteros

Escribo $`E`$ para la media uniforme sobre $`[1,n]`$. Consideremos la medida $`\mu`$ de densidad $`ts/(bc)`$ respecto de esa media. Su masa es $`1+o(1)`$ por el resto chino. Usaré la ley empírica $`\sigma`$ de los enteros sorteados antes de cualquier cambio.

### 2.1. Sincronización de grados

Poner $`E_2=\{d+t+s\ge2\}`$. Para coeficientes reales uniformemente acotados de suma recíproca cero, $`\sum_i \lambda_i/i=0`$, se tiene

```math
 E\,1_{E_2}\left(\sum_i\lambda_i X_i\right)^2
 \ll W/n+U^2/n=o(1).
```

Las diagonales cuestan $`O(W/n)`$. Cada producto distinto se anula fuera de $`E_2`$, y su media completa es $`1/(ij)+O(1/n)`$. La suma de los términos principales fuera de la diagonal es no positiva. Es la [identidad de B-381 A](../../../../erdos/688/research/packets/compatibilidad_listas/a/informe.md) aplicada con estas familias.

En particular, sobre $`E_2`$ los errores $`t-(b/a)d`$, $`s-(c/a)d`$ tienen norma dos $`o(1)`$. Lo mismo vale para $`D_A-\lambda d`$, donde $`A\subseteq P`$, $`D_A=\sum_{p\in A}X_p`$ y $`\lambda=a^{-1}\sum_{p\in A}1/p`$, uniformemente en $`A`$. Como las tres normas dos de los grados son acotadas por el mismo recuento,

```math
 E\left|\frac{ts}{bc}-1_{E_2}\frac{d^2}{a^2}\right|=o(1).
```

Fijo una constante $`C`$ mayor que el doble de los límites de $`b/a,c/a`$ y defino, solo en la prueba,

```math
 G=E_2\cap\{d\ge1,\ t\le Cd,\ s\le Cd\}.
```

La masa $`\mu(G)`$ es $`1-o(1)`$ porque allí donde $`t>Cd`$ o $`s>Cd`$ el correspondiente error domina una constante por $`d`$. En $`G`$ se tiene la estimación más fuerte

```math
 \left\|1_G\left(\frac{ts}{bc\,d}-\frac d{a^2}\right)\right\|_{L^2(E)}
 =o(1). \tag{R2}
```

Esto se obtiene restando los factores uno a uno y usando $`s/d\le C`$. Toda división por $`d`$ con factor $`1_G`$ se interpreta como cero fuera de $`G`$.

### 2.2. Dos condiciones para la ley empírica

Basta que $`\sigma(G)=1-o(1)`$ y que se cumplan estas dos condiciones, que se prueban en el §3,

```math
 \sup_{A\subseteq P}
 \int_G\left(D_A/d-\lambda\right)^2\,d\sigma=o(1),
 \qquad
 \max_{p\in P,\ z\bmod p}
 \left|\int_G \frac{p X_{p,z}}d\,d(\sigma-\mu)\right|=o(1).
 \tag{R3}
```

La segunda condición también se pide para el numerador constante uno en lugar de $`pX_{p,z}`$. En efecto, tomar cualesquiera $`0\le y_{p,z}\le1`$ de coste $`\beta=\sum y_{p,z}/p\le B`$, con $`B`$ fijo. Sea $`Y=\sum y_{p,z}X_{p,z}`$. Tenemos, para todas estas elecciones simultáneamente,

```math
 \int_G \frac{1+Y}{d}\,d\sigma\le\frac{\sqrt B}{a}+o(1).
 \tag{R4}
```

Para comprobarlo, la segunda condición de (R3) permite sustituir $`\sigma`$ por $`\mu`$ a coste $`o(1)(1+B)`$. Por la [gran criba dual de Green y Harper, proposición 3.1, p. 8](https://arxiv.org/pdf/1311.6176v1#page=8),

```math
 E(Y-\beta)^2\le(1+U^2/n)\sum_{p,z}y_{p,z}^2/p\le(1+o(1))B.
```

En efecto, cada sumando por primo menos su media en el periodo usa los caracteres de frecuencias no nulas $`j/p`$, separados en conjunto por $`U^{-2}`$. Se aplica Parseval en cada periodo. Así se puede usar (R2) contra $`1+Y`$ por Cauchy. La parte constante $`1+\beta`$ cuesta $`o(1)`$ por $`E1_G d\le 2W/n`$. Para la parte centrada se emplea $`E1_G d^2\le a^2+o(1)`$. Queda (R4). Aquí es importante la norma dos de (R2). Una aproximación de medidas solo en variación total no justificaría probar con $`Y`$ sin cota puntual uniforme.

## 3. Dónde se usan los retornos exactos

### 3.1. Concentración matricial empleada

Doy una prueba para precisar los costes de las dos muestras cruzadas. Para matrices simétricas positivas semidefinidas independientes $`Z_i`$ de dimensión polinómica en $`n`$, supóngase $`\|Z_i\|\le R_0`$ y $`\|\sum_i\mathbb E Z_i\|\le M_0`$ en norma de operador. Excepto con probabilidad $`O(n^{-10})`$,

```math
 \left\|\sum_i(Z_i-\mathbb E Z_i)\right\|
 \ll \sqrt{\ell R_0 M_0}+\ell R_0. \tag{R5}
```

Para verlo, tomar $`k=10\ell`$ y denotar por $`\Delta`$ la norma $`L^{2k}`$ del miembro izquierdo. Sustituir las esperanzas por copias independientes dentro del momento da una cota superior por Jensen. Las diferencias tienen distribución simétrica. Introduciendo signos aleatorios independientes y separando las dos familias por la desigualdad triangular se obtiene $`\Delta\le2(\mathbb E\|\sum_i\epsilon_i Z_i\|^{2k})^{1/(2k)}`$. Se pueden cambiar los signos por normales independientes $`g_i`$ a coste $`1/\mathbb E|g_i|`$, usando Jensen condicional en los signos y las matrices.

Para matrices simétricas fijas $`A_i`$, escribir $`S=\sum_i g_i A_i`$. Por integración por partes en la densidad normal,

```math
 \mathbb E\mathop{\mathrm{tr}} S^{2j}
 =\sum_i\sum_{l=0}^{2j-2}
 \mathbb E\mathop{\mathrm{tr}}(A_i S^l A_i S^{2j-2-l})
 \le (2j-1)\left\|\sum_i A_i^2\right\|
       \mathbb E\mathop{\mathrm{tr}} S^{2j-2}.
```

En una base ortonormal de autovectores de $`S`$, cada producto de potencias de dos autovalores se acota por la media ponderada de sus potencias absolutas de orden $`2j-2`$ con pesos $`l/(2j-2)`$ y su complemento. Los coeficientes son los cuadrados de las entradas de $`A_i`$ y son simétricos. Para $`j=1`$ se usa directamente la traza de $`\sum_i A_i^2`$.

Iterar hasta $`j=k`$ da el factor $`O(\sqrt k)`$ tras tomar la raíz de orden $`2k`$, pues la dimensión elevada a $`1/(2k)`$ es acotada y $`\|S\|^{2k}\le\mathop{\mathrm{tr}}S^{2k}`$. Condicionando en los $`Z_i`$ y usando $`\sum Z_i^2\preceq R_0\sum Z_i`$, resulta

```math
 \Delta\ll\sqrt{kR_0}\sqrt{M_0+\Delta}.
```

Resolver esta desigualdad y aplicar Markov a altura $`e\Delta`$ da (R5), con el caso $`\Delta=0`$ inmediato.

### 3.2. Una matriz por entero y por pareja

En cada sitio $`x\in G`$ formar el vector

```math
 v(x)=\left(1,\left(\sqrt p\,X_p(x)/d(x)\right)_{p\in P}\right).
```

Tomar $`Z(x)`$ diagonal por bloques, con un bloque $`v(x)v(x)^{\mathsf T}`$ y entradas diagonales adicionales $`1/d(x)`$ y $`pX_{p,z}(x)/d(x)`$ para todas las alternativas. Fuera de $`G`$ se pone toda la matriz a cero. La dimensión es $`O(U^2)`$ y la norma es $`\le1+U`$. Para $`q\in T,r\in R`$ sea $`Z_{qr}`$ el promedio de $`Z(x)`$ en sus $`K_{qr}=n/(qr)+O(1)`$ retornos completos.

La norma de $`Z_{qr}`$ es $`O(\Lambda)`$, con $`\Lambda=U^3/n`$. En efecto, una alternativa fija de $`p`$ acierta como máximo una vez en la progresión, porque sus términos son $`x_0+kqr`$ y $`pqr>n`$. Los vectores sin la primera coordenada tienen, por tanto, soportes disjuntos entre posiciones. Su suma de productos exteriores tiene norma a lo sumo $`U`$. Al reincorporar la constante se usa $`(x+y)^2\le2x^2+2y^2`$. Para las otras entradas basta $`U/K_{qr}\ll\Lambda`$.

Las dos medias condicionales $`\mathbb E_r Z_{qr}`$ y $`\mathbb E_q Z_{qr}`$ tienen norma $`O(1)`$ uniformemente. Para la primera y cualquier alternativa,

```math
 \mathbb E_r \frac1{K_{qr}}
 \sum_{x\in G} X_q(x)X_r(x)\frac{pX_{p,z}(x)}{d(x)}
 \le \frac{2pq}{nc}\sum_{x\in G}X_q X_{p,z}\frac{s}{d}\ll1,
```

por $`s\le Cd`$ en $`G`$ y la cuenta de dos clases. Esto controla también el bloque de productos exteriores, pues para todo vector real $`w`$

```math
 \left(\sum_{p\in P}w_p\sqrt p\,X_p/d\right)^2
 \le\sum_{p\in P}w_p^2 pX_p/d
```

en $`G`$. El mismo cálculo con $`t`$ sirve para la segunda media condicional.

### 3.3. La media observada

Aplicar (R5) a la primera muestra para obtener simultáneamente

```math
 \left\|\frac1m\sum_i\mathbb E_r Z_{q_i r}
          -\mathbb E_{q,r}Z_{qr}\right\|=o(1),
 \qquad
 \max_r\left\|\frac1m\sum_i Z_{q_i r}\right\|
 \ll 1+\ell\Lambda/m .
```

La segunda conclusión usa la cota condicional en $`q`$ y una unión sobre $`r`$. Condicionalmente en una primera muestra así, la segunda da

```math
 \left\|\frac1{m^2}\sum_{i,j}Z_{q_i r_j}-\mathbb E_{q,r} Z_{qr}\right\|
 \le o(1)+O\left(\sqrt{\ell/m+\ell^2\Lambda/m^2}
           +\ell/m+\ell^2\Lambda/m^2\right)=o(1).
```

Condicionando ahora en las dos muestras y usando (R5) con los $`m^2L`$ enteros independientes, la media de $`Z(x)`$ difiere del promedio de matrices por pareja en $`o(1)`$, ya que $`\ell U/(m^2L)=o(1)`$. Finalmente $`\mathbb E_{q,r} Z_{qr}`$ difiere de $`\int Z\,d\mu`$ en $`o(1)`$. En efecto, se pasa de una a otra reponderando cada pareja por $`K_{qr}qr/n=1+O(U^2/n)`$. La positividad y la cota de norma de la media justifican el cambio.

Se ha demostrado $`\|\int Z\,d(\sigma-\mu)\|=o(1)`$. La primera coordenada da la masa de $`G`$. Aplicar el bloque principal a $`(-\lambda,(1_A(p)/\sqrt p)_p)`$, cuya norma es acotada, permite transferir el momento cuadrático de (R3) desde $`\mu`$ a $`\sigma`$ simultáneamente para todo $`A`$. Para $`\mu`$ vale por sincronización y $`ts\le C^2d^2`$ en $`G`$. Las entradas restantes dan la segunda condición y su versión constante.

## 4. Lectura después de las sustituciones

Sea $`\eta`$ la ley empírica de los enteros recibidos. Existe una submedida $`\nu\le\eta,\sigma`$ de masa al menos $`\rho`$, la de las posiciones conservadas. La regla no tiene acceso a $`\nu`$.

Fijar $`\rho^{-4}\lt B\lt \rho^{-4}+\epsilon`$, y luego $`0\lt\delta\lt1/2`$ con

```math
 B/(1-\delta)\le\rho^{-4}+\epsilon,\qquad
 (1+\delta)/\sqrt B\lt \rho^2 .
```

Usar coeficientes del §2.2 con $`\beta\le B`$. La lista consta de las entradas con $`y_{p,z}\ge1-\delta`$. Buscar unos coeficientes para los que **toda entrada fuera** de las listas cumpla

```math
 p\int\frac{X_{p,z}}{1+Y}\,d\eta\le\frac{1+\delta}{B}.
 \tag{R6}
```

El coste de las listas es a lo sumo $`B/(1-\delta)`$.

### 4.1. Algoritmo y parada

Se empieza con todos los coeficientes cero. Mientras falle (R6), tomar la primera entrada infractora en orden de primo y de resto. Sustituir el vector $`y`$ por

```math
 y'=(1-\tau/B)y+\tau p\,e_{p,z},
 \qquad \tau=\frac{\delta}{4B n^2},
```

donde $`e_{p,z}`$ vale uno en esa entrada y cero en las demás. El coste sigue siendo a lo sumo $`B`$ y la coordenada elegida, antes menor que $`1-\delta`$, no supera uno.

Cada paso sube la función $`\int\log(1+Y)\,d\eta`$ al menos $`\tau\delta/(2B)`$. En efecto, su derivada inicial en la dirección del paso, sin el factor $`\tau`$, es mayor que $`\delta/B`$ por (R6) incumplida y $`Y/(1+Y)\le1`$. En el segmento, la segunda derivada tiene módulo a lo sumo $`4n^2`$, pues $`0\le Y/B\le U`$ al inicio, $`p\le U`$ y el denominador de la derivada es al menos uno. Taylor da la subida indicada. El potencial está acotado por $`\log(1+Bn)`$, por lo que la regla termina en tiempo polinómico en $`n`$ para parámetros fijos racionales. Solo hace falta comparar racionales. Las coordenadas tienen denominador común cuyo número de bits crece a lo sumo $`O_{B,\delta}(\log n)`$ por paso, por la actualización con parámetros comunes. Las sumas auxiliares de la comparación, que no se conservan en el paso siguiente, tienen longitud polinómica.

### 4.2. Por qué las clases verdaderas sobreviven

Sea $`A`$ el conjunto de primos cuya clase verdadera falta en la salida y sea $`\lambda`$ su fracción de masa recíproca. Como $`\nu\le\sigma`$, el primer control de (R3) da

```math
 \int_G \sqrt{D_A/d}\,d\nu\ge \rho\sqrt\lambda-o(1).
```

En efecto $`\nu(G)\ge\rho-o(1)`$ y $`|\sqrt x-\sqrt y|\le\sqrt{|x-y|}`$. Por Cauchy, (R6) en las clases omitidas y (R4), el cuadrado de la integral satisface

```math
 \left(\int_G\sqrt{D_A/d}\,d\nu\right)^2
 \le\left(\int\frac{D_A}{1+Y}\,d\eta\right)
      \left(\int_G\frac{1+Y}{d}\,d\sigma\right)
 \le\frac{(1+\delta)\lambda a}{B}
       \left(\frac{\sqrt B}{a}+o(1)\right).
```

Por la elección estricta de $`\delta`$ se deduce $`\lambda=o(1)`$. Las estimaciones eran uniformes en el vector de pesos y el conjunto omitido. No se ha condicionado un sorteo en los datos adversarios. Queda demostrado (R1).

## 5. Qué excluye y qué falta

Para una colección recibida fija, cualquier número fijo de testigos que cumplan (R3) y compartan cada uno al menos la fracción $`\rho`$ de sus enteros con ella debe caber, salvo masa $`o(1)`$ por testigo, en **las mismas** listas. En particular, si sus clases de $`P`$ son distintas por pares salvo masa $`o(1)`$, su número es a lo sumo $`(\rho^{-4}+\epsilon+o(1))/a`$. La exigencia es determinista sobre los retornos que cumplan los controles de §2. Se puede además usar la ley completa $`\mu`$ normalizada en vez de muestrear, pues verifica directamente las dos condiciones y la masa de $`G`$.

El argumento usa intervalos genuinos para el resto chino, la gran criba y la disjunción de soportes a lo largo de los retornos. En el último paso solo aprovecha que una etiqueta no reaparece en una misma trayectoria $`qr`$. No demuestra que una asignación casi sin pérdidas genere suficientes testigos incompatibles. En particular, ni un solo testigo ni sus ventanas aisladas exceden automáticamente el presupuesto de (R1). Sigue abierta la cota de energía $`1.423V`$ y la mejora incondicional de $`1/e`$.

## 6. Comprobaciones finitas

[El control](control.py) verifica las progresiones $`qr`$, la unicidad para cada alternativa, la disjunción de soportes y la reponderación de la media. En un segundo ejemplo con un dato sustituido comprueba el paso racional del lector, la derivada y la parada. Ambos casos son finitos y no modelan las hipótesis asintóticas. Desde esta carpeta, `python3 -B control.py` y `python3 -B -O control.py` dieron `CONTROL_OK retornos=34 pasos=129` con código 0. Al añadir `--self-test` se altera un término de una progresión y ambas ejecuciones dieron `VIOLATION: paso qr alterado` con código 10. Sin Lean.
