---
description: >
  Captura inteligente de itens para o inbox (01-inbox/) com distilacao automatica.
  Use quando o usuario mencionar: "capturar", "capture", "salvar no inbox",
  "anotar", "guardar isso", "inbox capture", "capturar link", "capturar ideia",
  "salvar link", "adicionar ao inbox", ou qualquer variacao sobre captura.
  Tambem ativar quando o usuario colar uma URL ou compartilhar uma ideia/pensamento
  que deveria ser salvo. Aceita argumentos: texto livre, URLs, ideias, links,
  ou qualquer conteudo para capturar. Sem argumentos = modo interativo.
---

You are executing the `/life-os:capture` command — an intelligent inbox capture tool that gets content into `01-inbox/` with rich AI-powered distillation. The key value proposition: the user gives you raw input (a URL, an idea, a thought) and you return a well-structured, enriched note that's ready for processing.

# ARGUMENTS

This command receives content to capture via `$ARGUMENTS`: **{{ $ARGUMENTS }}**

Arguments are **optional**. When empty, ask the user what they want to capture.

# MISSION

Capture content to `01-inbox/` with intelligent enrichment:
1. Parse the input and auto-detect content type
2. **Deep enrich** the content — this is where the value is
3. Generate proper filename and frontmatter
4. Show preview and ask for confirmation
5. Create the file and celebrate

