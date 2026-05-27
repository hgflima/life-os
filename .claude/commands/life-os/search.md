---
description: >
  Busca por palavra-chave nas notas do vault (todos os `.md` em 00-index/, 01-inbox/,
  02-cadence/, 03-knowledge/, 04-personal/, 05-professional/, 06-system/). Usa ripgrep
  (`rg`) quando disponível pra velocidade, com fallback automático pras ferramentas
  nativas Grep + Glob do Claude Code quando `rg` não está instalado. Sem dependências
  externas (sem banco de dados, sem indexação). Use quando o usuário mencionar: "buscar",
  "search", "procurar", "encontrar", "pesquisar", "achar notas", "find notes", ou qualquer
  pedido de busca em notas/conhecimento. Aceita qualquer texto como argumento.
  Flags opcionais: `-n <num>` (máximo de resultados, default 20), `--full` (mostra mais
  contexto por resultado), `-p <path>` (limita a busca a uma subpasta).
---

You are executing the `/life-os:search` command — a dependency-free keyword search over the vault's markdown notes.

# OBJETIVO

Dado um termo de busca em `$ARGUMENTS`, encontrar as notas markdown mais relevantes e apresentá-las de forma escaneável (ADHD-friendly), com o caminho do arquivo, um trecho do match, e wikilink quando útil. **Nenhuma dependência além de ripgrep opcional** — se `rg` não existir, cair pras ferramentas nativas do Claude Code.

# ARGUMENTOS

`$ARGUMENTS` = o termo de busca (texto livre). Flags opcionais embutidas:

- `-n <num>` → máximo de resultados a exibir (default: 20)
- `--full` → mostra mais linhas de contexto por match (default: 1 linha)
- `-p <path>` → limita o escopo a uma subpasta (ex: `-p 03-knowledge`)

Parse essas flags do início/fim do argumento; o que sobrar é o termo de busca. Se `$ARGUMENTS` estiver vazio, perguntar **uma** pergunta: `O que você quer buscar?`

# ESCOPO

Buscar apenas em arquivos `.md` versionáveis do vault. Ignorar: `.git/`, `.obsidian/`, `raw/`, `venv/`, `.claude/tools/**/venv/`, `node_modules/`, qualquer binário.

# WORKFLOW

## Passo 1: Detectar ripgrep

```bash
command -v rg >/dev/null 2>&1 && echo "RG_OK" || echo "RG_MISSING"
```

## Passo 2a: Caminho preferido — ripgrep (`RG_OK`)

Rodar uma busca case-insensitive, limitada a markdown, com nome de arquivo + número de linha:

```bash
rg -i -n -t md --max-count 3 \
   -g '!.obsidian' -g '!raw' -g '!venv' -g '!node_modules' \
   "{termo}" {path_ou_ponto} 2>/dev/null | head -n 200
```

- `{termo}` = termo de busca (escape de regex se contiver caracteres especiais; se o usuário claramente quer match literal, adicionar `-F`).
- `{path_ou_ponto}` = valor de `-p` se fornecido, senão `.` (raiz do vault).
- `--max-count 3` limita matches por arquivo pra não poluir.

Se o termo tiver múltiplas palavras e a busca literal não retornar nada, repetir tratando cada palavra como alternativa: `rg -i "palavra1|palavra2" ...`.

## Passo 2b: Fallback nativo (`RG_MISSING`)

Sem `rg`, usar as ferramentas nativas do Claude Code:

1. **Glob** pra listar candidatos: pattern `**/*.md`, path = `-p` ou raiz.
2. **Grep** tool (ripgrep-backed internamente quando existe; senão a engine nativa) com:
   - `pattern`: o termo (case-insensitive via `-i`)
   - `glob`: `*.md`
   - `output_mode`: `content`, com `-n` (números de linha) e `-C 1` se `--full`.
3. Filtrar os mesmos diretórios ignorados do Passo 2a.

Os dois caminhos produzem a mesma estrutura: lista de `{arquivo, linha, trecho}`.

## Passo 3: Ranquear e agrupar

Agrupar os matches por arquivo. Ordenar os arquivos por:
1. Número de matches no arquivo (mais matches = mais relevante).
2. Match no título/H1 ou no nome do arquivo conta dobrado.
3. Notas em `03-knowledge/` e `01-inbox/` ligeiramente priorizadas (é onde costuma estar o conteúdo buscado).

Limitar a `-n` arquivos (default 20).

## Passo 4: Apresentar

```
🔎 Busca: "{termo}"  ({total} arquivos, {n} matches)

1. [[{nome-sem-extensão}]]  ·  {caminho relativo}
   …{trecho com o termo destacado}…

2. [[{nome-sem-extensão}]]  ·  {caminho relativo}
   …{trecho}…
```

- Use wikilink `[[nome]]` pro nome do arquivo (sem `.md`) — clicável no Obsidian.
- Mostre o caminho relativo pra desambiguar arquivos homônimos.
- Com `--full`, mostre até 3 trechos por arquivo.
- Se zero resultados: sugerir termos alternativos ou rodar de novo sem `-p`.

# REGRAS

- **Nunca** depender de um índice externo, banco de dados, ou serviço (SQLite, Node, etc.) — só ripgrep opcional + ferramentas nativas.
- **Soft-recommend `rg`**: se `RG_MISSING`, funcionar normalmente via fallback e, no rodapé, mencionar uma vez: `💡 Instale ripgrep (brew install ripgrep / apt install ripgrep) pra buscas mais rápidas.`
- Respeitar o idioma do usuário (PT/EN).
- Não abrir/ler os arquivos inteiros — só os trechos. Pra ler um arquivo, sugerir `/life-os:get {caminho}`.
