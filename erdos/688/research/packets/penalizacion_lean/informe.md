# B-198 · De las consultas de una palabra al exponente del 688

Orquestador, 26 de diciembre de 2026. Base `0c54e6072e1c038ea146a344a63eef18461a9dd3`, copia `c75bd2cadaf44fb1982579b58c18d40711f14281`, versiones 38/6/64. Se formaliza la implicación matemática de [B-197](../penalizacion/informe.md) en catorce módulos de Lean. Las sumas están sin dividir por $n$. El intervalo es $I=\{1,\ldots,n\}$. Se reutilizan las definiciones de [mezcla, anclas y grado parcial](../../../RecoverMix.lean) de B-194.

## 1. Comparación puntual

[PriceWeights](../../../PriceWeights.lean) define los incrementos $h_b$ y las pendientes $k_d$. [PricePoint](../../../PricePoint.lean) y [PriceSquare](../../../PriceSquare.lean) prueban, para naturales $d,b,c$ con $c\le\min(d,b)$ y $g(d)=(d-1)_+$,
$$
g(b)-\frac{39}{25}g(d)
 \le (d-1)k_d\big(d(d-2-b)+2c\big)
 +(b-c)h_b-(d-c)h_{b+1}+\frac{db-c-d(d-1)}2 .
$$
Aquí $d-1$ y $d-2$ en polinomios se forman en los reales, a diferencia de $g$. El caso $d=1$ obliga a distinguir $c=0$ y $c=1$. Para $d\ge2$ la holgura aumenta con $c$. Los casos $d\ge4$ se descomponen en un cuadrado y los residuos explícitos de la prueba escrita. En [PriceBound](../../../PriceBound.lean), la interpolación lineal $K(j)=k_{j+2}$ en enteros $j\ge0$ cumple
$$
(d-2-y)k_d\le(d-2-y)K(y)\qquad (d\ge2,\ y\ge0).
$$
Este es el único sentido de comparación que se usa en la derivada.

## 2. Qué supone la palabra

Sea $P$ un conjunto finito de primos de masa recíproca $s\le1$. Denoto por $a$ el perfil verdadero, por $X^a_p$ el indicador de su clase en $p$, por $d$ su grado y por $L(a)$ su pérdida. La palabra proporciona un lote $T$ con índices $j$, dos etiquetas por índice y pesos $F_{jx}$ en posiciones $x$. El conjunto $P_j$ es $P$ privado de esas dos etiquetas. El error $e\ge0$ corresponde a $n\delta$.

La condición [Sample](../../../PriceQuery.lean) pide $F_{jx}\ge0$ y, en cada lugar de peso positivo, $d\ge2$ y $D^a_{P_j}=d-2$. También pide
$$
\sum_{j,x} F_{jx} k_d(d-2)\ge\sum_x d(d-1)k_d(d-2)-e,
$$
y para cada $p\in P$ y residuo $z<p$ pide
$$
\sum_{j:p\in P_j}\sum_x F_{jx} k_d X_{p,z}
 \le\sum_x X_{p,z}(d-X^a_p)(d-X^a_p-1)k_d+2e/p .
$$
Las sumas de los errores por primo están acotadas por $2e$. El test se aplica también con representantes naturales fuera del rango canónico al reducirlos módulo $p$. El argumento escrito extrae una palabra del perfil para garantizar el soporte. Esta condición es más fuerte que la de grado positivo de B-194.

## 3. Mezcla y parada

Sea $B$ una mezcla finita de perfiles $b$ y $f_j=\mathbb E_B D^b_{P_j}$. En un punto escribo $b$ también para su grado y $c$ para el número de etiquetas que aciertan en ambos perfiles. [PriceSites](../../../PriceSites.lean) y [PriceCRT](../../../PriceCRT.lean) quitan la diagonal de etiquetas y prueban la cota superior
$$
\sum_x (db-c-d(d-1))/2\le |P|(|P|-1).
$$
[PricePenalty](../../../PricePenalty.lean) da la identidad exacta
$$
\sum_{p\in P}(X^b_p-X^a_p)h_{1+D^b_{P\setminus\{p\}}}
 =(b-c)h_b-(d-c)h_{b+1}.
