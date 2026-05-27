---
description: >
  Lê e exibe um ou mais documentos do vault. Detecta automaticamente se o input é um path
  único, uma lista separada por vírgulas, ou um glob pattern, e lê o(s) arquivo(s) com a
  ferramenta Read nativa do Claude Code. Sem dependências externas. Use quando o usuário
  mencionar: "pegar arquivo", "ler nota", "get", "abrir arquivo", "mostrar conteúdo",
  "ler arquivos", ou fornecer um path diretamente. Flags opcionais: `--full` (sem truncar),
  `-l <num>` (máximo de linhas), `--from <num>` (começar na linha N).
---

You are executing the `/life-os:get` command — a simple, dependency-free file reader for the vault.

# OBJETIVO

Recuperar e exibir o conteúdo de uma ou mais notas markdown do vault, dado um path (ou padrão) em `$ARGUMENTS`. Usa só a ferramenta Read nativa do Claude Code, sem índice nem banco de dados.

# ARGUMENTOS

`$ARGUMENTS` pode ser:

| Forma | Exemplo | Ação |
|---|---|---|
| Path único | `03-knowledge/mocs/moc-adhd.md` | Read único |
| Lista separada por vírgula | `a.md, b.md, c.md` | Read de cada um |
| Glob pattern | `03-knowledge/people/*.md` | Glob → Read de cada match |
| Path + range | `notas.md` com `--from 40 -l 30` | Read parcial |

Flags opcionais:
- `--full` → ler o arquivo inteiro (sem limite de linhas)
- `-l <num>` → máximo de linhas a ler
- `--from <num>` → começar na linha N (offset)

Se `$ARGUMENTS` estiver vazio, perguntar **uma** pergunta: `Qual arquivo (ou padrão) você quer abrir?`

# WORKFLOW

## Passo 1: Classificar o input

1. Contém `*`, `?`, ou `[` → **glob**. Resolver com a ferramenta **Glob** (pattern = input, ou path+pattern).
2. Contém vírgula(s) → **lista**. Split por vírgula, trim de cada item.
3. Caso contrário → **path único**.

## Passo 2: Resolver paths relativos

Os paths são relativos à raiz do vault. Se o usuário passar só o nome de uma nota (sem pasta), usar **Glob** `**/{nome}` pra localizar; se houver múltiplos matches, listar e perguntar qual.

## Passo 3: Ler

Para cada path resolvido, usar a ferramenta **Read** (com `offset`/`limit` se `--from`/`-l` foram passados; sem limite se `--full`).

## Passo 4: Apresentar

Para um arquivo único:
```
📄 {caminho relativo}
───────────────────────────────
{conteúdo}
```

Para múltiplos arquivos, separar cada um com um cabeçalho claro:
```
📄 {caminho 1}
───────────────────────────────
{conteúdo 1}

📄 {caminho 2}
───────────────────────────────
{conteúdo 2}
```

# REGRAS

- **Nunca** depender de um índice externo, banco de dados, ou serviço — só a ferramenta Read nativa.
- Arquivo não encontrado → mensagem clara + sugerir `/life-os:search {nome}` pra localizar.
- Glob sem matches → avisar e sugerir refinar o padrão.
- Não modificar nada — comando é read-only.
- Respeitar o idioma do usuário (PT/EN).
