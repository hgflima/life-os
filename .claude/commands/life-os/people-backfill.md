---
description: >
  Popula fichas de pessoa em `03-knowledge/people/` de forma retroativa, varrendo
  inbox e knowledge. Em três fases: (A) criar/atualizar fichas a partir de
  `source_author` dos itens existentes, (B) auto-linkar menções no body de pessoas
  com ficha já criada, (C) coletar nomes novos detectados via NER-lite e perguntar
  um a um se cria ficha. Use quando o usuário mencionar: "people backfill",
  "popular pessoas", "rodar retroativo de pessoas", "criar fichas de autores
  existentes", "scan pessoas no vault", "ligar pessoas no inbox". Aceita argumentos:
  `dry-run` (simula sem escrever), `phase-a` / `phase-b` / `phase-c` (roda fase
  isolada), path (limita escopo a uma subpasta). Sem argumentos = run completo.
  Workflow ~3-10 minutos dependendo do volume do vault.
---

You are executing the `/life-os:people-backfill` command — retroactive population of `03-knowledge/people/{slug}.md` fichas from the existing vault. Green-field by default (assumes few or zero fichas exist).

# ARGUMENTS

Optional via `$ARGUMENTS`: **{{ $ARGUMENTS }}**

- Empty → run completo (Phase A → B → C → Summary)
- `dry-run` → simula todas as fases sem escrever arquivos; mostra o que FARIA
- `phase-a` → roda só Phase A (source_author scan)
- `phase-b` → roda só Phase B (body-mention de fichas existentes)
- `phase-c` → roda só Phase C (candidatos novos via NER-lite)
- path (ex: `01-inbox/` ou `03-knowledge/areas/growth/`) → limita o escopo de varredura

Se o argumento combinar múltiplos (ex: `phase-a dry-run`), respeitar ambos.

# REFERÊNCIAS (LER ANTES DE COMEÇAR)

Ao iniciar, ler estes arquivos — eles são a fonte única da verdade:

1. `.claude/rules/people.md` — tabelas de media-type, role classification, body-mention policy, fluxo completo do Step 2.5.
2. `.claude/commands/life-os/capture.md` (Step 2.5) — implementação canônica que este comando reutiliza item a item.
3. `06-system/templates/person-template.md` — template da ficha.

Não duplicar lógica deste comando. Aplicar exatamente o Step 2.5 do capture em cada item encontrado.

# PRÉ-REQUISITOS

Antes de rodar Phase A, garantir setup do Tier 2 (agent-browser) pra resolução de twitter handles:

1. `agent-browser open https://x.com/login`
2. Logar manualmente no browser (Chrome/Brave que agent-browser detectou)
3. `agent-browser close`

Sessão persiste. Re-fazer quando x.com expirar (~meses).

Tier 1 (`gh api`) usa auth do GitHub CLI — verificar com `gh auth status`. Se não autenticado: `gh auth login`.

# WORKFLOW

## Step 1 — Orientação & confirmação

1. Contar itens candidatos em paralelo:
   - `Glob 01-inbox/**/*.md` → N1 arquivos
   - `Glob 03-knowledge/**/*.md` (excluir `people/`) → N2 arquivos
   - `Glob 03-knowledge/people/*.md` → N3 fichas já existentes
2. `Grep -l "source_author:" 01-inbox/ 03-knowledge/` → N4 itens com autor detectável (aproximação).
3. Mostrar estimativa:

   ```
   🔍 People Backfill — escopo detectado

   - Inbox items: {N1}
   - Knowledge items: {N2}
   - Fichas existentes: {N3}
   - Itens com source_author: ~{N4}

   Fases: A (criar/atualizar) → B (body-mentions) → C (candidatos novos)
   Modo: {full|dry-run|phase-X}
   ```

4. `AskUserQuestion`: `Prosseguir com backfill? [Sim, rodar / Só dry-run / Cancelar]`. Default dry-run se o argumento já for `dry-run`.

## Step 2 — Phase A: source_author scan

**Objetivo:** pra cada item com `source_author` não-vazio e não-institucional, rodar Step 2.5 enriquecido (criar ou atualizar ficha, classificar role+media, linkar bidirecional).

### A.1 — Coletar candidatos

1. `Grep -l --multiline "^source_author:" 01-inbox/ 03-knowledge/` (excluir `people/`). Retorna lista de paths.
2. Para cada path, ler frontmatter (primeiras ~40 linhas) e extrair:
   - `source_author` (valor)
   - `type` (valor — necessário pra classificar media_type)
3. Filtrar out:
   - `source_author` vazio, `"Unknown"`, `null`
   - Canais institucionais: `Google DeepMind`, `TED-Ed`, `TEDx`, `Anthropic`, `OpenAI` (quando sem pessoa), etc. Ver lista em `.claude/rules/people.md`.
   - Itens que já têm `person_slug` no frontmatter (já processados em capture anterior).
4. Para items com múltiplos autores (ex: `"Nicholas Carlini, Newton Cheng, ..."`), expandir cada nome em uma entrada separada da fila.

### A.2 — Processar fila

