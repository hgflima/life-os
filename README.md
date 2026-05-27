# life-os

> Um segundo cérebro ADHD-otimizado em markdown puro, Obsidian e Claude Code.

**life-os** é um sistema de gestão de conhecimento pessoal (PKM) opinativo que combina
[BASB](https://www.buildingasecondbrain.com/), [PARA](https://fortelabs.com/blog/para/) e
[GTD](https://gettingthingsdone.com/) com workflows agentivos rodando dentro do
[Claude Code](https://www.claude.com/product/claude-code). Tudo é texto plano versionado em git
e renderizado no [Obsidian](https://obsidian.md/) — sem banco de dados, sem lock-in, sem cloud
gerenciada. A captura leva segundos, os hábitos cabem em caixas de 5-10 minutos, e o calendário
substitui a força de vontade como gatilho externo.

## Para quem é

- **Alvo primário:** profissionais com TDAH que já usam Obsidian + algum Claude Code e querem
  um PKM pronto, opinativo, sem montar do zero.
- **Alvo secundário:** curiosos de PKM e workflows agent-driven que querem estudar o método.
- **Não é para:** quem usa Notion/Roam/Logseq, quem quer sync gerenciado na nuvem, ou Windows
  nativo (use WSL2).

## Princípios de design

- **Captura sem fricção** — segundos para guardar um pensamento.
- **Micro-hábitos** — caixas de tempo de 5-10 minutos, nunca maratonas.
- **Gatilhos externos** — o calendário dispara a ação no lugar da motivação.
- **Sem culpa** — o sistema tolera dias pulados; a revisão semanal pega as lacunas.

## Funcionalidades

- 📥 **Captura inteligente** — URLs (YouTube, Instagram, Twitter/X, blogs, papers), ideias soltas
  e braindumps viram itens estruturados no inbox, com transcrição e frontmatter automáticos.
- 🧠 **Second brain PARA** — `03-knowledge/` organiza áreas, recursos, pessoas e MOCs (mapas de
  conteúdo) com wikilinks bidirecionais e roteamento leaf-first.
- ✍️ **Destilação progressiva (BASB)** — `/life-os:distill` evolui notas de captura crua a resumo
  executivo em camadas.
- 📅 **Ritmos diários e semanais** — rotina matinal, planejamento do dia (Full Calendar local),
  kanban de tarefas com scoring híbrido, rastreio de hábitos e revisão semanal.
- 👤 **Fichas de pessoas auto-gerenciadas** — toda captura com autor identificável mantém um hub
  bidirecional em `03-knowledge/people/`.
- 🔎 **Busca sem dependências** — `/life-os:search` usa ripgrep com fallback nativo do Claude
  Code (Glob+grep). Sem banco, sem Node, sem SQLite.
- 🛠️ **Self-healing** — a skill `heal` aprende com incidentes da sessão e corrige regras/skills.

## Como começar

São **3 passos** — você não roda nenhum script de instalação, nem toca em `pip`, `npm` ou bash
além do `git clone`. O wizard cuida de detectar a plataforma, conferir dependências e configurar
tudo.

### 1. Clone o repositório

```bash
git clone https://github.com/hgflima/life-os.git
cd life-os
```

### 2. Abra a pasta no Claude Code

Abra o diretório `life-os/` no [Claude Code](https://www.claude.com/product/claude-code)
(terminal, app desktop ou extensão de IDE).

### 3. Rode o wizard de setup

No prompt do Claude Code, digite:

```
/life-os:setup
```

Pronto. O wizard guia o resto — em poucos minutos você captura seu primeiro item.

### O que o `/life-os:setup` faz

Um wizard de 10 etapas, **idempotente** (rodar de novo é seguro):

1. Boas-vindas + detecção de plataforma (`uname`).
2. Conferência de dependências (Python ≥3.10, Node ≥18, ripgrep) — **propõe** o comando de
   instalação via `brew`/`apt` e **pede confirmação**; nunca instala nada à força.
3. Copia os templates de `examples/` para os destinos reais.
4-7. Preenche `PROFILE`, `INTERESTS`, `HABITS` e `WATCHLIST` — uma pergunta por vez.
8. Cria as subpastas de calendário (`personal/`, `work/`, `family/` — editáveis).
9. (Opcional) Customiza `CLAUDE.md` e regras com seus próprios nomes.
10. Teste de sanidade: captura um item de exemplo e roda uma busca.

## Comandos disponíveis

Depois do setup, tudo acontece via slash-commands dentro do Claude Code:

| Comando | O que faz |
|---|---|
| `/life-os:setup` | Wizard de configuração (10 etapas, idempotente) |
| `/life-os:capture` | Captura em `01-inbox/` (URLs, ideias, braindumps) |
| `/life-os:inbox-organize` | Processamento ADHD-otimizado do inbox |
| `/life-os:start-day` | Rotina matinal (Full Calendar local) |
| `/life-os:daily-plan` | Planejamento do dia (Full Calendar local) |
| `/life-os:next-task` | Sugere o próximo card do kanban |
| `/life-os:add-backlog` | Adiciona card ao kanban |
| `/life-os:kanban-doctor` | Destrava o kanban quando você empaca |
| `/life-os:track-habits` | Rastreia hábitos concluídos |
| `/life-os:log-habits` | Registra métricas |
| `/life-os:distill` | Destilação progressiva (BASB) |
| `/life-os:people-backfill` | Popula fichas de pessoas retroativamente |
| `/life-os:cheatsheet` | Gera cheatsheets 80/20 |
| `/life-os:search` | Busca via ripgrep + Glob |
| `/life-os:get` | Lê um arquivo do vault |
| `/youtube-transcribe` | Transcrição de vídeo cross-platform |

## Estrutura do vault

Árvore literal e opinativa (não-configurável por design):

```
00-index/        # seu perfil, interesses, hábitos, watchlist
01-inbox/        # zona de captura
02-cadence/      # ritmos diários e semanais
03-knowledge/    # second brain PARA (areas, resources, people, mocs)
04-personal/     # domínio pessoal (calendar, diary, family, finance, growth, health)
05-professional/ # conteúdo de trabalho (NÃO faz parte do PARA)
06-system/       # templates, guias, quick-reference
07-bin/          # reservado
examples/        # templates source-of-truth versionados (o wizard copia daqui)
```

Seus dados reais (`00-index/`, daily notes, fichas de pessoa) são **gitignored** — só os
templates em `examples/` são versionados. Assim um `git pull` atualiza o sistema sem tocar no
seu conteúdo.

## Demonstração

Capturas de tela em [`docs/screenshots/`](docs/screenshots/):

![Wizard de setup](docs/screenshots/setup-wizard.png)
![Fluxo de captura](docs/screenshots/capture-flow.png)
![Daily note renderizada no Obsidian](docs/screenshots/daily-note.png)

## Plataformas suportadas

| Plataforma | Tier | Notas |
|---|---|---|
| macOS Apple Silicon (M1+) | Tier 1 (primária) | Transcrição com GPU via `mlx-whisper` |
| Linux x86_64 (Ubuntu 22.04+) | Tier 1 | Transcrição em CPU via `openai-whisper` |
| WSL2 (Windows) | Tier 1 (best-effort) | Veja limitações abaixo |

**Não suportado no v0.1:** macOS Intel (pode funcionar, sem garantia) e Windows nativo
(use WSL2 — o wizard recusa rodar fora dele).

## Troubleshooting

- **O wizard recusou minha plataforma.** Windows nativo não é suportado; instale o
  [WSL2](https://learn.microsoft.com/windows/wsl/install) e rode o clone dentro dele.
- **Faltou uma dependência (Python, Node ou ripgrep).** O próprio wizard detecta e **propõe** o
  comando de instalação (`brew` no Mac, `apt` no Linux/WSL2) para você confirmar — não precisa
  instalar nada à mão antes.
- **Transcrição de vídeo lenta ou indisponível.** Em Apple Silicon usa a GPU (`mlx-whisper`); em
  Linux/WSL2 cai para CPU (`openai-whisper`), que é mais lento em vídeos longos. As ferramentas de
  transcrição são **opcionais** — o resto do sistema funciona sem elas.
- **Os plugins do Obsidian não apareceram.** Abra o vault no Obsidian e habilite os plugins da
  comunidade (Dataview, Full Calendar, Kanban, Templater, Excalidraw) nas configurações.
- **WSL2 — limitações conhecidas (best-effort).** O Life-OS roda em WSL2 (Ubuntu sobre o kernel
  Linux do Windows), mas o smoke test oficial do v0.1 foi validado em macOS Apple Silicon e Linux
  x86_64 (Ubuntu 22.04) — o WSL2 é best-effort, ainda sem smoke automatizado. Caveats: clone o
  repositório **dentro** do filesystem do WSL (ex: `~/life-os`), nunca em `/mnt/c/...` (I/O lento,
  permissões e quebras de linha CRLF causam problemas); a transcrição cai em CPU
  (`openai-whisper`). Encontrou um problema no WSL2? Abra uma issue.

## Contribuindo

Issues e PRs são bem-vindos — leia o [CONTRIBUTING.md](CONTRIBUTING.md) antes. O fluxo é em
PT-BR e exige um smoke test passando antes de abrir PR.

## Licença

[MIT](LICENSE). O idioma do MVP v0.1 é PT-BR; i18n fica para uma versão futura.
