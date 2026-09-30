---
description: Code review local da branch atual contra a base, antes de abrir o PR
argument-hint: "[--base develop] [--rapido] [--full]"
---

Delegue ao subagente `lftm-review:code-reviewer` uma revisão em **modo local** do
repositório da pasta atual. Repasse a ele estes argumentos, sem interpretar: $ARGUMENTS

Quando o relatório voltar, mostre-o ao dev como veio, sem resumir e sem reescrever.
Não aplique correções por conta própria. Se o dev pedir para corrigir, corrija na
sessão principal só os achados que ele indicar, e ofereça rodar `/lftm-review:pre-pr`
de novo ao final.
