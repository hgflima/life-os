# Knowledge Routing — `03-knowledge/`

Last updated: 2026-04-20

Lógica de decisão pra rotear itens do inbox para `03-knowledge/`. O **mapa de subpastas** (leafs, propósitos, keywords) vive em `06-system/quick-reference/DIRECTORY-STRUCTURE.md` — consultar lá antes de aplicar a precedência abaixo.

## Princípio

Ao rotear pra `03-knowledge/`, **sempre preferir o leaf mais profundo existente**. Nunca aterrisar em `areas/health/` quando `areas/health/adhd/` é match.

Se o slug/tags do item ou uma keyword do body bate com um leaf existente, rotear direto pra esse leaf. Não perguntar.

## Mapa de subpastas

O mapa completo (leafs disponíveis, propósitos, keywords) está em `06-system/quick-reference/DIRECTORY-STRUCTURE.md` (seção `03-knowledge/`). Esta regra trata apenas da lógica de decisão.

## Precedência de decisão

Ao rotear, seguir nessa ordem:

1. **Slug/tag keyword pass** — nome do arquivo ou tags do frontmatter do inbox item bate com keywords de um leaf? Rotear direto.
2. **Body keyword pass** — primeiros 500 chars do body mencionam keywords de um leaf (case-insensitive)? Rotear direto.
3. **UMA `AskUserQuestion`** — ≤3 opções (2 candidatos + "Outra" ou "Skip").

## Policy de novo leaf

Se o roteamento aponta pra uma pasta que **não existe ainda** mas o pai existe + o slug é claro:

1. **NUNCA auto-criar** sem perguntar.
2. UMA `AskUserQuestion`: `Criar {path}/? [Sim / Outra / Skip]`.
3. "Sim" → mkdir e rotear.
4. "Outra" → perguntar destino alternativo.
5. "Skip" → rotear pro pai + `tags: ["#needs-refile"]`.

## Fallback

Ambíguo após 1 pergunta → rotear pro pai + `tags: ["#needs-refile"]`. Weekly check-in pode flagar esses itens depois.

## Ao escrever a nota em `03-knowledge/`

- `status: raw` (default) — ver `.claude/rules/status-knowledge.md`.
- Body deve conter **≥1 wikilink** — pra person, MOC, ou outra nota correlata.
- Preservar body do inbox item 100% verbatim. Só frontmatter e path mudam.
- Nunca escrever `layer:` no frontmatter (campo deprecado).

## Convenções específicas

### MOCs sempre em `mocs/`

Maps of Content (`moc-{topic-slug}.md`, kebab-case, sem acentos) vão em `03-knowledge/mocs/`, nunca na raiz de `03-knowledge/`. Skills/commands que criam MOCs devem filar lá.

### People auto-managed

`03-knowledge/people/` é auto-gerada pelo `/life-os:capture` quando `source_author` é detectado. Nunca criar manualmente via inbox-organize. Ver `.claude/rules/people.md`.

## Referências

- **Mapa de subpastas**: `06-system/quick-reference/DIRECTORY-STRUCTURE.md` (SSOT do vault)
- Inbox routing macro: `06-system/quick-reference/INBOX-ROUTING.md`
- Status knowledge: `.claude/rules/status-knowledge.md`
- People flow: `.claude/rules/people.md`
- Template de pessoa: `06-system/templates/person-template.md`
- Template de MOC: `06-system/templates/moc-template.md`
