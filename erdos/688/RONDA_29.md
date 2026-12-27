# Ronda 29 · Dónde se cruzan las clases

27 de diciembre de 2026 UTC. [Cuaderno ejecutado](Erdos688.ipynb) · [Estado matemático](docs/STATE.md) · [Ronda anterior](RONDA_28.md) · [Registro de encargos](docs/research/priority-state.json)

**La cota general sigue en $\limsup\varepsilon_n\le 1/e$.** Las dos preguntas del #688 permanecen abiertas. Esta ronda estudia cómo impedir que casi todos los cruces se acumulen en muy pocos enteros. La nueva escala que aparece en §3 es la longitud de los tramos en los que podemos medir esa concentración. La ronda no añade un exponente de corte ni un teorema formal en Lean.

## 1. Qué falta para bajar la cota

Para cada primo $n^c<p\le n$ se elige una sola clase, y $\varepsilon_n$ es el supremo de los cortes positivos que permiten cubrir $I=\{1,\ldots,n\}$, con valor cero si no hay ninguno. Si $D(x)$ es el número de aciertos en $x$, el desperdicio medio es
$$
                   w=\frac1n\sum_{x\in I}(D(x)-1)_+.
$$
Para cubrir todo $I$ hacen falta exactamente $n(1+w)$ incidencias. La capacidad a corte fijo es $(-\log c+o(1))n$. Por tanto bastaría imponer un margen positivo uniforme en $w$ en cualquier conjunto de franjas fijas por encima de $1/e$. Para llegar por este método a $0{,}36$ necesitaríamos más de $0{,}02165124753198\ldots$ con un margen fijo en ese corte.

Un sitio con cien aciertos desperdicia 99 incidencias y da 4.950 parejas. **Conocer los recuentos de cada pareja por separado tampoco determina el desperdicio.** En $n=4401$ elegimos las clases de los 591 primos del corte $0{,}36$. Se cambia solo la del 29. Las dos elecciones dan la misma longitud de cada clase y los mismos 174.345 recuentos de intersecciones por parejas.

| Elección | Incidencias | Parejas con multiplicidad | Ternas con multiplicidad | Enteros cubiertos | Incidencias desperdiciadas |
|---|---:|---:|---:|---:|---:|
| I | 4.449 | 92.059 | 11.866.937 | 2.836 | 1.613 |
| II | 4.449 | 92.059 | 11.865.732 | 2.820 | 1.629 |

El [contraste de B-255](research/packets/opus_varias_filas/contraste.md) explica la construcción y qué paso se rechaza del informe original. La tabla se reproduce íntegramente en §§141–142 del cuaderno. Es una separación finita. No implica una diferencia proporcional a $n$ en tamaños crecientes.

## 2. Cómo medir lo que se pierde

Fijemos dos familias disjuntas $A,B$ de primos entre $n^u$ y $n^v$, con $1/e<u<v<1/2$ y masas $s_F=\sum_{p\in F}1/p$ separadas de cero. Una vez fijadas las clases de $B$, el coste de atravesar su unión se puede minimizar por separado para cada primo de $A$.
$$
 C_*=\sum_{p\in A}\min_{z\bmod p}\frac1n
       \#\{x\in I:x\equiv z\bmod p,\ D_B(x)>0\}.
$$
La [comparación de B-210](research/packets/primera_lean/informe.md) ya demostrada en [Lean](FirstRatio.lean) acota el mínimo de la pérdida en $A\cup B$ por debajo por $C_*$ y por arriba por un múltiplo de $C_*$ más un error que tiende a cero. Si las masas tienen el mismo límite, se puede usar $3C_*+o(1)$. El §147 del cuaderno muestra por qué el factor tres se alcanza en un modelo que solo exige los momentos de orden uno y dos. Falta minorar $C_*$ de forma uniforme sobre **todas** las elecciones de $B$.

## 3. Qué ocurre en un tramo más corto que el producto de dos primos

En la banda de exponentes $(0{,}368,0{,}370]$ todas las parejas tienen producto superior a $n^{0{,}736}$. En un tramo de longitud $n^{0{,}66}$ una pareja solo puede cruzarse una vez. Redondear su frecuencia esperada y sumar los errores de todas las parejas pierde la información que se necesita.

[B-275](research/packets/ondas_exactas/alcance.md), con [dictamen independiente sobre (1)–(27)](research/reviews/lectura_ondas/informe.md), agrupa sucesiones cerradas de cuatro cruces, primero con una fila y una columna, después cambiando de fila, luego de columna y finalmente volviendo al origen. Al promediar en la posición del tramo, se puede controlar el cuarto momento de la matriz de desviaciones respecto de los recuentos esperados. La nueva escala admite todo exponente fijo de longitud
$$
               \frac{8v-1}{3}<a<2v.
$$
En el ejemplo, el extremo inferior abierto es $49/75$. Los exponentes de los dos errores del cuarto momento son $-13/375$ y $-1/100$ en la elección del §145 del cuaderno. En el ensayo finito aparecen 32 resonancias exactas entre 31.104 casos. En la prueba se paga el término del entero más próximo aunque la frecuencia se anule.

