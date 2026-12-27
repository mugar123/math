# B-323 · Dictamen independiente sobre el corte 17

**Favorable a los §§1–5 del [informe de precios_filas](../../packets/precios_filas/informe.md).** En orden creciente, con descuentos independientes por primo, cada tamaño de 17 a 3930 admite una prueba por pesos. En 3931 falla para **todo** perfil no negativo. En ese mismo tamaño hay una prueba para cada una de las 17 elecciones de la clase del 17, con pesos dependientes de la elección. La exclusión llega a 3942. Las garantías de 13 y 11 huecos en 3727 y 3769 son cotas inferiores universales.

Lectura de `lectura_filas323`, OpenAI Codex, lote 219 del 27 de diciembre de 2026 UTC. Base de selección `94a2c7d609cce0f14743ebf474c8e22dea0b3c9e`, copia `2730d92dc88249d79bf3049d49cf12701e2d78eb`, versiones 130/14/269. En las siete fuentes del relevo coinciden la copia y la integración `41039652e9f5eefc85f7d00389b0ca1dede0c2c4`. En el cotejo con `main` local `314d3927bac8ea333e4d12bb9b9debf5a71db90f`, 133/14/270, no cambiaron estas fuentes ni las de la ficha. Sin remoto.

## 1. Qué se maximiza y cómo se extiende

Para $I=[1,b]$, una clase por primo $q\le p\le b$ y pesos $w_x\ge0$, asigne cada sitio cubierto al menor de sus primos. El conjunto asignado a $p$ vive en una clase suya y omite un resto de cada primo anterior $t\ge q$. Recíprocamente, dado un conjunto $L$ con estas propiedades, escoja para cada $t$ un resto ausente y para $p$ su clase. Entonces $p$ cobra todo $L$ y quizá más. Esto prueba la igualdad del máximo $C_p$ del §1 con el mejor cobro **individual**. La elección de los restos omitidos se reinicia al cambiar de $p$. En la cobertura efectiva las elecciones son comunes y los cobros disjuntos.

Sea $\Delta_b=\sum_x w_x-\sum_p C_p$ y $M=\max_x w_x>0$. Los huecos tienen masa al menos $\Delta_b$. Al prolongar por cero hasta $n\ge b$, se tiene incluso la identidad
$$
\Delta_n=\Delta_b-\#\{p\text{ primo}: b<p\le n\}\,M.
$$
Para los primos antiguos, intersecar con $I$ conserva admisibilidad y cualquier subconjunto admisible antiguo sigue siéndolo. Para uno nuevo cabe a lo sumo un sitio con peso positivo y todo singleton es admisible. Así $H\ge\lceil\Delta_n/M\rceil$ para cualquier asignación. Con $q=19$ y el 17 fijado se exige además $w_x=0$ sobre su clase, de modo que el mismo argumento mide los huecos de la elección completa.

## 2. Cálculo de los máximos por subconjuntos

El [control independiente](control.py) usa una criba y reconstruye los perfiles por diferencias. Para cada $p$ coloca los pesos en bloques de $p$ columnas, completando el último con ceros. Cada índice $i<\lceil b/p\rceil$ aporta el vector de pesos de los sitios $r+ip$, $1\le r\le p$. Para cada $t<p$ anterior, la aplicación $i\mapsto r+ip\bmod t$ permuta los restos. Por tanto **una misma familia** de máscaras de índices sirve para todas las columnas. La clase física omitida puede cambiar con la columna. Los ceros añadidos pueden eliminarse sin alterar el valor.

La programación dinámica empieza en la máscara completa. Para imponer $t$, si ya falta un resto de índices conserva la máscara. En otro caso forma todas las diferencias con una clase módulo $t$ y reúne máscaras iguales. Por inducción, cada subconjunto admisible está contenido en alguna máscara superviviente antes de podar, pues se puede borrar un resto que omita. Las máscaras finales son admisibles. Un valor ya alcanzado permite eliminar cualquier estado que en **todas** las columnas quede por debajo o empate. Las propuestas iniciales proceden de máscaras de la barrera y de un ensayo voraz. Se certifica su valor en sitios físicos antes de podar y se comprueba de nuevo un testigo del máximo final.

Los vectores se operan juntos con componentes de $k=32$ o $64$ bits. Se comprueba $M\lceil b/p\rceil<2^{k-1}$. Cada resta quita un subconjunto vivo y la suma de $2^{k-1}-1-\beta$ por componente marca el bit alto exactamente al superar $\beta$. No hay préstamos ni acarreos entre columnas. Sin descuentos obligatorios se suman directamente las columnas. Se contrastan 27 problemas pequeños por enumeración de todos los subconjuntos.

**Ensayo discriminante.** En $b=507$, solo tienen peso los $1+23i$, $0\le i\le22$. El peso es 4 salvo 1 en los índices 2 y 19 y 3 en el 6. El mínimo local módulo 17 quita 2 y 19 por coste 2, y el 19 obliga luego a perder 3 más. Omitir el 6 en ambos módulos cuesta solo 3 y es óptimo. El control obtiene $C_{23}=85-3=82$.

