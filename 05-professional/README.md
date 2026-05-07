# 05-professional — Conteúdo de trabalho

Domínio profissional (NÃO faz parte do PARA — é separado por design). Conteúdo é gitignored — apenas READMEs e templates ficam versionados.

## Estrutura sugerida

Organize por empresa / cliente / projeto, ex:

```
05-professional/
├── companies/{company-slug}/
│   ├── projects/{project-slug}/
│   ├── meetings/
│   └── stakeholders/
└── README.md
```

Templates de placeholder em `06-system/templates/professional/` (a serem aplicados pelo `/life-os:setup`).

## Por que separado de 03-knowledge/

- `03-knowledge/` é PARA: organizado para aprendizado e retrieval de longo prazo.
- `05-professional/` é content de trabalho: organizado por contexto operacional (empresa, cliente, projeto).

Aprendizado pessoal sobre conceitos do trabalho vai em `03-knowledge/`. Tarefas e deliverables vão aqui.
