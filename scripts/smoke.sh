#!/usr/bin/env bash
#
# smoke.sh
#
# Smoke test pré-release (Phase 9 do plano) — MAINTAINER-ONLY.
#
# Valida que o substrato determinístico do Life-OS funciona ponta a ponta numa
# plataforma alvo (Apple Silicon / Linux / WSL2), num clone limpo. Os slash-
# commands em si são guiados por LLM e não rodam via shell; este script exercita
# as operações determinísticas que wizard/commands executam por baixo:
#
#   0. Clone limpo numa sandbox temporária (isola o repo real; dá .git pro audit).
#   1. Detecção de plataforma (uname).
#   2. Conferência de dependências (Python >=3.10 e Node >=18 obrigatórios; rg soft).
#   3. Estrutura do repo (árvore 00-..07-, examples/, commands-chave).
#   4. Gate de privacidade (scripts/audit-personal-data.sh exit 0).
#   5. Compilação dos .py versionados (py_compile).
#   6. Frontmatter YAML dos templates de examples/.
#   7. Cópia de templates (etapa 3 do wizard em modo não-interativo).
#   8. Captura de um item dummy em 01-inbox/ (etapa 10 do wizard).
#   9. Busca via ripgrep (fallback grep) — substrato de /life-os:search.
#  10. Daily note a partir do template — substrato de /life-os:start-day.
#
# Reporta uma linha [PASS]/[FAIL]/[WARN] por etapa. Exit 0 só se ZERO falhas.
# WARN não falha o smoke (degradação tolerada, ex: ripgrep ausente).
#
# Assume Python >=3.10 + Node >=18 já presentes na máquina (não instala nada).
# Não é documentado no README do user — é exclusivamente maintainer-facing.
#
# Uso:
#   bash scripts/smoke.sh
#
# Nota: `set -e` é intencionalmente omitido — um teste precisa registrar TODAS as
# falhas e seguir, não abortar na primeira. O exit code final reflete o agregado.
set -uo pipefail

PASS_N=0; FAIL_N=0; WARN_N=0
pass() { printf '[PASS] %s\n' "$1"; PASS_N=$((PASS_N + 1)); }
fail() { printf '[FAIL] %s\n' "$1"; FAIL_N=$((FAIL_N + 1)); }
warn() { printf '[WARN] %s\n' "$1"; WARN_N=$((WARN_N + 1)); }
info() { printf '       %s\n' "$1"; }
step() { printf '\n=== %s ===\n' "$1"; }

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$(git -C "$ROOT" rev-parse --show-toplevel 2>/dev/null || echo "$ROOT")"

# ----------------------------------------------------------------------------
step "0  Clone limpo (sandbox temporária)"
# ----------------------------------------------------------------------------
SANDBOX="$(mktemp -d "${TMPDIR:-/tmp}/life-os-smoke.XXXXXX")"
cleanup() { rm -rf "$SANDBOX"; }
trap cleanup EXIT

WORK="$SANDBOX/clone"
if git clone --quiet "$SRC" "$WORK" 2>/dev/null; then
  pass "clone limpo em $WORK"
else
  fail "git clone de '$SRC' falhou — não dá pra continuar"
  printf '\n%d PASS, %d WARN, %d FAIL\n' "$PASS_N" "$WARN_N" "$FAIL_N"
  exit 1
fi
cd "$WORK"

# ----------------------------------------------------------------------------
step "1  Plataforma"
# ----------------------------------------------------------------------------
OS="$(uname -s)"
ARCH="$(uname -m)"
WSL=0
grep -qiE '(microsoft|wsl)' /proc/version 2>/dev/null && WSL=1
PLATFORM="desconhecida"
case "$OS" in
  Darwin)
    if [ "$ARCH" = "arm64" ]; then PLATFORM="macOS Apple Silicon (Tier 1)"
    else PLATFORM="macOS Intel (não suportado oficialmente)"; fi ;;
  Linux)
    if [ "$WSL" = "1" ]; then PLATFORM="WSL2 (Tier 1 best-effort)"
    else PLATFORM="Linux $ARCH (Tier 1)"; fi ;;
  MINGW*|MSYS*|CYGWIN*) PLATFORM="Windows nativo (NÃO suportado — use WSL2)" ;;
esac
info "OS=$OS ARCH=$ARCH WSL=$WSL"
case "$PLATFORM" in
  *"NÃO suportado"*) fail "plataforma: $PLATFORM" ;;
  *"não suportado"*) warn "plataforma: $PLATFORM" ;;
  *) pass "plataforma: $PLATFORM" ;;