## 3. Barrera en 3931

Se comprobaron los 26 377 registros y **ambas** orientaciones de cada lista en coordenadas físicas, con 152 274 incidencias antes de ponderar. Se exigieron sitios distintos, paso divisible por $p$ y al menos un resto ausente en cada anterior $t\le |L|$. Para $t>|L|$ basta el cardinal. El reflejo de 1966 es él mismo y se acreditan las dos aportaciones.

Con $B=2\,000\,000$ por cada uno de los 540 primos, sean $s_p$ el saldo y $d_x$ la demanda residual de $x$ sobre $B$. El gasto es 807 606 376, con $s_p\ge0$ para todo $p$. Resultan
$$
S=\sum s_p=272\,393\,624,\qquad
D=\sum d_x=272\,393\,410,\qquad
2\le d_x\le1\,562\,586,\qquad d_{1966}=8.
$$
Hay una prueba directa de estrictitud. Dedíquese todo saldo a un sitio de peso máximo, admisible para cada primo por separado. Sumando los cobros de los registros y este uso del saldo,
$$
 B\Delta_{3931}\le\sum_x d_x w_x-SM\le-214M.
$$
Esto incluye los perfiles asimétricos. Para pesos nulos el margen es cero. Si se permite signo en la definición hereditaria por subconjuntos, $C_p(w)=C_p(w_+)$ al poder retirar los negativos. Tampoco se logra margen positivo así. La igualdad con el cobro de filas completas del §1 usa la no negatividad.

Por separado se ejecutó el reparto uniforme del autor. Al multiplicar por 3931 se transportaron los saldos $3931s_p$ con unitarios hasta agotar exactamente las demandas $3931d_x+214$. Es un certificado fraccionario para los máximos independientes. No exige que todos los usos de un primo anterior escojan el mismo resto.

## 4. Frontera, ramas y huecos

* Los 17 tramos cubren sin lagunas los 3914 tamaños de 17 a 3930. Los márgenes en sus extremos finales, en orden, son $4,14,42,13,58,395,351,723,1133,1159,941,390,1115,499,48004093,24723292,12400485$. En cada tramo el siguiente primo vuelve no positivo el margen de esa misma lista prolongada por cero.
* En 3931, para cada resto $a$ del 17 existe un perfil $w^{(a)}$ nulo en esa clase y con margen positivo frente a toda elección de las clases desde 19 hasta 3931. Los márgenes para los restos 0 a 16 son $8760,4715,454,454,4715,8760,5663,6286,5162,1511,2683,3385,2683,1511,5162,6286,5663$. El reflejo es $a\mapsto3932-a\bmod17$. El siguiente primo es 3943. Allí los márgenes de **estas** listas prolongadas están entre $-65082$ y $-56776$ al perder 65 536.
* En 3727 se obtiene $787955=12\cdot65536+1523$. Hasta 3769 entran cinco primos, de modo que esa lista aún garantiza ocho huecos allí. Al condicionar sobre el 17 en 3769, el mínimo es $657395=10\cdot65536+2035$, en la rama 1 o su reflejada. Esto exige once huecos. En cualquier cobertura desde el 13 los huecos de la subfamilia desde el 17 son sitios que cubre exclusivamente el 13.
* Como contraste se reconstruyeron el margen 68 285 en 2417 con tres descuentos de [B-308, §3](../../packets/testigos_once/informe.md) y los márgenes 12 638 y 153 en 3727 y 3881 con cinco de [B-320, §4](../../packets/buscar_trece/informe.md). El primero de estos dos últimos daba nueve huecos en 3727. La estrategia de precios y ramas de Balsa y Beltran figura en la [lectura local](../../prior_work/parciales-27.md).

Para $1\le n<17$ no hay primos de la familia. En consecuencia $N_{17}\ge3943$ si existe. Para $2\le n\le3942$, el umbral estricto $n^c\ge13$ excluye también el 13 y solo deja un subconjunto de los primos ya descartados. En particular $L(n)\le13$ cuando está definido. Quedan fuera del dictamen las listas de existencia desde el 13, la optimalidad del número de huecos, otros órdenes de cobro, la búsqueda numérica del §6, Lean y el comportamiento asintótico.

**Siguiente ensayo.** En 3943, buscar para cada clase fija del 17 un perfil nuevo sobre el intervalo completo. Si una rama resiste, probar antes de ramificar en 19 una barrera dual sobre todos los sitios fuera de la clase fija. El fracaso de la prolongación por ceros solo decide el caso de las listas suministradas.

## 5. Reproducción

Desde la raíz, Linux x86-64, Python 3.12.14 y biblioteca estándar.

