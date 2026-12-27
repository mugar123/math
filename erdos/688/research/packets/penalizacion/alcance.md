# B-197 · Penalización por número de aciertos

26 de diciembre de 2026. Acepto los §§2–6 de la [prueba escrita](informe.md) con las precisiones siguientes. Quedan registrados el [dictamen independiente de Opus](../../reviews/penalizacion/dictamen.md), las [huellas cotejadas](../../reviews/penalizacion/dictamen.sha256) y el [registro](../../reviews/penalizacion/registro.json). La petición a Claude Code especificó Opus 5.6. Su registro también nombra 5.5 y 5. El único cambio de presentación del dictamen es un espacio entre dos factores en §5 para evitar que la fórmula se interprete como enlace. El [control exacto](verificar.py) comprueba casos finitos, el certificado del §7 y dos ejecuciones a escala pequeña. La prueba general se apoya en el cálculo de las desigualdades y en concentración.

## Resultado aceptado

En una franja fija de primos entre $n^u$ y $n^v$, con $1/3<u<v\le1/2$, se pueden construir perfiles a partir de dos listas. El entrenamiento usa toda la franja. Si $w_*$ es la menor pérdida libre normalizada, y $R_n$ la menor entre las salidas, se obtiene
$$
w_*\le R_n\le \frac{39}{25}w_*+o(1).
$$
El logaritmo del número de palabras es $O(n^{(3v-1)/2}\log^{10} n)$. El tiempo es polinómico en $n$ por palabra con los datos del §4. La enumeración completa puede tener coste exponencial.

* La palabra buena existe para cada perfil oculto por separado. Sus dos anclas son clases de ese perfil. El suceso (6) exige simultaneidad sobre los pares $(q,z)$, con $\sum_{q\in P}q\le n$. Una columna se indexa por un primo de la segunda lista de posibilidades, a lo sumo $|P|$ opciones. Por consulta se unen esos sucesos y dos más. Así el recuento no depende de la longitud de las listas.
* En el estado se eligen las clases de distintos primos de forma independiente. La derivada de la penalización usa precisamente esa ley producto. La desigualdad puntual admite todos los grados y la comparación necesita solo la monotonía de la derivada de $\phi$.
* El redondeo se realiza por esperanzas condicionadas. Tanto el perfil final como las elecciones intermedias se calculan sin conocer las clases ocultas.

## Qué quedaría por demostrar

En $(0{,}36,0{,}48]$ bastaría $\liminf R_n\ge0{,}033776$ para bajar estrictamente de $0{,}36$. Una cota sobre el mínimo de todas las palabras exige controlar también las salidas excepcionales. La media de clases independientes no prueba esa cota. El criterio es suficiente. Si $\liminf w_*=\log(25/9)-1$, la desigualdad superior ya impediría alcanzar ese umbral en el límite inferior. No afirmamos la implicación recíproca ni una separación lógica estricta entre los problemas. En el §8 del dictamen se subestima por un factor logarítmico el logaritmo del número de perfiles libres. Por el teorema de los números primos $\log\prod_{p\in P}p\sim n^v$, como consta en el §6 del informe.

La tabla del §7 limita una forma concreta de desigualdad local. No da el óptimo entre progresiones. Los dos ensayos del §10 del revisor se conservan como propuestas y el refinamiento por momentos se estudia en una ficha separada. El núcleo formal de B-194 usa un potencial distinto. La formalización específica de este argumento se tramita por separado en B-198.
