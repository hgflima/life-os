# Changelog

Todas as mudanças notáveis deste projeto são documentadas aqui.

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/) e o projeto adota
[Semantic Versioning](https://semver.org/lang/pt-BR/) com pré-release (`0.0.x` → `0.1.0`).

## [Unreleased]

Extração inicial open source do vault privado para `0.0.1`. Pendente: smoke test em VM
(Apple Silicon + Ubuntu 22.04) antes da primeira tag.

### Added

- Estrutura completa do vault `00-` a `07-` com READMEs e `.gitkeep`.
- Wizard `/life-os:setup` — 10 etapas idempotentes (detecção de plataforma, conferência de
  dependências, cópia de templates, preenchimento interativo, teste de sanidade).
- 16 slash-commands generalizados (captura, inbox, kanban, hábitos, destilação, busca e mais).
- Skills `daily-brief` e `heal`.
- Templates source-of-truth versionados em `examples/`.
- Busca sem dependências (`/life-os:search` via ripgrep + Glob), substituindo o QMD.
- Transcrição cross-platform (`mlx-whisper` em Apple Silicon, `openai-whisper` em CPU).
- `.obsidian/` 1:1 com plugins/snippets sanitizados (sem credenciais).
- `scripts/audit-personal-data.sh` — gate de privacidade (invariante duro) com allowlist da
  identidade do projeto.
- Documentação: `README.md`, `LICENSE` (MIT), `CONTRIBUTING.md` e placeholders de screenshots.

### Removed

- QMD por completo (commands, skill e dependências de Node/SQLite).
- Skills `qmd`, `google-calendar`, `weekly-checkin`, `obsidian-canvas-creator`, `onboarding`.
- Integração com Google Calendar nos commands de calendário (apenas Full Calendar local).
- Todos os dados pessoais, paths absolutos e credenciais do vault privado de origem.

[Unreleased]: https://github.com/hgflima/life-os/commits/main
