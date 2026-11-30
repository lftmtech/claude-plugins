# Consultas ao banco do Mappi

Como olhar o caso concreto: um Mappa, um cliente, uma franquia. Só leitura, só as views do schema `suporte` (as tabelas não são visíveis para o time de negócio).

Rodar sempre pelo script da skill, nunca por outro meio:

```
python "<pasta da skill>/scripts/consulta.py" "SELECT ... FROM suporte.<view> ..."
```

No macOS/Linux, `python3`. Para listas grandes: `--limite 1000` (máximo 2000). Para ver as colunas de todas as views: `--views`.

## Antes de consultar

- **Peça o link do Hub** quando a dúvida for sobre um Mappa. Vale o link de qualquer um dos dois Hubs: os dois terminam em `.../client/<cliente_id>/clinic/<mappa_id>`. Com ele não precisa buscar por nome.

## Os dois links de um Mappa

| Para quem | Hub | Modelo | Coluna |
| --- | --- | --- | --- |
| Franqueado | Hub da Mappi | `https://hub.mappibrasil.com.br/planner/clinics/follow-up/client/<cliente_id>/clinic/<mappa_id>` | `link_hub` |
| Time da Mappi e Pedro (consulta) | Hub da Lifetime | `https://hub.lftm.com.br/mappi/analysis/client/<cliente_id>/clinic/<mappa_id>` | `link_time` (a consulta monta) |

Para quem pergunta (time da Mappi) e no encaminhamento ao Pedro, mande o `link_time`. Mande o `link_hub` só quando a resposta for para repassar ao franqueado.
- **Sem link, busque pelo que a pessoa tiver**: nome (com `LIKE`), e-mail, telefone ou CPF. Se vierem vários, mostre a lista curta (nome, franquia, data) e peça para escolher.
- **Consulte o mínimo** para responder. Não traga CPF, e-mail ou telefone se a pergunta não pede.
- **Na resposta, nada de SQL, nome de view ou de coluna.** Diga o que encontrou em linguagem de negócio.

## Escalas e pegadinhas

| Coluna | Como vem | Como falar |
| --- | --- | --- |
| `score_*` | 0 a 10 | "nota 6,4 de 10" |
| `taxa_poupanca` | Já em % (0 a 100) | "poupa 12% da renda" |
| `endividamento` | Razão dívidas ÷ patrimônio (0,7 = 70%) | "as dívidas equivalem a 70% do patrimônio". A tela hoje mostra "0,7%": problema conhecido de rótulo. |
| `total_dividas` | Parcelas restantes × valor da parcela (com juros, não é saldo devedor) | ver `formulas.md` |
| `*_brt` | Horário de Brasília | — |
| `status` do Mappa | Rascunho, Em andamento, Diagnóstico pronto, Concluído, Recusado | — |
| `status` da oportunidade | Na fila, Criada no Sugar, Ignorada | Só "Criada no Sugar" tem link no Sugar |
| `iara_processando_ha_min` | Minutos desde que a análise da Iara começou, quando ainda está processando | Acima de ~15 min, a análise provavelmente falhou: encaminhar |

Indicadores vazios (`NULL`) significam que o Mappa ainda não tem diagnóstico.

## As views

| View | Uma linha por | Para quê |
| --- | --- | --- |
| `suporte.clientes` | Cliente ou lead | Buscar pessoa, listar clientes de uma franquia, lead duplicado, etapa do cadastro, status do último Mappa, assinatura |
| `suporte.mappas` | Mappa | Status, links do Mappa (ver "Os dois links de um Mappa"), situação da Iara, indicadores do diagnóstico |
| `suporte.mappa_respostas` | Campo respondido de um Mappa | Conferir o que foi preenchido (sem dados de saúde) |
| `suporte.mappa_diagnostico_completo` | Mappa | Diagnóstico inteiro, para o que os indicadores não cobrem (ex.: sonhos item a item, linha do tempo) |
| `suporte.mappa_historico` | Mudança de status ou recusa | Linha do tempo do Mappa e justificativas de recusa |
| `suporte.sonhos` | Sonho | Sonhos do cliente, valores, datas, prioridade |
| `suporte.melhorias` | Melhoria da Iara | O que a Iara recomendou na análise mais recente |
| `suporte.oportunidades_sugar` | Oportunidade | O que foi para o Sugar, o que travou e por quê, e o link da oportunidade no Sugar |
| `suporte.pagamentos` | Pagamento | Aprovado, recusado, expirado, cupom usado, motivo da falha |
| `suporte.assinaturas` | Assinatura | Situação, vencimento, renovação automática |
| `suporte.cupons` | Cupom | Desconto, limite e quantas vezes foi usado |
| `suporte.franquias` | Franquia | CNPJ, início de contrato, recebedor no Pagar.me, contagens |
| `suporte.usuarios_hub` | Usuário do Hub | Papéis, tentativas de login, bloqueio |
| `suporte.formulas` | Fórmula do motor | A conta que está valendo hoje |
| `suporte.parametros` | Premissa | IPCA, taxas, meses de reserva, ITCMD por estado |
| `suporte.metas_app_cliente` | Cliente do app | Simulador de aposentadoria do app do cliente |

