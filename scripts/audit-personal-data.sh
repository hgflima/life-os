#!/usr/bin/env bash
#
# audit-personal-data.sh
#
# HARD INVARIANT — release gate (SPEC §3, §6, §7).
#
# Varre TODOS os arquivos versionados (git ls-files, exclui untracked e .git/)
# em busca de dados pessoais que jamais podem vazar pro repo OSS:
#
#   - Refs nominais (case-sensitive): Liber, RV, Quito, Henrique, hgflima
#   - Paths absolutos: /Users/henriquelima
#   - Em .obsidian/plugins/*/data.json: emails e OAuth tokens
#     (access_token, refresh_token, client_secret, id_token)
#
# Sai com 0 apenas se ZERO matches. Qualquer violação → exit 1 com a lista.
# SEM override. O release exige exit 0. Roda silenciosamente (apto a CI/hook).
#
# Uso:
#   bash scripts/audit-personal-data.sh
#
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

# Padrões. Nominais case-sensitive pra evitar falso positivo em prose comum.
# "RV" é word-bounded (\bRV\b): o token de 2 letras casaria como substring em
# palavras maiúsculas comuns (OBSERVAÇÕES, SERVER, SERVIÇOS). A empresa "RV"
# aparece sempre como palavra isolada (RV, "RV Digital", "família RV"), então o
# boundary mantém o gate firme sem disparar em prose ALL-CAPS legítima.
NOMINAL='(Liber|\bRV\b|Quito|Henrique|hgflima)'
ABSPATH='/Users/henriquelima'
EMAIL='[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
OAUTH='(access_token|refresh_token|client_secret|id_token)'

# Allowlist de identidade do projeto. O handle do GitHub (hgflima) casa o padrão
# nominal, mas aparece legitimamente na URL canônica do repo OSS
# (github.com/hgflima/life-os — usada em README/CONTRIBUTING/CHANGELOG) e no
# copyright do LICENSE. Não é vazamento: é o nome/owner do próprio projeto.
# A allowlist é removida da linha ANTES do match; qualquer OUTRA ref nominal na
# mesma linha (Henrique, Liber, RV, Quito, ou um hgflima fora desses contextos)
# continua disparando o gate. SPEC §1.2 exclui "arquivos que mencionam o nome
# do projeto" — esta é a implementação exata dessa exceção.
NOMINAL_ALLOW='github\.com/hgflima|hgflima/life-os|Copyright \(c\) [0-9]{4,} hgflima'

PLUGIN_DATA_GLOB=':(glob).obsidian/plugins/*/data.json'

# Este próprio arquivo contém os padrões literais (regex + comentários), então
# se auto-detectaria. É a definição do gate, não um leak — sempre excluído.
SELF_EXCLUDE=':(exclude)scripts/audit-personal-data.sh'

# Bundles compilados de plugins do Obsidian (main.js, styles.css). São
# artefatos de terceiros, byte-idênticos em toda instalação do plugin —
# nunca contêm dados do usuário (a config per-user vive em data.json). O
# scan nominal/path global dispara falso positivo neles: o bundle do
# Excalidraw embute "Liberation Sans" (casa "Liber") e blobs base64 com
# "/RV/" (casa "\bRV\b"). Excluídos só dos scans GLOBAIS; data.json e
# manifest.json continuam 100% escaneados (incl. email/OAuth restritos).
VENDOR_BUNDLE_EXCLUDE=(
  ':(exclude,glob).obsidian/plugins/*/main.js'
  ':(exclude,glob).obsidian/plugins/*/styles.css'
)

# scan CASE PATTERN LABEL [git-pathspec...]
#   CASE = cs (case-sensitive) | ci (case-insensitive)
# Imprime, para cada match, uma linha "FILE:LINE: LABEL matched: <snippet>".
# Robusto a filenames com espaço (null-delimited) e a lista vazia (não trava).
scan() {
  local case_mode="$1" pattern="$2" label="$3" allow="$4"
  shift 4

  local specs=()
  if [ "$#" -gt 0 ]; then
    specs=("$@")
  else
    specs=('.')
  fi
  specs+=("$SELF_EXCLUDE")

  local files=() f raw
  while IFS= read -r -d '' f; do
    files+=("$f")
  done < <(git ls-files -z -- "${specs[@]}")
  [ ${#files[@]} -eq 0 ] && return 0

  local gopts="-nHIE"
  [ "$case_mode" = "ci" ] && gopts="-nHIEi"

  raw="$(grep $gopts -- "$pattern" "${files[@]}" 2>/dev/null || true)"
  [ -z "$raw" ] && return 0

  # Filtra falsos positivos da allowlist: remove os trechos permitidos da linha
  # e só a mantém se o padrão ainda casar no que sobrou. Assim a identidade do
  # projeto passa, mas uma ref nominal extra na mesma linha continua barrada.
  if [ -n "$allow" ]; then
    local filtered="" l c stripped
    while IFS= read -r l; do
      [ -z "$l" ] && continue
      c="${l#*:}"; c="${c#*:}"   # descarta FILE: e LINE:, sobra o conteúdo
      stripped="$(printf '%s' "$c" | sed -E "s#${allow}##g")"
      if printf '%s' "$stripped" | grep -q $gopts -- "$pattern"; then
        filtered="${filtered}${l}"$'\n'
      fi
    done <<< "$raw"
    raw="$(printf '%s' "$filtered" | sed '/^[[:space:]]*$/d')"
    [ -z "$raw" ] && return 0
  fi

  printf '%s\n' "$raw" | while IFS= read -r line; do
    [ -z "$line" ] && continue
    local file rest lineno content snippet
    file="${line%%:*}"
    rest="${line#*:}"
    lineno="${rest%%:*}"
    content="${rest#*:}"
    snippet="$(printf '%s' "$content" | sed 's/^[[:space:]]*//;s/[[:space:]]*$//' | cut -c1-100)"
    printf '%s:%s: %s matched: %s\n' "$file" "$lineno" "$label" "$snippet"
  done
}

violations=""

# Cada $(...) descarta o newline final; o separador explícito evita que a
# última linha de um scan cole na primeira do seguinte. Linhas vazias são
# removidas com `sed` no fim.
add() { violations="${violations}$1"$'\n'; }

# Scan global — todos os arquivos versionados, menos bundles vendados.
# O scan nominal recebe a allowlist de identidade do projeto; os demais, "".
add "$(scan cs "$NOMINAL" "nominal-ref" "$NOMINAL_ALLOW" . "${VENDOR_BUNDLE_EXCLUDE[@]}")"
add "$(scan cs "$ABSPATH" "absolute-path" "" . "${VENDOR_BUNDLE_EXCLUDE[@]}")"

# Scan restrito — apenas data.json de plugins do Obsidian.
add "$(scan ci "$EMAIL" "plugin-email" "" "$PLUGIN_DATA_GLOB")"
add "$(scan ci "$OAUTH" "plugin-oauth" "" "$PLUGIN_DATA_GLOB")"

# Remove linhas em branco (acumuladas pelos separadores) antes de decidir.
violations="$(printf '%s' "$violations" | sed '/^[[:space:]]*$/d')"

if [ -n "$violations" ]; then
  echo "AUDIT FAILED — personal data detected in versioned files:" >&2
  printf '%s\n' "$violations" >&2
  echo >&2
  echo "Release gate blocked. Scrub the matches above before committing/releasing." >&2
  exit 1
fi

echo "AUDIT PASSED — no personal data detected in versioned files."
exit 0
