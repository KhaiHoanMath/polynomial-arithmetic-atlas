#!/usr/bin/env bash
# Use the same converter as the reviewed, reproducible source edition.
set -euo pipefail
PANDOC_PACKAGE_PATH="${RUNNER_TEMP:-${TMPDIR:-/tmp}}/atlas-pandoc-3.1.11.1.deb"
curl --fail --location --retry 3 \
  'https://github.com/jgm/pandoc/releases/download/3.1.11.1/pandoc-3.1.11.1-1-amd64.deb' \
  --output "$PANDOC_PACKAGE_PATH"
printf '%s  %s\n' \
  'ab0ac0aa1c3f9b23243d14e43023e06cbce51a52420aba17d27bd0d9c28f73ac' \
  "$PANDOC_PACKAGE_PATH" | sha256sum --check --strict -
sudo dpkg --install "$PANDOC_PACKAGE_PATH"
