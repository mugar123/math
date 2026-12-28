# B-351 · Una suma de dos puntos de cruce vista desde un primo activo

Acepto los §§1–7 y (1)–(25) de la [prueba escrita](informe.md), integrada en 7e833adde51664150536ec4041babdecce76eccc, con la precisión del §6.1 del [dictamen independiente de Codex](../../reviews/lectura_sumas351/informe.md). Los anexos del lector quedan como propuestas distintas. Se reprodujeron el [control de autor](verificar.py), el [contraste del revisor](../../reviews/lectura_sumas351/control.py) y las mutaciones con y sin optimización.

Sean $1/e<u<v\le.37$ fijos. En la franja $(n^u,n^v]$ se eligen dos cruces independientes con el recorte fijo de (3). Se comparan con el sorteo que da peso al número de cruces recortados de su suma módulo $n$. Una prueba matricial acotada con ventaja fija necesita rango $\gg n^{4-10v}(\log n)^8$ al ver ambos sitios. Si se comunica además el primer primo del primer cruce, el máximo de los rangos por primo debe ser $\gg n^{(7-19v)/2}(\log n)^{13/2}$. La segunda cota crece para $v\le7/19$. Se respetan las permutaciones comunes de (11) y la forma afín de la suma de (14) en los pasos que las requieren.

* Bajo (15), el suceso (18) distingue ambos sorteos. La transferencia (22) requiere pérdida decreciente **también en la extensión fija por la franja inferior**. Las marcas de pareja en el tercer sitio son constantes en el sitio. La estimación centrada con esas marcas no da por sí sola la comparación de probabilidades para cualquier selección.
* En (24), para la coincidencia del primo candidato con el comunicado, se consideran las clases del desplazamiento reducido $h=(\pm y+t)\bmod n$ en $[0,n-1]$. El entero anterior a la reducción puede ocupar tres clases, como se comprueba en $n=337$. El conteo por $h$ es suficiente y mantiene (24).

Queda abierta la construcción de una prueba de coste admisible que detecte (18) en la mezcla de los dos sorteos. Esta implicación condicional mantiene la cota general en $1/e$.
