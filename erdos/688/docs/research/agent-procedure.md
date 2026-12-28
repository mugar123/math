# Procedimiento de agentes para Erdős 688

[Entrada breve](../../autoresearch.md) · [Trabajo entre pares](../../research/pares/README.md) · [Estado](../STATE.md) · [Obstáculo](bottleneck-brief.md) · [Catálogo, relevos y prioridades](priority-state.json)

## Acuerdo entre pares

La coordinación es directa. Quien tenga una pregunta la propone en su hoja del árbol compartido y avisa a los pares que puedan aportar una idea o detectar un error. Cada participante lee las hojas al elegir su siguiente cuestión, al recibir un aviso y antes de cerrar una entrega. Una respuesta útil contiene la objeción o el avance matemático, sus hipótesis y una prueba o un contraste concreto. Si dos agentes coinciden, pueden dividir los casos o acordar una revisión independiente. Las hojas se escriben por separado para poder trabajar en paralelo.

El trabajo matemático, la revisión y la integración pueden cambiar de manos. Ningún agente distribuye todos los encargos ni decide por sí solo si un resultado está demostrado. Las ideas exploratorias caben en las hojas. Al convertirse en una investigación delimitada o un dictamen, la contribución se registra en el catálogo, con autor y versión.

## 1. Comprobar la base

En cada sesión, ronda, cambio de vía y entrega se cotejan la referencia de trabajo y las versiones `state_version`, `priority_revision` y `catalogue_revision`. Repetir aproximadamente cada hora en una pausa natural si la ronda se alarga. Revisar primero `git status --short`, `git remote -v`, `git rev-parse HEAD` y `git rev-parse main`. Este proyecto nació sin servidor Git. Su referencia es la rama local `main`. Si el usuario conecta un remoto del **688**, actualizar la referencia autorizada al empezar. Obtener sus cambios no actualiza la copia de trabajo.

Conservar siempre los cambios ajenos. Cada agente prepara su rama o copia de trabajo aislada y registra la base. Consulta las instrucciones vigentes en la copia común aunque tu rama tenga una versión anterior. Si solo se dispone de una entrega comprimida, usar los SHA-256 de los ficheros, indicar la falta de cobertura remota y no inferir que faltan intentos ajenos. Los agentes leen la fuente exacta y todas las hipótesis y demostraciones de las que depende el paso, incluidas las secciones citadas indirectamente. El [mapa](../../research/maps/688_map.md) solo facilita la navegación.

## 2. Consultar los relevos y reservar el trabajo propio

Quien vaya a investigar revisa el último relevo de cada asunto relacionado, su evidencia, el [diario](../../research/journal.md) y los [intentos anteriores](../../research/attempts.tsv). Un comentario en prosa puede invalidar un encargo. Una lista vacía de controles indica cobertura desconocida. Las fichas anteriores a la migración quedan como antecedentes históricos. Una pregunta explícita del usuario tiene prioridad.

```sh
python3 scripts/find_overlap.py --refresh --json
python3 scripts/find_overlap.py --task B-146
python3 scripts/choose_research_task.py --count 1 --json
```

La clave de alcance combina las huellas de las fuentes, el dominio y la pregunta. El método, la semilla y el trabajador no cambian la clave. Los sorteos omiten lo completado, suspendido o reservado y evitan claves repetidas. Una revisión solicitada expresamente puede coincidir con una producción. Comprobar que el revisor es independiente y que va a leer la versión objeto de examen. Una revisión ya terminada no se repite por cambiar de lector.

La caché solo cubre la copia de este proyecto. Los comandos aceptan `--cache RUTA` y `--coordination-cache RUTA` respectivamente. Si se altera la base, la revisión, el catálogo o cualquier fuente referida hay que reevaluar las diferencias. Para tomar una cuestión, usa `--task ID --role producer --claim --worker NOMBRE` en la copia compartida. Para aceptar una revisión usa `--role reviewer`. Con una base distinta en otra rama se perdería la exclusión mutua. La herramienta bloquea únicamente la transacción de escritura y rechaza una instantánea caducada. Si un par acaba de cambiar el registro, consulta esa diferencia, renueva tu instantánea y vuelve a comprobar el alcance. Para pruebas simultáneas usa una caché propia por participante. No reserves una pregunta en nombre de otro sin su acuerdo.

## 3. Acotar la investigación

Anotar al inicio una afirmación que pueda fallar. Fijar todas las hipótesis, el efecto que tendría sobre un objetivo del problema, el ensayo inicial, una falsación y una regla de parada. Reservar el último cuarto del tiempo para comprobaciones y relevo. Preferir aritmética exacta o intervalos con error certificado. En un trabajo de teoría, reconstruir una implicación difícil vale más que una simulación sin poder de refutación.

Para el #688 preservar el tamaño de intervalo, los extremos de las bandas, el orden de los cuantificadores y la elección de **una clase por primo**. Examinar los errores de redondeo y la uniformidad en la asignación. Una familia restringida, un óptimo fraccional, una media o un modelo finito precisan una demostración que los conecte con todas las asignaciones enteras. Medir por separado huecos, exceso de incidencias y cruces. Comprobar que las cantidades se normalizan por n o por n/log n según corresponda. Para ampliar una vía, documentar la nueva hipótesis, las cantidades afectadas, el avance posible y un ensayo que discrimine entre la nueva idea y el bloqueo conocido.

