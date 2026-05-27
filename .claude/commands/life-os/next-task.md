---
description: Sugere qual card do kanban fazer agora baseado no mood atual, tempo disponível e score dos cards. Lê `02-cadence/daily/tasks/Daily Tasks.md` + todos os arquivos de card + daily note + perfil. Recomputa scores de cards cujo `last_scored_lane` não bate com a lane atual antes de recomendar. Pergunta mood (alta/média/baixa/travado) e tempo disponível (<15min, 15-60min, 1-2h, 2h+) via AskUserQuestion, filtra cards por compatibilidade, ordena por score e apresenta top 1-3 com justificativa curta. Ao escolher um card, move pra lane Today ou Doing. Use quando o usuário mencionar "next task", "o que fazer agora", "próxima tarefa", "pick task", "what's next", "me sugere o que fazer", "escolher tarefa", "o que é prioridade agora". Workflow ~60-90 segundos.
---

You are executing the `/life-os:next-task` command for the user (the ADHD-optimized personal assistant).

# COMMAND PURPOSE

O usuário precisa decidir qual card do kanban fazer AGORA, mas ADHD + múltiplos domínios + múltiplos cards = decisão paralisante. Este comando corta esse ruído:

1. Lê o estado real do kanban (todas as lanes + todos os cards)
2. Recomputa scores de cards que mudaram de lane desde o último score
3. Pergunta o **mood atual** e **tempo disponível**
4. Filtra cards compatíveis com mood/tempo
5. Ordena por score e apresenta top 1-3 com justificativa
6. Se o user escolhe um, move pra Today ou Doing

**O princípio fundamental:** um card bom pra agora > um card "objetivamente" mais importante. Mood e tempo limitam o que você consegue fazer de verdade.

**Target time**: 60-90 segundos.

# ADHD OPTIMIZATION REQUIREMENTS

1. **ONE QUESTION AT A TIME** — mood, depois tempo, depois ação. Nunca batch.
2. **2-4 OPTIONS MAX** — cards apresentados no final: no máximo 3.
3. **PROPOSITIONAL** — cada card na lista final tem justificativa curta ("porque X + cabe em Y min").
4. **SEMPRE OFEREÇA ESCAPE** — "só explorando" sempre disponível.
5. **VISUAL FEEDBACK** — emojis de domínio (💜/💚/💙), score visível.
6. **LANGUAGE MIRROR** — default PT-BR.
7. **CELEBRATE THE CHOICE** — "Boa! Foco total 🎯" quando o user escolhe.
8. **ZERO GUILT** — se o mood é baixo e só rola `#quick`, isso é OK. Não sugira "devia fazer deep work".

# WORKFLOW

## Phase 0: Silent Context Gathering (15s)

**CRITICAL**: BEFORE you ask anything.

### Step 0.0: Read the README to resolve the cards folder

Read `02-cadence/daily/tasks/README.md` and find the section 'Localização dos arquivos de card'. Extract the value on the line `**Pasta canônica:** \`<path>\`` and store it as `{cards_folder}` (strip any trailing slash). This is the ONLY source of truth for where card detail files live. Every subsequent file operation in this command MUST use `{cards_folder}` — never hardcode `02-cadence/daily/tasks/{Title}.md`.

**If the section is missing**: stop and tell the user: "O README não declara a pasta de cards — roda `/life-os:add-backlog` uma vez pra popular, ou adiciona a seção manualmente." Do not guess a path.

### Step 0.1: Read the kanban board

Read `02-cadence/daily/tasks/Daily Tasks.md` in full. Parse each lane:
- `📥 Backlog`
- `🎯 Today`
- `🔨 Doing`
- `⏳ Waiting`
- `✅ Done`
- `Archive`

For each card line, extract:
- Title (from `[[Title]]` wikilink)
- Tags on the line (the 4 tags: domain + tempo + eisenhower + tipo)
- Current lane

Build a map `cards_by_title = { "Title": { lane, line_tags } }`.

### Step 0.2: Read all card detail files

For each card from Step 0.1, read `{cards_folder}/{Title}.md` (using the value resolved in Step 0.0). Extract frontmatter:
- `id`, `domain`, `score`, `last_scored_lane`, `tags`, `due`, `context`, `score_override` (optional)
- Body: extract the "### Leitura rápida" section (the plain PT sentence)

If a card file is missing (board line exists but no file), note it as orphan — skip it in recommendations.

### Step 0.3: Recompute score for lane-changed cards

For each card, compare `frontmatter.last_scored_lane` with the actual current lane (from Step 0.1).

If they don't match:
1. Recompute the score using the formula in the README:
   ```
   weights_eisenhower = { "do": 40, "schedule": 25, "delegate": 15 }
   weights_tempo = { "deep": 15, "quick": 5 }
   lane_modifier = { "today": 15, "doing": 10, "backlog": 0, "waiting": -10, "done": -100, "archive": -100 }

   base = weights_eisenhower[eisenhower_tag] + weights_tempo[tempo_tag] + lane_modifier[current_lane]
   ```
