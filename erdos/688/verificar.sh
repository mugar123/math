#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONOPTIMIZE=0 LEAN_NUM_THREADS=1
version=$(cut -d: -f2 lean-toolchain)
lean_bin="../scratch/lean-${version#v}-linux/bin"
if [[ -x "$lean_bin/lean" ]]; then
  export PATH="$(cd "$lean_bin" && pwd):$PATH"
fi
lean --version
lake build
lake env python3 auditar.py --report AUDITORIA.md
python3 experiment.py
python3 concentracion/alineados.py
python3 concentracion/constantes.py
python3 -B concentracion/ronda2/margenes.py
python3 -B concentracion/ronda2/certificado_centros.py
python3 -B concentracion/ronda2/catorce.py
python3 -B concentracion/ronda2/revision.py
python3 -B concentracion/ronda2/union/modelos/verificar.py
python3 -B concentracion/ronda2/union/obstrucciones/verificar_constantes.py
python3 -B concentracion/ronda2/union/global/certificado.py
python3 -B concentracion/ronda2/union/ejemplos/verificar.py
python3 -B concentracion/ronda3/verificar.py
python3 -B concentracion/ronda3/soporte.py
python3 -B concentracion/ronda3/alta.py
python3 -B concentracion/ronda3/bandas.py
python3 -B concentracion/ronda3/fibras.py
python3 -B concentracion/ronda3/verificar_innovacion.py
python3 -B concentracion/ronda3/revisiones/innovacion_check.py
python3 -B concentracion/ronda3/cinco.py
python3 -B concentracion/ronda3/revisiones/bandas_check.py
python3 -B concentracion/ronda3/coste.py
if python3 -c "import numpy" 2>/dev/null; then
  python3 -B concentracion/ronda3/revisiones/coste_check.py
fi
python3 -B concentracion/ronda3/verificar_sexto.py
python3 -B concentracion/ronda3/revisiones/sexto_check.py
python3 -B concentracion/ronda3/treinta.py
python3 -B concentracion/ronda3/pascadi.py
python3 -B concentracion/ronda3/impar_curvo.py
python3 -B concentracion/ronda3/revisiones/impar_check.py
python3 -B concentracion/ronda3/doble.py
python3 -B concentracion/ronda3/ventanas.py
python3 -B concentracion/ronda3/verificar_centro60.py
python3 -B concentracion/ronda3/verificar_cadenas.py 84 1.116112 1.116
python3 -B concentracion/ronda3/verificar_cadenas.py 120 1.116773 1.1167
python3 -B concentracion/ronda3/auditar_cadenas.py 84 120
python3 -B concentracion/ronda5/exponentes.py
python3 -B concentracion/ronda5/verificar_perfil.py
python3 -B concentracion/ronda5/revisiones/capacidad_check.py
python3 -B concentracion/ronda5/capacidad_finita.py 100 1000 10000 100000 1000000
python3 -B concentracion/ronda6/presion036.py
python3 -B concentracion/ronda6/presionalta.py
python3 -B concentracion/ronda6/r6_cuadros.py
python3 -B concentracion/ronda6/r6_tamanos.py
python3 -B concentracion/ronda6/r6_tres_altos.py
python3 -B concentracion/ronda6/r6_extremo.py
python3 -B concentracion/ronda6/revisiones/r6_check.py
python3 -B concentracion/ronda7/certificado.py
python3 -B concentracion/ronda7/certificado_tres.py
python3 -B concentracion/ronda7/verificar_rigidez.py
python3 -B concentracion/ronda7/verificar_fusiones.py
python3 -B concentracion/ronda7/verificar_cuatro_fusiones.py
python3 -B concentracion/ronda7/verificar_relativa.py
python3 -B concentracion/ronda7/verificar_nucleo.py
python3 -B concentracion/ronda7/verificar_indice.py
python3 -B -O concentracion/ronda8/verificar_dobles.py --self-test
python3 -B -O concentracion/ronda8/verificar_dobles.py
python3 -B research/comprobar.py
python3 -B research/reviews/comprobar.py
python3 -B scripts/test_coordination.py
python3 -B scripts/test_reviews.py
python3 -B research/statement_checks/lectura18/extraer.py
python3 -B research/statement_checks/lectura19/extraer.py
python3 -B research/statement_checks/lectura20/extraer.py
sha256sum --check research/statement_checks/lectura20/revision.sha256
python3 -B research/statement_checks/lectura21/extraer.py
python3 -B research/statement_checks/lectura21/anexo.py
sha256sum --check research/statement_checks/lectura21/revision.sha256
sha256sum --check research/statement_checks/lectura21/reservas.sha256
python3 -B research/statement_checks/lectura22/extraer.py
sha256sum --check research/statement_checks/lectura22/revision.sha256
(
  tmp_check=$(mktemp -d)
  trap 'rm -f "$tmp_check/Identity175.lean" && rmdir "$tmp_check"' EXIT
  cp research/statement_checks/lectura22/identidades.lean.txt "$tmp_check/Identity175.lean"
  lake env lean --root="$tmp_check" -DwarningAsError=true "$tmp_check/Identity175.lean"
)
python3 -B research/statement_checks/lectura22b/extraer.py
sha256sum --check research/statement_checks/lectura22b/revision.sha256
sha256sum --check research/statement_checks/lectura22b/anexo.sha256
for lectura in lectura23 lectura23b lectura24 lectura24b lectura25 lectura26 lectura27 lectura27b lectura28 lectura28b; do
  dir=research/statement_checks/$lectura
  python3 -B "$dir/extraer.py"
  sha256sum --check "$dir/lectura.sha256"
  sha256sum --check "$dir/revision.sha256"
