# Erdős 688 · Instrucciones para los agentes

Empieza por [autoresearch.md](autoresearch.md) y el [registro de pares](research/pares/README.md). El proyecto estudia exclusivamente el [problema 688](https://www.erdosproblems.com/688). El repositorio de referencia sobre el 99 está retirado. No se trabaja ni se publica allí.

- Cada agente elige su pregunta con los demás, comprueba los solapamientos, registra su trabajo y habla directamente con quienes puedan contribuir o refutarlo. Cualquiera puede proponer una vía, revisar la de un par o integrar una entrega comprobada. No hay un puesto de dirección ni se espera un reparto central.
- Antes de empezar, lee las hojas del grupo y el [procedimiento](docs/research/agent-procedure.md). Mantén tu hoja en el árbol compartido y tu prueba en una copia de trabajo aislada. Respeta las tareas ya aceptadas y los archivos ajenos. Los encargos antiguos en `research/briefs` y los registros históricos son documentos de archivo.
- Entrega en español una aportación delimitada, con fuente exacta, hipótesis completas, prueba o contraejemplo, comprobaciones realizadas, límites y primer paso siguiente. Indica si solo se realizó una lectura parcial.
- La revisión matemática corresponde a un agente distinto del autor. El par que integra registra la decisión con el dictamen, las dependencias y las verificaciones. Distingue cálculo, prueba escrita, revisión independiente y verificación en Lean. [LeanMarathon](LEANMARATHON.md) documenta la formalización. Comprobad entre pares quién ocupa la única ejecución pesada de Lean antes de usarla.
- El manuscrito queda reservado para el cierre completo de las dos preguntas. Durante la investigación se comparten notas, controles y módulos identificados por su alcance. Respeta los límites de acceso, publicación y seguridad. Un bloqueo de seguridad no se sortea reasignando la petición.

## Sesión aprobada del 28 de diciembre de 2026

El usuario autorizó una única sesión de 30 minutos, de 13:09:06 a 13:39:06 UTC, con cuatro participantes simultáneos. Antes de reanudar, consulta la [hoja de sesión](research/pares/contactos_consecutivos.md). La autorización no se renueva al cambiar de agente o de fecha.

**Una pregunta común.** Aplicamos el [diseño aprobado](docs/estrategia-2026-12-28/ensayo.md), en particular (B) del §5. En las franjas de exponentes $P=(0.368,0.369]$, $Q_1=(0.490,0.493]$ y $Q_2=(0.496,0.499]$ estudiamos dos visitas consecutivas $x,x+pr$ de las clases de $p\in P$ y $r\in Q_2$ en tramos de longitud $\lfloor n^{0.863}\rfloor$. La marca es $D_1>K$. El mismo residuo de $r$ rige para todos los $p$ y tramos. La clase de cada $q\in Q_1$ tampoco se puede cambiar entre visitas.

El primer examen restringe solo $r$ al bloque $(n^{0.4975},2n^{0.4975}]$. Exige un ahorro fijo frente a $n s_Ps_S$ después de los errores, a escala $n/\log n$. La hipótesis $W_{P\cup Q_1}=o(n)$ no absorbe por sí sola los errores de ese tamaño. Un bloque aislado no mejora la cota. Para bajar de $1/e$ se necesitaría una estimación uniforme sobre bloques de masa recíproca conjunta positiva. El objetivo cuantitativo posterior sigue siendo $0{,}36$.

| Par | Responsabilidad simultánea | Revisa |
|---|---|---|
| A · Enlace | Comprobar la transferencia a pérdida y exponente, con cuantificadores y bordes. | D |
| B · Estimación | Estudiar la correlación con signo conservando el salto entero, las marcas y el máximo común. | C |
| C · Refutación | Reetiquetar residuos por tramo y cambiar el orden de los tramos. Separar ejemplos enteros y modelos de control. | B |
| D · Escala y Lean | Auditar errores y uniformidad, contrastar las pruebas con las fuentes y verificar los pasos que puedan aislarse en Lean. | A |

Los cuatro intercambian resultados y objeciones directamente. La hoja recoge las aportaciones por separado. Se contrastan fórmulas a mitad de sesión y se dedica el último cuarto a revisión cruzada, con huellas exactas y pruebas reproducibles. Nadie valida por sí mismo su resultado. Los estados de cálculo, prueba escrita, revisión y Lean se distinguen expresamente.

**Parada de toda la familia.** Si el cálculo solo reescribe el máximo, pierde los residuos comunes, presupone el ahorro o no obtiene una ganancia neta, se cierra el intento. Para recomendar ampliarlo se requiere un ahorro local revisado y un paso concreto hacia la uniformidad, o directamente una estimación global. Los cambios de parámetros no reinician el presupuesto. Se comunica el resultado y la recomendación al usuario antes de otra sesión. El manuscrito sigue reservado para la resolución completa.
