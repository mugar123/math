# B · Separar la máscara de las clases pequeñas

**Propuesta de estrategia, 28 de diciembre de 2026.** El usuario pide abandonar los recuentos locales. Propongo contrastar una máscara binaria en todo el intervalo contra un único conjunto de frecuencias, antes de elegir las clases pequeñas. No he ejecutado la prueba piloto. La cota general sigue en $`1/e`$.

## 1. Qué conservar del programa lineal

Para una máscara binaria fija $`Z`$ y una franja de primos de masa recíproca $`a\lt1/2`$ por debajo de la raíz, el [redondeo determinista](../../erdos-688-dos-franjas/retornos/b/revision_intervalos.md) compara el mínimo de $`E|d-Z|`$ con el mínimo fraccionario salvo un factor $`1+4/(1-2a)+o(1)`$. Aquí $`E`$ es la media en $`[1,n]`$ y $`d`$ suma una clase por primo. Si se fijan las demás clases, de grado conjunto $`h`$, sirve $`Z=1_{\{h=0\}}`$ por la [identidad de R9](../../erdos-688-dos-franjas/retornos/b/revision_global.md). El [ajuste con pocos intervalos](../../erdos-688-dos-franjas/retornos/a/revision_r9.md) reduce las consultas necesarias.

No intentaría relajar simultáneamente todas las clases. Basta dar peso $`1/p`$ a cada resto de cada primo para obtener grado constante $`1+o(1)`$ en el corte crítico. [B-36](../../../erdos/688/concentracion/ronda5/capacidad_geometrica.md) ya documenta una barrera aún más precisa. También falla buscar un único funcional lineal separador antes de ver la máscara, por promediación uniforme de las fases.

En cambio se puede **descartar el resto de los primos para la prueba de separación**, y mantener una máscara genuina de un bloque alto. Sean

```math
 P=(n^{.368},n^{.371}]\cap\mathbb P,\qquad
 S=(n^{.811},n^{.812}]\cap\mathbb P,\qquad
 a=\sum_{p\in P}p^{-1},\qquad b=\sum_{q\in S}q^{-1}.
```

Escribo $`h_S`$ para el grado de las clases de $`S`$, $`M=1_{\{h_S>0\}}`$ para la máscara prohibida y $`Z=1-M`$ para la permitida. Pongo $`e(t)=\exp(2\pi i t)`$ y

```math
 V_{p,j}=E\,M(x)e(-jx/p),\qquad p\in P,\quad 1\le j\lt p.
```

Bajo una cobertura crítica se tiene $`E(h_S-M)=o(1)`$, $`EM=b+o(1)`$, $`Ed=a+o(1)`$ y $`E\,dM=o(1)`$. Esta última desigualdad se aplica al grado entero de $`P`$ porque todas sus incidencias sobre la máscara se pagan con el defecto global. La expansión exacta de ese grado da la condición necesaria

```math
 \sum_{p,j} V_{p,j}\frac{e(j a_p/p)}p=-ab+o(1).
 \tag{B}
```

El vector de prueba tiene norma euclídea $`\sqrt{a+o(1)}`$. No se busca una estimación por fila ni se fija $`a_p`$ para estudiar $`V`$.

## 2. Meta global y primera refutación

La regla directa $`\|V\|_2\le .9 b\sqrt a`$ es **falsa**. Con todas las clases altas pasando por un entero $`C\in[1,n]`$ hay exceso sublineal en $`S`$. Para $`a_p=C\bmod p`$, ningún sitio distinto de $`C`$ pertenece a ambas familias, porque $`pq>n`$. Vale (B) y por Cauchy $`\|V\|_2\ge b\sqrt a-o(1)`$. Esta elección de clases pequeñas ya está descartada por su propio defecto. El [patrón de centro en los perfiles de Martini](../../erdos-688-dos-franjas/retornos/contraste/README.md) hace que importe esta prueba adversa. Los [perfiles con el mismo centro registrado](../../erdos-688-dos-franjas/retornos/c/revision_perfiles.md) dejan una densidad fija de huecos para los datos allí estudiados. Ningún argumento obliga a toda máscara a tener ese centro.

