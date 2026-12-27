# Timoféev · Cotejo de la fuente primaria para C-25, C-28 y C-29

26 de diciembre de 2026. Se han contrastado las páginas impresas de los dos PDF servidos por Math-Net.Ru, y no solo el texto reconocido automáticamente.

* [N. M. Timofeev, Izvestiya Akademii Nauk SSSR, Seriya Matematicheskaya 51:2 (1987), pp. 341–362](https://www.mathnet.ru/rus/im1297). El PDF del original tiene 22 páginas y SHA-256 `ac7b82a6224b78165719199d8b5b178bc5ab5efd2b943bfdf2275edf91727f31`.
* [Traducción inglesa, Math. USSR-Izv. 30 (1988), pp. 315 y siguientes](https://www.mathnet.ru/eng/im1297), [DOI](https://doi.org/10.1070/IM1988v030n02ABEH001013). SHA-256 `179276b9cb867593308339c2f5f23390965bc60297e755281376f4238b0e4ce9`.
* [J. Thorner, versión 6, p. 2, (1.4)](https://arxiv.org/abs/1405.5486v6) es la cita intermedia que usaron los autores y el revisor de [RC28](../reviews/mezclaalta/informe.md).

## 1. Corolario del teorema 1

La definición de $\delta(Q,x,y)$ de la p. 341 del original toma la suma en $d\le Q$ de los máximos sobre $(a,d)=1$, $x/2\le N\le x$ y $h\le y$ del error absoluto
$$
 \sum_{N<m\le N+h,\ m\equiv a\bmod d}\Lambda(m)-\frac{h}{\varphi(d)}.
$$
La última letra del máximo en la p. 316 inglesa parece una $q$. La p. 341 rusa, el resumen de la p. 315 inglesa y la prueba de la p. 318 inglesa dan $h\le y$. Se toma esa condición.

Para $D>0$ fijo y $y\le x$, el corolario de la p. 344 rusa y la p. 318 inglesa da $\delta(Q,x,y)\ll y(\log x)^{-D}$ en los regímenes siguientes.

| Condición | Valor de $Q$ |
|---|---|
| $y\ge x^{3/5}(\log x)^{2(D+64)+1}$ | $y x^{-1/2}(\log x)^{-D-64}$ |
| $y=x^\alpha$ con $\alpha>7/12$ fijo | $y x^{-11/20-\epsilon}$, $\epsilon>0$ fijo |

El corolario permite dependencia en $\alpha$ en el segundo régimen. Para no pedir ninguna uniformidad adicional fijamos un exponente $\delta_0$ de una de las franjas de [C‑28, §2](../packets/ordenexterior/informe.md) o de [C‑25](../packets/extaltura/informe.md). Escribimos $\alpha=1-\delta_0$, $\theta<c-\delta_0$, con $c=1/2$ si $\delta_0<2/5$ y $c=9/20$ si $2/5\le\delta_0<5/12$. También cabe rebajar $c$ a $9/20$ en el primer caso. Para $y=X^\alpha$ los dos valores de $Q$ cubren $X^\theta$ en su respectivo régimen, tomando en el segundo $0<\epsilon<c-\delta_0-\theta$.

Para un intervalo $(x,x+Y]$ con $x^\alpha\le Y\le x$, se empieza en $X=x$ y se toma sucesivamente el trozo de longitud $X^\alpha$ o el resto si es menor. Después se sustituye $X$ por el extremo derecho. Cada vez se usa $N=X$, $h\le X^\alpha$ y $x^\theta\le X^\theta$. Las longitudes de referencia suman a lo sumo $Y+(2x)^\alpha\le 3Y$. La desigualdad triangular da la misma cota para el intervalo total con constante aumentada. Esto prueba lo necesario para ambas propuestas con los parámetros fijos de sus subdivisiones. Si los extremos se toman enteros se redondean hacia abajo y se usa una unidad de holgura en las longitudes. El error de los extremos en la suma ponderada es despreciable porque el nivel de módulos tiene exponente estrictamente menor que $\alpha$.

## 2. Teorema 2 y su lectura

El resultado más allá del corolario usa el teorema 2 de las pp. 344–345 del original y 318–319 de la traducción. Para $f=\Lambda$, el módulo se separa como $d_0d_1$, con todos los factores primos de $d_0$ menores que $z$ y los de $d_1$ mayores o iguales a $z$. Se permite 1 en ambos grupos. El término de referencia es **la cuenta efectiva en la progresión módulo $d_0$** restringida por coprimalidad con $d_1$ y dividida por $\varphi(d_1)$. No se reemplaza esa cuenta por una predicción de densidad.

Hay una errata relevante. En la definición de $\Delta$ ambos textos imprimen un máximo en $y\le x$ mientras la expresión contiene $h$ sin cuantificar y el lado derecho depende del propio $y$. En la p. 345 original, al comenzar la prueba del lema 1, se especifican $x/2\le N\le x$, $y\le x$ y $h\le y$. Se emplea el teorema solo con esa lectura y de hecho con $h=y$ y $N=x$. La segunda estimación de las pp. 344 y 319 es
$$
 \Delta(Q,x,y,z,\Lambda)\ll Qx^{11/20+\epsilon}
      +(\log x)^{B(\Lambda)}y/z+y(\log x)^{-D},
 \quad y\ge x^{11/20}(\log x)^{2(D+64)}.
$$
Se usan márgenes estrictos en la potencia de $x$. El primer resultado de esta nota no depende de la lectura de $\Delta$. El cotejo cubre los enunciados y estas aplicaciones. No se ha reconstruido la demostración de las estimaciones originales.

