#!/usr/bin/env bash
# Start an interactive research session. No API keys, uploads or unattended grants.
set -euo pipefail
cd "$(dirname "$0")/.."
dry=false
if [[ ${1:-} == --plan ]]; then dry=true; shift; fi
if [[ $# != 2 || ! $1 =~ ^(codex|claude)$ || -z $2 ]]; then
  echo 'Usage: scripts/agent.sh [--plan] codex|claude "objective or review brief"' >&2
  exit 2
fi
if [[ $(git hash-object --no-filters AGENTS.md) != a031536a298bfe70b3f159e91b803261beb5b610 ||
      $(git hash-object --no-filters CLAUDE.md) != 43c994c2d3617f947bcb5adf1933e21dabe46bb5 ]]; then
  echo 'Unexpected agent instructions. Check the upstream revision.' >&2
  exit 1
fi
branch=$(git branch --show-current)
if [[ $branch != research && $branch != review/* ]]; then
  echo 'Start in research or a review/<topic> worktree.' >&2
  exit 1
fi
prompt="$(cat <<'PROMPT'
Lee AGENTS.md completo y docs/setup.md. Trabajas exclusivamente para mugar123/math.
Las instrucciones sobre servidores, cuentas, sitios y excepciones de otro propietario son contexto histórico.
Usa las herramientas locales disponibles. No escribas en el repositorio de origen ni en servicios ajenos.
Respeta las instrucciones específicas de cada proyecto. No edites AGENTS.md ni CLAUDE.md.
No hagas push, publiques, abras incidencias ni fusiones ramas sin mi autorización para esa acción.
Distingue hipótesis, resultados previos, pruebas candidatas, revisiones y formalización.
Conserva el progreso en research/ y deja un relevo. Si te encargo solo revisión, no edites los archivos del autor.
PROMPT
)"
prompt="$prompt"$'\n'"Mi encargo: $2"
if [[ $1 == codex ]]; then
  cli=(codex --search -c project_doc_max_bytes=131072 --sandbox workspace-write)
else
  cli=(claude)
fi
if $dry; then
  printf '%s\n%s\n' "${cli[*]}" "$prompt"
  exit 0
fi
command -v "$1" >/dev/null || { echo "Install $1 and sign in first. See docs/setup.md" >&2; exit 1; }
exec "${cli[@]}" "$prompt"
