# D · Una prueba suficiente con productos de módulo uno

28 de diciembre de 2026. **Reducción condicional en las mismas franjas.** Uso la idea del producto positivo de [B, apartados 1–3](../b/informe.md) y la selección de [D10](informe.md). El test siguiente funciona en el ejemplo auténtico de B donde la media de la cuarta potencia diverge. El precio es que cada producto puede depender de todos los primos. Falta la estimación aritmética para máscaras adversarias.

## 1. Qué bastaría transportar

Con las convenciones de [D6](informe.md), para una unión auténtica $`U`$ con $`w=o(1)`$ formar sin retirar ningún coeficiente

```math
 f_p(z)=pE(U1_{x\equiv z\bmod p})-EU,\qquad
 \beta=\frac8{ab},\qquad A_p(z)=1-\beta f_p(z).
```

Denoto por $`\mathbb E`$ la media sobre $`\mathcal T=\prod_p\mathbb Z/p`$ con coordenadas uniformes independientes y por $`E_p`$ la de una sola coordenada. Sobre el producto defino $`A=\prod_p A_p`$ y $`R=\log A=\sum_p\log A_p`$. En efecto, por B1 y gran criba, para todo $`n`$ suficientemente grande en la sucesión,

```math
 -1\le f_p\le w+O(n^{-.01}),\quad A_p\ge1/2,\quad
 E_p f_p=0,\quad\sum_p E_p f_p^2=\sum_{\lambda\in\Lambda}|\widehat U(\lambda)|^2\le2 .
```

Para $`\lambda=0`$ sea $`\chi_\lambda=1`$ y para $`\lambda=j/p`$ sea $`\chi_\lambda(z)=e(jz_p/p)`$. Para una función $`F`$ en el producto comparar dos vectores en $`\Lambda\cup\{0\}`$

```math
 [\mathcal I F]_\lambda= E F((x\bmod p)_p)e(-\lambda x),\qquad
 [\mathcal P F]_\lambda=\mathbb E F\overline{\chi_\lambda}.
```

Escribo $`N(y)=|y_0|+\sum_{p,j}|y_{j/p}|/p`$. La comparación propuesta es

```math
 \rho(t)=N\left((\mathcal I-\mathcal P)\prod_p A_p^{it}\right).
```

**Criterio.** Para todo $`\tau\gt0`$ prefijado existen $`m\ge1`$, $`\delta\gt0`$, $`\eta\gt0`$ y $`c\gt0`$ independientes de las fases y de $`n`$, con $`2m\delta\le\tau`$, tales que

```math
 \max_{1\le j\le 2m}\rho(j\delta)\le\eta
 \quad\Longrightarrow\quad
 \exists J\subset H,\qquad a E U_J-C(U_J)\ge c-o(1).
 \tag{D11}
```

Así, una cobertura con exponente que tienda a $`1/e`$ exigiría para cada ventana una discrepancia separada de cero en al menos una frecuencia fija, pasando a una subsucesión. Las constantes pueden ser muy pequeñas. El criterio solo promete una ganancia para una subfamilia de las altas. Si se cumpliera para todas las máscaras auténticas con $`w=o(1)`$ bastaría para una mejora estricta en el problema.

## 2. Aproximar antes de pasar al intervalo

En el producto $`\mathbb E A=1`$ y $`[\mathcal P A]_{j/p}=-\beta\widehat U(j/p)`$ exactamente. Además $`\mathbb E\exp(4|R|)\le C`$ con $`C`$ fijo. En efecto $`E_p A_p^{\pm4}\le1+C_\beta E_p f_p^2`$ por Taylor en $`-1\le f_p\le 1/(2\beta)`$ y la media nula. Multiplicar y sumar las dos estimaciones basta.

Se puede elegir un polinomio trigonométrico real no negativo y acotado

```math
 h(r)=\sum_{j=-2m}^{2m}\alpha_j\exp(ij\delta r)
 =\sum_{k=0}^{2m}\frac1{k!}\left(\frac{\sin(\delta r)}{\delta}\right)^k,\qquad
 \|h(R)-A\|_{L^2(\mathcal T)}\le1/8.
```

La positividad del Taylor par se verifica término a término para argumento positivo y por el resto con signo para argumento negativo. Siempre $`0\le h(r)\le e^{|r|}`$. Fuera de $`|R|\le B`$ el error cuadrático integrado es a lo sumo $`4Ce^{-2B}`$. Elegir primero $`B`$ para que esto sea menor que $`1/128`$, luego $`m`$ para aproximar la exponencial en $`[-B,B]`$ con error menor que $`1/32`$. Por último tomar $`\delta`$ suficientemente pequeño para que $`2m\delta\le\tau`$ y la sustitución del argumento en ese polinomio cueste menos de $`1/32`$ en el mismo intervalo. Con esto queda la aproximación uniforme en la familia. En todo el eje real $`\sum_j|\alpha_j|\le M=e^{1/\delta}`$ por la norma uno de los dos coeficientes del seno.

## 3. Transportar un peso que ya está acotado

Se tiene $`N(y)\le\sqrt{1+a_n}\|y\|_2\le2\|y\|_2`$. Parseval da $`N(\mathcal P(h(R)-A))\le1/4`$. Además $`N((\mathcal I-\mathcal P)1)=o(1)`$ por la suma geométrica en cada frecuencia y $`\rho(-t)=\rho(t)`$ por conjugación y simetría de $`\Lambda`$. Así, tomando $`\eta=1/(4M)`$, el supuesto de (D11) implica

```math
 N\big(\mathcal I h(R)-\mathcal P A\big)
 \le M(\eta+o(1))+1/4\le1/2+o(1).
```

Poner $`G(x)=h(R((x\bmod p)_p))`$. En el intervalo $`0\le G\le M`$ y

```math
 |EG-1|+\mathcal B(\beta U+G)\le1/2+o(1).
```

Usar $`\theta=\beta/(\beta+M)`$ y relleno $`G/(\beta+M)`$ en D10. Son admisibles, incluso si se carga íntegramente el relleno en sitios ocupados. Como $`\beta a EU=8+o(1)`$, el margen es al menos $`6/(\beta+M)-o(1)`$. Esto prueba (D11).

## 4. Dos controles de sensibilidad

En el ejemplo centrado en uno de [B, apartado 6](../b/informe.md), $`\sum_p E_p f_p^2=o(1)`$. En general $`\log A_p=O_\beta(|f_p|)`$ y $`E_p\log A_p=O_\beta(E_p f_p^2)`$. Las medias se suman y las partes centradas tienen frecuencias distintas. Por ortogonalidad en el producto y gran criba en el intervalo,

```math
 \mathbb E |R|^2+E|R((x\bmod p)_p)|^2
 \ll_\beta \sum_p E_p f_p^2+\left(\sum_p E_p f_p^2\right)^2 .
```

Luego en ese ejemplo $`\rho(t)=o(1)`$ uniformemente para $`|t|\le\tau`$, pues $`|\exp(itr)-1|\le |tr|`$ y los dos análisis tienen norma acotada. En todas las máscaras genuinas con $`w=o(1)`$ se obtiene además una constante de Lipschitz uniforme para $`\rho`$. Una discrepancia fija exigiría también un intervalo de discrepancia de anchura fija.

El precio de reemplazar [B5](../b/informe.md) por (D11) es real. Aunque las funciones tienen módulo uno, su expansión en caracteres puede usar un número de primos que crece con $`n`$. No se afirma que la aproximación de Taylor en el espacio independiente controle sus restos en el intervalo. Ese paso no se necesita para (D11) y sería injustificado sin información nueva.
