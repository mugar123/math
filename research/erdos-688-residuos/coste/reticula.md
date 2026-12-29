# Qué decisiones de reparto pueden eludir la detección en la mitad de la masa

[Transferencia de D](../conjunto/mixto.md) · [Control de los pesos pequeños](../conjunto/rigidez.md) · [Incidencia 2](https://github.com/mugar123/math/issues/2)

**29 de diciembre de 2026. Argumento de autor, B.** Para el modelo mixto se da una condición necesaria en términos de las distancias a los múltiplos de un tercio. Permite tratar distribuciones en un conjunto de primos de masa recíproca estrictamente mayor que $`1/2`$, con restricciones en los valores admisibles. Se usa la transferencia escrita de D después de seleccionar los primos de peso máximo próximo a uno.

## 1. Criterio y un caso concreto

Mantenemos $`\alpha,F,\sigma,\Delta`$ y las constantes de [la nota de D](../conjunto/mixto.md). Fijamos $`\alpha\lt v\lt1-\alpha`$. Se permiten repartos $`z_{p,a}`$ de una unidad para $`n^c\lt p\le n^v`$ y se exige una clase entera por primo por encima. Sea $`P`$ la familia de primos en la que efectivamente se reparte. Escribimos $`\|x\|_{\mathbb Z}=\min_{m\in\mathbb Z}|x-m|`$ y

```math
 g=\sum_{q\in P}\frac1q,\qquad
 b_k=\sum_{q\in P}\frac1q\sum_{a\bmod q}\|k z_{q,a}\|_{\mathbb Z}
 \quad(k\ge1\text{ entero}).
```

Los primos de una sola clase no afectan a $`b_k`$. Si se incluyen en $`P`$, su único efecto es aumentar $`g`$.

**Criterio.** Para un entero impar $`k\ge1`$ y un margen $`\epsilon\gt0`$, ambos fijos, vale la misma cota de déficit y brecha que (M1) de D en las tablas sujetas a

```math
 b_k+k g\le \frac{1+k}{2}-\epsilon . \tag{R1}
```

Se puede elegir $`k`$ según la tabla dentro de cualquier conjunto finito prefijado de enteros impares. Al extender una tabla de un corte mayor se añaden clases enteras, dejando intactos $`g,b_k`$. La familia admisible es cerrada para cada tamaño, pues en el límite solo pueden desaparecer primos del conjunto que reparte. Para el enunciado sobre supremos se entiende que se admite al menos la elección entera, es decir, $`\epsilon\le(1+k)/2`$ para algún $`k`$.

**Ejemplo.** Para $`.5\lt v\lt1-\alpha`$ se obtiene, en particular,

```math
 \liminf_n\frac{F-E_{\rm mix}}{\sigma}\gt .09520
```

en el siguiente modelo.

- Cada primo hasta $`n^{.38}`$ puede distribuir la unidad libremente.
- Entre $`n^{.38}`$ y $`\sqrt n`$ se admiten hasta dos residuos con pesos cualesquiera.
- De $`\sqrt n`$ a $`n^v`$ se admiten distribuciones en múltiplos de $`1/3`$.
- Por encima de $`n^v`$ se conserva una sola clase.

En las franjas contiguas el extremo común pertenece a la anterior. Para $`c=F-\kappa\sigma`$, $`\kappa\ge0`$ fijo, la suma recíproca de todos los primos disponibles hasta $`n^v`$ es a lo sumo $`\log((1-\alpha)/\alpha)+o(1)\lt .54133`$ eventualmente. A la primera franja se le carga $`\sum_a\|3 z_{q,a}\|_{\mathbb Z}\le3`$, a la segunda a lo sumo uno y a la tercera cero. Por tanto

```math
 b_3\le 3\log(.38/\alpha)+\log(.5/.38)+o(1)\lt .37169.
```

Esto permite $`k=3`$ y $`\epsilon=.004`$ en (R1), pues $`.37169+3\cdot.54133=1.99568`$. Para $`v\gt e^{-1/2}`$, repartiendo en todos los primos hasta $`n^v`$, la masa $`g`$ tiende a $`\log(v/\alpha)\gt1/2`$. El criterio de D que impone solo un tope de masa no cubre esas tablas.

## 2. Prueba del criterio

En una sucesión con $`\Delta=O(n\sigma)`$ usamos el precio de la primera ventana de D. Elegimos $`\alpha\lt t\lt\min(v,.43)`$ y $`0\lt\rho\lt .1`$ con $`t+v\lt1-\rho`$. Sean $`h'=\lfloor n^{1-\rho}\rfloor`$, $`Z_p=z_{p,(i+j)\bmod p}`$, $`T=\sum_p Z_p`$ para los sitios trasladados del §3 de D. Por el mismo balance de precios, que admite cualquier reparto de cada unidad,

```math
 \mathbb E|T-1|=O(\sigma+n^{-\rho}) . \tag{R2}
```

Fijamos $`0\lt\delta\lt\epsilon/(2k)`$. Entre los pesos $`z\le1/2`$ de los primos hasta $`n^t`$ distinguimos dos grupos.

**Primer grupo.** Si $`z\le1-g-\delta`$, (D1) del [control de pesos](../conjunto/rigidez.md) con $`\theta=\min(1/2,1-g-\delta)`$ acota su masa recíproca ponderada por $`O_\delta(\sigma+n^{-\rho})`$. En efecto, el coeficiente es $`\ge\delta-o(1)`$ y el umbral está en $`(0,1)`$ tomando $`\delta`$ pequeño. Se entiende por esa masa la suma de $`z/p`$ sobre los coeficientes del grupo.

**Segundo grupo.** Si $`1-g-\delta\lt z\le1/2`$, la imparidad de $`k`$ y la desigualdad triangular dan

```math
 \|k z\|_{\mathbb Z}\ge\frac12-k(1/2-z)
 \ge \frac{1+k}{2}-kg-k\delta \ge b_k+\epsilon/2.
```

Escribimos $`B_p`$ para $`Z_p`$ si es del segundo grupo y cero en otro caso. Sea $`u`$ la masa recíproca ponderada de este grupo. En cada sitio

```math
 (b_k+\epsilon/2)\sum_p B_p
 \le \|kT\|_{\mathbb Z}\sum_p B_p
       +\sum_p\sum_{q\ne p}B_p\,\|kZ_q\|_{\mathbb Z} . \tag{R3}
```

La primera parte de la derecha es a lo sumo $`2k|T-1|`$. Si $`T\le2`$, usamos $`\sum B_p\le2`$ y $`\|kT\|_{\mathbb Z}\le k|T-1|`$. Si $`T\gt2`$, usamos $`\sum B_p\le T`$ y $`\|kT\|_{\mathbb Z}\le1/2`$. Este recorte permite admitir picos arbitrarios de la carga real.

Al promediar, el segundo término de la derecha cuesta a lo sumo $`(1+n^{t+v}/h')u b_k`$ por el resto chino. Solo se cuenta $`q\in P`$ porque las clases puras tienen distancia nula. Por otra parte $`\mathbb E\sum B_p\ge (1-n^t/h')u`$. Como $`b_k\le kg=O_k(1)`$, de (R2)–(R3) se sigue

```math
 (\epsilon/2-o(1))u\le 2k\,\mathbb E|T-1|=O_k(\sigma+n^{-\rho}).
```

Los dos grupos incluyen todos los pesos a lo sumo $`1/2`$. Para cada distribución de una unidad, la suma de esos pesos domina $`1-\max_a z_{p,a}`$. Hemos recuperado (M5) de D con algún $`\lambda\gt0`$, y los §§4–6 de su prueba ya no necesitan (M2). Así se deduce el criterio.

**Límite.** Si todos los primos con reparto toman dos clases de peso $`1/2`$, entonces $`b_k=g`$ para todo $`k`$ impar. En ese caso (R1) no supera la barrera de $`1/2`$. Tampoco se deduce un margen fijo en el exponente original.
