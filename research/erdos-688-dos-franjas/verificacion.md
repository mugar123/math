# Reproducción del ensayo de las dos franjas

[Balance y objetivo](README.md) · [Versión con las pruebas](https://github.com/mugar123/math/tree/d43d62859dd3adbef3d7cf5e55ff1c1919b36710/research/erdos-688-dos-franjas)

**28 de diciembre de 2026.** Desde la raíz de `research` con las [dependencias del repositorio](../../docs/setup.md) y el entorno de Lean de 688 preparado. El paquete compartido y el de 688 tienen versiones de Lean distintas. El verificador se ejecuta con el compilador de 688 y admite `--project` para reutilizar una copia con los mismos tres archivos de versión y configuración. Los comandos pesados se ejecutan en serie con el bloqueo de la guía.

```bash
d=research/erdos-688-dos-franjas
lock=$(git rev-parse --git-common-dir)/math-compute.lock
flock "$lock" nice -n 19 ionice -c3 python3 -B "$d/comprobar.py"
(cd erdos/688 && lake build Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp)
flock "$lock" nice -n 19 ionice -c3 python3 -B "$d/d/verify_lean.py"
python3 scripts/check_project.py
(cd erdos/688 && python3 tools/check_public.py --full)
```

- [Control conjunto](comprobar.py). Nueve programas con y sin optimización y seis controles que rechazan alteraciones intencionales. Incluyen [las constantes de C](c/control_potencial.py), los recuentos de [A](a/control.py), [B](b/control.py) y [C](c/control.py), 2535 identidades binomiales y 19683 sumas con vecinos de [D](d/control.py), los dos controles de C sobre D y las dos comprobaciones del umbral 1.423. Pasaron. El texto `VIOLATION` en una mutación con salida 10 es deliberado.
- [Lean](d/verify_lean.py). Lean 4.36.0 y Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` del proyecto 688. Se compilaron ambos módulos con avisos como errores, se reprodujeron ambos con `leanchecker` y se auditaron transitivamente las 15 declaraciones con [GateAudit](../../erdos/688/tools/verification/lean/GateAudit.lean). Solo aparecieron `propext`, `Classical.choice` y `Quot.sound`. Son módulos candidatos independientes en la rama de investigación.
- [HalfEnergy.lean](d/HalfEnergy.lean), SHA-256 `05fac3dc0d0e77ab60ee88bb94c369f6c917ceba7fb1abfc3cd0792536e659bf`. Once lemas, incluida la estabilidad en el árbol con constante ocho para el cuadrado de la norma. El paso a todos los inicios y la mejora de constante se justifican [por escrito](d/informe.md).
- [Transfer.lean](d/Transfer.lean), SHA-256 `05ffc9a4ce94ab281c965e4d20725a088038384269ce367a26daf2e049bf1d94`. Cuatro lemas que culminan en `increment` para todo $`|h|\le t`$. Formalizan el incremento local (C6) del primer potencial. El segundo potencial, la criba, el paso global y la cota superior buscada no están formalizados.
- Se ejecutaron 55 pruebas de infraestructura, 14 de selección, la comprobación de la tabla de resultados y el control completo de archivos del 688. No se recompilaron los 550 módulos históricos ni se cambió su registro. No se ha abierto una PR de publicación ni se atribuye al ensayo una validación de CI.

## Antecedentes y alcance

Se usaron las [fuentes y revisión de las siete sesiones](../../erdos/688/docs/propuesta-dos-franjas/revision.md). La búsqueda complementaria de `erdosproblems.com/688` en Formal Conjectures, Open Math Agents, Principia Math, Formalpedia, Lean Pool y otros índices de GitHub localizó el [enunciado de DeepMind](https://github.com/google-deepmind/formal-conjectures/blob/75c90c8db44cd3d7d530ef6a6be3b7d4a8ed6fe6/FormalConjectures/ErdosProblems/688.lean). Las consultas de Erdős y 688 en arXiv, DataCite, OpenAlex y Crossref no identificaron la estimación propuesta. Hubo restricciones de acceso a varios sitios, incluidos el foro de Erdős y algunos registros. El examen es parcial y no acredita prioridad. Se buscaron `Haar`, `Carleson`, `cosh` y los lemas de exponenciales en los paquetes locales. Se reutilizan `Real.cosh_two_mul`, `Real.cosh_sq`, `Real.self_le_sinh_iff`, `Real.add_one_le_exp` y `monotone_of_deriv_nonneg` de Mathlib, entre otros. Los cálculos de los dos potenciales no se toman de una solución externa.
