# Formalización compartida

La versión fijada de Lean es 4.35.0. Conserva el manifiesto de Mathlib. Sigue [las fuentes](lean-sources.md) y compara los cuantificadores formales con el enunciado original. El [ejemplo](../lean/Conjectures/Smoke.lean) solo prueba la instalación.

1. Prepara el módulo en un directorio de trabajo de investigación. Para comprobar un candidato local, colócalo provisionalmente bajo `lean/Conjectures/`. Usa el comando siguiente con el nombre de módulo y teorema reales. El directorio de salida local queda excluido de Git.
2. Una vez revisado, añade el import a [Conjectures.lean](../lean/Conjectures.lean), el nombre del módulo a la lista de [verify_lean.sh](../scripts/verify_lean.sh) y el nombre completo del teorema a la lista requerida de [ProofAudit.lean](../lean/ProofAudit.lean). La raíz Solitaire solo conserva la estructura de paquetes que exige el verificador.
3. Ejecuta los controles del paquete compartido y comprueba que el informe cubre el nuevo módulo. Registra versión, alcance y enlace de CI. El núcleo verifica la proposición formalizada. Documenta por separado la equivalencia con la pregunta publicada.
4. Si el resultado queda condicionado por una hipótesis pendiente, consérvala en la firma. Los únicos axiomas permitidos son propext, Classical.choice y Quot.sound.

```bash
python3 scripts/verify_lean_target.py --root Conjectures.Smoke --require Conjectures.Smoke.distribute --out .local/smoke
```

## Recorridos de Samberg

[Grid](../lean/Conjectures/Samberg/Grid.lean) demuestra la cota, construye un recorrido óptimo para todo tamaño y refuta ambas conjeturas. [Raw](../lean/Conjectures/Samberg/Raw.lean) prueba que la lectura paso a paso da las mismas longitudes posibles y comprueba tres recorridos concretos. Véanse la [revisión y reproducción con Lean 4.35.0](../results/samberg-grid-walk/review.md) y el [flujo de verificación](https://github.com/mugar123/math/actions/workflows/lean.yml).

## Redundancia de Kahle–Oelbermann–Schwabe

[Cutoffs](../lean/Conjectures/Kahle/Cutoffs.lean) demuestra la existencia de una cota finita para cada orden positivo y los tres mínimos de orden dos. Son cinco para el polinomio normalizado, tres para el cociente de intensidades y siete para la cota uniforme en el intercepto del polinomio literal. La [demostración de Kiefer–Wolfowitz](../results/kahle-poisson-redundancy/optimality.md) cubre los diseños finitos y las medidas de probabilidad en espacios compactos. [PoissonOptimal](../lean/Conjectures/Kahle/PoissonOptimal.lean) caracteriza la optimalidad D para todo orden y demuestra que en orden dos basta comprobar las ternas cuando los coeficientes no constantes son no positivos. La [guía de las pruebas](../results/kahle-poisson-redundancy/formalization.md) vincula las fórmulas, los testigos, la auditoría y la reproducción en el núcleo.

## Máximo de copias inducidas del grafo paw

[Los cuatro módulos](../lean/Conjectures/Paw/) demuestran el criterio de multiplicidad para la optimización entera de A352667. El teorema [Paw.family_iff](../lean/Conjectures/Paw/PawTuples.lean) incluye todos los tamaños mayores que diez. La [demostración completa](../results/paw-inducibility/paper/paw.pdf) incluye la interpretación de las tuplas, la reducción estructural y los certificados racionales fuera de Lean. Véase la [revisión](../results/paw-inducibility/review.md).
