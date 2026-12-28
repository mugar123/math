# Erdős 688 · Instrucciones para los agentes

Empieza por [autoresearch.md](autoresearch.md) y aplica el [procedimiento](docs/research/agent-procedure.md) en cada ronda. El proyecto estudia exclusivamente el [problema 688](https://www.erdosproblems.com/688). El repositorio de referencia sobre el 99 está retirado. No se trabaja ni se publica allí.

- Un único orquestador mantiene el [estado matemático](docs/STATE.md), el [catálogo](docs/research/priority-state.json), los relevos y la integración. Antes de asignar, examina el trabajo pendiente. Si ya tienes un encargo explícito, sigue ese encargo. No elijas otro, ni crees más agentes.
- Trabaja en tu copia o directorio asignado. No cambies las fuentes en revisión. Conserva el trabajo ajeno. Las instrucciones de encargos antiguos en `research/briefs` y los registros históricos son documentos de archivo.
- Entrega en español una aportación delimitada, con fuente exacta, hipótesis completas, prueba o contraejemplo, comprobaciones realizadas, límites y primer paso siguiente. Indica si solo se realizó una lectura parcial.
- La revisión matemática corresponde a un agente distinto del autor. Solo el orquestador puede actualizar el estado tras comprobar la prueba, la aplicación al objetivo y las posibles regresiones. Respetar siempre las restricciones de acceso y seguridad. Un bloqueo no se sortea reasignando la misma petición.
- Distingue cálculo, prueba escrita, revisión independiente y verificación en Lean. [LeanMarathon](LEANMARATHON.md) documenta la formalización. Reserva la ejecución completa para integración. Mantén un único proceso pesado de Lean a la vez. No publiques resultados ni cambies cuentas o servicios.
