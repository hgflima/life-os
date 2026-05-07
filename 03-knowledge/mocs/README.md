# MOCs — Maps of Content

Hubs temáticos bidirecionais. Cada MOC cobre UM tópico amplo e linka pra notas correlatas em `areas/` ou `resources/`.

## Convenção

- Filename: `moc-{topic-slug}.md` (kebab-case ASCII, sem acentos).
- Frontmatter inclui `topic:` e `tags:` (usados pelo auto-link em `/life-os:capture`).
- Body com seções como `## Articles`, `## Reference`, `## Skills`, `## Plugins` conforme tipo de mídia.

## Como criar

Use `06-system/templates/moc-template.md` como base. Regras completas em `.claude/rules/mocs.md`.

## Auto-linking

`/life-os:capture` escaneia esta pasta a cada captura e linka MOCs que batem com tags/keywords do inbox item — bidirecionalmente.