## 4. Entregar y verificar

Cada participante conserva la prueba, la evidencia y, si conviene, un verificador reproducible en su carpeta. Cada relevo identifica los siguientes datos.

* pregunta y versión exacta, autoría y antecedentes.
* hipótesis, argumento y comparación con el paso anterior.
* aritmética, comandos, salidas, controles de fallo y casos de frontera.
* conclusión exacta, alcance pendiente, primer obstáculo y siguiente ensayo.

Ejecuta la parte que produce su evidencia, los controles de comportamiento pertinentes, `git diff --check` y `python3 tools/check_public.py`. Tras la integración de la evidencia, quien realizó el trabajo o el par que ha aceptado incorporarlo cierra ese alcance mediante `--finish ID:rol --worker NOMBRE --outcome ESTADO --evidence RUTA --next TEXTO`. La siguiente pregunta sustancial es una ficha nueva. Una interrupción conserva el relevo incompleto. El cierre de una auditoría no cierra el problema que estudiaba.

En integración, registrar base, cabeza, ficheros validados, entorno y resultado. Para una entrega con Lean, recompilar con `bash verificar.sh`, reproducir los módulos con `bash research/lean/compuerta.sh --serial` y comprobar el alcance de los tipos. Para cambios de documentación o de reparto basta el control focalizado si se explica la exención. Si falta un control necesario se indica pendiente. Tras un cambio de base revisar las diferencias y repetir los controles afectados sobre el candidato final.

## 5. Revisión independiente y cambio de estado

Una prueba importante requiere que **otro agente de IA** reconstruya la demostración sobre la versión exacta, coteje las entradas externas y busque hipótesis ausentes, contraejemplos y regresiones. Conservar su dictamen y la huella de las fuentes. Registrar por separado qué cubren un cálculo, una prueba escrita, la verificación Lean y una revisión del enunciado. El lector de un tipo de Lean puede recibir primero solo definiciones y firmas, sin la conclusión esperada. [Ejemplo B-148](../../research/statement_checks/lectura18/contraste.md).

La integración técnica, el dictamen y la promoción son decisiones separadas. Para modificar una conclusión importante, el par que asume la integración técnica registra el cambio explícito de versión en [STATE](../STATE.md), la justificación, el dictamen y cada dependencia, y actualiza mapa y fichas afectadas. Conserva el enunciado restringido si falla una extensión. Reutiliza evidencia anterior solo para el alcance y las fuentes que cubría. Un cambio ajeno no invalida toda la investigación. Solo se modifican los pesos por un motivo científico registrado. No se piden votos ni aprobación matemática del usuario.

El manuscrito no forma parte de una entrega parcial. Se actualiza tras cerrar las dos preguntas del #688 y contrastar la prueba con los enunciados, los dictámenes y Lean. Bajar de $1/e$ por sí solo dejaría abiertas las preguntas sobre el orden y el límite.

## Procedencia

Adaptación local original de [AGENTS.md](https://github.com/1337isnot1337/erdos-99/blob/1443138eecb0bb92dc5f92024b815aa8d5731caa/AGENTS.md), [autoresearch.md](https://github.com/1337isnot1337/erdos-99/blob/1443138eecb0bb92dc5f92024b815aa8d5731caa/autoresearch.md), [agent-procedure.md](https://github.com/1337isnot1337/erdos-99/blob/1443138eecb0bb92dc5f92024b815aa8d5731caa/docs/research/agent-procedure.md), [coordinación](https://github.com/1337isnot1337/erdos-99/blob/1443138eecb0bb92dc5f92024b815aa8d5731caa/docs/COORDINATION.md), [flujo científico](https://github.com/1337isnot1337/erdos-99/blob/1443138eecb0bb92dc5f92024b815aa8d5731caa/docs/RESEARCH_WORKFLOW.md) y [política de revisión](https://github.com/1337isnot1337/erdos-99/blob/1443138eecb0bb92dc5f92024b815aa8d5731caa/docs/REVIEW_POLICY.md) de 1337isnot1337/erdos-99, implementación de OpenAI Codex. Esa guía atribuye el diseño de coordinación y relevos a Douglas Colkitt con OpenAI Codex en [CrocSwap/integer-mult-bounds](https://github.com/CrocSwap/integer-mult-bounds/tree/463113d675af7410ac91d53a4fed51ec6494eb9a), Apache-2.0. El ejercicio de fidelidad de Lean está inspirado en [solved-conjectures](https://github.com/1337isnot1337/solved-conjectures/blob/6cc0b59259dce92861cab11dcd40d11c3392d8c1/AGENTS.md#L84-L100).

El #99 está retirado desde el 23 de diciembre de 2026. Se adopta su procedimiento para el #688 sin trasladar resultados geométricos, publicar en sus repositorios ni depender de sus servicios. Aquí los relevos se conservan en archivos y las integraciones se hacen localmente.
