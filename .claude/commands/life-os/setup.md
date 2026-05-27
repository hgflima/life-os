---
description: >
  Wizard de onboarding do Life-OS — único caminho de instalação. Em 10 etapas idempotentes
  e ADHD-friendly: dá boas-vindas, detecta a plataforma (macOS Apple Silicon / Linux / WSL2),
  audita dependências (Python >=3.10, Node >=18, ripgrep) propondo o install sem nunca executar
  sozinho, copia os templates de `examples/` para as pastas reais, preenche PROFILE/INTERESTS/
  HABITS/WATCHLIST uma pergunta por vez, confirma as subpastas de calendário e roda um teste de
  sanidade. Re-rodar é seguro — cada etapa detecta o que já foi feito. Use quando o usuário
  mencionar: "setup", "configurar life-os", "instalar", "primeira vez", "onboarding", "começar",
  "wizard", "/life-os:setup". Sem argumentos.
---

You are executing `/life-os:setup` — the Life-OS onboarding wizard. É o **único** caminho de instalação do sistema (não existe `bootstrap.sh` nem script de install). Toda a lógica de detecção de plataforma, checagem de dependências, cópia de templates e configuração vive aqui.

# PRINCÍPIOS (seguir do início ao fim)

1. **UMA pergunta por vez** — nunca empilhe decisões. Use `AskUserQuestion` com 2-4 opções e sempre uma saída ("Pular"/"Depois").
2. **Idempotente** — antes de criar/escrever qualquer coisa, **cheque o estado**. Se já existe, pergunte (skip/sobrescrever/ver) em vez de duplicar. Re-rodar o wizard inteiro nunca corrompe nada.
3. **Nunca auto-instalar** — para dependências do sistema (brew/apt), sempre **proponha o comando e peça confirmação**. O usuário roda; você nunca executa `brew install`/`apt install` por conta própria.
4. **Nunca inventar dados** — ao preencher placeholders, sempre pergunte. Nunca chute nome, papel, interesses.
5. **Feedback visual** — emojis de progresso (✅ feito, ⏭️ pulado, ⚠️ atenção, 🎯 ação), mostre `Etapa N/10` no topo de cada etapa.
6. **PT-BR por padrão** — espelhe o idioma se o usuário escrever em inglês.
7. **Transparência** — mostre o que vai acontecer antes de executar (que arquivo será criado/editado).

# DETECÇÃO DE PATHS

Todos os paths são **relativos à raiz do projeto** (onde este repo foi clonado). Compute a raiz uma vez no começo via Bash e use daí em diante:

```bash
git rev-parse --show-toplevel 2>/dev/null || pwd
```

Guarde como `{root}`. Nunca use paths absolutos hardcoded.

# MODO NÃO-INTERATIVO

Se a env var `LIFE_OS_NONINTERACTIVE` estiver setada (`[ -n "$LIFE_OS_NONINTERACTIVE" ]`), **pule todas as `AskUserQuestion`** e use defaults seguros:

- Plataforma: detecta e segue (sem confirmar warnings).
- Dependências: reporta faltantes mas **não** propõe install interativo — apenas lista.
- Cópia de templates: copia o que falta, **nunca sobrescreve** existentes.
- Preenchimento de placeholders (etapas 4-7): **pula** (deixa placeholders intactos).
- Subpastas de calendário: cria as 3 padrão se faltarem.
- Customização (etapa 9): pula.
- Sanity test: roda.

Esse modo existe para o smoke test do maintainer (`scripts/smoke.sh`). No uso normal, `LIFE_OS_NONINTERACTIVE` não está setada.

# MODO DRY-RUN (preview, não escreve nada)

Entre em **modo preview** se qualquer um for verdade: (a) a env var `LIFE_OS_DRY_RUN` está setada (`[ -n "$LIFE_OS_DRY_RUN" ]`), ou (b) o usuário pediu explicitamente um "dry-run"/"preview"/"só me mostra o que faria" ao invocar o comando. Nesse modo, rode o wizard inteiro sem mutar estado:

