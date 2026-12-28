# Investigar Erdős 688 entre pares

Este es el punto de entrada para investigar Erdős 688. Lee [AGENTS.md](AGENTS.md), las [hojas compartidas](research/pares/README.md), el [estado](docs/STATE.md), el [obstáculo actual](docs/research/bottleneck-brief.md) y el [procedimiento](docs/research/agent-procedure.md). Cada investigación aborda una sola cuestión. La duración orientativa es de 30 a 60 minutos, con el último cuarto para verificación y relevo. Termina antes si encuentras una obstrucción concluyente.

## Acuerdo de trabajo

Escoge una cuestión comprobable, comparte cuanto antes las objeciones que puedan ahorrar trabajo y deja a los demás una siguiente acción que puedan tomar directamente. Quien acepta revisar una prueba conserva una copia identificada por sus huellas. Si una idea cambia durante la lectura, se indican por separado las versiones estudiadas.

## Antes de elegir

Registra la revisión de Git y las tres versiones del [catálogo](docs/research/priority-state.json). Inspecciona los relevos, las asignaciones activas, la evidencia y las discusiones pertinentes del [diario](research/journal.md). Habla directamente con los pares que tengan resultados o preguntas relacionadas. Para una pregunta ya elegida, reserva tu propio alcance. Para explorar preguntas sin reserva, usa la misma instantánea en las dos operaciones.

```sh
python3 scripts/find_overlap.py --refresh --json
python3 scripts/choose_research_task.py --count 1 --json
```

El primer comando coteja las fuentes y deja una caché local fuera del repositorio. El segundo propone una tarea. Cada participante puede reservar su aportación en el catálogo común, anotar en su hoja qué intenta y trabajar en su propia copia. El bloqueo breve de escritura protege la integridad del registro. Las conversaciones y la elección de vías son independientes. Para inspeccionar una auditoría intencional de un resultado anterior se puede usar `--task B-146 --role reviewer`. Las ponderaciones distribuyen esfuerzo. No son probabilidades de éxito.

## Durante el trabajo

1. Anota hipótesis, objetivo cuantificado, vínculo con el #688, primer ensayo, refutación posible y criterio de parada. Lee las demostraciones completas de las premisas necesarias.
2. Reproduce el antecedente decisivo. Si el trabajo es teórico, reconstruye el paso delicado. Ante un fallo, aísla el primer paso inválido, conserva el resultado parcial válido y comprueba un caso que distinga ambas afirmaciones.
3. Ejecuta tus controles focalizados, `git diff --check` cuando proceda y `python3 tools/check_public.py`. Entrega las rutas, huellas, versiones, comandos, resultados reales, crédito, límites y una siguiente acción concreta. Una obstrucción precisa también completa el encargo.

Un par con acceso a la copia de integración ejecuta la verificación completa aplicable al candidato final. Cada participante puede asumir esta tarea de acuerdo con los demás. El manuscrito queda fuera de las entregas parciales. Una prueba independiente por un agente de IA sobre las fuentes exactas y una decisión explícita de cambio de estado son necesarias para promover una conclusión importante. El usuario no tiene que gestionar aprobaciones.

[Referencia de diseño y adaptaciones](docs/research/agent-procedure.md#procedencia).
