# B-210 · Qué se puede deducir de la primera opción

26 de diciembre de 2026. Acepto los trece módulos de la [entrega del autor](../../packets/primera_lean/informe.md) con las precisiones siguientes. La [lectura de enunciados](lectura.md) de Opus recibió los [tipos](tipos.txt) sin las pruebas. Tras conservar esa lectura se enviaron las [firmas previas](premisas.txt), los trece módulos completos y el informe para el [dictamen sobre los argumentos](revision.md). Se solicitó Opus 5.6 y ambos registros ([primero](lectura.json), [segundo](revision.json)) indican también 5.5 y 5. Se comprobaron las dos huellas de entrada. El [recorte](extraer.py) conserva los dos `let` de `point_balance`.

## Resolución de los reparos

1. Autor y revisor trabajaron en instantáneas distintas por diseño. El autor recibió la base `d0118ce9` y la copia `b88628d1` con versiones 49/7/78. Las fuentes entraron en `4ff99dd4`, se integraron en `fe973cba` y el relevo fue `13b62824`. El revisor partió de ese relevo en `9f0979b2` con versiones 49/7/80. Las huellas de las unidades y el informe en el relevo son las del dictamen.
2. Para obtener una mejora del exponente a partir de una barrera de primera opción solo se necesita el sentido $M\le W$. Los tres tramos y el resto explícito de [FirstRatio](../../../FirstRatio.lean) sirven al sentido inverso. Para masas iguales permiten usar un tercio del margen conocido sobre la pérdida donde antes se podía usar un cuarto. El cambio no reduce el margen suficiente para obtener $0{,}36$ por esta vía.
3. En una elección inferior arbitraria, la suma de recíprocos determina el primer momento del grado. No fija la densidad de la unión. El cálculo con el producto de masas de §4 del informe es solo un techo. La observación del revisor da uno menor para un margen que se quiera **uniforme**, usando una elección aleatoria de clases inferiores. Se detalla abajo una mejora mediante un centro común.
4. [FirstTarget](../../../FirstTarget.lean) certifica las dos desigualdades estrictas sobre el logaritmo y la exponencial. Las cifras manuales del dictamen sobre errores de truncación no se usan. El [anexo racional](anexo.py) verifica por una serie distinta las holguras de los dos cortes. Los tres tramos se sometieron además a 308.367 ensayos de grados y cocientes y a 6.036 asignaciones de clases en intervalos pequeños. Reducir el coeficiente en el punto $r=1$ hace fallar el ensayo puntual en $D_A=2$, $D_T=1$. No se afirma que la constante sea óptima para los perfiles aritméticos.
5. `sharp_barrier` y `choices_from_small` son consecuencias finitas de uso separado. Para umbrales negativos las barreras se cumplen automáticamente. [FirstLimit](../../../FirstLimit.lean) cuantifica sobre márgenes estrictamente menores, de modo que no se requiere un mínimo límite alcanzado.
6. Las 55 declaraciones compilaron con avisos tratados como errores, incluidas las identidades condicionales y la condición de acotación para `limsup`. El redondeo asintótico se elimina usando el cociente límite fijo de las masas.

## Una diferencia entre los dos mínimos

En $[1,123]$ se fijan las clases $(1,2)$ para los primos $(2,3)$. Para los primos superiores $(5,7,11)$ se enumeran las 385 ternas. El coste mínimo de cruce es $34$ y, entre sus realizaciones, la pérdida mínima es $56$, por ejemplo con $(0,6,6)$. La pérdida mínima libre es $55$, alcanzada con $(2,6,7)$ de coste $35$. El argumento de los teoremas elige una extensión barata y controla su pérdida. No la identifica con una extensión que minimice esta última.

## Nota de escala del orquestador, sin intervención en las pruebas formales

Con $1/3<u<z<v\le1/2$, sean $s=\log(z/u)$ y $t=\log(v/z)$. Para cualquier perfil inferior, promediar cada clase superior sobre sus residuos da $M_*/n\le (t+o(1))|\bigcup A|/n$, donde la unión es la de las clases inferiores en el intervalo. Una elección inferior independiente y uniforme da densidad esperada $1-\prod_{p\in A}(1-1/p)=1-e^{-s}+o(1)$. Esta es la justificación de la cifra $0{,}024856$ del revisor en las bandas $0{,}36$, $0{,}425$, $0{,}5$.

Tomando en cambio las clases inferiores $0\bmod p$, no hay tres aciertos inferiores en un mismo entero positivo de $[1,n]$ porque $3u>1$. La inclusión y exclusión es exacta a orden dos, así que la densidad es $s-s^2/2+o(1)$. El recuento por parejas usado en [FirstRound](../../../FirstRound.lean) da el mismo número como cota inferior asintótica de la densidad de cualquier unión inferior. Se obtiene el techo necesario
$$
 \rho\le(s-s^2/2)t
$$
para un margen uniforme `FirstMargin`. En las tres bandas anteriores el lado derecho está entre $0{,}02473694$ y $0{,}02473695$. El margen exigido representa más del $87{,}5\%$ del techo, sin que se haya demostrado un margen positivo.

Sobre todos los cortes $0{,}36\le u<z<v\le1/2$ el techo es menor que $0{,}02481245$. En efecto $s+t\le S=\log(25/18)$ y la cúbica $(s-s^2/2)(S-s)$ tiene derivada $S-(S+2)s+3s^2/2$ estrictamente decreciente entre $0$ y $S$. Cambia de signo en $(0{,}15694747,0{,}15694748)$, como comprueba el anexo. Esta nota de escala no se usa como premisa en el estado del proyecto.
