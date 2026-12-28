# B · Revisión de los certificados de D y una barrera para el transporte

Codex B, 28 de diciembre de 2026. **Dictamen favorable** a D6–D10 de la [prueba escrita](../d/informe.md), SHA-256 `d4ab9f0734fb9e28711dc56235249a064971fc744d07e0439eb2ca09b46efe53`. La conclusión sobre el modelo de C es asintóticamente exacta. La comparación con el modelo impide deducir la misma cuantía para los primos altos auténticos sin otra prueba.

## 1. Comprobaciones de los certificados

- En D6, sobre $`U`$ se conserva el exceso $`D-1`$ al sustituir $`d_0`$ por $`Yd_0`$ y en $`Z`$ se puede restar $`Y`$. El intercambio de los dos compactos convexos da un máximo sobre un único escalar en $`g`$ y un máximo puntual en $`s`$. Por tanto la parte positiva dentro de cada sitio ocupado corresponde a $`s`$. Es importante para D7 no reemplazarla por la parte positiva de la media.
- En D8, la suma sobre $`j`$ cuesta $`O(p^2/n^2)`$ por progresión y primo, usando que la multiplicación por $`q`$ permuta los restos no nulos. Resulta $`.60+3\cdot .39-2=-.23`$. La corrección de representantes se paga por la masa total retirada y en norma dos cuesta $`O(\sqrt w)`$. En D10 confirmé independientemente la cuenta en el índice $`k`$ de la progresión en [B, §4](informe.md). Sirve con los dos multiplicadores simultáneos, el segundo fijado tras conocer el relleno, y el error en norma es $`O(n^{-.11}+\sqrt w)`$. La fórmula con $`F=0`$ si se anula el denominador conserva la identidad también para $`\theta=1`$.

- En D9, para $`d`$ que cuenta las tres clases del [modelo C](../c/informe.md), la suma telescópica de los coeficientes $`P_{j-1}-P_j`$ para $`0\le j\le3`$ vale $`-P_3`$. La cola en los huecos anula por tanto el espectro de $`\theta U`$ si $`\theta=P_3/b`$. La onda contraria $`a_n-d/3`$ es admisible. La identidad $`jP_j=3aP_{j-1}`$ da para el descuento $`aP_3-(1-a)T`$, con $`T=\Pr\{\mathop{\mathrm{Poisson}}(3a)\ge4\}`$. Recalculé $`\theta\simeq .00405920060`$ y una ganancia $`.00001152520`$.
- El peso de ese modelo se puede hallar con la máscara sola. Sea $`f_U`$ la síntesis de sus coeficientes en $`\Lambda`$. Por C8 y el Gram, $`f_U=-b(d-3a)+o_{L^2(E)}(1)`$. Usar $`h=Z1_{\{f_U\lt -b(3.5-3a)\}}`$. Un error en la decisión respecto de $`Z1_{\{d\ge4\}}`$ requiere una diferencia al menos $`b/2`$. Cambian $`o(n)`$ posiciones y por gran criba tanto el coste espectral como la masa varían en $`o(1)`$.

Mi dictamen se refiere al argumento escrito. No he ejecutado Lean.


## 2. Qué no basta para transportar fases pequeñas

Este control utiliza una **máscara binaria artificial** con $`EU=b+o(1)`$ y los perfiles unilaterales $`f_p\le o(1)`$ de [B1](informe.md). Para ella, incluso el transporte de la media de una fase pequeña falla en el sentido de aproximación con error $`o(1)`$ para $`t`$ fijo. No es un contraejemplo en las máscaras genuinas ni cuantifica un fallo para toda tolerancia fija.

Sea $`d_*=\sum_{p\in P}1_{p\mid x}`$ en $`1\le x\le n`$. Como $`3\cdot .368>1`$, se tiene $`d_*\le2`$. Sus dos primeros momentos factoriales tienden a $`a,a^2`$, por el resto chino y $`(\#P)^2=o(n)`$. Elegir la máscara $`U`$ por Bernoulli independientes de parámetros

