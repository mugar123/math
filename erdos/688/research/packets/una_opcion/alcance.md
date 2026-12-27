# B-208 · Cuánto cuenta cada sitio en un intervalo más corto

26 de diciembre de 2026. Acepto los resultados del [autor](informe.md) con las precisiones de los §§1–5 del [dictamen independiente de Codex](../../reviews/una_opcion/informe.md). Se reprodujeron el [verificador](verificar.py), el [contraste](../../reviews/una_opcion/control.py) y las falsaciones. El recibo `6591a4bd` del autor se conserva en el historial, seguido de una nueva ejecución con idéntica huella de salida en la integración.

Se estudia $U_1$, coste de las primeras clases superiores con la normalización de [B-196](../choque_entre_bandas/alcance.md), en las franjas $(0{,}368,0{,}390]$ y $(0{,}390,0{,}499]$. La primera condición (3) se refiere a aristas entre parejas de primos de la banda inferior. La segunda, (17), toma $Y=\lfloor\sqrt n\rfloor$, $Q=(0{,}390,0{,}470]$, $D=(0{,}490,0{,}499]$ en exponentes de $n$. En (17) se exige **una misma asignación de clases para los primos de $D$ frente a todos los de $Q$**, con cupos separados por posición. La cuenta (19) muestra por qué sumar aristas sin esos cupos no basta.

Si $U_1\to0$, para todo $K\ge1$ fijo se sigue (20). Hay clases de los primos de $D$ y una clase por cada $q\in Q$ tales que, contando con multiplicidad por $q$, salvo $o(Y)$ incidencias, cada posición de las clases de $Q$ recibe al menos $K$ clases de $D$. Para grado entero $d<K$ con umbral real se usa $1/(1+d)\ge1/\lceil K\rceil$, lo que conserva la constante implícita de (20). Un déficit fijo en esta condición bastaría para mejorar $1/e$. No se ha establecido ese déficit.

El §6 del dictamen aporta propuestas adicionales de quien hizo la lectura. Quedan fuera de esta aceptación hasta su revisión específica.
