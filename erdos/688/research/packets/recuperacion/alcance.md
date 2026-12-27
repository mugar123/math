# B-190 · De dos muestras a una elección calculable

26 de diciembre de 2026. Acepto el [argumento escrito](informe.md) con las precisiones del [dictamen independiente](../../reviews/puntuacion/informe.md) en sus §§1–5. Se comprobaron las huellas, la [prueba de autor](verificar.py), su recibo y el [control independiente](../../reviews/puntuacion/control.py), incluidos los modos optimizado y de fallo provocado. El segundo control recorre 46.189 perfiles pequeños. Los cálculos finitos comprueban identidades y distinguen formulaciones. La conclusión asintótica usa la demostración escrita.

## Condiciones imprescindibles

* En (4) se muestrean los primos del tramo de entrada $A$ con probabilidad $1/(tp)$, donde $t$ es su masa recíproca. En el control, cambiar a la distribución uniforme altera ya la media de $F$.
* Cuando las clases de las dos anclas son las del perfil $D_A$ del que se ha extraído la palabra, las dos aciertan sobre el soporte de la consulta. Si solo se exige (4), pedimos cocientes finitos. En los puntos de masa positiva el grado es entonces positivo. Basta $D_A-X_p^D-X_h^D\ge D_A-2$. El ejemplo con $n=512$ del §3 del dictamen muestra por qué se usa esta desigualdad en la interpretación amplia.
* Las consultas por clase son simultáneas. El estado final se compara con todas las elecciones. En la aceleración la derivada se evalúa en la misma dirección a lo largo del segmento.
* Para la cota de tiempo, los conjuntos de primos se dan o se pueden calcular en tiempo polinómico en $n$, y la precisión obedece a las condiciones del dictamen. El tiempo es polinómico **por palabra**. La familia entera puede ser exponencial en una potencia de $n$.

## Consecuencia

En una franja fija $(u,v]$ con $1/e<u<v<1/2$, si se entrena en toda ella basta considerar un perfil devuelto por palabra para alcanzar una pérdida normalizada $\le5w_*+o(1)$, donde $w_*$ es el mínimo libre. Cuando se entrena hasta un exponente fijo $a\in(u,v)$, la positividad del límite inferior de las puntuaciones mínimas de (10) equivale a la de $w_*$. Se calcula cada mínimo por separado en cada primo. El logaritmo del número de palabras es a lo sumo $n^{(3a-1)/2+o(1)}$. Las listas de (14)–(16) se pueden obtener a partir de las palabras.

En el prefijo de extremo $n^u(\log n)^k$ con $k\ge1$ fijo se mantiene el factor variable $12r-5$ con $r=s/t$. Esto da la implicación condicional de segundo orden de (19). Sigue pendiente una cota positiva uniforme para la puntuación mínima. Ni el factor cinco ni (19) prueban $0{,}36$.

El §6 del dictamen propone una mejora independiente de los errores por subfamilia. Se contrasta por separado con la formalización B-194.