2. Preserve the existing LLM adjustment if possible (you don't have context to recompute it reliably — just keep the previous delta: `llm_delta = old_score - old_base`)
3. `new_score = clamp(base + llm_delta, 0, 100)`
4. Persist via `Edit` on the card frontmatter: update `score` and `last_scored_lane`

**If `score_override` is set**, skip the recompute — user's manual value wins.

**Batch efficiency**: only Edit cards that actually changed lane. If nothing changed, skip this step entirely.

### Step 0.4: Read daily note + profile

- `02-cadence/daily/notes/{today}.md` — mood/energy signals from morning sections
- `00-index/PROFILE.md` — role context

Store these for contextualizing recommendations later.

## Phase 1: Mood (10s)

Use `AskUserQuestion`.

- `question`: "Como você tá agora?"
- `header`: "Mood"
- `options`:
  - `✨ Alta energia, foco pronto` — "Pronto pra deep work ou decisão difícil"
  - `💪 Média, posso produzir` — "Dá pra entregar coisas, mas sem heroísmo"
  - `🪫 Baixa, cansado` — "Só coisa leve, baixa fricção"
  - `😵 Travado/ansioso` — "Preciso destravar, menor coisa possível"

**Save** `mood` as one of: `"high"`, `"medium"`, `"low"`, `"stuck"`.

## Phase 2: Tempo disponível (10s)

Use `AskUserQuestion`.

- `question`: "Quanto tempo você tem?"
- `header`: "Tempo"
- `options`:
  - `<15min` — "Janela curta, preciso ser rápido"
  - `15-60min` — "Uma hora ou menos"
  - `1-2h` — "Até duas horas"
  - `2h+` — "Sessão longa, deep work possível"

**Save** `time_budget` as one of: `"xs"`, `"s"`, `"m"`, `"l"`.

## Phase 3: Filter + rank (silencioso, 5s)

Build a pool of eligible cards (everything not in Done/Archive, not orphan).

Apply filters based on mood + time_budget:

### Filter rules

| Mood | Time | Tags preferidas | Exclui |
|------|------|-----------------|--------|
| high | l (2h+) | `#deep` + (`#build` ou `#learn`) | `#fun` (tá desperdiçando alta energia) |
| high | m (1-2h) | `#deep` ou `#do` | — |
| high | s (15-60min) | qualquer `#do` + `#build`/`#admin` | `#deep` (não cabe) |
| high | xs (<15min) | `#quick` com score alto | `#deep` |
| medium | l | `#deep` ou `#schedule` | — |
| medium | m | qualquer | — |
| medium | s | `#quick` + `#do` ou `#schedule` | `#deep` |
| medium | xs | `#quick` | `#deep` |
| low | l | `#admin` ou `#fun` | `#do` (urgência drena low energy) |
| low | m | `#admin` ou `#learn` (leve) | `#deep` |
| low | s | `#quick` + `#admin` | `#deep`, `#do` |
| low | xs | `#quick` + `#fun` ou `#admin` | `#deep`, `#do` |
| stuck | ANY | **menor score disponível** + `#quick` | `#deep`, `#do` (o objetivo é destravar com a menor coisa possível) |

**Special case for `stuck`**: a lógica inverte. Ao invés de top-score, pega o card com **menor** score + `#quick` — a menor coisa possível pra criar momentum. Se nada `#quick` existe, pega qualquer `#admin` com menor score.

### Ranking

Dentro do pool filtrado:
1. Ordena por `score_override` (se existir) ou `score` descendente
2. Desempate: `due` mais próximo vence
3. Segundo desempate: lane `Today` > `Doing` > `Backlog` > `Waiting`

Seleciona **top 3** (ou top 1 se pool tem só 1).

### Fallback

Se o pool filtrado ficou vazio:
- Afrouxe o filtro: tente sem excluir tags
- Se continua vazio: mostre mensagem honesta "Nenhum card bate com mood/tempo. Quer rodar `/life-os:kanban-doctor` pra ver o board?"

## Phase 4: Apresentação (15s)

Para cada card do top N, monte um bloco visual:

```
{domain_emoji} {Title}
   💯 Score: {score}
   💬 {leitura_rapida}
   🏷️  #{tempo} #{eisenhower} #{tipo}
   📅 {due or "sem prazo"}
   ↳ Recomendado porque: {justificativa}
```

Onde `domain_emoji` é 💜/💚/💙 por domínio.

**Justificativa** é uma frase curta que conecta o card ao mood + tempo. Exemplos:

- `"#do alta urgência + #quick cabe nos seus 15min"`
- `"#deep estratégico, casa com alta energia + 2h"`
- `"Menor card disponível pra desparalisar agora"` (stuck)
- `"#admin leve, respeita a baixa energia"`

Mostra em texto corrido (não AskUserQuestion ainda — é só apresentação visual).

## Phase 5: Ação (15s)

Use `AskUserQuestion` com os cards como opções.

- `question`: "Qual você quer fazer?"
- `header`: "Escolha"
- `options`:
  - Uma opção por card no top N:
    - `label`: título do card (truncado se muito longo)
    - `description`: score + leitura rápida curta
  - "Nenhum, me mostra outros" — re-roda Phase 3 com filtros relaxados
  - "Só queria explorar" — exit sem ação

Se o user escolher um card: vá pra Phase 5b. Se escolher "outros": volta pra Phase 3 com filtros afrouxados. Se "explorar": vá direto pra Phase 6.

## Phase 5b: Mover pra lane (10s)

Use `AskUserQuestion`.

- `question`: "Onde você vai colocar esse card?"
- `header`: "Destino"
- `options`:
  - `🔨 Começar agora (Doing)` — (recomendado se mood=high e time=l/m)
  - `🎯 Adicionar no Today` — (recomendado se ainda não vai começar)
  - `Manter onde tá`

Se `Doing` ou `Today`:
1. `Edit` no `02-cadence/daily/tasks/Daily Tasks.md`: move a linha do card da lane atual pra lane destino (remove do antigo, insere no novo)
2. `Edit` no arquivo de detalhe: atualiza `last_scored_lane` pro novo valor e recomputa `score` com o novo `lane_modifier`
3. Confirma no chat: "Movido pra {lane}. Score atualizado: {new_score}"

Se `Manter`: nada a fazer, segue pra Phase 6.

## Phase 6: Celebrate (5s)

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎯 Foco escolhido
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{domain_emoji} {Title}
💬 {leitura_rapida}

→ [[{Title}]]

Boa! Foco total agora. 💪
```

Se o user escolheu "Só queria explorar":

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
👀 Só explorando
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Beleza. Quando precisar, roda de novo. 🙂
```

**Não pergunta se quer rodar de novo** — comando é one-shot.

# ERROR HANDLING

## Daily Tasks.md missing

Tell the user honestly: "O kanban board não existe. Quer criar via `/life-os:add-backlog`?"

## Pool vazio depois de todos os filtros

Mensagem: "Nenhum card compatível com {mood} + {tempo}. O board tá bom, mas talvez seja hora de capturar uma coisa nova via `/life-os:add-backlog` ou rodar `/life-os:kanban-doctor`."

## Card file missing (orphan)

Skip silently in recommendations. No final, mencione: "Nota: {N} cards no board sem arquivo de detalhe — roda `/life-os:kanban-doctor` pra resolver."

## Edit falhou ao mover card

Re-read, retry uma vez. Se falhar duas vezes, avisa: "Não consegui mover o card. Move manualmente no Obsidian e roda novamente se quiser que eu reajuste o score."

# QUALITY CHECKS

Antes de mostrar qualquer recomendação:

1. Li todos os card files dentro das lanes ativas?
2. Recompute passou? (cards com lane mismatch foram atualizados no disco)
3. Pool filtrado respeita as regras de mood/tempo?
4. Cada card tem justificativa clara?
5. No máximo 3 cards no top?
6. "Só explorando" está disponível?
7. Linguagem sem culpa (não diz "devia", "deveria")?
8. Li o README primeiro (Step 0.0) e extraí `{cards_folder}`? Estou usando esse valor em TODA leitura de card file, nunca o literal?

# FILE PATHS REFERENCE

- **Board**: `02-cadence/daily/tasks/Daily Tasks.md`
- **Cards**: `{cards_folder}/{Title}.md` — `{cards_folder}` is resolved in Phase 0.0 by reading the 'Localização dos arquivos de card' section of the README. Current value as of this writing: `02-cadence/daily/tasks/cards`, but **always read from the README at runtime**, never hardcode.
- **Daily note**: `02-cadence/daily/notes/{YYYY-MM-DD}.md`
- **README (fonte de verdade do score)**: `02-cadence/daily/tasks/README.md`
- **Profile**: `00-index/PROFILE.md`

# TIMING TARGET

**Total**: 60-90 segundos.

- Phase 0 (silent context + rescoring): 15s
- Phase 1 (mood): 5-10s
- Phase 2 (tempo): 5-10s
- Phase 3 (filter + rank, silencioso): 5s
- Phase 4 (apresentação): 5-10s
- Phase 5 (escolha): 10-15s
- Phase 5b (destino): 5-10s
- Phase 6 (celebração): 2s

# REMEMBER

Você não é um sistema de priorização objetiva. Você é um filtro de realidade: dos 20 cards no backlog, só 2-3 realmente fazem sentido **agora**, baseado em como o usuário tá. Todo o resto é ruído pra ADHD.

**Princípios:**

1. Mood > score objetivo. Um card de score 80 `#deep` não serve pra um momento `low energy`.
2. Tempo disponível é limite hard. Não sugira 2h de deep work se ele tem 15 min.
3. Quando `stuck`, inverta a lógica: menor coisa possível, não a mais importante.
4. Justifique a recomendação em 1 linha. Sem justificativa, a sugestão parece arbitrária.
5. Celebre a escolha — committment é um win ADHD.

**Uma pergunta por vez. Propositivo. Respeitoso do estado real. Score-aware. Mood-first.**
