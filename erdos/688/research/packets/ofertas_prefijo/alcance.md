# B-172, B-178 y B-179 · Cuándo sirven las listas que cambian

Se acepta el [informe de B-172](informe.md), de huella `892c6535fbe92447830f419cb9f72c9a8c961b0671f19d5b25de7d96512a845b`, con los alcances siguientes. Los tres dictámenes son independientes del autor y se refieren a secciones distintas. El orquestador repitió los [controles del autor](verificar.py), los de [tuplas](../../reviews/tuplas/control.py), [muestras](../../reviews/muestras/control.py) y [bits](../../reviews/bits/control.py), incluidas las mutaciones adversas. Las propuestas adicionales de los revisores no forman parte de esta decisión.

## El criterio que querríamos aplicar

Sean $u=0{,}37$, $v=0{,}495$, $s=\log(v/u)$ y $\alpha=n^{-1/300}$. Se ofrecen listas de al menos $\lfloor\alpha p\rfloor$ clases en los primos $n^u<p\le n^v$. La respuesta en cada primo es una clase de la lista o una omisión irrevocable. Las listas de un lote se fijan juntas antes de ninguna respuesta de ese lote. Se exige $\sum_{p\in A}1/p\le0{,}3\alpha$ en los primos que se retienen. Se querría imponer para todo comportamiento permitido, con $d_0>0$ fijo,
$$
 d_0\sum_{x\le n,\ x\ge 1}\binom{\max(0,D_A(x)-1)}{2}\le n^{99/100}.
$$
Aquí $D_A(x)$ cuenta los aciertos en $x$. El [dictamen sobre los apartados 9.1, 9.2 y 9.4](../../reviews/tuplas/informe.md) confirma que si solo pueden aparecer $O(n^\lambda)$ **familias completas** de listas con $0\le\lambda<1/4$ fijo y la política impone el tope para todo tamaño suficientemente grande, se obtiene
$$
 \liminf_n w_*\ \ge\ \frac{s^2}2-\frac12\log^2\!\left(\frac{v}{v-\lambda/2}\right)-\frac1{d_0}.
$$
$w_*$ es el mínimo sobre todas las asignaciones libres de la banda del exceso de incidencias dividido por $n$. El número de familias cuenta los distintos resultados posibles de todo el árbol de decisión. No basta limitar el número de veces que se actualiza una lista en una partida.

| Requisito adicional para poder utilizar el tope | $d_0$ | Consecuencia condicional |
|---|---:|---|
| $O(n^{0{,}03})$ familias | 24 | $\limsup \varepsilon_n<1/e$ |
| $O(n^{0{,}02})$ familias | 49 | $\limsup \varepsilon_n<0{,}36$ |
| $O(n^{0{,}005})$ familias | 49 | $\limsup \varepsilon_n<0{,}3599$ |
| Solo consultas de respuestas anteriores, política determinista con a lo sumo $n^{0{,}3708}$ consultas | 24 | $\limsup \varepsilon_n<1/e$ |
| Mismo acceso determinista con a lo sumo $n^{0{,}3703}$ consultas | 49 | $\limsup \varepsilon_n<0{,}36$ |

En las dos últimas filas se usa la fórmula distinta (27). La política se aplica a todas las respuestas válidas y el orden de lotes se fija al principio. La versión con información mutua de §9.1 usa el suceso envolvente del [§3 del dictamen](../../reviews/tuplas/informe.md). Hay que incluir tanto la masa excesiva de los aciertos brutos como el cumplimiento del tope antes de recortar por masa. La falsación con $n=625$ muestra el peligro de omitir el orden privado al describir la partida real.

## La información que sí sabemos utilizar

El [dictamen sobre las muestras](../../reviews/muestras/informe.md) confirma que viendo la unión cubierta al preparar cada lote unitario se puede imponer el tope con $d_0=222$ para todo $n$ grande. También basta un codificador de las uniones con $n^{299/1200+o(1)}$ bits. El límite de $n^{101/400+o(1)}$ consultas aleatorias privadas da una garantía en probabilidad para cada jugador causal. Hay que mantener las consultas futuras ocultas hasta fijar el prefijo. **No se ha demostrado una política que cumpla a la vez el tope y el tipo de acceso de una de las cinco filas.** El ejemplo de $n=500$ del revisor reconstruye 60480 respuestas. En ese tamaño una lista final que cambia puede conseguir una garantía que no cumple ninguna familia fija con los mismos tamaños.

En el juego distinto de §§1–8 se usa $0<\alpha<1$ fijo y se elige una clase en todos los primos. Con lotes de masa máxima $o(1)$ y acceso a la unión se puede imponer la pérdida por entero $s-1+e^{-s}+o(1)$. Esta igualdad solo mide la pérdida. Las cotas necesarias que acepta la [revisión de §§4–8](../../reviews/bits/informe.md) suponen que la pérdida libre mínima tiende a cero en la sucesión investigada. En ese caso $O(\log n)$ bits de realimentación no bastan para imponer dicha igualdad contra todos los jugadores, y en el modelo determinista de solo consultas con garantía en cada historia el exponente requerido es $0{,}495$. La cota de fracaso de (19) para consultas privadas puede decrecer con el número de consultas. La observación de una unión completa puede transmitir mucha más información que unas pocas respuestas.

Se dejan fuera de esta aceptación el §7 de la revisión de tuplas, el §6 de la de muestras y el §7 de la de bits. Sus pruebas adicionales y las posibles mejoras de constantes se pueden revisar por separado.