Para cada `(item_path, author_name)` na fila, aplicar Step 2.5 do capture na íntegra, **com pre-resolução 4-tier antes de slugify** quando `author_name` é suspeito de ser handle (heurística: 1 palavra, termina em pattern típico de handle — snake_case, camelCase, lowercase concat sem espaço):

#### Pre-resolução 4-tier (antes de slugify)

**Tier 1 — `gh api` (github handles)**

Disparar quando: `item.type` ∈ `{github-repo, github-profile, github-file, github-skill}`.

```bash
gh api users/{handle} --jq '{name, bio, company, type}'
```

- `type == "Organization"` → skip (não criar ficha de pessoa; marcar inbox item com `person_slug: null` + `resolved_via: gh-api-org`).
- `name != null` ∧ tem ≥2 palavras → usar `name` como nome real, `resolved_via: gh-api`.
- Else → cair pra Tier 2.

**Tier 2 — agent-browser em x.com (twitter handles)**

Pré-requisito: sessão x.com logada (ver seção "Pré-requisitos" no topo deste arquivo).

Disparar quando: `item.type` ∈ `{twitter-link, twitter-thread, twitter-profile}` OU Tier 1 falhou pra handle suspeita de ser twitter.

```bash
agent-browser open "https://x.com/{handle}" && sleep 2 && \
agent-browser eval "document.querySelector('[data-testid=\"UserName\"]')?.innerText || document.title" && \
agent-browser close
```

- Parse display name do output (pattern: `"Nome Real\n@handle"` ou `"Nome Real (@handle) / X"`).
- Se nome plausível (≥2 palavras, não é o próprio handle) → usar, `resolved_via: agent-browser`.
- Else → Tier 3.

**Tier 3 — WebSearch**

Disparar: Tiers 1 e 2 falharam ou não se aplicam.

```
WebSearch: "{handle}" real name (github OR twitter)
```

Se primeiro resultado tem match confiável (pattern: "X, aka {handle}" ou "{handle} (real name: X)") → usar, `resolved_via: websearch`.

**Tier 4 — AskUserQuestion**

Última opção. Top 2-3 candidatos (se WebSearch deu múltiplos) + "Outra" + "Skip". `resolved_via: ask-user`. Skip → `resolved_via: ask-user-skip`, não cria ficha.

#### Fluxo normal pós-resolução

1. Slugify → check existe → WebSearch (se novo) → criar ou editar ficha.
2. Classificar `role` e `media_type` via tabelas de `.claude/rules/people.md`.
3. Inserir `- [[item-slug]]` na subseção correta (`## Autor de > {media}`, `## Perfil de` ou `## Entrevistado em`).
4. Atualizar frontmatter do item com `person_slug`, `source_author_link`, `role_in_item`, `media_type`, **`resolved_via`**.
5. Atualizar body do item: `**Author:** {name}` → `**Author:** {name} ([[{slug}]])` (só se Source block existir).

#### Campo `resolved_via` (novo)

Adicionar ao frontmatter do inbox item, documentando como o nome foi resolvido:

```yaml
resolved_via: gh-api    # gh-api | gh-api-org | agent-browser | websearch | ask-user | ask-user-skip | institutional-skip | direct (nome já plausível, sem resolução)
```

**Regras críticas (mesmas do capture):**
- NUNCA re-enriquecer ficha `enriched`.
- NUNCA inventar pessoa. WebSearch vazio → `status: stub`.
- `Edit` em ficha existente. `Write` só em criação.
- Dry-run: apenas logar a ação intencionada, sem escrita.
- Skip handles resolvidos como Organization (Tier 1).

### A.3 — Progresso visível

A cada 5 items processados, mostrar:

```
✓ {processed}/{total} — última: {author_name} → {slug} ({action})
```

Onde `action` ∈ `{created:enriched, created:stub, linked, enriched-upgrade, skipped-ambiguous}`.

### A.4 — Interrupção ADHD-friendly

Se o usuário pausar (Ctrl+C ou instrução "pausa"), oferecer:
- Continuar de onde parou (resumir lista)
- Sair e rodar Phase B/C depois
- Sair completamente

## Step 3 — Phase B: body-mention de fichas existentes

**Objetivo:** auto-linkar menções de pessoas que já têm ficha em body de itens no vault.

### B.1 — Coletar nomes de fichas

1. `Glob 03-knowledge/people/*.md`
2. Para cada ficha, extrair do frontmatter: `full_name`, `also_known_as` (se não-vazios).
3. Construir lookup: `{full_name | also_known_as} → slug`.

### B.2 — Scan de body

1. `Glob 01-inbox/**/*.md` + `Glob 03-knowledge/**/*.md` (excluir `people/`).
2. Para cada arquivo:
   - Ler body (pular frontmatter).
   - Para cada nome na lookup: `grep` case-insensitive, whole-word match.
   - Match encontrado → verificar se a ficha correspondente **já não tem** `- [[item-slug]]` em `## Mencionado em` (grep da ficha).
   - Se ainda não linkado: `Edit` da ficha adicionando `- [[item-slug]]` sob `## Mencionado em`.
   - Skip se a ficha é a própria `source_author` do item (já está sob `## Autor de`).

