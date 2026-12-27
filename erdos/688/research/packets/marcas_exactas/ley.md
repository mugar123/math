# B-162 · Qué cambia al permitir varias opciones por primo

Se aceptan como prueba escrita las fórmulas (12)–(16a) de los §§6–7 de [B-161](informe.md), de huella SHA-256 `e1ad53ddf9806c306e6b7d940b0a5b40ea15d0bc18258c38cf7b43c270383a0d`, bajo las hipótesis del [dictamen independiente](../../reviews/ley_grado/informe.md).

**Menús poco densos.** Para los primos de una familia fija inicial en $(n^u,n^v]$ con $0<u<v<1/2$ fijos se ofrecen menús aleatorios de clases. En un orden fijo, dado el historial anterior, cada clase concreta se incluye con probabilidad $\le\beta_n$, para alguna sucesión determinista $\beta_n\to0$. Se pueden elegir después de ver todos los menús tanto una subfamilia $C$ como una clase ofrecida por cada primo retenido. Si $s_C=\sum_{p\in C}1/p$, el número de aciertos en un entero uniforme tiene ley a distancia $o(1)$ en norma uno de una Poisson de media $s_C$. En particular,
$$
 W_C/n=s_C-1+\exp(-s_C)+o(1).
$$
El error máximo sobre todas las elecciones tiende a cero en probabilidad. El redondeo del primer momento se controla aparte. Una probabilidad marginal pequeña sin condicionar es insuficiente. Tampoco se extiende esta conclusión a todos los menús uniformes de densidad fija, como muestra la prueba del §6 de la revisión eligiendo el residuo cero siempre que se ofrece.

**Menús uniformes de densidad fija.** En (12) se consideran dos familias de masa positiva separadas por un margen en el exponente, dentro de $(1/e,1/2)$. Para cada primo $r$ de la superior $C$, fijada antes del sorteo, se ofrecen $\lfloor\alpha r\rfloor$ clases uniformes sin reposición, con independencia entre primos y $0<\alpha<1$ fijo. Si la masa recíproca de las elecciones fuera de menú tiende a cero, hay pérdida de orden lineal con probabilidad tendente a uno y uniformemente en la elección posterior de las clases, incluso las libres de la familia inferior. (14) requiere además usar todas las filas bajas y pérdida sublineal en una sucesión de exponentes que tienden a $1/e$.

En el #688 se pueden elegir **todas** las clases de cada primo. La probabilidad de inclusión de cada opción en ese conjunto es uno. Ninguna de las dos conclusiones permite dar por resuelto el caso libre.
