# .githooks/

Git hooks **opt-in, maintainer-side**. Não são instalados automaticamente — o
clone do usuário final nunca depende deles (SPEC §7: o user não roda scripts).

## pre-commit

Roda `scripts/audit-personal-data.sh` antes de cada commit e **bloqueia** o
commit (exit ≠ 0) se detectar qualquer dado pessoal — refs nominais, paths
absolutos, ou emails/OAuth tokens em `.obsidian/plugins/*/data.json`.

## Ativar (maintainer)

```bash
git config core.hooksPath .githooks
```

A partir daí todo `git commit` neste repositório roda o audit primeiro.

Para desativar:

```bash
git config --unset core.hooksPath
```

## Notas

- O hook é apenas uma rede de segurança local. O gate de release **de verdade**
  é rodar `bash scripts/audit-personal-data.sh` manualmente antes de tag/push.
- Não use `git commit --no-verify` para pular o audit sem aprovação explícita
  (SPEC §7 NEVER).
