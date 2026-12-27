# C-29 · Alcance y detalles de la revisión

La [prueba escrita](informe.md) ha pasado [revisión independiente](../../reviews/especiales/informe.md) bajo las hipótesis de distribución indicadas. La cuenta de Orca registra 462 segundos de sesión, que es el dato que usamos para el registro. El caso nuevo con exponente explícito es $12/7\le A<20/11$, con $s<1/2-11A/40$. El umbral de $n$ y la constante positiva de la cota inferior dependen del lema de C-23 y de las estimaciones externas. No disponemos de valores numéricos para ellos.

## Dos detalles que completan la prueba

1. **Paso de (5) a (6).** En [C-23, ecuaciones (9)–(11)](../cribasigno/informe.md) se puede dejar sin sustituir el tope $z$ de las bandas. La cota absoluta $C_0$ para $\sum_{p\ \mathrm{en\ una\ banda}}1/(p-1)$ es uniforme. El mayorante para los índices usa truncaciones de órdenes $2+2j$ y da una constante absoluta $C_2$, aunque se permita variar el orden $m$ del primer mayorante. Para cada subconjunto no vacío de bandas elegimos $m+2j+1$ factores en la banda $j$. El producto determina tanto el subconjunto como las elecciones y no supera $z^{\sum_{j\ge0}(m+2j+1)2^{-j}}=z^{2m+6}$. El error uniforme $O(z^{16})$ por selección suma $O(z^{2m+22})$. Para el término principal los productos de $(p-1)^{-1}$ suman a lo sumo $C_0^{m+2j+1}/(m+2j+1)!$ por banda elegida, con la pérdida adicional $\le e^{3C_0}$ al quitar su producto local. Al sumar sobre los subconjuntos resulta el corchete de (6). Este es $o(u_0^{-2})$ por el cociente de términos sucesivos o por Stirling. El paso a pesos $\log l$ cuesta a lo sumo $3L$ en ambos errores.
2. **Compleción de una subfamilia.** Sea $P$ el conjunto de primos entre 3 y $Z$ y sea $S\subset P$ el subconjunto de prohibiciones no nulas que se mantienen. Si $N_S$ es el número de primos supervivientes, la esperanza al completar independientemente el resto con residuos uniformes no nulos es
$$
 N_S\prod_{p\in P\setminus S}\left(1-\frac1{p-1}\right).
$$
Cada compleción deja al menos $cY/L^2$, es decir, al menos $c'(Y/L)\prod_{p\in P}(1-1/p)$ por Mertens y $\log Z=sL$. Dividiendo y usando $1-1/(p-1)\le1-1/p$ queda $N_S\gg (Y/L)\prod_{p\in S}(1-1/p)$. El sentido de esta comparación permite prescindir de un valor numérico para el producto de los cocientes. Se pueden incluir en el producto las prohibiciones nulas porque son automáticas y reducen la cota solicitada.

## Fuentes y controles

La [lectura de la fórmula de Timoféev](../../prior_work/timofeev.md) utiliza solo $h=y$ en la notación de la fuente y clases reducidas módulo $d_0d_1$. La precisión $O_s(u_0^3/L)$ de (3) es un error aditivo. La revisión usa la variante de C-23 con exponente $53/100$. Para la familia de Dickman la variante del §5 solo necesita la cota de Baker, Harman y Pintz en lugar del peso de Kumchev. El [control adicional del revisor](../../reviews/especiales/aux_check.py) se repitió sin la opción de optimización de Python, tanto en modo normal como alterando un factor. La parte asintótica no está formalizada en Lean.

