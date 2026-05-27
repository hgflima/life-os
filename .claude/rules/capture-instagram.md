# Capture — Instagram

Last updated: 2026-05-03

Pipeline dedicado para capturar **posts**, **carrosséis** e **reels** do Instagram via `/life-os:capture`. URLs IG passam por essa rota em vez da fetch chain genérica de blog post (que falha — WebFetch só pega caption thin, yt-dlp em post não-reel trava esperando keychain do browser).

## Patterns reconhecidos

| Pattern | Type | Pipeline |
|---|---|---|
| `instagram.com/p/{shortcode}/` | `instagram-post` | instaloader → `raw/images/` → vision Read |
| `instagram.com/reel/{shortcode}/` | `instagram-reel` | yt-dlp → `raw/videos/` → mlx-whisper |
| `instagram.com/tv/{shortcode}/` (legacy IGTV) | `instagram-reel` | mesmo de reel |

Query params (`?img_index=N`, `?igsh=...`) são ignorados — apenas o `{shortcode}` importa.

## Pre-flight

Verificar duas ferramentas no shared venv (já consolidado em `.claude/tools/shared/venv`):

```bash
source .claude/tools/shared/venv/bin/activate && \
  python3 -c "import instaloader; import yt_dlp" 2>&1 && echo "OK" || echo "SETUP_NEEDED"
```

Se `SETUP_NEEDED`:

```bash
source .claude/tools/shared/venv/bin/activate && \
  pip install -q instaloader yt-dlp
```

## Pipeline — Posts e carrosséis

### 1. Extrair shortcode

`https://www.instagram.com/p/DXplutJD8lu/?img_index=2` → shortcode `DXplutJD8lu`.

### 2. Slugify

Slug é gerado **depois** da análise (precisa do título do post). Pipeline gera placeholder `_{shortcode}` durante a etapa raw (ex: `raw/images/_DXplutJD8lu/`), e renomeia pro slug final só na etapa final do inbox file.

Slug final segue convenção `{type}-{slug-3-5-words}-{date}` igual outros tipos do capture.

### 3. Download via instaloader

```bash
source .claude/tools/shared/venv/bin/activate && \
mkdir -p raw/images/_{shortcode} && \
cd raw/images/_{shortcode} && \
instaloader --no-videos --no-video-thumbnails --no-metadata-json \
  --no-compress-json --no-captions --no-profile-pic \
  --dirname-pattern=. -- -{shortcode} 2>&1 | tail -10
```

**Output esperado:** N arquivos `YYYY-MM-DD_HH-MM-SS_UTC_N.jpg` (N = índice do slide, 1-based).

**Notas:**
- `--no-videos`: pula vídeos misturados em carrousel — pra reel use o pipeline reel.
- `--no-metadata-json` + `--no-captions`: caption + metadata são re-extraídos via WebFetch separado (mais limpo que parsear o JSON do instaloader).
- `--dirname-pattern=.`: força gravação no cwd em vez de subdiretório `{handle}/`.
- `--` separa flags do positional arg.
- `-{shortcode}` (com `-`): instaloader trata como "post by shortcode".

**Falhas:**
- "JSON Query to graphql/query: 403 Forbidden" no stderr é **esperado** (graphql precisa auth) — instaloader cai em fallback público e ainda baixa imagens. Se 0 imagens forem geradas, então é falha real.
- "Profile {handle} does not exist" → conta deletada/banida; abortar.
- Post privado → 0 imagens; tratar como falha (ver "Falhas" abaixo).

### 4. Caption + author via WebFetch

Em paralelo ao instaloader (não dependem):

```
WebFetch url: https://www.instagram.com/p/{shortcode}/
prompt: "Extract: author username (with @), verification status, post date (relative if no absolute), caption text verbatim, like count, comment count. Return as structured fields."
```

Se WebFetch também falhar, capturar só com imagens vision-extraídas (não bloqueia).

### 5. Vision pass — Read cada imagem

```python
# Pseudo-pipeline:
for img in glob("raw/images/_{shortcode}/*.jpg"):
    Read(img)  # Claude vision OCR + interpreta layout
```

Reconstruir cada slide **verbatim** no body do inbox file. Use cabeçalhos `### Slide N — {tema curto}` e capture todo texto da imagem (negrito, código inline, listas, CTAs).

### 6. Inbox file

Frontmatter:

```yaml
---
type: instagram-post
status: captured
captured_from: claude_code
created_at: {YYYY-MM-DD HH:MM}
tags:
  - "#inbox"
  - "#instagram-post"
  - {topic tags inferred from slides}
source_title: "{first slide hook ou caption}"
source_author: "{nome humano se decifrável do handle, senão handle}"
person_slug: "{slug se ficha existir/criável}"
source_author_link: "[[{slug}]]"
role_in_item: author
media_type: posts-sociais
source_url: "{full URL com query params originais}"
source_handle: "@{handle}"
source_published: "{YYYY-MM-DD se WebFetch retornou}"
ig_post_id: "{shortcode}"
ig_carousel_slides: {N}
---
```