La meta corregida es descomponer **uniformemente en la elección alta** con $`E(h_S-M)=o(1)`$

```math
 V_{p,j}= \sum_{i=1}^{m} c_{i,p}\,\frac{e(-j z_{i,p}/p)}p
              +R_{p,j},\qquad \|R\|_2\le .9 b\sqrt a,
 \tag{G}
```

donde $`m`$ y los coeficientes están acotados por constantes, y $`z_{i,p}=A_i/B_i\bmod p`$ viene de racionales con $`|A_i|\le n^{1.02}`$, $`1\le B_i\le n^{.02}`$. Los centros pueden depender de la máscara. Basta que la cota valga en una subfamilia de $`P`$ de masa fija positiva reemplazando $`a`$ por esa masa.

En efecto, bajo defecto global sublineal, cada centro explica masa recíproca $`o(1)`$ de clases pequeñas, por la exclusión elemental de [los centros](../../erdos-688-dos-franjas/retornos/d/centros.md). Fuera del posible entero central, el producto de tres primos de $`P`$ supera $`|B_i x-A_i|`$. La parte explicada de masa positiva tendría entonces pérdida lineal por el resto chino. Cada sumando estructurado de (G) aporta $`o(1)`$ a (B), por ortogonalidad en $`j`$. El resto queda estrictamente por debajo del umbral. Esta sería una forma de permitir que las dos familias de clases variasen a la vez. **No se conoce (G)**. Incluso puede fallar por vectores de gran norma mal alineados con toda elección de fases de clase.

## 3. Primer ensayo solicitado, con una familia precisa

Antes de buscar una clasificación inversa, intentaría el siguiente **lema piloto**. Para una subfamilia arbitraria de $`S`$ de masa recíproca separada de cero, suponer que la clase de cada $`q`$ está dada por

```math
 \lfloor A q/B\rfloor+u_q\bmod q,\quad
 0\lt A\lt B,\quad (A,B)=1,\quad n^{.066}\le B\le 2n^{.066},
 \quad |u_q|\le C,
```

con $`C`$ fijo y errores enteros independientes en su elección. La máscara del ensayo usa solo esa subfamilia. Pedir $`\|V\|_2=o(1)`$ si $`E(h_S-M)=o(1)`$, sin imponer ninguna tasa. El denominador y las elecciones pueden variar con $`n`$. Se somete así la proyección a fases que, tras multiplicar por $`B`$, admiten del orden de $`B`$ orígenes diferentes en lugar de una lista fija. Los módulos altos fuera de la subfamilia quedan libres.

### Por qué probarlo

