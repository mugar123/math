# Formalización compartida

La versión fijada de Lean es 4.35.0. Conserva el manifiesto de Mathlib. Sigue [las fuentes](lean-sources.md) y compara los cuantificadores formales con el enunciado original. El [ejemplo](../lean/Conjectures/Smoke.lean) solo prueba la instalación.

1. Prepara el módulo en un directorio de trabajo de investigación. Para comprobar un candidato local, colócalo provisionalmente bajo `lean/Conjectures/`. Usa el comando siguiente con el nombre de módulo y teorema reales. El directorio de salida local queda excluido de Git.
2. Una vez revisado, añade el import a [Conjectures.lean](../lean/Conjectures.lean), el nombre del módulo a la lista de [verify_lean.sh](../scripts/verify_lean.sh) y el nombre completo del teorema a la lista requerida de [ProofAudit.lean](../lean/ProofAudit.lean). La raíz Solitaire solo conserva la estructura de paquetes que exige el verificador.
3. Ejecuta los controles del paquete compartido y comprueba que el informe cubre el nuevo módulo. Registra versión, alcance y enlace de CI. El núcleo verifica la proposición formalizada. Documenta por separado la equivalencia con la pregunta publicada.
4. Si el resultado queda condicionado por una hipótesis pendiente, consérvala en la firma. Los únicos axiomas permitidos son propext, Classical.choice y Quot.sound.

```bash
python3 scripts/verify_lean_target.py --root Conjectures.Smoke --require Conjectures.Smoke.distribute --out .local/smoke
```
