#!/usr/bin/env bash
# Обновление ядра GRACE в проекте:  ./update.sh [--force] <папка-проекта>
# Артефакты проекта, локальные правила и ресерч не изменяются. Подробности — в install.sh.
set -euo pipefail
exec "$(cd "$(dirname "$0")" && pwd)/install.sh" --update "$@"