Una consecuencia es que, si $w$ tendiera a cero, los mismos residuos deberían recuperar la señal de los cruces en casi todos los tramos, en media ponderada. En concreto, sea $G=\sqrt{D_B(D_B-1)/\mathbb E[D_B(D_B-1)]}$ y $R_{p,z}(t;G)$ el promedio local de $G$ en la clase $z$ multiplicado por $p$, con el divisor del tramo y los pesos de §2 del informe. Se obtiene la comparación
$$
               s_A-\sum_{p\in A}\frac1p\max_z
                          \overline{\mathbb E}_t R_{p,z}(t;G)^2
                  \ \asymp\ C_*
$$
en el sentido de las dos desigualdades con errores aditivos de [B-275, (22)](research/packets/ondas_exactas/informe.md). Para esa señal concreta, una brecha fija en el lado izquierdo serviría para mejorar $1/e$. La demostración no da esa brecha.

**Por qué importa el orden.** El máximo sobre $z$ se toma fuera de la media. En el ejemplo de 288 posiciones del §146 del cuaderno, permitir un residuo diferente en cada tramo multiplica la energía por $2{,}6023\ldots$. Además, §5 del informe muestra que otras señales escasas con cuadrado regular pueden imitar la energía por tramos y perder la señal al juntar los tramos. En ellas falla la cota del exceso cuadrático de (17).

## 4. Qué pruebas se han revisado

| Resultado escrito | Qué aporta y qué queda pendiente |
|---|---|
| [B-256](research/packets/opus_particion/alcance.md) | Bajo pérdida tendente a cero en el corte crítico, para cada desplazamiento no nulo $o(n)$ hay una densidad entre 0,022659 y 0,172575 de parejas de vecinos con colores únicos distintos y producto de primos $\le n$. Son dos sitios distintos. Esta densidad no da una pérdida en un mismo sitio. |
| [B-257](research/packets/giros_comunes/alcance.md) | Para comparar traslaciones y clases alternativas basta en la variante recortada $Kw^2\to0$. La suma media de tres puntuaciones de §3.4 tiene límite superior menor que 2,361012. |
| [B-259](research/packets/espectro_farey/alcance.md) | Si $w$ y el presupuesto relativo de intervalos tienden a cero, una marca común y el tramo que contiene un cruce apenas permiten distinguir un primo que pasa por él de un sorteo independiente ponderado por $1/p$. Se corrigió la normalización de §5. |
| [B-260](research/packets/segmentos_crt/alcance.md), [B-261](research/packets/proceso_colores/alcance.md) y [B-265](research/packets/cuatro_colores/alcance.md) | Restringen las sumas y las repeticiones de colores que se verían alrededor de un sitio con cruces concentrados, incluso tras los borrados especificados. No excluyen todas las configuraciones. |
| [B-266](research/packets/operador_filas/alcance.md) | Para $v<3/8$ y sus pesos concretos, las sumas de tres términos de una fila y las de dos de cada fila siguen la ley del intervalo. Con dos de una y uno de otra aparecen excesos en ciertos objetivos. Ambas conclusiones pueden coexistir. |
| [B-270](research/packets/multiplicador_primos/alcance.md) | Un operador de convolución de soporte $o(n)$, norma acotada en un exponente adecuado y contraste fijo en el muestreo sobre fracciones de primos forzaría una mejora estricta. Aún falta construirlo. |
| [B-273](research/packets/energia_breve/alcance.md) y [B-274](research/packets/ventanas_farey/alcance.md) | Al elegir los primos de antemano hay entradas positivas que frustran el ensayo. Permitir coeficientes complejos por numerador fijados antes de la señal tampoco da la norma necesaria en esa familia de operadores. El caso adaptativo sigue abierto. |

En B-273 el programa original omitía parte del radio de búsqueda. El nuevo barrido y el control independiente coinciden en 479 retiradas no vacías entre 6.411 consultas. Hubo 42 casos en que la selección anterior conservaba indebidamente el primo vetado. El §143 del cuaderno reproduce el error y la corrección. La prueba escrita ya consideraba el radio completo.

## 5. Qué se ha comprobado

Los informes de autor, los [dictámenes](research/reviews/) y las conclusiones incorporadas al [estado](docs/STATE.md) se distinguen en cada paquete. La [ficha de Fable](research/packets/fable_via/resultado.md) conserva la atribución efectiva de los modelos y los límites del barrido numérico. No interviene en las demostraciones de esta ronda. Los originales con objeciones se conservan para que se puedan contrastar con sus correcciones.

* El [cuaderno](Erdos688.ipynb) tiene 296 celdas, 147 de código ejecutadas, y siete secciones experimentales nuevas.
* Los 482 módulos de Lean y la herramienta de auditoría coinciden byte a byte con los del ZIP de la ronda 28. No se modificaron el entorno de compilación, el programa de auditoría ni los controles de enunciado. Se conserva la [auditoría de 2.310 teoremas públicos](AUDITORIA.md) y la [reproducción serial de 1.024 controles de axiomas](research/lean/482-serial.log) de esa ronda. Los resultados nuevos son pruebas escritas o ensayos finitos según su ficha.
* La sesión de integración reprodujo 179 paquetes de autor y 89 controles de revisor, además de los controles de coordinación y de enunciado. Después se sumaron y probaron el paquete de autor [B-276](research/packets/muestra_comun/informe.md) y el control independiente de B-275. B-276 se incluye como propuesta pendiente de revisión independiente.
* Para reproducir la entrega completa está disponible `bash verificar.sh`. Para ejecutar solo las pruebas de investigación se pueden usar `python3 -B research/comprobar.py` y `python3 -B scripts/test_reviews.py`. El listado exacto de huellas se incluye en el ZIP.