## Consultas prontas

### Um Mappa pelo link do Hub

```sql
SELECT cliente, franquia, planejador, status, criado_brt, atualizado_brt,
       iara_status, iara_erro, iara_processando_ha_min, melhorias, recusas,
       LOWER(CONCAT('https://hub.lftm.com.br/mappi/analysis/client/', cliente_id,
                    '/clinic/', mappa_id)) AS link_time, link_hub
FROM suporte.mappas
WHERE mappa_id = '<mappa_id do link>'
```

### Os números do diagnóstico de um Mappa

```sql
SELECT receita_mensal, despesas_mensais, sobra_mensal, capacidade_poupanca_mensal,
       taxa_poupanca, reserva_necessaria, reserva_atual, reserva_faltante,
       meses_para_completar_reserva, aporte_disponivel_sonhos,
       patrimonio, total_dividas, endividamento,
       score_global, score_liquidez, score_acumulacao, score_endividamento,
       idade_atual, idade_aposentadoria, meta_independencia, patrimonio_pico_aposentadoria,
       capital_protegido, patrimonio_sucessao, itcmd_uf, itcmd_aliquota,
       itcmd_imposto_estimado, custos_sucessao
FROM suporte.mappas
WHERE mappa_id = '<mappa_id>'
```

### O que foi respondido em um bloco do formulário

Os campos seguem o padrão `<etapa>-<bloco>-<campo>`. Etapas: `mapping` (identificação), `followUp` (renda e gastos), `planning` (patrimônio e proteção), `purpose` (sonhos), `independence` (aposentadoria).

```sql
SELECT campo, valor
FROM suporte.mappa_respostas
WHERE mappa_id = '<mappa_id>' AND campo LIKE 'followUp-%'
ORDER BY campo
```

Dívidas e parcelas: `followUp-expenses-debts`. Reserva: `followUp-expenses-emergencyReserveMonths`. Investimentos: `planning-assets-investments`.

### Um trecho do diagnóstico completo

```sql
SELECT JSON_QUERY(diagnostico_json, '$.home.sonhos') AS sonhos
FROM suporte.mappa_diagnostico_completo
WHERE mappa_id = '<mappa_id>'
```

Blocos: `$.home` (cards, sonhos, linha do tempo), `$.diagnosis` (score, evolução patrimonial, linha do tempo), `$.analysis` (ritmo financeiro, distribuição patrimonial, fluxo de caixa), `$.succession` (sucessão, ITCMD, custos).

### Histórico e recusas de um Mappa

```sql
SELECT quando_brt, evento, detalhe
FROM suporte.mappa_historico
WHERE mappa_id = '<mappa_id>'
ORDER BY quando_brt
```

### Buscar uma pessoa

```sql
SELECT cliente_id, nome, tipo, etapa_cadastro, franquia, planejador,
       cadastrado_brt, status_ultimo_mappa
FROM suporte.clientes
WHERE nome LIKE '%<parte do nome>%'
   OR email = '<email>'
   OR telefone LIKE '%<últimos dígitos>%'
   OR REPLACE(REPLACE(cpf,'.',''),'-','') = '<cpf só números>'
```

"Não consigo criar o lead": se a busca acha a pessoa, ela já existe (talvez em outra franquia), e o sistema não deixa duplicar.

### Clientes de uma franquia

```sql
SELECT nome, tipo, etapa_cadastro, planejador, cadastrado_brt,
       virou_cliente_brt, mappas, status_ultimo_mappa, assinatura_valida_ate
FROM suporte.clientes
WHERE franquia LIKE '%<franquia>%'
ORDER BY cadastrado_brt DESC
```

### Clientes que pagaram e ainda não concluíram o Mappa

```sql
SELECT c.nome, c.franquia, c.planejador, c.virou_cliente_brt,
       c.mappas, c.status_ultimo_mappa
FROM suporte.clientes c
WHERE EXISTS (SELECT 1 FROM suporte.pagamentos p
              WHERE p.cliente_id = c.cliente_id AND p.status = 'Aprovado')
  AND NOT EXISTS (SELECT 1 FROM suporte.mappas m
                  WHERE m.cliente_id = c.cliente_id AND m.status = 'Concluído')
ORDER BY c.franquia, c.virou_cliente_brt
```

Inclui quem pagou com cupom de 100% (cortesia). Se a pessoa quiser só quem **nem começou** o Mappa, troque o `NOT EXISTS` por `c.mappas = 0`. Pergunte qual dos dois ela quer quando não estiver claro. Para uma franquia só, acrescente `AND c.franquia LIKE '%<franquia>%'`.

