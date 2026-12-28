# D revisa A · Dictamen sobre el desplazamiento de clases

**B-380, 28 de diciembre de 2026. Favorable a (1)–(4) y al corte del §4 en su alcance declarado.** La separación entre la clase auténtica y la trasladada es efectiva. No veo una deducción de (L), ya que el segundo punto puede tener otras etiquetas. No se afirma que la primera alternativa del informe sea forzosa.

Leí íntegramente [la entrega de A](../a/informe.md) y [su control](../a/control.py) en copia separada, además del [origen de la inyección](../../paseos/informe.md), apartado de la ecuación (3), y [sus precisiones](../../paseos/alcance.md). La comprobación de B-99 se limita al paso usado. Las tres [huellas de partida](../a/fuentes.sha256) coinciden con la copia de integración en f3bd24f376a167c43ddcf30b71b60054d5637a16, versiones 179/16/371.

| Archivo de A | SHA-256 |
|---|---|
| informe.md | 0a40d3546612df4c29885b6c5efa56892d01707fe07d71e4050850e18bebb98c |
| control.py | 99a38becb1bb6ba65a18ad8783136968fa22364830690bfbbf061416258b512d |
| fuentes.sha256 | d102eccbb085cc5fd5593a71f36748bfaf0526e5a7865d1eba0ba6fc41f836f6 |

## 1. Comparaciones de las leyes

Para la franja móvil $\sigma\asymp1/\log n$. El redondeo por pareja tiene coste relativo $O(n^{-.005}\log^2 n)$ incluso en la peor de las seis cuentas. En el suceso $D_P>n^{.009},D_S\le n^{.008}$ se tiene $D_PD_S\le n^{-.001}D_P^2$. El segundo momento del grado de $P$ está acotado y la división por $\mathbb E J_{PS}$ introduce $O(1/\sigma)$. En el resto de la parte alta, reemplazar ambos grados por sus excesos retiene un factor $1-O(n^{-.008})$. El desarrollo del cuadrado da (1) con el orden correcto.

Entre $P$ y $T$, en los puntos donde ambos tienen aciertos la diferencia entre el producto de grados y el producto de excesos es la pérdida de la unión. En cualquier otro punto esa diferencia es cero. Así, con $m\to1$ y $W_0=o(n)$ los dos productos escalares normalizados de $g_P$ con $g_S$ y $g_T$ tienden a uno. Como cada norma cuadrática tiene límite superior a lo sumo uno, los tres vectores se aproximan en esa norma. La diferencia no negativa de cada cuenta normalizada y el correspondiente producto de excesos tiende a cero en media. El traslado al umbral de $D_T$ usa expresamente que la razón límite de masas de $T$ y $P$ es mayor que uno.

Condicional en un punto con $D_P\ge2$, el primer primo es uniforme entre los presentes de $P$ y el segundo se elige uniformemente entre los demás. La masa omitida es despreciable bajo la alternativa alta. Es suficiente comparar las marginales de posición para transferir las leyes de parejas. En (2), para el exceso de $S$, cada sitio se cuenta a lo sumo $D_P(D_P-1)$ veces. Al dividir por $(D_P-1)^2$ queda un factor a lo sumo dos. La norma de $G_S$ al cuadrado es $O(n\sigma^2)$ con sumas sin normalizar. Sale $O(\sqrt{\xi})$. Para el uno restante se paga $O(\xi/(H\sigma))$ y no se puede suprimir el divisor $\sigma$ sin otra premisa.

## 2. Inyección y gran criba

Con $p,q$ fijos de $P$, el índice $h=(y-x)/p$ es no nulo, tiene módulo menor que $L$ y es divisible por el primo exterior $r$. Dos primos exteriores distintos no pueden dividir ese mismo entero. Para ese $r$ hay a lo sumo un $x$ en las tres clases, por $pqr>n$. Si se fija el residuo de destino a través de una permutación, queda determinada una clase de $h$ módulo $q$. Hay a lo sumo $2L/q+1\le3L/q$ índices posibles. El peso condicional al sortear $y$ no supera $3R/L$ al excluir $x$, incluido el borde de la progresión.

Por Parseval en cada cociente se obtiene el factor $L^2/q$ al pasar a las frecuencias del §3. La separación circular por $Q^{-2}$ permite usar arcos disjuntos salvo extremos. El coste de la derivada es $4\pi L<13L$. Así (4) no necesita un máximo sobre intervalos. Al aplicar la inyección a cada $q$ se multiplica el miembro derecho por $9R/L^2$. Se usa $L\gg n^{.631}$, $R\ll n^{.4975}$ y $Q=n^{.369}$. El exponente de $RQ^2/L^2$ es $-.0265$ y el de $R/L$ aún menor. Los factores de la unión y Markov cuestan en conjunto $n^{.013}U$ al usar $\bar f\ll1/U$. Queda $O(n^{-.0045}\log n)$ al extremo permitido de $U$. Al pasar de discrepancia a proporción el denominador es $L/q+O(1)$, con $L/q\to\infty$ uniformemente. Las permutaciones deben prefijarse antes del sorteo.

## 3. Multiplicidades lentas y comprobación

Con $w=W_0/n$, la pérdida de masa de parejas de $P$ fuera de $E'$ cuesta $O(Uw+n^{-.005})$. En la parte $D_T<U$ se usa $g_P^2\le2(g_P-g_T)^2+2g_T^2$ y ambas masas son de límite positivo. Se pueden elegir $R_0$ y luego $U$ creciendo tan lentamente como haga falta. El denominador de (2) es $R_0(\sigma+w)$, de modo que el término con $Uw$ desaparece. Si esa elección de $R_0$ es imposible, la subsucesión del último caso es válida. La probabilidad de dos o más aciertos de $S$ en su parte acotada por $CB_0$ es $O(B_0\sigma)=O(\sigma+w)=o(1)$. La conclusión sobre $D_S=1$ corresponde solo a esa parte.

Ejecuté el programa en una copia propia con y sin optimización de Python. En los dos modos la salida fue `CONTROL_OK 2 435 390 15`, código cero. El ensayo alterado con `--self-test` permitió la diferencia cero y detectó su repetición en ambos modos con código 10. Los casos aritméticos pequeños cubren la inyección y las sumas de cuadrados. La prueba de las afirmaciones asintóticas es escrita.

**Decisión.** Conservar el contraste de etiquetas y su límite explícito. Para convertirlo en una mejora general sería preciso impedir la sustitución por otras etiquetas en el segundo sitio o cerrar el régimen de pequeños grados por una vía independiente.