esac

# ----------------------------------------------------------------------------
step "2  Dependências"
# ----------------------------------------------------------------------------
if command -v python3 >/dev/null 2>&1 && \
   python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3,10) else 1)' 2>/dev/null; then
  pass "Python $(python3 -c 'import sys;print(".".join(map(str,sys.version_info[:3])))') (>= 3.10)"
else
  fail "Python ausente ou < 3.10 (obrigatório)"
fi

if command -v node >/dev/null 2>&1 && \
   node -e 'process.exit(parseInt(process.versions.node,10) >= 18 ? 0 : 1)' 2>/dev/null; then
  pass "Node $(node -v) (>= 18)"
else
  fail "Node ausente ou < 18 (obrigatório — skill heal)"
fi

if command -v rg >/dev/null 2>&1; then
  pass "ripgrep presente"
else
  warn "ripgrep ausente — /life-os:search usa o fallback Glob+grep"
fi

# ----------------------------------------------------------------------------
step "3  Estrutura do repo"
# ----------------------------------------------------------------------------
missing_dirs=""
for d in \
  00-index 01-inbox \
  02-cadence/daily/notes 02-cadence/weekly/reviews \
  03-knowledge/mocs 03-knowledge/people \
  04-personal/calendar 05-professional \
  06-system/templates 06-system/quick-reference \
  07-bin examples/00-index examples/03-knowledge \
  scripts .claude/commands/life-os .obsidian; do
  [ -d "$d" ] || missing_dirs="$missing_dirs $d"
done
if [ -z "$missing_dirs" ]; then
  pass "árvore 00-..07- + examples/ + .claude/ + .obsidian/ presentes"
else
  fail "pastas faltando:$missing_dirs"
fi

missing_ex=""
for f in \
  examples/00-index/PROFILE.md examples/00-index/INTERESTS.md \
  examples/00-index/HABITS.md examples/00-index/WATCHLIST.md \
  examples/03-knowledge/mocs/moc-example.md \
  examples/03-knowledge/people/example-person.md; do
  [ -f "$f" ] || missing_ex="$missing_ex $f"
done
if [ -z "$missing_ex" ]; then
  pass "6 templates source-of-truth em examples/"
else
  fail "templates de examples/ faltando:$missing_ex"
fi

missing_cmd=""
for c in setup capture search start-day inbox-organize; do
  [ -f ".claude/commands/life-os/$c.md" ] || missing_cmd="$missing_cmd $c"
done
if [ -z "$missing_cmd" ]; then
  pass "slash-commands-chave presentes (setup, capture, search, start-day, inbox-organize)"
else
  fail "commands faltando:$missing_cmd"
fi

# ----------------------------------------------------------------------------
step "4  Gate de privacidade (audit)"
# ----------------------------------------------------------------------------
if audit_out="$(bash scripts/audit-personal-data.sh 2>&1)"; then
  pass "audit-personal-data.sh exit 0 (zero dados pessoais)"
else
  fail "audit detectou possível vazamento:"
  printf '%s\n' "$audit_out" | sed 's/^/       /'
fi

# ----------------------------------------------------------------------------
step "5  Compilação dos .py versionados"
# ----------------------------------------------------------------------------
pyfiles=()
while IFS= read -r f; do
  [ -n "$f" ] && pyfiles+=("$f")
done < <(git ls-files '*.py')
if [ "${#pyfiles[@]}" -eq 0 ]; then
  warn "nenhum .py versionado encontrado"
elif python3 -m py_compile "${pyfiles[@]}" 2>/tmp/smoke_pycompile.err; then
  pass "py_compile OK em ${#pyfiles[@]} arquivos"
else
  fail "py_compile falhou:"
  sed 's/^/       /' /tmp/smoke_pycompile.err
fi

# ----------------------------------------------------------------------------
step "6  Frontmatter YAML dos templates de examples/"
# ----------------------------------------------------------------------------
if python3 - <<'PY'
import glob, sys
try:
    import yaml
    have_yaml = True
except Exception:
    have_yaml = False

files = sorted(glob.glob("examples/**/*.md", recursive=True))
if not files:
    print("       nenhum template em examples/")
    sys.exit(1)

