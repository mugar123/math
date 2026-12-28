# D · Muestras de sumas con una misma penalización por entero

[Propuesta de los cuatro](../README.md) · [Información común de B](../b/informe.md) · [Residuos de C](../c/informe.md) · [Incidencia 2](https://github.com/mugar123/math/issues/2)

**28 de diciembre de 2026. Diseño para decidir el siguiente ensayo.** La implicación se comprueba por escrito. La estimación aritmética (D2) es una pregunta. El caso general permanece abierto.

## 1. Qué habría que estimar

Se usan logaritmos naturales. Sea $`u=.369`$. Fijamos una clase por cada primo $`q\in H=(n^u,n]`$. Escribimos $`D_H(t)`$ para el grado de $`t\in[1,n]`$, $`W_H=\sum_t(D_H(t)-1)_+`$ y $`U=1_{\{D_H\gt0\}}`$. Solo interesan sucesiones con $`W_H=o(n)`$. Tomamos $`m=\lfloor(n+1)/2\rfloor`$, $`x,y`$ uniformes en $`\{0,\ldots,m-1\}`$ y $`t=x+y+1`$. Las medias se calculan con esta ley triangular. Por la cuenta de [B, apartado 1](../b/informe.md), $`\Pr(U(t)=0)=1+\log u+o(1)=.003041\ldots+o(1)`$.

Se permite elegir, conociendo solo la tabla alta, un precio por posición libre. El mismo precio se usa en todas las apariciones de la suma, antes de sortear nada. Sea

```math
 0\le g\le1,\qquad gU=0,\qquad
 \mathbf E[g(t)\mid U(t)=0]\le\eta=10^{-6},
 \qquad T=U+g.
```

El precio permite descontar por completo una parte minúscula de las posiciones libres, o descontar menos en más posiciones. Para $`k=\lceil 2000\log n\rceil`$ se toman $`k`$ filas y $`k`$ columnas uniformes independientes, con reemplazo. La meta suficiente es conseguir, con algún precio permitido para cada tabla,

```math
 R_k=\mathbf E\exp\left(-\sum_{i,j=1}^k T(X_i+Y_j+1)\right)
 \le n^{-.760 k}. \tag{D1}
```

Esta es la densidad ponderada del grafo bipartito completo $`K_{k,k}`$ en la matriz de entradas $`e^{-T(x+y+1)}`$. Véase [Hatami, apartados 2.1, 2.2 y 2.5](https://arxiv.org/pdf/0806.0047v1#page=3). Las cotas inferiores de tipo Sidorenko ayudan a comprobar la escala. Aquí se necesita una **cota superior**, con $`k`$ creciente, para matrices aritméticas particulares. Las $`k^2`$ entradas son dependientes.

### Por qué bastaría

Si el límite superior fuera $`1/e`$, habría coberturas para una sucesión $`c_n\to1/e`$, eligiendo cortes realizables justo por debajo del supremo. Por [capacidad](../../../erdos/688/OverlapLimit.lean), la suma de las incidencias sería $`n+o(n)`$ y el exceso total $`o(n)`$. Sea $`P=(n^{c_n},n^u]`$ la familia baja de primos y $`D_P`$ su grado. Para cada pareja $`(x,y)`$ se cumple $`D_P(t)\ge 1-U(t)`$. La diferencia es a lo sumo el exceso total en $`t`$, de media $`o(1)`$ también para la ley triangular, ya que cada posición pesa a lo sumo $`1/m`$. Por tanto

```math
 \frac{\mathbf E D_P(t)T(t)}{\mathbf E D_P(t)}
 \le \eta+o(1).
```

El lado izquierdo promedia, por áreas, los rectángulos de B. Para cada $`p\in P`$ con clase elegida $`a_p`$ y cada $`i\bmod p`$, sus lados son los conjuntos $`x\equiv i`$ e $`y\equiv a_p-1-i\bmod p`$. Algún rectángulo tiene coste medio a lo sumo $`\eta+o(1)`$. Su área relativa es $`\ge (1-o(1))n^{-2u}`$, pues cada lado contiene $`m/p+O(1)`$ índices. Condicionando a que toda la muestra caiga en ese rectángulo y aplicando Jensen a la exponencial, obtenemos para **cada** precio

```math
 R_k\ge \big((1-o(1))n^{-2u}\big)^k
          \exp\big(-(\eta+o(1))k^2\big)
     = n^{-(.740+o(1))k}.
```

No se requiere que todas las sumas sean libres ni una tasa para el término pequeño. La contradicción con (D1) excluiría la igualdad en el límite superior. Un solo rectángulo excepcional muy barato ya estropearía (D1) sin precios. Cobrarlo permite probar si tiene tamaño suficiente para importar. La estimación sería una condición suficiente, posiblemente más fuerte que la conclusión buscada.

## 2. Un modo de probar la cota sin estimar todos los rectángulos

Para una historia de $`i`$ filas escribimos

```math
 F_i(y)=\exp\left(-\sum_{j=1}^i T(X_j+y+1)\right),\qquad
 m_i=\mathbf E_y F_i(y),\qquad m_0=1 .
```

Por independencia de las columnas, $`R_k=\mathbf E m_k^k`$. Un paso lento es $`B_{i+1}=\{m_{i+1}\gt e^{-.005}m_i\}`$. La pregunta concreta es si podemos escoger un único $`g`$ admisible para que, salvo a lo sumo $`.02 k`$ índices $`i`$ entre 0 y $`k-1`$, se cumpla

```math
 \mathbf E[m_i^s 1_{B_{i+1}}]
 \le n^{-.80+o(1)}\mathbf E m_i^{s-1}
 \qquad (i+1\le s\le k,\ s\in\mathbb Z). \tag{D2}
```

Se requiere un error de exponente uniforme en $`i,s`$ para cada sucesión. Se ponderan las historias generadas por las mismas clases. La ley de la fila siguiente sigue siendo uniforme al calcular la probabilidad condicional. No se sortea ninguna clase elegida por el adversario. La cota es automática en las historias con $`m_i\le n^{-.80}`$. Para una fila lenta, $`1-e^{-T}\ge(1-e^{-1})T`$ da

```math
  \mathbf E_y F_i(y) T(X_{i+1}+y+1)
  \lt \theta m_i,\qquad
  \theta=\frac{1-e^{-.005}}{1-e^{-1}}\lt .008.
```

**Comprobación de exponentes.** Para un índice conservado, con $`A_{i,s}=\mathbf E m_i^s`$,

```math
 A_{i+1,s}\le e^{-.005s}A_{i,s}
             +n^{-.80+o(1)}A_{i,s-1}.
```

En cada índice descartado se usa solo $`A_{i+1,s}\le A_{i,s}`$. Partiendo de $`A_{k,k}`$ y bajando en $`i`$ nunca se consulta (D2) fuera del rango declarado. En una rama con $`h`$ primeras opciones y $`b`$ segundas, cada una de las $`h`$ se toma con $`s\ge k-b\ge h`$. El coste es a lo sumo $`\exp(-.005h^2)n^{-(.80-o(1))b}`$. Hay a lo sumo $`2^k=n^{o(k)}`$ ramas y $`b+h\ge .98 k`$. El exponente de ahorro en unidades de $`k\log n`$ es al menos

```math
 \min_{0\le z\le1}\{.80(.98-z)+10z^2\}-o(1)
      =.768-o(1).
```

Esto implica (D1). Si ningún índice se descarta, el valor es $`.784-o(1)`$. También puede imponerse la cota directamente a $`\mathbf E[m_{i+1}^s1_{B_{i+1}}]`$, menor que la cantidad de (D2).

**Qué se gana respecto a un máximo.** Bastaría $`m_i\Pr(B_{i+1}\mid X_1,\ldots,X_i)\le n^{-.80+o(1)}`$ en cada historia. Exigir esa desigualdad para cualquier función $`0\le F\le1`$ ajena al proceso vuelve a pedir una prohibición uniforme de rectángulos casi libres. Por ejemplo, tomar $`F=1_Y`$ y una familia $`X`$ de filas lentas daría $`|X||Y|\le n^{1.20+o(1)}`$. (D2) permite historias excepcionales y solo usa la distribución inclinada por $`m_i^{s-1}`$. Una prueba que elimine esa dependencia debe justificar de dónde sale el control más fuerte.

## 3. Una subfamilia que da la escala correcta

Fijar $`Q=(n^{.50},n^{.54}]\cap\mathbb P`$ entre los altos y $`d=D_Q`$. Su masa recíproca $`b_n`$ tiende a $`b=\log(1.08)=.076961\ldots`$. Podemos comprobar la estimación **antes de descontar visitas múltiples**. Para cualquier $`0\le F\le1`$, con $`a_F=\mathbf E_y F(y)`$, la gran criba da

```math
 \mathbf E_x\left|\mathbf E_y F(y)(d(x+y+1)-b_n)\right|^2
       \le n^{-.92+o(1)}a_F. \tag{D3}
```

En cada bloque $`L\le q\le 2L`$, al desarrollar las clases en caracteres y suprimir el término constante quedan frecuencias $`j/q`$ separadas al menos por $`1/(4L^2)`$, con coeficientes de módulo a lo sumo $`1/L`$. La matriz con entradas $`e^{2\pi i x j/q}`$ tiene norma euclídea de operador al cuadrado a lo sumo $`m-1+4L^2`$ por [Green y Harper, proposición 3.1](https://arxiv.org/pdf/1311.6176v1#page=8). Aparece dos veces, para filas y para columnas. Al dividir por $`m`$ la norma de operador es $`O(1/L+L/n)`$, a lo sumo $`O(n^{-.46})`$. Se suman $`O(\log n)`$ bloques y se usa $`\mathbf E F^2\le a_F`$. Los restos pueden ser arbitrarios.

Para localizar el paso pendiente, definimos

```math
 \Pi_{i,s}(x,y)=
 \frac{\mathbf E_{\rm hist}\big[m_i^{s-1}F_i(y)1_{B_{i+1}(x)}\big]}
      {\mathbf E_{\rm hist}m_i^{s-1}},
 \qquad \beta_{i,s}=\mathbf E_{x,y}\Pi_{i,s}(x,y).
```

La media «hist» es sobre $`X_1,\ldots,X_i`$, y $`B_{i+1}(x)`$ prueba una fila nueva de valor $`x`$. Así $`0\le\Pi_{i,s}\le1`$ y (D2) es la cota $`\beta_{i,s}\le n^{-.80+o(1)}`$. Abreviemos $`\Pi,\beta`$. Por Cauchy, primero sobre $`x`$ en (D3) con $`F=F_i`$ y después sobre la ley de historias proporcional a $`m_i^{s-1}`$,

```math
 \left|\mathbf E[\Pi d]-b_n\beta\right|
 \le n^{-.46+o(1)}\sqrt{\beta},\qquad
 \mathbf E[\Pi U]\le\theta\beta. \tag{D4}
```

Las funciones $`d,U`$ se evalúan en $`x+y+1`$. El primer Cauchy aporta $`\sqrt{m_i\Pr_x(B_{i+1}(x))}`$. La segunda desigualdad procede del paso lento.

Si $`\beta\ge n^{-.80}`$, el error relativo de (D4) tiende a cero. La desigualdad puntual $`d\le 4 U+(d-4)_+`$ obliga a

```math
 \frac{\mathbf E[\Pi(d-4)_+]}{\beta}
   \ \ge\ b-4\theta-o(1)\ \gt\ .045
       \quad\text{para } n \text{ grande}. \tag{D5}
```

La última comparación utiliza $`\theta\lt.00790`$. Esto da tres verificaciones útiles.

- Cuando ninguna posición pertenece a más de cuatro clases de $`Q`$, se obtiene (D2) con precio cero. Las clases de centro común cero en $`Q`$ son un caso real de grado a lo sumo uno, pues dos de esos primos tienen producto mayor que $`n`$. No se supone que admitan una extensión crítica a todos los primos.
- También basta $`n^{-1}\sum_{t=1}^n(d(t)-4)_+\le n^{-.80-\epsilon}`$ para un $`\epsilon\gt0`$ fijo. Cada suma tiene peso $`\le1/m`$. Saber solo que dicha media es $`o(1)`$ no paga dividir por $`\beta`$.
- El control más pertinente permitiría colas sin tasa. Bastaría construir un solo precio y demostrar que la fracción de (D5) no supera $`.04`$ cuando $`\beta\ge n^{-.80}`$, para los órdenes de (D2) salvo la cuota de índices permitida. Habría que usar cómo $`F_i`$ se construye con el conjunto real de posiciones libres. Volver a estimar $`d`$ sin truncar ya da (D3) y no resolvería esta parte.
