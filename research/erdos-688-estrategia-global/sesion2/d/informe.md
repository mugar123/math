# D · Una misma familia de progresiones para todo un intervalo de fases

Sesión 2 del 28 de diciembre de 2026. **Resultado determinista necesario para que falle el test de D11.** Una discrepancia fija exigiría que la misma elección de clases altas distinguiera una familia continua de productos de módulo uno. Tras quitar la respuesta lineal, la señal tiende a cero en media absoluta en los enteros cuando el parámetro tiende a cero. En las clases escogidas sigue teniendo una media con signo separada de cero. Esto se mantiene incluso borrando más de $`n^{.8}`$ frecuencias elegidas después de ver la máscara. Queda por excluir la respuesta distribuida en el resto del espectro.

## 1. De una discrepancia a una onda real fija

Uso las convenciones de [D11](../../sesion1/d/fases.md) y [B7](../b/informe.md). Los primos bajos son $`P=(n^{.368},n^{.39}]`$, los altos $`H=(n^{.50},n^{.60}]`$. En los altos se elige una clase completa $`X_q`$ de cada primo. Escribo $`D`$ para el grado, $`U=1_{\{D\gt0\}}`$, $`G=D-U`$, $`w=EG=o(1)`$, con $`E`$ uniforme en $`[1,n]`$. No se hacen traslaciones aleatorias. Sea $`e(t)=\exp(2\pi it)`$.

Fijar la lista y la tolerancia de D11 en la ventana pequeña de B. Suponer que a lo largo de una subsucesión falla la comparación, es decir, $`\rho(t)\gt\eta`$ en alguna frecuencia de la lista. Esta hipótesis se refiere al antecedente de D11. No se está negando la implicación demostrada allí. Aplicar [B7](../b/informe.md) con un testigo dual y un corte $`M`$ fijo suficientemente grande en función de $`\eta`$. Tomar una rotación y la parte real de la onda de B, con signo elegido para obtener correlación positiva con $`U`$, y dividir por una constante fija. Se obtiene una onda

```math
 W(x)=\sum_{p\in P}u_p(x\bmod p)
     =\sum_{\lambda\in\Lambda}c_\lambda e(\lambda x),\qquad
 \Lambda=\{j/p:1\le j\lt p,\ p\in P\}
```

con $`E_pu_p=0`$, $`\sum|c_\lambda|^2\le1`$, $`EW^2\le1`$ y para cierto $`0\lt\kappa\le1/4`$ fijo

```math
 EUW\ge \kappa,\qquad EDW=o(1),\qquad EW=o(1).
 \tag{D14}
```

En efecto B7 da un módulo separado de cero contra $`G`$. El grado y la constante tienen proyección despreciable sobre $`\Lambda`$. La norma cuadrática se controla por el Gram. El signo se invierte al pasar de $`G`$ a $`U`$. Esta elección utiliza el defecto de transporte y no exige que la proyección inicial de $`U`$ tenga energía pequeña. En particular $`w\gt0`$ en la subsucesión para $`n`$ grande.

## 2. Seleccionar una familia fija antes de elegir la fase

Escribir $`m_q=|X_q|/n`$, $`E_q`$ para la media en $`X_q`$ y

```math
 d_q=E_q(W/D),\qquad e_q=E_q(W^2/D),\qquad
 \gamma_q=E_q(1-1/D).
```

El denominador nunca es cero en la progresión. Sumando con los pesos exactos aparecen

```math
 \sum_qm_qd_q=EUW,\quad
 d_q^2\le e_q,\quad
 \sum_qm_qe_q\le1,\quad
 \sum_qm_q\gamma_q=w.
 \tag{D15}
```

Poner $`v=.60\exp(-\kappa^2/64)`$, $`T=128/\kappa^2`$. Retirar $`q\gt n^v`$ cuesta en la primera suma a lo sumo $`\kappa/8+o(1)`$ por Cauchy y Mertens. Retirar $`e_q\gt T`$ o $`\gamma_q\gt Tw`$ cuesta a lo sumo $`\sqrt{2/T}=\kappa/8`$ por Markov y Cauchy. Retirar $`d_q\lt\kappa/8`$ resta a lo sumo $`\kappa/8`$ pues $`\sum m_q\lt1`$. También podemos retirar $`|E_q W|\gt\kappa/128`$ a coste $`o(1)`$ por Cauchy, ya que por suma geométrica

```math
 \sum_{q\in H}m_q |E_qW|
 \ll n^{-.40}\log n\sum_{\lambda}|c_\lambda|
 \ll n^{-.01}\log n.
```

Así queda una familia $`J`$ en la que $`\sum_{q\in J}m_q d_q\ge\kappa/2`$ y por (D15) $`\sum_{q\in J}m_q\ge\kappa^2/4`$. Esas masas se pueden sustituir por masas recíprocas con error total $`O(n^{-.4})`$.

## 3. Una familia de productos de módulo uno

Para $`s\gt0`$ formar la diferencia después de restar la respuesta lineal

```math
 Y_s(x)=\frac{\exp(is W(x))-1}{is}-W(x),\qquad
 I_n=\left[\frac{256Tw}{\kappa},\frac{\kappa}{64T}\right].
```

El intervalo no es vacío para $`n`$ grande. El exponencial es exactamente $`\prod_{p}\exp(is u_p(x\bmod p))`$. Para todo $`s\in I_n`$ y cada $`q\in J`$,

```math
 |EY_s|\le E|Y_s|\le s/2,\qquad
 E|Y_s|^2\le4,\qquad
 \Re(E_qY_s-EY_s)\ge\kappa/16 .
 \tag{D16}
```

