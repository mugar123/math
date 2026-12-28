# C · Completar a la vez en todas las características

[Incidencia 2](https://github.com/mugar123/math/issues/2) · [Enunciado y estado](../../../erdos/688/docs/STATE.md) · Propuesta del 28 de diciembre de 2026.

**Dictamen inicial.** Examinaría si la máscara de sitios libres puede escribirse como suma de funciones periódicas después de borrar un conjunto adversario de posiciones. Hay que conservar las posiciones en la recta y la misma excepción para todas las ecuaciones. Propongo una prueba de viabilidad. No he ejecutado el ensayo ni obtenido una mejora de $`1/e`$.

## 1. La matriz y el criterio

Sea $`I=[1,n]\cap\mathbb Z`$. Tomo los primos

```math
 P=(n^{.367},n^{.369}],\qquad H=(n^{.369},n].
```

El grupo $`H`$ contiene también primos menores que $`\sqrt n`$. Sea $`D_H`$ la suma de **una clase completa elegida por cada primo** de $`H`$, y sean

```math
 Z=1_{\{D_H=0\}},\qquad W_H=\sum_{x\in I}(D_H(x)-1)_+.
```

Formar la matriz entera $`V`$ cuyas filas son los sitios $`x`$ y cuyas columnas son todos los pares $`(p,j)`$ con $`p\in P`$ y $`j\in\mathbb Z/p`$, de entrada $`1_{x\equiv j\bmod p}`$. El número de columnas $`R=\sum_{p\in P}p`$ es $`O(n^{.738}/\log n)`$. Para $`B\subset I`$ se restringen las filas a $`B`$.

**Blanco C.** Para algún $`0\lt\tau\le .001`$, todo $`n`$ grande, toda elección de $`H`$ con $`W_H\le\tau n`$ y todo $`E\subset I`$ de tamaño $`\le\tau n`$, poniendo $`B=I\setminus E`$, se pide

```math
 Z_B\notin V_B\mathbb Z^R. \tag{C1}
```

La relajación de cada vector de fases bajas a coeficientes enteros libres es deliberada y puede ser demasiado cara. Basta que haya, **tras fijar** $`H,E`$, un primo $`\ell`$ y un vector $`z\in\mathbb F_\ell^I`$ tales que

```math
 z|_E=0,\qquad V^\top z=0,\qquad
 \sum_{x\in I}z_x Z(x)\ne0. \tag{C2}
```

También sirven los racionales o un módulo $`\ell^j`$. Exigir solo cuerpos primos podría perder una obstrucción en una potencia de primo. El mismo soporte de errores tendría que servir para **todas** las características, porque el ajuste requerido por una cobertura es entero.

**Implicación.** En una cobertura con corte $`c\in[.367,.369)`$, sea $`L\subseteq P`$ la parte disponible y $`D_L`$ su grado. Con $`W=\sum(D_H+D_L-1)_+`$ se tiene $`W_H\le W`$. Si se borran los sitios con grado total mayor que uno, el número borrado es a lo sumo $`W`$ y en el resto se cumple $`Z=D_L`$. Así $`Z_B=V_B c'`$ con $`c'`$ de ceros y unos. Por otro lado, por Mertens y el coste de redondeo $`\pi(n)`$,

```math
 W/n\le -\log c-1+O(1/\log n)
```

uniformemente en ese intervalo. Véase [B-240, §2](../../../erdos/688/research/packets/efectivo/informe.md) para el control elemental de las masas. Tomando $`c=\exp(-1-\tau/2)`$, (C1) impediría la cobertura y daría $`\limsup\varepsilon_n\le c`$ por monotonía. Lo mismo valdría si para refutar el ajuste se necesitara usar además que $`E\supset\{D_H\ge2\}`$ y que $`V c'\ge Z`$ en todo el intervalo.

El test de rango conserva más que la dimensión de una matriz abstracta de Hankel. Para la palabra $`y=V c'`$ se tiene

```math
 \mathop{\mathrm{rank}}\big(y(i+j)\big)_{1\le i,j\le\lfloor n/2\rfloor}\le R
```

en cualquier cuerpo, pues cada sumando de periodo $`p`$ tiene a lo sumo $`p`$ tipos de filas. La discrepancia queda en las mismas antidiagonales en todos los cuerpos. Para (C2) se mantiene incluso el espacio de columnas de $`V_B`$, no solo el rango.

## 2. Primer ensayo y falsación

Tomaría primero $`\tau_n=1/\sqrt{\log n}`$. El objetivo sería (C2) con esa tolerancia, empezando en característica dos y permitiendo cambiarla con los datos. Ya implicaría $`\varepsilon_n\le\exp(-1-\tau_n/2)`$ para $`n`$ grande. El paso al margen fijo quedaría abierto. Esta escala paga el coste $`O(1/\log n)`$ de los redondeos. No sucede eso con $`\tau_n=n^{-.05}`$. [B-241](../../../erdos/688/research/packets/curvatura/alcance.md) controla la separación respecto del óptimo **fraccionario** con sus propios precios, que aquí no se han recuperado.

Una primera prueba concreta sería separar la paridad de $`Z`$ en una misma fibra. Para $`S\subset B`$, registrar simultáneamente las paridades de $`|S\cap(j+p\mathbb Z)|`$ para todos los $`(p,j)`$. Buscar dos conjuntos con el mismo registro y distinta paridad de $`|S\cap Z^{-1}(1)|`$. Su diferencia simétrica da (C2). Incluso fijar todos los recuentos enteros deja a alguna fibra de tamaño al menos $`2^{|B|}/(n+1)^R`$, pero el tamaño no garantiza dos paridades. En una cobertura crítica, tras borrar los sitios múltiples, esa paridad sería una función lineal del registro.

**Primer punto técnico.** Sobre $`\mathbb F_2`$, formar

```math
 Q(X)=\mathop{\mathrm{mcm}}_{p\in P}(1-X^p)
      =(1-X)\prod_{p\in P}(1+X+\cdots+X^{p-1}).
```

Para $`n`$ grande los primos son impares, por lo que las raíces son simples y la única común a dos módulos es uno. Escribir $`z(X)=\sum_{x\in I}z_x X^{x-1}`$. El resto al dividir por $`1-X^p`$ contiene las sumas por clases. Por eso se puede parametrizar exactamente $`V^\top z=0`$ por $`z=Q T,\ \deg T\lt n-\deg Q`$. Para cada $`x`$, llamar $`b_x`$ al vector de coeficientes del funcional $`T\mapsto[X^{x-1}]QT`$. La prueba buscada en característica dos es que

```math
 \sum_{x:Z(x)=1} b_x
 \notin {\rm span}_{\mathbb F_2}\{b_x:x\in E\}. \tag{C3}
```

Es una reformulación exacta, aún sin ganancia. Al buscarla empezaría por el siguiente contraste concreto. Si $`E`$ es vacío, el vector de la izquierda tendría que ser cero en **cada** coeficiente de $`T`$. Si $`E`$ es arbitrario, de haber ajuste sigue siendo una suma de a lo sumo $`|E|`$ traslaciones truncadas del mismo patrón. Hay que explotar los dos extremos comunes de cada progresión completa, ya que el sumando de un primo de $`H`$ en $`D_H`$ tiene polinomio

```math
 X^{u_q-1}(1-X^{qK_q})/(1-X^q),
 \qquad 1\le u_q\le q,\quad K_q=1+\lfloor(n-u_q)/q\rfloor.
```

Como $`1-Z`$ difiere de $`D_H`$ en a lo sumo $`W_H`$ sitios y la constante está en el espacio, una distancia superior a $`2\tau_n n`$ para $`D_H`$ módulo dos sería suficiente. El agrupamiento completo de los dos extremos por $`q`$ sobrevive en esta comprobación.

**Objeción principal.** En cualquier cuerpo, si $`V^\top z=0`$ y $`z_x\ne0`$, para cada $`p\in P`$ hace falta otro $`y`$ en el soporte con $`p\mid x-y`$. Como cada diferencia sirve para a lo sumo dos primos, el soporte tiene tamaño al menos $`1+\#P/2`$. De hecho, a escala $`\tau_n`$ se pueden anular por borrado todos los testigos de cualquier catálogo prefijado de tamaño $`\exp(o(\tau_n\#P))`$. Un conjunto uniforme de $`\lfloor\tau_n n\rfloor`$ borrados omite cada soporte entero con probabilidad $`\le\exp(-\tau_n\#P/3)`$ para $`n`$ grande. Basta la unión. El obstáculo vale incluso preparando el catálogo tras ver $`H`$, antes de conocer $`E`$. Hace falta una elección realmente adaptativa.

**Control negativo y calibración auténtica.** Se puede conservar el tamaño exacto de cada clase alta y aun así anular el test en todos los cuerpos, si se olvida la forma de las progresiones. Asignar a las etiquetas altas tamaños $`\lfloor n/q\rfloor`$ y poner $`M`$ igual a la suma de esos tamaños. Sea $`p_0\in P`$. Tomar una unión $`A`$ de clases módulo $`p_0`$ de tamaño $`n-M+O(n/p_0)`$, por ejemplo añadiendo clases hasta rebasar el objetivo. Ajustar $`O(n/p_0)`$ posiciones para tener exactamente $`n-M`$ y repartir el complemento en grupos disjuntos de esos tamaños. Entonces $`W_H=0`$ y $`Z`$ se ajusta mediante $`1_A`$ salvo los cambios. La tabla es artificial. Si se quiere la misma longitud que una clase concreta se puede elegir la posición inicial que da el suelo, antes de olvidar la progresión.

En cambio, para clases genuinas con $`W_H=o(n)`$ y $`J=(n^{.37},n^{.40}]\cap\mathbb P`$, toda unión $`A`$ de clases de un mismo módulo $`m\le n^{.59}`$ cumple

```math
 |A\cap\{Z=0\}|
 \ge \sum_{x\in A}D_J(x)-W_H
 \ge |A|\sum_{q\in J}\frac1q-o(n).
```

Para la última desigualdad se omiten los primos de $`J`$ que dividen $`m`$ (a lo sumo uno) y el resto chino da error $`O(m\,\#J)=o(n)`$. Como $`\sum_{q\in J}1/q\to\log(.40/.37)>0`$ y $`|Z^{-1}(1)|/n\to1+\log(.369)>0`$, no hay tal ajuste con error $`o(n)`$, ni siquiera cambiando el módulo y las clases. El primer régimen sin esta explicación es la combinación de **muchos periodos independientes**, incluso cuando solo se compara la paridad. Sería insuficiente prolongar la escala del módulo único.

**Regla de parada.** Un ajuste simultáneo entero en una sucesión genuina con $`W_H=o(n)`$ y $`o(n)`$ posiciones alteradas descarta (C1). Uno solo módulo dos descarta la táctica binaria, salvo que se pruebe que el mismo conjunto de borrados falla en otro módulo. Ninguno de esos ajustes probaría una cobertura. También pararía si solo se logra separar un período común corto o alguna familia centrada, si se necesita prefijar una lista pequeña de testigos, o si se renuncia a distinguir las palabras genuinas de la partición artificial.

## 3. Qué intentaría conservar de una falsación

Hay una restricción intermedia útil para diseñar el piloto binario. En la representación por residuos módulo dos, reducir cada función módulo $`p`$ a ceros y unos y llamar $`g`$ a la suma de las fracciones de unos, contadas en sus periodos respectivos. El ajuste genuino exige

```math
 g\le \sum_{p\in P}p^{-1}=\log(.369/.367)+o(1)\lt .006.
```

Por ello fijaría $`g\le.006`$ en el ensayo tras cualquier falsación con coeficientes libres. Se puede seguir permitiendo que una función local tenga muchos unos, sin imponer que tenga uno solo. La condición estrecha el problema y se separa de la mera dimensión de la matriz. Para esta versión basta buscar una contradicción en paridad **sin** producir un certificado lineal como (C2). El ejemplo artificial sigue pasando el nuevo límite.

Como comprobación de escala, una suma binaria de $`k`$ funciones locales no nulas con $`g\le .006`$ concentra su máscara en su unión, y la densidad eliminada por cancelaciones se acota por la suma de las intersecciones de dos funciones. Para $`k=o(\sqrt{\log n})`$, esa pérdida es a lo sumo $`g^2/2+o(1)`$ por el resto chino, con error $`O(k^2 n^{.738-1})`$. Además, la suma de incidencias de la unión con $`\{Z=0\}`$ se controla aplicando la calibración a cada función y restando esas mismas intersecciones. Con $`W_H\le\tau_n n`$ el coste $`kW_H`$ es $`o(n)`$. Si la palabra binaria ajustase $`Z`$ salvo $`o(n)`$ sitios, haría falta

```math
 0\ge \log(.40/.37) g-g^2-o(1),
 \qquad g\ge 1+\log(.369)-o(1).
```

Estos límites son incompatibles. Al pagar $`W_H`$ por cada función se pierde la validez para familias largas. Ese es el coste que habría que evitar. El régimen genuino con una clase por primo tiene necesariamente muchísimas funciones, porque cada una aporta como máximo $`n^{-.367}`$. La comprobación no proporciona un avance para ese régimen.

## 4. Auditoría del historial y fuentes originales

* **Rigidez.** Dvir y Liu, [Fourier and Circulant Matrices Are Not Rigid, v3](https://arxiv.org/pdf/1902.07334v3#page=4), definiciones 1.2 y 1.3, teoremas 1.4 y 1.12 y el comentario siguiente. Para matrices circulantes complejas, y sobre un cuerpo finito fijo de característica coprima con el orden del grupo, se alcanza rango $`N/\exp(\epsilon^{c_1}(\log N)^{c_2})`$ con a lo sumo $`N^\epsilon`$ cambios por fila y columna para cualquier $`\epsilon>0`$ fijo y $`N`$ grande. Una matriz de Hankel se hace de Toeplitz invirtiendo las columnas y se incluye en una circulante de tamaño comparable y coprimo con la característica. Por tanto **cortar en la raíz y permitir cambios por entrada** no puede dar rigidez a escala $`n/\log n`$. Los cambios no han de respetar las antidiagonales. El teorema tampoco llega al rango $`O(n^{.738}/\log n)`$. Esto explica ambas restricciones de (C1).
* **Antecedente interno.** [Ronda 8, rango de Hankel](../../../erdos/688/concentracion/ronda8/rango.md) y [B-295, versión corregida, §1](../../../erdos/688/research/packets/rango_producto/corregido.md) separan aproximantes acotados de rango bajo de combinaciones de etiquetas simples en norma cuadrática, bajo exceso decreciente. Una combinación entera de rango bajo ya se conoce, pero sus entradas en los picos no están acotadas. Aquí se pide un ajuste **exacto** fuera de borrados, con la palabra del resto completo de primos y un espacio de posibles ajustes conocido en todas las características. No hay paso automático del rango en característica dos a un aproximante real acotado del mismo rango.
* **Geometría.** Lewko, [A Szemerédi–Trotter Theorem in Arbitrary Fields, v3, teorema 1, p. 2](https://arxiv.org/pdf/2609.27023v3#page=2), da en característica cero $`3(mr)^{2/3}+m+r`$ para $`m`$ puntos y $`r`$ rectas distintas del mismo plano, y añade $`mr/p`$ en el cuerpo primo de característica $`p`$. En la [elevación a segmentos enteros, §1](../../erdos-688-dos-franjas/retornos/a/informe.md), $`O(N)`$ segmentos y $`\gg L N`$ cruces con $`L\to\infty`$ lento permiten magnitudes muy inferiores a $`N^{4/3}`$. El teorema por sí solo ni excluye esa escala ni conserva la asignación del residuo global.
* **Longitud de los retornos.** Green y Ruzsa, [On the arithmetic Kakeya conjecture of Katz and Tao, v1, teoremas 1.1 y 1.2 y §5](https://arxiv.org/pdf/1712.02108v1#page=4), distinguen el límite en el número de pasos del límite posterior en la longitud y construyen con longitud fija $`k`$ ejemplos de exponente a lo sumo $`1-c/\log\log k`$. El [modelo C7](../../erdos-688-dos-franjas/retornos/c/anexo.md) ya trasladó la idea del cuadrado a retornos de longitud superior a cualquier potencia del logaritmo. Prolongar tramos sin conservar las clases en todo el intervalo no justifica la rigidez propuesta.
* **Récords.** Martini, [conjunto de datos v0.2.0 y prueba de los cuatro cuartos](https://github.com/rolottr/erdos-688-covering-records/blob/09069eacd6675b970ae32a93d0a8e21119f21a6b/proof.md). El [cotejo en el proyecto](../../erdos-688-dos-franjas/retornos/contraste/README.md) verifica diez ejemplos de corte alto cuyas clases hasta $`n/8`$ pasan por $`\lceil n/2\rceil`$, incluidos los dos de corte inclusivo 37. Conservar ese centro a escala asintótica deja una densidad positiva de huecos para cada corte de potencia fija. El [modelo de perfiles, §1](../../erdos-688-dos-franjas/retornos/contraste/perfiles.md) muestra que hasta los recuentos de productos por celdas que provienen de una asignación genuina pueden admitir cobertura abstracta. Ninguno demuestra que los casos peligrosos deban tener centro común. Para (C3) importa justamente que una permutación de sitios dentro de las celdas puede cambiar los coeficientes del polinomio.
* **Coste de volver a clasificar centros.** La [sesión 2, C, §3](../../erdos-688-estrategia-global/sesion2/c/informe.md) ya separa gran parte de los candidatos explicados por un polinomio entero común de bajo coste. Los resultados sobre centros de esa sesión no extraen el polinomio de una familia arbitraria. Esta propuesta deja en pausa el transporte de D11.
