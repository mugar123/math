# B-217 · Información disponible y tamaño de la banda final

Acepto (I) y (II) de la [extensión de B-215](../coste_mensaje/frontera.md) con los cuantificadores del [dictamen independiente de Codex](informe.md). Para $0<u<1$ fijo y $K\sim\kappa(\log n)^A$, $A\ge1$, $\kappa>0$ fijos, se congelan clases independientes uniformes en $(n^u,n/K]$. Se selecciona con $b$ bits una continuación entre las previstas antes de ver ese prefijo. Se cuenta una vez cada hueco cubierto por encima de $n/K$.

El óptimo esperado está dado por $f_{n,b}$ del §1 del dictamen con error $o(1)$ en unidades de $n/\log n$. El ahorro de información cuesta $o(n/\log n)$ respecto de la lectura plena exactamente cuando $(1-d)\log\log n\to0$, para $d=\min(1,\max(u,\log(\max(1,b))/\log n))$. A exponente $A=2$ cambiar el logaritmo natural por el binario en $K$ suma $-2u\log(\log 2)$ en esas unidades.

El paso local de cola es **por primo**. El §4 del dictamen refuta la versión simultánea. El paso al total usa primero la esperanza y la concentración del óptimo agregado. La fórmula da una probabilidad de error pequeña para cada libro prefijado. Tampoco se maximiza el prefijo, que deja $(u+o(1))n$ huecos incluso después de la continuación con alta probabilidad. El resultado sobre clases libres de [B-206](../../packets/precision_alta/alcance.md) tiene otros cuantificadores.

Se han confirmado los controles numéricos y sus mutaciones, incluido el caso de la constante con ambos logaritmos. La vía [con un centro común para las filas más largas](centro.md) requiere otra revisión.