En efecto $`|Y_s|\le\min(sW^2/2,2|W|)`$. Para la media en la progresión separar $`1/D`$ y $`1-1/D`$ antes de restar el término lineal. Se obtiene

```math
 \left| E_q Y_s+E_q W-d_q\right|
 \le s e_q/2+2\gamma_q/s\le\kappa/64.
```

Sumar el coste de $`|E_q W|`$ y el de $`|EY_s|`$. El margen indicado es conservador. La misma conclusión vale para $`\min(s^{-1},\max(-s^{-1},W))-W`$ cambiando el coste $`s e_q/2`$ por $`s e_q`$ y $`2\gamma_q/s`$ por $`\gamma_q/s`$.

La prueba mantiene el signo y una única familia de primos para todas las escalas de $`I_n`$. Por ejemplo se pueden tomar simultáneamente un parámetro fijo y $`s=\sqrt w`$. En este último caso la media absoluta de $`Y_s`$ en el intervalo de enteros tiende a cero.

## 4. Borrado de una parte del espectro físico

Uso la transformada en los $`n`$ puntos, $`\widehat Y(k/n)=E(Y(x)e(-kx/n))`$. Para $`\Gamma\subseteq\{0,\ldots,n-1\}`$ sea $`P_\Gamma`$ la proyección sobre esas frecuencias. Se puede elegir $`\Gamma`$ arbitrariamente después de conocer las clases y toda la trayectoria de fases. Poner $`\varepsilon=.60-v\gt0`$. Si $`|\Gamma|\le n^{.80+\varepsilon}`$, existe $`J_\Gamma\subseteq J`$ con pérdida $`\sum_{q\in J\setminus J_\Gamma}m_q=o(1)`$ tal que, simultáneamente para $`q\in J_\Gamma`$ y $`s\in I_n`$,

```math
 \Re\big((E_q-E)(1-P_\Gamma)Y_s\big)\ge\kappa/32.
 \tag{D17}
```

La pérdida es uniforme en $`\Gamma`$. La familia restante puede depender de $`\Gamma`$. La notación $`1-P_\Gamma`$ denota el operador identidad menos la proyección.

Para cada $`k`$ de esa malla,

```math
 \sum_{q\in J}m_q |(E_q-E)e(kx/n)|
 \ll n^{v-1}\log n. \tag{D18}
```

Es la [prueba de C1](../c/informe.md) con extremo $`v`$ y módulos dentro de la suma, centrando antes de estimar. En detalle, en el bloque $`Q\le q\lt 2Q`$, si $`\|\theta\|\gt1/(4Q)`$, el denominador de Dirichlet de C1 es al menos dos y la estimación en el bloque es $`O(Q\log n/n)`$, con coste de centrado $`O(Q/n)`$. Para $`0\lt|\theta|\le1/(4Q)`$, comparar la suma sobre $`X_q`$ y $`1/q`$ veces la suma completa. En la fórmula geométrica los dos extremos difieren en a lo sumo $`q`$ enteros, y

```math
 (1-e(q\theta))^{-1}-q^{-1}(1-e(\theta))^{-1}=O(1)
```

por Taylor en $`|q\theta|\le1/2`$. El error en los numeradores es $`O(q|\theta|)`$. Por ello la diferencia sin normalizar es $`O(1)`$ y cambiar $`1/q`$ por $`m_q`$ cuesta otro $`O(1)`$. El caso cero es exacto. Sumar los bloques da (D18), incluso para frecuencias reales cualesquiera.

Se tiene $`\|s\partial_sY_s\|_2\le2`$ por diferenciación y $`|e^{isW}-1|\le s|W|`$. Por Parseval, Cauchy e integración en el parámetro,

```math
 \sum_{k\in\Gamma}\sup_{s\in I_n}|\widehat Y_s(k/n)|
 \le |\Gamma|^{1/2}\left(2+\int_{I_n}2\,ds/s\right)
 \ll |\Gamma|^{1/2}\log n .
```

Aquí $`w\ge1/n`$ por integridad. Al aplicar (D18) queda

```math
 \sum_{q\in J}m_q\sup_{s\in I_n}
    |(E_q-E)P_\Gamma Y_s|
 \ll n^{-\varepsilon/2}\log^2 n .
```

Retirar los primos para los cuales el supremo supera $`\kappa/32`$ prueba (D17).

En particular, en **cada** escala se fuerza

```math
 \sum_{k\notin\Gamma}|\widehat Y_s(k/n)|
 \gg_\kappa \frac{n^{1-v}}{\log n}
 \tag{D19}
```

sumando (D17) y usando (D18) otra vez. Para $`\Gamma`$ que cambia con $`s`$, esta última desigualdad sigue siendo uniforme aunque el conjunto de primos restante pueda variar. Es una exigencia de norma uno en la rejilla física. No afirma que la norma dos de la cola esté separada de cero.

## 5. Qué queda abierto

Para excluir el fallo del test bastaría refutar (D19) en una sola escala admisible por cada onda de (B7) que verifica (D14). La cota elemental por Parseval es $`2\sqrt n`$. El exponente forzado $`1-v=.40+\varepsilon`$ sigue siendo menor que $`.50`$. Otra posibilidad es descartar la coherencia de las fases en (D17) aun si la norma uno es grande. El hecho de que $`W`$ tenga a lo sumo $`n^{.78}`$ frecuencias racionales no acota el soporte de la función no lineal $`Y_s`$ en la rejilla de $`n`$ puntos. Esta distinción impide concluir D11 con el argumento actual.