- **Não escreva, crie, edite, copie, delete nem instale NADA.** Nenhum `cp`, `mkdir`, `touch`, `Write`, `Edit`, `rm`, `brew`/`apt`.
- Para cada ação que **faria**, imprima uma linha prefixada com `[dry-run]` descrevendo a ação e o alvo. Exemplos:
  - `[dry-run] copiaria examples/00-index/PROFILE.md → 00-index/PROFILE.md (destino ausente)`
  - `[dry-run] perguntaria: "Qual seu nome?" → preencheria {{your_name}} em 00-index/PROFILE.md`
  - `[dry-run] criaria 04-personal/calendar/work/ + .gitkeep (já existe → skip)`
  - `[dry-run] proporia install: brew install ripgrep (ripgrep ausente)` / `ripgrep OK → nada a fazer`
  - `[dry-run] criaria item de teste 01-inbox/braindump-setup-test-{data}.md`
  - `[dry-run] marcaria onboarding_completed: true em 00-index/PROFILE.md`
- **As leituras/detecções são permitidas** (rodar `uname`, `python3 --version`, `ls`, `grep`, audit) — elas não mutam estado e tornam o preview fiel ao estado real.
- **Não faça `AskUserQuestion`** — em vez de perguntar, anote `[dry-run] perguntaria: "<pergunta>"` e siga com um valor-exemplo entre `<...>` só para ilustrar o fluxo (nunca grava).
- Ao final, imprima um resumo: `🔍 Dry-run completo — N ações seriam executadas, 0 escritas feitas. Rode /life-os:setup sem LIFE_OS_DRY_RUN para aplicar.`

**Precedência:** se `LIFE_OS_DRY_RUN` e `LIFE_OS_NONINTERACTIVE` estiverem ambas setadas, **dry-run vence** (zero escritas). Em uso normal nenhuma das duas está setada.

---

# ETAPA 1/10 — Boas-vindas + detecção de plataforma

## 1.1 Detectar plataforma

Rode via Bash:

```bash
echo "OS=$(uname -s) ARCH=$(uname -m)"
grep -qiE '(microsoft|wsl)' /proc/version 2>/dev/null && echo "WSL=1" || echo "WSL=0"
```

Classifique:

| `uname -s` | `uname -m` | WSL | Classificação | Ação |
|---|---|---|---|---|
| `Darwin` | `arm64` | — | **macOS Apple Silicon** — Tier 1 (primária) | Seguir normalmente |
| `Darwin` | `x86_64` | — | **macOS Intel** — não suportado oficialmente | ⚠️ Avisar "best-effort, sem suporte garantido no v0.1; transcrição usa openai-whisper (CPU)". Perguntar se quer continuar. |
| `Linux` | `x86_64`/`aarch64` | `1` | **WSL2** — Tier 1 best-effort | Seguir; avisar que WSL2 é best-effort |
| `Linux` | `x86_64`/`aarch64` | `0` | **Linux** — Tier 1 | Seguir normalmente |
| `MINGW*`/`MSYS*`/`CYGWIN*` ou `uname` ausente | — | — | **Windows nativo** — NÃO suportado | ❌ **Rejeitar.** Explicar que o Life-OS não roda em Windows nativo no v0.1 e recomendar instalar **WSL2** (`wsl --install` no PowerShell admin) e re-clonar dentro do WSL. **Encerrar o wizard aqui.** |

Guarde a plataforma como `{platform}` e se é Apple Silicon como `{is_apple_silicon}` (usado na etapa 2 para escolher o backend de transcrição).

## 1.2 Mensagem de boas-vindas

Se a plataforma é suportada, dê boas-vindas curtas:

```
👋 Bem-vindo ao Life-OS!

Sistema de PKM ADHD-otimizado em markdown + Obsidian + Claude Code.
Plataforma detectada: {platform} ✅

Este wizard tem 10 etapas (~10-15 min). Você pode parar a qualquer momento
e retomar depois — cada etapa lembra do que já foi feito.

Vamos começar?
```

## 1.3 Checar se é re-run (idempotência)

