# Contribuindo com o life-os

Obrigado pelo interesse em contribuir! Este guia cobre como abrir issues, abrir PRs e os
invariantes que todo PR precisa respeitar. O idioma do projeto no v0.1 é **PT-BR** — issues,
PRs, commits e comentários.

## Código de conduta

Seja gentil e direto. Presuma boa-fé, critique ideias e não pessoas, e mantenha o foco em
TDAH-friendliness: clareza, baixa fricção e zero culpa. Comportamento abusivo, assédio ou
discriminação não são tolerados — o maintainer pode remover contribuições e bloquear contas.

## Abrindo uma issue

Antes de abrir, busque nas issues existentes para evitar duplicata. Ao abrir, inclua:

- **Tipo:** `bug`, `feature`, `docs` ou `pergunta`.
- **Plataforma:** macOS Apple Silicon / Ubuntu 22.04+ / WSL2 (e versão de Python, Node, Obsidian
  quando relevante).
- **Para bugs:** passos para reproduzir, comportamento esperado vs. observado, e o output literal
  (sem dados pessoais — veja a seção de privacidade abaixo).
- **Para features:** o problema que você quer resolver antes da solução proposta. Mudanças na
  estrutura de pastas `00-` a `07-`, no idioma (i18n) ou na licença são **"ask first"** — abra
  uma issue de discussão antes de codar.

## Fluxo de PR

1. **Fork + branch.** Trabalhe num branch descritivo (ex: `fix/capture-instagram-reel`), nunca
   direto na `main`.
2. **Faça a mudança.** Siga o [code style](#code-style) abaixo.
3. **Rode o smoke test (obrigatório).** Nenhum PR é aceito sem um smoke passando na sua
   plataforma:

   ```bash
   bash scripts/smoke.sh
   ```

   Cole o resultado (pass/fail por etapa) na descrição do PR, indicando a plataforma.
4. **Rode o audit (obrigatório).** O gate de privacidade precisa sair com exit 0:

   ```bash
   bash scripts/audit-personal-data.sh
   ```

5. **Abra o PR** contra `main`, descrevendo o quê e o porquê, com a saída do smoke e do audit.

> **Dica:** ative o hook opt-in que roda o audit a cada commit:
>
> ```bash
> git config core.hooksPath .githooks
> ```
>
> Detalhes em [`.githooks/README.md`](.githooks/README.md). Nunca use `git commit --no-verify`
> para pular o audit sem aprovação explícita.

## Privacidade — o invariante que nunca quebra

Este repositório é um snapshot **generalizado** de um vault privado. O script
[`scripts/audit-personal-data.sh`](scripts/audit-personal-data.sh) é um **invariante duro**: o
release falha se ele encontrar qualquer um destes em arquivos versionados:

- Refs nominais a pessoas/empresas reais.
- Paths absolutos de máquina (`/Users/...`).
- Emails, OAuth tokens ou contas Google em `.obsidian/plugins/*/data.json`.

A única exceção é a **identidade do próprio projeto** — a URL canônica
`github.com/hgflima/life-os` e o copyright do `LICENSE`, que o audit já trata via allowlist.
Se você precisar adicionar um exemplo, use placeholders genéricos (`{{company}}`,
`{{stakeholder}}`, `{{role}}`) ou nomes fictícios — nunca dados reais.

## Code style

Detalhes completos na SPEC (`SPEC.md`, §5). Resumo:

- **Markdown:** front-matter YAML flat (nunca nested), headings ATX (`#`), listas com `-`,
  wikilinks `[[slug]]` para refs internas, filenames em kebab-case ASCII sem acentos.
- **Python:** type hints em funções públicas, docstrings de 1 linha, paths sempre relativos via
  `pathlib.Path(__file__).resolve().parents[N]` — nunca absolutos.
- **Bash:** `set -euo pipefail` no topo, sem paths absolutos hardcoded.
- **Slash-commands** (`.claude/commands/`): front-matter YAML obrigatório, body em PT-BR.

## Convenção de commits

Mensagens em **PT-BR**, no imperativo, curtas e descritivas. Prefixo de escopo opcional:

```
capture: corrige fallback de reel do Instagram quando o post é privado
setup: torna a etapa 8 idempotente em re-run
docs: adiciona seção de troubleshooting de WSL2 no README
```

Um commit por mudança lógica. Evite commits "WIP" no histórico final do PR.

## Versionamento e releases

Seguimos [Semantic Versioning](https://semver.org/) com pré-release (`0.0.x` → `0.1.0`). Cada
release atualiza o [CHANGELOG.md](CHANGELOG.md) (formato
[Keep a Changelog](https://keepachangelog.com/)) e ganha uma tag + GitHub Release. Releases são
feitos por PR + tag — sem force-push em `main`.

## Testes

O MVP v0.1 é **smoke-only**: sem unit tests, sem CI. A validação é o smoke test manual em VM
(Apple Silicon + Ubuntu obrigatórios, WSL2 best-effort) mais o audit script. Introduzir um test
framework ou CI é **"ask first"** — abra uma issue antes.

---

Dúvidas? Abra uma issue com o tipo `pergunta`. 🙏
