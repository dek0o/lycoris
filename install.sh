#!/usr/bin/env bash
# Установка и обновление фреймворка LYCORIS в проекте.
#   ./install.sh <папка-проекта>            — первая установка
#   ./install.sh --update <папка-проекта>   — обновление ядра (то же делает ./update.sh)
#   ./install.sh --update --force <папка>   — обновить, даже если файлы ядра правили в проекте
#                                             (изменённые файлы сохраняются в lycoris/.backup/)
# Ядро (перезаписывается): блок LYCORIS в AGENTS.md, lycoris/rules, lycoris/protocols, lycoris/templates, lycoris/guides, lycoris/tools.
# Не трогается никогда: lycoris/project/*, research/*, остальное содержимое AGENTS.md и CLAUDE.md, код проекта.
set -euo pipefail

MODE="install"
FORCE=0
TARGET=""
for arg in "$@"; do
  case "$arg" in
    --update) MODE="update" ;;
    --force) FORCE=1 ;;
    -h|--help) sed -n '2,8p' "$0"; exit 0 ;;
    -*) echo "Неизвестный параметр: $arg" >&2; exit 2 ;;
    *) TARGET="$arg" ;;
  esac
done

if [ -z "$TARGET" ]; then
  echo "Укажите папку проекта: ./install.sh <папка-проекта>" >&2
  exit 2
fi
if [ ! -d "$TARGET" ]; then
  echo "Папка не найдена: $TARGET" >&2
  exit 1
fi

SRC="$(cd "$(dirname "$0")" && pwd)"
PAYLOAD="$SRC/payload"
TARGET="$(cd "$TARGET" && pwd)"
NEW_VERSION="$(tr -d '[:space:]' < "$SRC/VERSION")"
MANAGED_DIRS="rules protocols templates guides tools"
MANIFEST="$TARGET/lycoris/.manifest"
TODAY="$(date +%Y-%m-%d)"

if [ "$TARGET" = "$SRC" ] || [ "$TARGET" = "$PAYLOAD" ]; then
  echo "Нельзя устанавливать фреймворк в его собственный репозиторий." >&2
  exit 1
fi

hash_file() {
  if command -v shasum >/dev/null 2>&1; then
    shasum -a 256 "$1" | awk '{print $1}'
  else
    sha256sum "$1" | awk '{print $1}'
  fi
}

OLD_VERSION=""
if [ -f "$TARGET/lycoris/VERSION" ]; then
  OLD_VERSION="$(tr -d '[:space:]' < "$TARGET/lycoris/VERSION")"
fi

if [ "$MODE" = "install" ] && [ -n "$OLD_VERSION" ]; then
  echo "LYCORIS $OLD_VERSION уже установлен в $TARGET." >&2
  echo "Для обновления: ./update.sh \"$TARGET\"" >&2
  exit 1
fi
if [ "$MODE" = "update" ] && [ -z "$OLD_VERSION" ]; then
  echo "LYCORIS в $TARGET не установлен. Для установки: ./install.sh \"$TARGET\"" >&2
  exit 1
fi

# --- 0. Проверка маркеров блока в AGENTS.md: до любых изменений ---
if [ -f "$TARGET/AGENTS.md" ] && grep -q '<!-- LYCORIS:BEGIN' "$TARGET/AGENTS.md" \
   && ! grep -q '<!-- LYCORIS:END -->' "$TARGET/AGENTS.md"; then
  echo "В AGENTS.md есть начало блока LYCORIS, но нет его конца (<!-- LYCORIS:END -->)." >&2
  echo "Замена стёрла бы всё после начала блока. Восстановите маркер конца и повторите." >&2
  echo "Ничего не изменено." >&2
  exit 1
fi

# --- 1. Проверка: не правили ли файлы ядра в проекте ---
if [ "$MODE" = "update" ] && [ -f "$MANIFEST" ]; then
  MODIFIED=""
  while IFS='  ' read -r saved_hash rel; do
    [ -z "$rel" ] && continue
    file="$TARGET/lycoris/$rel"
    if [ -f "$file" ] && [ "$(hash_file "$file")" != "$saved_hash" ]; then
      MODIFIED="$MODIFIED$rel"$'\n'
    fi
  done < "$MANIFEST"
  if [ -n "$MODIFIED" ]; then
    if [ "$FORCE" -eq 0 ]; then
      echo "Обновление остановлено: файлы ядра изменены в проекте:" >&2
      printf '%s' "$MODIFIED" | sed 's/^/  lycoris\//' >&2
      echo "Перенесите нужные правки в репозиторий фреймворка (или в lycoris/project/rules-local.md)" >&2
      echo "и повторите. Чтобы обновить с сохранением копий: ./update.sh --force \"$TARGET\"" >&2
      exit 1
    fi
    BACKUP="$TARGET/lycoris/.backup/$(date +%Y%m%d-%H%M%S)"
    printf '%s' "$MODIFIED" | while IFS= read -r rel; do
      [ -z "$rel" ] && continue
      mkdir -p "$BACKUP/$(dirname "$rel")"
      cp "$TARGET/lycoris/$rel" "$BACKUP/$rel"
    done
    echo "Изменённые файлы ядра сохранены в $BACKUP"
  fi
fi

# --- 2. Ядро: правила, протоколы, шаблоны, инструкции ---
mkdir -p "$TARGET/lycoris"
for dir in $MANAGED_DIRS; do
  rm -rf "$TARGET/lycoris/$dir"
  cp -R "$PAYLOAD/lycoris/$dir" "$TARGET/lycoris/$dir"