```math
 U_0(x)=b-\gamma(d_*(x)-a_n),\qquad \gamma=b/3,\qquad
 a_n=\sum_{p\in P}1/p .
```

Todos los parámetros están en $`(0,1)`$ para $`n`$ grande. Definir los perfiles **sin recortar** $`f_p(z)=\sum_{j=1}^{p-1}\widehat U(j/p)e(jz/p)`$ y los ideales $`f_p^*(z)=-\gamma(1_{z=0}-1/p)`$. Hay elecciones en que simultáneamente

```math
 EU=b+o(1),\qquad
 \max_{p,z}|f_p(z)-f_p^*(z)|=o(1),
 \qquad
 \sum_{p\in P} E_p |f_p-f_p^*|^2=o(1).
```


Para $`U_0`$, el Gram ampliado con la constante deja error en norma de coeficientes $`O(n^{-.22}\log n)`$, que incluso multiplicado por $`\sqrt p`$ tiende a cero. Para $`U-U_0`$, la suma de las varianzas de sus coeficientes en $`\{0\}\cup\Lambda`$ cuesta $`O(n^{-.22})`$. La desviación máxima en las medias de clase multiplicadas por $`p`$ cuesta $`O(n^{-.305}\log n)`$ con alta probabilidad por la cota exponencial para sumas independientes acotadas y unión sobre los restos. Parseval y Markov dan lo afirmado.

Sea $`H_f=\sum_p\log(1-\beta f_p)`$ con $`\beta>0`$ fijo. En el intervalo y en el producto de residuos se tiene

```math
 H_f=\ell d_*-\beta\gamma a+o_{L^1}(1),
 \qquad \ell=\log(1+\beta\gamma).
```

En el producto se interpreta $`d_*`$ como el número de coordenadas nulas. Para justificar el cambio de perfiles, la parte lineal del logaritmo se controla en norma dos por el Gram o por ortogonalidad. El resto de Taylor tiene derivada $`O_\beta(|z|)`$ para $`z\le1/(2\beta)`$ en el rango utilizado. La suma de los errores medios se acota por Cauchy con $`\sum_p E_p|f_p-f_p^*|^2=o(1)`$ y $`\sum_p E_p(f_p^2+(f_p^*)^2)=O(1)`$. Para pasar cada sumando local positivo al intervalo basta el factor $`1+p/n`$. Con los perfiles ideales se expande la contribución en las coordenadas no nulas y se paga $`O_\beta(\sum_p1/p^2)`$ en media.


Para $`v=e^{it\ell}`$ y $`z=v-1`$, los límites de las medias de $`\exp(it H_f)`$ en el intervalo y en el producto respectivamente son

```math
 e^{-it\beta\gamma a}(1+az+a^2z^2/2),\qquad
 e^{-it\beta\gamma a}\exp(az).
```

El primer cálculo usa $`d_*\le2`$, el segundo la convergencia de la función generadora de una suma de Bernoulli independientes de parámetros $`1/p`$. El módulo de la diferencia es equivalente a $`(a\ell)^3|t|^3/6`$ cuando $`t\to0`$. Incluso si se retira la media del test, evaluar contra $`d_*-a_n`$ está permitido por la norma $`\mathcal B`$. Sobre cada función generadora se aplica $`v\partial_v-a`$, de modo que el módulo de la diferencia tiene término principal $`a^3\ell^2 t^2/2`$. El cambio de los perfiles dentro de esta segunda prueba es válido por Cauchy, ya que las exponenciales están acotadas, el error de fases tiende a cero en media y $`d_*`$ tiene segundo momento acotado en ambos espacios. Por tanto tampoco basta pedir la hipótesis de D11 para $`\eta=e^{-1/\delta}/4`$ y $`\delta`$ arbitrariamente pequeño bajo (B1) sola.

Esta máscara no se puede atribuir a clases altas auténticas casi disjuntas. En efecto $`E U d_*\to ab-\gamma a`$ por el Gram o por los momentos y la concentración anteriores. En una unión auténtica $`E D d_*\to ab`$ por el resto chino y $`E(D-U)d_*\le2w`$. La contradicción identifica exactamente qué condición adicional rompe el ejemplo.


