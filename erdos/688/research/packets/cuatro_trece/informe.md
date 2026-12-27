# B-314 · El corte 13 queda excluido incluso en 2477

Orquestador de Codex, lote 193, 27 de diciembre de 2026 UTC. Base b1ad34c9731aa36d0fa0f06efe11fccccede443d, copia con reserva 3e2643c1c41567d1554e0e9eee02b0ace10d3e95, estado 116, prioridad 14 y catálogo 245. Continuación de los [resultados parciales del #688](../../prior_work/parciales-27.md) a petición del usuario.

## 1. Qué demuestra el certificado

Para cualquier entero $2411\le n\le2477$ y cualquier elección de una sola clase de resto por primo $13\le p\le n$, existe un sitio de $[1,n]$ fuera de todas las clases. Basta probar algo más fuerte. Incluso dando **todos los primos de 13 a 2477** la elección no cubre los primeros **2411** enteros. Una elección en el problema más pequeño se completaría con clases arbitrarias para los primos adicionales.

En particular el ejemplo del [dictamen sobre la entrega de Iban Ameztoy](https://erdosproblemaday.com/submission/0wue9a) en 2477 tiene el **corte óptimo 11**. Esa fuente acredita existencia. Aquí hay listas públicas propias del proyecto en B-308, con una comprobación separada que no requiere los datos privados del dictamen. Al añadir la exclusión B-313 hasta 2410 y las 82 listas de B-308 se obtiene $L(n)=11$ para los 607 enteros entre 1871 y 2477. Estas últimas dos dependencias se deben comprobar por separado.

## 2. El argumento de los cuatro primos

Con los tres primeros primos en la clase del centro de 2477 existe un testigo fraccionario para los restantes, según B-313. La posibilidad de repartir un primo entre varias clases impide un certificado lineal de pesos ordinario en ese caso. Se ensaya fijar además **una sola clase del 23**.

Sea $F=(13,17,19,23)$ y $R$ la lista de primos de 29 a 2477. La elección de las cuatro primeras clases equivale a elegir una fase módulo

$$
S=13\cdot17\cdot19\cdot23=96577.
$$

Es el teorema chino de los restos. Para una fila $(a,w,C)$, escribamos $m$ para el número de componentes de $w$. El [control](verificar.py) comprueba las condiciones siguientes.

1. $0\le a<S$ y $23\le m\le2411$. Los $w_x$ son enteros no negativos para $1\le x\le m$. Se anulan en todos los sitios $x\equiv a\bmod f$ para al menos un $f\in F$.
2. Para todo $p\in R$, $C_p$ es una cota superior para $\sum_{x\equiv i\bmod p} w_x$ para cada clase $i$ de $[1,m]$.
3. El margen $\sum_x w_x-\sum_p C_p$ es estrictamente positivo. El menor margen entero de las 447 filas es 1.

Supóngase que la fase de una elección es $a+t\bmod S$ para $0\le t\le2411-m$. En la ventana $x\mapsto x+t$ los cuatro primeros primos solo cubren peso cero. Los demás cubren en total un peso a lo sumo $\sum_p C_p$ porque la traslación actúa por una permutación en las clases de cada módulo. Por tanto no cubren la ventana. Si la fase es $t+m+1-a\bmod S$ se tiene la misma contradicción para la reflexión $x\mapsto t+m+1-x$.

Las 447 filas tienen longitudes entre 2273 y 2358. Para cada fila el verificador marca **todas** las fases de esas dos formas, sin suponer que la elección sea simétrica. La unión contiene los 96 577 residuos, y por ello cubre todo el espacio de elecciones de las cuatro primeras clases. La suma de los pesos de la ventana ya no admite cobertura para ninguna de las posibles clases de los primos restantes. El argumento adapta los árboles de Balsa y Beltran. Se atribuye el método en la [lectura de las fuentes](../../prior_work/parciales-27.md).

Para el exponente original, una cobertura con corte inclusivo 11 queda disponible siempre que $n^c<11$. Si $n^c\ge11$, los primos utilizables empiezan en 13 o más arriba y la imposibilidad anterior se aplica. De ahí el supremo $\log 11/\log n$ y el fallo de la cobertura en el propio extremo cuando consta el testigo del 11.

## 3. Reproducción

Los [datos](datos.json.xz) contienen una lista de cinco componentes, con el corte 13, los extremos 2411 y 2477, el último primo del prefijo 23 y las 447 filas. Su SHA-256 es 1775c8adaec273b4ef3ff92dc146545209c0c1c7d1fa098944d17458963bdbee. Se comprobaron **160 026 máximos** a partir de 1 028 448 pesos. Los modos de comprobación no utilizan código del buscador.

~~~sh
python3 verificar.py --detalle
python3 -O verificar.py --directo --detalle
python3 verificar.py --self-test
bash busqueda/repetir.sh
~~~

El modo directo acumula los pesos de cada clase y coteja el máximo exacto. En el ordinario se pliega la lista en bloques de longitud $p2^j$ en orden descendente hasta llegar a la longitud $p$. Una palabra por cada sitio permite sumar en paralelo. Se comprueba previamente que toda suma parcial cabe en $e-1$ bits, donde $e$ es el ancho de palabra. El plegado no produce acarreos. El bit alto de $2^{e-1}+C_p-s$ vale uno exactamente si la suma $s$ de esa clase es a lo sumo $C_p$. La resta no toma prestado de otra palabra. Se prueban 16 o 32 bits. Ambos métodos dieron el resultado anunciado y la prueba negativa detecta seis alteraciones con código 10.

[repetir.sh](busqueda/repetir.sh) es opcional. [adaptar.py](busqueda/adaptar.py) amplía el dominio de [dual.cpp](../tabla_fija/busqueda/dual.cpp) de B-307. [buscar.py](busqueda/buscar.py) elige una fase, busca precios mediante un gradiente suavizado, los redondea y acorta la ventana si conserva margen positivo. [reunir.py](busqueda/reunir.py) calcula los máximos y empaqueta los datos. El guion crea un directorio temporal y la segunda búsqueda reprodujo el archivo comprimido byte a byte con Python 3.12.14 y g++ 14.2 en una máquina con enteros de 32 bits en orden de bytes de menor a mayor. Otras arquitecturas pueden dar candidatos distintos. El control entero del certificado aportado solo requiere la biblioteca estándar de Python.

**Límites y relevo.** Es una prueba finita apoyada en cálculo de autor, pendiente de revisión independiente. El primer tamaño que admite el 13 sigue sin determinarse. Para encontrarlo convendría empezar con la búsqueda de coberturas del 13 en tamaños mayores y acotar desde abajo con estos cuatro primos. No se ha deducido de este ejemplo una cota para el límite de los exponentes.
