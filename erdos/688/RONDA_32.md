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

## Comprobaciones

Los [nueve módulos](research/lean/9-divisor.log) de B-363 compilaron con los avisos tratados como errores en la prueba individual. El núcleo reprodujo cada módulo y se consultaron los axiomas de las 51 declaraciones nuevas. El [índice de 540 módulos](AUDITORIA.md) incorpora estas comprobaciones a la auditoría anterior. Están pendientes la reproducción conjunta, la auditoría completa y el dictamen independiente. Los [tipos](research/statement_checks/lectura32/tipos.txt) y [premisas](research/statement_checks/lectura32/premisas.txt) se entregan al lector antes del argumento del autor.