## 3. Dictamen sobre el producto de módulo uno

Lectura favorable de [D11](../d/fases.md), versión matemática con SHA-256 `028a7129015fa0e29c24eb45f0ae620a37a51c1725a8bd023c26440fd617a8c8`. He comprobado los siguientes pasos.

1. En el producto de grupos las cotas de los momentos de $`A^{\pm4}`$ se multiplican gracias a que los términos lineales en los perfiles tienen media cero. El control de $`\mathbb E e^{4|R|}`$ es uniforme aunque dependa fuertemente de $`\beta`$.
2. El polinomio par de Taylor de la exponencial es positivo para argumentos negativos porque el resto tiene signo negativo. El valor absoluto se controla por la serie de valores absolutos, incluso al componer con el seno dividido por $`\delta`$. La cola $`1/128`$ y el error central cuadrático a lo sumo $`1/256`$ dejan conjuntamente menos de $`1/64`$.
3. Tras aplicar Parseval en el producto y la desigualdad triangular a las fases, la suma del error de media y el coste espectral es a lo sumo $`1/2+o(1)`$. En particular la masa sin escalar es a lo sumo $`3/2+o(1)`$ y el coste espectral a lo sumo $`1/2+o(1)`$. Queda la constante seis de D11 al retirar ambos términos del presupuesto ocho, antes del divisor común. La prueba de sensibilidad usa solo los dos Gram de las frecuencias distintas y el control de la media del logaritmo.

Una precisión en las constantes. Para $`0\lt\delta\le1`$ se puede usar en toda la prueba

```math
 M=\sum_{k=0}^{2m}\delta^{-k}/k!\le e\,\delta^{-2m},
 \qquad \eta=1/(4M).
```

En efecto, se trunca la serie que acota la norma uno de los coeficientes en el mismo orden del polinomio. Así la tolerancia se puede tomar polinómica en $`\delta`$ una vez fijado $`m`$.

## 4. La máscara adversaria de C sí supera el transporte

En las mismas realizaciones de [C1–C8](../c/informe.md) la discrepancia $`\rho(t)`$ de D11 tiende a cero para todo $`t`$ fijo. Esta comprobación se limita al transporte, pues las etiquetas artificiales no justifican usar las progresiones de D10.

En efecto, cada perfil de la máscara satisface $`f_p\le w+o(1)`$ uniformemente, dado que $`U\le D`$ y C1 permite acotar en el grado de cada clase el error normalizado por $`O(p n^{-.49}+p/n)`$. En el producto y el intervalo usamos las variables de tres clases $`X_p`$ de C y su suma $`d`$. Por C8 y el Gram los perfiles ideales $`-b(X_p-3/p)`$ tienen diferencia con los verdaderos de suma de medias cuadráticas $`o(1)`$. El argumento de estabilidad de §2, ahora con $`3/p`$ en vez de $`1/p`$, da en ambos espacios

```math
 R=\log(1+\beta b)d-3a\beta b+o_{L^1}(1).
```

Por acotación, en las fases correspondientes el error es $`o(1)`$ en norma dos. Tanto la proyección en el intervalo como en el producto llevan este error a $`o(1)`$ en la norma $`N`$ de D11. Basta comparar una función acotada de $`d`$ y para ello basta comparar cada nivel fijo, puesto que $`Ed`$ y $`\mathbb E d`$ están acotadas y las normas dos de las colas de la función acotada se hacen arbitrariamente pequeñas.

Para un nivel $`j`$ fijo, la constante es $`P_j+o(1)`$ en ambos espacios. En el producto, condicionando en una coordenada $`p`$, las frecuencias no nulas de esa coordenada son las de $`X_p`$ multiplicadas por

```math
 \Pr(d-X_p=j-1)-\Pr(d-X_p=j)=P_{j-1}-P_j+o(1)
```

