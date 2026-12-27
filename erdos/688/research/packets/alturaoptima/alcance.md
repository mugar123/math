# B-141 · Umbral para una franja completa

**Resultado escrito aceptado en el alcance siguiente.** Dados $a=9/25$, $b=9/50$, para todo $n$ suficientemente grande, si una asignación de una clase por primo $n^a<p\le n$ deja como máximo $0{,}316060\,n/\log n$ enteros descubiertos, existe una cobertura al corte $n^b$. Se usan los resultados externos de [B-140](../franjadiv/alcance.md), la [transferencia de B-139](../centrodil/alcance.md) y el intervalo certificado del §3 de [B-141](informe.md).

## Por qué las premisas coinciden

En (1) de B-139 elegimos un solo conjunto $B=(b,a]$ con altura $C=1$. Es un diseño fijo permitido, incluida la igualdad $C=1$. Su masa es $\lambda=\log 2$ y $(b/a)e^\lambda=1$, luego el factor de supervivencia es $s=S(B,1)$. Al multiplicar por mil las variables de integración sale exactamente $D(1000)$ para la banda de 180 a 360. Las igualdades de los extremos tienen medida cero en los niveles positivos. Los niveles seis y superiores no entran porque $6\cdot180>1000$. Los niveles uno y dos están completos. En el tercero se resta la parte de suma menor que 1000, lo que equivale al nivel entero con signo negativo y su cola con signo positivo. De ahí se obtiene
$$
 s=P_3(\log 2)+M_3[1000,1080]+M_4[0,1000]-M_5[0,1000].
$$
El [programa](verificar.py) usa extremos redondeados hacia fuera para esas tres integrales. La comprobación de la recurrencia y del intervalo da $0{,}4954583<s<0{,}4954589$ y $0{,}316060<1/s-1+\log s<0{,}316062$. La desigualdad estricta inferior permite utilizar el margen en la conclusión de B-139. El [dictamen independiente](../../reviews/altura_directa/informe.md) examinó la implicación suponiendo la transferencia. La justificación de la transferencia para este diseño concreto está en B-139 y B-140, con revisiones independientes propias.

El [teorema de Lean](../../../DilationNumber.lean) sobre el umbral conserva explícitamente su hipótesis de estimaciones analíticas. La integración y la demostración de esa hipótesis no se atribuyen al núcleo de Lean. No hemos construido las asignaciones iniciales con tan pocos huecos a un corte fijo.

## Qué queda fuera

El cálculo de suficiencia solo usa la franja completa. El §2 del informe de autor compara diseños en los que cada factor corresponde a un único intervalo y los intervalos son disjuntos, con un número finito de factores. Agrupar varios intervalos con un mismo centro es una cuestión diferente. Tampoco se adopta aquí la optimalidad para densidades fraccionarias ni la extrapolación asintótica del §4. La [nota del orquestador](../../reviews/altura_directa/procedencia.md) delimita la lectura y los controles.
