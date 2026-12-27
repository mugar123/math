# B-287 · Qué clases se pueden identificar a partir de otras franjas

27 de diciembre de 2026 UTC. Tras el [dictamen independiente de Codex](../../reviews/lectura_consultas/informe.md) se admite como prueba escrita el [informe de autor](informe.md), (1)–(26) en sus respectivos dominios, con las precisiones de esta página. Se han repetido los programas [de autor](verificar.py) e [independiente](../../reviews/lectura_consultas/control.py) y sus falsaciones con y sin optimización. No se incluye la propuesta (R) del §8 del dictamen.

## Cuotas y límites

Supongamos que en cortes $c_n\to1/e$ se eligiera una clase por cada primo $n^{c_n}<p\le n$ dejando $o(n)$ huecos. Sean $Y=(n^r,n^t]\cap\mathbb P$ los primos por consultar. Para cada tabla hay un muestreo con los datos de las franjas inferior y superior de §5, ajenas a $Y$. La palabra resultante se lee en tiempo polinómico en $n$. Con probabilidad $1-o(1)$ se conservan las siguientes garantías. La proporción se mide por $\sum 1/p$ sobre $Y$.

| $r$ | $t$ | Cota en bits | Máximo de candidatas | Proporción que incluye la clase verdadera |
|---|---|---|---|---|
| 0,368 | 0,499 | $n^{0{,}052+o(1)}$ | 2 | $>2{,}73$ % |
| 0,368 | 0,499 | $n^{0{,}25+o(1)}$ | 1 | $>5{,}96$ % |
| 0,368 | 0,369 | $n^{0{,}3679+o(1)}$ | 1 | $>59{,}44$ % |

Con $X=n^v$, $0{,}368<v\le0{,}499$ fijo, la lectura de $o(X/(\log n)^k)$ bits para cada $k$ fijo permite recuperar una única clase verdadera en $(n^{0{,}368},X]$ salvo peso recíproco $o(1)$. Esta garantía implica $n^{v-o(1)}$ aciertos por número de primos. No identifica qué predicciones son correctas ni da una fracción positiva por cardinal en ese extremo prescrito. El §7 del dictamen explica por qué se puede alterar una parte final de peso decreciente. La garantía por número de primos sí vale para casi todos los extremos diádicos en el sentido de §6.1 del autor.

## Dos precisiones de la prueba

1. En (7) la forma general de la estimación centrada es $\mathcal M(Tf)\le E|f-Ef|^2+O(n^{2v-1}\log n)E|f|^2$. Se usa la forma multiplicativa solo con el control de varianza del texto.
2. En la variante por máximos de (22) se usa $c_i^{\max}\le b_i-U_i$, con $U_i$ la proporción ocupada por la unión. El intermedio que descuenta todas las incidencias, incluso las repetidas, puede fallar. En $n=119$ el §5 de la revisión da $31/51>10/17$ para ese paso y $31/51\le16/17$ para la versión de la unión. La prueba corregida y el control original dan el presupuesto de (16).

Identificar elecciones bajo la hipótesis de que existe la tabla deja pendiente excluirlas todas. El coste de leer una palabra no es el coste de buscar entre todas las palabras. No se obtiene una mejora de $1/e$ ni una nueva verificación en Lean.
