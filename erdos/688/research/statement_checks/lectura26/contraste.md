# B-219 · Dictamen y diferencia entre los dos selectores

26 de diciembre de 2026. Acepto los quince módulos de la [entrega del autor](../../packets/armonica_lean/informe.md) con los límites de esta página. El verificador local y el revisor matemático cumplen funciones diferentes. Los módulos contienen las pruebas de las 55 declaraciones. El revisor contrastó lo que significan y las implicaciones de la exposición. El orquestador comprobó aparte los enunciados, los dominios de cuantificación y las aplicaciones concretas de los lemas auxiliares.

## Lectura en fases

* La [primera lectura](lectura.md) de Opus vio solo las definiciones y declaraciones de [tipos](tipos.txt) antes de recibir las pruebas. Además de los quince módulos, el [extractor](extraer.py) fija las definiciones auxiliares y genera las [premisas](premisas.txt) por separado. Se usó la copia `b2a8b24066cccaac72597d57dae26d49c5c6e326`, base `47094141dfcde2e2dcea5d8c77e4658a076199b9`, versiones 56/8/92.
* La [segunda](revision.md) confirma el contenido matemático y corrige la lectura de la condición $e^{-1-2\rho/5}<u$. La [tercera](reservas.md) resuelve la reserva sobre el signo de la puntuación y corrige la atribución del límite de cardinales a la desigualdad trivial. El [cierre](cierre.md) confirma la aplicación de los lemas auxiliares que quedaban pendientes en las referencias del lector. Cada fase registra los ficheros que recibió mediante SHA-256. En la tercera se mencionaba el módulo de elección y se envió solo su extracto. En la cuarta se incluyó el fuente completo.
* Se solicitó Opus 5.6. Hay referencias a 5.5 en los cuatro registros de uso y a 5 en los tres primeros. Los dictámenes delimitan el material leído. No equivalen a cuatro revisiones por equipos independientes. Las correcciones prevalecen donde las lecturas difieren.

## Alcance del resultado

1. Una brecha fija $\rho>0$ en el máximo de la puntuación basta para mejorar $1/e$ cuando el corte resultante es menor que $u$. Tomar $u\ge 1/e$ lo garantiza. La conclusión sobre el exponente es condicional. En sentido contrario la existencia de **alguna** brecha positiva equivale a forzar pérdida positiva en ese tramo. No se conoce ninguna de las dos.
2. En la expresión
$$
     \boxed{\quad \text{margen }\rho\ \text{y}\ e^{-1-2\rho/5}<u
                 \ \Longrightarrow\ 0{,}3642< e^{-1-2\rho/5}\quad}
$$
se suponen las bandas ordenadas y equilibradas tal como las define [HarmonyBands](../../../HarmonyBands.lean), esto es, **cuatro extremos y tres grupos**. Las dos premisas del recuadro son necesarias en la lectura del teorema [cut_floor](../../../HarmonyBarrier.lean). La desigualdad es sobre la cota obtenida, sin dar información inferior acerca del exponente real. El enunciado [cut_above36](../../../HarmonyRange.lean) tiene hipótesis distintas y es útil incluso sin $e^{-1-2\rho/5}<u$. No uso las ilustraciones numéricas del §7 del segundo dictamen.
3. En [RecoverScore](../../../RecoverScore.lean) la parte variable de la puntuación de control con $g$ fijo es $-2\,\mathrm{pay}$. [RecoverChoice](../../../RecoverChoice.lean) prueba que se obtiene el mínimo escogiendo un máximo de la ganancia en cada primo. La igualdad tras reducir el residuo es la idempotencia del resto. En [HarmonyPick](../../../HarmonyPick.lean) el perfil se conserva al mantener las clases de $X\cup Y$.
4. En [BandLimit](../../../BandLimit.lean) se pide que las listas no tengan repetidos para **todo** $n$, y que representen la banda para $n>1$. Las listas de los conjuntos finitos las satisfacen para todo $n$. El límite $\#\{p\le \sqrt n\}^2/n\to0$ requiere $\pi(x)=o(x)$. La prueba usa el teorema de los números primos de Mathlib mediante [Capacity](../../../Capacity.lean), [Bands](../../../Bands.lean) y [OverlapLimit](../../../OverlapLimit.lean). El recuento trivial solo da un tope constante.
5. Cotejé el lado inferior del límite de masas que el revisor tomó como entrada. [MassLower](../../../MassLower.lean) aplica el mismo teorema de Mathlib para $c<1$ y la sumación de Abel. En $a=n^u$, $b=n^v$, con $0<u<v$, el término de salida $\pi(b)/b$ es no negativo y el de entrada $\pi(a)/a$ tiende a cero. La integral inferior da $c\log(v/u)$ para $0<c<1$ y $n$ suficientemente grande en función de $c,u,v$. [Bands](../../../Bands.lean) escoge $c$ para cualquier umbral inferior positivo estricto y [BandLimit](../../../BandLimit.lean) concluye por encaje. No se presume una nueva verificación manual de toda Mathlib.

## Diferencia con la primera opción

El [anexo](anexo.py) comprueba 163 057 triples de grados con cinco igualdades en el rango ensayado. Cambiar el coeficiente 5 por 4 en la regla doblada fracasa ya en $(1,1,1)$. La prueba de optimalidad sobre todos los enteros es la de [HarmonySharp](../../../HarmonySharp.lean), restringida a la familia de dos correcciones.

En $[1,49]$, para $X=\{2\}$, $Y=\{3,5\}$, clases cero, y $T=\{7\}$, el vector de costes de cruce para los siete residuos es $(5,4,5,5,6,5,5)$. La puntuación armónica multiplicada por tres es $(3,3,5,6,3,6,9)$. El primer selector escoge únicamente el residuo 1 y el segundo únicamente el 6. Incluso a igualdad de longitudes los dos problemas finitos son distintos. El ejemplo no se usa como modelo de las masas límite.