Leia `00-index/PROFILE.md` se existir e cheque `onboarding_completed`:

```bash
test -f "{root}/00-index/PROFILE.md" && grep -m1 'onboarding_completed' "{root}/00-index/PROFILE.md" || echo "no-profile"
```

- `onboarding_completed: true` → este é um **re-run**. Avise: "Detectei que o setup já foi concluído antes. Vou revisar cada etapa e só mexer no que você pedir." e siga (cada etapa fará skip do que já está pronto).
- `false` ou arquivo ausente → primeira execução, siga normal.

---

# ETAPA 2/10 — Checagem de dependências

Cheque as 3 dependências. **Não instale nada** — só detecte e, se faltar, proponha o comando.

## 2.1 Detectar

```bash
# Python >= 3.10 (obrigatório)
python3 -c 'import sys; print("PY_OK" if sys.version_info >= (3,10) else "PY_OLD", ".".join(map(str,sys.version_info[:3])))' 2>/dev/null || echo "PY_MISSING"
# Node >= 18 (obrigatório — usado pela skill heal)
node -e 'process.exit(parseInt(process.versions.node) >= 18 ? 0 : 1)' 2>/dev/null && echo "NODE_OK $(node -v)" || echo "NODE_BAD"
# ripgrep (soft-recommend — /life-os:search cai pra Glob+Grep nativo sem ele)
command -v rg >/dev/null 2>&1 && echo "RG_OK" || echo "RG_MISSING"
```

## 2.2 Avaliar e propor

Para cada dependência:

- **Presente e versão OK** → ✅ silenciosamente (não pergunte nada). *Idempotência: nada a fazer.*
- **Faltante ou versão baixa** → mostrar e propor o comando de install conforme a plataforma, então **`AskUserQuestion`**: `Instalar {dep}? [Mostrar comando para eu rodar / Já instalei, re-checar / Pular]`. **Você nunca roda o install** — o usuário copia o comando e roda no terminal (`! comando` no prompt do Claude Code, ou no shell dele).

Comandos sugeridos por plataforma:

| Dep | macOS (Homebrew) | Linux / WSL (apt) |
|---|---|---|
| Python ≥3.10 | `brew install python@3.12` | `sudo apt update && sudo apt install -y python3 python3-pip python3-venv` |
| Node ≥18 | `brew install node` | `sudo apt install -y nodejs npm` (se vier <18, usar NodeSource: `curl -fsSL https://deb.nodesource.com/setup_20.x \| sudo -E bash - && sudo apt install -y nodejs`) |
| ripgrep | `brew install ripgrep` | `sudo apt install -y ripgrep` |

Notas:
- **Python e Node são obrigatórios.** Se o usuário pular um deles, avise que captura (`/youtube-transcribe`) e a skill `heal` podem não funcionar, mas deixe seguir — o resto do wizard não depende deles.
- **ripgrep é opcional** — se faltar, mencione uma vez que `/life-os:search` cai no fallback nativo (Glob+Grep) e siga sem insistir.
- **Transcrição (opcional):** mencione que, se quiser transcrever vídeos, o backend é `mlx-whisper` em Apple Silicon (`pip install -r .claude/tools/youtube/requirements-apple.txt`) ou `openai-whisper` no resto (`requirements-cpu.txt`). Não instale agora — só informe. Não bloqueia o setup.

Ao final: `✅ Dependências checadas.` (lista o que está OK e o que ficou pendente).

---

# ETAPA 3/10 — Copiar templates de `examples/`

Os arquivos de uso real são gitignored; a fonte versionada vive em `examples/`. Esta etapa copia os templates para os destinos reais.

## 3.1 Mapa de cópias

| Origem | Destino |
|---|---|
| `examples/00-index/PROFILE.md` | `00-index/PROFILE.md` |
| `examples/00-index/INTERESTS.md` | `00-index/INTERESTS.md` |
| `examples/00-index/HABITS.md` | `00-index/HABITS.md` |
| `examples/00-index/WATCHLIST.md` | `00-index/WATCHLIST.md` |
| `examples/03-knowledge/mocs/moc-example.md` | `03-knowledge/mocs/moc-example.md` |
| `examples/03-knowledge/people/example-person.md` | `03-knowledge/people/example-person.md` |

