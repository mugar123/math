# B-212 · Versión sometida a revisión

26 de diciembre de 2026. La [primera respuesta](informe.md) de Opus llegó incompleta, empezando en un corolario que alude a resultados ausentes. Se conserva para la trazabilidad y **no se usa como demostración**. El orquestador propuso la simplificación mediante todas las filas, los divisores de una diferencia y la amplitud completa de $Q$. La [segunda respuesta autocontenida](completo.md) de Opus estudia esa propuesta. En ambos [registros](registro.json) [de ejecución](completo.json) se solicitó Opus 5.6 y se indican además 5.5 y 5. La redacción de esta nota y del [control racional](verificar.py) es del orquestador.

## Precisión del enunciado

Se somete a revisión el teorema agregado de los §§1–2 de la segunda respuesta, con las correcciones siguientes. Las sumas miden oportunidades por primo. Los puntos pueden repetirse en filas de primos distintos. No se trata aquí de la diferencia entre coberturas conjuntas.

* En el lema A con marcas independientes de probabilidades $\pi_p\le\pi$, el producto exacto usa $1-(1-\pi_p)/p$. Sustituir $\pi_p$ por $\pi$ da una desigualdad hacia arriba. Para marcas arbitrariamente correlacionadas entre sí pero independientes de las clases, se escribe $T=\sum_{p\in P_0}-\log(1-1/p)$, $S=\sum_{p\in M}-\log(1-1/p)$. Entonces $0\le S\le T$, $\mathbb E S\le\pi T$ y la cuerda de la exponencial da $\mathbb E\exp(S-T)\le \pi+(1-\pi)\exp(-T)$. La estimación $0{,}505$ se entiende con $o(1)$.
* En el lema B, $m$ puede ser $m_q+1\le\log n+1$. En lugar de la cadena con $\log\log n$ basta $ms_Q=o(m)$ uniformemente, obtenida de $s_Q\sim(\log\log n)/\log n$ por el TNP con resto clásico y suma parcial. El producto de vaciedad y la cota $\mathbb E X\ge n^{0{,}30}$ se conservan. Se toman al menos $q/2$ filas de **igual longitud**.
* La cuenta $m_q=1$ del §3.1 solo indica que el argumento del agregado no necesita dicho caso. No demuestra que una cota por primo sea falsa. De hecho se puede restituir una cota puntual en este modelo, como se indica a continuación.
* Las palabras de B-206 pueden depender de todas las clases. El teorema de muestreo solo afecta a datos revelados de forma independiente, y no contradice B-206.

## Complemento del orquestador sobre la fila de longitud uno

Con $\pi\le1/100$, el déficit esperado en el modelo de la segunda respuesta es al menos $m_q/5$ para todo $q$ y $n$ suficientemente grande. Si $m_q\ge2$,
$$
 m_q(1-o(1))-(m_q+1)(0{,}505+o(1))\ge (0{,}2425-o(1))m_q .
$$
Si $q=n$ todas las filas son unitarias y en el lema A se usa $1$ en lugar de $m_q+1$. Queda $n/2<q<n$. Entonces existe al menos una fila con dos términos y esa fila está totalmente libre con probabilidad $1/4+o(1)$ por el producto del lema B. La probabilidad de que el máximo sea al menos uno es $1-o(1)$ por el mismo lema. Sumando las dos probabilidades se obtiene $\mathbb E\max A_{q,z}\ge5/4-o(1)$. La cota del selector es $1{,}01+o(1)$.

## Control de escala pequeña

Se enumeran las clases de los primos $5,7$ y del otro primo superior en $n=101$ con subfamilia superior $\{23,29\}$. Se calcula la probabilidad conjunta de vacío de cada par de filas distintas tanto por el producto de los tamaños de las uniones de residuos como por enumeración. Se agrupan las decisiones por la información visible, optimizando dentro de cada grupo. La falsación suprime la corrección por coincidencias entre dos filas y debe fallar. Este control no es una simulación del límite.