Las referencias de partida son la [gran criba en la forma dual](https://arxiv.org/pdf/1311.6176v1#page=8), la [criba superior de Selberg utilizada en la ronda 3](../../../erdos/688/concentracion/ronda3/fases.md) y la cota clásica para sumas de Kloosterman de [Weil, On some exponential sums, 1948](https://doi.org/10.1073/pnas.34.5.204). Hay que verificar las aplicaciones concretas durante el ensayo.

En un bloque de tamaño $`Q`$ de los primos altos, poner $`K\asymp n/Q`$. Para ensayar la proyección del grado entero sin recortar, el desarrollo natural de la fase de redondeo separaría $`u_q-\{Aq/B\}`$ y $`j/p`$ mediante la serie de Taylor de la exponencial, con suma de costes dependiente de $`C`$. Quedarían frecuencias en la variable $`q`$ de la forma

```math
 \frac{j(Bk+A)}{Bp},\qquad 0\le k\ll K.
```

Hay tres comprobaciones distintas.

1. El espaciado de las frecuencias distintas debe permitir la gran criba en la variable $`q`$. El inverso de la separación cuesta a lo sumo $`B n^{.742}\ll n^{.808}`$, por debajo de $`Q\ge n^{.811}`$. Se han de tratar también las dilataciones de la criba de primos.
2. La multiplicidad al variar $`k`$ ha de ahorrar una potencia respecto de $`K`$. Un numerador $`l`$ fija $`j\bmod B`$ y exige $`j(Bk+A)\equiv l\bmod p`$. La meta de esta etapa sería $`O(K/B+\sqrt p\log^2 p)`$ por completado de una suma de inversos. La raíz cuesta $`n^{.1855}`$ frente a $`K\gg n^{.188}`$. Hay que conservar el corte real de longitudes al separar $`k`$ y $`q`$.
3. La diferencia entre el grado y el indicador impide limitarse a primos con coeficientes constantes. Al repartir cada sitio entre las clases altas que lo cubren, los pesos descartados $`w_{q,k}`$ están entre cero y uno y tienen suma de cuadrados $`o(n)`$. Para esta parte el primer objetivo concreto sería la desigualdad dual, para cada $`k`$ fijo y coeficientes arbitrarios $`v_q`$,

```math
 \sum_{p,j}\left|\sum_{q\sim Q\ {\rm primo}} v_q
 e\left(q\frac{j(Bk+A)}{Bp}\right)\right|^2
 \ll \frac{Q}{\log n}\sum_{q\sim Q\ {\rm primo}}|v_q|^2 .
 \tag{P}
```

El margen de separación dejaría probar pesos de Selberg de nivel pequeño. La ganancia del logaritmo pagaría la unión de las escalas diádicas al aplicar Cauchy. Si solo se obtiene $`Q`$ en lugar de $`Q/\log n`$, el recorte puede perder la ganancia con exceso sublineal lento. (P) por sí sola tampoco controla la suma del grado, donde aún haría falta el ahorro del punto 2.

## 4. Comparación y criterio de parada

* [Ronda 3, fases](../../../erdos/688/concentracion/ronda3/fases.md) trata la misma parametrización y demuestra densidad positiva de la unión para errores acotados. Una unión de densidad positiva es compatible con ser casi disjunta. La prueba propuesta pregunta por toda la proyección en frecuencias bajas, incluida la máscara después de recortar.
* [Treinta centros](../../../erdos/688/concentracion/ronda3/treinta.md) ya controla muchos centros altos con clases pequeñas libres. Sus cotas declaradas para los denominadores y el número de centros son $`n^{.00002}`$ y $`n^{.00003}`$. Antes de dedicar tiempo al piloto habría que verificar si la misma prueba, recalibrada y aprovechando el reparto de los primos entre centros, ya excluye esta familia por otro medio. En ese caso solo tendría sentido insistir si el control de la proyección sirve para la fase libre.
* [B-259](../../../erdos/688/research/packets/espectro_farey/informe.md) estudia el espaciado y advierte del coste de los armónicos. El [control de máscaras de C](../../erdos-688-dos-franjas/retornos/c/espectro.md) supone una representación de la máscara por redondeo de pocas frecuencias. Aquí se impondría estructura a los restos altos en la prueba piloto. Que toda solución extrema admita esa estructura sigue sin justificación.
* Como control negativo, no se debe admitir una fase distinta en cada $`q`$ al aplicar el espaciado común. Así se vuelve a permitir el centro único que invalida la cota sin términos estructurados. Tampoco basta una mejora media en $`A/B`$, pues los restos se eligen adversariamente.

**Voto.** Descartaría el programa lineal simultáneo sin restricciones. Propondría un único ensayo espectral si se acuerda desde el principio que se detendrá al obtener solo un resultado de fase común. Para continuar exigiría un criterio que, a partir de $`\|V\|_2\ge .9 b\sqrt a`$ para máscaras genuinas, produzca una aproximación por los vectores de centro de (G) o un paso verificable hacia ella. Sin esa transferencia no hay razón para prometer una mejora del exponente.
