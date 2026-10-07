---
description: Audita a estrutura de pastas e nomenclatura do projeto atual contra os Padrões LFTM
---

Execute a skill `lftm-structure:file-structure-lftm` no projeto da pasta atual.

Siga os passos na ordem definida pela skill: detecção automática → verificações manuais → apresentação de desvios numerados → análise de blast radius → aplicar somente os fixes aprovados pelo dev → validação com build.

Não aplique nenhum fix sem aprovação explícita do dev. Após os fixes aprovados, rode o build; corrija somente falhas causadas por esses fixes e reporte falhas preexistentes, de ambiente ou fora do escopo como validação inconclusiva.
