# Ejemplos finitos para la hipótesis del octavo

[Informe de la segunda ronda](../../../../RONDA_02.md) · [Definición formal de la unión](../../../../FixedUnion.lean) · [Caso de 64 en Lean](../../../../FixedExample.lean)

En el intervalo de enteros $[1,L]$ se elige una clase módulo $q$ por cada primo $L^{3/4}<q\le L^{99/100}$. Llamamos $V_L$ a la unión de las clases. En los cuatro ensayos grandes, $|V_L|<L/8$. El mayor muestra que si la desigualdad contraria es cierta para todo $L$ a partir de un umbral, **ese umbral debe superar 16.777.216**. Una sucesión de solo cuatro tamaños no permite extrapolar el resultado a longitudes arbitrariamente grandes.

| Longitud $L$ | Primos | Incidencias | Enteros de la unión | Porcentaje | $L/8$ |
|---:|---:|---:|---:|---:|---:|
| [65.536](residuos-16.txt.xz) | 5.369 | 15.716 | 4.586 | 6,997681 % | 8.192 |
| [1.048.576](residuos-20.txt.xz) | 68.713 | 260.270 | 79.053 | 7,539082 % | 131.072 |
| [4.194.304](residuos-22.txt.xz) | 247.856 | 1.054.452 | 309.245 | 7,372975 % | 524.288 |
| [16.777.216](residuos-24.txt.xz) | 899.555 | 4.257.663 | 1.268.048 | 7,558155 % | 2.097.152 |

Para $L=64$ bastan cinco enteros. Los residuos de la búsqueda son los siguientes.

| $q$ | 23 | 29 | 31 | 37 | 41 | 43 | 47 | 53 | 59 | 61 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $b_q$ | 19 | 13 | 11 | 28 | 28 | 28 | 19 | 13 | 11 | 11 |

Por ejemplo, la clase de 23 toca 19 y 42, la de 29 toca 13 y 42 y la de 31 toca 11 y 42. Las demás no añaden ningún punto salvo 28. Lean certifica la inclusión en $\{11,13,19,28,42\}$ y la violación de la cota finita.

## Cómo se buscan los residuos

El [generador](generar.cpp) recorre los primos en orden creciente. En cada paso elige la clase que añada menos puntos a la unión acumulada. En caso de empate, prefiere la de menor longitud y, entre ellas, la de menor representante en $[1,q]$. Acumula los recuentos de 64 candidatos a la vez con operaciones de bits. Es una búsqueda voraz determinista. No garantiza el mínimo de la unión.

## Cómo se comprueban

En cada archivo `residuos-k.txt.xz` se codifica $L=2^k$. Tras descomprimirlo se obtiene un entero decimal por línea, el representante en $[0,q-1]$, en el mismo orden creciente de los primos de la franja. Un cero representa la clase que comienza en $q$.

[verificar.py](verificar.py) calcula los dos cortes con potencias enteras. Obtiene los primos mediante una criba independiente y exige que haya exactamente un residuo válido por primo. Recorre directamente las posiciones de cada clase, marca los enteros cubiertos y comprueba los números de la tabla y la desigualdad estricta. Solo requiere la biblioteca estándar de Python 3.10 o posterior. El script general del proyecto llama a este programa.

Para comprobar únicamente estos certificados desde esta carpeta se usa `python3 verificar.py`. Para volver a buscar los residuos, el programa opcional [reproducir.py](reproducir.py) usa G++ con C++17 y compara la salida con los certificados guardados, línea por línea. Se puede seleccionar un tamaño con `python3 reproducir.py 20`. El caso de exponente 24 puede tardar varios minutos.

## Alcance

Los cuatro ejemplos usan progresiones reales con el paso exacto de cada primo. En cambio, la [construcción con planos afines](../modelos/barrera.md) conserva solo propiedades parciales de esas progresiones. Una violación local de la desigualdad del octavo tampoco implica que las clases de muchas filas puedan proceder de una misma elección global de residuos, ni que se pueda cubrir el intervalo del problema de Erdős.
