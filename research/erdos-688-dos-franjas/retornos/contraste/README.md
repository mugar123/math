# Qué añaden los registros de Martini

28 de diciembre de 2026 · [Campaña de retornos](../README.md) · [Nicolas Fernando Martini, v0.2.0](https://github.com/rolottr/erdos-688-covering-records/tree/09069eacd6675b970ae32a93d0a8e21119f21a6b) · [Especificación de la prueba](https://github.com/rolottr/erdos-688-covering-records/blob/09069eacd6675b970ae32a93d0a8e21119f21a6b/proof.md)

**Conclusión.** Hay datos que completan el historial finito. Los ejemplos grandes tienen un centro que ya sabemos tratar. La advertencia útil para el problema asintótico está en la diferencia entre contar un cruce y determinar en qué entero ocurre.

## 1. Historial y cotas finitas

$`L(n)`$ es el mayor corte **primo inclusivo** con cobertura, cuando existe. $`N_q`$ es el primer tamaño que admite el corte inclusivo $`q`$. El exponente de Erdős es el supremo $`\log L(n)/\log n`$ porque el extremo inferior en su pregunta es estricto.

- [B-307](../../../../erdos/688/research/packets/tabla_fija/informe.md) ya comprobó los 10 vectores y 11 exclusiones de [la primera versión del conjunto de datos](https://github.com/rolottr/erdos-688-covering-records/tree/9b88516/data). Se habían usado pesos, ramificación y restricción hasta el último primo del intervalo. El argumento de bloques usa también el resto chino.
- Para 13, [B-320](../../../../erdos/688/research/packets/buscar_trece/alcance.md) ya establece $`L(3727)=13`$, anterior en tamaño al testigo de 5250.
- Para 17, [B-323](../../../../erdos/688/research/packets/precios_filas/alcance.md) excluye hasta 3942. Al restringir el testigo de Martini de 9813 hasta su último primo se deduce **$`3943\le N_{17}\le9811`$**.
- Los dos testigos de 37 dan $`L(n)\ge37`$ para $`81973\le n\le82000`$ y $`99991\le n\le100000`$. Por ejemplo $`\varepsilon_{81973}\ge\log(37)/\log(81973)>0.31915`$ por $`37^{20000}>81973^{6383}`$. Son cotas inferiores, sin afirmación de optimalidad, prioridad ni paso al límite.

## 2. Cómo están hechas las diez coberturas de corte alto

El [cotejo propio de los datos](martini.py) halla el primer primo que no pasa por $`b=\lceil n/2\rceil`$. Para todos los primos disponibles hasta $`n/8`$ la clase es la de $`b`$. En la última columna se cuenta el exceso total sobre una incidencia por sitio al incluir todos los primos, con las clases del vector.

| Corte | Tamaño | Centro | Primer primo que se aparta | Exceso |
| --- | ---: | ---: | ---: | ---: |
| 13 | 5250 | 2625 | 877 | 856 |
| 17 | 9813 | 4907 | 1787 | 1524 |
| 17 | 10000 | 5000 | 1801 | 1556 |
| 19 | 16000 | 8000 | 2039 | 2352 |
| 23 | 26250 | 13125 | 3307 | 3743 |
| 23 | 30000 | 15000 | 5407 | 4658 |
| 29 | 40937 | 20469 | 5167 | 5802 |
| 31 | 62000 | 31000 | 11161 | 8948 |
| 37 | 82000 | 41000 | 10259 | 11361 |
| 37 | 100000 | 50000 | 18013 | 15378 |

En ninguno de estos diez extremos hay primos elegibles en las dos franjas $`P,R`$ simultáneamente. Allí $`V=0`$, de modo que no se puede estimar el cociente $`Q/V`$. El cociente se refiere a [la pregunta asintótica de las dos franjas](../../README.md).

### El obstáculo para extrapolar

Conservar la regla del centro hasta $`n/8`$ y pedir $`q\ge n^c`$ para un $`0\lt c\lt1`$ fijo deja al menos $`\delta_c n`$ huecos para todo $`n`$ suficientemente grande, con $`\delta_c>0`$. Incluso sirve cualquier centro entero $`b\in[1,n]`$. Este caso elemental pertenece a la familia de [modelos con centro](../../../../erdos/688/CENTRO_CUARTO.md). En ese enlace el extremo superior es distinto y se estudia también una escala de corte mucho menor.

En el lado más largo del centro hay espacio para distancias de 1 a $`N=\lfloor n/3\rfloor`$. Elegir $`k>1/c`$ entero y $`(1-c)/k\lt\alpha\lt\beta\lt1/k`$. Para cada producto $`t`$ de $`k`$ primos distintos de $`(N^\alpha,N^\beta]`$, tomar $`j t`$ con $`1\le j\le N/t`$. Todos sus factores primos son menores que $`n^c`$ por las desigualdades estrictas. Por Mertens, la suma de $`1/t`$ tiende a $`\log(\beta/\alpha)^k/k!>0`$ porque los términos con repeticiones cuestan $`o(1)`$. Como $`\lfloor N/t\rfloor\ge N/(2t)`$ y cada distancia tiene menos de $`1/\alpha`$ factores primos distintos mayores que $`N^\alpha`$, la multiplicidad está acotada. Quedan $`\gg_c n`$ distancias distintas que ninguna clase del centro puede cubrir. Los primos mayores que $`n/8`$ solo disponen de $`8\pi(n)=o(n)`$ aciertos. La conclusión todavía vale si se cambian las clases centradas de primos de masa recíproca $`o(1)`$, pues ello añade a lo sumo $`o(n)+\pi(n)`$ aciertos.

No se deduce que toda familia cerca de $`1/e`$ deba tener un centro. Justo esa posibilidad de asignar todas las clases por separado es lo que queda abierto.

## 3. Qué se pierde al contar intersecciones

En $`n=65536`$, el ejemplo de Martini parte de la clase $`-2`$ para cada primo impar. Cambia en el mismo cuarto del intervalo cuatro sitios

```math
 \big(\varnothing,\{p,q\},\{p,r\},\{q,r\}\big)
 \longmapsto
 \big(\{p,q,r\},\{p\},\{q\},\{r\}\big).
```

Cada etiqueta sigue apareciendo dos veces, cada pareja una vez. La terna añadida tiene producto superior a $`2n`$. Tras 16 cambios se obtiene cobertura de una tabla abstracta. La clase que cubriría 2 para cada primo discrepa del recuento en al menos un prefijo formado por cuartos. Por tanto **toda tabla auténtica con esos recuentos deja libre el 2**. Se descarta la suficiencia de esa relajación. No se descarta un método que use las cuentas para deducir restricciones sobre los residuos.

Es una cuestión próxima a la de [B-325](../../../../erdos/688/research/packets/consistencia_local/alcance.md), sobre distribuciones locales compatibles, y al [modelo de C](../c/informe.md), que permite medir $`Q`$. Son tres condiciones diferentes. El [apartado de problemas abiertos de Martini](https://github.com/rolottr/erdos-688-covering-records/blob/09069eacd6675b970ae32a93d0a8e21119f21a6b/docs/obstructions.md) propone fijar algunos residuos y deducir restricciones sobre los demás. Esa propuesta por sí sola no incluye un teorema uniforme.

## 4. Reproducción del cotejo

Desde esta carpeta, pasar a Python 3 la ruta a `data` de la revisión enlazada. Se leen solo los seis JSON de certificados, comprobando sus huellas. No se importa ni ejecuta código de terceros.

```bash
python3 martini.py /ruta/a/erdos-688-covering-records/data
python3 -O martini.py /ruta/a/erdos-688-covering-records/data
```

En ambos modos se obtienen 48 vectores y, por restricción al primo final, 122 pares distintos de corte y tamaño para cortes de 13 a 37. Se comprueban también 11 desigualdades de pesos, 49 árboles, 10 pruebas con bloques y los 16 cambios. Los cuatro cuartos conservan en total 269572 incidencias con multiplicidad de productos hasta 131072. Se reconstruyen los soportes antes y después y se cuentan todos sus subconjuntos no vacíos. Estas comprobaciones son enteras. Las consecuencias para la densidad de huecos del apartado 2 usan el argumento escrito.
