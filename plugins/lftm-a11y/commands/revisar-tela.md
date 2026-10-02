---
description: Audita a acessibilidade de uma tela existente contra os Padrões Imutáveis de Acessibilidade LFTM
argument-hint: "<rota ou URL> [caminho do componente/página] [--estatico]"
---

Delegue ao subagente `lftm-a11y:a11y-reviewer` uma auditoria de acessibilidade da tela
indicada. Repasse a ele estes argumentos, sem interpretar: $ARGUMENTS

Quando o relatório voltar, mostre-o ao dev como veio, sem resumir e sem reescrever.
Não aplique correções por conta própria. Se o dev pedir para corrigir, corrija na
sessão principal só os achados que ele indicar, e ofereça rodar `/lftm-a11y:revisar-tela`
de novo ao final.