### Mappas de uma pessoa

```sql
SELECT mappa_id, status, criado_brt, iara_status,
       LOWER(CONCAT('https://hub.lftm.com.br/mappi/analysis/client/', cliente_id,
                    '/clinic/', mappa_id)) AS link_time, link_hub
FROM suporte.mappas
WHERE cliente_id = '<cliente_id>'
ORDER BY criado_brt DESC
```

### Melhorias e oportunidades de um Mappa

```sql
SELECT ordem, prioridade, produto, titulo, valor_sugerido
FROM suporte.melhorias WHERE mappa_id = '<mappa_id>' ORDER BY ordem
```

```sql
SELECT produto_id, status, tentativas, ultimo_erro, entrou_na_fila_brt, ultima_tentativa_brt,
       'https://lftm.sugarondemand.com/#Opportunities/' + sugar_oportunidade_id AS link_sugar
FROM suporte.oportunidades_sugar WHERE mappa_id = '<mappa_id>'
```

### Oportunidades de um cliente ou de uma franquia

```sql
SELECT cliente, franquia, produto_id, status, ultimo_erro, entrou_na_fila_brt,
       'https://lftm.sugarondemand.com/#Opportunities/' + sugar_oportunidade_id AS link_sugar
FROM suporte.oportunidades_sugar
WHERE cliente LIKE '%<nome>%'
ORDER BY entrou_na_fila_brt DESC
```

Para uma franquia, troque o filtro por `franquia LIKE '%<franquia>%'`.

**Link da oportunidade:** sempre que falar de uma oportunidade que já está no Sugar, mande o link (`link_sugar`), no formato `https://lftm.sugarondemand.com/#Opportunities/<id da oportunidade>`. O link só existe quando o status é "Criada no Sugar"; "Na fila" e "Ignorada" ainda não têm oportunidade lá, e `link_sugar` vem vazio.

Erro com "Contact" ou "account": o cliente não está como contato com conta no Sugar (por exemplo, ainda é Lead lá). Isso se resolve no Sugar, ver `o-que-voce-resolve.md`.

### Franquia que não aparece no Pagar.me

```sql
SELECT franquia, cnpj, cnpj_com_14_digitos, inicio_contrato,
       recebedor_criado_pagarme, recebedor_sincronizado_brt
FROM suporte.franquias
WHERE franquia LIKE '%<franquia>%'
```

O banco só mostra parte do cadastro. Titular da conta (até 29 caracteres), dados bancários e dados do sócio principal ficam no Sugar: ver `duvidas-comuns.md`.

### Pagamentos e assinatura de um cliente

```sql
SELECT status, origem, valor, parcelas, cupom, motivo_falha, criado_brt, pago_brt, recusado_brt
FROM suporte.pagamentos WHERE cliente_id = '<cliente_id>' ORDER BY criado_brt DESC
```

```sql
SELECT situacao, valor, duracao_meses, renovacao_automatica, ativada_brt, vence_brt
FROM suporte.assinaturas WHERE cliente_id = '<cliente_id>'
```

### Login de um usuário do Hub

```sql
SELECT nome, franquia, papeis, tentativas_login_falhas, bloqueado_agora,
       bloqueado_ate_brt, login_microsoft
FROM suporte.usuarios_hub WHERE nome LIKE '%<nome>%' OR email = '<email>'
```

### A conta que está valendo para um indicador

```sql
SELECT chave, nome, descricao, expressao
FROM suporte.formulas WHERE nome LIKE '%<assunto>%' OR descricao LIKE '%<assunto>%'
```

```sql
SELECT chave, descricao, valor FROM suporte.parametros WHERE descricao LIKE '%<assunto>%'
```

Use para confirmar a regra; explique em palavras, nunca cole a expressão na resposta.

## Quando a consulta falha

| Mensagem | O que fazer |
| --- | --- |
| `ERRO_INSTALACAO` | Seguir `instalacao.md` (uma vez por máquina) |
| `ERRO_CONEXAO` | Fora da rede da Lifetime, ou conta fora do grupo de acesso. Responda só com a regra e diga que não deu para conferir o caso. |
| `BLOQUEADO` | A consulta tentou algo fora do permitido. Reescreva usando só `suporte.<view>`, ligando views com `JOIN` (junção por vírgula, `FROM a, b`, é recusada). Nunca tente contornar. |
| `ERRO_CONSULTA: Invalid object name 'suporte...'` | A view mudou depois de um release. Encaminhar ao Pedro. |
| `ERRO_CONSULTA: Invalid column name ...` | Coluna com nome errado. Confira com `--views` e refaça. |
| `ERRO_CONSULTA` (outros) | Erro de escrita da consulta. Corrija e tente de novo; se persistir, responda só com a regra. |
| `ERRO_USO` | Parâmetro do script errado (ex.: `--limite` sem número). Corrija a chamada. |
