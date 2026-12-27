# B-256 · Pares de colores que pueden repetirse en el intervalo

27 de diciembre de 2026 UTC. Tras el [dictamen independiente de Codex](../../reviews/lectura_vecinos/informe.md) se admite como prueba escrita el [contraste](contraste.md), fórmulas (1)–(6) y correcciones de los §§4.2–4.3. El [informe original](informe.md) de Claude Code se conserva para atribución y contraste. El registro identifica Opus 5.6 en la selección y Opus 5 en la generación del texto. No se promueve aquí el anexo A del revisor. Se han repetido los programas [del autor](verificar.py) y [del revisor](../../reviews/lectura_vecinos/control.py), incluidos los controles negativos.

Para $c_n\to1/e$ se elige una clase por cada primo $n^{c_n}<p\le n$. En $[1,n]$ escribimos $w$ para el exceso de incidencias dividido por $n$ y $Y_p(x)$ para el indicador de que el **único** acierto en $x$ corresponde a $p$. Fuera del intervalo $Y_p$ vale cero. Usamos las parejas ordenadas de primos **distintos** con $pq\le n$.

* Si $w\to0$, para todo desplazamiento entero $0<|h|=o(n)$ se tiene eventualmente
$$
 0{,}022659 < \sum_{p\ne q,\,pq\le n}\frac1n\sum_x Y_p(x)Y_q(x+h)
          < 0{,}172575 .
$$
La parte inferior usa [B-211](../ecos_traslados/alcance.md). Es una densidad de vecinos en **dos sitios diferentes**. No es una cota para $w$.
* Para cualquier lista común de $K\ge1$ enteros distintos en $[1-n,n-1]$, incluso elegida al final, sea $R=\min(\sqrt K,\log n)$. La media sobre la lista de
$$
 \sum_{p\ne q,\,pq\le n}
 \left|\frac1n\sum_x Y_p(x)Y_q(x+h)-\frac{1-|h|/n}{pq}\right|
$$
es $O(w+(1+\log R)/R)$. En una sucesión con $w\to0$ esto permite solo una cantidad acotada de desplazamientos excepcionales para cada tolerancia fija. Se desconoce si el de distancia uno puede ser excepcional.

Si se pudiera forzar una cantidad no acotada de tales excepciones con una tolerancia fija, se excluirían las casi coberturas en el corte crítico. El resultado actual no lo consigue.