Body:
- Title `# {source_title}`
- Metadata block (Source, Author, Published, Format, URL, Caption, Engagement, MOCs)
- `## Conteúdo (transcrição literal dos slides)` com slide-por-slide
- `## Síntese` (overview + key points)
- `## Relevância` (connection ao user's context)
- `## Processing Notes`

### 7. Cleanup

**Não deletar `raw/images/_{shortcode}/`** — fica como pareamento permanente do inbox item. Quando o item do inbox for deletado/processado, deletar o folder raw correspondente manualmente (ou via inbox-organize cleanup hook futuro).

## Pipeline — Reels

### 1. Extrair shortcode + slugify

Mesmo do post.

### 2. Download via yt-dlp

```bash
source .claude/tools/shared/venv/bin/activate && \
mkdir -p raw/videos/_{shortcode} && \
cd raw/videos/_{shortcode} && \
yt-dlp -o "video.%(ext)s" "https://www.instagram.com/reel/{shortcode}/" 2>&1 | tail -10
```

**Não usar `--cookies-from-browser` por default em IG.** Reels públicos baixam sem auth. Se yt-dlp retornar 401/403, pular pra falha (não tentar cookies — diferente do YouTube).

### 3. Transcrever áudio

Mesmo padrão do `/youtube-transcribe`:

```bash
source .claude/tools/shared/venv/bin/activate && \
python3 -c "
import mlx_whisper
result = mlx_whisper.transcribe('raw/videos/_{shortcode}/video.mp4', path_or_hf_repo='mlx-community/whisper-medium-mlx')
print(result['text'])
" > raw/videos/_{shortcode}/transcript.txt
```

### 4. Caption + author via WebFetch

Igual ao post.

### 5. AI summary

Igual ao `/youtube-transcribe`: Overview / Key Points / Relevance.

### 6. Inbox file

Frontmatter idêntico ao post mas com:
- `type: instagram-reel`
- `media_type: videos`
- `ig_duration: "{MM:SS}"`
- (sem `ig_carousel_slides`)

Body:
- Title + metadata block
- `## AI Summary` (overview/key points/relevance)
- `## Full Transcript`
- `## Processing Notes`

## Falhas — protocolo

Se **qualquer um destes** acontecer, **NÃO criar inbox stub** (regra crítica #6 do capture):

- instaloader retornou 0 imagens (post privado, deletado, geo-bloqueado)
- yt-dlp retornou 401/403/404 (reel privado, deletado)
- Tanto WebFetch quanto download falharam (sem caption nem mídia)

Mensagem ao usuário:

```
❌ Instagram capture falhou

URL: {url}
Tipo: {instagram-post | instagram-reel}

Tentativas:
- instaloader: {0 imagens | "Profile X does not exist" | etc}
- WebFetch: {success | failed}
- yt-dlp (reel): {success | 401 Forbidden | etc}

Possíveis causas:
- Post privado (precisa seguir o autor)
- Conta deletada/banida
- Geo-bloqueio
- Instagram cuspiu rate limit (esperar 30-60min)

Opções:
- Compartilhar via DM/screenshot e usar `/life-os:capture` com texto
- Repostar URL em 30-60min se for rate limit
- Pegar conteúdo manualmente e colar como braindump
```

## Quando usar agent-browser (futuro)

Se a conta do user usar Chrome com Instagram logado e quiser capturar posts privados, agent-browser conectado a porta 9222 poderia fazer scrape autenticado. **Out of scope deste rule** — adicionar apenas se virar pain point real.

## Storage policy

Layout sob `raw/`:

```
raw/
├── images/
│   ├── _DXplutJD8lu/        # IG post shortcode
│   │   ├── 2026-04-27_21-15-19_UTC_1.jpg
│   │   └── ...
│   └── _Cabc123/
├── videos/
│   ├── _DEF456reel/          # IG reel shortcode
│   │   ├── video.mp4
│   │   └── transcript.txt
│   └── _Yt-{video-id}/       # futuro: youtube
└── (futuros tipos: pdfs/, audios/, ...)
```

Convenção: subdir `_{slug-do-item}` com prefixo underscore — sinaliza "auto-gerado, descartável quando o inbox item for processado".

`raw/` está no `.gitignore` (binários grandes, não-versionados).

## Referências

- Capture command: `.claude/commands/life-os/capture.md`
- People rule: `.claude/rules/people.md` (Step 2.5 ainda aplica pra autor IG)
- MOC rule: `.claude/rules/mocs.md` (Step 2.7 ainda aplica)
- YouTube transcribe (template do reel pipeline): `.claude/commands/youtube-transcribe.md`
- Heal entry: `.claude/heal/skills/life-os-capture.json` entry 006
