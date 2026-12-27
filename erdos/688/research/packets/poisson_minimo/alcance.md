# B-166 y B-168 · Qué permite una muestra de los primos

Se han contrastado el [informe](informe.md) de huella SHA-256 `9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c` y su [programa](verificar.py), `07a4dd814cc9152aae02a7637a0ccf583e78b3cb8facdee4f63f70fc4e17112b`. La revisión de [prioridades](../../reviews/prioridades/informe.md) se ocupa de §§1–4, 5.5 y 7. La de [la implicación inversa](../../reviews/inversa/informe.md) cubre §§5.1–5.4 y 6. Se aceptan como pruebas escritas con las precisiones que siguen.

Sean $P$ los primos $n^u<p\le n^v$ para $1/e<u<v<1/2$ fijos y $s=\log(v/u)$. Para una clase por primo de $A\subseteq P$ y $D(x)$ el número de aciertos en $x$, llamamos $w_*(A)$ al mínimo sin restricciones de $n^{-1}\sum_{x\le n}(D(x)-1)_+$ sobre $[1,n]$ y $w_*=w_*(P)$. Fijamos una densidad $0<\alpha<1$.

## Una parte elegida al azar

Si $T$ se forma independientemente por primo con probabilidades $\lfloor\alpha p\rfloor/p$, entonces
$$
 \frac{\alpha^2}{1+\alpha}\,w_*-o_{\mathbb P}(1)\le w_*(T)\le w_* .
$$
En cualquier sucesión de tamaños, $w_*\to0$ equivale a que, con probabilidad separada de cero, $w_*(T)$ quede por debajo de un umbral que tiende a cero. La implicación desde la banda completa vale para cualquier parte. En la otra dirección es esencial el control de la ley de $T$ utilizado en la demostración. La elección de clases para esos primos es libre tras conocerlos. En la versión 23 se incorpora la mejora del §7 del segundo dictamen, tras la [revisión independiente B-174](../../reviews/testigo_inversa/informe.md). Para el coeficiente mejorado se exige la versión reforzada de la tercera estimación de (19) al escoger las palabras. Las permutaciones son por copia, y la clase de cada primo queda fijada para todo el intervalo. La mejora vale también en la cota inferior de (17) con relleno independiente. La propuesta adicional del §6 de B-174 se mantiene fuera de esta decisión.

## Tres reglas de decisión diferentes

Ahora cada primo recibe, con independencia entre primos, un menú uniforme de $\lfloor\alpha p\rfloor$ clases distintas. Se elige una clase ofrecida por cada primo. Escribamos $q=1-\alpha$, $G(s)=s-1+e^{-s}$ y $P_\alpha=\prod_{j\ge0}(1-s\alpha q^j)$.

1. **Prioridades ordenadas antes del sorteo.** Con las reglas de §3 y tomando la esperanza, el mínimo se acerca a $s-1+P_\alpha$ si y solo si $w_*\to0$. El ahorro que se compara con el de una sola prioridad es el producto exacto de (14). El truncamiento de grados de §4 se toma entero.
2. **Marcas y relleno.** Si tras ver los menús se eligen marcas con la ley producto de $T$ antes indicada y se rellenan los demás con monedas uniformes nuevas e independientes, el mínimo esperado se acerca a $s-1+(1-\alpha s)e^{-qs}$ si y solo si $w_*\to0$. La ley de las marcas es incondicional.
3. **Selección libre después de ver todos los menús.** Para el mínimo $m_\alpha$ se obtiene
$$
 w_*\le m_\alpha\le s-1+P_\alpha+\frac{1-P_\alpha}{s}w_*+o_{\mathbb P}(1).
$$
La cota opuesta de (22) permite todas las selecciones, con error de orden $\sqrt\alpha\log(2/\alpha)$ al tomar primero el límite en $n$. Sigue abierta la magnitud efectiva de la mayor ganancia $G(s)-m_\alpha$. Las cotas inferiores para las dos reglas previas no se pueden trasladar a este mínimo.

Para $u=0{,}37$, $v=0{,}495$, un tope $\alpha/70+o_{\mathbb P}(1)$ para esa ganancia en todos los tamaños grandes a una densidad fija bastaría para mejorar estrictamente $1/e$. Un tope $\alpha^3/100+o_{\mathbb P}(1)$ permitiría incluso bajar de $0{,}36$. Son condiciones suficientes sin demostrar. El #688 permite inicialmente cada clase de cada primo.
