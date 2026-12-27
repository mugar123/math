# Revisión de la capacidad desde un sexto

Dictamen favorable de coste.md y coste.py. El peso de la demanda es una cota inferior válida. Los lisos divisibles por cada divisor fijo de seis se cuentan reescalando exactamente y luego se aplica la misma asintótica de Dickman que en parejas.md. Los primos móviles no pueden dividir esos lisos. La demanda de distancias $\pm kp$ cuenta puntos distintos, pues $p,q>n/6>2$ para $n$ grande, y ninguno queda atendido por los primos fijos. La asimetría del intervalo original solo afecta al borde. El argumento de paridad también es válido.

En la capacidad de un primo, multiplicar los residuos por el inverso de $p$ módulo seis conserva sus máximos comunes divisores con seis, incluso para distancias negativas. Se puede maximizar la fase de residuos con independencia del origen real. El trapecio es superior por convexidad en los tramos abiertos, pues durante ellos es fijo el conjunto de anclajes admisibles y sus funciones son afines. Los extremos del tramo pueden tratarse con la longitud máxima interior. Una cadena con $K+1$ posiciones en la frontera debe perder al menos un extremo al reducirse a una subcadena de longitud a lo sumo $K$. Quitar el más barato da una cota válida aun cuando se pierda el anclaje inicial. Los valores aislados no alteran la aplicación del teorema de los números primos.

Ejecuté el verificador original y [otro cálculo entero independiente](coste_check.py). Para cada extremo de tramo este segundo cálculo enumera directamente todos los posibles inicios en malla de paso $1/60$ en unidades del certificado, y todas las longitudes hasta $K$. Todo anclaje está en esa malla porque su denominador divide a uno de $1,2,3,4,5$. No precisa extender ni quitar extremos. Los enteros de las sumas sobre posiciones caben holgadamente en int64 por la comprobación inicial de magnitudes. Las fracciones finales son idénticas.

| Malla | Cota |
|---:|---:|
|60|4104685807/3600000240|
|120|410163081/360000016|
|180|1230338104/1079999993|

Las dos últimas mallas certifican estrictamente $\kappa<1.14$. La primera, por sí sola, no lo hace.