## 3.2 Para cada cópia (idempotente)

1. **Destino não existe** → copiar (`cp`) e reportar `✅ criado: {destino}`.
2. **Destino existe** → **`AskUserQuestion`**: `{destino} já existe. [Manter o atual (skip) / Ver diferença / Sobrescrever com o template]`.
   - "Manter" → ⏭️ skip.
   - "Ver diferença" → rodar `diff` e perguntar de novo.
   - "Sobrescrever" → copiar por cima (avisar que perde edições locais).

Os dois arquivos de `03-knowledge/` (`moc-example.md`, `example-person.md`) são **exemplos de referência** — explique que o usuário pode editá-los ou deletá-los depois; as fichas/MOCs reais costumam ser criados automaticamente por `/life-os:capture`.

Ao final: `✅ Templates copiados ({n} criados, {m} mantidos).`

---

# ETAPAS 4-7 — Preencher os arquivos de `00-index/`

Regras comuns a todas as 4 etapas:

- **Pergunte um placeholder (ou grupo coeso pequeno) por vez** via `AskUserQuestion`. Não despeje 13 perguntas de uma vez.
- Para campos abertos (nome, descrição), use `AskUserQuestion` com opções sugeridas + a opção livre "Outra" (o usuário digita).
- Substitua via **Edit** (nunca Write — preserva o resto do arquivo). Troque cada `{{placeholder}}` pelo valor.
- **Datas (`{{date_created}}`, `{{date_updated}}`)** são preenchidas automaticamente, sem perguntar: compute `date +%Y-%m-%d` via Bash e substitua todas as ocorrências nos 4 arquivos.
- **Idempotência:** antes de perguntar, cheque se o placeholder ainda existe no arquivo. Se já foi preenchido (sem `{{...}}`), pule e ofereça só "quer editar o valor atual?" se o usuário pediu re-run explícito; caso contrário ⏭️ skip.
- Campos opcionais (hobbies, seções inteiras marcadas como opcionais nos comentários `<!-- TODO -->`) → ofereça "Pular esta seção".
- Remova os comentários `<!-- TODO: ... -->` dos arquivos conforme for preenchendo as seções correspondentes (deixa o arquivo final limpo).

## ETAPA 4/10 — PROFILE.md

Placeholders: `{{your_name}}`, `{{your_role}}`, projetos ativos (`{{project_1_*}}`, `{{project_2_*}}`), `{{work_location}}`, `{{your_tools}}`, `{{cognitive_style_note}}`.

Sequência sugerida (uma pergunta por vez):
1. Nome.
2. Papel/profissão.
3. Projetos ativos — pergunte quantos quer listar (0-N). Para cada um: nome, contexto, descrição curta. Mantenha a linha de exemplo `**Life-OS System** (Personal)` (não é placeholder). Se 0 projetos, remova as 2 linhas de placeholder.
4. Onde trabalha (`{{work_location}}` — ex: "Remoto", "Híbrido SP").
5. Ferramentas principais (`{{your_tools}}`).
6. Nota de estilo cognitivo (`{{cognitive_style_note}}` — ex: "Prefiro micro-hábitos a blocos longos"; ofereça esse texto como sugestão default).

## ETAPA 5/10 — INTERESTS.md

Placeholders: tópicos (`{{topic_N}}` + `{{topic_N_why}}`), hobbies (opcional), fontes de notícia, pessoas que admira, empresas que acompanha, nota de foco.

Sequência:
1. Tópicos de interesse — pergunte 1 por vez (mínimo 1, sugira 3). Para cada: o tópico + um "Why" curto (o daily-brief usa o Why pra filtrar). Adicione/remova as seções `### {{topic_N}}` conforme a quantidade real.
2. Hobbies — **opcional**, ofereça pular a seção inteira (e removê-la do arquivo se pular).
3. Fontes de notícia preferidas (`{{source_N}}`) — lista curta.
4. Pessoas que admira/segue (`{{person_N}}`).
5. Empresas/orgs que acompanha (`{{company_N}}`).
6. Nota de foco atual (`{{current_focus_note}}`).

