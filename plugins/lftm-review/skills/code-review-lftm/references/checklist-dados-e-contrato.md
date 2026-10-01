# Checklist — dados, contrato e escopo

Critérios que linter e testes de unidade raramente pegam. Valem para qualquer stack e
são o mínimo de toda revisão de PR que toca persistência, contrato ou migração.
Cada item vira achado só com divergência verificada; o que está certo não é comentado.

## Aderência à spec
Spec = o contrato citado no card ou no PR (OpenAPI, página Confluence), depois o PRD e
as decisões registradas. Confira:
- nome de campo, valor e casing de enum, tipo, nulabilidade e default;
- status HTTP (422 de validação, 404 de recurso inexistente) e envelope de erro;
- opcional × obrigatório: o que a spec chama de opcional não pode lançar quando ausente.

## Persistência
- **Valor canônico gravado:** o casing e o formato que a coluna usa (`'AAI'`, não `Aai`).
  Conversor do ORM e SQL cru (EF × Dapper) precisam gravar e ler o mesmo valor.
- **`NULL` explícito × `DEFAULT` × `NOT NULL`:** parâmetro nulo no INSERT não aciona o
  `DEFAULT` e quebra a coluna `NOT NULL`. Confira todo caminho que cria a linha.
- **Backfill do legado:** linhas antigas têm o valor que a spec manda, e a consulta
  "sem filtro" não vira predicado (`all` ≠ `IN (...)`).

## Scripts SQL
- Idempotentes: rodar duas vezes não falha nem duplica.
- UP e DOWN não podem estar ativos no mesmo arquivo: executar o script desfaz a mudança.
- Cobrem todas as tabelas e réplicas afetadas (views blue/green, tabelas espelho).
- Quem aplica é manual por ambiente? Então o script é a fonte, não a migração do ORM.

## Ausente, nulo e preservar
- PUT/PATCH com campo omitido **preserva** o valor atual; não zera nem lança.
- Campo opcional tem default definido na spec e aplicado no servidor.
- Valor inválido de enum ou binding responde o status da spec dentro do envelope, não o
  erro padrão do framework.

## Caminhos que passam pela mudança
Mudança de schema ou de contrato afeta quem não foi tocado: cadastro manual, importação
por planilha, importação por posição, clone, jobs. Liste os criadores da entidade e
confira cada um.

## Escopo e PRs vizinhos
- O que o PR deveria entregar vem do card (descrição, "Pronto quando", fora de escopo).
  Divergência que é de **outro card** não é achado deste PR.
- Mesmo arquivo, enum ou migração criado em dois PRs de branches separadas: aponte o
  conflito e a ordem de merge no PR que chega depois.