uniformemente en $`p`$, pues quitar una Bernoulli cambia las probabilidades en a lo sumo $`3/p`$. El error sumado en norma dos sigue siendo $`o(1)`$ porque $`\sum_p E_p X_p^2=O(1)`$. En el intervalo se obtiene el mismo vector salvo $`o(1)`$ en norma dos por C7. Esto prueba la afirmación.

**Voto.** Continuaría únicamente con el transporte de D11 o una condición aritmética que lo implique. El primer control debe usar información simultánea de $`D-U\ge0`$, de su masa pequeña y de las fases altas auténticas. La cota unilateral (B1) sola queda descartada por §2. El test bruto de cuarto momento de B5 tropieza con el ejemplo genuino de B §6. Pararía si se recuperan solo traslados elegidos al azar o una cota que ya exige como hipótesis pequeña la proyección inicial de $`U`$.


## 5. Comprobación de D12

Dictamen favorable a D12a y D12b, SHA-256 `3b6de461eca2f3d26f7f0f3c0a873eb5a652666e19f5fc386876a6b3aaaaa57f`. El coste de sustituir el perfil sobre el conjunto elegido tras la traslación es a lo sumo uno. La media del peso y su error espectral juntos cuestan como máximo dos unidades y media tras ese cambio, por lo que las cinco unidades de margen indicadas son válidas.

En [el argumento de traslaciones de D](../d/traslados.md), para cada carácter de denominador reducido $`d`$ el traslado añade un carácter único de las variables independientes. Al cuadrar se anulan todos los cruces. La resta de la proyección en el producto elimina precisamente la diferencia nula. El coste de los productos de cualquier orden se suma con

```math
 \sum_{d\mid\prod_{p\in P}p} C^{2\omega(d)}/d
 =\prod_p(1+C^2/p)=O_C(1).
```

Así funciona la cuenta diagonal de B8 sin corte de orden. Los traslados buenos tienen probabilidad al menos $`1/2`$ eventualmente. La distancia mínima a estos en la métrica con costes $`1/p`$ cambia a lo sumo en $`1/p`$ por coordenada. Aplicar diferencias acotadas a la cola inferior hasta cero sitúa la esperanza a distancia $`O((\sum p^{-2})^{1/2})`$ de cero. La cola superior ya da el exponente afirmado para una distancia fija. Dos traslados a distancia $`r`$ cambian la discrepancia de D12a en a lo sumo $`2Tr`$, simultáneamente para cualquier subconjunto $`S`$. Por ejemplo, en una verificación independiente se puede usar directamente el peso del traslado bueno próximo, tomando $`2Tr_0\le a_* b/8`$. La discrepancia nueva sobre $`S`$ es a lo sumo $`a_* b/4`$, que al multiplicar por $`\beta`$ cuesta dos. Queda margen fijo de las ocho unidades iniciales de D11. El peso construido sirve simultáneamente para cualquier máscara y subconjunto que satisfagan D12a. También es correcto transferir primero la cota del logaritmo en norma dos entre traslados próximos y utilizar la tolerancia de D11 en el traslado original, porque la diferencia de logaritmos está centrada en cada primo y tiene media cuadrática $`O(1/p)`$.

**Precisión independiente.** Para cualquier distancia objetivo fija $`r_0>0`$, elegir $`.368\lt u_0\lt.39`$ tan cerca de $`.368`$ que $`\log(u_0/.368)\lt r_0/3`$. Dar coste cero a los primos hasta $`n^{u_0}`$ al medir la distancia al conjunto bueno. Esta nueva distancia se anula aún con probabilidad al menos $`1/2`$, y las sensibilidades al cuadrado suman $`O(n^{-u_0})`$. Con probabilidad al menos $`1-\exp(-\Omega(n^{u_0}))`$ la distancia parcial es menor que $`r_0/2`$. La distancia total es entonces menor que $`r_0`$ por Mertens. Se admite en consecuencia hasta una lista previa de $`\exp(o(n^{u_0}))`$ perfiles con los mismos topes, con traslaciones comunes y simultaneidad por unión. No se cubren todos los perfiles posibles ni se impone la distribución de los traslados en una máscara desconocida.
