# B-364 · Cocientes de menores centrales para una franja de primos

Se aceptan como prueba escrita los §§1–8 y (1)–(29), con las fórmulas intercaladas, del [informe de autor](informe.md), según la [revisión independiente](../../reviews/lectura_menores364/informe.md). Esto incluye la segunda lectura de (R1)–(R3) del [anexo A de la revisión de B-360](../../reviews/lectura_paridad360/informe.md). El §9 de B-364 contiene ensayos y una propuesta abierta. Los programas [de autor](verificar.py) y [de lector](../../reviews/lectura_menores364/control.py) controlan ejemplos, signos y extremos.

Sea $A\subseteq[1,M]$ un conjunto de nodos con saltos impares. Para los menores positivos de B-360 (47), con $Q_j=H_{j-1}/H_j$, se separa la contribución de los divisores de la matriz de las cancelaciones en los menores principales. La separación admite empates entre clases máximas. Sin la ampliación de nodos pueden producirse cancelaciones en el propio cociente.

Para $T=\lceil M^{9/50}\rceil$ y $T\le|A|=o(M)$ basta una sola ampliación alternante con $O(M^{49/50})$ nodos adicionales. Para cada primo entre $M^{7/12}$ y $M^{59/100}$, extremo inferior excluido, con clase completa en $A$, salvo el coste excepcional de (15), se obtiene (2) simultáneamente para $1\le j\le T$. Esto permite trabajar con el máximo común divisor de los numeradores. La cota superior uniforme de (23) queda abierta y (24) es condicional. La construcción del §8 obliga a distinguir los factores de la franja cuando se estudia el denominador de un producto de cocientes.

El siguiente ensayo debe acotar el coste **en la misma franja** con margen fijo en unidades de $M\log M$. No se ha obtenido una mejora incondicional del #688.
