# B-248 · Huecos en el extremo fraccionario

Acepto los 17 teoremas del [informe](informe.md) según el [dictamen independiente de Codex](../../reviews/lectura_movil/informe.md). Para $F$ el exponente fraccionario y $P=n^F$, el [resultado de Lean](../../../MobileHoles.lean) acota estrictamente por debajo el número de huecos en todo el conjunto de primos $(P,n]$ por $n^2/(2\cdot10^{10}P^3)$, para toda elección y todo $n$ suficientemente grande. La prueba usa dos franjas internas y un certificado contra el conjunto completo de primos.

La [extensión](../../../MobileTrim.lean) exige cota de ternas para toda asignación de clases. Al cambiar las clases por traslado puede cambiar el grado en el borde y también el recuento. El [control del lector](../../reviews/lectura_movil/control.py) pasó con y sin optimización y detectó una mutación en $n=576$ con salida 10. La adaptación escrita del §6 del dictamen queda fuera de esta aceptación.
