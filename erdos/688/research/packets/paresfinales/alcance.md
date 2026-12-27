# B-222 · Parejas en cualquier reparto de testigos

Se acepta la [demostración escrita](informe.md) con el alcance del [dictamen independiente de Codex](../../reviews/lectura_pares/informe.md). Para el corte $n^{1/e}$ y todas las elecciones enteras, antes de usar los primos mayores que $n/2$ quedan más de $0{,}53728n/\log n$ huecos, para $n$ suficientemente grande. Es una mejora del recuento en esa etapa. La cota del exponente con todos los primos permanece igual.

Si el número de huecos después de usar todos los primos es $o(n/\log n)$, cualquier reparto de los huecos cubiertos de la etapa anterior entre sus testigos superiores debe contener, simultáneamente y a partir de cierto índice,

* más de $0{,}03728 n/\log n$ parejas con diferencia prima en $(n/2,0{,}92n]$,
* más de $0{,}00357 n/\log n$ parejas con diferencia prima en $(n/2,0{,}75n]$.

Son parejas de puntos disjuntas, sin repetir diferencias. Se cuentan fibras dobles del **mismo** reparto. Las dos cuotas se pueden solapar, con las precisiones de localización por peso de cada perfil en §1. El primer umbral obliga a usar así más del 8,87 % de los primos de la primera banda y más del 7,45 % de todos los primos superiores a $n/2$. El segundo obliga a más del 1,42 % en la segunda. Los excesos ponderados, los huecos finales y el desperdicio tienen los signos indicados en (2) y (3).

Dos [cálculos](verificar.py) [racionales](../../reviews/lectura_pares/control.py) acotan los márgenes de los perfiles por separado. La segunda comprobación cubre también los 18 183 repartos para $n=13$ de la prueba discreta. La parte de análisis es una demostración en papel. No se presupone que los huecos de las clases inferiores sean incapaces de admitir ambas cuotas ni que este argumento produzca una pérdida de orden $n$.
