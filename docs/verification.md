# Controles y alcance

Desde la raíz, con el entorno de [instalación](setup.md) activo, usa estos controles.

| Trabajo de Actions | Comando local | Alcance |
| --- | --- | --- |
| markdown | `python3 scripts/check_project.py` y `python3 -m unittest discover -s scripts` | Documentación común, huellas originales, registro y pruebas |
| github-math | `python3 scripts/check_github_math.py --changed-since origin/main` | Compara las fórmulas modificadas con el renderizador de GitHub usando gh |
| verification-emojis | `python3 scripts/check_readme_verification.py` | Orden, posiciones y recuento formal |
| build | `python3 scripts/build_site.py` | Genera el índice y dos manifiestos en `_site/` con el commit actual |
| verify | `scripts/compute.sh erdos` | Seis controles de 688 con casos adversos y el test de bloques de 810 |
| verify | `python3 -I -B results/samberg-grid-walk/check.py` | Tres recorridos de Samberg, tablas del artículo y datos de Lean |
| verify | `python3 -I -B results/kahle-poisson-redundancy/check.py` | Testigos de los tres umbrales de Kahle–Oelbermann–Schwabe, cotas de los coeficientes y comparación exacta de determinantes |
| verify | [Tres comandos del suplemento](../results/paw-inducibility/#reproduction) | Dos verificadores racionales independientes para el grafo paw, búsqueda exhaustiva hasta 12 vértices y tabla hasta 50 |
| verify | `python3 -I -B results/joint-entropy/check.py` | Núcleos de Hermite y Wigner, momentos gaussianos hasta grado 18, covarianza y márgenes racionales reforzados para un solo estado |
| verify | `python3 -I -B results/qudit-fusion/verify.py` | Fusión de qudits, determinantes, identidades de operadores y constantes de ambas cotas |
| lean | `scripts/compute.sh cache` y `scripts/compute.sh lean` | Paquete compartido, auditoría de axiomas y reproducción del núcleo |

Los proyectos en curso conservan sus propios formatos. El control de estilo común excluye los documentos históricos de erdos. GitHub comprueba la representación de fórmulas en Markdown modificado. El verificador original de formato se puede ejecutar por separado con `python3 scripts/check_lean_docs.py --changed-since origin/main`.

La [verificación de Kahle–Oelbermann–Schwabe](../results/kahle-poisson-redundancy/formalization.md#reproducing-the-checks) incluye los tres umbrales, el teorema de Kiefer–Wolfowitz y la [caracterización de la optimalidad D](../results/kahle-poisson-redundancy/optimality.md). El [script específico](../results/kahle-poisson-redundancy/verify_lean.sh) guarda las firmas, los términos de prueba y los axiomas en `.local/kahle/`.

La [auditoría de las dos desigualdades de entropía](../results/joint-entropy/verification/review.md) incluye la compilación completa, los axiomas transitivos y la reproducción del núcleo. Para repetir las comprobaciones adicionales de Lean4Lean y Nanoda tras la verificación del paquete, usa [audit.sh](../results/joint-entropy/audit.sh) con un directorio de salida nuevo. El [mapa](../results/joint-entropy/formalization.md) vincula cada afirmación con sus declaraciones de Lean.

## Registrar resultados

Usa un directorio `results/<id>/` con README, demostración, fuentes y verificadores. Registra el alcance en [CONTENTS.md](../CONTENTS.md) y la tabla de estado que corresponda. Mantén la clasificación y los recuentos del README al día. Para cada comprobación nueva añade un paso de alcance a [verify.yml](../.github/workflows/verify.yml). Ejecuta `python3 scripts/select_verify_steps.py --list` para obtener la clave libre. El flujo actual ejecuta todos los pasos en una sola partición.

## Lean

[Formalización](formalization.md) explica el registro. Las pruebas en `erdos/688` y `erdos/810/lean` son paquetes independientes. El flujo manual Lean verification permite elegir uno de ellos para ejecutar `lake exe cache get` y `lake build`. En local lanza esos comandos dentro del directorio seleccionado. No mezcles sus archivos lake ni sus objetos compilados con los compartidos. Una compilación local de un paquete histórico no acredita una solución al problema.
