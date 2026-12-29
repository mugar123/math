# Erdős 688 · Plan de investigación

**Rama:** Teoría analítica de números · **Estado:** Abierto · **Lean:** Verificación parcial

[Problema original](https://www.erdosproblems.com/688) · [Estado matemático](docs/STATE.md) · [Reducción a 0.36](research/packets/umbral_filas/informe.md) · [Auditoría de Lean](AUDITORIA.md)

**Estado a 28 de diciembre de 2026.** Las dos preguntas siguen abiertas. La mejor cota general verificada en este proyecto es $\limsup\varepsilon_n\le 1/e$. La demostramos localmente en [Baseline.lean](Baseline.lean). La mejora a $0.36$ sigue siendo un objetivo intermedio.

[Estado matemático](docs/STATE.md) · [Cuestión pendiente](docs/research/bottleneck-brief.md) · [Investigaciones y revisiones](research/journal.md) · [Comprobación de 550 módulos de la ronda 33](research/lean/550-serial.log)

Nicolás Muñoz García inició y dirigió el proyecto. Codex coordinó el trabajo, elaboró argumentos y desarrolló comprobaciones con otros agentes de IA. Las revisiones independientes son lecturas internas por agentes distintos de los autores. Una prueba verificada por Lean se identifica por el módulo y su enunciado. Los informes escritos pueden tener un alcance distinto.

## Qué leer primero

<details>
<summary>Historial de sesiones y reducciones (abrir)</summary>

**[Propuesta de las dos franjas](docs/propuesta-dos-franjas/README.md) · Pendiente de aprobación.** Los cuatro participantes recomiendan estudiar cómo se reparten las visitas entre las dos mitades de cada bloque. Se ha revisado por escrito la implicación condicional. La estimación que permitiría bajar de $1/e$ sigue abierta.

**[Séptima sesión sobre las visitas con pocas marcas](research/packets/masa_marcas/informe.md).** Localizamos qué visitas pueden contribuir al déficit. Si el coste $M$ es $O(1/\log n)$, basta [contar los sitios ocupados sin pesos](research/packets/masa_marcas/d/traslado.md) para detectar si el déficit tiende a cero. La cota positiva sigue abierta. Los cuatro pares acuerdan cerrar esta vía de recuentos.

**[Sexta sesión sobre los ciclos entre centros](research/packets/ciclos_centros/informe.md).** Si falla la cota positiva de la tercera sesión, casi todas las visitas se pueden agrupar en ciclos que conectan ocho filas distintas. La [comparación de cobertura](research/packets/ciclos_centros/d/informe.md) muestra que pedir esos grupos cuesta una fracción despreciable de las visitas una vez marcadas, con las columnas elegidas allí. Falta excluir que se puedan marcar casi todas. Sigue vigente $1/e$.

**[Quinta sesión sobre los pasos con un mismo primo alto](research/packets/simultaneidad_r/informe.md).** Si falla la cota positiva de la tercera sesión, casi todas las visitas deberían entrar en [ciclos de hasta dieciséis sitios](research/packets/simultaneidad_r/d/refuerzo.md) con una elección común de columnas. Sigue abierto si esas columnas pueden sostener los ciclos en tantos centros diferentes.

**[Cuarta sesión sobre el paso exacto de las progresiones](research/packets/paso_exacto/informe.md).** Para cada paso $pr$ fijado se acota el número de sitios que acumulan marcas en muchos saltos. Si falla la desigualdad de la tercera sesión, se necesitan muchos sitios en los que funcionen simultáneamente varios pasos con un mismo $r$ por sitio. La [estimación para un paso](research/packets/paso_exacto/c/informe.md) no resuelve esa elección.

**[Tercera sesión sobre la compatibilidad de las listas](research/packets/compatibilidad_listas/informe.md).** La [transferencia de testigos](research/packets/compatibilidad_listas/a/informe.md) permite formular un [criterio suficiente con las clases de P como única entrada](research/packets/compatibilidad_listas/d/informe.md). Su cota inferior sigue abierta. El [modelo de particiones](research/packets/compatibilidad_listas/d/modelo.md) explica por qué las listas pueden ser unitarias y seguir admitiendo concentración si se pierde el paso de las progresiones.

**[Segunda sesión sobre (L)](research/packets/visitas_aritmeticas/informe.md).** Los cuatro pares obtienen una [restricción por listas](research/packets/visitas_aritmeticas/listas.md) con [revisión independiente](research/packets/visitas_aritmeticas/c/revision_listas.md). En una hipotética excepción, bastaría consultar una fracción decreciente de las clases de la primera familia para acotar las opciones de las otras dos en promedio. En esa sesión quedó pendiente estudiar si esas opciones pueden producir la concentración requerida.

**[Primera sesión de la nueva estrategia, con cuatro dictámenes](research/packets/contactos_consecutivos/informe.md).** Para mejorar estrictamente $1/e$ bastaría controlar un solo bloque en todas las potencias de cinco suficientemente grandes. La [transferencia](research/packets/contactos_consecutivos/d/informe.md) está revisada. Falta demostrar la estimación local. Cerramos el ensayo de dos visitas. El [límite cuantitativo](research/packets/contactos_consecutivos/a/techo.md) muestra por qué restar solo la pérdida en estas tres franjas no puede alcanzar $0{,}36$.

**[Estrategia del 28 de diciembre](docs/estrategia-2026-12-28/README.md).** El usuario aprobó la [primera sesión de 30 minutos](research/pares/contactos_consecutivos.md). La [lectura bibliográfica](docs/estrategia-2026-12-28/bibliografia.md) y el [balance de las 33 rondas](docs/estrategia-2026-12-28/historial.md) explican por qué se propone una única prueba de viabilidad. El plan incluye su criterio de parada y mantiene $0{,}36$ como meta cuantitativa. Ninguna de sus desigualdades abiertas se ha añadido al estado como demostrada.

La [ronda 33](RONDA_33.md) describe qué observación bastaría para descartar el caso límite. Si se alcanzara $1/e$, en ciertos intervalos largos todos los primos hasta $M^{3/20}$ pasarían simultáneamente la prueba del apartado inicial. No sabemos forzar un fallo en cada intervalo.

La [ronda 32](RONDA_32.md) estudia el divisor común de los valores de un polinomio con raíces enteras distintas. Para bajar de $1/e$ basta una [cota inferior para todos los conjuntos de un solo tamaño](FixedSlice.lean). La cota es una hipótesis abierta. Además, la [conexión con el problema 1204](research/packets/primos_cofactores/alcance.md) implica que alcanzar $1/e$ exigiría tuplas admisibles de diámetro inferior a $`0.8612\,k\log k`$ para infinitos $k$.

La [ronda 31](RONDA_31.md) se centra en obtener una mejora estricta en $1/e$. La [exclusión de la dimensión tres](research/packets/anclas_rigidas/alcance.md) deja una configuración geométrica por estudiar en las franjas próximas al corte. [La formalización de la reducción](RowFraction.lean) permite fijar, entre otras, la franja $(M^{7/12},M^{59/100}]$ y buscar cualquier densidad positiva uniforme para la unión auxiliar. La premisa sigue abierta.

### Otras reducciones

1. [La reducción a una séptima parte](research/packets/umbral_filas/informe.md) cuenta cada visita posterior a la primera y completa aleatoriamente algunos primos en un intervalo auxiliar. Si para $N=2^j$ toda elección de una clase por primo $N^2<q\le N^3$ ocupa al menos $(1/7-o(1))N^3$ puntos de $[1,N^3]$, entonces $\limsup\varepsilon_n\le0.35999$. Falta probar la hipótesis. [Alcance de la revisión](research/packets/umbral_filas/alcance.md).
2. [Cruces en dos tramos](research/packets/reciprocidad_cruces/informe.md) estudia qué tendría que ocurrir en dos partes separadas del intervalo si la pérdida de cobertura tendiese a cero. [Alcance](research/packets/reciprocidad_cruces/alcance.md).
3. [Cuotas simultáneas](research/packets/traslado_unico/informe.md) permite seleccionar subconjuntos de los sitios después del reparto. [Alcance](research/packets/traslado_unico/alcance.md).

</details>

## Comprobaciones

En el repositorio de GitHub, entra en `erdos/688/`. Los siguientes controles rápidos usan Python 3.11 o posterior con su biblioteca estándar.

~~~sh
for caso in anclas_rigidas umbral_general_lean denominadores_intervalos umbral_filas reciprocidad_cruces traslado_unico
do
  python3 "research/packets/$caso/verificar.py" || exit 1
  codigo=0
  python3 -O "research/packets/$caso/verificar.py" --self-test || codigo=$?
  test "$codigo" -eq 10 || exit 1
done
~~~

El control ordinario imprime `CONTROL_OK`. El adversario debe detectar las modificaciones introducidas, imprimir `VIOLATION:` y devolver el código 10. Los programas prueban cálculos concretos. Los cuantificadores y los límites requieren la demostración escrita.

Para comprobar todo el proyecto de Lean, sigue las instrucciones de la sección 5. Los identificadores de commits en los informes documentan el historial local de investigación. Las publicaciones en GitHub reúnen los archivos en instantáneas y conservan sus rutas relativas. Las fuentes y revisiones están en [research/packets](research/packets/) y [research/reviews](research/reviews/).

## Resultados anteriores

<details>
<summary>Resultados y rondas anteriores (abrir)</summary>

**Visitas en las filas.** [B-347](research/packets/pares_activos/alcance.md) permite escoger un testigo favorable en cada cruce y [B-348](research/packets/variacion_filas/alcance.md) reduce una mejora estricta en $1/e$ a una cota para la variación media. Los dos pasos que faltan y la [corrección de B-349](research/packets/muestras_forzadas/alcance.md) están explicados en la [ronda 30](RONDA_30.md). El [cuaderno](Erdos688.ipynb) reproduce la cuenta condicional y el caso de control que falló.

**Tramos cortos y fases coherentes.** La [ronda 29](RONDA_29.md) compara la energía de las frecuencias exactas con la pérdida y precisa qué se conserva al acortar la ventana por debajo del producto de dos primos. [B-270](research/packets/multiplicador_primos/alcance.md) da una condición suficiente para mejorar $1/e$. [B-273](research/packets/energia_breve/alcance.md) y [B-274](research/packets/ventanas_farey/alcance.md) descartan varias formas de satisfacerla con una selección previa. El [cuaderno](Erdos688.ipynb) reproduce dos perfiles con 174.345 recuentos por parejas idénticos y pérdidas distintas. La parte de Lean no cambia.

**Potencia exacta formalizada.** En la [ronda 28](RONDA_28.md) conseguimos la separación con $\delta=3/e-1$. Para todo $n$ suficientemente grande y $V=10^{-20}n^{-\delta}$, Lean demuestra $`\varepsilon_n^*-\varepsilon_n>V`$. Cada corte de $`[\varepsilon_n^*-V,\varepsilon_n^*)`$ permite cubrir con fracciones y cada elección entera deja más de $40nV$ huecos. [Enunciado](EdgeResult.lean) · [Prueba](research/packets/potencia_limite/informe.md) · [Lectura de los cuantificadores](research/statement_checks/lectura28b/contraste.md). El [método escrito de las copias](research/packets/copias_filas/alcance.md) cubre el intervalo de razón dos requerido por la variante con ternas. El límite de primer orden se mantiene.

**Primera separación cuantitativa formalizada.** En la [ronda 27](RONDA_27.md) comparamos el corte $\varepsilon_n$ del problema con el corte $`\varepsilon_n^*`$ que permite repartir la unidad de cada primo entre sus clases. Para cualquier $\rho>3/e-1$ fijo, [GapProof](GapProof.lean) demuestra que $`\varepsilon_n^*-\varepsilon_n>n^{-\rho}`$ para todo $n$ suficientemente grande. En $`c=\varepsilon_n^*-n^{-\rho}`$ se puede cubrir con fracciones y cada elección de una clase por primo deja más de $n^{1-\rho}$ enteros sin cubrir. [Enunciado con los cuantificadores](GapResult.lean) · [Prueba paso a paso](research/packets/brecha_lean/informe.md) · [Revisión independiente](research/statement_checks/lectura27b/contraste.md). El límite fraccionario también está [demostrado en Lean](GapRange.lean). La cota de la diferencia tiende a cero.

**Qué tamaños se pueden certificar por escrito.** Para $\log n\ge1000$, [B-240](research/packets/efectivo/alcance.md) demuestra $`\varepsilon_n^*-\varepsilon_n>0{,}0007 n^{-(3/e-1)}`$. Para el ejemplo de Lean con $\rho=0{,}10364$ basta $`\log n\ge4\,600\,000`$. La cuenta de ternas de [B-241](research/packets/curvatura/alcance.md) permite tomar $\rho=0{,}067$ desde $\log n\ge1000$. Los umbrales pertenecen a la prueba escrita.

**Qué se pierde al elegir una sola clase.** La [ronda 26](RONDA_26.md) compara los óptimos exactos en el mismo intervalo. [B-228](research/packets/brecha_entera/alcance.md) demuestra por escrito que, para todo $n$ suficientemente grande, el exponente fraccionario supera al entero en más de $`0{,}09520\,n^{-(3/e-1)/2}/\sqrt{\log n}`$. La diferencia mínima garantizada tiende a cero. No se conoce el límite de la diferencia real.

**Dónde tienen que aparecer las parejas.** En el corte $n^{1/e}$, antes de emplear los primos mayores que $n/2$, [B-222](research/packets/paresfinales/alcance.md) exige más de $0{,}53728n/\log n$ huecos. Con todos los primos, si se deja una cantidad $o(n/\log n)$, hace falta cubrir dos sitios distintos con muchos de los primos de la mitad superior. [B-226](research/statement_checks/lectura26b/contraste.md) formaliza la transferencia desde dos perfiles de pesos y [B-230](research/reviews/contraste_compresion/alcance.md) localiza la primera pareja.

**Una vía para mejorar la cota.** [HarmonyTarget](HarmonyTarget.lean) demuestra la transferencia al exponente de un déficit uniforme en una puntuación sobre tres grupos. [HarmonyBarrier](HarmonyBarrier.lean) acota el alcance de esta transferencia. [B-232](research/packets/cinco_primos/alcance.md) describe coincidencias simultáneas de cinco primos que harían falta para concentrar los cruces en la potencia crítica.

**Qué falta al elegir una clase por primo.** La [ronda 25](RONDA_25.md) demuestra en Lean que bastaría una pérdida positiva uniforme al elegir la mejor clase de cada primo superior frente a la unión de las inferiores. [FirstTarget](FirstTarget.lean) establece que un margen $0{,}021651248$ en las bandas indicadas daría $\limsup\varepsilon_n<0{,}3599999999$. [B-214](research/reviews/equilibrio/alcance.md) y [B-216](research/reviews/anclaje_bloques/alcance.md) imponen condiciones de equilibrio y simultaneidad si el coste tiende a cero. No se ha excluido que se cumplan.

**Límite fraccionario.** Si se permite repartir la unidad de cada primo entre sus clases, [B-213](research/packets/capacidad_fina/alcance.md) determina por escrito los dos primeros términos de corrección de $1/e$. La igualdad asintótica es para la relajación y da una cota superior para la elección entera.

**Muestreo y optimización exacta.** Con las clases superiores a $n/\lceil\log_2(n+1)\rceil^2$ libres, [B-206](research/packets/precision_alta/alcance.md) permite reemplazar las restantes por una familia reducida conservando el número óptimo de huecos salvo $o(n/\log n)$. [B-209](research/packets/cola_exacta/alcance.md) permite tomar decisiones exactas en espacio polinómico. [B-215](research/packets/coste_mensaje/alcance.md) describe un modelo distinto con prefijo aleatorio congelado.

**Qué falta para el corte $0{,}36$.** Una cobertura solo puede desperdiciar una fracción $\log(25/9)-1+o(1)$ de los aciertos, medida sobre $n$. [PriceTarget.lean](PriceTarget.lean) demuestra que la condición [Margin](PriceLimit.lean) con parámetro $0{,}033776$ daría $\limsup\varepsilon_n<0{,}35999999$. [B-199](research/packets/comun_precio/alcance.md) reduce por escrito el umbral suficiente a $0{,}031542$ sobre otra familia de elecciones. Ambas cotas inferiores uniformes siguen abiertas.

**Una clase por primo.** La [ronda 24](RONDA_24.md) explica cómo reproducir el valor de una buena cobertura conociendo una fracción decreciente de sus clases. En dos franjas por encima de $1/e$ se ha demostrado una [cota para la cuarta clase más barata](research/reviews/entera_cuarta/alcance.md). La que hace falta controlar es la primera.

**Un criterio para bajar de $1/e$.** [MenuTarget.lean](MenuTarget.lean) prueba en Lean que, si para cada tamaño grande existen las [listas](MenuData.lean) con factor 24, entonces $\limsup\varepsilon_n<0{,}3676258$. Con factor 49 se obtendría $<0{,}3598931$. Falta probar que las listas existen. [La ronda 23](RONDA_23.md) explica también la condición necesaria para cualquier asignación que deje a lo sumo 297 huecos por millón al corte $0{,}36$.

**Muestras de primos.** El [resultado de B-189](research/packets/soporte_critico/alcance.md) permitiría mejorar $1/e$ al demostrar un déficit proporcional en el número de ternas que se pueden formar en una fracción de las muestras con las restricciones indicadas. Es un criterio escrito y revisado. El déficit sigue abierto.

**Once primos en Lean.** A $0{,}36$ y con hasta $n/50000$ huecos, para $n$ grande, [ElevenSets.lean](ElevenSets.lean) exige al menos $n/1200$ grupos distintos de once después de eliminar hasta $K\sqrt n$ posiciones, con $K$ fijo. Hay cuatro primos pequeños en cada grupo. El [contraste](research/statement_checks/lectura21/contraste.md) explica la familia anidada de tamaño al menos $n/1500$ con un umbral más bajo.

**Grupos con un acierto común.** Con hasta $n/50000$ huecos en el corte $0{,}36$, [TenSets.lean](TenSets.lean) exige al menos $n/16000$ grupos de diez primos incluso al retirar $K\sqrt n$ posiciones para cada $K$ fijo y $n$ suficientemente grande. Una [prueba escrita](research/packets/cuatro_once/alcance.md) exige más de $n/7500$ grupos de once en uno de tres cortes. La [ronda 20](RONDA_20.md) detalla las condiciones de producto y el problema de contar posiciones.

**Cruces en el corte 0,36.** [CrossCut.lean](CrossCut.lean) demuestra que encontrar $0{,}029n$ cruces de grado conjunto a lo sumo cuatro entre dos familias disjuntas obliga, para $n$ grande, a dejar al menos $0{,}000098752n$ huecos. La [revisión de los tipos](research/statement_checks/lectura19/contraste.md) delimita la parte que sigue abierta. Los [arcos por fila](research/packets/estructura_filas/alcance.md) restringen la concentración de los cruces cerca de $1/e$.

**Reparación con centros compartidos.** Al pasar del corte $0{,}36$ al $0{,}18$, la [prueba escrita revisada](research/packets/centrodil/alcance.md) eleva el umbral suficiente de huecos por $n/\log n$ de $0{,}30685281\ldots$ a más de $0{,}30721264$. Con la [franja completa](research/packets/alturaoptima/alcance.md) se llega a $0{,}316060$. Se ha [revisado la optimalidad](research/packets/perfiles/alcance.md) dentro del funcional de perfiles. El [teorema formal](DilationNumber.lean) conserva la [hipótesis analítica](DilationLayers.lean). Sigue faltando una asignación inicial con ese número de huecos.

**Potencias de dos y promedios.** Lean ya ha demostrado que la parte II equivale a la convergencia a cero en las [potencias de dos](ScaleSequence.lean) y también a la convergencia a cero del [promedio de los exponentes](ScaleMean.lean). La [ronda 17](RONDA_17.md) explica ambas reducciones y por qué las nuevas condiciones todavía están abiertas.

**Equivalencia sobre los huecos.** Si se consiguen a lo sumo $C n/\log n$ posiciones sin cubrir para algún exponente positivo fijo y algún $C$ fijo en tamaños arbitrariamente grandes, la respuesta a la parte II será negativa. [RepairLimit](RepairLimit.lean) comprueba la equivalencia y [RecycleThreshold](RecycleThreshold.lean) el caso de $0{,}30 n/\log n$ al dividir el exponente por dos. [La ronda 16](RONDA_16.md) distingue la transferencia de la construcción de tales asignaciones, que sigue abierta.

**Redondeo en la mitad superior.** Con todos los primos mayores que $n/2$, para una lista de posiciones prescrita la pérdida al pasar de distribuciones a clases enteras puede superar $n^{1-\delta}$ para cualquier $\delta>0$ fijo. La [construcción revisada](research/packets/todosaltos/alcance.md) no presupone que tales posiciones sean los huecos de los demás primos. La [construcción con una lista común](research/packets/cuatroimpactos/alcance.md) logra además una pérdida entera exacta con las clases inferiores fijas para todos los cortes hasta $n^{1/u}$ cuando $\rho(u)=\kappa/\log n$ y $0<\kappa<55/108$ fijo.

**Cota general de segundo orden.** La [prueba escrita revisada](RONDA_15.md) da $\limsup(\log n)(\varepsilon_n-1/e)<0{,}0548988$. La [deducción en Lean](WeightedLimit.lean) parte de hipótesis explícitas sobre el precio de cada clase y su suma. El [ejemplo de 81 posiciones](UpperGap.lean) separa las coberturas fraccionarias de las enteras en el tramo de primos superior a $n/2$.

**Modelo de centro hasta un cuarto.** Con $\rho(u)=1/\log n$ e $y=n^{1/u}$, si las clases de $n^{0{,}251}<p\le n/4$ deben pasar por un mismo entero de $[0,n]$, la [demostración escrita y revisada](CENTRO_CUARTO.md) da al menos $(0{,}16974726\ldots-o(1))n\log\log n/\log^2 n$ huecos. [ShiftLimit.lean](ShiftLimit.lean) acredita una versión con cambios de clase y estimaciones explícitas como hipótesis. [DenseResult.lean](DenseResult.lean) comprueba el soporte aritmético que permite utilizar dos niveles de distribución.

**Centro exterior.** Si las distancias al centro son los enteros de $(a,a+n]$, con $n^{1+\eta}\le a\le n^{3/2}$ y $\eta>0$ fijo, basta obligar a que las clases de $n^{0{,}12}<p\le n/4$ pasen por ese centro para que queden del orden de $n/u$ huecos en el modelo anterior. La [decimocuarta ronda](RONDA_14.md) determina otras regiones y distingue los teoremas de distribución de las cuentas finitas de [OutsideBalance.lean](OutsideBalance.lean).

**Predicción sin información previa.** Para el corte $0,36$, si se cubre todo, una regla que recibe la respuesta correcta después de cada turno puede acertar en más del **97,88 % de la masa recíproca** de todos los primos, en cualquier orden, para $n$ suficientemente grande. Es una condición sobre coberturas hipotéticas. La [undécima ronda](RONDA_11.md) distingue la [prueba escrita por niveles](research/packets/precios/alcance.md) de la [garantía finita de la primera regla en Lean](ForecastChoice.lean). La [regla por niveles](TierResult.lean) se ha verificado también en su versión finita, como se describe en la [duodécima ronda](RONDA_12.md).

**Centros por intervalos de primos altos.** Si $c$ tiende a $1/e$ y la fracción de huecos tiende a cero, los primos de $n^{0,70}$ a $n^{0,85}$ que se puedan explicar por listas de tamaño fijo de centros comunes dentro de cada intervalo tendrían masa recíproca tendente a cero. Las listas pueden cambiar en cada uno de los $\lceil n^{0,04}\rceil$ intervalos de cada bloque diádico. Véanse la [prueba escrita](research/packets/dilataciones/informe.md) y la [revisión independiente](research/reviews/intervalosaltos/informe.md).

**Una propuesta por primo con correcciones.** Para el corte $0,36$, si se cubre todo, una regla que recorre los primos bajos en orden puede acertar en más del **93,33 % de la masa recíproca** de esos primos con una única propuesta cada vez. Utiliza un mensaje corto preparado al ver la asignación y las respuestas anteriores. Con hasta $n/50000$ huecos se alcanza más del 92,91 %. La [décima ronda](RONDA_10.md) y la [revisión independiente](research/reviews/univalor/informe.md) precisan el alcance asintótico y la contabilidad de las correcciones. Se sigue sin saber si tales asignaciones existen.

**Condición del ciclo de catorce.** En $0,36$, si quedan a lo sumo $n/50000$ huecos, [Lean](RampResult.lean) exige catorce posiciones consecutivas en un ciclo, con dos primos comunes por paso y 28 primos distintos. Las posiciones no tienen que ser enteros consecutivos. La [novena ronda](RONDA_09.md) explica el argumento y por qué falta otra obstrucción.

**Elecciones al azar.** Supongamos que se propone una clase aleatoria por primo mayor que la raíz. Para $n$ suficientemente grande, con alta probabilidad cualquier asignación que deje a lo sumo $n/50000$ huecos al corte $0,36$ tendría que cambiar más del 96,87 % de la masa recíproca de esos primos. La [prueba escrita](research/packets/adaptativa/informe.md) pasó [una revisión entre familias](research/reviews/retencion/informe.md). Si la propuesta uniforme abarca **todos los primos admisibles**, el [resultado de la décima ronda](research/packets/universales/informe.md) exige cambiar más del 97,85 % de la masa de esos primos. Las elecciones excepcionales siguen siendo posibles en esta estimación.

**Cota de segundo orden.** El [análisis de la cobertura fraccionaria](concentracion/ronda5/capacidad_geometrica.md) da por escrito $\varepsilon_n\le1/e+(0.05506+o(1))/\log n$. Para un millón de enteros, el [test por pesos](concentracion/ronda5/capacidad_finita.py) exige $y\le156$ si se emplean los primos $y<p\le n$. El test no garantiza una cobertura en ese corte.

**Tres centros.** Para el corte $9/25$, si cada primo admisible hasta $\sqrt n$ elige la clase de uno de tres centros comunes de $[0,n]$, queda sin cubrir al menos el **0,9671495 %** de los enteros para $n$ suficientemente grande. Los primos mayores pueden elegir libremente. [FewColors.lean](FewColors.lean) incluye las garantías para uno, dos, tres y cuatro centros.

**Ocho primos sin repeticiones.** En el corte $0.36$, aun con hasta $n/50000$ huecos, [EightMatching.lean](EightMatching.lean) exige más de $n^{0.36007}/2000000$ posiciones distintas con ocho primos cada una, todos entre $n^{0.36007}$ y $\sqrt n$, sin reutilizar los elegidos.

**Red de cuadrículas.** Aun con hasta $n/50000$ huecos en $0.36$, en cada posición de una misma red aparecen [cuatro cuadrículas](GridStar.lean) de nueve puntos que solo se cortan en ella. La red de contactos entre filas [conserva un ciclo](GridCycle.lean) tras borrar hasta $n/250000$ aristas. La [octava ronda](RONDA_08.md) muestra qué está demostrado y qué haría falta para descartar la cobertura.

**Progresiones y ciclos.** Si se permiten primos repetidos entre posiciones, [ReturnFive.lean](ReturnFive.lean) exige al menos una constante por $n^{4/7}$ orígenes de dos progresiones de tres puntos. En cada uno de los cinco puntos hay ocho aciertos pequeños. Las dos progresiones pueden tener saltos de escalas muy distintas. La [prueba escrita](concentracion/ronda7/nucleo.md) alcanza más de $n^{0.59751489}$ posiciones bajo cobertura completa y más de $n^{0.59741573}$ con hasta $n/50000$ huecos. También exige ciclos de coincidencias en las mismas posiciones. La [séptima ronda](RONDA_07.md) separa estas condiciones de las que requieren fases aleatorias.

**Pérdida de capacidad.** [LossTest.lean](LossTest.lean) demuestra una pérdida de al menos $n^{0.932}/(1048576\log^2 n)$ aciertos repetidos en $0.36$. La [prueba escrita](concentracion/ronda6/redundancia.md) obtiene una constante por $n^{0.96}/\sqrt{\log n}$. La [sexta ronda](RONDA_06.md) explica por qué hace falta un coste mayor y qué restricciones se han verificado.

**Residuos arbitrarios.** [BandSparse.lean](BandSparse.lean) prueba que en $0.36$ harían falta más de $n^{0.752}$ posiciones con tres aciertos hasta la raíz, dos de ellos hasta $n^{0.388}$. Si faltan esas posiciones, quedan al menos $27n/200000$ enteros sin cubrir para $n$ grande. [CriticalMiddle.lean](CriticalMiddle.lean) demuestra que cualquier cobertura para $c=0.36$ y $n$ suficientemente grande exigiría más de $n^{0.723}$ puntos críticos con $5\le d<n^{0.139}$ aciertos de primos de hasta $\sqrt n$. Con la otra reducción, [FixedUnion.lean](FixedUnion.lean), bastaría una unión local de tamaño $L/8$. [TripleUnion.lean](TripleUnion.lean) verifica una cota de tamaño al menos $L^{3/4}/(128(2\log L)^{2/3})$. Ambos caminos conservan un paso abierto.

**Primos grandes y centros.** La [prueba escrita de los 30 centros](concentracion/ronda3/treinta.md) deja completamente libres los primos pequeños. Si todos los mayores que $\sqrt n$ eligen la clase de alguno de 30 centros comunes en $[0,n]$, hay más de $10^{-5}n$ huecos para $c=0.36$ y $n$ suficientemente grande.

**Cerca de la capacidad.** [OverlapAgreement.lean](OverlapAgreement.lean) compara las redundancias de grupos distintos. [JointBands.lean](JointBands.lean) prueba que, para cortes que tienden a $1/e$ y con $o(n)$ huecos, dos franjas a ambos lados de la raíz necesitarían más de $n^{0.7927}$ puntos con más de $K$ aciertos por franja para todo $K$ fijo.

Bajo la raíz, [PackResult.lean](PackResult.lean) permite comparar varias familias a la vez y llega a cualquier exponente menor que $(9-13/e)/5=0.84351345\ldots$. El [método del determinante](concentracion/ronda5/determinantelocal.md) lo eleva por escrito a todo exponente menor que $2-3/e=0.89636167\ldots$. La [quinta ronda](RONDA_05.md) distingue qué familias se pueden comparar en cada caso.

**Construcciones.** [Exact71.lean](Exact71.lean) prueba $\varepsilon_{71}=\log 3/\log 71$. La [construcción con centro hasta un sexto](concentracion/ronda3/cadenas.md) obtiene por escrito $\varepsilon_n\ge1/\rho^{-1}(1.1167/\log n)$ para $n$ suficientemente grande, donde $\rho$ es la función de Dickman. Ese exponente sigue tendiendo a cero. [La cuarta ronda](RONDA_04.md) explica qué parte depende de pruebas analíticas y qué parte se ha verificado por ordenador.

Para el modelo de centro medio hasta un sexto, la [revisión de la cuenta de cadenas](research/packets/transferencia/resultados.md) propone $1,130513712$ en lugar de $1,1167$ con más tipos de distancias. La transferencia depende de resultados analíticos externos y todavía no se ha formalizado. El [dual](research/packets/dual/dual.md) corresponde exclusivamente a ese modelo.

</details>

## Cómo seguimos la investigación

[Estado y objetivos](docs/STATE.md) · [Procedimiento](autoresearch.md) · [Registro de encargos](docs/research/priority-state.json) · [Mapa de lemas](research/maps/688_map.md) · [Diario](research/journal.md) · [Antecedentes](research/prior_work/688.md)

Cada investigador mantiene [su hoja de trabajo](research/pares/README.md), comparte las objeciones directamente con los demás y elige una pregunta o una revisión independiente. El manuscrito queda reservado para cuando estén cerradas las dos preguntas de Erdős. No se necesita un servidor ni la aprobación manual de cada entrega. El [archivo de las primeras rondas](research/historial/entregas.json) conserva las notas anteriores a la migración. El recuento de tareas carece de una interpretación como porcentaje de solución del problema.

| Tarea | Estado matemático |
|---|---|
| B-01 · Exceso de solapamiento | Se han verificado pérdidas sublineales y condiciones de coincidencia simultánea. Se exigen progresiones y ciclos entre las mismas coincidencias. |
| H-01 · Cota 0,36 | Se han demostrado varias implicaciones suficientes. Falta demostrar alguna de sus hipótesis o encontrar otra vía. |
| C-01 · Límite cero | Se verificó la equivalencia del enunciado cuantificado con el límite. No se ha decidido si el límite es cero. |

## 1. Qué hay que demostrar

Para $n\ge 2$ y $c>0$, escribimos $`P_c(n)=\{p\text{ primo}:n^c<p\le n\}`$. Se elige una clase $a_p$ por primo. Sea $C(n,c)$ la existencia de una elección que cubra todos los enteros de $[1,n]$. El parámetro $\varepsilon_n$ es el supremo de los exponentes admisibles, con la convención de la formalización para el conjunto vacío.

* **Parte I.** Dar una escala explícita y significativa $f(n)$ tal que $\varepsilon_n=\Theta(f(n))$.
* **Parte II.** Decidir si $\varepsilon_n=o(1)$. La vía afirmativa exige probar que para cada $c>0$ existe $N(c)$ tal que para todo $n\ge N(c)$ y **toda** elección de residuos queda al menos un entero sin cubrir. La vía negativa exige un $c>0$ fijo y coberturas para una sucesión no acotada de $n$.

La equivalencia de la formulación afirmativa con el límite usa monotonía en $c$. Si falla la cobertura en $c$, el supremo es a lo sumo $c$. Para obtener una desigualdad estricta de tamaño arbitrario se puede aplicar el resultado a la mitad de la tolerancia. Una cobertura en $c$ da supremo al menos $c$. Las excepciones iniciales no afectan al límite.

**Control finito.** Para $n=43$, el buscador encuentra una cobertura con los primos desde 3. Con los primos desde 5 la suma de $\lceil43/p\rceil$ es 41. Por tanto $\varepsilon_{43}=\log(3)/\log(43)$, aunque ese exponente ya excluye el 3. Lean comprueba el certificado y la suma. El argumento sobre el supremo es matemático y queda fuera de ese certificado.

## 2. Punto de partida y fuentes

| Resultado | Evidencia y alcance |
|---|---|
| Estado abierto | [Catálogo, fila 688](https://github.com/teorth/erdosproblems/blob/eeeb1b330ac5df88a13f36d50a7042017c396635/data/problems.yaml) y [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/688.lean). La etiqueta de enunciado formalizado no certifica una solución. La [ficha directa](https://www.erdosproblems.com/688) y el foro rechazaron el acceso HTTP. La búsqueda adicional en arXiv y GitHub no encontró una solución completa. |
| $\varepsilon_n\gg\log\log\log n/\log\log n$ | Cota atribuida a Erdős, 1980, p. 106. [Formalización enlazada por DeepMind](https://github.com/google-deepmind/formal-conjectures/pull/9201) y [código](https://github.com/acikgozibrahim032-hub/erdos688-lean4-proof/blob/2c9ca928313831847caa1e32aeb1621cdc87975b/proofs/lower_bound.lean). Es una cota inferior que tiende a cero. |
| $\limsup\varepsilon_n\le 1/e$ | [Código Lean externo](https://github.com/acikgozibrahim032-hub/erdos688-lean4-proof/blob/fd931df10117ffc629fdbb69bc970b7a485ff142/proofs/upper_bound.lean) y [ejecución de CI](https://github.com/acikgozibrahim032-hub/erdos688-lean4-proof/actions/runs/47493751356). La demostración propia está en [Baseline.lean](Baseline.lean). Los enlaces externos sirven de referencia. |
| Casos finitos | [Certificados para 3 a 100](https://github.com/ZeroxLeVrai/erdos-688-lean-proof). Una cobertura da factibilidad. Para declarar optimalidad hay que excluir el siguiente corte. Una búsqueda que agota su tiempo queda inconclusa. |

## 3. Primer experimento matemático

Una clase módulo $p$ cubre a lo sumo $\lceil n/p\rceil$ enteros. Para $0<c<1$ fijo, Mertens y $\pi(n)=o(n)$ dan la condición necesaria

```math
1\le \frac{1}{n}\sum_{p\in P_c(n)}\lceil n/p\rceil
=\log(1/c)+o(1).
```

Esto explica la constante $1/e$. Para mejorarla interesa cuantificar cuántas incidencias se pierden por solapamiento. Las [notas de una formalización previa](https://github.com/acikgozibrahim032-hub/erdos688-lean4-proof/blob/main/notes/erdos688_analysis.md) identifican el riesgo de concentración. No se asume que sus afirmaciones de imposibilidad cubran todas las técnicas.

Sea $Q=P_c(n)\cap[1,\sqrt n]$ con $0<c<1/2$. Para cada $m$, sean $t_m$ el número total de clases que lo cubren y $d_m$ el número que procede de $Q$. Para un entero $K\ge1$ definimos

```math
T=\sum_{m=1}^n d_m(d_m-1),\qquad
E_K=\sum_{m=1}^n(d_m-K)_+(d_m-1)_+,\qquad x_+=\max(x,0).
```

**Verificado localmente en Lean.** Si hay cobertura, entonces
```math
T\le K\left(\sum_m t_m-n\right)+E_K.
```
En cada punto se tiene $d_m\le t_m$ y $t_m\ge1$. Si $d_m\le K$, los pares ordenados cuestan a lo sumo $K(t_m-1)$. Si $d_m>K$, la parte que falta está acotada por el sumando de $E_K$. Esta desigualdad se aplica incluso a módulos compuestos.

**Límite verificado en Lean.** [PairLimit.lean](PairLimit.lean) comprueba el límite uniforme de los pares para el corte 9/25. [MassLower.lean](MassLower.lean) y [Capacity.lean](Capacity.lean) dan cotas unilaterales. Cada par ordenado de primos distintos de $Q$ prescribe por el teorema chino del resto una clase módulo $pq$, con $n/(pq)+O(1)$ representantes. El error total es $O(\pi(\sqrt n)^2)=o(n)$, uniforme en los residuos. La diagonal se elimina porque $\sum_{p>n^c}p^{-2}=o(1)$. Así,

```math
\frac{T}{n}=\left(\sum_{p\in Q}1/p\right)^2+o(1)
=\log^2(1/(2c))+o(1).
```

Como $\sum_m t_m/n\le\log(1/c)+o(1)$, **toda cobertura** con $c=9/25$ y $K=4$ obligaría a

```math
E_4/n \ge \log^2(25/18)-4(\log(25/9)-1)+o(1)
=0.021309931889\ldots+o(1).
```

**Hipótesis por investigar.** Bastaría probar $E_4\le 0.020n$ uniformemente para todas las elecciones y todo $n$ suficientemente grande. Una versión restringida a supuestas coberturas también bastaría. Se obtendría $\limsup\varepsilon_n\le0.36$. La cifra 0.020 deja margen estricto y no procede de un ajuste a ejemplos. El objetivo completo sigue exigiendo todos los $c>0$.

**Riesgo principal.** Contar pares no basta. Un punto de multiplicidad $d$ aporta $d(d-1)$ pares y solo $d-1$ incidencias redundantes. Tampoco cabe suponer que $d$ esté acotado, pues todas las clases pueden pasar por el mismo punto. Además, tres primos mayores que $n^{0.36}$ tienen producto mayor que $n$. El error de una unidad por triple deja de ser sumable a escala $o(n)$. El problema difícil del primer hito es controlar la concentración agregada. Si falla la cota uniforme para elecciones arbitrarias, hay que estudiar si los ejemplos extremos dejan huecos por otra razón.

## 4. Equipos y controles de formalización

Los cuatro participantes trabajan entre pares. El enunciado, las hipótesis, el grafo de dependencias y los dictámenes son comunes. La integración técnica se acuerda en cada entrega y puede cambiar de manos. Las tablas siguientes registran la distribución histórica de funciones en las primeras rondas.

| Ronda | Agente | Entrega concreta | Criterio de revisión |
|---|---|---|---|
| 1 | A · Análisis | Formalizar la doble cuenta del teorema chino del resto y aislar las dos estimaciones de Mertens | Error independiente de los residuos, pares ordenados y diagonal explícita |
| 1 | B · Construcciones | Maximizar $E_4$ con residuos alineados, por bloques y por búsqueda exacta. Medir también huecos y redundancia | Entregar residuos reproducibles. Distinguir una obstrucción a la hipótesis auxiliar de un contraejemplo a la parte II |
| 1 | C · Lean y auditoría | Conectar las listas de Overlap.lean con los primos de Mathlib y demostrar la equivalencia del supremo con el objetivo cuantificado | Revisar corte estricto, ausencia de duplicados, conjunto vacío y axiomas |
| 2 | Codex · Concentración | Proyecciones aritméticas, criba y centros variables | Pruebas escritas y márgenes racionales independientes |
| 2 | Codex · Primos | Energía, solapamiento forzoso y transferencia de las clases a cada fila | Pruebas finitas y asintóticas en Lean |
| 2 | Codex · Supremo | Límites de bandas, centros, suma de suelos y revisión de criba | Comprobación en Lean y segundo cálculo independiente |
| 2 | Claude Code · Dos consultas | Contrastar el uso de momentos y buscar una vía por filas | Las propuestas se revisan y se formalizan localmente |
| 2 | Orquestador | Coordinar, integrar y formalizar las reducciones de concentración y unión | Recompilación, auditoría de axiomas y aceptación en Kanvas |
| 3 | Astra 6.3 · Unión | Incidencias, concentración por clases, fases y curvas | Estimaciones uniformes y recuentos independientes |
| 3 | Astra 6.3 · Intervalos | Construcciones, restricciones de compatibilidad y primos grandes | Verificación de las constantes y las hipótesis de criba |
| 3 | Astra 6.3 · Proyecciones | Lemas Lean, emparejamientos y obstrucciones por paridad | Control de residuos, certificados racionales y auditoría de Lean |
| 3 | Orquestador | Pruebas sobre ternas, fibras y puntos críticos, pesos para el centro y revisión de entregas | Auditoría limpia, cuaderno ejecutado y revisión de Kanvas |
| 4 | Astra 6.3 · Unión | Curvas, predicción y uniformidad de lisos de orden fijo | Revisión del modelo y de la jerarquía de parámetros |
| 4 | Astra 6.3 · Intervalos | Clases grandes, modelo de lisos y cadenas hasta seis posiciones | Revisión de hipótesis y dos certificados |
| 4 | Astra 6.3 · Proyecciones | Cuarto momento, dispersión, transferencia a hipergrafos y comprobación independiente | Auditoría separada del coste y del paso al emparejamiento |
| 4 | Orquestador | Formalización de la coincidencia y del soporte común, pesos de dos paridades, revisión e integración | Auditoría de Lean, verificación de tablas, cuaderno y Kanvas |

En paralelo lógico, la traducción por el teorema chino del resto da otra vía. Para $M=\prod_{p\in P_c(n)}p$ existe $b$ con $b\equiv-a_p\bmod p$. La cobertura equivale a que los $n$ enteros $b+1,\ldots,b+n$ tengan cada uno algún factor común con $M$. Esto permite estudiar huecos entre enteros coprimos con ese producto. Las [técnicas de cobertura para grandes huecos primos](https://arxiv.org/abs/1412.5029) son una referencia para buscar construcciones. Hay que justificar expresamente cualquier uso de primos pequeños, que aquí están prohibidos.

**Regla de integración.** Cada entrega registra el enunciado exacto, su estado (conjetura, cálculo, prueba escrita, verificado en Lean o refutado), las dependencias, el archivo reproducible y la revisión independiente. Quien integra la entrega comprueba que las piezas encajan, recompila y revisa los axiomas. Una cota condicional conserva sus hipótesis en el estado compartido. Se coordina una sola escritura de la versión conjunta y del cuaderno para evitar que dos entregas se sobrescriban.

**Fundamento de la metodología.** [LeanMarathon](https://arxiv.org/abs/2606.05400) separa revisión de enunciados y resolución de lemas, con un plan compartido en Lean. En este proyecto los participantes asumen esas funciones de forma rotativa. Sus pruebas parten de resultados matemáticos ya obtenidos. [Aristotle](https://arxiv.org/abs/2510.01346) realimenta la descomposición informal con los resultados del verificador. [Huang y Yang](https://arxiv.org/abs/2507.15855) estudian ciclos de revisión y corrección. [Chung, Du y Wesley](https://arxiv.org/abs/2608.23691) documentan la exploración de construcciones mediante múltiples agentes. La combinación aquí propuesta es una decisión de diseño para este problema abierto.

## 5. Ejecución y límites

El proyecto usa Lean 4.36.0, Mathlib v4.36.0 y Python 3.11 o posterior con NumPy para el control espectral de los ciclos. En el entorno de trabajo las dependencias ya están instaladas. Para reproducir la auditoría, desde la raíz de la carpeta, ejecuta `bash verificar.sh`. El script compila con Lake, vuelve a comprobar cada módulo con los avisos de Lean tratados como errores, revisa los axiomas de los teoremas públicos y ejecuta los experimentos. Lake puede sugerir la nueva sintaxis de módulos para importaciones de Mathlib.

En una máquina nueva, instala [Elan](https://lean-lang.org/install/) y Git. Se necesita conexión para descargar las dependencias y suficiente espacio en disco. El archivo comprimido incluye las fuentes y el manifiesto con las revisiones fijadas. Para descargar únicamente la caché necesaria y comprobar las pruebas, ejecuta desde la carpeta extraída

~~~sh
lake exe cache get Mathlib.Combinatorics.SimpleGraph.Acyclic Mathlib.Combinatorics.SimpleGraph.DegreeSum Mathlib.Analysis.SpecialFunctions.Pow.Real Mathlib.Analysis.Asymptotics.Defs Mathlib.Data.Nat.ModEq Mathlib.Data.Nat.Prime.Defs Mathlib.Order.LiminfLimsup Mathlib.NumberTheory.LSeries.WeakPNT Mathlib.Analysis.SpecialFunctions.Integrals.Basic Mathlib.Combinatorics.Additive.Corner.Roth Mathlib.Analysis.LocallyConvex.Separation Mathlib.Topology.Order.Compact Mathlib.Analysis.Convex.Topology
bash verificar.sh
~~~

El [cuaderno](Erdos688.ipynb) funciona por separado y reproduce el lema inicial de Lean, los ejemplos de 43 y 71, el barrido de residuos alineados y una selección de experimentos de las distintas rondas. Las pruebas asintóticas requieren el proyecto completo. Los [ejemplos de uniones pequeñas](concentracion/ronda2/union/ejemplos/README.md) incluyen residuos comprimidos que `verificar.sh` vuelve a leer y contar. La búsqueda original en C++17 es opcional. El cuaderno está en el espacio de trabajo local. No se creó una copia remota en Colab.

Claude Code se configuró con `claude-opus-5-6` en las dos primeras rondas. Los registros de uso mencionan también `claude-opus-5-5`, por lo que la atribución exclusiva a 5.6 no está confirmada. En las rondas tercera a séptima participaron tres agentes GPT-6.3 Astra. Las rondas octava y novena utilizaron el seguimiento de Orca y las comprobaciones de Mining Science Erdős Swarm. La organización actual sigue el [procedimiento de investigación](docs/research/agent-procedure.md) y no requiere estos servicios. Los informes indican qué resultados han pasado revisión entre familias. La verificación de Lean se hizo localmente.

## Archivo de rondas

<details>
<summary>Rondas 1–33, formalización y cuaderno</summary>

[**Ronda 33**](RONDA_33.md) · [Ronda 32](RONDA_32.md) · [Ronda 31](RONDA_31.md) · [Ronda 30](RONDA_30.md) · [Ronda 29](RONDA_29.md) · [Ronda 28](RONDA_28.md) · [Ronda 27](RONDA_27.md) · [Ronda 26](RONDA_26.md) · [Ronda 25](RONDA_25.md) · [Ronda 24](RONDA_24.md) · [Ronda 23](RONDA_23.md) · [Ronda 22](RONDA_22.md) · [Ronda 21](RONDA_21.md) · [Ronda 20](RONDA_20.md) · [Ronda 19](RONDA_19.md) · [Ronda 18](RONDA_18.md) · [Ronda 17](RONDA_17.md) · [Decimosexta ronda](RONDA_16.md) · [Decimoquinta ronda](RONDA_15.md) · [Decimocuarta ronda](RONDA_14.md) · [Decimotercera ronda](RONDA_13.md) · [Duodécima ronda](RONDA_12.md) · [Undécima ronda](RONDA_11.md) · [Décima ronda](RONDA_10.md) · [Novena ronda](RONDA_09.md) · [Octava ronda](RONDA_08.md) · [Séptima ronda](RONDA_07.md) · [Sexta ronda](RONDA_06.md) · [Quinta ronda](RONDA_05.md) · [Cuarta ronda](RONDA_04.md) · [Tercera ronda](RONDA_03.md) · [Segunda ronda](RONDA_02.md) · [Primera ronda](RONDA_01.md) · [Auditoría de Lean](AUDITORIA.md) · [Plan LeanMarathon](LEANMARATHON.md) · [Cuaderno](Erdos688.ipynb)

</details>