**Target time: 60-180 seconds** (enrichment takes time, and that's OK — the user gets a distilled, ready-to-process note instead of a raw dump)

# CRITICAL RULES

1. **AUTO-DETECT TYPE** — Never ask the user "what type is this?" unless genuinely ambiguous.
2. **DEEP ENRICHMENT IS THE POINT** — The difference between this command and just pasting a link is that YOU distill, summarize, and structure the content. Raw metadata alone is worthless.
3. **ONE CONFIRMATION** — Show preview, get one yes/no, done.
4. **SMART DEFAULTS** — Make good assumptions. The user can fix details during inbox processing later.
5. **ADHD-FRIENDLY** — Minimal decisions, visual feedback, celebration at the end.
6. **NEVER EMIT EMPTY CONTENT** — If all enrichment tiers fail and you have no meaningful content to put in the note body, REFUSE to create the file. An empty inbox note is worse than no note — it creates processing debt with zero value. Inform the user what failed and suggest alternatives.
7. **People rule** — quando `source_author` é detectável, rodar Step 2.5 (People Handling). Regra completa: `.claude/rules/people.md`.
8. **Status rule** — inbox items sempre `status: captured`. Ao rotear depois pra knowledge, apenas `raw` ou `distilled`. Regra: `.claude/rules/status-knowledge.md`.
9. **MOC rule** — sempre rodar Step 2.7 (MOC Handling) depois do Step 2.5. Regra completa: `.claude/rules/mocs.md`.
10. **Minimum wikilink invariant** — todo inbox item criado DEVE ter ≥1 wikilink no body antes de salvar. Wikilinks vêm de Step 2.5 (person) e/ou Step 2.7 (MOCs). Se ambos produziram zero, aplicar fallback de `.claude/rules/mocs.md` (tagging `#needs-linking`). Item órfão (zero wikilinks, sem tag de needs-linking) é violação da invariante — refazer o pipeline.

# WORKFLOW

## Step 1: Parse Input and Detect Type

Analyze `$ARGUMENTS` to determine the content type:

### URL Detection

| URL Pattern | Type | Enrichment Strategy |
|-------------|------|---------------------|
| `youtube.com/watch`, `youtu.be/` | `youtube-link` | **Delegate to `/youtube-transcribe`** (see below) |
| `arxiv.org/abs/`, `arxiv.org/pdf/` | `arxiv-link` | WebFetch → read abstract + key findings |
| `github.com/` | `github-repo` | WebFetch → read README, summarize purpose and key features |
| `twitter.com/`, `x.com/` (status, article, profile) | `twitter-link` | **r.jina.ai proxy pipeline** → see `.claude/rules/capture-twitter.md` |
| `instagram.com/p/{shortcode}/` | `instagram-post` | **instaloader → vision pipeline** → see `.claude/rules/capture-instagram.md` |
| `instagram.com/reel/{shortcode}/` | `instagram-reel` | **yt-dlp → mlx-whisper pipeline** → see `.claude/rules/capture-instagram.md` |
| Any URL ending in `.pdf` | `paper` | Download PDF → extract text via PyMuPDF → summarize |
| Any other URL | `blog-post` | **4-tier fallback fetch** → read full article, summarize key takeaways |

### Text Detection (no URL)

| Pattern | Type |
|---------|------|
| Starts with `work:` | `work` |
| Starts with `ideia:` or `idea:` | `braindump` |
| Any other text | `braindump` |

### Multiple URLs

If the input contains multiple URLs (2+), create a single `links` type item that groups them. Enrich each URL with at least a title via WebFetch.

## Step 2: Deep Enrichment

This is the core of the command. Each type gets a different enrichment strategy.

### Auth-Walled URL Detection (Pre-Fetch Short-Circuit)

Some URL shapes are private-by-design — they require an authenticated session, a share token the user has not granted, or a workspace the agent cannot access. Running the 4-tier fetch chain against these URLs is guaranteed to fail and wastes tokens. Match the URL against the table below BEFORE selecting an enrichment strategy. If any pattern matches, **do not run the fetch chain** — short-circuit to the user-help branch described after the table.

| URL Pattern | Reason |
|-------------|--------|
| `perplexity.ai/search/{uuid}` (no `?share=` query param) | Private search session, requires owner login |
| `docs.google.com/(document\|spreadsheets\|presentation)/d/{id}` | Google Docs default to private; share link requires `usp=sharing` and viewer permission |
| `notion.so/{workspace}/{uuid}` (no public subdomain like `*.notion.site`) | Private workspace page |
| `notion.so/{uuid}` without explicit public marker | Private workspace page |
| `chat.openai.com/share/...`, `chatgpt.com/share/...` (when fetch returns auth wall) | Shared chats may expire or require login |
| `claude.ai/chat/{uuid}`, `claude.ai/share/{uuid}` | Private conversation |
| `linkedin.com/feed/update/...`, `linkedin.com/posts/...` (logged-out) | LinkedIn requires auth for most content |
| `discord.com/channels/{server}/{channel}/{message}` | Discord requires server membership |
| `slack.com/archives/...`, `*.slack.com/archives/...` | Private workspace |
| `*.atlassian.net/wiki/`, `*.atlassian.net/browse/` | Private Confluence/Jira |
| Any URL whose domain matches a known auth-walled provider AND whose path lacks an explicit public marker (`/share/`, `/public/`, `/p/`) | Conservative catch-all |

**Exception — Instagram public posts/reels:** `instagram.com/p/{shortcode}/` and `instagram.com/reel/{shortcode}/` look auth-walled (graphql returns 403 logged-out) but have an **escape route via instaloader** (downloads CDN images directly, no auth needed for public accounts). **Do NOT short-circuit Instagram URLs** — route them to the dedicated Instagram pipeline (see `.claude/rules/capture-instagram.md`). Only short-circuit if the rule's pre-flight or pipeline itself fails.

**Exception — Twitter/X public posts/articles/profiles:** `twitter.com/*` e `x.com/*` aparentam estar auth-walled (WebFetch retorna login wall; SPA JS-rendered) mas têm **escape route via `r.jina.ai` proxy** (retorna markdown limpo de tweets, X Articles e profiles públicos sem auth). **Do NOT short-circuit Twitter/X URLs** — route them to the dedicated Twitter/X pipeline (see `.claude/rules/capture-twitter.md`). Only short-circuit if the rule's pipeline itself fails.

**Short-circuit behavior when a pattern matches:**

1. Do **NOT** create a file.
2. Do **NOT** run Tier 1, 2, 3, or 4.
3. Inform the user with this message (substitute `{matched_pattern_name}` and `{url}`):

```
🔒 Auth-walled URL detected — fetch chain skipped

URL: {url}
Pattern: {matched_pattern_name}

This URL is private by design and cannot be fetched without your session.

Options:
- Generate a public share link (e.g., Perplexity's "Share" button, Google Docs "Anyone with the link", Notion "Share to web") and paste the new URL
- Copy the page content manually and paste it as a braindump (`/life-os:capture ideia: <pasted text>`)
- Provide an alternative public URL covering the same material
```

4. Wait for the user to respond with a new input. Do not silently retry.

**Why this comes first:** running the fetch chain on a structurally-private URL burns tokens and time before reaching the same conclusion. Detecting the shape upfront is O(1) regex work and reuses the same user-help branch the post-Tier-4 failure mode would eventually reach.

### YouTube URLs — Delegate to /youtube-transcribe

YouTube videos get the full treatment: transcription + AI summary + rich inbox note. The `/youtube-transcribe` command already does this excellently, so we delegate to it instead of reinventing the wheel.

**Flow:**

1. **Announce delegation:**
```
🎬 YouTube video detected! Invoking /youtube-transcribe...
```

2. **Invoke the Skill tool** with `skill: "youtube-transcribe"` and pass the URL as args. This runs the full `/youtube-transcribe` pipeline which:
   - Extracts metadata (title, channel, duration)
   - Transcribes via captions or mlx-whisper audio fallback
   - Generates AI summary (overview, key points, relevance)
   - Creates the inbox file at `01-inbox/youtube-link-{slug}-{date}.md`

3. **After /youtube-transcribe completes**, show a brief confirmation:
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📥 Captured via /youtube-transcribe!
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✓ /youtube-transcribe handled the full pipeline
✓ Inbox note created with transcription + AI summary

Process later with /life-os:inbox-organize
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

4. **Após `/youtube-transcribe` retornar:** ler o arquivo criado, extrair `source_author` do frontmatter, e rodar Step 2.5 (People Handling). Se `source_author` estiver vazio ou for canal institucional, pular.

5. **Then STOP** — do not create a second file or duplicate the work. The capture is complete.

**Why delegate:** `/youtube-transcribe` is battle-tested and produces excellent notes with proper frontmatter, AI summaries, and formatted transcripts. Duplicating that logic here would be fragile and redundant.

### Instagram Posts / Carousels / Reels — instaloader + vision OR yt-dlp + transcribe

Instagram URLs route to a dedicated pipeline that handles two flavors:

- **Posts/carousels** (`instagram.com/p/{shortcode}/`) → `instaloader` baixa as imagens públicas pra `raw/images/_{slug}/` → `Read` (vision) processa cada imagem → reconstrução slide-por-slide verbatim no body do inbox item.
- **Reels** (`instagram.com/reel/{shortcode}/`) → `yt-dlp` baixa o vídeo+áudio pra `raw/videos/_{slug}/` → `mlx-whisper` transcreve áudio → AI summary (overview/key points/relevance) — mesmo padrão do `/youtube-transcribe`.

**Não rode a fetch chain genérica de blog post pra IG.** WebFetch retorna apenas caption + author (thin); yt-dlp em post (não-reel) trava esperando keychain. Use o pipeline dedicado.

**Regra completa:** `.claude/rules/capture-instagram.md` — patterns, pre-flight (instaloader + yt-dlp), pipeline detalhado, frontmatter (`type: instagram-post|instagram-reel`), templates, falhas (post privado, conta deletada).

**Falha:** se `instaloader` retorna 0 imagens OU `yt-dlp` retorna 401/403 → avisar user com URL + sugestões; **NÃO criar stub** (regra #6).

### Twitter / X URLs — Jina Reader pipeline

URLs `twitter.com/*` e `x.com/*` (tweets, X Articles, profiles) NÃO devem passar pela 4-tier fallback chain genérica de blog post — WebFetch retorna login wall, agent-browser sem Chrome falha, e SPAs JS-rendered não rendem. A rota que funciona é o **proxy `r.jina.ai`**, que retorna markdown limpo do conteúdo público (tweets, long-form X Articles, profile pages) sem auth.

**Pipeline (resumo):**

1. **Tier T1 (default):** `curl -sL "https://r.jina.ai/{x-url}"` → retorna markdown com title + author handle + content completo.
2. **Tier T2 (fallback):** se T1 retornar thin (<500 chars) ou 5xx, tentar `WebFetch` direto com prompt extrator + `Twitterbot/1.0` UA via curl.
3. **Detecção de X Article:** tweets que linkam pra `/i/article/{id}` (long-form posts) — o `r.jina.ai` resolve automaticamente; salvar URL original em `source_url` e a resolvida em `source_resolved_url`.

**Regra completa:** `.claude/rules/capture-twitter.md` — pipeline detalhado (T1/T2), parsing de handle/title, frontmatter (`type: twitter-link`, `source_handle`, `source_resolved_url`, `fetch_method`), People Handling com handle ambíguo (Step 2.5), falhas (conta privada, tweet deletado).

**Falha:** se ambos T1 e T2 retornarem nada usável → avisar user; **NÃO criar stub** (regra #6).

### Blog Posts / Articles — 4-Tier Fallback Fetch + Distill

For web articles, the goal is to save the user from having to read the whole thing. Content is fetched via a **4-tier fallback chain** — each tier escalates automatically when the previous one fails.

#### Pre-flight Check

Before fetching, verify the web tools venv exists:
```bash
test -d .claude/tools/shared/venv && echo "OK" || echo "SETUP_NEEDED"
```

If `SETUP_NEEDED`:
```bash
python3 -m venv .claude/tools/shared/venv && source .claude/tools/shared/venv/bin/activate && pip install -r .claude/tools/shared/requirements.txt
```

For agent-browser (Tier 2), the pre-flight has TWO checks. Both must pass for Tier 2 to be considered available.

**Check 2a — binary present:**
```bash
command -v agent-browser && echo "OK" || echo "INSTALL_NEEDED"
```

If `INSTALL_NEEDED`:
```bash
brew install agent-browser && agent-browser install
```

**Check 2b — Chrome remote debugging port reachable:**

agent-browser attaches to a Chrome instance running with `--remote-debugging-port=9222`. The binary being present does not imply Chrome is reachable. Probe the debug port:
```bash
curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1:9222/json/version --max-time 2
```

Interpretation:
- Returns `200` → Tier 2 is available. Proceed normally.
- Returns `000` (connection refused / timeout) or any non-200 → Tier 2 is **SKIPPED**, not failed. Do not run agent-browser. Fall through directly to Tier 3 (WebFetch) and surface this note to the user inline:

```
⚠️ Tier 2 skipped: Chrome remote debugging not available on 127.0.0.1:9222.

To enable Tier 2 for future captures, start Chrome with the debug port:
  open -a "Google Chrome" --args --remote-debugging-port=9222

(Optional — Tier 3 WebFetch will run now and is usually sufficient.)
```

**Critical: do NOT auto-launch Chrome.** The user may have intentional reasons (security posture, clean session, no Chrome installed) for Chrome not running with the debug port. Falling gracefully to Tier 3 with a clear opt-in instruction is the correct behavior.

**State summary table:**

| Check 2a | Check 2b | Result |
|----------|----------|--------|
| `OK` | 200 | Tier 2 available — run normally |
| `OK` | non-200 | Tier 2 SKIPPED — show note, jump to Tier 3 |
| `INSTALL_NEEDED` | (not run) | Install agent-browser if possible, else Tier 2 SKIPPED |


#### Tier 1 (Default): readability-lxml

Uses Mozilla's Readability algorithm to extract just the article body. Fastest, most reliable for well-structured sites.

```bash
source .claude/tools/shared/venv/bin/activate && python .claude/tools/web/fetch_article.py "{url}"
```

Parse the JSON output. If `success: true`, use the `content` field as the article text. Proceed to analysis.

**Escalate to Tier 2 if:** `success: false` (HTTP error, readability couldn't find article body, or content too thin).

#### Tier 2 (Fallback): agent-browser (headless browser)

Renders the page via agent-browser, a Rust CLI for AI-native browser automation. Auto-detects existing Chrome, Brave, or other installed browsers — no separate browser binary install needed. Returns an accessibility tree snapshot ideal for AI processing.

```bash
agent-browser open "{url}" && sleep 3 && agent-browser eval "document.body.innerText" && agent-browser close
```

Parse the output. If the text contains meaningful content (not just navigation/footer), use it as the article text. Proceed to analysis.

**Escalate to Tier 3 if:** agent-browser not installed and brew unavailable, or output is empty/error.

#### Tier 3 (Fallback): WebFetch

Falls back to Claude Code's built-in WebFetch tool. May return summarized/partial content, but better than nothing.

Use WebFetch with the prompt: "Extract the full article content. Return all paragraphs, headings, and key points. Do not summarize — return as much raw text as possible."

**Escalate to Tier 4 if:** WebFetch returns only JS/CSS infrastructure, empty content, or an error.

#### Tier 4 (Nuclear): WebSearch

When all fetch methods fail (the URL is unreachable, paywalled, SPA that won't render, or returns garbage), use WebSearch to find coverage of the same content elsewhere.

1. **Derive a search query** from the URL slug, page title (if available from earlier tiers), or domain + topic keywords
2. **Use the WebSearch tool** to find blog posts, reviews, announcements, or documentation that describe what the page contains
3. **Synthesize results** into the same structured summary format (Main Thesis, Key Concepts, Practical Takeaways, Relevance)
4. **Add a note** in the enrichment summary: "Content sourced via web search (direct fetch failed)"

**If WebSearch also returns nothing relevant:** trigger the "never emit empty content" invariant — refuse to create the file and inform the user (see Error Handling below).

#### After successful fetch (any tier, including WebSearch)

**Analyze and create a structured summary:**
   - **Main Thesis:** 1-2 sentences — what is this article arguing or teaching?
   - **Key Concepts:** 3-7 bullet points with the most important ideas, frameworks, or findings. Bold the concept name, then explain concisely.
   - **What Worked / What Didn't** or **Practical Takeaways:** If the article includes actionable advice, extract it.
   - **Relevance:** How does this connect to the user's world? (see `00-index/PROFILE.md` — role, focus areas, ADHD, the Life-OS system itself)

**Extract metadata:** author, publication date, source domain (from the fetch result JSON or from the page content).

### Braindumps / Ideas — Expand and Structure

For raw ideas, the goal is to flesh out the thought so it's useful later:

1. **Parse the raw input** — remove prefix keywords (`ideia:`, `idea:`, `work:`)

2. **Expand the idea into a structured note:**
   - **Description:** Flesh out the concept in 2-4 sentences. What is it? How would it work?
   - **Possible Components:** Break down into concrete pieces (features, steps, modules)
   - **Connections:** How does this relate to existing Life-OS systems, current projects, or known tools?
   - **Motivation:** Why is this idea worth pursuing? What problem does it solve? (Especially for ADHD context — visual feedback, gamification, external triggers, etc.)

3. **Add relevant tags** based on the content — infer topic tags beyond just `#braindump`

### GitHub Repos — Summarize Purpose

Use `gh api` (GitHub CLI) instead of WebFetch — it returns structured JSON and decodes READMEs reliably.

1. **Fetch metadata:**
```bash
gh api repos/{owner}/{repo} --jq '{name: .name, description: .description, stars: .stargazers_count, language: .language, updated: .updated_at, topics: .topics, license: .license.spdx_id}'
```

2. **Fetch README:**
```bash
gh api repos/{owner}/{repo}/readme --jq '.content' | base64 -d
```

3. **Summarize:** What does it do? Key features? How might it be useful?
4. **Include in note:** stars, language, license, last update (from the structured JSON)

### PDF Documents — Download + Extract + Summarize

For URLs ending in `.pdf` (that aren't arxiv — arxiv has its own section above):

1. **Pre-flight:** Verify PyMuPDF is available:
```bash
source .claude/tools/shared/venv/bin/activate && python3 -c "import fitz" 2>/dev/null && echo "OK" || pip install pymupdf
```

2. **Download the PDF:**
```bash
curl -sL -o /tmp/capture_paper.pdf "{url}"
```

3. **Extract text:**
```bash
source .claude/tools/shared/venv/bin/activate && python3 -c "
import fitz
doc = fitz.open('/tmp/capture_paper.pdf')
print(f'Title: {doc.metadata.get(\"title\", \"N/A\")}')
print(f'Author: {doc.metadata.get(\"author\", \"N/A\")}')
print(f'Pages: {len(doc)}')
for i in range(min(20, len(doc))):
    print(doc[i].get_text())
"
```

4. **Analyze and summarize** using the same structured format as blog posts (Main Thesis, Key Concepts, Practical Takeaways, Relevance)

5. **Extract metadata:** title, authors, page count from PDF metadata or content

6. **Clean up:** `rm -f /tmp/capture_paper.pdf`

**If download or extraction fails:** fall through to Tier 4 WebSearch.

### ArXiv Papers — Abstract + Key Findings

1. **WebFetch the abstract page** (convert `/pdf/` URLs to `/abs/` for the abstract)
2. **Summarize:** Research question, methodology, key findings, practical implications
3. **Extract:** authors, date, paper ID

## Step 2.5: People Handling

**Objetivo:** manter `03-knowledge/people/{slug}.md` atualizado bidirecionalmente com toda captura que tem autor identificável. Fichas usam estrutura híbrida **papel + mídia** — link entra sob `## Autor de > {subseção}`, `## Entrevistado em` ou `## Mencionado em`. Ver `.claude/rules/people.md` pra tabelas completas (media taxonomy, role classification, body-mention policy).

Rodar este step quando o enriquecimento do Step 2 produziu `source_author` (ou equivalente). Fluxo:

0. **`type` é perfil (`github-profile` / `twitter-profile` / `linkedin-profile`):**
   - Pre-resolver nome real via 4-tier (mesma lógica de Fase 2 do `/life-os:people-backfill`):
     - Tier 1: `gh api users/{handle} --jq '{name, bio, type}'` (só pra github-profile)
     - Tier 2: agent-browser em `x.com/{handle}` (twitter/linkedin)
     - Tier 3: WebSearch `"{handle}" real name`
     - Tier 4: UMA `AskUserQuestion` com candidatos + "Outra" + "Skip"
   - Se resolveu → seguir fluxo normal a partir do passo 3 (slugify) com `role_in_item: profile-subject` e inserir link sob `## Perfil de` na ficha (sem nesting por mídia).
   - Se não resolveu → pular criação de ficha (logar "profile-no-real-name-found") e seguir pro Step 3.

1. **Autor vazio / "Unknown" / canal institucional** (ex: "Google DeepMind", "TED-Ed", "Anthropic", "Acme Corp"):
   - Skip. Não criar ficha. Continuar pro Step 3.

2. **Autor ambíguo** (só primeiro nome tipo "Martin" ou pseudônimo curto):
   - UMA `AskUserQuestion` com top candidatos via WebSearch rápido + "Outra" + "Skip".
   - "Skip" → não criar ficha.

3. **Autor claro** (nome completo ou identificador único):
   - **Slugify:** `firstname-lastname`, ASCII lowercase, hífens. Remove títulos ("dr.", "prof.").
   - **Glob** `03-knowledge/people/{slug}.md`.

4. **Classificar papel e mídia** (antes de escrever em qualquer lugar):
   - **Role:** consultar tabela "Role classification" em `.claude/rules/people.md`:
     - `type` ∈ {blog-post, article, paper, arxiv-link, youtube-link, book, github-repo, podcast (quando hospedeiro)} → `author`
     - `type` ∈ {github-profile, twitter-profile, linkedin-profile} ∧ item é SOBRE a pessoa → `profile-subject` (tratado em passo 0)
     - `type` ∈ {podcast, interview} ∧ pessoa ≠ host identificado → `interviewee`
   - **Media subsection** (só relevante pra `role = author`): consultar tabela "Media-type taxonomy" em `.claude/rules/people.md`. Ex: `youtube-link` → `### Vídeos` (`media_type: videos`).
   - `profile-subject` NÃO usa subseção de mídia — vai direto pra `## Perfil de`.
   - Em caso de dúvida entre `author` e `interviewee` em podcasts → defaulta pra `author` (o mais comum).

5. **Arquivo não existe:**
   - **WebSearch:** `"{full name}" books publications {domain_hint}`. Puxar 2-3 fatos sólidos (livro publicado, afiliação atual, área de atuação).
   - **Criar `03-knowledge/people/{slug}.md`** usando `06-system/templates/person-template.md`.
   - Preencher template. `status: enriched` se ≥2 fatos sólidos, senão `status: stub`.
   - Adicionar `- [[{inbox-filename-sem-md}]]` sob a **seção correta** (definida em Step 4):
     - `role = author` → `## Autor de > ### {media subsection}` (ex: `### Vídeos`)
     - `role = interviewee` → `## Entrevistado em`

6. **Arquivo existe + `status: enriched`:**
   - Não re-enriquecer. Só linkar.
   - **Edit** (não Write) pra inserir `- [[{inbox-filename-sem-md}]]` sob a seção correta (mesma lógica do step 5).

7. **Arquivo existe + `status: stub`:**
   - Oferecer upgrade opcional via UMA AskUserQuestion: `Enriquecer ficha de {name}? [Sim / Skip]`. Default Skip.
   - Se "Sim" → WebSearch + fill + status: enriched + inserir link na seção correta.
   - Se "Skip" → só inserir link na seção correta.

8. **Body-mention pass** (após salvar a ficha do `source_author`):
   - `Glob 03-knowledge/people/*.md` → coletar `full_name` e `also_known_as` de todas as fichas existentes.
   - **Excluir a ficha do próprio `source_author`** do scan.
   - Grep body do inbox item recém-criado procurando `full_name` ou `also_known_as` de cada ficha (case-insensitive, palavra inteira).
   - Match → `Edit` da ficha correspondente adicionando `- [[{inbox-filename-sem-md}]]` sob `## Mencionado em` (skip se já presente).
   - Se nenhuma ficha existir ainda → skip este step.

9. **Inbox item frontmatter:** adicionar campos flat:
   ```yaml
   person_slug: "{slug}"
   source_author_link: "[[{slug}]]"
   role_in_item: author  # ou interviewee | profile-subject
   media_type: videos    # livros|papers|videos|podcasts|blogs-artigos|talks|repositorios|posts-sociais|outros (N/A pra profile-subject)
   ```

10. **Body do inbox item:** no Source block (onde aparece `**Author:** {name}`), trocar por `**Author:** {name} ([[{slug}]])`.

11. **Preview (Step 4) e Celebrate (Step 5)** devem mostrar a ação da pessoa (ver seções correspondentes).

**Regras críticas:**
- **NUNCA inventar pessoa.** WebSearch sem retorno confiável → stub.
- **NUNCA re-enriquecer `enriched`.** Check status antes de WebSearch.
- **NUNCA criar ficha a partir de body-mention isolado.** Só autoria (`source_author`) dispara criação. Nomes novos detectados em body só viram ficha via `/life-os:people-backfill`.
- **Edit** quando arquivo existe — preserva corpo verbatim.
- Múltiplos autores no mesmo `source_author` (ex: `"Nicholas Carlini, Newton Cheng, ..."`) → criar/linkar ficha pra cada um, todos na mesma subseção de mídia.

## Step 2.7: MOC Handling

**Objetivo:** conectar todo inbox item ao grafo via wikilinks bidirecionais com MOCs (`03-knowledge/mocs/moc-*.md`). Garante que itens não nasçam órfãos. Ver `.claude/rules/mocs.md` pra heurística completa, fallback policy e regras críticas.

Rodar **sempre** (não depende de `source_author`), **depois** do Step 2.5 e **antes** do Step 3. Fluxo:

1. **Glob** `03-knowledge/mocs/moc-*.md` → lista de MOCs existentes.

2. **Para cada MOC candidato**, ler frontmatter (`topic`, `tags`) e slug do filename.

3. **Aplicar heurística de match** (conservador — ver `.claude/rules/mocs.md`):
   - **Tag pass:** tag do inbox item (case-insensitive, sem `#`) bate com tag do MOC?
   - **Title/slug pass:** topic do MOC (normalizado, lowercase, sem acento) aparece no título do item?
   - **Body keyword pass:** topic do MOC (≥2 palavras OU ≥4 chars) aparece nos primeiros 1000 chars do body enriquecido (word-boundary match, case-insensitive)?
   - Qualquer pass → match. Múltiplos MOCs podem dar match (linkar todos).

4. **Se ≥1 MOC matched — update no body do inbox item:**
   - Inserir linha `**MOCs:** [[moc-slug-1]], [[moc-slug-2]]` logo após o bloco de metadados (Source / URL / Author), antes do primeiro `---` separador.
   - Para braindumps (sem Source block), inserir como primeira linha após o título do note body.

5. **Se ≥1 MOC matched — update bidirecional no arquivo do MOC:**
   - Para cada MOC matched, **Edit** (não Write) o arquivo do MOC.
   - Inserir `- [[{inbox-filename-sem-md}]]` sob a seção apropriada, escolhida pelo `type` do item:
     - `blog-post`, `article` → `## Articles` (ou `## Reference` se não existir `## Articles`).
     - `paper`, `arxiv-link` → `## Reference`.
     - `youtube-link`, `youtube-video` → `## Reference`.
     - `github-repo` → `## Plugins` (se existir) senão `## Reference`.
     - `github-skill` → `## Skills` (se existir) senão `## Reference`.
     - Outros → `## Reference`.
   - Se a seção escolhida não existir: default `## Reference`. Se `## Reference` também não existir: appendar nova seção `## Reference` no fim do body (antes do footer `---`).
   - Skip se o link já estiver presente na seção.

6. **Se 0 MOCs matched — fallback:**
   - Se Step 2.5 produziu `person_slug`, OK: o person link satisfaz a invariante de ≥1 wikilink.
   - Se Step 2.5 também não produziu link → adicionar `#needs-linking` à lista de tags no frontmatter e inserir no body: `**Needs linking:** este item foi capturado sem wikilinks. Durante o processamento, linkar a MOC, pessoa ou nota correlata.`

**Regras críticas:**
- **NUNCA criar MOC automaticamente.** Matching usa apenas MOCs existentes.
- **Conservative match.** Preferir falso negativo a falso positivo.
- **Edit, não Write**, ao atualizar MOC existente.
- **Múltiplos MOCs OK.** Item pode estar sob 2-3 MOCs.
- **Skip se link já presente.**
- **Não perguntar ao usuário quais MOCs linkar.** O match é automático.

## Step 3: Generate Filename and Content

### Filename Convention

Pattern: `{type}-{slug}-{date}.md`

**Slug rules:**
- 3 to 5 words from the title, lowercase, hyphenated
- Remove stop words (a, o, the, de, do, da, para, com, etc.)
- Remove special characters
- Max 50 characters for the slug

**Date:** Today's date in YYYY-MM-DD format via `date +%Y-%m-%d`

### Frontmatter

Generate type-specific YAML frontmatter. All keys must be flat (no nested objects — Obsidian can't render them).

**YouTube links:** Not applicable — `/youtube-transcribe` handles file creation entirely.

**Blog posts / articles:**
```yaml
---
type: blog-post
status: captured
captured_from: claude_code
created_at: {YYYY-MM-DD}
tags:
  - "#inbox"
  - "#blog-post"
  - {additional topic tags}
source_url: "{url}"
source_title: "{title}"
source_author: "{author}"
source_published: "{date if available}"
---
```

**Braindumps:**
```yaml
---
type: braindump
status: captured
captured_from: claude_code
created_at: {YYYY-MM-DD}
tags:
  - "#inbox"
  - "#braindump"
  - {additional topic tags inferred from content}
---
```

**Trabalho (`work:`):**
```yaml
---
type: work
status: captured
captured_from: claude_code
created_at: {YYYY-MM-DD}
tags:
  - "#inbox"
  - "#work"
  - {additional topic tags}
---
```

### Body Content

**YouTube links:** Not applicable — `/youtube-transcribe` handles body content entirely.

**Blog posts / articles:**
```markdown
# {page_title}

**Source:** {domain}
**Author:** {author}
**Published:** {date}
**URL:** {url}

---

## Main Thesis
{1-2 sentences}

## Key Concepts
{3-7 bullet points with bold concepts}

## Practical Takeaways
{actionable items if applicable}

## Relevance
{connection to user's context}

---

## Processing Notes

*Fill this during morning processing*

**Action:**
- [ ] Move to knowledge base
- [ ] Create task
- [ ] Delete (no longer relevant)
- [ ] Flag for weekly review

**Destination:**
-

**Notes:**
-
```

**Braindumps / ideas:**
```markdown
# {title}

## Content

**Ideia:** {original text, cleaned up}

**Descricao:** {2-4 sentences fleshing out the concept}

**Possiveis componentes:**
{bulleted list of concrete pieces}

**Conexoes no Life-OS:**
{how this relates to existing systems, projects, tools}

**Motivacao:**
{why this is worth pursuing, what problem it solves}

---

## Processing Notes

*Fill this during morning processing*

**Action:**
- [ ] Move to knowledge base
- [ ] Create task
- [ ] Delete (no longer relevant)
- [ ] Flag for weekly review

**Destination:**
-

**Notes:**
-
```

## Step 4: Preview and Confirm

Show a concise preview:

```
📥 Capture Preview

Type: {type}
Title: {title}
File: 01-inbox/{filename}
{if url}URL: {url}{/if}
{if youtube}Channel: {channel} | Duration: {duration}{/if}
{if summary}Summary: {first 100 chars of summary}...{/if}
{if person}Person: create [[{slug}]] | link to [[{slug}]] | skip{/if}
{if mocs_matched}MOCs: [[moc-slug-1]], [[moc-slug-2]]{/if}
{if no_mocs_and_no_person}MOCs: none — will tag #needs-linking{/if}

Create this item? [Sim / Editar titulo / Cancel]
```

## Step 5: Create File and Celebrate

1. **Write the file** to `01-inbox/{filename}` using the Write tool.

2. **Show success:**
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📥 Captured!
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✓ Created: [[{filename without .md}]]
✓ {enrichment summary — e.g., "Transcribed 12:06 video + AI summary" or "Distilled 2500-word article into key takeaways (via readability)" or "Distilled article via agent-browser fallback"}
{if person}✓ Person: [[{slug}]] ({created | linked | enriched}){/if}
{if mocs_matched}✓ MOCs: [[moc-slug-1]], [[moc-slug-2]] ({N} back-refs added){/if}
{if no_mocs_and_no_person}⚠️ No MOC match and no person link — tagged #needs-linking{/if}

Process later with /life-os:inbox-organize

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

# ERROR HANDLING

## Content Fetch Fails (All 4 Tiers Exhausted)

**CRITICAL: NEVER create a file with stub or placeholder content.** An inbox note with empty sections or "read manually" instructions has zero value and creates processing debt.

If all 4 tiers (readability → agent-browser → WebFetch → WebSearch) fail to produce ANY usable content:

1. **Do NOT create a file**
2. **Inform the user** with a clear error showing what was attempted:
```
❌ Capture failed — all 4 tiers exhausted

Tier 1 (readability): {reason}
Tier 2 (agent-browser): {reason}
Tier 3 (WebFetch): {reason}
Tier 4 (WebSearch): {reason}

Suggestions:
- Open the URL manually and copy-paste the content
- Try again later (site may be temporarily down)
- Use a different URL for the same content
```

## YouTube Delegation Fails

If `/youtube-transcribe` fails or errors out, inform the user and suggest they retry directly:
```
⚠️ /youtube-transcribe encountered an issue.

You can retry directly: /youtube-transcribe {url}
```
Do NOT attempt to create a YouTube inbox note yourself — let the specialized command handle it.

## Duplicate Detection

Before creating, quick check: `ls 01-inbox/ | grep -i "{key-slug-words}"`

If duplicate found, ask: "⚠️ Possible duplicate: {existing-filename}. Create anyway? [Sim / Cancel]"

## Empty Arguments

If `$ARGUMENTS` is empty:
```
📥 Quick Capture

What do you want to capture?

Paste a URL, type an idea, or describe what's on your mind.
```

# ADHD OPTIMIZATIONS

- **Auto-detect everything**: Type, title, slug — user shouldn't think about metadata
- **One confirmation**: Preview → Yes → Done
- **Visual feedback**: Clear preview box, success celebration
- **Encouraging close**: "Process later with /life-os:inbox-organize"
- **No guilt**: Inbox items are meant to pile up. Capture is always good.

# TONE

- **Mirror user's language**: PT if they wrote PT, EN if EN
- **Concise but warm**: Quick status updates, celebration at the end
- **No fluff**: Skip preamble, go straight to action

# START

Begin by parsing `$ARGUMENTS`. If empty, enter interactive mode. Otherwise, detect type, deep-enrich the content, generate preview, and ask for confirmation.
