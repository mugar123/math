# Comprobadores incluidos

Estos cuatro archivos proceden de [rolottr, revisión 8eedcf0](https://github.com/rolottr/mining-science-erdos-swarm/tree/8eedcf04a4f81c75ca11c654df8f39609b48b9f3/tools) y conservan su [licencia MIT](LICENSE). Se utilizan como comprobadores técnicos independientes. No requieren instalar ese repositorio ni sus instrucciones de trabajo.

- `lean_gate.py`, `leanlex.py` y `lean/GateAudit.lean` comprueban las dependencias, fuentes y axiomas. El último programa es una herramienta externa al conjunto de módulos matemáticos.
- `packet_gate.py` ejecuta los controles seleccionados de Python. El comprobador por sí solo no aísla código de procedencia desconocida. Revisar los archivos antes de ejecutarlos.

Desde la raíz, `python3 research/comprobar.py --kit medidafilas` comprueba un paquete. `bash research/lean/compuerta.sh --serial` usa un proceso de leanchecker por módulo de la lista completa, pues en la versión fijada de Lean el modo conjunto falló. El [adaptador](../../research/lean/replay_serial.py) coteja la huella del script original. El control de axiomas es externo a la compilación. La fidelidad matemática del enunciado requiere revisión aparte.