### B.3 — Progresso visível

```
🔗 Fase B: {N_fichas_existentes} fichas × {N_arquivos} arquivos scaneados
✓ {matches_adicionados} menções novas adicionadas
```

## Step 4 — Phase C: candidatos novos (NER-lite)

**Objetivo:** coletar nomes detectados no body que NÃO batem com fichas existentes, e perguntar um a um se o usuário quer criar ficha.

### C.1 — Fan-out via Explore subagents

Ler 199+ arquivos no context principal inflaria o window e violaria o princípio ADHD de manter o contexto leve. **Fan-out em 4 Explore subagents em paralelo** (single message com múltiplas chamadas Task):

| Subagent | Escopo |
|---|---|
| 1 | `01-inbox/**/*.md` |
| 2 | `03-knowledge/areas/**/*.md` |
| 3 | `03-knowledge/resources/technical/**/*.md` (inclui `harness-engineering/**`) |
| 4 | `03-knowledge/resources/{ai-tools,misc-tools,dev-tools,career}/**/*.md` |

Prompt self-contained pra cada subagent (passar stop-list inline, ver seção "NER stop-list" em `.claude/rules/people.md`):

```
Varrer arquivos em {escopo}. Em cada arquivo, no BODY (após frontmatter), encontrar candidatos a nome de pessoa:

- Regex: \b[A-ZÁ-Ú][a-zá-ú]+(?:\s+[A-ZÁ-Ú][a-zá-ú]+){1,3}\b
- Filtrar stop-list inline: {lista de ~40 termos, passada no prompt — organizações, topônimos, títulos de obra, padrões técnicos}
- Exigir count ≥ 2 ocorrências (somadas entre os arquivos do seu escopo)

Retornar JSON estruturado:
{"candidates": [{"name": "...", "count": N, "sample_paths": [top 3 paths]}]}

Não criar fichas, não editar arquivos. Só retornar o JSON.
```

### C.2 — Main thread agrega

Main recebe 4 JSONs dos subagents, e:
1. Merge por nome (somar counts, deduplicar paths).
2. Aplicar stop-list completa (referência: `.claude/rules/people.md` seção "NER stop-list").
3. Skipar nomes que já batem com fichas existentes (lookup de Phase B).
4. Ordenar por count desc, pegar top 30.

### C.3 — Apresentação um a um (preservado)

Para cada candidato (top 30), ordenado por ocorrências desc:

`AskUserQuestion`:
```
Candidato detectado: "{name}"
Aparece em: {N} arquivos (ex: {primeiros 3 paths})

Criar ficha pra essa pessoa?
```

Opções:
- **Criar ficha** — dispara Step 2.5 completo (WebSearch → enriched/stub → linkar a todos os itens onde aparece)
- **Skip** — pula este candidato, continua
- **Skip todos os restantes** — encerra Phase C imediatamente

### C.4 — Regra crítica

**NUNCA criar ficha automática em Phase C.** Sempre pergunta explícita. Respeita "one question at a time" mesmo em batch. Main NÃO lê body de arquivo no context principal — só consome JSON agregado dos subagents.

## Step 5 — Summary final

Ao final (ou ao interromper), mostrar:

```
✅ People Backfill concluído

Phase A (source_author):
- Fichas criadas: {N_created}
  - enriched: {N_enriched}
  - stub: {N_stub}
- Fichas atualizadas (link novo): {N_updated}
- Itens pulados (institucional/ambíguo): {N_skipped}

Phase B (body-mentions):
- Menções adicionadas em fichas existentes: {N_mentions}

Phase C (candidatos novos):
- Candidatos apresentados: {N_candidates}
- Fichas criadas via prompt: {N_c_created}
- Skipados: {N_c_skipped}

Total de fichas em 03-knowledge/people/ agora: {N_total}
```

**Sem guilt, só números.** Se dry-run, prefixar tudo com `[DRY-RUN]`.

# REGRAS TRANSVERSAIS

- **Reutilizar Step 2.5 do `/life-os:capture`.** Não reimplementar slugify, WebSearch, edit-não-write.
- **Fonte única da verdade:** `.claude/rules/people.md`. Se alguma heurística parecer divergente, a rule ganha.
- **ADHD-friendly:** progresso visível a cada 5 items em Phase A; batches em Phase C uma pergunta por vez.
- **Idempotente:** rodar o comando novamente não duplica links (check antes de inserir).
- **Dry-run preservado até o final.** Nada de escrita em dry-run, só log.
- **Commits:** o comando não commita. Ao final, sugerir `git status` e deixar o usuário decidir.

# OBSERVAÇÕES

- Se `03-knowledge/people/` não existir ainda, Phase A cria o diretório ao escrever a primeira ficha.
- Phase B é no-op se Phase A criou 0 fichas (nada pra matchear).
- Phase C pode ser pesado em vaults grandes — considerar rodar com `path` argument pra limitar escopo inicial.
- Pessoas são stateless aqui: o comando não mantém log entre runs. Idempotência vem do check-existe + check-já-linkado.
