# B-140 · Alcance de la uniformidad de tipo I

26 de diciembre de 2026. La [revisión independiente](../../reviews/tipouno/informe.md) del [argumento escrito](informe.md) terminó sin objeciones bajo los resultados citados de [Teräväinen, arXiv:2610.03707v2](https://arxiv.org/abs/2610.03707v2). Se cotejaron 11 archivos y la salida del control. La afirmación no está formalizada en Lean.

El resultado da cualquier ahorro logarítmico fijo en la norma de Gowers normalizada de orden fijo $s\ge2$ de $f-\sum_d c_d/d$, donde $f(m)=\sum_{d\mid m} c_d$ está acotada en el intervalo de trabajo. Se requiere $|c_d|\le1$, soporte $d\le N^{1-\delta}$ y todos los primos de cada $d$ en el soporte mayores que $N^\delta$, con $\delta>0$ fija. El intervalo está dentro de $[1,CN]$ y tiene longitud al menos $cN$ para constantes fijas $C,c>0$.

## Dependencia de textos externos

Se usa también una conclusión **intermedia** de la prueba de 3.13 de Teräväinen, obtenida allí mediante el teorema 4 de Leng. La lista de caracteres y el control del núcleo se necesitan antes de la factorización. La restricción geométrica utiliza el razonamiento en torno a (7.13). La revisión cotejó los enunciados empleados, sin reprobar los resultados internos ni cotejar cada fuente de las que dependen. En la aplicación de cobertura existe una [alternativa de carácter cualitativo](../concatenar/informe.md) que requiere multiplicatividad y está sujeta a evaluación separada.

## Detalles de lectura

La notación $Z$ absorbe potencias fijas y constantes. En el caso base se toma $N$ suficientemente grande para que $Y/Z\ge2$. En el toro la sustitución de $Z/L_d^j$ por una cota $Z'/Y^j$ está permitida por $L_d\ge Y/Z$. Al extraer la progresión de múltiplos de $d$ de una de paso $q$, el paso de los cocientes es $q/\gcd(q,d)$.

