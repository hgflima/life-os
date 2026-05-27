# MOCs — `03-knowledge/mocs/`

Last updated: 2026-04-20

Maps of Content (MOCs) são hubs temáticos bidirecionais. Toda captura no `/life-os:capture` escaneia os MOCs existentes e, quando um tópico bate, o link do inbox item entra no MOC e o MOC é wikilinkado no body do inbox item. Isso garante que itens novos nasçam **conectados ao grafo**, não isolados.

## Escopo

- MOCs vivem em `03-knowledge/mocs/` com nome `moc-{topic-slug}.md` (kebab-case, sem acentos).
- Cada MOC cobre UM tópico amplo (ex: `moc-claude-code`, `moc-adhd`, `moc-harness-engineering`, `moc-musica`).
- MOCs são descobertos em runtime via Glob — **não** manter taxonomia hardcoded em nenhum lugar.

## Princípio

Um inbox item com zero wikilinks é um item órfão — o grafo do vault fica mais pobre a cada captura. O fluxo de captura deve garantir **≥1 wikilink** no body de todo item criado. Wikilinks podem vir de:

1. **MOC match** (este rule) — 0-N wikilinks dependendo de quantos tópicos relevantes.
2. **Person link** — 0-1 wikilink vindo de `## Step 2.5 People Handling` (ver `.claude/rules/people.md`).
3. **Fallback** — se ambos produziram zero, o item deve ter pelo menos um wikilink pra MOC genérico ou pra nota-stub criada on the fly. Ver "Regras críticas" abaixo.

Na prática, itens típicos terminam com 1-3 wikilinks.

## Heurística de match (topic → MOC)

Conservador: preferir falso negativo a falso positivo. Não poluir MOCs com links tenuous.

1. **Glob** `03-knowledge/mocs/moc-*.md` pra listar MOCs existentes.
2. Para cada MOC, coletar:
   - `topic:` do frontmatter (ex: "Claude Code", "ADHD").
   - Tags do frontmatter (ex: `#adhd`, `#tdah`, `#claude-code`).
   - Slug do filename (ex: `claude-code`, `adhd`, `harness-engineering`).
3. **Match passes** (qualquer um dispara linkagem):
   - **Tag pass:** tag do inbox item (case-insensitive, sem `#`) bate com tag do MOC.
   - **Title/slug pass:** topic do MOC (normalizado, lowercase, sem acento) aparece como substring no título do item OU no slug do arquivo.
   - **Body keyword pass:** topic do MOC (≥2 palavras OU ≥4 chars) aparece nos primeiros 1000 chars do body (case-insensitive, match por palavra inteira).
4. **Múltiplos MOCs podem dar match** — linkar todos. Um item sobre "Claude Code para ADHD" entra em ambos.
5. **Sem match** → seguir pra fallback.

**Não perguntar** ao usuário quais MOCs linkar. O match é automático e conservador. Se o usuário discordar, pode remover o link no processamento matinal.

## Fluxo no `/life-os:capture` (Step 2.7 MOC Handling)

Rodar **depois** do Step 2.5 People Handling e **antes** do Step 3 Generate Filename and Content.

1. **Glob** `03-knowledge/mocs/moc-*.md` → lista de MOCs candidatos.
2. Para cada MOC, ler frontmatter (`topic`, `tags`) e slug do filename.
3. Aplicar heurística de match contra:
   - `tags` do frontmatter do inbox item (incluindo tags inferidas do enrichment).
   - `source_title` / título do item.
   - Filename slug (ainda não gerado neste ponto — usar título).
   - Primeiros 1000 chars do body enriquecido (Main Thesis + Key Concepts é o melhor alvo).