~~~sh
set -eu
ulimit -v 2097152
export PYTHONDONTWRITEBYTECODE=1
d=research/reviews/lectura_filas323/control.py
for o in '' -O; do
    python3 $o "$d"
    rc=0
    python3 $o "$d" --self-test || rc=$?
    test "$rc" -eq 10
    python3 $o "$d" --completo
done
git diff --check
python3 tools/check_public.py
~~~

En los dos modos de Python se observaron las mismas salidas respectivas. El modo ordinario coteja las siete huellas, la barrera, todas las ventanas y ramas, y recalcula los seis primeros perfiles y los dos de menor margen de 3931 y 3769. El modo completo recalcula los 16 240 máximos de las 36 listas, con 28 194 504 clases, y vuelve a calcular **por primo** los 8456 máximos de los 16 perfiles reflejados restantes. Se añadieron los tres contrastes históricos. La huella que sigue a `CONTROL_OK` cubre los vectores de máximos de las listas originales recalculadas.

| Control | Salida | Código | Reloj normal y con `-O` |
|---|---|---:|---|
| Ordinario | `CONTROL_OK dual=26377 saldo=214 listas=8/36 máximos=1700` | 0 | 1,706 y 1,557 s |
| Negativo | `VIOLATION: 14 rechazos motivados, déficit dual 248 y margen -64829 en 3931` | 10 | 1,503 y 1,782 s |
| Completo | `CONTROL_OK dual=26377 saldo=214 listas=36/36 máximos=16240 reflejos=16 adicionales=8456` | 0 | 32,356 y 34,838 s |

Máximo observado de 30 784 KiB de memoria residente. Dos alteraciones conservan la forma de los datos. Reducir en uno la masa del primer registro de la barrera devuelve dos unidades pero quita 464 incidencias ponderadas. Anular el peso 65 295 de 1966 en la rama 2 de 3931 deja intacto el máximo y convierte el margen 454 en $-64829$.

También pasaron `experiment.py` y los controles ordinarios de B-308 y B-314. Se reprodujeron por separado los controles del autor de B-323 en ambos modos cortos y negativos, `python3 -O verificar.py --completo` y la tubería del §6 con GNU g++ 14.2.0, que devolvió `CONTROL_OK 17..3942 16240 maximos`. Los controles de espacios en blanco, incluidos ambos archivos nuevos, y de archivos públicos pasaron. Solo se consultaron las secciones pertinentes del diario y de los intentos.

**Huellas SHA-256** de la entrega de autor, las seis fuentes de la ficha, los antecedentes adicionales de B-320 y el control de esta revisión.

~~~text
3fd23dd4a79f87c4978301986428070d94211c601c14021720cf9bef92b92571  research/packets/precios_filas/informe.md
9b0d68297f23cdb2bb34121fcc880e919211b9b39e562ff7f54cd86d6282ec34  research/packets/precios_filas/control.cpp
9b5bded0415786b0cfae3b856930f0ead29be86f22910f40c0a2e3737c576226  research/packets/precios_filas/verificar.py
43b1896d8e47913c6ca5b32afc104097040871f283e7f82661b2f62404f687c8  research/packets/precios_filas/barrera.json
1ef93960c53131b5b179861e02bcd252465f258da307e30f3f29ec73f1739b96  research/packets/precios_filas/hasta.json
afc5305436c7eb3822679144b1bf425b0e7d6b2c27120bde7900c569519f5761  research/packets/precios_filas/ramas_3931.json
188870633d25cfcd7d4e4b2e98b82caae576014ff0d6da7bd6871d9f0195be6c  research/packets/precios_filas/huecos.json
1ac4563911f7555763ea439ccdd47bab71b735403ba92d1e8bbb73ff8cb512f8  research/prior_work/parciales-27.md
525f6f202cc8299a584f85dad5120efc3284fc82ceeefcbc63c7e93ccd9eb4df  experiment.py
b36f826cdf7bd0d8be30563639157ba14ce752923b6e74efcff7d95d1f47c044  research/packets/testigos_once/alcance.md
79188ab1f253ab08ada3389953426b73563ac3de843dbb9394319e0b68274648  research/packets/testigos_once/informe.md
7b82f166d111dffb3f99f6a7149893402a8d6fe4fbeca89172e6d408797912a7  research/packets/cuatro_trece/alcance.md
2130e24f5da49f12345e8ed5c3c5720cdf6f3cbbc5dc31d89f3b606311421eb8  research/packets/puente_siete/alcance.md
65d8822844fdf89ae08f9bd99c55a8a238e6367c3baee17ab1593e7bbdcdb17b  research/packets/buscar_trece/informe.md
e74f1ad7cdf1daa85deceafc2e0cde53c6b8701a1b7b52b73edb51155fb18dea  research/packets/buscar_trece/alcance.md
a12185bc54c7e6cb15960fbd35dd72cfe9e8a700917602f93eb97a264268f7ea  research/reviews/lectura_filas323/control.py
~~~
