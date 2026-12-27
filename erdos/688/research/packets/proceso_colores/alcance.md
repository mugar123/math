# B-261 · Dónde aparecen las palabras y cuándo se eligen sus desplazamientos

27 de diciembre de 2026 UTC. Tras el [dictamen independiente de Codex](../../reviews/lectura_proceso/informe.md) incorporo (1)–(21) y sus variantes numeradas del [informe de autor](informe.md) **con las precisiones siguientes**. Se repitieron el [control de autor](verificar.py) y el [control independiente](../../reviews/lectura_proceso/control.py) en los cuatro modos de ejecución. La prueba es escrita.

Para $c_n\to1/e$ se toma una clase por primo $n^{c_n}<p\le n$, con solo $o(n)$ huecos y pérdida $w=o(1)$. Un sitio tiene color $p$ si lo cubre solo $p$ en todo el corte. Un centro $x$ sostiene una palabra para $p$ y $k$ si los sitios $x+jkp$ tienen ese color para todas las letras $1\le j\le b$. El centro no es una letra. En (1), $b=6$ y $k$ se toma común a todos los primos de la banda $A$ del autor. Casi todos los pasos del rango de (1) conservan la masa de parejas de $A$ incluso en palabras simultáneas. Serían $o(n)$ centros los que la sostendrían. En (9b) y (10a) hay repetición de palabras en dos centros bajo las condiciones allí dadas.

Las parejas de $\mathcal C$ son ordenadas, de primos distintos con $pq\le n$. Una familia de cuadros incluye desplazamientos $h_{pq}$ elegidos por pareja. Primero se fijan las clases, las listas admisibles de multiplicadores y los cuadros disponibles. Se elige **un multiplicador por primo**. Después se elige el cuadro. Para el peor error en ese orden, máximo, mínimo y máximo, vale (10c) incluso sin pérdida pequeña. Con todos los pesos uno, $w=o(1)$, $b$ fijo o con el crecimiento admitido en §4 y $\log|\mathcal H|\le n^a$, el valor de (10d) es
$$
 2\int_{1/e}^{\max(1/e,\min(a,1/2))}
                 \log((1-t)/t)\,\frac{dt}t+o(1).
$$
El exponente $a$ mide el número de cuadros. La aparición de $1/e$ en esta fórmula proviene del corte que se había supuesto. Cambiar el orden de las elecciones altera el resultado. En la variante $c_n\to c\in(1/3,1/2)$ de §4.2 se puede usar un acompañante de una banda interior de $(c,1/2)$ cuando proceda, o prescindir de etiquetas sin pareja en el juego, como detalla el §4 de la revisión.

En (14) solo se cuentan parejas de $\mathcal C$, con la posibilidad de agregar la diagonal. La frase de la línea 402 sobre $pq>n$ se refiere únicamente a la reparación de los excesos en §6.1. La extensión de (14) a esos productos sería falsa por integralidad. El modelo de contraste no respeta una clase global por primo. Falta impedir que las palabras simultáneas se concentren en centros de multiplicidad creciente.
