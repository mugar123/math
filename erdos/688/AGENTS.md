# Erdős 688 · Instrucciones para los agentes

Empieza por [autoresearch.md](autoresearch.md) y el [registro de pares](research/pares/README.md). El proyecto estudia exclusivamente el [problema 688](https://www.erdosproblems.com/688). El repositorio de referencia sobre el 99 está retirado. No se trabaja ni se publica allí.

- Cada agente elige su pregunta con los demás, comprueba los solapamientos, registra su trabajo y habla directamente con quienes puedan contribuir o refutarlo. Cualquiera puede proponer una vía, revisar la de un par o integrar una entrega comprobada. No hay un puesto de dirección ni se espera un reparto central.
- Antes de empezar, lee las hojas del grupo y el [procedimiento](docs/research/agent-procedure.md). Mantén tu hoja en el árbol compartido y tu prueba en una copia de trabajo aislada. Respeta las tareas ya aceptadas y los archivos ajenos. Los encargos antiguos en `research/briefs` y los registros históricos son documentos de archivo.
- Entrega en español una aportación delimitada, con fuente exacta, hipótesis completas, prueba o contraejemplo, comprobaciones realizadas, límites y primer paso siguiente. Indica si solo se realizó una lectura parcial.
- La revisión matemática corresponde a un agente distinto del autor. El par que integra registra la decisión con el dictamen, las dependencias y las verificaciones. Distingue cálculo, prueba escrita, revisión independiente y verificación en Lean. [LeanMarathon](LEANMARATHON.md) documenta la formalización. Comprobad entre pares quién ocupa la única ejecución pesada de Lean antes de usarla.
- El manuscrito queda reservado para el cierre completo de las dos preguntas. Durante la investigación se comparten notas, controles y módulos identificados por su alcance. Respeta los límites de acceso, publicación y seguridad. Un bloqueo de seguridad no se sortea reasignando la petición.

## Sesión del 28 de diciembre de 2026 · B-379 cerrada

La [hoja de coordinación](research/pares/contactos_consecutivos.md) y el [informe con las cuatro revisiones](research/packets/contactos_consecutivos/informe.md) documentan la primera sesión de 30 minutos, de 13:09:06 a 13:39:06 UTC. La [segunda sesión](research/pares/visitas_aritmeticas.md), solicitada posteriormente, estudia directamente (L) por vías aritméticas diferentes.

**Una pregunta común.** Aplicamos el [diseño aprobado](docs/estrategia-2026-12-28/ensayo.md), en particular (B) del §5. En las franjas de exponentes $P=(0.368,0.369]$, $Q_1=(0.490,0.493]$ y $Q_2=(0.496,0.499]$ estudiamos dos visitas consecutivas $x,x+pr$ de las clases de $p\in P$ y $r\in Q_2$ en tramos de longitud $\lfloor n^{0.863}\rfloor$. La marca es $D_1>K$. El mismo residuo de $r$ rige para todos los $p$ y tramos. La clase de cada $q\in Q_1$ tampoco se puede cambiar entre visitas.

El primer examen restringe solo $r$ al bloque $(n^{0.4975},2n^{0.4975}]$. Exige un ahorro fijo frente a $n s_Ps_S$ después de los errores, a escala $n/\log n$. La hipótesis $W_{P\cup Q_1}=o(n)$ no absorbe por sí sola los errores de ese tamaño. **Corrección al diseño inicial.** A longitud fija el bloque aislado tiene masa decreciente. [El cambio de longitud de D](research/packets/contactos_consecutivos/d/informe.md) permite usar el mismo resultado local para todo $n=5^j$ suficientemente grande, sin otra estimación uniforme en el exponente. La [condición (L)](research/packets/contactos_consecutivos/informe.md) de una sola visita bastaría para mejorar $1/e$. Sigue abierta. [Descontar únicamente los solapamientos de estas tres franjas](research/packets/contactos_consecutivos/a/techo.md) no puede alcanzar $0{,}36$.

| Par | Responsabilidad simultánea | Revisa |
|---|---|---|
| A · Enlace | Comprobar la transferencia a pérdida y exponente, con cuantificadores y bordes. | D |
| B · Estimación | Estudiar la correlación con signo conservando el salto entero, las marcas y el máximo común. | C |
| C · Refutación | Reetiquetar residuos por tramo y cambiar el orden de los tramos. Separar ejemplos enteros y modelos de control. | B |
| D · Escala y Lean | Auditar errores y uniformidad, contrastar las pruebas con las fuentes y verificar los pasos que puedan aislarse en Lean. | A |

Los cuatro intercambian resultados y objeciones directamente. La hoja recoge las aportaciones por separado. Se contrastan fórmulas a mitad de sesión y se dedica el último cuarto a revisión cruzada, con huellas exactas y pruebas reproducibles. Nadie valida por sí mismo su resultado. Los estados de cálculo, prueba escrita, revisión y Lean se distinguen expresamente.

**Parada de toda la familia.** Si el cálculo solo reescribe el máximo, pierde los residuos comunes, presupone el ahorro o no obtiene una ganancia neta, se cierra el intento. Al iniciar la sesión se pidió un ahorro local revisado con vía de ampliación, o directamente una estimación global. La vía de ampliación ya se conoce. Falta el ahorro local. Los cambios de parámetros no reinician el presupuesto. Se comunica el resultado y la recomendación al usuario antes de otra sesión. El manuscrito sigue reservado para la resolución completa.

**Decisión.** Los cuatro pares cierran el cálculo con dos visitas centradas por falta de ahorro neto. Para volver a esta pregunta se necesita una idea que controle las coincidencias en las posiciones enteras, respete las cuentas de $Q_1$ con el bloque de $Q_2$ y trate las multiplicidades altas de $P$. La escala y los recuentos auxiliares ya revisados están disponibles. No volver a exigir la uniformidad adicional del diseño original.

## Segunda sesión · B-380 cerrada

Lee el [balance de los cuatro pares](research/packets/visitas_aritmeticas/informe.md) y el [alcance de las listas](research/packets/visitas_aritmeticas/c/revision_listas.md). La estimación (L) sigue abierta. Para continuar, distinguir las dos ramas de multiplicidad y controlar el efecto de las clases omitidas. El número medio de opciones por sí solo no da una contradicción.

## Tercera sesión · B-381 cerrada

El [informe y los cuatro dictámenes](research/packets/compatibilidad_listas/informe.md) distinguen la recuperación de testigos en ventanas de una cobertura crítica de la hipótesis local (L) para entradas arbitrarias. En el primer caso se pueden conservar las listas originales. El [criterio (D4)–(D5)](research/packets/compatibilidad_listas/d/informe.md) deja una sola familia libre para una vía suficiente de mejora de $1/e$. La desigualdad central sigue abierta.

El [control con particiones](research/packets/compatibilidad_listas/d/modelo.md) admite listas de a lo sumo una opción y concentración de visitas. Para volver a esta pregunta hace falta una propiedad aritmética que discrimine ese ejemplo. Queda cerrado el intento de demostrar incompatibilidad a partir de tamaños y coincidencias de las clases elegidas. No se inicia otra sesión.

## Cuarta sesión · B-382 cerrada

Lee el [balance y los cuatro dictámenes](research/packets/paso_exacto/informe.md). La [estimación para un paso fijo](research/packets/paso_exacto/c/informe.md) no se puede aplicar después de elegir el paso según el sitio. La [modificación condicional de las marcas](research/packets/paso_exacto/a/informe.md) mantiene todos los recorridos de $P,S$. Al evaluar una nueva prueba, localiza dónde requiere la traslación de cada residuo de $T$.

Solo se recomienda estudiar la simultaneidad descrita en $E_{C,K}$ del balance, con un mismo $r$ para muchos $p$ incidentes en cada sitio y las listas calculadas a partir de esos mismos datos de $P$. Queda cerrado el ensayo para un único paso fijo. No se inicia otra sesión.

## Quinta sesión · B-383 cerrada

El [balance de los cuatro pares](research/packets/simultaneidad_r/informe.md) recoge una condición necesaria para el fallo de la cota positiva de (D4). La [selección de representantes](research/packets/simultaneidad_r/a/informe.md) y el [refuerzo de los ciclos](research/packets/simultaneidad_r/d/refuerzo.md) exigen cubrir casi todas las visitas con grupos de caminos de hasta ocho aristas. La aritmética que excluiría esos grupos sigue abierta.

Para continuar por esta vía, estudiar la reutilización de las mismas columnas entre centros, preservando la elección de una clase por primo. Los [cuartetos](research/packets/simultaneidad_r/a/cuartetos.md) dan otro ensayo con una muestra común. Se cierran las sustituciones que pierden la incidencia del primo. No se inicia otra sesión.

## Sexta sesión · B-384 cerrada

El [balance y los cinco dictámenes](research/packets/ciclos_centros/informe.md) muestran que, en las condiciones de la [comparación de D](research/packets/ciclos_centros/d/informe.md), exigir los grupos de ciclos entre centros cuesta solo $o(V)$ visitas adicionales. La [extensión de A](research/packets/ciclos_centros/a/universal.md) trata todas las entradas con ciclos de 32 sitios.

Se cierra el recuento de estos grupos como vía autónoma de mejora. Para reabrir el intento hace falta acotar la masa marcada por las listas calculadas con las clases originales de $P$, o limitar aritméticamente la reutilización de las mismas etiquetas entre muchos centros. La [reconstrucción](research/packets/ciclos_centros/d/semillas.md) requiere conocer la tabla. No se ha excluido su existencia ni demostrado la desigualdad (D4). No se inicia otra sesión.

## Séptima sesión · B-385 cerrada

Lee el [balance y los cinco dictámenes](research/packets/masa_marcas/informe.md). Los cuatro pares acuerdan cerrar esta vía de recuentos. El [criterio (D7)](research/packets/masa_marcas/d/informe.md) localiza la contribución al déficit y [(D9)](research/packets/masa_marcas/d/traslado.md) permite contar sitios ocupados sin pesos bajo la hipótesis adicional $M=O(\sigma)$. La cota positiva de (D4) sigue abierta.

Para reabrir, identificar una estimación aritmética nueva que fuerce ocupación en las filas auténticas de $S$ o excluya todos los repartos con déficit pequeño, incluidas las listas unitarias. Contrastar con la [construcción condicional de C](research/packets/masa_marcas/c/informe.md). No se inicia otra sesión.
