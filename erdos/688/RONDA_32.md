# Ronda 32 · Un divisor fijo y un conjunto de tamaño prescrito

28 de diciembre de 2026. **Las dos preguntas de Erdős siguen abiertas.** La [cota general de primer orden](Baseline.lean) sigue siendo $1/e=0.367879441\ldots$. La [ronda 31](RONDA_31.md) estableció qué basta para mejorarla en términos de densidades de uniones. Aquí buscamos cómo obtener una de esas densidades.

## Una sola desigualdad suficiente

Sea $T$ un subconjunto de $\{1,\ldots,M\}$ y escribamos
$$
 N(T)=\gcd_{z\in\mathbb Z}\ \prod_{x\in T}(z-x).
$$
Este entero positivo es el mayor divisor común a todos los valores enteros de un polinomio. Elegimos **un solo** número real $0<t<1$. Si existe $\gamma>t^2/(e-1)$ tal que para todo $M$ suficientemente grande
$$
 |T|=\lfloor tM\rfloor\quad\Longrightarrow\quad
 \log N(T)\ge\gamma M\log M\qquad\text{para todo }T\subseteq\{1,\ldots,M\},
$$
entonces $\limsup_n\varepsilon_n<1/e$. Si $t=6/7$ y $\gamma>4/7$, se sigue incluso $\limsup_n\varepsilon_n<0.359986$. En este último caso el coeficiente $4/7$ es el del criterio para $0.359986$. Para la mera mejora de $1/e$ basta superar $36/(49(e-1))$.

**Sigue faltando la minoración uniforme**. [FixedSlice.lean](FixedSlice.lean) comprueba las implicaciones. El [informe de B-363](research/packets/divisor_fijo_lean/informe.md) explica por qué sirven incluso los conjuntos de tamaño exacto y recoge los casos límite.

## La conexión con las clases elegidas

La unión mínima de una clase por cada primo $M^a<p\le M^b$ se puede calcular de otro modo. Escribamos $I=\{1,\ldots,M\}$. Se cumple la identidad
$$
 \min_z\left|\bigcup_{M^a<p\le M^b}\{x\in I:x\equiv z(p)\pmod p\}\right|
 =
 \min_{S\subseteq I}\left(|S|+\sum_{M^a<p\le M^b}v_p N(I\setminus S)\right).
$$
El [argumento](FixedCost.lean) usa que cada evaluación tiene al menos tantos factores $p$ como raíces en la clase menos ocupada y que una clase sin raíces deja el exponente en cero. Funciona incluso si $p^2\le M$. Por otro lado, [las diferencias finitas](FixedFactorial.lean) dan $N(T)\mid |T|!$. Si los sitios libres para los primos mayores que $M^a$ permiten elegir $T$ del tamaño requerido, [los primos pequeños](FixedHead.lean) aportan como máximo $(at+o(1))M\log M$. Se elige $t/(e-1)<a<\gamma/t$ con $a<1$ y se aplica la [transferencia de B-356](research/packets/umbral_general_lean/alcance.md).

## Relación con el problema 1204

Un conjunto de enteros es admisible si omite al menos una clase de restos módulo cada primo. Escribamos $B^*(M)$ para el máximo cardinal de un conjunto admisible en $[1,M]$ y $C=\limsup B^*(M)\log M/M$. Si $A(k)$ es el diámetro mínimo de una tupla admisible de $k$ enteros, se tiene $\liminf A(k)/(k\log k)=1/C$. La pregunta sobre el diámetro del [problema 1204](https://www.erdosproblems.com/1204) equivale a $C=1$.

La [prueba de autor de B-367](research/packets/primos_cofactores/informe.md) está pendiente de revisión independiente. Usa la selección de enteros con un primo grande y cofactor liso de [Ke Yu](https://doi.org/10.5281/zenodo.25472547), añadiendo una traslación común para trabajar con clases ya elegidas. Propone las siguientes implicaciones.

| Hipótesis | Consecuencia |
|---|---|
| $\limsup\varepsilon_n=1/e$ | $C>1.16125$ y $\liminf A(k)/(k\log k)<0.8612$ |
| $C\le1.009$ | $\limsup\varepsilon_n\le0.35998$ |
| $C=1$ | $\limsup\varepsilon_n\le0.35895$ |

No se conoce cuál de esas hipótesis es cierta. El [apartado 7](research/packets/primos_cofactores/informe.md#7-una-cota-más-fuerte-para-tamaños-pequeños) propone además que basta una cota $0.43058\,t^2$ para el límite inferior del mínimo de $\log N(T)/(M\log M)$ cuando $|T|=\lfloor tM\rfloor$, para un solo $0<t\le0.18$, a fin de mejorar estrictamente $1/e$. La cota sigue abierta. El [verificador](research/packets/primos_cofactores/verificar.py) utiliza fracciones exactas para los márgenes de los tres cortes.

## Un mismo intervalo para muchos cocientes

La [propuesta de B-368](research/packets/cocientes_simultaneos/informe.md) pide más que una tupla muy densa. Para un solo traslado $z$ de $[1,M]$, agrupamos los enteros $z+x$ según su parte $d$ formada por factores primos hasta $M$, incluidas las potencias. Los cocientes $(z+x)/d$ de cada grupo forman una tupla admisible.

Si se alcanzara $1/e$ en el límite superior, se necesitarían intervalos arbitrariamente largos con más de $1.16125 M/(d\log M)$ términos en cada grupo para casi todos los $d\le M^{3/20}$ a la vez. El [apartado 1](research/packets/cocientes_simultaneos/informe.md#1-por-qué-importa-que-el-intervalo-sea-el-mismo) precisa los promedios. El caso $d=1$ aislado podría verse afectado por los ceros excepcionales de Siegel. El [apartado 7](research/packets/cocientes_simultaneos/informe.md#7-un-caso-en-que-el-primer-recuento-y-la-media-se-separan) construye, bajo la hipótesis usada por Granville, ejemplos en que el primer grupo alcanza coeficiente 2 y la media armónica de los coeficientes tiende a cero. No se ha descartado que otros intervalos cumplan todas las exigencias a la vez. Prueba escrita de autor pendiente de revisión.

## Los denominadores de los menores

[B-364](research/packets/menores_centrales/informe.md) propone separar los factores estructurales de las cancelaciones en los menores de [B-360](research/packets/paridad_simultanea/alcance.md). La afirmación para los primeros $\lceil M^{9/50}\rceil$ cocientes permite ampliar una vez el conjunto de nodos antes de examinar todos los primos de la franja. Queda por acotar el tamaño del máximo común divisor de sus numeradores. La lectura independiente está pendiente.

## Comprobaciones

Los [nueve módulos](research/lean/9-divisor.log) de B-363 compilaron con los avisos tratados como errores en la prueba individual. El núcleo reprodujo cada módulo y se consultaron los axiomas de las 51 declaraciones nuevas. El [índice de 540 módulos](AUDITORIA.md) incorpora estas comprobaciones a la auditoría anterior. Están pendientes la reproducción conjunta, la auditoría completa y el dictamen independiente. Los [tipos](research/statement_checks/lectura32/tipos.txt) y [premisas](research/statement_checks/lectura32/premisas.txt) se entregan al lector antes del argumento del autor.
