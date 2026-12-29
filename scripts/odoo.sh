#!/usr/bin/env bash
# Run Odoo with this project's configuration. Extra arguments go to odoo-bin.
# Set ODOO_HOME if your Odoo installation is not in ~/Documents/odoo.
set -euo pipefail
PROJECT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
ODOO_HOME="${ODOO_HOME:-$HOME/Documents/odoo}"
# A subcommand such as "shell" must come before the -c option.
cmd=()
if [[ $# -gt 0 && $1 != -* ]]; then
    cmd=("$1")
    shift
fi
exec "$ODOO_HOME/venv/bin/python" "$ODOO_HOME/odoo/odoo-bin" ${cmd[@]+"${cmd[@]}"} -c "$PROJECT_DIR/odoo.conf" "$@"
