# Status — `03-knowledge/`

Last updated: 2026-04-19

Convenção para o campo `status` em notas do knowledge base. Substitui lifecycles antigos como `draft → active → archived` e `draft → published`.

## Valores válidos

Notas em `03-knowledge/**` têm **exatamente dois** valores de `status`:

| Valor | Significado |
|---|---|
| `raw` | Capturada, roteada, ainda não destilada. **Default** ao rotear do inbox. |
| `distilled` | Revisada, bolded, conectada por wikilinks, alimentou projeto ou gerou permanent note. |

Pessoas em `03-knowledge/people/{slug}.md` têm valores próprios:

| Valor | Significado |
|---|---|
| `stub` | Ficha mínima, criada automaticamente sem enriquecimento. |
| `enriched` | Ficha com ≥2 fatos sólidos vindos de WebSearch. |

## Proibido em `03-knowledge/`

Qualquer nota nova com status diferente dos acima é rejeitada:

- ~~`in-progress`~~ — fonte do lixo histórico; sem semântica clara.
- ~~`processed`~~ — pertence ao escopo inbox, não knowledge.
- ~~`completed`~~ — pertence ao escopo cadence.
- ~~`draft`~~, ~~`active`~~, ~~`archived`~~, ~~`published`~~ — lifecycles antigos do learning-note/permanent-note.

## Campo `layer` removido

Campo `layer: 0-4` **não existe mais**. Nome sem significado, numérico sem intuição. O campo `status` sozinho carrega o estado.

Qualquer nota nova com `layer:` no frontmatter é rejeitada.

## Transições

- **`raw` → `distilled`** é um ato explícito via `/life-os:distill`. Nunca auto-inferido.
- **`stub` → `enriched`** é upgrade manual (opcional) ao encontrar fatos novos sobre a pessoa.
- Não há reversão: nota `distilled` não volta pra `raw`.

## Regra de criação: ≥1 wikilink

Ao rotear item do inbox pra `03-knowledge/`, inserir **≥1 wikilink no body antes de salvar**. Pode ser link pra:

- Person em `people/{slug}.md`
- MOC da área (ex: `[[moc-claude-code]]`)
- Outra nota correlata

Não existe wikilink plausível? Criar nota-stub do conceito e linkar.

## Referências

- Status inbox: `.claude/rules/status-inbox.md`
- Status cadence: `.claude/rules/status-cadence.md`
- Roteamento: `.claude/rules/knowledge-routing.md`
- Pessoas: `.claude/rules/people.md`
