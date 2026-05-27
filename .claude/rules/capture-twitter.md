# Capture — Twitter / X

Last updated: 2026-05-26

Pipeline dedicado para capturar **tweets**, **X Articles** (long-form posts) e **profiles** públicos de `twitter.com/*` e `x.com/*` via `/life-os:capture`. URLs Twitter/X passam por essa rota em vez da 4-tier fallback chain genérica de blog post (que falha — WebFetch retorna login wall thin, agent-browser sem Chrome falha, SPA JS-rendered não renderiza).

## Patterns reconhecidos

| Pattern | Subtype | Conteúdo esperado |
|---|---|---|
| `(twitter\|x).com/{handle}/status/{id}` | tweet ou X Article | Tweet curto OU artigo long-form (X redireciona automaticamente para `/i/article/{aid}` quando o status é cover de artigo) |
| `(twitter\|x).com/i/article/{id}` | X Article direto | Long-form post |
| `(twitter\|x).com/{handle}` (sem `/status/`) | profile | Bio + pinned + posts recentes |

Query params (`?s=46`, `?t=...`) são ignorados — apenas `{handle}/status/{id}` ou `{handle}` importam.

## A técnica: `r.jina.ai` proxy

[Jina Reader](https://r.jina.ai) é um proxy público que renderiza JS, extrai o conteúdo principal e retorna markdown limpo. Funciona surpreendentemente bem em SPAs auth-walled como X/Twitter — retorna title + handle + content completo de tweets e X Articles públicos sem auth.

Formato de chamada: `https://r.jina.ai/{full-encoded-url}`.

## Pipeline

### Tier T1 (default): r.jina.ai

```bash
curl -sL --max-time 15 "https://r.jina.ai/{x-url}" -o /tmp/capture_twitter.txt -w "HTTP: %{http_code}\nSize: %{size_download}\n"
```

**Output esperado** (formato markdown do Jina):

```
Title: Rahul on X: "How to Build a Software Factory..." / X

URL Source: https://x.com/sairahul1/status/2058832033628241931

Published Time: Tue, 26 May 2026 08:04:14 GMT

Markdown Content:
{tweet ou X Article content completo, com imagens referenciadas via markdown}
```

**Parsing:**

- `Title:` → extrai `{display_name}` (antes de "on X:") e `{tweet_title}` (entre aspas, primeiro chunk do tweet ou título do article)
- `URL Source:` → URL canônica (X às vezes resolve pra `/i/article/...`)
- `Published Time:` → `source_published` no frontmatter
- `Markdown Content:` → body completo (preservar verbatim)
- Handle (`@xxx`) é extraído do `URL Source` (segmento entre `.com/` e `/status/`)

**Escalate to T2 if:**
- HTTP code != 200
- `Size` < 500 bytes
- Body contém apenas "Sign in" / "Log in" / "JavaScript is required"
- Markdown Content vazio ou só URLs sem texto

### Tier T2 (fallback): WebFetch + Twitterbot UA

Se T1 falhou:

```bash
curl -sL --max-time 10 "{x-url}" -A "Twitterbot/1.0" -o /tmp/capture_twitter_bot.html -w "HTTP: %{http_code}\nSize: %{size_download}\n"
```

Extrair via grep das og: meta tags:

```bash
grep -oE '<meta[^>]+(og:title|og:description|twitter:title|twitter:description)[^>]+>' /tmp/capture_twitter_bot.html
```

Se mesmo isso retornar nada utilizável, tentar **WebFetch tool** direto com prompt:
> "Extract: tweet author (display name + @handle), tweet text verbatim, published date if visible, thread continuation if present. Return as structured fields."

### Tier T3 (último recurso): WebSearch

Se T1 e T2 falharem completamente:

1. Derivar query da URL: `"{handle}" {title-keywords} site:x.com OR site:twitter.com`
2. Use WebSearch tool
3. Se algum link de coverage retornar coverage (terceiros que citaram o tweet), usar como base + anotar `fetch_method: "websearch-fallback"` + adicionar `#needs-original` às tags

### Falha total

Se T1+T2+T3 não produzirem nada usável → **NÃO criar stub** (regra crítica #6 do capture). Avisar user:

```
❌ Twitter/X capture falhou

URL: {url}

Tentativas:
- r.jina.ai (T1): {HTTP code / "thin content" / etc}
- Twitterbot UA + WebFetch (T2): {idem}
- WebSearch coverage (T3): {idem}

Possíveis causas:
- Tweet/account privado (precisa seguir)
- Tweet deletado
- r.jina.ai rate limit (esperar 5-10min)
- X bloqueou Twitterbot e Jina ao mesmo tempo (raro)

Opções:
- Tirar screenshot e descrever com `/life-os:capture ideia: <texto colado>`
- Repostar URL em 5-10min se for rate limit
- Pegar conteúdo manualmente
```

## Inbox file

### Frontmatter

```yaml
---
type: twitter-link
status: captured
captured_from: claude_code
created_at: {YYYY-MM-DD HH:MM}
tags:
  - "#inbox"
  - "#twitter-link"
  - {"#x-article" se long-form}
  - {topic tags inferidos do conteúdo}
source_url: "{URL original que o user passou}"
source_resolved_url: "{URL resolvida pelo Jina se diferente, ex: /i/article/{aid}}"
source_title: "{primeiro chunk do tweet ou título do article}"
source_author: "{display name}"
source_handle: "@{handle}"
source_published: "{YYYY-MM-DD ou ISO se disponível}"
fetch_method: "jina-reader (r.jina.ai)"  # ou "webfetch-twitterbot" / "websearch-fallback"
fetch_notes: "{notas opcionais sobre fallbacks usados ou conteúdo perdido}"
---
```

### Body

```markdown
# {source_title}

**Source:** x.com/{handle} ({tweet | X Article | profile})
**Author:** {display name} (@{handle})
**Published:** {date}
**URL:** {source_url}
{**Resolved URL:** {source_resolved_url} se diferente}

**MOCs:** [[moc-slug-1]], [[moc-slug-2]]  ← inserido pelo Step 2.7

---

## Main Thesis
{1-2 sentences pra tweets/articles longos; pra tweets curtos pode ser o próprio texto}

## Key Concepts
{3-7 bullets pra X Articles; pra tweets curtos pular se não fizer sentido}

## Practical Takeaways
{só pra articles ou threads com ações concretas; pular pra tweets curtos}

## Relevance
{conexão ao contexto do user}

---

## Conteúdo original (verbatim)

{tweet text completo OU X Article completo, copiado verbatim do Jina output, com imagens referenciadas via markdown se houver}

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

**Decisão entre tweet curto vs X Article:**

- Tweet < ~280 chars OU sem `## Key Concepts` claros → skipar Main Thesis/Key Concepts, fazer só `## Conteúdo original` + `## Relevance`
- X Article (long-form, >500 chars de conteúdo distillável) → seções completas, com `## Conteúdo original` no fim mantendo o texto verbatim

## People Handling (Step 2.5 do capture)

Twitter handles são frequentemente **ambíguos** (só primeiro nome, pseudônimo, handle críptico). Aplicar a regra padrão de `.claude/rules/people.md`:

- Handle conhecido (já bate com ficha existente em `03-knowledge/people/`) → linkar diretamente
- Display name = nome completo (ex: "Andrej Karpathy") → fluxo normal de criação/enriquecimento
- Display name = só primeiro nome (ex: "Rahul", "Sarah") → **ambíguo** → UMA `AskUserQuestion` com candidatos via WebSearch + Skip
- Display name vazio ou só emoji/handle → skip (não criar ficha)

`media_type` pra `type: twitter-link`:

| Item | media_type |
|---|---|
| Tweet curto ou thread | `posts-sociais` |
| X Article (long-form) | `posts-sociais` (mesmo bucket; não há subseção dedicada) |
| Profile page | N/A — usar `role_in_item: profile-subject` e inserir sob `## Perfil de` (sem media subsection) |

## Multi-tweet threads

Para URLs que apontam pro primeiro tweet de uma thread:

- O Jina geralmente retorna apenas o tweet inicial, não a thread completa
- Se o conteúdo retornado parece truncado (termina abruptamente, sem conclusão), tentar fetch da `/i/article/{id}` se foi resolvida, OU adicionar nota `fetch_notes: "thread possivelmente truncada — fetch retornou apenas tweet inicial"`
- Não falhar a captura por isso; salvar o que tem + flag pro user reler manualmente se quiser a thread inteira

## Storage policy

Twitter/X é text-only por default — **não baixar imagens** (links em `pbs.twimg.com` ficam acessíveis no markdown se o user quiser ver depois). Diferente do Instagram, onde imagens são o conteúdo principal.

Se em algum momento futuro virar pain point capturar mídia de X (vídeos em tweets, imagens em X Articles), criar pipeline análogo ao Instagram (raw/images/_{handle}-{tweetid}/) — **out of scope** desta rule por ora.

## Referências

- Capture command: `.claude/commands/life-os/capture.md` (URL Detection table + Twitter/X section)
- Instagram (template de regra paralela): `.claude/rules/capture-instagram.md`
- People rule: `.claude/rules/people.md`
- MOC rule: `.claude/rules/mocs.md`
- Heal entry potencial: documentar primeiro caso real bem-sucedido (`twitter-link-claude-code-software-factory-2026-05-26.md`) em `.claude/heal/skills/life-os-capture.json`
