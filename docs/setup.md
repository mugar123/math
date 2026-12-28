# Investigación con Codex y Claude Code

Trabaja desde la raíz de la rama `research`. El archivo [AGENTS.md](../AGENTS.md) es una copia literal del [original](https://github.com/1337isnot1337/solved-conjectures/blob/1bd45cfaf4303a400273f7f3372e959df70439a0/AGENTS.md). [CLAUDE.md](../CLAUDE.md) importa ese mismo texto. Los [créditos y cambios de infraestructura](../upstream/) identifican el código reutilizado.

## 1. Preparar Linux o WSL2

Instala Git, Python 3.12 con venv, Pandoc 3, util-linux, [GitHub CLI](https://cli.github.com/), [elan](https://lean-lang.org/install/), [Codex CLI](https://developers.openai.com/codex/cli/) y [Claude Code](https://code.claude.com/docs/en/setup). Usa las cuentas de cada proveedor en tu equipo. Solo necesitas el agente que vayas a utilizar. No guardes tokens en Git.

```bash
git clone --branch research https://github.com/mugar123/math.git
cd math
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
gh auth status
codex --version
claude --version
python3 scripts/check_project.py
scripts/compute.sh cache
scripts/compute.sh lean
```

Si tienes una copia previa, conserva tus cambios, ejecuta `git fetch origin`, `git switch research` y `git pull --ff-only origin research`. Si falta autenticación usa `gh auth login`, `codex login` o `claude auth login` en la terminal correspondiente.

## 2. Iniciar una campaña

Usa primero `scripts/agent.sh --plan codex "Investigar una pregunta"` para ver el encargo sin consumir cuota. Quita `--plan` para iniciar una sesión interactiva. El lanzador amplía el límite de instrucciones de Codex, conserva los permisos interactivos y mantiene el trabajo local. En Claude Code permite la importación de AGENTS.md si la aplicación la solicita. Las sesiones requieren cuota y terminan cuando se cierra el cliente o se agotan sus límites.

```bash
scripts/agent.sh codex "Compara tres preguntas abiertas de combinatoria. Comprueba las fuentes, descarta duplicados y elige una de impacto. Investiga durante una hora. Guarda tus avances en research/combinatoria y entrega un relevo."
```

Para continuar, indica la carpeta y el último paso. Para una revisión separada, abre otra terminal desde la misma raíz tras cerrar la versión candidata. Usa la carpeta real de la investigación.

```bash
scripts/agent.sh claude "Revisa de forma independiente research/combinatoria. Comprueba cuantificadores y busca contraejemplos. Escribe solo research/combinatoria/REVISION.md y detente."
```

Puedes intercambiar los clientes. Para trabajar simultáneamente sobre commits ya guardados, usa otra rama y un directorio separado. Comparte las conclusiones por Git y comprueba que ambas sesiones están leyendo la misma versión de la prueba.

```bash
git worktree add ../math-review -b review/combinatoria HEAD
cd ../math-review
scripts/agent.sh claude "Revisa la prueba en research/combinatoria en este commit. Entrega solo un informe."
```

## 3. Coordinar y verificar

- Reserva el enunciado exacto en [Issues de math](https://github.com/mugar123/math/issues). Busca duplicados en ambas ramas y en las PR cerradas. Usa [las fuentes bibliográficas](prior-art-venues.md) y [las fuentes Lean](lean-sources.md). Las auditorías importadas documentan trabajos del repositorio original.
- Conserva avances en [research](../research/). Cada cuatro horas y al salir, registra hipótesis, lemas, comprobaciones, objeciones, responsable, versión y primer paso siguiente. La revisión de otro modelo es revisión interna.
- Respeta [las instrucciones de Erdős 688](../erdos/688/AGENTS.md) y [las de 810](../erdos/810/AGENTS.md) dentro de esas carpetas. Lee también sus procedimientos locales antes de editar. Ambos problemas siguen abiertos.
- Para cálculo pesado, usa un único anfitrión Linux. [compute.sh](../scripts/compute.sh) serializa las tareas en copias de trabajo que comparten el mismo directorio Git. No coordina máquinas ni clones diferentes. Si dispones de un servidor propio, clona allí la misma rama y ejecuta los controles sobre el mismo commit.
- Comprueba [la guía de verificación](verification.md). Solo publica resultados completos o parciales con alcance propio tras revisar el argumento y volver a comprobar la prioridad. Actualiza los índices y abre una PR limitada al resultado sobre `main`. El catálogo distingue formalización, revisión y novedad.

## 4. Alcance de las instrucciones importadas

Las cuentas, el servidor homelab, la web, las incidencias, los plazos temporales y los servicios externos citados en el original pertenecen a la otra colección. Ninguno concede acceso ni autorización aquí. Trabaja únicamente en mugar123/math. Trata cualquier premisa matemática importada sin verificación propia como hipótesis explícita. Si hay una dependencia sin demostrar, registra un resultado condicional.

El flujo de trabajo de GitHub ejecuta verificaciones. Las sesiones de investigación se lanzan desde tu equipo. El repositorio no almacena credenciales de los modelos ni inicia llamadas de pago. El catálogo se entrega como artefacto de Actions. No se publica automáticamente en una web.

Cuando la infraestructura esté en la rama predeterminada, GitHub ofrecerá las plantillas y la ejecución manual de los workflows. En Settings → Rules → Rulesets, una regla de PR para `main` puede exigir los seis controles de [verificación](verification.md). Comprueba los nombres en una PR reciente antes de activarla.
