# Estado matemático del problema 688

**Versión 179 · 28 de diciembre de 2026.** Ambas preguntas siguen abiertas. La mejor cota general de primer orden verificada aquí es $\limsup \varepsilon_n\le 1/e=0{,}36787944\ldots$. No hemos probado $0{,}36$.

## Enunciado que manda

Dado un entero $n\ge 2$, para cada primo $n^c<p\le n$ se elige una clase módulo $p$. Sea $\varepsilon_n$ el supremo de los exponentes positivos $c$ que permiten cubrir todos los enteros de $[1,n]$, con valor cero si no hay ninguno. El extremo inferior es estricto. Para la **parte I** se busca el orden de magnitud. La **parte II** pregunta si el límite es cero. Una prueba afirmativa debe excluir, para cada $c>0$ fijo y todo $n$ suficientemente grande, **todas** las asignaciones. Para refutarla basta conseguir coberturas para un $c>0$ fijo en tamaños arbitrariamente grandes.

[Problema original](https://www.erdosproblems.com/688) · [Enunciado y equivalencia en Lean](../RealBridge.lean) · [Revisión de los cuantificadores](../research/statement_checks/parte-II.md) · [Fuentes y casos pequeños](../README.md#2-punto-de-partida-y-fuentes).

## Qué se puede usar

| Alcance | Resultado y dependencia |
|---|---|
| Formalizado | La [cota general](../Baseline.lean) y la equivalencia de II con el límite en [potencias de dos](../ScaleSequence.lean). Comprobar siempre el tipo de la declaración en su fuente. |
| Formalizado con hipótesis | La [transferencia](../DilationNumber.lean) convierte pocos huecos en una cobertura tras bajar el corte. Requiere [Estimates](../DilationLayers.lean). La [lectura independiente](../research/statement_checks/lectura18/contraste.md) conserva esta hipótesis. |
| Revisión matemática escrita | [B-139](../research/packets/centrodil/alcance.md) y [B-140](../research/packets/franjadiv/alcance.md) bajo los resultados externos citados. Con el cambio $0{,}36\to0{,}18$, el umbral suficiente para el número de huecos por $n/\log n$ supera $0{,}307212$. |
| Revisión matemática escrita | [B-241](../research/packets/curvatura/alcance.md) prueba para $\log n\ge1000$ que $\varepsilon_n^*-\varepsilon_n>n^{-0{,}067}$ y hay más de $n^{0{,}933}$ huecos en todo corte $c\ge\varepsilon_n^*-n^{-0{,}067}$. La estimación general (1) tiene escala $n^{-(3/e-1)/2}/\sqrt{\log n}$. |
| Revisión matemática escrita | [B-240](../research/packets/efectivo/alcance.md) da $\varepsilon_n^*-\varepsilon_n>0{,}0007\,n^{-(3/e-1)}$ para $\log n\ge1000$ y el ejemplo de B-236 con $\rho=0{,}10364$ desde $\log n\ge4\,600\,000$. |
| Formalizado | [B-249](../research/packets/precio_movil/alcance.md) da $-12\le(F-1/e)\log n\le6$ para $n>1$ y $n/P^3>n^{-(3/e-1)}/4\,000\,000$ eventualmente, con $P=n^F$. |
| Formalizado | [B-248](../research/packets/franja_movil/alcance.md) da más de $n^2/(2\cdot10^{10}P^3)$ huecos en $(P,n]$ para toda elección y todo $n$ suficientemente grande. |
| Formalizado | [B-246](../research/packets/criba_cuadrado/alcance.md) da la desigualdad $HB+D^4$ para $1\le D\le A$. [B-247](../research/packets/masa_criba/alcance.md) la convierte en $16H/\log H$ para el número de primos de $(A,A+H]$ si $\log H\ge8$ y $H\le A$. |
| Cálculo entero y revisión matemática | [B-320](../research/packets/buscar_trece/alcance.md) da $L(n)=13$ en 3727, 3733–3739 y 3761–3888, $11\le L(n)\le13$ en 2477–3888 y con B-308, B-313 y B-314 da $L(n)=11$ en 1871–2502. |
| Cálculo entero revisado | [B-323](../research/packets/precios_filas/alcance.md) excluye el 17 hasta 3942. En 3931 falla para todos los pesos no negativos el criterio sin condicionar con descuentos independientes por fila en orden creciente. |
| Formalizado | [B-326](../research/packets/once_lean/alcance.md) establece $\varepsilon_n=\log 11/\log n$ y la condición estricta en 1871–2502. |
| Formalizado | [B-322](../research/packets/tablas_lean/alcance.md) establece $\varepsilon_n=\log 7/\log n$ y la condición estricta en 733, 734 y 739–1290, con cobertura desde el 7 en 739–2477 y desde el 11 en 1871–2477. |
| Formalizado | [B-319](../research/packets/siete_lean/alcance.md) da $\varepsilon_n=\log 7/\log n$ y la condición estricta en 733, 734 y 739–906. Demuestra además la existencia desde 5 en 239–738. |
| Formalizado | [B-317](../research/packets/arbol_bits/alcance.md) con B-310 y B-311 da $\varepsilon_n=\log 5/\log n$ y la condición estricta, de 239 a 630. |
| Cálculo entero y revisión matemática | [B-315](../research/packets/intermedio_siete/alcance.md) da $2\cdot24!$ vectores de corte 7 en 734 y $j(733\#/5\#)=735$. Se obtiene $L(734)=7$ y $L(n)=5$ en 735–738. |
| Cálculo entero y revisión matemática | [B-316](../research/packets/puente_siete/alcance.md) permite cubrir con el 7 en 907–1870 y obliga a una terna en las seis primeras clases. Con B-306 y B-313 se tiene $L(n)=7$ en 739–1290. |
| Formalizado | [B-311](../research/packets/precios_bits/alcance.md) con B-310 da $\varepsilon_n=\log 5/\log n$ y la condición estricta, de 239 a 598. |
| Cálculo entero y revisión matemática | [B-314](../research/packets/cuatro_trece/alcance.md) implica $N_{13}\ge2503$. Con B-308 y B-313, $L(n)=11$ en 1871–2477. En particular el 11 es óptimo en el tamaño 2477 del dictamen de Ameztoy. |
| Cálculo entero y revisión matemática | [B-312](../research/packets/arbol_grande/alcance.md) da el primer corte 7 en 733. $L(n)=5$ para los 494 tamaños de 239 a 732 y $L(733)=7$. |
| Cálculo entero y revisión matemática | [B-313](../research/packets/once_trece/alcance.md) mejora con B-308 a $1291\le N_{11}\le1871$, $N_{13}\ge2411$ y $L(n)=11$ en 1871–2410. Las elecciones centrales de tres primos en 1321 y 2477 admiten continuación fraccionaria. |
| Cálculo entero y revisión matemática | [B-308](../research/packets/testigos_once/alcance.md) da $1223\le N_{11}\le1871$, $L(n)=11$ en 1871–2236 y $11\le L(n)\le13$ en 2237–2477. |
| Formalizado | [B-310](../research/packets/mascara_primos/alcance.md) da el corte 5 para 239–682, 7 en 733 y 11 en 1879, como cotas inferiores. [CoverCut](../CoverCut.lean) deduce el supremo estricto al añadir la exclusión del siguiente primo. |
| Cálculo entero y revisión matemática | [B-306](../research/packets/testigos_siete/alcance.md) da $L(n)=7$ en 733 y en 739–906. El primo 11 como corte deja al menos cuatro huecos en todo 11–906. |
| Cálculo entero y revisión matemática | [B-309](../research/packets/ramas_cortas/alcance.md) da $L(n)=5$ en 599–630. Para el prefijo central de 599, exigir una sola clase del 17 elimina todas las continuaciones fraccionarias. |
| Cálculo entero y revisión matemática | [B-307](../research/packets/tabla_fija/alcance.md) da $L(n)=5$ en 239–598. La mezcla de 599 sobrevive a los precios para un prefijo de tres primos. |
| Revisión matemática escrita | [B-324](../research/packets/descuento_general/alcance.md) da unión de densidad positiva para perfiles de fase real en bandas fijas de exponentes entre $1/2$ y $1$ bajo los supuestos de masa y coste. (2) requiere $a>1/(e-1)$ para mejorar la cota. |
| Formalizado con hipótesis | [B-341](../research/packets/septima_lean/alcance.md) deduce de `Cubes` más de seis huecos por millón al corte $0{,}35999$ y $\limsup\varepsilon_n\le0{,}35999$. Falta probar `Cubes`. |
| Formalizado con hipótesis | [B-356](../research/packets/umbral_general_lean/alcance.md) parte de $0<\delta\le F_{a,b}$. Si $a>(1-\delta)/(e-1)$ deduce una mejora estricta en $1/e$. La premisa en las franjas pertinentes sigue abierta. |
| Formalizado con hipótesis | [B-363](../research/packets/divisor_fijo_lean/alcance.md) prueba la identidad exacta mediante el divisor fijo y reduce la mejora a una minoración uniforme para un solo cardinal $\lfloor tM\rfloor$. |
| Formalizado con hipótesis | [B-369](../research/packets/tuplas_lean/alcance.md) obtiene $E<0.367873$ bajo una de dos hipótesis de densidad o diámetro de tuplas admisibles. |
| Revisión matemática escrita | [B-377](../research/packets/entropia_maximo/alcance.md) obtiene recuperación en media con dos nodos por control y separa el régimen de dos órdenes de intervalos largos. Sigue abierta la densidad mínima. |
| Revisión matemática escrita | [B-376](../research/packets/relaciones_enteras/alcance.md) reconstruye clases a partir de ventanas largas de transformadas y construye relaciones de altura uno aun con una unión grande. |
| Revisión matemática escrita | [B-375](../research/packets/desviacion_negativa/alcance.md) acota los picos de visitas después de retirar un sitio de cada clase y distingue el grado de los detectores de la ocupación. |
| Revisión matemática escrita | [B-371](../research/packets/filas_modulo_q/alcance.md) reduce a cuatro los vecinos en cada uno de los dos dominios de B-362 y contrasta el coste de todas las proyecciones. |
| Revisión matemática escrita | [B-373](../research/packets/terceros_segmentos/alcance.md) excluye el tercer segmento en cada arista seleccionada con dos pasos primarios y tres sitios distintos, bajo la hipótesis escasa de B-365. |
| Revisión matemática escrita | [B-374](../research/packets/divisores_completos/alcance.md) extiende la condición de un mismo intervalo a todos los $d\le M^{3/20}$ con un número acotado de factores y prescribe el perfil de una subfamilia. |
| Revisión matemática escrita | [B-372](../research/packets/cocientes_sin_excepciones/alcance.md) reúne los mínimos de los cocientes para todos los primos en un mismo intervalo y conserva las condiciones de media. |
| Revisión matemática escrita | [B-370](../research/packets/optimo_anidado/alcance.md) añade cadenas de potencias en una misma traslación y distingue extensiones comunes de las dependientes del sitio. |
| Revisión matemática escrita | [B-365](../research/packets/segmentos_propios/alcance.md) conserva una proporción de los encuentros a escalas propias y acota el rango por grupos con incidencias auxiliares. |
| Revisión matemática escrita | [B-364](../research/packets/menores_centrales/alcance.md) separa las cancelaciones de los menores y prueba la estimación (2) para los primeros $\lceil M^{9/50}\rceil$ cocientes tras una ampliación común. |
| Revisión matemática escrita | [B-368](../research/packets/cocientes_simultaneos/alcance.md) fuerza densidades altas para muchos cocientes de un mismo intervalo si se alcanza $1/e$. |
| Revisión matemática escrita | [B-366](../research/packets/cola_logaritmica/alcance.md) identifica el límite para conjuntos pequeños y descarta el primer criterio del divisor fijo para $0<t\le9/40$ mediante clases genuinas. |
| Revisión matemática escrita | [B-367](../research/packets/primos_cofactores/alcance.md) deduce de $\limsup\varepsilon_n=1/e$ diámetros anómalos de tuplas admisibles y prueba las implicaciones de los cortes $0.35998$ y $0.35895$. |
| Revisión matemática escrita | [B-361](../research/packets/choques_comunes/alcance.md) restringe las diferencias de índices que admiten muchas coincidencias. Permite distintos orígenes y exige una lista de diferencias por grupo. |
| Revisión matemática escrita | [B-362](../research/packets/rango_sin_segmentos/alcance.md) determina cada residuo tras una muestra común con hasta seis consultas. Requiere conocer las parejas elegidas. Con los grupos por sitio da una cota de rango. |
| Revisión matemática escrita | [B-360](../research/packets/paridad_simultanea/alcance.md) reduce la condición de densidad a una suma positiva en nodos de saltos impares. Para una clase separada determina un tramo de valuaciones. |
| Revisión matemática escrita | [B-358](../research/packets/bases_comprimidas/alcance.md) realiza las demandas numéricas sin pesos con pocas marcas por fila. Una unión escasa exigiría además pesos para las mismas dos etiquetas en hasta tres progresiones a la vez. |
| Revisión matemática escrita | [B-359](../research/packets/arcos_incidencias/alcance.md) conserva muchos encuentros de segmentos con factores primos distintos por etiqueta. Las cotas de rango (22) y (23) fijan qué segmentos se cruzan. |
| Revisión matemática escrita | [B-355](../research/packets/cuatro_posiciones/alcance.md) conserva (6) con retiradas simultáneas y acota en §6 la contribución de familias de curvas. |
| Revisión matemática escrita | [B-357](../research/packets/denominadores_intervalos/alcance.md) da (4) con la paridad o con el escalón. El control de (21) garantiza $\gamma\ge1/2$ en (24). |
| Revisión matemática escrita | [B-354](../research/packets/etiqueta_de_suma/alcance.md) determina en (1) la mejor distinción con un mensaje del primo de la suma. Sin mensaje, (30) limita las propuestas hechas por separado. |
| Revisión matemática escrita | [B-353](../research/packets/anclas_rigidas/alcance.md) descarta en la segunda selección de B-337 la dimensión tres para $1/(e-1)<a<b<3/5$. En dimensión dos (37)–(40) exigen muchos certificados de tamaño acotado. |
| Revisión matemática escrita | [B-352](../research/packets/sumas_en_fila/alcance.md) controla el segundo momento tras una retirada por bloques en (16) y el rango necesario para detectar el peso en la suma de dos sitios con sus primos conocidos en (18). |
| Revisión matemática escrita | [B-350](../research/packets/filas_compartidas/alcance.md) deduce (31) con el cupo compartido de (29) y una ventana descartada por progresión común. Sigue abierta una cota uniforme de (30). |
| Revisión matemática escrita | [B-351](../research/packets/sumas_conjuntas/alcance.md) acota el rango necesario para detectar el peso de los cruces en la suma de dos sitios en (12), con o sin el primer primo. En (24) se reduce el desplazamiento antes de contar la diagonal. |
| Revisión matemática escrita | [B-349](../research/packets/muestras_forzadas/alcance.md) separa la pérdida forzada en muestras concentradas de la comparación necesaria en (12). Se retira (18) universal y se sustituye la prueba de (17) por (R2). |
| Revisión matemática escrita | [B-348](../research/packets/variacion_filas/alcance.md) reduce la pérdida positiva de (7e) a una cota inferior uniforme para la variación media. La cota cúbica de (32) sigue sin cerrar ese paso. |
| Revisión matemática escrita | [B-347](../research/packets/pares_activos/alcance.md) impide predecir la mejor etiqueta larga en una masa fija de cruces con los intervalos de (30) si $w=o(1)$. Hay que usar una sola ordenación. |
| Revisión matemática escrita | [B-344](../research/packets/ternas_bidireccionales/alcance.md) aproxima ambos grados sin recibir las ternas con $M^{.180+o(1)}$ datos. El margen de (33) usa la condición de ofertas (32). |
| Revisión matemática escrita | [B-346](../research/packets/etiquetas_previas/alcance.md) fija las etiquetas antes de cualquier perfil y permite una palabra por perfil. Las pérdidas de $0{,}031542$ y $0{,}030693$ en §9 son hipótesis suficientes para $0{,}36$. |
| Revisión matemática escrita | [B-342](../research/packets/filas_desiguales/alcance.md) con $w=o(1)$ aproxima las visitas de dos franjas en cada fila media pero excluye la predicción (15). (20) acota el mejor acierto incluso sin hipótesis de pérdida. |
| Revisión matemática escrita | [B-343](../research/packets/patrones_cubos/alcance.md) supera $9/50$ en casi todos los sistemas de ofertas de §8.4. Con restos libres, una unión de densidad a lo sumo $1/7+o(1)$ exige (35) aun después de borrar $M/1000$ incidencias. |
| Revisión matemática escrita | [B-345](../research/packets/semilla_global/alcance.md) obtiene listas de masa uno por validación en una muestra nueva. La pérdida de toda la lista se controla después del recorte de §6.3. |
| Revisión matemática escrita | [B-340](../research/packets/ciclos_cubos/alcance.md) prueba que un fallo de la séptima parte con margen fijo en cubos exige más de $0{,}0024665 M$ ciclos de ocho primos distintos, disjuntos en incidencias. |
| Revisión matemática escrita | [B-339](../research/packets/union_escalas/alcance.md) prueba que $N$ copias trasladadas con diámetro $o(N^3)$ ocupan al menos $1/5-o(1)$ de la longitud. Para listas libres se requieren restos distintos. |
| Revisión matemática escrita | [B-338](../research/packets/filas_periodicas/alcance.md) obliga a cualquier patrón periódico que contenga la unión en los cubos a ocupar al menos $1/7-o(1)$ del intervalo si su periodo no supera $5N^2$. La hipótesis para la unión queda abierta. |
| Revisión matemática escrita | [B-337](../research/packets/nucleo_rigido/alcance.md) refuerza B-333 para $b<3/5$. Tras una nueva selección se conserva el rango en los primos propios. En dimensión tres las soluciones adicionales tienen pendientes racionales distintas. |
| Revisión matemática escrita | [B-336](../research/packets/umbral_filas/alcance.md) prueba que bastaría una densidad $1/7-o(1)$ de la unión de una clase por primo $N^2<p\le N^3$ en $[1,N^3]$ con $N=2^j$ para obtener $\limsup\varepsilon_n\le0.35999$. Hipótesis abierta. |
| Revisión matemática escrita | [B-333](../research/packets/rectas_digitos/alcance.md) demuestra que la unión escasa para $1/(e-1)<a<b\le 2/3$ requiere grupos con dimensión afín dos o tres estables frente a borrados. Exclusión aritmética pendiente. |
| Revisión matemática escrita | [B-334](../research/packets/traslado_unico/alcance.md) da cuotas para todas las partes con el mismo traslado, separación de frecuencias y ninguna pareja de colores repetida. Ventana de restos $n^{0.3661}$. Falta la exclusión aritmética. |
| Revisión matemática escrita | [B-332](../research/packets/reciprocidad_cruces/alcance.md) permite usar los mismos emparejamientos en tramos disjuntos y separar frecuencias. Para $0{,}36$ falta controlar la cola de (1) y para la mejora estricta falta excluir (13). |
| Revisión matemática escrita | [B-325](../research/packets/consistencia_local/alcance.md) construye leyes compatibles cerca de $1/e$ hasta anchura $\lfloor\alpha\log n/\log\log n\rfloor$ para $0<\alpha<(3/e-1)/2$. Un cuadrado global excluye el primer testigo. Falta acotar (25). |
| Formalizado y revisado | [B-303](../research/packets/arcos_cuadraticos/alcance.md) da una tabla con cuentas exactas por etiqueta y pareja, ternas únicas y pérdida por sitio a lo sumo $1/q$. La parte matricial y la diferencia con el intervalo son pruebas escritas. |
| Revisión matemática escrita | [B-302](../research/packets/dos_umbrales/alcance.md) conserva el peso de parejas al recortar ambos destinos en las leyes entera y cribada. Una tabla afín distingue el producto de la probabilidad. |
| Revisión matemática escrita | [B-299](../research/packets/mezcla_planos/alcance.md) imita las frecuencias por consulta. La repetición de los aciertos comunes distingue el intervalo. Sigue abierta la cota superior para (30). |
| Revisión matemática escrita | [B-298](../research/packets/fases_por_pareja/alcance.md) obliga a muchos valores singulares grandes, incluso si se elige al final qué incidencias conservar. El centro común distingue la prueba de fases de la de desplazamientos. |
| Revisión matemática escrita | [B-294](../research/packets/paso_primo/alcance.md) compara $J_L$ con $w$ para $L\ge5$ fijo. En la consulta común hay una probabilidad positiva de éxito eligiendo la etiqueta al final. |
| Revisión matemática escrita | [B-295](../research/packets/rango_producto/alcance.md) obtiene (9) en el intervalo y un modelo finito que cumple esa propiedad con exceso decreciente. Se incorporan las correcciones de (18) y (20R) del dictamen. |
| Revisión matemática escrita | [B-289](../research/packets/maximo_primos/alcance.md) alcanza el límite de energía $1/4$ del filtro para una selección previa de masa fija. La construcción simultánea solo cubre las listas de tamaño indicado. |
| Revisión matemática escrita | [B-292](../research/packets/entropia_p/alcance.md) estima la probabilidad de volver a encontrar un sitio múltiple sabiendo las clases, la fila y el resto en un primo de consulta. La fila se decide antes del módulo. |
| Revisión matemática escrita | [B-287](../research/packets/consultas_distintas/alcance.md) identifica clases en una franja intermedia con información de fuera bajo casi cobertura crítica. La garantía es por masa recíproca en un extremo fijo. |
| Revisión matemática escrita | [B-288](../research/packets/grado_frec/alcance.md) calcula la energía máxima en cinco pruebas. Con salto uno el máximo libre es $1/4$. Sigue abierto el caso libre de perfiles continuos y el test (8) para las clases. |
| Revisión matemática escrita | [B-284](../research/packets/ley_opciones/alcance.md) da cuotas simultáneas para todas las opciones de casi todo un prefijo. (16)–(23) permiten ordenar libremente los centros con la altura y coste indicados. |
| Revisión matemática escrita | [B-285](../research/packets/ley_cotangente/alcance.md) mide la pérdida entre los polos y exige en (30) un único conjunto de celdas donde todas las sumas parciales de frecuencia tengan energía pequeña bajo cobertura crítica. |
| Revisión matemática escrita | [B-280](../research/packets/ofertas_reales/alcance.md) da cuotas simultáneas para las clases altas admisibles y excluye centros por tramos en el orden numérico de cada clase módulo $t$, dentro de los presupuestos de (20). |
| Revisión matemática escrita | [B-282](../research/packets/producto_analitico/alcance.md) prueba que, si una franja ya tiene pérdida decreciente, se puede comprobar si se extiende a otra bajo la raíz maximizando por primo. Sigue abierto descartar la extensión real. |
| Revisión matemática escrita | [B-277](../research/packets/cuadrado_uniforme/alcance.md) aumenta el umbral suficiente a $s^2/(1-(1-s)^4)$ para el cuarto momento con entradas disjuntas. Falta su cota superior. |
| Revisión matemática escrita | [B-279](../research/packets/operador_suave/alcance.md) fija la potencia para una fila y prueba que en (38) basta retener la energía tras limitar la amplitud. Queda abierta la cota simultánea de (39). |
| Revisión matemática escrita | [B-272](../research/packets/signos_primos/alcance.md) excluye la integrabilidad uniforme para fases por primo elegidas antes de la entrada, incluso permitiendo solo desplazamientos acotados de las listas de la banda de ensayo. En (49) se verifica la implicación condicional. |
| Revisión matemática escrita | [B-275](../research/packets/ondas_exactas/alcance.md) extiende el control con marcas comunes hasta exponentes de longitud mayores que $(8v-1)/3$ y compara en (22) la energía por tramos con el coste de atravesar otra banda. |
| Revisión matemática escrita | [B-274](../research/packets/ventanas_farey/alcance.md) descarta la cota de norma para los picos de (1) aun eligiendo por separado amplitud y fase en cada fracción antes de observar la señal. |
| Revisión matemática escrita | [B-273](../research/packets/energia_breve/alcance.md) prueba la obstrucción con primos prefijados y la necesidad con una misma señal para todas las mitades. Falta la cota superior con elección posterior. |
| Revisión matemática escrita | [B-270](../research/packets/multiplicador_primos/alcance.md) da dos criterios de muestreo con norma fuerte. [B-278](../research/packets/todos_denominadores/alcance.md) prueba que ningún núcleo de radio $O(n)$ y norma acotada en $\ell^r$ con $2<r<\infty$ fijo admite esos contrastes. Queda la condición débil para entradas acotadas. |
| Revisión matemática escrita | [B-261](../research/packets/proceso_colores/alcance.md) da una ley de repetición de palabras de color y la fórmula (10d) con familias de cuadros elegidas antes de elegir los pasos. |
| Revisión matemática escrita | [B-266](../research/packets/operador_filas/alcance.md) prueba que con pérdida pequeña se recuperarían las sumas de tres términos de una fila y dos más dos de filas distintas. Dos más uno darían divergencia en una clase de objetivos. Para estas leyes se requiere $v<3/8$. |
| Revisión matemática escrita | [B-260](../research/packets/segmentos_crt/alcance.md) da una cota inferior de las sumas de dos segmentos que nacen en un sitio común, incluso bajo las elecciones de (18), para $1/e<u<v<7/19$. |
| Revisión matemática escrita | [B-265](../research/packets/cuatro_colores/alcance.md) da el recuento (1) para cuatro primos del mismo cruce y todos los objetivos centrales, con $m$ entero positivo y borrados por brazo. |
| Revisión matemática escrita | [B-256](../research/packets/opus_particion/alcance.md) obliga a más de $0{,}022659$ pares compatibles de vecinos por sitio si $c_n\to1/e$ y $w\to0$. Solo hay $O_\epsilon(1)$ desplazamientos de discrepancia $\ge\epsilon$ en (3). |
| Revisión matemática escrita | [B-257](../research/packets/giros_comunes/alcance.md) admite $Kw^2\to0$ en la comparación recortada y limita la media de las tres mayores puntuaciones en la banda indicada. |
| Revisión matemática escrita | [B-259](../research/packets/espectro_farey/alcance.md) compara en variación total el primo auténtico y uno independiente al ver una ventana por primo y una marca binaria común. |
| Revisión matemática escrita | [B-238](../research/packets/opus_superior/alcance.md) da a corte $0{,}36$ una masa de cruces a través de $\sqrt n$ de $0{,}044419408702\ldots$ para $pq\le n$. Si quedan $o(n)$ huecos, el residual sobre el doble del exceso debe superar $0{,}001116913638n$. |
| Revisión matemática escrita | [B-253](../research/packets/copias_filas/alcance.md) da $U_*\le24s^2\sqrt{sK}$ para toda familia de primos de $(P,2P]$ con $n<P^3$, $P\ge2$ y $K=\lceil n/P^2\rceil$. Para el recorte de [EdgeTrim](../EdgeTrim.lean) se usa $s\le K^2$. |
| Formalizado | [B-252](../EdgeResult.lean) da $F-E>V$ y más de $40nV$ huecos para cada $c\ge F-3V/2$, eventualmente, con $V=10^{-20}n^{-(3/e-1)}$. Cada corte de $[F-V,F)$ permite repartir cada primo. [Lectura de los tipos](../research/statement_checks/lectura28b/contraste.md). |
| Formalizado | [B-250](../research/packets/franja_cribada/alcance.md) aporta el coste $640nv$ al bajar de $d$ a $d-v$ con las mismas clases bajo las hipótesis de [Pass.Cost](../PassWindow.lean). |
| Formalizado con hipótesis | [B-251](../PassStep.lean) da $F-E>V$ y más de $40nV$ huecos desde $F-3V/2$ si se tiene la [ventana y el coste](../PassWindow.lean) y más de $1000nV$ huecos en $F$ para toda elección. |
| Formalizado | [B-243](../JumpPrice.lean) da $w_i<C/n$ en todo certificado estricto del corte fraccionario para cada $C>11/4$ fijo, todo tamaño suficientemente grande y todo sitio. |
| Formalizado con hipótesis | [B-242](../MixTransfer.lean) fuerza más de $H$ huecos en $F$ con dos franjas, un certificado de peso por sitio $\le8/n$ y las condiciones finitas allí indicadas. La variante con ternas exige un tope para toda asignación. [Contraste](../research/statement_checks/lectura28/contraste.md). |
| Formalizado | [B-245](../AbelPrime.lean) acota el error de la suma en $(x,y]$ respecto a $\log\log y-\log\log x$ por $(b-a)/\log x$, si $1<x\le y$ y el resto de la suma ponderada pertenece a $[a,b]$ en todo $[x,y]$. |
| Formalizado | [B-244](../PrimeMass.lean) da $-3\le\sum_{p\le X}\log(p)/p-\log X\le\log4$ para cada $X\ge1$ real. [Revisión y alcance](../research/packets/suma_prima/alcance.md). |
| Formalizado | [B-236](../GapProof.lean) da $\varepsilon_n^*\to1/e$ por [GapRange](../GapRange.lean) y, para cada $\rho>3/e-1$ fijo, eventualmente $\varepsilon_n^*-\varepsilon_n>n^{-\rho}$ y más de $n^{1-\rho}$ huecos en todo corte $c\ge\varepsilon_n^*-n^{-\rho}$. [Ejemplo](../GapResult.lean) con $\rho=0{,}10364$. No se ha certificado un primer tamaño. |
| Formalizado | [B-233](../DualStrict.lean) da la alternativa fraccionaria, con [certificado estricto](../DualCut.lean) en el supremo para n>1. El precio que se compara en el salto es el de la misma distribución. |
| Formalizado | [B-234](../GapMoment.lean) convierte una masa mínima de pares κ en un coste de exceso. [B-235](../GapTranslate.lean) consigue la masa con un solo traslado de las clases bajo la condición de redondeo. |
| Revisión matemática escrita | [B-237](../research/packets/flujo_real/alcance.md) da bajo $w\to0$ flujo conjunto central mínimo $3/16+o(1)$ y ventaja $o(1)$ para $n^{1-2v+o(1)}$ intervalos elegidos después de conocer la llegada. Falta (26). |
| Formalizado | [B-154](../CrossCut.lean) da $3J_{\le4}+4n\le4(C+h)$ y eventualmente $10^9h\ge98752n$ si $1000J_{\le4}\ge29n$. La hipótesis de abundancia de cruces queda abierta. |
| Formalizado | [B-150](../RowMass.lean) acota los cruces de grado bajo mediante la pérdida y deja explícito el coste de los de grado alto. [Dictamen](../research/reviews/masafila/informe.md). |
| Revisión matemática escrita | [B-146](../research/packets/medidafilas/alcance.md) para intersecciones de clases arbitrarias, con complejidad acotada y las entradas externas citadas. Las pruebas pueden variar por fila. |
| Revisión matemática escrita | [B-155](../research/packets/mascaras_mixtas/alcance.md) permite forzar un tercer impacto cambiando los pesos de una parte de las parejas de lisos, con discrepancia agregada controlada. |
| Revisión matemática escrita | [B-156](../research/packets/cuatroimpactos/alcance.md) extiende la lista común a $0<\kappa<55/108$ fijo, incluido $1/2$, bajo las hipótesis citadas. |
| Revisión matemática escrita | [B-151](../research/packets/dosintrusos/alcance.md) extiende [B-147](../research/packets/listacritica/alcance.md) a cada $0<\kappa<1/2$ fijo para una elección fija de clases inferiores. |
| Revisión matemática escrita | [B-164](../research/packets/sitios/alcance.md) con $h\le n/50000$ en $0{,}36$ impone más de $n^{0{,}59987}$ posiciones con grupos $4+7$ en un mismo corte y más de $n^{0{,}81801}$ incidencias redundantes en esas posiciones. |
| Formalizado | [B-175](../AnchorTranslation.lean) conserva las ternas incidentes al menor primo al trasladar y recortar el intervalo. Se cuenta en todo el intervalo de llegada. |
| Formalizado con hipótesis | [B-177](../AnchorCriterion.lean) da un traslado que respeta la masa y supera el tope de ternas bajo una cota cuadrática, una cota de pérdida y el margen explícito. |
| Formalizado | [B-181](../SieveQuadratic.lean) prueba la cota cuadrática para listas de densidad a lo sumo $b$ cuando $pq\le H$ para toda pareja, incluida la diagonal. [Selección](../SieveConclusion.lean). |
| Formalizado | [B-219](../HarmonyLimit.lean) convierte una brecha armónica ρ en pérdida uniforme 2ρ/5. El [corte obtenido](../HarmonyBarrier.lean) es mayor que 0,3642 cuando se aplica la deducción. Sigue faltando una brecha positiva. |
| Formalizado | [B-210](../FirstRatio.lean) acota la pérdida por el coste de cruzar la unión inferior. Para masas iguales el coeficiente baja de cuatro a tres en esta dirección. |
| Formalizado con hipótesis | [B-210](../FirstTarget.lean) da $\limsup \varepsilon_n<0{,}3599999999$ con la [condición](../FirstLimit.lean) de coste uniforme $0{,}021651248$ y comienzo de banda $u\ge0{,}36$. El coste suficiente sigue sin demostrarse. |
| Formalizado con hipótesis | [B-198](../PriceTarget.lean) prueba $\limsup\varepsilon_n<0{,}35999999$ si se cumple [Margin](../PriceLimit.lean) con $u=0{,}36$ y $\rho=0{,}033776$. Sigue abierto el margen uniforme. |
| Formalizado con hipótesis | [B-194](../RecoverCriterion.lean) da dos desigualdades entre la pérdida mínima y la suma de déficits cuando $r\ge2$ y se cumplen las condiciones de muestreo y parada. [Aplicación escrita](../research/packets/recupera_lean/informe.md). |
| Formalizado con hipótesis | [B-187](../MenuTarget.lean) obtiene $\limsup\varepsilon_n<0{,}3676258$ o $<0{,}3598931$ si hay [listas](../MenuData.lean) con factor 24 o 49 respectivamente para cada tamaño grande. Esa existencia sigue abierta. |
| Formalizado | Para $n$ grande, $h\le297n/10^6$ en el corte $0{,}36$ fuerza en **toda** familia de los tamaños declarados una violación del tope con 49 por un traslado común de una parte de las clases. Véase [translated49](../MenuTarget.lean). |
| Formalizado | [B-165](../ElevenSets.lean#L101) exige, en $0{,}36$ con $h\le n/50000$ y $n$ grande en función de $K$, dos familias anidadas de once primos de tamaños $\ge n/1500$ y $\ge n/1200$ aun tras excluir $K\sqrt n$ posiciones. Los cuatro primos señalados se toman hasta $n^{0{,}445}$ y $n^{0{,}454}$, respectivamente. [Alcance](../research/statement_checks/lectura21/contraste.md). |
| Formalizado | [B-159](../TenSets.lean) exige al menos $n/16000$ conjuntos diferentes de diez primos con cuatro por lado como mínimo en el corte $0{,}445$, aun excluyendo $K\sqrt n$ posiciones, si $h\le n/50000$ en $0{,}36$ y $n$ es suficientemente grande para $K$ fijo. |
| Revisión matemática escrita | [B-160](../research/packets/cuatro_once/alcance.md) exige más de $n/7500$ grupos de once en uno de tres cortes, con cuatro o más a cada lado y productos cruzados $\le n$, a partir de $h\le n/50000$ en el corte $0{,}36$. |
| Revisión matemática escrita | [B-161](../research/packets/marcas_exactas/alcance.md) acota la cola no nula del núcleo de B-157 y demuestra la cota completa en casos restringidos. La diagonal para clases libres sigue abierta. |
| Revisión matemática escrita | [B-186](../research/reviews/grados/alcance.md) precisa qué bastaría en (11). Con $K=1/37$ se obtendría $<0{,}36$ y con $1/38$ se obtendría $<0{,}3599$. Los dos topes siguen abiertos. |
| Revisión matemática escrita | [B-189](../research/packets/soporte_critico/alcance.md) reduce la mejora de $1/e$ al déficit de capacidad en una parte de las muestras. En la banda ancha bastaría un tope de $(1/38+o(1))n^{0{,}2425}$ para bajar de $0{,}36$. Sigue abierto. |
| Revisión matemática escrita | [B-227](../research/packets/energia_espectral/alcance.md) prueba (19c) y (19f) en las bandas fijas señaladas. Las pruebas sin marca y coste acotado no dan sesgo fijo si λ tiende a cero. |
| Revisión matemática escrita | [B-231](../research/packets/marca_alta/alcance.md) prueba (6), (7) y la comparación (10) con la cola binomial del grado, permitiendo elegir los extremos después del sorteo. No fuerza el sesgo necesario. |
| Revisión matemática escrita | [B-239](../research/packets/listas_dobles/alcance.md) exige $n^{4u-o(1)}$ parejas distintas de productos con seis condiciones de altura bajo concentración crítica tras la traslación y la selección del §1. Se usa el teorema 3 de Rudnev. |
| Revisión matemática escrita | [B-232](../research/packets/cinco_primos/alcance.md) exige grupos de coincidencias de cinco primos en dos direcciones bajo concentración crítica. Se usa el recorte de grado de B-218. |
| Revisión matemática escrita | [B-218](../research/packets/incidencias_altas/alcance.md) reduce la mejora de una potencia al recuento de coincidencias de cinco primos en sitios distintos. El exceso es al menos $0{,}30980826 n^{(3-3/e)/2}/\sqrt{\log n}$ a corte crítico para todo $n$ grande. |
| Revisión matemática escrita | [B-225](../research/reviews/listas_globales/alcance.md) reduce a tres los candidatos en más del 23,10 % de la masa recíproca de la banda completa bajo las hipótesis allí indicadas. |
| Revisión matemática escrita | [B-221](../research/reviews/lectura_global/alcance.md) acota el número medio de opciones en D cuando se consulta una misma clase en todos los anclajes admitidos. |
| Revisión matemática escrita | [B-216](../research/reviews/anclaje_bloques/alcance.md) controla la fracción de clases que pueden mantener los impactos altos simultáneamente al alinear varios bloques. No se ha eliminado la primera clase. |
| Revisión matemática escrita | [B-214](../research/reviews/equilibrio/alcance.md) añade al cupo de B-208 una proporción entre los dos grados, medida con el peso de sus incidencias. |
| Revisión matemática escrita | [B-211](../research/packets/ecos_traslados/alcance.md) acota las correlaciones del exceso en varias direcciones. El tope $0{,}75935$ requiere la masa del §4 y orden al menos 3297. |
| Revisión matemática escrita | [B-208](../research/packets/una_opcion/alcance.md) exige simultaneidad sobre los primos de $Q$ en un bloque de longitud $\lfloor\sqrt n\rfloor$ si la primera clase cuesta $o(1)$. |
| Revisión matemática escrita | [B-207](../research/reviews/frontera_entera/alcance.md) realiza la frontera de la cuarta clase con ternas activas de peso cero o $1/n$ en dos modelos distintos. |
| Revisión matemática escrita | [B-204](../research/reviews/entera_cuarta/alcance.md) eleva las dos cotas de B-201 a $0{,}00062328$ y $0{,}00083104$. La primera clase sigue abierta. |
| Revisión matemática escrita | [B-201](../research/reviews/todos_residuos/alcance.md) eleva el umbral de la cuarta clase a $0{,}00032226$ y a $0{,}00043134$ si el primer coste tiende a cero. |
| Revisión matemática escrita | [B-196](../research/packets/choque_entre_bandas/alcance.md) acota el coste de la cuarta clase en $(0{,}368,0{,}390]$ y $(0{,}390,0{,}499]$ por encima de $0{,}000318$. La primera sigue abierta. |
| Revisión matemática escrita | [B-192](../research/packets/estrellas_criticas/alcance.md) permite exigir, con $4u\ge1+v$, saturación simultánea en los centros activos y determinación de sus clases por casi todas sus cuaternas de parejas. Se mantiene la cota superior pendiente. |
| Revisión matemática escrita | [B-188](../research/packets/restriccion/alcance.md) lleva el segundo momento en $(0{,}368,0{,}3685]$ a dos problemas con parejas únicas en intervalos más cortos. Para mejorar $1/e$ basta acotar uno de los máximos normalizados de (4). |
| Revisión matemática escrita | [B-199](../research/packets/comun_precio/alcance.md) reduce el factor a menos de $1{,}55239$ en $(0{,}36,0{,}48]$. Un criterio aditivo distinto pide $0{,}031542$ para bajar de $0{,}36$. |
| Revisión matemática escrita | [B-209](../research/packets/cola_exacta/alcance.md) decide incluso cobertura exacta en coste $2^{(n/\log n)(\log\log n+O(1))}$ y espacio polinómico. Las aproximaciones rápidas de II–V requieren los dominios allí indicados. |
| Revisión matemática escrita | [B-213](../research/packets/capacidad_fina/alcance.md) da $\varepsilon_n\le\varepsilon_n^*=1/e+C/(eL)+(K+C^2/2)/(eL^2)+o(L^{-2})$, $L=\log n$, y $0{,}0847513<K<0{,}1267283$. La igualdad es fraccionaria. |
| Formalizado con hipótesis | [B-226](../UpperWitnessNumbers.lean) da las dos cuotas de B-222 en el mismo reparto incluso con hasta $0{,}000002 n/\log n$ huecos finales, suponiendo los perfiles de precios. El anidamiento exige el mínimo central adicional. |
| Revisión matemática escrita | [B-228](../research/packets/brecha_entera/alcance.md) da $\varepsilon_n^*-\varepsilon_n>0{,}09520 n^{-(3/e-1)/2}/\sqrt{\log n}$ para todo $n$ suficientemente grande. Prueba (21) de B-229 y eleva el coeficiente de huecos adicionales antes de la mitad a $0{,}25421$. |
| Revisión matemática escrita | [B-229](../research/packets/brecha_parejas/alcance.md) da más de $0{,}238 n^{(3-3/e)/2}/\sqrt{\log n}$ huecos adicionales respecto al óptimo fraccionario hasta la mitad en el corte crítico. En todo el intervalo se separan las primeras parejas bajo la hipótesis de huecos de §6. |
| Revisión matemática escrita | [B-230](../research/reviews/contraste_compresion/alcance.md) precisa el intervalo de la primera pareja fraccionaria más tardía a (0,738706,0,740666) en el límite. A 0,74071 la cuota entera supera 0,00001784 n/log n si quedan o(n/log n) huecos. |
| Revisión matemática escrita | [B-224](../research/packets/defecto_mitad/alcance.md) sitúa la primera pareja fraccionaria más tardía entre 0,73854n y 0,74071n para n grande. El límite del defecto mínimo antes de la mitad, normalizado por n/log n, pertenece a (0,5372820244,0,53781). |
| Revisión matemática escrita | [B-222](../research/packets/paresfinales/alcance.md) exige más del 8,87 % de primos con dos testigos en (0,5n,0,92n] y del 1,42 % en (0,5n,0,75n] a corte crítico con o(n/log n) huecos. |
| Revisión matemática escrita | [B-220](../research/packets/todas_bandas/alcance.md) establece el número de clases enteramente asignadas en el corte crítico con o(n/log n) huecos. |
| Revisión matemática escrita | [B-223](../research/reviews/lectura_centro/alcance.md) mide la ventaja de centrar las filas largas del modelo de prefijo congelado cuando log K alcanza la raíz del logaritmo. |
| Revisión matemática escrita | [B-217](../research/reviews/frontera_mensaje/alcance.md) extiende B-215 a potencias fijas del logaritmo de exponente al menos uno con una corrección por el cambio de base. |
| Revisión matemática escrita | [B-215](../research/packets/coste_mensaje/alcance.md) da el óptimo esperado de la unión nueva por encima de $n/\log n$ para cada presupuesto de información, bajo un prefijo independiente uniforme y congelado. |
| Revisión matemática escrita | [B-212](../research/packets/prueba_extremo/alcance.md) acota la pérdida esperada al elegir filas mediante una muestra, con todas las demás clases congeladas y aleatorias. Cuenta máximos por separado. |
| Revisión matemática escrita | [B-206](../research/packets/precision_alta/alcance.md) preserva la parte II con elecciones reducidas hasta $n/L^2$, $L=\lceil\log_2(n+1)\rceil$. Sigue libre toda la parte superior. |
| Revisión matemática escrita | [B-203](../research/packets/etapas_potencia/alcance.md) reduce por una potencia el exponente del coste a precisión fija. Con $pq\le n^{1-\kappa}$ y la longitud de (15) alcanza error $o(1/\log n)$. |
| Revisión matemática escrita | [B-200](../research/packets/sustitucion/alcance.md) recupera la cobertura con error aditivo $o(1)$ en cualquier banda fija interior. Lee una fracción decreciente de clases. |
| Revisión matemática escrita | [B-197](../research/packets/penalizacion/alcance.md) consigue $w_*\le R_n\le(39/25)w_*+o(1)$ en la franja completa de entrenamiento. En $(0{,}36,0{,}48]$ bastaría que $\liminf R_n\ge0{,}033776$. |
| Revisión matemática escrita | [B-190](../research/packets/recuperacion/alcance.md) reduce la pérdida positiva de una franja baja a acotar el mínimo de (10) sobre palabras calculables. El factor 5 por sí solo no alcanza $0{,}36$. |
| Revisión matemática escrita | [B-176, B-182 y B-183](../research/packets/listas_intervalo/alcance.md) controlan las ternas para dos centros y descartan una cola de grados en perfiles libres. Bastaría un máximo $O(n^{0{,}243})$ en el problema restringido de grado tres de (11). |
| Revisión matemática escrita | [B-191](../research/reviews/rotaciones/alcance.md) extiende (16) a listas afines en la banda ancha y a intervalos hasta $0{,}396$. Las opciones se separan por sus índices. Sigue abierto el máximo de (16). |
| Revisión matemática escrita | [B-184](../research/packets/emparejadas/alcance.md) permite exigir determinación por el 99 % de las cuaternas de parejas en cada primo activo de la subbanda $(0{,}38,0{,}3801]$. Sigue abierta la cota para $J_*$. |
| Revisión matemática escrita | [B-172, B-178 y B-179](../research/packets/ofertas_prefijo/alcance.md) permiten buscar una política que imponga el tope 49 con $O(n^{0{,}02})$ familias completas. Daría $\limsup\varepsilon_n<0{,}36$. Con acceso a toda la unión se puede imponer el tope 222, sin la restricción de familias. |
| Revisión matemática escrita | [B-171](../research/packets/ofertas_fijas/alcance.md) reduce una mejora de $1/e$ al tope (13) con $d_0=24$ para una familia de listas por cada tamaño grande. Con $49$ se bajaría de $0{,}3599$. Queda la existencia de esas familias. |
| Revisión matemática escrita | [B-166 y B-168](../research/packets/poisson_minimo/alcance.md) permiten detectar la pérdida libre sublineal mediante una parte aleatoria de densidad fija en una banda de $(1/e,1/2)$. Para la selección posterior en menús quedan dos criterios abiertos. |
| Revisión matemática escrita | [B-169 y B-173](../research/reviews/orden_borde/alcance.md) dan el orden de la constante de criba en cada ventana fija sobre la raíz. La obstrucción usa el teorema 1.6 de Tao y Teräväinen. |
| Revisión matemática escrita | [B-180](../research/packets/primer_acierto/alcance.md) exige $s_C<0{,}021829366$ con probabilidad tendente a uno bajo las ofertas altas de B-163, en $0{,}36$ con $h\le n/50000$, sin restricción de segundo momento. |
| Revisión matemática escrita | [B-205](../research/reviews/topes_geometricos/alcance.md) anula el defecto si hay a lo sumo $k$ grados de repetición de masa positiva bajo el umbral en cada celda. |
| Revisión matemática escrita | [B-202](../research/reviews/borde_sufijos/alcance.md) incluye el borde $N\le n^{a+(1-a)/R+o(1)}$ y da una minoración de $M$ con un término de error adicional. |
| Revisión matemática escrita | [B-195](../research/packets/cargos_tardios/alcance.md) descuenta una ganancia por repeticiones cuando los primos ofrecidos usados preceden a los libres altos en una banda fija. Se exige la cota condicional de inclusión por clase. |
| Revisión matemática escrita | Con las mismas ofertas y todos los primos usados, [B-193](../research/reviews/variacion/alcance.md) da $s_{\{p\in C:p>n^{3/4}\}}<0{,}0011533$ si además $s_C\ge0{,}02182$. |
| Revisión matemática escrita | [B-170](../research/packets/omisiones2/alcance.md) recupera el umbral $0{,}021671686$ en el mismo problema de ofertas con un control de $D_B\min(D_B,\log(2n))$ solo en los huecos inferiores que tocan $C$, salvo $\sqrt n$ posiciones. |
| Revisión matemática escrita | [B-163 y B-167](../research/packets/poisson_altos/alcance.md) dan ley de Poisson e independencia frente a cualquier perfil inferior, en bandas fijas altas con ofertas de probabilidad condicional $o(n/p^2)$. Con las hipótesis de (14) se obtiene $s_C<0{,}062107466$, y con (16) además $s_C<0{,}021671686$. |
| Revisión matemática escrita | [B-162](../research/packets/marcas_exactas/ley.md) precisa una ley de Poisson para menús de probabilidad condicional de inclusión $o(1)$ bajo la raíz. Para menús de densidad fija hay otra condición suficiente de pérdida lineal. |
| Revisión matemática escrita | [B-157](../research/packets/marca_tercera/alcance.md) impone muchos destinos distintos de grado alto para un mismo tercer primo en promedio bajo las hipótesis de (13). |
| Revisión matemática escrita | [B-152](../research/packets/estructura_filas/alcance.md) controla la proporción de cruces marcados por arcos en los índices de cada fila, en cualquier subconjunto común de posiciones. |
| Revisión matemática escrita | [B-149](../research/packets/cifraslibres/alcance.md) excluye la concentración en las hipersuperficies de cifras de (5), incluso con una carta por fila, bajo B-146. |
| Revisión matemática escrita | [B-158](../research/packets/perfiles/alcance.md) da la optimalidad y estabilidad de la franja completa en el funcional de perfiles de altura al menos uno, en la escala original de B-139. |
| Revisión matemática escrita | [B-141](../research/packets/alturaoptima/alcance.md) con B-139 y B-140. En la franja completa se puede reparar desde $0{,}36$ hasta $0{,}18$ con un máximo de $0{,}316060\, n/\log n$ huecos. |

El [mapa de resultados](../research/maps/688_map.tsv) permite encontrar los antecedentes. Las pruebas, sus declaraciones exactas y las restricciones de los dictámenes prevalecen sobre cualquier resumen. El [catálogo](research/priority-state.json) decide la asignación del trabajo. Un cambio de tarea no cambia por sí solo esta página.

## Registro de decisiones

* **v1.** Se fija el estado de partida al migrar el proyecto local desde la instantánea `e9265db96086ebdc8a57f2dc345c97319256931c`. Se mantienen la cota, las dos preguntas y las restricciones de los resultados anteriores. No se promueve ninguna propuesta al migrarla.

* **v2.** Se admite como resultado escrito la [extensión de uniformidad](../research/packets/medidafilas/alcance.md), tras [revisión independiente](../research/reviews/fibraslibres/informe.md) sobre la base 402c262 y el cotejo del manifiesto df5a9b2f. Se mantienen los requisitos de complejidad, las franjas con masa y el margen de exponentes. Falta aún controlar la masa residual de los cruces. No cambia la cota general.

* **v3.** Se acepta [B-147](../research/packets/listacritica/alcance.md) como extensión escrita de B-136 bajo las entradas externas citadas. El [dictamen independiente](../research/reviews/reservacritica/informe.md) identifica la base 402c262 y el manifiesto b27f0941. El extremo 1/4 queda pendiente. No cambia la cota general.

* **v4.** Se aceptan como resultados escritos (1)–(8) de [B-149](../research/packets/cifraslibres/alcance.md), bajo B-146 y tras [revisión independiente](../research/reviews/cifraslibres/informe.md) incorporada en `44d411a`. Se excluye la elección de una carta por pareja. Ninguna prueba aquí obliga a los cruces de una cobertura arbitraria a concentrarse sobre una hipersuperficie de cifras. La cota no varía.

* **v5.** Se promueve la [ampliación de B-151](../research/packets/dosintrusos/alcance.md) una vez revisados los dos signos de la reserva y la transferencia a los lisos en el [dictamen](../research/reviews/dosintrusos/informe.md) de la rama `e52e052`. Es una afirmación sobre una lista de huecos con las clases inferiores fijas. El margen estricto permite incluir $1/4$ y deja $1/2$ abierto.

* **v6.** Se incorpora la desigualdad finita de [B-150](../research/packets/masafila/informe.md), fuente `c81dc1a7`, tras [revisión independiente](../research/reviews/masafila/informe.md) de `7aac359` y [reproducción de 306 módulos](../research/lean/306-serial.log). El coeficiente puntual es óptimo para umbrales pares. El error analítico y el control del residual siguen siendo obligaciones separadas.

* **v7.** La [constante de B-141](../research/packets/alturaoptima/alcance.md) se admite como resultado escrito para una sola franja completa, con los insumos revisados de B-139 y B-140. El [dictamen independiente](../research/reviews/altura_directa/informe.md) de `0564c8f` verificó la implicación condicional. La [nota del orquestador](../research/reviews/altura_directa/procedencia.md) registra el cotejo y las restricciones. No se ha establecido la existencia de las pocas posiciones sin cubrir exigidas al comienzo, ni la optimalidad para toda agrupación de intervalos.

* **v8.** Se admite la [ley agregada de los arcos](../research/packets/estructura_filas/alcance.md) de B-152, tras [revisión independiente](../research/reviews/estructura_filas/informe.md) de `dff19df`. Los primos están bajo la raíz con margen fijo. Las posiciones elegidas pueden depender de todas las clases y deben ser comunes a todas las filas. El resultado es una condición necesaria en el régimen de pérdida sublineal.

* **v9.** Se aceptan (3)–(4) de [B-155](../research/packets/mascaras_mixtas/alcance.md) con el alcance del [dictamen independiente](../research/reviews/mascaras_mixtas/informe.md), cabeza `d6d076c`. La máscara se puede elegir para una coordenada por vez. La conservación de tres marginales por separado no garantiza el emparejamiento simultáneo de cuatro parejas.

* **v10.** Se admiten las desigualdades incondicionales de [B-154](../CrossCut.lean) con el alcance del [contraste independiente](../research/statement_checks/lectura19/contraste.md), respuesta `b9b3761c` y [reproducción de 307 módulos](../research/lean/307-serial.log). Para los dos criterios eventuales, la hipótesis solo sobre coberturas equivale a descartar esas coberturas por completo. Por sí sola no establece el objetivo.

* **v11.** Bajo [B-158](../research/packets/perfiles/alcance.md) se admite la unicidad y la estabilidad del óptimo de la fórmula, tras [revisión independiente](../research/reviews/perfiles/informe.md) de `027e84db`. La ampliación a perfiles numerables atañe al funcional. El uso aritmético mantiene las hipótesis de B-139.

* **v12.** Se admite [B-156](../research/packets/cuatroimpactos/alcance.md), tras [revisión independiente](../research/reviews/cuatroimpactos/informe.md) de `2f500ebd`. La familia de clases inferiores es común para todos los cortes. La lectura literal de unicidad sería falsa. El extremo $55/108$ y la elección global siguen abiertos.

* **v13.** Se admiten las dos leyes de diferencias y la consecuencia de destinos de alto grado de [B-157](../research/packets/marca_tercera/alcance.md) con los límites del [dictamen independiente](../research/reviews/marca_tercera/informe.md) de `9d44e609`. Se separan las franjas en (2) y (13), se usa una sola marca por tercer primo y se distinguen los destinos de las filas que los producen. La estimación (16) sigue abierta.

* **v14.** Se aceptan las cinco variantes escritas de [B-160](../research/packets/cuatro_once/alcance.md), tras [revisión independiente](../research/reviews/cuatro_once/informe.md) de `71f6ebe`. El corte se elige tras ver las clases. El modelo de un solo corte cubre solo sus masas agregadas. Los márgenes se han reproducido con dos algoritmos.

* **v15.** [B-159](../research/statement_checks/lectura20/contraste.md) se admite como resultado formal para diez primos. La [reproducción de los 314 módulos](../research/lean/314-serial.log) y el examen de axiomas incluyen las 43 declaraciones nuevas. La revisión de los tipos distingue las posiciones y los conjuntos. El antecedente de pocos huecos se mantiene.

* **v16.** Se admiten las dos afirmaciones sobre [menús y pérdidas](../research/packets/marcas_exactas/ley.md) de los §§6–7 de B-161. [B-162](../research/reviews/ley_grado/informe.md), revisión de `a88f0c1`, delimita la probabilidad condicional, las reselecciones y el caso de densidad fija. No se restringen por ello las clases libres del enunciado.

* **v17.** Admitidos los [§§1–5 de B-161](../research/packets/marcas_exactas/alcance.md) con los límites de la [revisión independiente](../research/reviews/marcas_exactas/informe.md) de `c407742`. La reducción mantiene la diagonal en la mitad inferior. Solo se acota en los casos y con las hipótesis especificadas. La mejora logarítmica del revisor está pendiente.

* **v18.** Admitidas las cinco filas escritas de [B-164](../research/packets/sitios/alcance.md). La [revisión independiente](../research/reviews/sitios/informe.md) de `fc7eb79` recuperó la falta de la primera parte en la entrega inicial y contrastó los dos ficheros matemáticos junto con el control. Se conservan las hipótesis de las proyecciones externas y el corte común elegido después de ver las clases.

* **v19.** Se incorpora la ley conjunta de [B-163 y B-167](../research/packets/poisson_altos/alcance.md). La [criba](../research/reviews/criba_altos/informe.md) y la [ley](../research/reviews/ley_altos/informe.md) tienen revisiones separadas. El segundo momento requiere una banda interior fija y la mejora de (15) necesita la hipótesis de omisiones. Los dos ensayos adicionales de los revisores quedan fuera de esta decisión.

* **v20.** Entran las dos [implicaciones inversas de B-166 y B-168](../research/packets/poisson_minimo/alcance.md), tras revisar [prioridades](../research/reviews/prioridades/informe.md) e [inversa y selección sin marcas](../research/reviews/inversa/informe.md). Para (3) se acepta de momento el coeficiente original. Las hipótesis que conducirían a mejorar $1/e$ se mantienen abiertas.

* **v21.** Se acepta [B-171](../research/packets/ofertas_fijas/alcance.md) con el [dictamen](../research/reviews/listas_fijas/dictamen.md). La transferencia se aplica a listas deterministas incluso de densidad decreciente. La ley final de §6 no se usa y se mantiene pendiente. El objetivo pasa a probar (13) para al menos una familia por cada tamaño suficientemente grande.

* **v22.** Aceptado el [enunciado de B-165](../ElevenSets.lean#L101) tras el [contraste de tipos](../research/statement_checks/lectura21/contraste.md), la [recompilación](../AUDITORIA.md) de los 322 módulos y su [reproducción independiente](../research/lean/322-serial.log) con auditoría adicional de 376 resultados. El conteo más grande no se suma al más pequeño.

* **v23.** Se incorporan dos consecuencias auxiliares con verificación independiente. [B-173](../research/reviews/orden_borde/alcance.md) precisa el orden de la constante de criba con cortes fijos. [B-174](../research/reviews/testigo_inversa/informe.md) permite usar $\alpha^2/(1+\alpha)$ en (3) y en la inferior de (17) de B-166. Quedan fuera las propuestas adicionales de ambos revisores.

* **v24.** Aceptada la [extensión de B-170](../research/packets/omisiones2/alcance.md) tras revisar el [coste de las repeticiones](../research/reviews/tapado/informe.md). Basta el momento truncado en los puntos indicados. La propuesta del revisor para truncamientos arbitrarios sigue separada.

* **v25.** Aceptadas las [implicaciones de B-172](../research/packets/ofertas_prefijo/alcance.md) con los tres dictámenes y sus hipótesis de información. En caso de orden privado se usa la envolvente antes de recortar por masa. El tope adaptativo de §9.3 por sí solo no da la política de acceso limitado.

* **v26.** La prueba de B-180 utiliza dos muestras independientes y una tercera que controla el error para cobrar el primer acierto. En el régimen de B-163 sin hipótesis de momento, el umbral sobre la masa de aciertos altos pasa de 0,062107466 a 0,021829366. No se aplica a una oferta completa.

* **v27.** B-175 y B-177 añaden 49 declaraciones en ocho módulos. El criterio finito obtiene el límite de masa y el de ternas con el mismo traslado y la misma selección de primos. Persisten las hipótesis de criba, de margen y, para la aplicación por contradicción, de disponibilidad de listas. Los contrastes de [B-175](../research/statement_checks/lectura22/contraste.md) y [B-177](../research/statement_checks/lectura22b/contraste.md) distinguen el enunciado comprobado de la aplicación escrita.

* **v28.** Los tres [dictámenes sobre las listas intervalo](../research/packets/listas_intervalo/alcance.md) admiten el caso de dos centros, el control de la cola y dos criterios condicionales de mejora estricta. Se mantienen aparte las ampliaciones de los revisores.

* **v29.** Se aceptan las fórmulas del §6 de B-182 tras [B-186](../research/reviews/grados/alcance.md). Se pueden usar 37 y 38 en el problema de grado exactamente tres y 39 en una variante de parejas únicas, con objetivos diferentes. Las constantes se cotejaron con racionales. Los topes siguen abiertos.

* **v30.** Se admite la [reducción por muestreo de B-189](../research/packets/soporte_critico/alcance.md). El tope se exigiría solo en una parte de las muestras y con libertad de asignación. En la banda fina, bastaría cualquier déficit proporcional fijo en las capacidades si se satisface el requisito de probabilidad. El recuento local es una condición necesaria, no se ha probado ese déficit.

* **v31.** [B-184](../research/packets/emparejadas/alcance.md) precisa qué información recuperan cuatro parejas de una estrella. La transferencia al máximo restringido y la reconstrucción se aceptan. El recuento en ciclos usa las dos podas adicionales señaladas por el dictamen. No se deduce unicidad global ni un tope para el máximo.

* **v32.** Se acepta [B-185](../research/packets/primer_libre/alcance.md). La masa de los primos ofrecidos que preceden a cada primo libre interviene en la cota. Para la aplicación numérica se requieren las ofertas de B-163 y la condición adicional sobre la masa usada. La ampliación de §§7–8 del dictamen queda fuera de esta decisión.

* **v33.** El [dictamen sobre B-183 §7](../research/reviews/rotaciones/alcance.md) permite usar (16) hasta 0,396 con intervalos y en la banda ancha con listas afines, separando índices. La condición (E) evita el coste de las cuatro frecuencias. El máximo de (16) continúa abierto.

* **v34.** Se aceptan los seis módulos de [B-181](../research/statement_checks/lectura23/contraste.md) y los ocho de [B-187](../research/statement_checks/lectura23b/contraste.md). Tras la compilación, el control de los 1.789 teoremas, la [reproducción de los 344 módulos](../research/lean/344-serial.log) y dos lecturas independientes de tipos se retiran las hipótesis auxiliares de criba y de margen en la deducción desde las listas. Sigue siendo necesario demostrar la existencia de las listas para todo tamaño suficientemente grande.

* **v35.** [B-188](../research/packets/restriccion/alcance.md) ofrece dos criterios de control de la cola del grado libre mediante intervalos de llegada más cortos. La transferencia, la poda y la separación de fases se aceptan con las precisiones del revisor. La cota del máximo sigue abierta.

* **v36.** B-193 confirma los refinamientos de B-185 bajo las mismas ofertas escasas. Se retiene la dependencia en la masa tardía. La igualdad ponderada (F) necesita que todas las filas libres precedan a las demás.

* **v37.** B-190 da un perfil de pérdida a lo sumo cinco veces la mínima más un error que tiende a cero. La puntuación y los menús se calculan por palabra. La lectura precisa qué se requiere en los puntos de masa positiva y distingue el régimen de segundo orden.

* **v38.** B-192 impone regularidad simultánea y reconstrucción de las clases activas a partir de las ternas y pocos residuos. Se distingue la predicción sin ternas para el perfil preseleccionado. Se precisa en el mapa que B-190 depende del muestreo de B-166, no de la comparación de escala con B-189.

* **v39.** B-197 sustituye el factor 5 por 39/25 al entrenar con toda la franja. Se confirma la prueba escrita para grados arbitrarios. Se distinguen el coste por palabra y la enumeración de todas las palabras. La cota inferior pedida para las salidas sigue abierta.

* **v40.** Se aceptan doce módulos de [B-194](../research/statement_checks/lectura24/contraste.md) tras [reproducir 356 módulos y comprobar los axiomas de 569 teoremas](../research/lean/356-serial.log) y completar dos lecturas del enunciado. El criterio finito por déficit de clase mejora el factor 16 a $7/2$. La aplicación asintótica usa el muestreo escrito de B-190. La formalización con factor 5 y la prueba escrita con factor 39/25 usan potenciales distintos.

* **v41.** B-196 convierte la primera clase en un criterio equivalente de pérdida pequeña y acota la cuarta en dos bandas explícitas. Se registra también una [corrección aritmética puntual al dictamen de B-197](../research/reviews/penalizacion/precision.md). El factor no cambia.

* **v42.** B-195 aporta un término de ahorro no negativo para los aciertos posteriores bajo ofertas escasas, con todos los primos ofrecidos usados antes que los libres altos. Se acepta la variación y se separa el ejemplo con conjuntos ordenados del caso aritmético.

* **v43.** B-201 acepta las cotas de frecuencias para todos los residuos y B-202 incluye la frontera de los exponentes en el cálculo de las ofertas. Se mantienen pendientes la primera clase y la desaparición uniforme del término de error adicional en las ofertas.

* **v44.** B-200 aproxima el valor máximo de cobertura con error que tiende a cero en toda banda fija interior. La familia más grande permite conservar el umbral exacto de la pérdida en el límite inferior. La separación uniforme sigue abierta.

* **v45.** Se aceptan los 60 teoremas de B-198 tras el [contraste de tipos](../research/statement_checks/lectura24b/contraste.md), la comprobación de las cifras por fracciones y el [control externo de 629 teoremas después de reproducir 370 módulos](../research/lean/370-serial.log). Se ha formalizado la implicación desde el margen. La construcción y el algoritmo de B-197 siguen en prosa.

* **v46.** B-199 usa las clases coincidentes para bajar a 0,031542 el umbral suficiente en la banda (0,36,0,48] con el mismo tamaño de palabra que B-197. La mejora escrita aún depende de separar todas las salidas.

* **v47.** B-204 separa la cuarta clase por una condición entera y muestra el límite del argumento por parejas. B-205 permite grados altos arbitrarios por encima del umbral en el régimen de ofertas escasas.

* **v48.** B-203 consigue un ahorro de potencia para tolerancia fija. Las consultas sobre parejas alcanzan el error de reparación por debajo de la raíz. Los primos altos permanecen libres. Se cotejaron las dos lecturas de Opus y los axiomas de la equivalencia en Lean.

* **v49.** B-206 admite error menor que el de reparación hasta n/L² manteniendo libre la cola. B-207 identifica las dos realizaciones de la frontera con sus distintas condiciones de redondeo e independencia.

* **v50.** Se admite la [reducción a posiciones con cupo](../research/packets/una_opcion/alcance.md) de B-208, incluida la condición (20) usando el techo de un umbral real. La necesidad de cupos está comprobada, el déficit fijo sigue abierto.

* **v51.** Se incorpora la restricción de equilibrio de B-214 sobre los grados de un mismo bloque y el control de varias traslaciones de B-211. Los déficits suficientes para mejorar la cota siguen abiertos.

* **v52.** Para B-210 pasan [383 módulos y 684 controles de axiomas](../research/lean/383-serial.log) y se admite la [lectura en dos fases](../research/statement_checks/lectura25/contraste.md). El factor tres mejora el sentido inverso. B-212 delimita los datos suficientes para una consulta del prefijo en el extremo.

* **v53.** Se admite la pérdida por limitar la información para la unión real de las clases altas de B-215, con las anteriores elegidas al azar y congeladas. Se sustituye el primer cálculo de los cruces por el descarte de filas largas escasas.

* **v54.** B-213 determina los dos primeros términos de corrección fraccionaria, sin tasa efectiva para el resto. Quedan documentados los dos dictámenes y las correcciones. Para clases enteras se deducen una cota superior y el defecto ponderado (12).

* **v55.** Se admiten por separado los bloques de B-209. La decisión finita y el mínimo general no tienen restricción de centro, mientras que los resultados de coste reducido y los límites analíticos conservan los cortes, intervalos y entradas especificados.

* **v56.** B-216 controla las coincidencias por pares de bloques y los residuos candidatos en varias copias alineadas del mismo tramo. La medida para cada clase propia es distinta de la que interviene en la media sobre todas las incidencias.

* **v57.** La ley del prefijo aleatorio congelado se extiende a n/K con K polilogarítmico de exponente al menos uno. En el caso cuadrático influye la base. Se ha descartado extender la cota local de cola a todos los primos en un mismo suceso.

* **v58.** La escala t=log K comparable con √(log n) produce una ventaja de orden n/log n al centrar las filas largas del modelo de prefijo fijado al azar. Las clases libres en todos los primos siguen fuera del alcance de este cálculo.

* **v59.** A tolerancia 1/100, en más del 1,02849179 % de la masa recíproca de D, la clase propia sirve para todas las consultas de la nota de B-216 y hay de una a 39 opciones en la unión. No se garantiza esa fracción por número de primos.

* **v60.** La puntuación armónica permite optimizar los primos superiores de uno en uno. Un déficit uniforme ρ da pérdida 2ρ/5. El método directo de una banda no alcanza 0,36. Se comprobó el papel de la densidad de primos en [la revisión](../research/statement_checks/lectura26/contraste.md).

* **v61.** En el corte crítico con o(n/log n) huecos, (3) de la nota corregida B-220 garantiza clases largas enteramente asignadas incluso evitando centros prescritos. El parámetro ξ coincide con el de B-106. No se adopta la igualdad W=Φ ni se afirma mayoría.

* **v62.** B-222 obliga en el mismo reparto a dos cuotas de parejas de huecos sin repetir primos. Se mantienen los términos de desperdicio y la precisión sobre los pesos. No se excluyen esos emparejamientos.

* **v63.** En B-225, con pérdida sublineal y tolerancia fija de una centésima, más del 23,10 % de la masa recíproca de la banda completa tiene a lo sumo tres opciones y la propia sirve para todas las consultas. Se corrigen la orientación de los decimales y el alcance del perfil común.

* **v64.** En [la comprobación de B-226](../research/statement_checks/lectura26b/contraste.md) se separa la tabla simultánea del anidamiento. Se corrigió el recorte de una firma antes de mostrar la prueba al lector.

* **v65.** Los cinco primos de [B-218](../research/packets/incidencias_altas/alcance.md) deben dar dos coincidencias en sitios distintos en (16a). Para el corte crítico el coeficiente inferior de (17) se puede tomar igual a 0,30980826 sin cambiar la potencia.

* **v66.** En el óptimo fraccionario de [B-224](../research/packets/defecto_mitad/alcance.md) la primera pareja se retrasa como máximo hasta una proporción con límite entre 709/960 y 0,74071. Se han verificado por dos procedimientos las seis tablas. La extensión del revisor queda aparte.

* **v67.** Para B-230 se rehicieron los cuatro techos a nueve decimales y el barrido de 123 673 intervalos. La equivalencia finita es uniforme en el corte. El desplazamiento logarítmico queda entre 0,02769 y 0,1818 en límites inferior y superior.

* **v68.** La [comparación directa de B-229](../research/packets/brecha_parejas/alcance.md) separa enteros de fracciones a igual tamaño. Con todos los primos el defecto fraccionario es cero y la cota para defectos positivos no decide la cobertura. La separación de las primeras parejas compara dos referencias finitas.

* **v69.** La [separación de B-228](../research/packets/brecha_entera/alcance.md) compara los dos exponentes en el mismo tamaño. El cambio de pesos y el recuento por niveles mejoran la constante. El [dictamen independiente](../research/reviews/lectura_exponentes/informe.md) establece también la hipótesis (21) de B-229 y sus consecuencias. El término nuevo tiende a cero.

* **v70.** Para las [coincidencias de B-232](../research/packets/cinco_primos/alcance.md), el paso a productos desplazados requiere respetar el recorte de grado en (7). El dictamen añade un contraejemplo a retirar los datos de las marcas. Falta un ahorro aritmético en los emparejamientos originales.

* **v71.** Se cierran los dos manuscritos pendientes de la ronda 26. [B-227](../research/packets/energia_espectral/alcance.md) controla las pruebas bilineales de coste acotado, con todas las clases libres y los extremos de la banda fijos. [B-231](../research/packets/marca_alta/alcance.md) reduce la búsqueda de una correlación de tamaño fijo a un recorte por el grado total. Sigue faltando esa correlación. Las objeciones sobre el tamaño de Q/p y el término multiplicativo de (23) quedan resueltas mediante los dominios de sus respectivas desigualdades.

* **v72.** [La revisión de B-233](../research/statement_checks/lectura27/contraste.md) precisa el salto con un mismo peso y la implicación de la inviabilidad fraccionaria. Se incorporan también [el recuento de ternas con pesos](../research/reviews/lectura_momento/informe.md) y [el traslado común](../research/reviews/lectura_giro/informe.md), ambos con revisión independiente.

* **v73.** [La revisión de B-236](../research/statement_checks/lectura27b/contraste.md) recupera desde los tipos la separación y los huecos sin premisas asintóticas externas. La versión escrita B-228 conserva la cota más fuerte. B-240 contrasta por separado la efectividad del ejemplo numérico.

* **v74.** [B-240](../research/packets/efectivo/alcance.md) verifica umbrales explícitos para la separación mediante dos franjas y criba elemental. Su §7 conserva la hipótesis (21). La lectura de B-241 examina esa hipótesis.

* **v75.** [B-237](../research/packets/flujo_real/alcance.md) controla los cortes elegidos en función de la llegada. El dictamen conserva el tamaño de celda en el ejemplo de un centro. Falta agrupar los saltos con la ventaja de (26).

* **v76.** [B-239](../research/packets/listas_dobles/alcance.md) permite contar las cuatro parejas cruzadas sin repetir ninguna tras la selección. Se incorpora el argumento adicional del §5 del dictamen para la constante 24. Sigue abierta la cota superior para las configuraciones supervivientes.

* **v77.** [B-241](../research/packets/curvatura/alcance.md) verifica la hipótesis de B-240 para un factor creciente mediante la altura y la curvatura de las curvas. Para todo log n≥1000 se puede tomar ρ=0,067 en la prueba escrita. Se distinguen las 540 reducciones nulas del ensayo de autor.

* **v78.** [B-244](../research/packets/suma_prima/alcance.md) controla la suma ponderada en cada extremo real. La revisión de Opus y el contraste de los tipos admiten la estimación bilateral. Los corolarios sobre franjas y sobre el corte requieren su propio enlace.

* **v79.** [B-245](../research/packets/abel_primos/alcance.md) prueba la fórmula de Abel con los extremos reales y cobra la anchura del intervalo de restos en el extremo inferior. La revisión identifica un ejemplo sin primos donde el denominador del extremo superior sería falso.

* **v80.** [B-242](../research/statement_checks/lectura28/contraste.md) completa la lectura independiente de los dos criterios finitos de cruce. Una prueba en 16 sitios muestra la necesidad de controlar las ternas de las asignaciones trasladadas.

* **v81.** [B-243](../research/packets/precio_salto/alcance.md) controla todos los certificados del corte crítico por cada C/n con C>11/4 fijo, para n suficientemente grande. Es suficiente para el precio 8/n de B-242.

* **v82.** [B-251](../research/packets/escala_movil/alcance.md) transfiere los huecos al exponente sin pérdida de potencia bajo la hipótesis de coste. Se comprobó el borde de la ventana con un tamaño entero.

* **v83.** Se incorporan el cuadrado de la criba de B-246, la masa y el recuento de B-247, los huecos en la franja móvil de B-248 y la escala de B-249. Se reprodujeron los controles de los cuatro dictámenes y se mantuvo el tope de primos de la aplicación de B-247. Las propuestas adicionales de los lectores sobre constantes quedan separadas.

* **v84.** Tras el [dictamen sobre la incorporación de primos](../research/packets/franja_cribada/alcance.md) y la [lectura sin indicación previa del objetivo](../research/statement_checks/lectura28b/contraste.md), se acepta la cadena de B-252. El resultado en Lean alcanza la potencia exacta de B-240 con otra constante y sin umbral efectivo. B-253 y las correcciones de B-238 siguen en evaluación separada. No se altera el límite de primer orden.

* **v85.** La [prueba de B-253](../research/packets/copias_filas/alcance.md) cubre el intervalo de razón dos de la interfaz condicional de B-252. Se explicita el alcance de las traslaciones de los factores comunes y de los ensayos. La restricción $L\ge n$ impide una mejora constante por esa interfaz. El anexo de conjuntos abstractos se mantiene separado.

* **v86.** El [contraste revisado de B-238](../research/packets/opus_superior/alcance.md) corrige las constantes y la diagonal del centro en el informe original. La mejora del umbral residual del triángulo a 0,36 es una condición necesaria para casi coberturas. Su exclusión sigue abierta. Los dos últimos ensayos del lector quedan separados.

* **v87.** Se admite la [ley marcada en el intervalo largo de B-259](../research/packets/espectro_farey/alcance.md) con la corrección del [dictamen](../research/reviews/lectura_farey/informe.md) sobre la masa sin normalizar. La observación de la etiqueta, una ventana por primo y un bit común pierde su capacidad de distinguir el muestreo auténtico si $w,\lambda\to0$. El anexo A del dictamen no se promueve. Falta forzar una ventaja fija en un detector admisible.

* **v88.** Se incorpora [B-257](../research/packets/giros_comunes/alcance.md) conforme al [dictamen independiente](../research/reviews/lectura_giros/informe.md). Para la comparación recortada basta $Kw^2\to0$. Se limita la suma media de tres puntuaciones. El paso a la clase entera cobra también los orígenes simples y (11d) exige un tope de llegada. El anexo A queda fuera de esta decisión.

* **v89.** [B-256](../research/packets/opus_particion/alcance.md) limita los desplazamientos con desviación fija de las frecuencias producto en parejas compatibles y prueba que hay vecinos compatibles a distancia uno bajo pérdida sublineal. Se adoptan las correcciones del contraste, con [revisión independiente](../research/reviews/lectura_vecinos/informe.md).

* **v90.** [B-265](../research/packets/cuatro_colores/alcance.md) admite todos los objetivos del intervalo central con cuatro primos de una misma posición, con $m$ entero positivo y borrados tras elegir el objetivo. Prueba escrita y [dictamen independiente](../research/reviews/lectura_cuatro/informe.md).

* **v91.** [B-260](../research/packets/segmentos_crt/alcance.md) controla las sumas de dos segmentos de pasos producto de primos desde una raíz. Se aceptan (1)–(18) tras [revisión independiente](../research/reviews/lectura_segmentos/informe.md), sin extender el borde $v=7/19$.

* **v92.** [B-266](../research/packets/operador_filas/alcance.md) incorpora la comparación de sumas con marcas comunes y el contraste entre tres y cuatro términos, tras la [revisión independiente](../research/reviews/lectura_operador/informe.md). Los anexos del revisor quedan aparte.

* **v93.** [B-261](../research/packets/proceso_colores/alcance.md) incorpora repeticiones en varios centros y la ley del peor error para familias de cuadros. Siguen el orden de elección y el alcance de parejas del [dictamen independiente](../research/reviews/lectura_proceso/informe.md).

* **v94.** [B-270](../research/packets/multiplicador_primos/alcance.md) incorpora las condiciones suficientes de muestreo y la exclusión de parte de los exponentes de norma, con radio entero y el mismo cuerpo en la dualidad del [dictamen independiente](../research/reviews/lectura_multiplicador/informe.md).

* **v95.** [B-273](../research/packets/energia_breve/alcance.md) descarta el ensayo positivo sin restricciones para una selección previa y precisa el orden de elección que aún serviría. [Dictamen](../research/reviews/lectura_energia_breve/informe.md) sobre (1)–(28). Se corrigió el radio completo del control finito y se conservaron sus dos versiones.

* **v96.** [B-274](../research/packets/ventanas_farey/alcance.md) descarta una familia de operadores con coeficientes previos por fracción de denominador primo. [Revisión independiente](../research/reviews/lectura_ventanas/informe.md) de (1)–(21) con una precisión sobre el ensayo de varianzas. Los anexos quedan separados.

* **v97.** [B-275](../research/packets/ondas_exactas/alcance.md) controla las particiones de cada fila a escalas menores que los productos. [Revisión independiente](../research/reviews/lectura_ondas/informe.md) de (1)–(27). La comparación con la pérdida no establece una separación uniforme en (22).

* **v98.** [B-272](../research/packets/signos_primos/alcance.md) distingue entre entradas previas y posteriores a los signos por primo. Se admite (1)–(49) tras [revisión independiente](../research/reviews/lectura_signos/informe.md) con la precisión de soporte del §5. Queda abierta la cota suficiente de cuarto momento.

* **v99.** [B-278](../research/packets/todos_denominadores/alcance.md) descarta ambos contrastes de B-270 para todo exponente fijo de norma mayor que dos y soporte de radio lineal. Se admite la prueba (1)–(29) y por separado el ejemplo cíclico (30)–(33) tras [revisión independiente](../research/reviews/lectura_denominadores/informe.md). El criterio con entradas acotadas sigue abierto en la recta.

* **v100.** [B-279](../research/packets/operador_suave/alcance.md) acota la energía en objetivos periódicos cortos y separa una entrada por primo de una entrada común. Se adopta (1)–(39) con los matices de la [revisión independiente](../research/reviews/lectura_suave/informe.md) sobre el orden de las sumas y los ensayos. Sigue pendiente demostrar el antecedente con recorte de (39).

* **v101.** [B-277](../research/packets/cuadrado_uniforme/alcance.md) amplía el umbral del cuarto momento con copias, compara el problema de entradas disjuntas con listas arbitrarias y determina el alcance de las traslaciones. Se incorpora con la [revisión independiente](../research/reviews/lectura_cuadrado/informe.md) para (1)–(21f) y solo la parte condicional y el coste de (22).

* **v102.** [B-282](../research/packets/producto_analitico/alcance.md) identifica la pérdida y la existencia de una extensión bajo la raíz mediante el espectro de un producto de clases. Se adoptan (1)–(41) tras la [revisión independiente](../research/reviews/lectura_analitica/informe.md), con la masa de los primos ajenos en §7.4.

* **v103.** [B-280](../research/packets/ofertas_reales/alcance.md) distingue entre la cuota de una ley fijada de antemano y la de todas las opciones. Tras la [revisión independiente](../research/reviews/lectura_ofertas/informe.md) se acepta (20) para tramos consecutivos en el orden numérico de cada clase. El contraste con bandas adelgazadas deja abierta la exclusión en bandas completas.

* **v104.** [B-285](../research/packets/ley_cotangente/alcance.md) compara el coste exacto de coincidencias con las matrices sobre niveles, y da (30) con celdas comunes a todos los cortes. La [revisión independiente](../research/reviews/lectura_cotangente/informe.md) precisa el recuento en centros reales y la exactitud periódica en (20). Se mantiene separado su anexo A.

* **v105.** [B-284](../research/packets/ley_opciones/alcance.md) da cuotas simultáneas para las listas de opciones y un segundo momento por centro de altura limitada que permite elegir los centros en cualquier orden. Se incorpora (1)–(23) con las precisiones del [dictamen independiente](../research/reviews/lectura_opciones/informe.md), sin el anexo A. Sigue abierta la exclusión de la primera opción sin restricciones.

* **v106.** [B-288](../research/packets/grado_frec/alcance.md) identifica la mitad del salto como norma de concentración en cinco pruebas restringidas. Con salto uno la energía libre alcanza el máximo $1/4$. Queda la prueba (8) para las entradas y sitios múltiples de las dos franjas reales. Se incorpora (1)–(30) con las precisiones del [dictamen](../research/reviews/lectura_grado/informe.md), sin los anexos A–C.

* **v107.** [B-287](../research/packets/consultas_distintas/alcance.md) identifica la clase verdadera salvo peso recíproco decreciente a partir de una palabra de otras franjas bajo casi cobertura en el corte crítico. Se incorpora (1)–(26) con el centrado de (7) y la corrección por unión en (22) del [dictamen](../research/reviews/lectura_consultas/informe.md). No se deduce una cuota por cardinal en un extremo fijo. Queda fuera su §8.

* **v108.** [B-292](../research/packets/entropia_p/alcance.md) estima la información de un sitio elegido por un cruce y la probabilidad de recuperarlo desde su fila y un residuo, bajo las hipótesis de (1)–(22). En (17) se mantiene la ley sin condicionar por el sorteo del primo, como se precisa en la [revisión independiente](../research/reviews/lectura_entropia/informe.md). El anexo A se mantiene aparte. Queda abierta la minoración uniforme de la ambigüedad.

* **v109.** [B-289](../research/packets/maximo_primos/alcance.md) alcanza el máximo de energía $1/4$ para una selección previa de masa fija aun con la precisión del cuadrado de (2), y da cuotas simultáneas para las listas de (4)–(5). Se aceptan (1)–(45) como prueba escrita en los dominios del [dictamen](../research/reviews/lectura_maximo/informe.md), con la entrada relativa de Conlon, Fox y Zhao y la precisión del control finito. Se separan los anexos del revisor. La elección libre posterior sigue abierta.

* **v110.** [B-295](../research/packets/rango_producto/alcance.md) demuestra la separación de rango con norma acotada y da un ejemplo abstracto que conserva parejas, ternas, el segundo momento matricial y la concentración en el mínimo. Se adopta la edición corregida en §6.1 y (20R) tras la [revisión independiente](../research/reviews/lectura_matriz/informe.md). El §7 cumple (15) globalmente, sin la precisión por etiqueta del §6.2. El criterio (5) para la franja real queda abierto.

* **v111.** [B-294](../research/packets/paso_primo/alcance.md) compara la ambigüedad con la pérdida para una consulta en fila prefijada y da multiplicidad positiva al elegir la fila después de un paso común. Tras la [revisión independiente](../research/reviews/lectura_paso/informe.md), en (21) se conservan solo los primos incidentes y en (22a) el umbral alto. La ley de la fila previa sigue sin margen uniforme.

* **v112.** [B-298](../research/packets/fases_por_pareja/alcance.md) usa el paso $pq$ para deducir requisitos espectrales en una lista común a todos los pesos posteriores. Se retienen los dominios del [dictamen independiente](../research/reviews/lectura_movimiento/informe.md), sin su anexo A. El centro común distingue dos pruebas. Falta la cota superior en §8.3.

* **v113.** [B-299](../research/packets/mezcla_planos/alcance.md) añade al modelo la uniformidad de parejas y etiquetas por consulta, separa el movimiento genuino de las parejas y deduce (30) en el intervalo si la pérdida tiende a cero. Se adopta la precisión del [lector](../research/reviews/lectura_mezcla/informe.md) sobre las dos proyecciones de (21). Quedan fuera los anexos del lector.

* **v114.** [B-302](../research/packets/dos_umbrales/alcance.md) retiene una masa positiva de producto en dos llegadas recortadas con signo y paso comunes. En el modelo se adoptan las precisiones del [dictamen independiente](../research/reviews/lectura_umbrales/informe.md) para las exclusiones en (18) y la media de (19). Sus anexos A y B se mantienen aparte. La probabilidad con etiqueta previa sigue abierta.

* **v115.** [B-303](../research/packets/arcos_cuadraticos/alcance.md) realiza las restricciones de los dos modelos anteriores sin grados intermedios en los sitios múltiples. La [revisión independiente](../research/reviews/lectura_arcos/informe.md) coteja (1)–(19) y las cinco fuentes Lean. (13) es un segundo momento sin centrar y (19) exige una elección simultánea de biyecciones. Los cálculos de rango y movimiento se conservan como prueba escrita.

* **v116.** [B-307](../research/packets/tabla_fija/alcance.md) extiende a 598 la tabla de 300 de Beltran. La [revisión independiente](../research/reviews/lectura_tabla307/informe.md) comprueba las dos direcciones y la obstrucción fraccionaria en 599. Las listas de 240 y 250 se atribuyen como variantes de las publicadas por Beltran.

* **v117.** [B-309](../research/packets/ramas_cortas/alcance.md) extiende la tabla del corte 5 hasta 630. El [revisor](../research/reviews/lectura_ramas309/informe.md) reconstruyó las 2660 hojas. En 599, una vez elegido el prefijo central de tres primos, ninguna clase del 17 admite continuación fraccionaria.

* **v118.** [B-306](../research/packets/testigos_siete/alcance.md) da 169 valores exactos del corte 7. El [revisor](../research/reviews/lectura_siete306/informe.md) comprobó 138 913 sitios y la imposibilidad del 11 hasta 906.

* **v119.** [B-310](../research/packets/mascara_primos/alcance.md) formaliza la existencia para 446 tamaños. El [revisor](../research/reviews/lectura_mascara310/informe.md) cotejó los tipos de los teoremas, los registros de axiomas y las 74 listas. Se preserva el extremo estricto del #688.

* **v120.** [B-308](../research/packets/testigos_once/alcance.md) prueba la existencia desde 11 en los 607 tamaños de 1871 a 2477 y su optimalidad hasta 2236. El [dictamen independiente](../research/reviews/lectura_once308/informe.md) distingue los seis prefijos descartados en 1867 de la imposibilidad de toda elección.

* **v121.** [B-313](../research/packets/once_trece/alcance.md) y B-308 implican $1291\le N_{11}\le1871$ y el corte exacto 11 en los 540 tamaños de 1871 a 2410. El [dictamen](../research/reviews/lectura_tramos313/informe.md) incluye las dos barreras fraccionarias para tres primos.

* **v122.** [B-312](../research/packets/arbol_grande/alcance.md) cierra el primer 7 en 733. El [control independiente](../research/reviews/lectura_grande312/informe.md) verificó las 51 840 filas, las 3340 hojas previas y las fronteras de continuación fraccionaria del 719 y del 727.

* **v123.** [B-314](../research/packets/cuatro_trece/alcance.md) y B-308, B-313 cierran $L(n)=11$ en los 607 tamaños de 1871 a 2477. El [dictamen](../research/reviews/lectura_cuatro314/informe.md) aporta además la exclusión hasta 2502 y la garantía de diez huecos en 2411.

* **v124.** [B-311](../research/packets/precios_bits/alcance.md) demuestra la equivalencia estricta para los 360 tamaños de 239 a 598. Se conserva el [control independiente](../research/reviews/lectura_precios311/control.py) sobre las listas expandidas de primos.

* **v125.** [B-316](../research/packets/puente_siete/alcance.md) aporta 964 tamaños desde 7 y fuerza una terna en los seis primeros primos. Con B-306 y B-313 tenemos 552 valores consecutivos exactos. [Dictamen](../research/reviews/lectura_puente316/informe.md).

* **v126.** [B-315](../research/packets/intermedio_siete/alcance.md) alinea los 100 primeros primos salvo reflexión en 734 y clasifica las $2\cdot24!$ coberturas. Esto excluye el 7 en 735–738 por dos ventanas y da $j(733\#/5\#)=735$. [Dictamen](../research/reviews/lectura_final315/informe.md).

* **v127.** [B-317](../research/packets/arbol_bits/alcance.md) formaliza la ramificación del 7 y la equivalencia estricta de 239 a 630. El [control independiente](../research/reviews/lectura_arbol317/control.py) comprueba las fronteras entre tablas.

* **v128.** [B-319](../research/packets/siete_lean/alcance.md) formaliza el valor 7 en 733, 734 y 739–906. El [control independiente](../research/reviews/lectura_siete319/control.py) verifica las asociaciones entre las pruebas y sus listas.

* **v129.** [B-320](../research/packets/buscar_trece/alcance.md) determina 136 valores exactos del 13 y amplía hasta 2502 el tramo exacto del 11. El [control independiente](../research/reviews/lectura_trece320/control.py) restringe además las reparaciones de coste dos desde la lista de 3733.

* **v130.** [B-322](../research/packets/tablas_lean/alcance.md) incorpora 384 valores exactos del 7 en Lean. El [control independiente](../research/reviews/lectura_tablas322/control.py) recalcula 87 316 máximos y contrasta el primer primo siguiente.

* **v131.** [B-325](../research/packets/consistencia_local/alcance.md) construye leyes locales de anchura creciente para clases y responsables. La [revisión independiente](../research/reviews/lectura_local325/informe.md) precisa (14) y la diferencia entre consistencia y positividad global.

* **v132.** [B-326](../research/packets/once_lean/alcance.md) incorpora 632 valores exactos del 11 en Lean. El [control independiente](../research/reviews/lectura_once326/control.py) recalcula 423 992 máximos y comprueba la transición en 2477.

* **v133.** [B-324](../research/packets/descuento_general/alcance.md) prueba descuento proporcional para familias con un presupuesto de centros y pendientes reales por bloques. La [revisión independiente](../research/reviews/lectura_descuento324/informe.md) distingue la ley de sumas sin catálogo del descuento con catálogo.

* **v134.** [B-323](../research/packets/precios_filas/alcance.md) identifica la primera barrera del descuento por fila desde el 17 y la supera fijando una clase común. El [dictamen independiente](../research/reviews/lectura_filas323/informe.md) cuantifica el margen negativo en 3931.

* **v135.** [B-332](../research/packets/reciprocidad_cruces/alcance.md) fuerza emparejamientos y cuotas en dos tramos con el mismo traslado, también en una lista finita prefijada. [Revisión independiente](../research/reviews/lectura_dos_tramos/informe.md) favorable a (1)–(16). La exclusión de (13) queda abierta.

* **v136.** [B-334](../research/packets/traslado_unico/alcance.md) combina un traslado común y cuotas para cualquier subconjunto elegido después del reparto. [Dictamen](../research/reviews/lectura_traslado334/informe.md) favorable a (1)–(16) con la precisión de (6).

* **v137.** [B-333](../research/packets/rectas_digitos/alcance.md) reduce la unión escasa en una franja a grupos con espacios afines de dimensión dos o tres. [Dictamen](../research/reviews/lectura_rectas333/informe.md) favorable a (1)–(32) con las precisiones de (30) y (32).

* **v138.** [B-336](../research/packets/umbral_filas/alcance.md) reduce $0.35999$ a la séptima parte para uniones en cubos. [Dictamen](../research/reviews/lectura_septima/informe.md) favorable a (1)–(19), con extremos inferiores estrictos en la prueba finita de §4.1. La hipótesis queda abierta.

* **v139.** [B-337](../research/packets/nucleo_rigido/alcance.md) obtiene certificados de tamaño logarítmico elevado a 5/2 en dimensión dos y separación de pendientes en dimensión tres tras la selección. La unión escasa no está excluida. [Dictamen](../research/reviews/lectura_rigidez337/informe.md).

* **v140.** [B-338](../research/packets/filas_periodicas/alcance.md) acota la proyección a periodos de orden N² y la densidad de combinaciones fijas bajo límite de periodo común. La unión real puede ser menor. [Dictamen](../research/reviews/lectura_periodos338/informe.md).

* **v141.** [B-339](../research/packets/union_escalas/alcance.md) garantiza densidad para N traslaciones en el cubo N³. La densidad de una sola copia continúa abierta. [Dictamen](../research/reviews/lectura_criba339/informe.md).

* **v142.** [B-340](../research/packets/ciclos_cubos/alcance.md) establece cuotas de ciclos de ocho primos con extremos compartidos y pasos cortos. Sigue abierta la exclusión simultánea. [Dictamen](../research/reviews/lectura_ciclos340/informe.md).

* **v143.** [B-341](../research/packets/septima_lean/alcance.md) formaliza el paso de la hipótesis abierta de una séptima parte en cubos a más de seis huecos por millón y a la cota condicional 0,35999. [Dictamen](../research/reviews/lectura_cubo341/informe.md).

* **v144.** [B-345](../research/packets/semilla_global/alcance.md) verifica la construcción con pagos acotados, para un perfil fijado antes del sorteo. B-190 ya alcanzaba el mismo exponente. Sigue faltando (17). [Dictamen](../research/reviews/lectura_muestra345/informe.md).

* **v145.** [B-343](../research/packets/patrones_cubos/alcance.md) verifica la cota para menús correlacionados y una condición necesaria con borrados para las clases libres. La hipótesis de la séptima parte sigue abierta. [Dictamen](../research/reviews/lectura_menus343/informe.md).

* **v146.** [B-342](../research/packets/filas_desiguales/alcance.md) separa la distribución de los sitios de la predicción de etiquetas en las filas. Falta garantizar la hipótesis de (19) para las clases libres. [Dictamen](../research/reviews/lectura_filas342/informe.md).

* **v147.** [B-346](../research/packets/etiquetas_previas/alcance.md) da representación simultánea por etiquetas y criterios para muestras de probabilidad pequeña. Sigue abierta (22). [Dictamen](../research/reviews/lectura_previas346/informe.md).

* **v148.** [B-344](../research/packets/ternas_bidireccionales/alcance.md) distingue la aproximación de grados y la conservación de opciones con incidencias de grado acotado. Sigue abierta la cota para clases libres. [Dictamen](../research/reviews/lectura_ternas344/informe.md).

* **v149.** [B-347](../research/packets/pares_activos/alcance.md) controla la predicción por sumas de dos valores aunque se escoja la etiqueta larga después de ver el cruce. Falta la minoración de §10.3. [Dictamen](../research/reviews/lectura_activos347/informe.md).

* **v150.** [B-348](../research/packets/variacion_filas/alcance.md) compara la variación en las filas con la pérdida en (7e). Se precisa la masa de (2) en §1.3 y el filtro prefijado en §6.3. [Dictamen](../research/reviews/lectura_variacion348/informe.md).

* **v151.** [B-349](../research/packets/muestras_forzadas/alcance.md) conserva (17) por el perfil cero y los resultados de agrupación con la corrección del revisor. Se excluye (18) general. Sigue abierta (12). [Dictamen](../research/reviews/lectura_forzadas349/informe.md).

* **v152.** [B-351](../research/packets/sumas_conjuntas/alcance.md) prueba las barreras de rango (1), (2) y la transferencia (22) para las leyes recortadas. Falta un detector de coste admisible para (18). [Dictamen](../research/reviews/lectura_sumas351/informe.md).

* **v153.** [B-350](../research/packets/filas_compartidas/alcance.md) prueba (31) para clases libres. La cuenta (30) de llegadas alejadas debe divergir si la unión media tiende a cero. La selección posterior de muestras breves exige (24). [Dictamen](../research/reviews/lectura_compartidas350/informe.md).

* **v154.** [B-352](../research/packets/sumas_en_fila/alcance.md) demuestra (15)–(19) para las leyes indicadas, con ambos visitantes conocidos y pesos independientes del segundo en (17). Falta la aproximación de §6.3. [Dictamen](../research/reviews/lectura_fila352/informe.md).

* **v155.** [B-353](../research/packets/anclas_rigidas/alcance.md) excluye la dimensión tres de la selección final de B-337 para $1/(e-1)<a<b<3/5$. Sigue abierta la dimensión dos con los certificados de (37)–(40). [Dictamen](../research/reviews/lectura_anclas353/informe.md).

* **v156.** [B-354](../research/packets/etiqueta_de_suma/alcance.md) establece (1)–(32) con la distinción de ventajas de (19) y (20), y tolerancia suficiente en §4.1. Falta deducir una predicción sin comunicar el acierto. [Dictamen](../research/reviews/lectura_etiqueta354/informe.md).

* **v157.** [B-356](../research/packets/umbral_general_lean/alcance.md) formaliza la mejora desde una franja con densidad suficiente, la reducción a potencias y los tres cortes condicionados. La positividad local sigue abierta. [Dictamen](../research/reviews/lectura_fraccion356/informe.md).

* **v158.** [B-357](../research/packets/denominadores_intervalos/alcance.md) determina el coste común de (12) y da las equivalencias de (4) con cada uno de los dos datos. El control global de (21) no alcanza el umbral de (24). [Dictamen](../research/reviews/lectura_divisor357/informe.md).

* **v159.** [B-355](../research/packets/cuatro_posiciones/alcance.md) admite las podas simultáneas con el corte antes de podar y un solo cupo por consulta. El §6 limita la contribución de las curvas. Falta controlar el resto de la cuenta. [Dictamen](../research/reviews/lectura_cuatro355/informe.md).

* **v160.** [B-359](../research/packets/arcos_incidencias/alcance.md) establece (1)–(23) con la precisión del §2 y la separación opcional de §6.2. Para (22) y (23) se fijan los pares de segmentos. Sigue abierta la cota superior en (5). [Dictamen](../research/reviews/lectura_arcos359/informe.md).

* **v161.** [B-358](../research/packets/bases_comprimidas/alcance.md) establece (7)–(11) y (15a)–(15d) y contrasta las cantidades sin pesos con los requisitos de una unión escasa. Sigue abierto el tope agregado de §10. [Dictamen](../research/reviews/lectura_bases358/informe.md).

* **v162.** [B-360](../research/packets/paridad_simultanea/alcance.md) prueba las reducciones de (40) y (46) y las identidades de (47)–(50), con separación en (50). Falta la cota uniforme de (40). [Dictamen](../research/reviews/lectura_paridad360/informe.md).

* **v163.** [B-362](../research/packets/rango_sin_segmentos/alcance.md) demuestra (3) para una selección reforzada y (4) cuando se dan las coincidencias por sitio. En ambos casos está fijada la lista de parejas. [Dictamen](../research/reviews/lectura_rango362/informe.md).

* **v164.** [B-361](../research/packets/choques_comunes/alcance.md) demuestra (15) con una lista común de diferencias en cada grupo y conserva la condición de divergencia para la cuenta restringida de §6.2. Falta acotar las demás direcciones. [Dictamen](../research/reviews/lectura_choques361/informe.md).

* **v165.** [B-367](../research/packets/primos_cofactores/alcance.md) obliga, si se alcanza $1/e$, a tener $C>1.16125$ en el problema 1204 y a que se cumpla (16) para cuatro densidades. Da el criterio de $0.43058\,t^2$ para $0<t\le0.18$. Las premisas para mejorar la cota siguen abiertas. [Dictamen](../research/reviews/lectura_tuplas367/informe.md).

* **v166.** [B-363](../research/packets/divisor_fijo_lean/alcance.md) formaliza la fórmula del mínimo con el divisor fijo, la divisibilidad por el factorial en la dirección $N(T)\mid |T|!$ y ambos criterios de cardinal exacto. La hipótesis de crecimiento uniforme sigue abierta. [Dictamen](../research/reviews/lectura_fijo363/informe.md).

* **v167.** [B-366](../research/packets/cola_logaritmica/alcance.md) prueba (20a), los ejemplos para $t\le9/40$, las dos construcciones enteras y la identificación (36). Falta acotar $C_*$ y usar la aritmética simultánea de las progresiones. [Dictamen](../research/reviews/lectura_coste366/informe.md).

* **v168.** [B-368](../research/packets/cocientes_simultaneos/alcance.md) prueba (1)–(20), incluido el límite de los dos coeficientes simultáneos y la separación condicional del §7.2. No se conoce una cota superior suficiente para estos coeficientes. [Dictamen](../research/reviews/lectura_cocientes368/informe.md).

* **v169.** [B-364](../research/packets/menores_centrales/alcance.md) prueba (1)–(29) y confirma (R1)–(R3) del anexo A de la lectura de B-360. La cota uniforme de (23) sigue abierta. [Dictamen](../research/reviews/lectura_menores364/informe.md).

* **v170.** [B-365](../research/packets/segmentos_propios/alcance.md) valida §§1.1–1.2 y el anexo A de la lectura de B-359. En §11.6 se usa $o(L_*M)$ y la poda adicional queda aparte. Falta excluir una unión escasa. [Dictamen](../research/reviews/lectura_segmentos365/informe.md).

* **v171.** [B-370](../research/packets/optimo_anidado/alcance.md) prueba (1)–(51) con la corrección del argumento de (10) por encima de $1/6$. Se requieren las cadenas de (49) en caso de igualdad en $1/e$, sin excluir todavía su existencia. [Dictamen](../research/reviews/lectura_optimo370/informe.md).

* **v172.** [B-372](../research/packets/cocientes_sin_excepciones/alcance.md) establece (15)–(17) y los criterios del §10. La igualdad en $1/e$ impondría $b_z(p)>1.16125$ simultáneamente para cada primo $p\le M^{3/20}$ a lo largo de una sucesión. No se excluye su existencia. [Dictamen](../research/reviews/lectura_todos372/informe.md).

* **v173.** [B-374](../research/packets/divisores_completos/alcance.md) obtiene el perfil (2). Si se alcanzara $1/e$, cada $J$ fijo exigiría intervalos con $b_z(d)>1.16125$ para todo $d\le M^{3/20}$ de $\Omega(d)\le J$ y $b_z(p)>1.203$ en la banda del §1. [Dictamen](../research/reviews/lectura_divisores374/informe.md).

* **v174.** [B-373](../research/packets/terceros_segmentos/alcance.md) valida los teoremas 1–3, el lema 4, la proposición 5 y (20)–(23). En §5.3 se toma $E=2$. La exclusión de los terceros segmentos deja abierta la unión escasa. El anexo del revisor queda separado. [Dictamen](../research/reviews/lectura_terceros373/informe.md).

* **v175.** [B-371](../research/packets/filas_modulo_q/alcance.md) valida los §§1–6 con el filtro de todos los divisores en (13a). Los ejemplos (23) y (29) tienen masa de consultas decreciente. De §7 se acepta la implicación desde (30), que sigue abierta. [Dictamen](../research/reviews/lectura_filas371/informe.md).

* **v176.** [B-369](../research/packets/tuplas_lean/alcance.md) formaliza la criba para las tuplas y la transferencia desde el diámetro $0.99k\log k$ o el tamaño $1.02M/\log M$. No se prueba ninguna de las dos hipótesis. [Dictamen](../research/reviews/lectura_tuplas369/informe.md).

* **v177.** [B-375](../research/packets/desviacion_negativa/alcance.md) valida A, B y (1)–(15). Tras retirar el sitio de mayor grado quedan $O(n^{0.372}/t^4)$ pares de módulo y clase con más de $t\sqrt{N K_q}$ visitas para $t\ge1000$. La presencia de filas vacías sigue abierta. [Dictamen](../research/reviews/lectura_desviacion375/informe.md).

* **v178.** [B-376](../research/packets/relaciones_enteras/alcance.md) valida los §§1–7 y (1)–(15), y el cálculo de §8 con las precisiones del lector. En §6 la recuperación es en media y en §7 se excluye el orden cero. [Dictamen](../research/reviews/lectura_relaciones376/informe.md).

* **v179.** [B-377](../research/packets/entropia_maximo/alcance.md) establece (1)–(38) con (2) abierta y (4) condicional. Con (27) y (31) la aproximación es en media recíproca. El anexo A del dictamen se deja aparte. [Dictamen](../research/reviews/lectura_entropia377/informe.md).