done
# кеши и служебные файлы, случайно оказавшиеся в репозитории фреймворка, в проект не попадают
find "$TARGET/lycoris" -type d -name '__pycache__' -prune -exec rm -rf {} + 2>/dev/null || true
find "$TARGET/lycoris" -type f \( -name '*.pyc' -o -name '.DS_Store' \) -delete 2>/dev/null || true
printf '%s\n' "$NEW_VERSION" > "$TARGET/lycoris/VERSION"

: > "$MANIFEST"
for dir in $MANAGED_DIRS; do
  find "$TARGET/lycoris/$dir" -type f | LC_ALL=C sort | while IFS= read -r file; do
    rel="${file#"$TARGET/lycoris/"}"
    printf '%s  %s\n' "$(hash_file "$file")" "$rel" >> "$MANIFEST"
  done
done

# --- 3. Артефакты проекта: создаются только если их нет ---
copy_if_missing() {
  if [ ! -e "$2" ]; then
    mkdir -p "$(dirname "$2")"
    cp "$1" "$2"
    echo "  создан ${2#"$TARGET/"}"
  fi
}

for file in "$PAYLOAD/lycoris/templates/project/"*; do
  copy_if_missing "$file" "$TARGET/lycoris/project/$(basename "$file")"
done

mkdir -p "$TARGET/research/inbox" "$TARGET/research/cards" "$TARGET/research/boards"
for dir in inbox cards boards; do
  if [ -z "$(ls -A "$TARGET/research/$dir" 2>/dev/null)" ]; then
    : > "$TARGET/research/$dir/.gitkeep"
  fi
done
copy_if_missing "$PAYLOAD/lycoris/templates/research/topics.md" "$TARGET/research/topics.md"
copy_if_missing "$PAYLOAD/lycoris/templates/research/decisions.md" "$TARGET/research/decisions.md"
copy_if_missing "$PAYLOAD/lycoris/templates/pull-request.md" "$TARGET/.github/pull_request_template.md"

# --- 4. AGENTS.md: блок LYCORIS вставляется или заменяется, остальное сохраняется ---
AGENTS="$TARGET/AGENTS.md"
BLOCK="$PAYLOAD/AGENTS.md"
if [ ! -f "$AGENTS" ]; then
  cp "$BLOCK" "$AGENTS"
  echo "  создан AGENTS.md"
elif grep -q '<!-- LYCORIS:BEGIN' "$AGENTS"; then
  TMP="$(mktemp)"
  awk -v blockfile="$BLOCK" '
    /<!-- LYCORIS:BEGIN/ { while ((getline line < blockfile) > 0) print line; close(blockfile); skip = 1; next }
    /<!-- LYCORIS:END -->/ { skip = 0; next }
    !skip { print }
  ' "$AGENTS" > "$TMP"
  mv "$TMP" "$AGENTS"
  echo "  обновлён блок LYCORIS в AGENTS.md"
else
  TMP="$(mktemp)"
  { cat "$BLOCK"; printf '\n'; cat "$AGENTS"; } > "$TMP"
  mv "$TMP" "$AGENTS"
  echo "  блок LYCORIS добавлен в начало существующего AGENTS.md"
fi

# --- 5. CLAUDE.md: Claude Code читает его, а не AGENTS.md ---
CLAUDE="$TARGET/CLAUDE.md"
if [ ! -f "$CLAUDE" ]; then
  printf '@AGENTS.md\n' > "$CLAUDE"
  echo "  создан CLAUDE.md"
elif ! grep -qx '@AGENTS.md' "$CLAUDE"; then
  printf '\n@AGENTS.md\n' >> "$CLAUDE"
  echo "  в CLAUDE.md добавлена ссылка @AGENTS.md"
fi

# --- 6. .gitignore ---
GITIGNORE="$TARGET/.gitignore"
touch "$GITIGNORE"
for line in "lycoris/project/.packs/" "lycoris/project/.doxygen/" "lycoris/.backup/" "research/.obsidian/"; do
  if ! grep -qxF "$line" "$GITIGNORE"; then
    printf '%s\n' "$line" >> "$GITIGNORE"
  fi
done

# --- 7. Итог ---
if [ "$MODE" = "update" ]; then
  printf '%s — UPDATE — фреймворк %s → %s\n' "$TODAY" "$OLD_VERSION" "$NEW_VERSION" \
    >> "$TARGET/lycoris/project/rules-changelog.md"
  echo
  echo "LYCORIS обновлён: $OLD_VERSION → $NEW_VERSION ($TARGET)"
  echo "Что изменилось: $SRC/CHANGELOG.md"
  echo "Закоммитьте: git add -A && git commit -m \"LYCORIS: обновление до $NEW_VERSION\""
else
  printf '%s — INSTALL — фреймворк %s\n' "$TODAY" "$NEW_VERSION" \
    >> "$TARGET/lycoris/project/rules-changelog.md"
  echo
  echo "LYCORIS $NEW_VERSION установлен в $TARGET"
  echo "Дальше:"
  echo "  1. Закоммитьте каркас: git add -A && git commit -m \"LYCORIS: установка $NEW_VERSION\""
  echo "  2. Откройте проект в агентской среде и напишите: lycoris start"
  echo "     (если код уже есть: lycoris legacy)"
  echo "  3. Инструкции для человека: lycoris/guides/1-start.md"
fi