done
python3 -B research/statement_checks/lectura30/extraer.py
sha256sum --check research/statement_checks/lectura30/lectura.sha256
sha256sum --check research/statement_checks/lectura30/revision.sha256
python3 -B research/statement_checks/lectura31/extraer.py
sha256sum --check research/statement_checks/lectura31/lectura.sha256
sha256sum --check research/statement_checks/lectura31/revision.sha256
python3 -B research/statement_checks/lectura32/extraer.py
sha256sum --check research/statement_checks/lectura32/lectura.sha256
sha256sum --check research/statement_checks/lectura32/revision.sha256
python3 -B research/statement_checks/lectura33/extraer.py
sha256sum --check research/statement_checks/lectura33/lectura.sha256
sha256sum --check research/statement_checks/lectura33/revision.sha256
sha256sum --check research/statement_checks/lectura23/anexo.sha256
python3 -B research/statement_checks/lectura24b/anexo.py
resultado_anexo=0
python3 -B research/statement_checks/lectura24b/anexo.py --self-test || resultado_anexo=$?
test "$resultado_anexo" -eq 10
python3 -B research/statement_checks/lectura25/anexo.py
resultado_anexo=0
python3 -B research/statement_checks/lectura25/anexo.py --self-test || resultado_anexo=$?
test "$resultado_anexo" -eq 10
python3 -B research/statement_checks/lectura26/anexo.py
resultado_anexo=0
python3 -B research/statement_checks/lectura26/anexo.py --self-test || resultado_anexo=$?
test "$resultado_anexo" -eq 10
python3 -B research/statement_checks/lectura27b/anexo.py
resultado_anexo=0
python3 -B research/statement_checks/lectura27b/anexo.py --self-test || resultado_anexo=$?
test "$resultado_anexo" -eq 10
python3 -B research/statement_checks/lectura28/anexo.py
resultado_anexo=0
python3 -B research/statement_checks/lectura28/anexo.py --self-test || resultado_anexo=$?
test "$resultado_anexo" -eq 10
python3 -B research/statement_checks/lectura28b/anexo.py
resultado_anexo=0
python3 -B research/statement_checks/lectura28b/anexo.py --self-test || resultado_anexo=$?
test "$resultado_anexo" -eq 10
python3 -B tools/verificar_historial.py research/reviews/opus_mertens/dictamen.sha256
python3 -B tools/verificar_historial.py research/reviews/opus_abel/dictamen.sha256
python3 -B tools/verificar_historial.py research/reviews/opus_paso/dictamen.sha256
sha256sum --check research/statement_checks/lectura26/reservas.sha256
sha256sum --check research/statement_checks/lectura26/cierre.sha256
python3 -B tools/verificar_historial.py research/reviews/energia_espectral/dictamen.sha256
python3 -B tools/verificar_historial.py research/reviews/energia_espectral/pruebas.sha256
python3 -B tools/check_public.py --full
