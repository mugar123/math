# B-185 · Orden y segmentos del primer acierto

26 de diciembre de 2026. Acepto como argumento escrito el [informe de B-185](informe.md) bajo las hipótesis y las delimitaciones de §§1–6 del [dictamen independiente](../../reviews/segmentos/informe.md). Se cotejaron las huellas, la [comprobación de autor](verificar.py), su recibo y el [control independiente](../../reviews/segmentos/control.py) en modos normal, optimizado y adversario. La validación no incluye una formalización en Lean.

En cada banda interior fija $(n^a,n^b]$ de los primos superiores a la raíz, cada clase tiene probabilidad condicional de oferta $\le o(1)n/p^2$ con error determinista uniforme. Las familias se eligen **tras** la revelación. Sean $Y_0$ los huecos de los primos bajos, $C$ el conjunto de primos altos cuyas clases proceden de las ofertas, $B$ el resto de los altos usados libremente, $T=\sum_{p\in C}1/p$, $r(q)=\sum_{p\in C,\ p\le q}1/p$ y $b_q=|Y_0\cap X_q|/n$. El número final de huecos cumple, uniformemente en probabilidad,
$$
 \frac hn\ge e^{-T}\frac{|Y_0|}{n}-
 \sum_{q\in B} b_q\frac{e^{-T+r(q)}}{1+r(q)}-o_{\mathbb P}(1).
$$
El orden usado en el peso es el de los tamaños de los primos. El de revelación puede ser cualquier orden prefijado. La fórmula da una ganancia si precede a muchas ofertas una masa positiva de primos libres. Con todos los primos del corte $0{,}36$, con probabilidad tendente a uno, las elecciones con $h\le n/50000$ y $T\ge0{,}02182$ deben cumplir $\sum_{p\in C,\ p>n^{3/4}}1/p<0{,}0012$. El umbral para $T$ depende del [modelo de ofertas](../primer_acierto/alcance.md), que no admite ofrecer todas las clases sistemáticamente.

Se aceptan (7)–(9) con el recorte y las hipótesis del informe. Alcanzar el factor exponencial completo requiere el término de error adicional controlado. Las condiciones (17)–(18) se deducen bajo igualdad asintótica en banda fija. En (19)–(20) se mantiene el conjunto común de etiquetas y el límite de segmentos. Los contraejemplos de §6 del dictamen explican ambas condiciones. La cifra $0{,}0011533$ y la combinación del orden y la variación de §§7–8 del dictamen quedan pendientes de una segunda lectura.