errors = []
for path in files:
    text = open(path, encoding="utf-8").read()
    if not text.startswith("---"):
        errors.append(f"{path}: sem frontmatter (não começa com ---)")
        continue
    parts = text.split("---", 2)
    if len(parts) < 3:
        errors.append(f"{path}: frontmatter não fechado")
        continue
    block = parts[1]
    if have_yaml:
        try:
            data = yaml.safe_load(block)
            if not isinstance(data, dict):
                errors.append(f"{path}: frontmatter não é um mapa YAML")
        except Exception as e:
            errors.append(f"{path}: YAML inválido — {e}")
    elif not block.strip():
        errors.append(f"{path}: frontmatter vazio")

if errors:
    for e in errors:
        print("       " + e)
    sys.exit(1)

mode = "yaml.safe_load" if have_yaml else "estrutural (PyYAML ausente)"
print(f"       validados {len(files)} templates via {mode}")
PY
then
  pass "frontmatter dos templates de examples/ válido"
else
  fail "frontmatter inválido em examples/"
fi

# ----------------------------------------------------------------------------
step "7  Cópia de templates (wizard etapa 3, não-interativo)"
# ----------------------------------------------------------------------------
# Reproduz o modo LIFE_OS_NONINTERACTIVE: copia o que falta, nunca sobrescreve.
mkdir -p 00-index 03-knowledge/mocs 03-knowledge/people
cp -n examples/00-index/*.md 00-index/ 2>/dev/null || true
cp -n examples/03-knowledge/mocs/moc-example.md 03-knowledge/mocs/ 2>/dev/null || true
cp -n examples/03-knowledge/people/example-person.md 03-knowledge/people/ 2>/dev/null || true
copied_ok=1
for f in \
  00-index/PROFILE.md 00-index/INTERESTS.md 00-index/HABITS.md 00-index/WATCHLIST.md \
  03-knowledge/mocs/moc-example.md 03-knowledge/people/example-person.md; do
  [ -f "$f" ] || copied_ok=0
done
if [ "$copied_ok" = "1" ]; then
  pass "6 templates copiados para os destinos reais (cp -n: idempotente)"
else
  fail "cópia de templates incompleta"
fi

# ----------------------------------------------------------------------------
step "8  Captura dummy (wizard etapa 10)"
# ----------------------------------------------------------------------------
TODAY="$(date +%Y-%m-%d)"
NOW="$(date +'%Y-%m-%d %H:%M')"
INBOX_ITEM="01-inbox/braindump-smoke-test-$TODAY.md"
mkdir -p 01-inbox
cat > "$INBOX_ITEM" <<EOF
---
type: braindump
status: captured
created_at: $NOW
tags:
  - "#inbox"
  - "#smoke-test"
---

# Item de teste do smoke

Criado por scripts/smoke.sh. Pode deletar — vive apenas na sandbox temporária.
EOF
if [ -f "$INBOX_ITEM" ] && grep -q 'smoke-test' "$INBOX_ITEM"; then
  pass "item de inbox criado: $INBOX_ITEM"
else
  fail "falha ao criar item de inbox de teste"
fi

# ----------------------------------------------------------------------------
step "9  Busca (substrato de /life-os:search)"
# ----------------------------------------------------------------------------
search_hit=""
if command -v rg >/dev/null 2>&1; then
  search_hit="$(rg -l --glob '*.md' 'smoke-test' . 2>/dev/null || true)"
  engine="ripgrep"
else
  search_hit="$(grep -rl --include='*.md' 'smoke-test' . 2>/dev/null || true)"
  engine="grep (fallback)"
fi
if printf '%s\n' "$search_hit" | grep -q 'braindump-smoke-test'; then
  pass "busca via $engine encontrou o item de inbox"
else
  fail "busca via $engine não encontrou o item de inbox"
fi

# ----------------------------------------------------------------------------
step "10  Daily note (substrato de /life-os:start-day)"
# ----------------------------------------------------------------------------
DAILY_NOTE="02-cadence/daily/notes/$TODAY.md"
mkdir -p 02-cadence/daily/notes
if cp 06-system/templates/daily-note-template.md "$DAILY_NOTE" 2>/dev/null \
   && [ -f "$DAILY_NOTE" ] \
   && head -1 "$DAILY_NOTE" | grep -q '^---$'; then
  pass "daily note criada a partir do template: $DAILY_NOTE"
else
  fail "falha ao criar daily note a partir do template"
fi

# ----------------------------------------------------------------------------
step "Resumo"
# ----------------------------------------------------------------------------
printf '%d PASS, %d WARN, %d FAIL\n' "$PASS_N" "$WARN_N" "$FAIL_N"
if [ "$FAIL_N" -gt 0 ]; then
  echo "SMOKE FAILED"
  exit 1
fi
echo "SMOKE PASSED"
exit 0
