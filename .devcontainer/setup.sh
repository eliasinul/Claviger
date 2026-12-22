#!/usr/bin/env bash
# Prepare a Codespace (or any Debian/Ubuntu machine): uv, .venv, commit check.
set -euo pipefail
cd "$(dirname "$0")/.."
export PATH="$HOME/.local/bin:$PATH"

command -v uv >/dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh
command -v gpg >/dev/null || { sudo apt-get update && sudo apt-get install -y gnupg; }

uv sync --locked
git config core.hooksPath hooks
chmod 700 keys

echo
.venv/bin/claviger list >/dev/null && echo "Claviger is ready. Next: add your vault.gpg and run claviger unlock, or save your first key."
