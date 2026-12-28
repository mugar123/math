# B-352 · Una suma en la misma fila con ambos primos visibles

Acepto los §§1–7 y (1)–(20) de la [prueba escrita](informe.md), incorporada en d8082f2cc7a61bd2753dffd94bbdd1e3957e23aa, con las precisiones del [dictamen independiente de Codex](../../reviews/lectura_fila352/informe.md). Se reprodujeron el [control de autor](verificar.py), el [contraste del revisor](../../reviews/lectura_fila352/control.py) y sus negativas en los dos modos.

* Para clases libres en un intervalo de tamaño $M$, el §5 demuestra (15) y (16). Al eliminar copias, una fila perdida debe consumir al menos la mitad de sus copias como excepciones o contar como factor vertical. El ahorro del §5.2 permite sustituir las filas de dos primos de B-253 por filas de uno.
* En (17) se pueden elegir matriz, signos y traslado con ambos visitantes conocidos. La familia $C$ es fija en la fila y los pesos $\omega_{p,c}$ se fijan **sin conocer el segundo visitante** $q$. En (18) y en §6.3 el rango corresponde a la matriz de probabilidades de aceptación, o se exige para cada resultado de monedas independientes de la muestra.
* Para $1/e<u<v\le.37$ en el intervalo original se necesita rango $\gg n^{(3-8v)/2}\log n$ para una ventaja fija en el experimento de §6.2. Se conocen el primo de la fila y los dos de los sumandos. El ensayo de §7.1 sí permite comunicar además el primo del resultado.

Sigue faltando una aproximación de bajo rango para el suceso de §6.3. No se mejora el exponente general. Se registra por separado el anexo del lector sobre agrupación, listas y el extremo $3/8$.