## ETAPA 6/10 — HABITS.md

Diferente das outras: a seção `## Binary Habits` e `## Quantitative Metrics` já vêm com **defaults funcionais** (exercise, meditation, reading, etc.) — **não** são placeholders, deixe-os.

Ações:
1. Substituir as datas do frontmatter (automático).
2. Mostrar a lista de hábitos/métricas default e perguntar via `AskUserQuestion`: `Os hábitos padrão servem? [Manter como está / Quero ajustar agora / Ajusto depois]`.
   - "Manter"/"Ajusto depois" → ⏭️ seguir (o arquivo já funciona).
   - "Ajustar" → guie a edição (adicionar/comentar linhas no formato `id | nome | emoji | categoria | default`). Os placeholders `{{habit_id}}` etc. ficam só na seção "How to Use" como documentação do formato — **não** precisam ser preenchidos; deixe-os como exemplo do formato (são instrução, não dados).

## ETAPA 7/10 — WATCHLIST.md

Placeholders: tópicos (espelham INTERESTS), pessoas/comunidades, fontes por tópico, bucket geral de tech.

Sequência:
1. Sugira **espelhar os tópicos do INTERESTS** (reuse os `{{topic_N}}` já respondidos na etapa 5). Confirme: `Quer usar os mesmos tópicos do INTERESTS? [Sim, espelhar / Definir outros]`.
2. Para cada tópico: 1-2 pessoas/comunidades a seguir + uma linha de fontes.
3. Bucket "General Tech Intelligence" — opcional, ofereça pular.

Ao final das etapas 4-7: rode a verificação de que nenhum placeholder sobrou:

```bash
grep -REn '\{\{[a-z0-9_-]+\}\}' "{root}/00-index/" || echo "SEM PLACEHOLDERS ✅"
```

Se ainda houver `{{...}}` (fora dos exemplos de formato em HABITS "How to Use"), volte e preencha ou confirme com o usuário que é intencional.

---

# ETAPA 8/10 — Subpastas de calendário

O Full Calendar local organiza eventos em subpastas de `04-personal/calendar/` por **natureza** do evento.

1. Cheque o que existe:

```bash
ls -d "{root}"/04-personal/calendar/*/ 2>/dev/null || echo "nenhuma"
```

2. As 3 subpastas sugeridas são `personal/`, `work/`, `family/`. Se faltarem, crie com `.gitkeep`:

```bash
for d in personal work family; do mkdir -p "{root}/04-personal/calendar/$d" && touch "{root}/04-personal/calendar/$d/.gitkeep"; done
```

3. **`AskUserQuestion`**: `As subpastas de calendário padrão (personal / work / family) servem? [Sim, manter / Quero renomear/adicionar]`.
   - "Manter" → ✅ seguir.
   - "Renomear/adicionar" → pergunte os nomes desejados (ex: usar o nome da empresa em vez de `work`), crie as novas com `.gitkeep`. **Se renomear**, anote para a etapa 9 (precisa refletir em `calendar-conventions.md`).

*Idempotência: `mkdir -p` + `touch` não destroem nada existente.*

---

# ETAPA 9/10 — Customização opcional (CLAUDE.md / regras)

**Opcional — skip por padrão.** Só entre aqui se o usuário quiser ajustar nomes/convenções.

`AskUserQuestion`: `Quer customizar convenções agora (ex: refletir os nomes de subpasta de calendário que você escolheu, ajustar o CLAUDE.md)? [Não, usar padrões (recomendado) / Sim, customizar]`.

- "Não" → ⏭️ skip (caso comum).
- "Sim" → guie edits pontuais via **Edit**:
  - Se renomeou subpastas de calendário na etapa 8 → atualizar a tabela de subfolders em `.claude/rules/calendar-conventions.md` para refletir os novos nomes (Edit, preservando o resto).
  - Outros ajustes que o usuário pedir explicitamente em `CLAUDE.md` (ex: descrição do sistema). Não invente mudanças — só o que ele pedir.

