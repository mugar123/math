# Ideas exploratorias sobre 711

Para el modelo más fuerte de progresiones arbitrarias, escribir S_d = b_d + [0,L) d en un intervalo de tamaño n^{O(1)}, m diferencias ≤ n y U su unión de tamaño ≤m. Si se fija d, los residuos U mod d pierden o(log n) de entropía en promedio, pues cada diferencia no nula tiene n^{o(1)} divisores. Chen–Korsky controlan los caminos d,u,e,w de longitud tres del grafo de incidencia. El punto medio x entre u y w está en U para índices de igual paridad y 2x ≡ w + b_d mod d. Prolongar el camino con w,f,z da z ≡ b_d + je + kf mod d. El punto w no tiene por qué trasladarse en paralelo a z. No está justificada la existencia de las esquinas de un paralelogramo.

Construcciones. La elección b_d = d² mod Q para un primorial impar Q comprime cada corte j un factor cercano a 2^{ω(Q)}. La cantidad de valores posibles de b_d+jd por corte también contiene un factor j por la longitud del rango. Los cortes deben sumarse. La raíz cuadrada del factor de compresión es el límite del conteo directo. Haber comprimido todos los cortes individualmente no justifica dar por comprimida la unión en igual proporción.

Codificar un entero en una tupla de dígitos base p preserva la dirección como conjunto, pero no transporta las progresiones a rectas de F_p^r debido a los acarreos. El teorema de Dvir para cuerpos finitos por sí solo no resuelve este problema.

## 12.45 UTC. Parámetros con pocos dígitos

Si t es una suma de h potencias de B, el vector de dígitos base B de b+td se obtiene sumando el de b y h traslados del de d. Para reconstruir la suma vectorial módulo B desde el entero basta conocer a lo sumo (h+1)^r vectores de acarreo, para r dígitos. La pérdida de entropía relativa es pequeña para B grande comparado con h. Un solo traslado no basta en el modelo lineal cíclico. Con R la inversión de los índices y S el desplazamiento cíclico, R S^j es una involución y S^j−R tiene un núcleo de dimensión al menos r/2. Estudiar polinomios esparsos P(S) en lugar de traslaciones. El problema es que el parámetro escalar de la recta varía en todos los dígitos.
