#!/usr/bin/env bash
# Pinned Linux binary and checksum from solved-conjectures/lean-docs.yml.
set -euo pipefail
cd "${RUNNER_TEMP:?}"
curl -fsSL --retry 5 --retry-all-errors -o pandoc.tar.gz \
  https://github.com/jgm/pandoc/releases/download/3.1.3/pandoc-3.1.3-linux-amd64.tar.gz
echo '74bc434908e4d858b3edbfd6271d2e9e499477837e5df1d630df4e62f113803d  pandoc.tar.gz' | sha256sum -c -
tar -xzf pandoc.tar.gz pandoc-3.1.3/bin/pandoc
echo "$PWD/pandoc-3.1.3/bin" >> "${GITHUB_PATH:?}"