4. **Coletar MOCs matched** — lista pode ser 0, 1 ou N.
5. **Se ≥1 MOC matched:**
   - No body do inbox item, inserir linha `**MOCs:** [[moc-slug-1]], [[moc-slug-2]]` logo após o bloco de metadados (Source / URL / Author), antes do primeiro `---` separador. Para braindumps (sem Source block), inserir como primeira linha após o título.
   - Para cada MOC matched, **Edit** (não Write) o arquivo do MOC inserindo `- [[{inbox-filename-sem-md}]]` sob a seção apropriada do MOC:
     - MOC tem seção `## Articles`, `## Reference`, `## Docs` etc. — escolher a seção mais alinhada com o `type` do item:
       - `blog-post`, `article` → `## Articles` (ou `## Reference` se não houver `## Articles`).
       - `paper`, `arxiv-link` → `## Reference`.
       - `youtube-link`, `youtube-video` → `## Reference` (criar subseção `### Videos` se o MOC tem outras subseções estruturadas; senão inserir direto na lista).
       - `github-repo` → `## Plugins` (se existir) senão `## Reference`.
       - `github-skill` → `## Skills` (se existir) senão `## Reference`.
       - Outros → `## Reference`.
     - Se a seção escolhida não existir no MOC, default pra `## Reference`. Se `## Reference` também não existir, appendar nova seção `## Reference` no fim do body (antes do footer `---`).
     - Skip se o link já estiver presente na seção.
6. **Se 0 MOCs matched:**
   - Não criar MOC novo automaticamente. MOCs são criados manualmente ou via workflow dedicado.
   - Verificar se o Step 2.5 produziu `person_slug`. Se sim, o person link satisfaz o mínimo de ≥1 wikilink — OK seguir.
   - Se também não há person link, seguir pra **Fallback** abaixo.

## Fallback — garantir ≥1 wikilink

Quando MOC match retorna 0 E Step 2.5 não produziu person link, o item ainda precisa de ≥1 wikilink pra não nascer órfão:

1. Tentar linkar MOC mais amplo do vault baseado no `type` do item:
   - Se `type` ∈ {paper, arxiv-link, blog-post} sobre AI/ML → `[[moc-harness-engineering]]` ou `[[moc-claude-code]]` se existirem.
2. Se nenhum MOC plausível existir → inserir linha no body: `**Needs linking:** este item foi capturado sem wikilinks. Durante o processamento, linkar a MOC, pessoa ou nota correlata.` e adicionar `#needs-linking` às tags. Isso converte a ausência de link em um TODO rastreável, em vez de um órfão silencioso.

**Nunca** criar nota-stub automaticamente só pra ter algo pra linkar. Prefer debt visible (`#needs-linking`) over hidden complexity.

## Preview e Celebrate

O comando `/life-os:capture` deve surfaces a ação de MOC:

- **Step 4 Preview:** adicionar linha `MOCs: [[moc-claude-code]], [[moc-adhd]]` (ou `MOCs: none — #needs-linking`).
- **Step 5 Celebrate:** adicionar `✓ MOCs: [[moc-claude-code]], [[moc-adhd]] (2 back-refs added)` ou `⚠️ No MOC match — tagged #needs-linking`.

## Regras críticas

- **NUNCA criar MOC automaticamente.** Matching usa apenas MOCs já existentes.
- **Conservative match.** Preferir falso negativo a falso positivo — um item mal-linkado polui o MOC de forma persistente.
- **Edit, não Write**, ao atualizar MOC existente — preserva corpo verbatim.
- **Múltiplos MOCs OK.** Um item pode estar sob 2-3 MOCs. Não arbitrar "um só".
- **Skip se link já presente** — idempotente em re-runs.
- **Canais institucionais não mudam nada** — a regra de MOC é independente do source_author.
- Não existe `role_in_moc`. A única classificação é a seção do MOC onde o link vai, derivada do `type` do inbox item.

## Referências

- Template MOC: `06-system/templates/moc-template.md`
- Comando capture: `.claude/commands/life-os/capture.md` (Step 2.7)
- People flow (mesma shape, outro escopo): `.claude/rules/people.md`
- Status knowledge: `.claude/rules/status-knowledge.md`
- Roteamento: `.claude/rules/knowledge-routing.md`
