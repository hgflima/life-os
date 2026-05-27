# People — `03-knowledge/people/`

Last updated: 2026-04-20

Fichas de pessoa são hubs bidirecionais. Toda captura com autor identificável dispara fluxo automático de ficha no `/life-os:capture`. Fichas usam estrutura híbrida **papel + mídia**: o link do item entra sob `## Autor de` (com subseção por formato), `## Entrevistado em` ou `## Mencionado em` conforme o papel.

## Escopo

- Pessoas vivem apenas em `03-knowledge/people/{slug}.md`. **Um arquivo por humano identificável.**
- O conteúdo das pessoas (artigos, vídeos, papers) continua morando por tópico em `areas/` ou `resources/`. A ficha é um hub que linka pra tudo — não substitui.

## Slug

- Formato: `firstname-lastname`, ASCII minúsculo, hífens como separador.
- Sem títulos ("dr", "prof"), sem acentos, sem espaços.
- Exemplos: `martin-fowler`, `andrew-huberman`, `philipp-humm`.

## Frontmatter

Campo `person_slug` substitui o antigo `author_slug`. Campo `source_author` continua existindo no inbox item (descritivo do conteúdo, nome humano legível).

No inbox item que trigera a pessoa, adicionar:

```yaml
person_slug: martin-fowler
source_author_link: "[[martin-fowler]]"
role_in_item: author
media_type: blogs-artigos
```

Flat YAML sempre. Nunca nested.

## Status

Pessoas usam valores próprios (não `raw/distilled`):

- `stub` — ficha mínima, criada sem enriquecimento.
- `enriched` — ficha com **≥2 fatos sólidos** vindos de WebSearch.

Ver `.claude/rules/status-knowledge.md` pra detalhes.

## Media-type taxonomy (subseção em `## Autor de`)

Mapa do `type:` do inbox item → subseção de mídia na ficha da pessoa:

| Inbox `type:` | Subseção | Valor `media_type` |
|---|---|---|
| `book` | `### Livros` | `livros` |
| `paper`, `arxiv-link` | `### Papers` | `papers` |
| `youtube-link`, `youtube-video` | `### Vídeos` | `videos` |
| `podcast` | `### Podcasts` | `podcasts` |
| `blog-post`, `article` | `### Blogs & Artigos` | `blogs-artigos` |
| `talk` | `### Talks` | `talks` |
| `github-repo`, `github-skill`, `github-file`, `github-profile` | `### Repositórios` | `repositorios` |
| `twitter-link`, `twitter-thread` | `### Posts sociais` | `posts-sociais` |
| qualquer outro | `### Outros` | `outros` |

O `media_type` vai como campo no frontmatter do inbox item. A subseção é resolvida na ficha da pessoa.

## Role classification (heurística)

Como decidir onde o link do item entra na ficha:

| Sinal no inbox item | Papel | Seção na ficha | Valor `role_in_item` |
|---|---|---|---|
| `source_author` = pessoa ∧ `type` ∈ {blog-post, article, paper, arxiv-link, youtube-link, book, github-repo, podcast-host} | **Autor** | `## Autor de > {media}` | `author` |
| `type` ∈ {github-profile, twitter-profile, linkedin-profile} ∧ item é SOBRE a pessoa | **Profile subject** | `## Perfil de` | `profile-subject` |
| `type` ∈ {podcast, interview} ∧ pessoa ≠ host identificado | **Entrevistado** | `## Entrevistado em` | `interviewee` |
| pessoa aparece no body mas não é `source_author` | **Mencionado** | `## Mencionado em` | `mentioned` |

**Nota sobre `profile-subject`:** não usa subseção de mídia. O link vai direto pra `## Perfil de` (sem nesting por tipo de mídia, diferente de `author`).

Uma pessoa pode ter múltiplos papéis ao longo do vault (autora de um artigo, entrevistada em um podcast, mencionada em outra nota). Cada ocorrência gera UMA entrada na seção apropriada.

## Body-mention policy

- No capture normal e no backfill: escanear body do item procurando nomes que bateriam com fichas **já existentes** (`full_name` ou `also_known_as`). Match → adicionar `- [[inbox-slug]]` sob `## Mencionado em` da ficha.
- **NUNCA criar ficha a partir de body-mention isolado no fluxo normal do `/life-os:capture`.** Só autoria (`source_author`) dispara criação.
- O comando `/life-os:people-backfill` coleta nomes novos detectados no body via NER-lite (2+ palavras capitalizadas consecutivas), **não cria automático**, e pergunta em batch no final do run: `Criar ficha pra X? [Criar / Skip / Skip restantes]`.

## Fluxo no `/life-os:capture` (Step 2.5 People Handling)

Quando `source_author` é detectado:

