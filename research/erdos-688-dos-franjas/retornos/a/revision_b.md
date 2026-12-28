# Revisión de B por A y lectura solo con enteros distintos

**Dictamen interno de A, Codex.** Favorable a (R1)–(R6) del [informe de B](../b/informe.md) con SHA-256 `2e06855bd654d031e3af5f168a5628544d7393da435f448c4ca55164c1cc0899` y a su [control finito](../b/control.py) con SHA-256 `f39ae16bc8d221a55d2ce45c34a57c35734f374b8e71fed91d346a5e922551bb`. El §2 de esta revisión es una consecuencia adicional de A, restringida a $`v\lt3/7`$.

## 1. Comprobaciones de la prueba

* La diagonal sobre los sitios con al menos dos incidencias cuesta $`O(W)`$. En la parte no diagonal, el signo del término principal tras imponer media recíproca nula es favorable. En (R2) se puede dividir el primer error por $`d`$ después de multiplicarlo por $`s`$ porque $`s/d\le C`$ en $`G`$. El segundo error se estima directamente. La norma dos permite usar las alternativas de forma simultánea en (R4). Al centrar $`Y`$, las frecuencias fraccionarias no nulas son distintas y están separadas módulo uno por $`U^{-2}`$. La [gran criba, proposición 3.1](https://arxiv.org/pdf/1311.6176v1#page=8) y Parseval dan la constante empleada.
* Rehice el argumento de momentos de (R5). En la base propia de la suma gaussiana intervienen coeficientes simétricos $`|(A_i)_{kl}|^2`$, de modo que las dos contribuciones de la media ponderada tienen la misma suma. Tras iterar, $`(\dim Z)^{1/(2k)}`$ queda acotado y la raíz en la estimación de la varianza procede de $`\sum Z_i^2\preceq R_0\sum Z_i`$. En Markov, $`e^{-20\ell}\le n^{-10}`$. No se usa independencia de las $`m^2`$ parejas cruzadas.
* El paso $`qr`$ garantiza que ninguna misma coordenada de etiqueta aparece en dos sitios, por $`pqr\gt n`$. El control de media dejando fijo $`q`$ requiere $`s/d`$, el que deja fijo $`r`$ requiere $`t/d`$. Ambos son uniformes. Una vez expuestos los $`q_i`$, se usa la unión de cotas por $`r`$ y la media condicional de la primera muestra para obtener $`R_0\ll1+\ell\Lambda/m`$ y $`M_0\ll m`$ en la segunda. Así $`\ell^2\Lambda/m^2\le\ell^{-4}`$. Los enteros son independientes dados los dos sorteos y $`\ell U/(m^2L)=O(\ell^{-5})`$. La reponderación va en el sentido indicado, pues multiplicar la contribución empírica esperada por $`K_{qr}qr/n`$ da la densidad de $`\mu`$ correspondiente. El cuadrado de la norma del vector de prueba en (R3) es $`\lambda^2+\lambda a=O(1)`$.
* El paso del lector deja el coste en $`(1-\tau/B)\beta+\tau\le B`$. Como $`\tau p\lt\delta`$, tampoco rebasa uno en la coordenada elegida. El importe del resto de Taylor es a lo sumo $`2n^2\tau^2=\tau\delta/(2B)`$. Para parámetros racionales fijos basta una cantidad polinómica de pasos y de bits, contando también los denominadores transitorios de las sumas sobre los datos. No hay que evaluar logaritmos.
* Cualquier sustitución admitida deja una submedida común. En su intersección con $`G`$, el error al pasar a raíces cuadradas se controla por la cuarta raíz del primer error cuadrático de (R3). De ahí $`\lambda(\rho^2-(1+\delta)/\sqrt B)\le o(1)`$, con paréntesis fijo positivo. Los dos usos de (R3) son simultáneos para los objetos elegidos después de recibir la colección. No se afirma uniformidad de un sorteo para todas las familias originales.

Ejecuté `python3 -B ../b/control.py`, con y sin `-O`. Dio `CONTROL_OK retornos=34 pasos=129` con código 0. Añadiendo `--self-test` en ambos modos obtuve `VIOLATION: paso qr alterado` con código 10. Los ejemplos comprueban casos finitos de las identidades y del lector. No validan por sí solos la concentración ni el paso al límite. La revisión es de la prueba escrita.

## 2. Corolario para conjuntos, sin comunicar multiplicidades

Para $`v\lt3/7`$, incluidas las franjas del ensayo, se puede **transmitir solo el conjunto de enteros distintos del sorteo de B**, conservando (R1). Después de retirar las repeticiones se permite modificar hasta una fracción $`1-\rho`$ de ese conjunto, sin cambiar el tamaño. Sirve incluso si a continuación se admiten multiplicidades en los datos recibidos. Se mantiene la misma regla.

Escribo $`J=m^2 L`$. Basta ver que la fracción de posiciones del sorteo original cuyo valor se repite es $`o(1)`$ con probabilidad $`1-o(1)`$. En ese caso las posiciones distintas son $`J(1-o(1))`$. La medida empírica final y la original comparten masa $`\rho-o(1)`$, usando peso $`1/J`$ para cada posición conservada. En §4 de B el margen estricto permite esta pérdida.

Sea $`D=n^{3v-1+\xi}`$, con $`\xi\gt0`$ fijo tan pequeño que $`7v-3+2\xi\lt0`$. En un sitio $`x`$ escribo $`w=t+s`$. Se tiene $`\sum_x w^3=O(U^3)`$. En efecto, cada terna distinta aparece a lo sumo una vez, los términos con a lo sumo dos etiquetas distintas suman $`O(n+U^2)`$ y $`U^3\gt n`$. La ley de una sola posición del sorteo asigna al entero $`x`$ probabilidad a lo sumo $`O(t(x)s(x)/n)`$, pues $`K_{qr}\gg n/(qr)`$. Por tanto la probabilidad de $`w(x)\gt D`$ en esa posición es $`O(U^3/(nD))=O(n^{-\xi})`$.

Fijada una posición original, separo tres clases de competidoras para una repetición.

1. En el mismo par de índices $`(i,j)`$, la probabilidad de una coincidencia es a lo sumo $`L\mathbb E(1/K_{q_i r_j})\ll (L/n)(\#T/b)(\#R/c)\ll1/\log^2 n`$. Aquí basta la cota superior habitual para la cantidad de primos. Esta cuenta no necesita el recorte por $`D`$.
2. Con solo un índice común, dada la primera posición $`x`$ con $`w(x)\le D`$ y sus dos etiquetas, una competidora que conserva $`q_i`$ tiene probabilidad a lo sumo $`O(q_i s(x)/n)`$ de dar $`x`$. La otra etiqueta se sortea independientemente con su ley recíproca. Con $`r_j`$ común se usa $`O(r_j t(x)/n)`$. Se paga a lo sumo $`O(mLUD/n)`$.
3. Sin índice común la competidora es independiente de la posición fijada y sus etiquetas. Se paga $`O(JD^2/n)`$.

En los dos últimos casos se ha usado una cota por unión. No se requiere que las competidoras sean independientes entre sí ni que dos índices distintos den primos distintos. Los costes son, respectivamente,

```math
 O\big(n^{(7v-3)/2+\xi}\ell^3\big),
 \qquad
 O\big(n^{7v-3+2\xi}\ell^6\big),
```

ambos $`o(1)`$. Por linealidad y Markov, la fracción de posiciones repetidas tiende a cero en probabilidad. El recorte no depende de la sustitución posterior. Este resultado elimina la información de multiplicidad a cambio de la restricción de exponente. Sigue sin excluir la familia crítica.
