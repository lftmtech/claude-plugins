---
description: Audita a estrutura de pastas e nomenclatura do projeto atual contra os Padrões LFTM
---

Execute a skill `lftm-structure:file-structure-lftm` no projeto da pasta atual.

Siga os passos na ordem definida pela skill: detecção automática → verificações manuais → apresentação de desvios numerados → análise de blast radius → aplicar somente os fixes aprovados pelo dev → validação com build.

Não aplique nenhum fix sem aprovação explícita do dev. Não encerre a tarefa enquanto o build não passar limpo.