0. **`type` é perfil (`github-profile` / `twitter-profile` / `linkedin-profile`):** extrair nome real via pre-resolução (ver Fase 2 de `/life-os:people-backfill` — 4-tier: gh api / agent-browser / WebSearch / AskUserQuestion). Se nome plausível → criar/linkar ficha com `role_in_item: profile-subject` e inserir link sob `## Perfil de`. Seguir para passo 9 (frontmatter update). Se não resolveu → skip (logar `profile-no-real-name-found`).
1. **Vazio / "Unknown" / canal institucional** (Google DeepMind, TED-Ed, TEDx) → **skip**. Não criar ficha, não linkar.
2. **Ambíguo** (só primeiro nome ou pseudônimo) → UMA `AskUserQuestion` com top candidatos via WebSearch + "Outra" + "Skip". Skip não cria ficha.
3. **Slugify:** `firstname-lastname`, ASCII lowercase, hífens.
4. **Classificar role e media_type** via tabelas acima (baseado em `type:` do item + contexto de podcast/interview).
5. **Check se arquivo existe:** `03-knowledge/people/{slug}.md` via Glob.
6. **Não existe:** WebSearch `"{full name}" books publications {domain_hint}`. Pull 2-3 fatos. Preencher template. Escrever com `status: enriched` (≥2 fatos) ou `status: stub`.
7. **Existe + `enriched`:** apenas linkar. Não re-enriquecer.
8. **Existe + `stub`:** oferecer upgrade opcional (default: Skip).
9. **Edit (não Write) arquivo da pessoa:** inserir `- [[{inbox-slug}]]` sob a subseção correta:
   - `role = author` → `## Autor de > ### {media subsection}`
   - `role = interviewee` → `## Entrevistado em`
   - `role = mentioned` → `## Mencionado em`
10. **Inbox item frontmatter:** adicionar `person_slug`, `source_author_link`, `role_in_item`, `media_type`. No body Source block, trocar `**Author:** {name}` por `**Author:** {name} ([[{slug}]])`.
11. **Body-mention pass:** após salvar o inbox item, listar fichas existentes via Glob em `03-knowledge/people/`. Grep body do item recém-criado procurando `full_name`/`also_known_as` de cada ficha. Match → `Edit` da ficha adicionando `- [[inbox-slug]]` sob `## Mencionado em` (skip se já presente, skip a própria ficha do `source_author`).

## Regras críticas

- **NUNCA inventar pessoa.** Se WebSearch não retorna nada confiável, criar como `stub` com apenas o nome. Não chutar biografias.
- **NUNCA re-enriquecer pessoas `enriched`.** Check de status antes de WebSearch.
- **NUNCA criar ficha via body-mention isolado no capture.** Só autoria dispara criação no fluxo normal.
- **Edit, não Write**, ao atualizar ficha existente — preserva corpo verbatim.
- Escopo de trigger de autoria: blog / paper / arxiv / github / youtube / podcast / talk **OU item de perfil (github-profile / twitter-profile / linkedin-profile) com nome real identificável**.
- Canais institucionais (Google DeepMind, Anthropic blog, TED-Ed, TEDx) → pular. O autor não é uma pessoa singular.
- Múltiplos autores no mesmo item (ex: `"Nicholas Carlini, Newton Cheng, ..."`) → criar/linkar ficha pra cada um, todos ganham entry na mesma subseção de mídia.

## NER stop-list

Termos a filtrar durante detecção NER-lite em `/life-os:people-backfill` Phase C. Divididos por categoria pra facilitar manutenção. **Passar inline** nos prompts dos subagents (evita subagents lerem este rule file, que adicionaria I/O).

**Organizações / produtos:** Google DeepMind, Open AI, OpenAI, Y Combinator, TED Ed, TED x, Lean Six, Deep Work, Claude Code, Agent Skills, Life OS, Full Calendar, Dark Mode, Light Mode, Apple Silicon, Anthropic, Microsoft Research, Google Brain, Meta AI, GitHub Copilot, Visual Studio, Amazon Web, Hugging Face.

**Topônimos:** São Paulo, Rio Janeiro, Rio de Janeiro, United States, New York, San Francisco, Silicon Valley, Latin America, Los Angeles, East Coast, West Coast, North America.

**Títulos de obra / framework:** Getting Things Done, Building Second Brain, Progressive Summarization, Second Brain, First Principles, Atomic Habits, Deep Work.

**Padrões técnicos:** Machine Learning, Deep Learning, Large Language, Natural Language, Neural Network, Reinforcement Learning, Computer Vision, Transfer Learning.

(Lista extensível. Adicionar conforme novos falsos positivos forem identificados durante runs de Phase C.)

## Referências

- Template: `06-system/templates/person-template.md`
- Status: `.claude/rules/status-knowledge.md`
- Roteamento: `.claude/rules/knowledge-routing.md`
- Comando capture: `.claude/commands/life-os/capture.md` (Step 2.5)
- Comando backfill: `.claude/commands/life-os/people-backfill.md`
- Frontmatter: `06-system/quick-reference/FRONTMATTER-CHEATSHEET.md`