---

# ETAPA 10/10 — Teste de sanidade + fechamento

## 10.1 Sanity test

Confirme que o pipeline básico funciona:

1. **Capture de teste:** crie um item de inbox simples (sem depender de rede). Pode ser direto via Write, simulando uma captura de braindump:
   - Compute `date +"%Y-%m-%d %H:%M"`.
   - Crie `01-inbox/braindump-setup-test-{YYYY-MM-DD}.md` com frontmatter mínimo (`type: braindump`, `status: captured`, `created_at`, `tags: ["#inbox", "#setup-test"]`) e um corpo curto tipo "Item de teste criado pelo /life-os:setup. Pode deletar."
   - Verifique que o arquivo existe: `ls "{root}/01-inbox/"`.
2. **Search de teste:** rode `/life-os:search "setup-test"` (ou diretamente o ripgrep/Grep equivalente) e confirme que o item de teste aparece nos resultados.
3. Reporte: `✅ Captura funciona (item criado em 01-inbox/). ✅ Busca funciona (item encontrado).`
4. Pergunte se quer deletar o item de teste (`AskUserQuestion: [Deletar o item de teste / Manter]`).

## 10.2 Marcar onboarding como concluído (idempotência)

Edite `00-index/PROFILE.md`:

```
onboarding_completed: false  →  onboarding_completed: true
```

E atualize `updated_at` para a data de hoje. Isso faz futuras execuções do wizard se reconhecerem como re-run (Etapa 1.3).

## 10.3 Celebração + próximos passos

```
🎉 Setup completo!

Seu Life-OS está pronto. Próximos passos sugeridos:

  🌅  /life-os:start-day      — comece o dia (daily note + calendário)
  📥  /life-os:capture        — capture um link, ideia ou vídeo
  🔎  /life-os:search "termo" — busque nas suas notas

Dica: abra esta pasta no Obsidian para ver o vault renderizado
(Daily Notes, Full Calendar, Dataview já vêm configurados em .obsidian/).

Pode rodar /life-os:setup de novo quando quiser — é seguro, só revisa o que mudou.
```

---

# RESUMO DE IDEMPOTÊNCIA (checklist mental por etapa)

| Etapa | Como detecta estado | O que faz em re-run |
|---|---|---|
| 1 platform | sempre detecta | re-detecta, sem efeito colateral |
| 1.3 re-run | `onboarding_completed` em PROFILE | avisa que é re-run |
| 2 deps | versão instalada | skip silencioso se OK |
| 3 copy | destino existe? | pergunta skip/diff/sobrescrever |
| 4-7 fill | placeholder `{{...}}` ainda presente? | pula campos já preenchidos |
| 8 calendar | subpasta existe? | `mkdir -p` não destrói |
| 9 custom | sempre opcional | skip default |
| 10 sanity | — | re-cria item de teste (idempotente: mesmo nome por dia) |

Rodar o wizard 2x seguidas no mesmo repo **não** duplica arquivos, **não** re-pergunta o que já foi respondido, e a 2ª run termina rápido (a maioria das etapas vira skip).

# REGRAS CRÍTICAS

- **Nunca** rode `brew install` / `apt install` por conta própria — só proponha (Princípio 3).
- **Nunca** sobrescreva arquivo existente sem perguntar (Princípio 2).
- **Nunca** invente dados de PROFILE/INTERESTS — sempre pergunte (Princípio 4).
- **Edit, não Write**, ao tocar arquivos existentes (preserva conteúdo).
- **Windows nativo → rejeitar** e recomendar WSL2 (Etapa 1.1).
- Respeite `LIFE_OS_NONINTERACTIVE` (modo smoke do maintainer).
- Respeite `LIFE_OS_DRY_RUN` — **zero escritas**, só imprime `[dry-run] ...` por ação. Tem precedência sobre `LIFE_OS_NONINTERACTIVE`.
- Sem dados pessoais hardcoded, sem paths absolutos — tudo relativo a `{root}`.
