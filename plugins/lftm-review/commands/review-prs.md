---
description: Revisa PRs abertos no GitHub (review inline, veredito e merge quando aprovado)
argument-hint: "[owner/repo | número do PR] [--base develop]"
---

Delegue ao subagente `lftm-review:code-reviewer` uma revisão em **modo PR**.
Alvo e opções: $ARGUMENTS

- Alvo com **PR específico** (URL ou número): **revisão pontual** (`modo-pr.md` §8).
- Sem alvo, ou só `owner/repo`: fila de todos os PRs abertos contra a base, com o
  repositório da pasta atual quando não houver `owner/repo`.
- Em qualquer um dos dois, o comentário inline segue **sempre** o formato de
  `formato-saida.md` §2 (`**[Alta|Média|Baixa] Título**`, bloco de sugestão quando a
  correção é literal). O `post_review.py` recusa o que fugir disso.
Mostre a mensagem final do agente como veio.