$$
[PriceMean](../../../PriceMean.lean) combina ambas comparaciones, y [Stopped](../../../PriceStop.lean) exige para **todo** perfil competidor $y$
$$
\sum_{j,x}F_{jx}(D^y_{P_j}-f_j)K(f_j)
+\mathbb E_B\sum_x\sum_{p\in P}(X^b_p-X^y_p)h_{1+D^b_{P\setminus\{p\}}}
\le e.
$$
Esta expresión coincide con la derivada de B-197 para la ley producto con las probabilidades del estado. Lean parte de la desigualdad completa. Para una mezcla dependiente no se presume la identidad con la derivada. La prueba de la implicación desde esa desigualdad sí funciona para cualquier mezcla que la satisfaga.

Al tomar $y=a$ y usar las consultas anteriores resulta
$$
\operatorname{cost}(B)=\mathbb E_B L(b)
 \le \frac{39}{25}L(a)+4e+|P|(|P|-1).
$$
[PriceFactor](../../../PriceFactor.lean) transfiere el resultado a toda salida $b'$ de pérdida menor o igual a la media. Hay un índice de pérdida mínima válido para todos los $a$ que cumplen el muestreo frente a $T$. [PriceFamily](../../../PriceFamily.lean) permite escoger un índice por palabra antes de cuantificar los perfiles servidos. Esa elección es existencial. El redondeo eficiente de la ley producto se demuestra en prosa.

## 4. De la media al exponente

La condición *Tested* en [PriceFamily](../../../PriceFamily.lean) permite elegir $P\subseteq (n^u,n]\cap\mathbb P$, el error y una familia de lotes y mezclas. Se pide que todo perfil cumpla *Sample* para al menos una palabra, que todas las mezclas cumplan *Stopped* y que cada mezcla satisfaga
$$
 n w + 4e+|P|(|P|-1)\le\operatorname{cost}(B).
$$
El control inferior de la media por palabra ya basta. Se puede verificar, por ejemplo, sobre una salida determinista por palabra con pérdida a lo sumo la media. No bastaría controlar la media de todas las palabras juntas. El tipo de índices es arbitrario. La declaración no atribuye tamaño pequeño a las familias.

[PriceLimit](../../../PriceLimit.lean) define *Margin* en $(u,\rho)$ por la validez de *Tested* para cada $w<\rho$ fijo y todo $n$ suficientemente grande en función de $w$. No se exige una cota estricta en el límite. Si $u<1$ y $\exp(-1-25\rho/39)<u$, se obtiene
$$
\limsup_n\varepsilon_n\le \exp(-1-25\rho/39).
$$
Para $0<c\le u$, sobreviven más de $nh$ huecos para todo $h<1+25\rho/39-\log(1/c)$ fijo y todo tamaño suficientemente grande. Es una declaración uniforme en todas las clases de la franja de cobertura.

En [PriceTarget](../../../PriceTarget.lean) se verifica con desigualdades racionales que **si** se cumple *Margin* con $u=9/25$ y $\rho=33776/10^6$, entonces
$$
\limsup_n\varepsilon_n<35999999/10^8<9/25,\qquad
\#\{\text{huecos al corte }9/25\}>34n/10^9
$$
para los huecos a partir de cierto tamaño. La primera desigualdad usa el límite superior. La prueba de los redondeos emplea una suma truncada de la serie exponencial con términos positivos.

## 5. Alcance y ensayos de refutación

Se comprobaron los 60 teoremas de estos módulos en Lean 4.36.0 tratando las advertencias como errores. Para los casos frontera se probaron en Lean los grados pequeños por separado, la eliminación de la diagonal incluso para perfiles iguales, la dirección del cambio en la penalización y el orden de selección de los índices. El [control finito de B-197](../penalizacion/verificar.py) contrasta el cálculo con dos leyes producto y una tabla de igualdad. La lectura independiente y la auditoría conjunta se registran aparte de este informe de autor.

En la aplicación escrita de B-197, $e/n\to0$, $|P|^2/n\to0$ y la existencia de palabras que sirven a todos los perfiles se deduce del muestreo. Así, una cota inferior $\rho$ para el límite inferior de las pérdidas mínimas de salida normalizadas implicaría *Margin*. La generación de las palabras, la existencia de una mezcla de parada mediante el algoritmo concreto, su complejidad y esos pasos asintóticos de construcción quedan fuera de Lean. **No se ha demostrado la cota inferior uniforme de las salidas ni la hipótesis Margin**. Ambas preguntas originales siguen abiertas.
