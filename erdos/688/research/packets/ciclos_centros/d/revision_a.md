# D revisa A · Compatibilidad en filas distintas y comparación universal

**B-384. Dictamen favorable en los alcances siguientes.** D, Codex. Base 0f922510abb15240da46558c4d06d6f1ef307d7b, reserva 2b6aff6b993a77267de900f225df0c0e689f7627. Leí íntegramente los tres archivos.

| Trabajo revisado | SHA-256 |
|---|---|
| [A, §§1–6](../a/informe.md) | 349e34fa72d6037059d5901706bbf4a56d7d329093b3d5c9a57cd9a703cf0414 |
| [Control de A](../a/control.py) | d37c734fe46322541fb76f912500171fba65468c9b76a8e03acaef6c5b8f74ff |
| [A, extensión uniforme y aproximación](../a/universal.md) | 0065d45b97a33faf3e8cb516ea19f7f3695988397ed369c39e380bdad795a3d2 |

## 1. Los dos repartos de A

La asignación común de columna en I es válida porque $s/u\le\log^3 n$. En la alternativa con columna prefijada, se evita $p'=p$ y se dispone de $4(d-1)\lceil\log^3 n\rceil$ parejas a la derecha para $d\ge2$, al menos tantas como usos en el sitio. El caso $d=1$ solo precisa copias de $q$. En II basta $ds\le n^{.108}\log n$. La inyección dentro de cada sitio garantiza que cada marca forma un emparejamiento. Los productos de las dos familias de primos cuestan como máximo $n^{.8665+o(1)}$ vértices finales por el lado izquierdo y $n^{.862+o(1)}$ por el derecho en I. En II solo hay que pagar $n^{.493+.108+o(1)}$ por los bloques finales. La cuenta de los bloques enteros da los exponentes anunciados.

En ambas versiones dos vecinos distintos de un vértice no comparten primo. De compartirlo, dividiría la diferencia de dos marcas del mismo bloque. Es coprimo con el paso y mayor que el factor no nulo de esa diferencia, también a la derecha en II por $.367<.368$. La selección compatible se hace en cada bloque izquierdo sobre las aristas sobrantes, donde la cota de conflictos salientes sigue valiendo. Cuesta solo un factor polilogarítmico en el informe principal. La poda siguiente paga $.88+.119=.999<.9998$.

Para la matriz normalizada, $(B^2)_{vv}$ es la media en los vecinos del recíproco del grado y por tanto $\le1/\delta$. La traza de $B^2$ se puede calcular en el lado derecho y duplicar, incluso con tamaños distintos. El cociente de trazas resulta interpolando el momento $2m-2$ entre los momentos $2$ y $2m$. En los productos intercalados con $M$, el paso a módulos y la interpolación conservan los extremos porque los exponentes son allí pares. Para cada primo compartido se desplazan las posiciones hasta distancia dos, donde obligan a repetir vértice. Al sumar se paga a lo sumo dos veces cada vértice. Para las marcas se desplazan hasta aristas consecutivas, y el cuadrado de la matriz de cada marca es diagonal. Los dos argumentos dan una pérdida proporcional a $T_{2m-2}/\delta$. Los márgenes después de multiplicar por $w$ son $.072/7-.009>0$ y $.092/6-.009>0$.

Condicionar en los dos extremos separa los dos caminos de la traza, con la misma ley por simetría. Un fallo interno a un camino también aparece como fallo de cualquier pareja que lo contiene. Al retirar un miembro por par defectuoso y retener al menos $w$ caminos, ninguno tiene fallo interno y las únicas repeticiones son los extremos prescritos. La selección previa de aristas evita los conflictos de listas también entre caminos. La contradicción se aplica a los restos de cualquier retirada maximal.

## 2. Aplicación y reconstrucción

En la aplicación condicional de A se usa [B-383 A hasta (A1)](../../simultaneidad_r/a/informe.md), de modo que se pueden conservar sitios completos antes de la asignación y pedir $d\ge3$. La desigualdad $\lceil4\log n\rceil\le\log^2 n$ vale finalmente. Los saltos desde el mismo centro tienen productos sin el factor común de módulo menor que $n^{.489}$. Una coincidencia de columna o de fila de llegada obligaría a igualar dos productos distintos, pues sus factores grandes son primos distintos y el otro factor es menor que cualquiera de ellos.

Para $q,r$ fijos la cadena de dos arcos conserva el sitio porque el primo intermedio junto a $q,r$ determina a lo sumo uno. La pérdida de cadenas es a lo sumo doble que la de visitas. Al recuperar una etiqueta alta, los límites de multiplicidad de una terna y de un participante son respectivamente $O(\log^3 n)$ y $O(n^{.142}\log^3 n)$. Dividiendo la varianza por el cuadrado de la media se obtienen los márgenes $.502-3(.167)=.001$ y $.502-2(.167)-.142=.026$. Las repeticiones independientes cubren todas las etiquetas abundantes por unión, y la selección se puede hacer por la tabla. El grafo final tiene multiplicidad $O(n^{.318}\log n)$, luego tras la poda cada componente tiene $\gg n^{.312}/\log n$ vértices. La propagación requiere un dato adicional por componente. Este dictamen cubre la reconstrucción con $O(n^{.202})$ clases. El [refuerzo con órdenes elegidos](semillas.md) es de mi autoría y tiene [dictamen propio](../a/revision_semillas.md).

## 3. Extensión a todas las entradas

Revisé el uso de [(C3)](../../paso_exacto/c/informe.md), que depende para el recorte de $d$ solo del límite de multiplicidades por bloque de [B-253](../../copias_filas/alcance.md) y de Cauchy. No se usa la hipótesis de cobertura posterior a esa cota. Para el presupuesto universal se tiene $G^2\le d(d-1)$ y $\mathbb E G\le\mathbb E d(d-1)/2$. Por consiguiente $\operatorname{Cov}(G,y)$ domina un múltiplo fijo de $\beta$ y el término cuadrático de redondeos se absorbe al elevar al cuadrado. Prescindir de listas mayores que $n^{.06}$ cuesta $O(n^{-.006})$ en el rango recortado al sustituir la exponencial. Se aplica solo la primera prueba del [informe D](informe.md), que no necesita coste bajo ni umbral positivo para $t$.

En II con listas nuevas la selección compatible retiene el exponente $.9398$ frente a $.939$ en la poda. El cociente de trazas para caminos de longitud dieciséis da $-.059+(.741-.059)/15=-.203/15<-.009$. Se autoriza prefijar cualquier representante activo por visita, pero no sustituirlo por una columna que no la marque. La aproximación por exponenciales de A §2 es uniforme. El error por diferencias finitas queda acotado por $kh$ veces el máximo finito de $x^{k+1}e^{-Ax/2}$ y la serie en la nueva tasa tiene mayorante geométrica de razón $|s-A|/A<1$. Se aproxima primero con precisión fija. Los coeficientes pueden tener ambos signos, así que la aproximación no aporta una cota positiva.

El [programa de A](../a/control.py) pasó las 1.316 comparaciones de trazas y los 10 arcos con y sin optimización. Repetir un primo a distancia dos dio código 10 en ambos modos. No formalicé en Lean las trazas ni la reconstrucción.
