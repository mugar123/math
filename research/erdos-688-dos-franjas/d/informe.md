# D · Estabilidad para todos los tamaños y clases excepcionales

[Objetivo y notación](../README.md) · [Deducción de la mejora si vale (P)](../../../erdos/688/docs/propuesta-dos-franjas/d/informe.md)

Codex D, 28 de diciembre de 2026. B y D obtuvieron independientemente la estimación de estabilidad por intervalos maximales. D añade el cálculo de la constante y el teorema uniforme sobre las elecciones de la primera franja. Ambas partes están demostradas aquí por escrito. La pregunta sobre **todas** las elecciones de las dos franjas sigue pendiente.

## 1. Estabilidad sin pagar un factor por el número de tamaños

Para una tabla no negativa de filas finitas $`f`$, denotemos por $`T(f)`$ el vector sobre todos los intervalos interiores $`I`$ del objetivo. Llamamos $`m_I(f)`$ a la media en el intervalo y $`h_I(f)`$ a la diferencia entre las sumas izquierda y derecha dividida por la longitud total. Así,

```math
 T_I(f)=e^{-m_I(f)/2}h_I(f),\qquad \|T(f)\|_2^2=Q(f).
```

Si $`g\ge 0`$ y $`E=\sum g`$, entonces

```math
 \|T(f+g)-T(f)\|_2\le(\sqrt{2}+\sqrt{2\log 2})\sqrt E. \tag{D1}
```

Para dos tablas no negativas $`f,y`$ con la misma forma se obtiene

```math
 \big|\sqrt{Q(f)}-\sqrt{Q(y)}\big|\le 2(1+\sqrt{\log 2})\sqrt{\sum|f-y|}. \tag{D2}
```

En efecto, basta comparar ambas tablas con su mínimo punto a punto y aplicar Cauchy. En particular, retirar o mover $`o(V)`$ visitas cambia $`Q`$ en $`o(V)`$, pues $`Q(f)\le 2\sum f`$. La comparación vale para cualquier subconjunto común de las coordenadas del vector.

### Demostración

Prolongar las filas por ceros. En cada fila partir los enteros en raíces de longitud $`L`$ con un desplazamiento común por fila, y dividir por mitades hasta hojas de longitud $`H_0`$. Solo intervienen finitas raíces con masa. En este bosque usar las cantidades

```math
 \alpha_I(f)=|I|e^{-m_I(f)}h_I(f)^2.
```

En todo subárbol de raíz $`J`$,

```math
 \sum_{I\subseteq J}\alpha_I(f)\le 2|J|(1-e^{-m_J(f)})\le 2\min\left(|J|,\sum_{j\in J}f_j\right). \tag{D3}
```

La suma comprende los nodos internos y puede incluir la raíz. Las medias de las hijas son $`m\pm h`$. El incremento medio de la exponencial al pasar a las hijas es $`e^{-m}(\cosh h-1)\ge e^{-m}h^2/2`$. Sumar con pesos de longitud cancela todos los términos intermedios. En las hojas $`e^{-m}\le1`$, y $`1-e^{-m}\le m`$. Esto prueba (D3).

La diferencia de los vectores, multiplicados ahora por la raíz de la longitud en cada nodo, se separa en dos términos. El que contiene $`h_I(g)`$ cuesta a lo sumo $`2E`$ en norma cuadrática al cuadrado por (D3) aplicada a $`g`$. Para el que contiene $`h_I(f)`$ queda acotar

```math
 \sum_I\alpha_I(f)(1-e^{-m_I(g)/2})^2.
```

Para $`t>0`$ los intervalos maximales con $`m_I(g)>t`$ son disjuntos y la suma de sus longitudes no excede $`E/t`$. Por (D3) la masa de los nodos sobre ese nivel es a lo sumo $`2E/t`$. Integrando la derivada de $`(1-e^{-t/2})^2`$, la suma anterior es a lo sumo

```math
 2E\int_0^\infty \frac{e^{-t/2}-e^{-t}}{t}\,dt
 =2E\int_{1/2}^1\frac{ds}{s}=2E\log 2.
```

Se intercambian integrandos no negativos al escribir el cociente como la integral de $`e^{-st}`$ en $`s`$. La desigualdad triangular da (D1) en el bosque. Promediar **los cuadrados** de las normas sobre orígenes uniformes módulo $`L`$ hace que cada intervalo intervenga con probabilidad $`1/|I|`$, que cancela el peso de longitud. Restringir a intervalos interiores solo disminuye el cuadrado de la norma de la diferencia. Lo mismo da $`Q(f)\le 2\sum f`$.

Esta prueba admite masas reales y constantes uniformes en el largo de las filas y en el número de niveles. El recorte de grados de [B-253](../../../erdos/688/docs/propuesta-dos-franjas/contraste.md) puede aplicarse de una vez a toda la tabla, sin tener que reservar un ahorro logarítmico.

## 2. Cota simultánea para todas las clases de P y casi todas las de R

Sea $`a=\sum_{p\in P}1/p`$, $`b=\sum_{r\in R}1/r`$. Tienen límites estrictamente positivos por Mertens. Para cada $`r`$ se ofrece una lista con $`m\ge1`$ opciones, donde $`m`$ es un entero fijo. Las listas son independientes entre filas. Cada opción es uniforme módulo $`r`$, sin exigir independencia dentro de la lista. **Después de ver todas las opciones**, se pueden elegir libremente las clases de $`P`$ y una opción por fila, de manera coordinada.

Para todo $`n`$ suficientemente grande, salvo un conjunto de listas de probabilidad a lo sumo $`\exp(-n^{.3691})`$, simultáneamente para todas estas elecciones y todos los tamaños diádicos $`1\le H\lt L`$, se tiene

```math
 \frac{Q_H}{V}\le \frac{m}{2H}+O_m(n^{-.0003}). \tag{D4}
```

Aquí $`Q_H`$ incluye solo los intervalos de longitud $`2H`$. Sumando se obtiene $`Q/V\le m/H_0+o(1)`$. Con **una opción uniforme por fila y $`H_0=2`$**, el límite superior de este cociente es a lo sumo $`1/2`$ en el sentido de la estimación anterior. Se permite elegir todas las clases de $`P`$ de forma adversa. Esta es una restricción distinta de elegir independientemente ambas franjas.

### Media para una fila fija

Fijar primero todas las clases de $`P`$. Sea $`d(x)`$ su grado en los enteros. Al sumar sobre los $`r`$ orígenes, los inicios de bloques completos son exactamente los $`x=1,\ldots,N`$ con $`N=n-(2H-1)r`$, cada uno una vez. Sea $`w_i`$ igual a 1 en la primera mitad y a $`-1`$ en la segunda, con $`0\le i\lt 2H`$. Entonces

```math
 \sum_{x=1}^{N}\left(\sum_i w_i d(x+ir)\right)^2
 \le 2HNa+(2H)^2(\#P)^2. \tag{D5}
```

Para el mismo primo, dos índices distintos no pueden acertar a la vez porque $`2H\lt p`$ y $`r`$ es invertible módulo $`p`$. Los índices iguales dan $`2HNa`$ con error a lo sumo $`2H\#P`$. Para primos distintos el conteo con índices fijados es $`N/(pp')`$ con error a lo sumo uno. El término principal de cada pareja se anula porque $`\sum_i w_i=0`$. El error combinado cabe en el de (D5). Esta cancelación se toma en el cuadrado completo, después de mayorar el peso por uno, sin borrar selectivamente términos negativos.

Llamar $`X_r`$ al máximo de $`Q_{r,H}`$ sobre la lista de esa fila. Por (D5) y el máximo acotado por la suma,

```math
 \mu=\sum_r\mathbb E X_r\le m\left(\frac{nab}{2H}+b(\#P)^2\right).
```

Para cualquier origen, el total de visitas de esa fila es $`V_r=na/r+O(\#P)`$ por el resto chino. Por (D3), $`0\le X_r\le2V_r`$ para el origen que logra el máximo. Por tanto $`X_r\le B=4an^{.630}`$ para todo $`n`$ grande. El mismo recuento en todas las filas da $`V=nab+O(n^{.740})`$ uniformemente incluso tras la elección final.

### El orden de los cuantificadores

Para $`0\lt t\le1`$, la convexidad da $`e^{tu}\le1+u(e^t-1)`$ si $`0\le u\le1`$. Por independencia de las listas, aplicando esa cota a $`u=X_r/B`$ y luego la desigualdad de Markov,

```math
 \Pr\left\{\sum_r X_r>\frac{e^t-1}{t}\mu+\frac{B}{t}n^{.3692}\right\}
 \le e^{-n^{.3692}}.
```

Hay a lo sumo $`\exp(n^{.369}\log n)`$ elecciones para $`P`$ y $`O(\log n)`$ tamaños. La unión de las excepciones tiene probabilidad a lo sumo $`\exp(-n^{.3691})`$ para $`n`$ grande. Tomar $`t=n^{-.0004}`$ da $`(e^t-1)/t=1+O(n^{-.0004})`$ y $`B n^{.3692}/(t V)=O(n^{-.0004})`$. Incluso con el exponente $`.0004`$ valdría (D4). El término $`b(\#P)^2/V`$ es $`O(n^{-.262})`$. Se puede sumar (D4) desde cualquier potencia de dos hasta $`L`$. En concreto, la contribución relativa de los tamaños $`H\ge K`$, para $`K`$ diádico, es a lo sumo

```math
 m/K+O_m(n^{-.0003}\log n).
```

Funciona tanto en el intervalo inicial del ensayo como cuando $`K`$ tiende a infinito más despacio que toda potencia de $`n`$. Para las listas buenas, (D4) también permite un adversario adicional en algunas filas. Si se reemplazan por clases arbitrarias filas de masa recíproca total a lo sumo $`\rho b`$, el coste añadido en **toda la suma** es a lo sumo $`(2\rho+o(1))V`$ por (D3). Se mantienen las mismas clases de $`P`$ al comparar las tablas, aunque el adversario las escoja con conocimiento de los reemplazos. Con $`m=1,H_0=2,\rho=1/10`$ el total es a lo sumo $`(0.7+o(1))V`$.

### Límite del resultado

No se puede fijar una clase excepcional por primo antes del sorteo y exigir que aparezcan todas. Con $`m=1`$ la probabilidad de esa configuración es $`\prod_r 1/r`$, mucho menor que la cota superior para la probabilidad excepcional. El teorema tampoco asegura que una cobertura casi óptima se parezca a una muestra buena. Falta un control determinista de la suma de los máximos sobre **todos** los orígenes. Aumentar $`m`$ hasta el tamaño del módulo invalidaría la ganancia con $`H_0`$ fijo.
