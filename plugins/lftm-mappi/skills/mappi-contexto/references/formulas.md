# Como o diagnóstico do Mappa da Vida é calculado

Use este arquivo quando alguém do time de negócio perguntar "esse número está certo?" ou reportar um "erro" no diagnóstico. A maioria desses casos é a regra funcionando como foi desenhada. Antes de tratar como bug, confira aqui a conta de cada indicador, as premissas usadas e as confusões comuns. Os exemplos usam números inventados. A linha "Fórmula no sistema" no fim de cada tópico serve só para conferência técnica no banco.

Base desta versão: banco de produção consultado em 30/11/2026 e página "Cálculos" do Confluence (versão de 26/11/2026).

## Índice

1. Visão geral: de onde vêm os números
2. Premissas fixas (valores atuais)
3. Escalas: como cada número é gravado
4. Renda e gastos (fluxo de caixa mensal)
5. Sobra mensal (capacidade de poupança) e taxa de poupança
6. Base de Segurança (reserva de emergência)
7. Sonhos
8. Endividamento
9. Score global e pilares
10. Patrimônio e distribuição patrimonial
11. Evolução patrimonial
12. Independência financeira e aposentadoria
13. Proteção (capital protegido)
14. Sucessão (ITCMD e custos do inventário)
15. Problemas conhecidos nos cálculos
16. Pedidos de mudança já discutidos (não são bugs)

---

## 1. Visão geral: de onde vêm os números

O diagnóstico junta duas coisas:

- **As respostas do formulário** do Mappa da Vida: renda, gastos, bens, investimentos, dívidas, seguros, idade e renda desejadas na aposentadoria, estado onde o cliente mora.
- **As premissas fixas** do sistema: inflação (IPCA), rentabilidade real, idade máxima das projeções, faixas do score, alíquotas de ITCMD e custos de inventário. Elas valem para todos os clientes.

Os sonhos vêm do cadastro de sonhos do cliente, não do formulário.

**Quando o diagnóstico é recalculado:**

- quando a clínica é enviada ou editada (fora do rascunho);
- quando o status do Mappa muda;
- quando um sonho é criado, editado, excluído ou marcado como conquistado;
- quando o time técnico roda um recálculo administrativo.

Pontos importantes:

- **Mappa em rascunho não é calculado.**
- **Mudar uma premissa não recalcula sozinho.** Os Mappas antigos ficam com o número antigo até o próximo evento.
- **Mappas concluídos ficam congelados.** O recálculo padrão não mexe neles. Por isso dois clientes com perfil parecido podem ter números diferentes se foram calculados em épocas diferentes.
- Algumas partes usam a **data da clínica** (sonhos) e outras usam a **data de hoje** (cards, timeline, idade do cliente). Recalcular um Mappa antigo pode mudar números mesmo sem nenhuma resposta nova.
- **Campo vazio vira zero, sem aviso.** Divisão por zero também vira zero. Se um número veio zerado, a primeira suspeita é um campo não preenchido no formulário.

---

## 2. Premissas fixas (valores atuais)

| Premissa | Valor atual | Para que serve |
| --- | --- | --- |
| Inflação (IPCA) anual | **0%** | Decisão de negócio: tudo fica em reais de hoje. |
| Rentabilidade real anual | **4% ao ano** (≈ 0,327% ao mês) | Rendimento dos investimentos em todas as projeções. |
| Idade máxima das projeções | 95 anos | Fim do gráfico de evolução patrimonial. |
| Horizonte da timeline da home | 60 meses | Quantos meses a timeline mostra. |
| Taxa de poupança mínima de referência | 20% | Comparação no "Ritmo financeiro". |
| Pesos do score global | Liquidez 40%, Acumulação 35%, Endividamento 25% | Média ponderada dos pilares. |
| Pesos da prioridade dos sonhos | Prazo 34%, Valor 33%, Progresso 33% | Divisão da sobra entre os sonhos. |
| Custos do inventário | Honorários judiciais 8%, honorários extras 3%, custas 2%, custo fixo R$ 3.000 | Estimativa de custo da sucessão. |
| ITCMD | Por estado (ver tópico 14) | Imposto sobre herança. |

**Por que o IPCA está em 0?** Se o sistema projetasse com inflação de 5% ao ano, um sonho de R$ 100 mil apareceria como um valor muito maior na data-alvo, e o cliente perderia a noção do dinheiro. Com IPCA 0, todos os valores estão em reais de hoje, e o rendimento usado é só o ganho real de 4% ao ano. Isso é intencional. Não é bug.

---

## 3. Escalas: como cada número é gravado

Muita "divergência" é só leitura de escala. Confira antes:

| Indicador | Escala gravada | Exemplo |
| --- | --- | --- |
| Score global e cada pilar | De 0 a 10 | 7,3 |
| Taxa de poupança | Em %, já multiplicada por 100 | 25 = 25% |
| Meses de reserva (pilar liquidez) | Em meses | 8 = 8 meses de gastos guardados |
| Endividamento | **Razão** (não %) | 0,7 = 70% do patrimônio |
| Distribuição patrimonial | Em % | 40 = 40% do patrimônio |
| Alíquota de ITCMD | Em % | 8 = 8% |
| Valores em dinheiro | Reais de hoje | R$ 15.000 |

**Atenção com o endividamento:** a tela mostra "0,7%" quando o valor real é 70%. É um problema de rótulo já conhecido (ver tópico 15). O cálculo está certo; o símbolo de % está errado.

---

## 4. Renda e gastos (fluxo de caixa mensal)

**O que significa:** quanto entra e quanto sai por mês no orçamento do cliente.

**Renda total** = renda ativa (salário, pró-labore) + aluguéis + royalties + outras rendas passivas.

**Gastos totais** = soma do custo de vida mensal informado:

- moradia (aluguel, financiamento da casa, condomínio, IPTU, outros);
- alimentação (supermercado, restaurantes, delivery, outros);
- educação (soma de todos os dependentes);
- saúde (plano, exames, remédios, consultas, outros);
- lazer;
- outros.

**O que NÃO entra nos gastos:** parcelas de dívidas (empréstimos, financiamentos de carro etc.) e custo de seguros. As dívidas são avaliadas à parte, no indicador de endividamento. O financiamento da casa, quando informado no bloco de moradia, entra como gasto de moradia.

**Rendas eventuais** (bônus, venda de um bem, uma renda que se repete de tempos em tempos) aparecem separadas no fluxo de caixa e como saltos na timeline. Elas não entram na renda mensal.

**Exemplo inventado:**

- Renda ativa R$ 18.000 + aluguel R$ 2.000 = **renda total R$ 20.000**.
- Moradia R$ 5.000 + alimentação R$ 3.500 + educação R$ 3.000 + saúde R$ 1.500 + lazer R$ 1.200 + outros R$ 800 = **gastos R$ 15.000**.
- Parcela do carro de R$ 2.000: não entra nos R$ 15.000.

**Confusões comuns:**

- "Os gastos estão menores do que o cliente informou." Quase sempre é porque o cliente somou as parcelas de dívida. Elas não entram.
- "A renda não bate." Rendas eventuais e recorrentes não entram na renda mensal.
- "Gastos zerados." Algum bloco do formulário ficou vazio. Campo vazio vale zero.

Fórmula no sistema: `$rendaTotal`, `$gastosTotal`, `fnRendaAtiva`, `fnRendaPassiva`

---

## 5. Sobra mensal (capacidade de poupança) e taxa de poupança

**O que significa:** quanto sobra por mês depois do custo de vida, e quanto isso representa da renda.

**A conta:**

- Sobra mensal = renda total − gastos totais.
- Taxa de poupança = sobra ÷ renda × 100.
- Acumulação anual = sobra × 12.
- Economia diária = sobra ÷ 30.

**Premissa usada:** a taxa mínima de referência é 20% da renda.

**Exemplo inventado:** renda R$ 20.000, gastos R$ 15.000. Sobra R$ 5.000 por mês. Taxa de poupança 25%, acima da mínima de 20%. Acumulação anual R$ 60.000. Economia diária ≈ R$ 166,67.

**Confusões comuns:**

- "A sobra está maior do que o cliente realmente consegue guardar." Correto pela regra atual: as parcelas de dívida **não** são descontadas da sobra. Já existe um pedido para mudar isso (tópico 16).
- "Taxa de poupança 0%, mas o cliente tem renda." Verifique se a renda foi preenchida. Sem renda, a conta divide por zero e o resultado vira 0.
- Sobra negativa é possível quando os gastos passam da renda. Nesse caso os sonhos não recebem nada.

Fórmula no sistema: `$capacidadePoupanca`, `fnTaxaPoupanca`, `fnAcumulacaoAnual`, `fnEconomiaDiaria`

---

## 6. Base de Segurança (reserva de emergência)

**O que significa:** um colchão para imprevistos, medido em meses de custo de vida.

**A conta:**

- Reserva necessária = gastos totais × meses de reserva informados no formulário.
- O que o cliente já tem conta a partir do "patrimônio para sonhos": investimentos + previdência + dinheiro em espécie. Imóveis, veículos e empresas não contam.
- Se o que ele tem cobre a reserva, a Base de Segurança está completa. O que passar da reserva fica "disponível".
- Se não cobre, o sistema calcula quantos meses de sobra são necessários para completar: falta ÷ sobra mensal, arredondado para cima.

**A reserva é preenchida antes dos sonhos.** Esses meses para completar a reserva são descontados do prazo de cada sonho. Na prática, o sonho tem menos meses para ser juntado, e o aporte mensal necessário sobe.

**Exemplo inventado:** gastos R$ 15.000 e 6 meses de reserva. Reserva necessária R$ 90.000. O cliente tem R$ 60.000 em investimentos. Faltam R$ 30.000. Com sobra de R$ 5.000, são 6 meses para completar a reserva. Um sonho com prazo de 60 meses passa a ter 54 meses úteis.

**Confusões comuns:**

- "O sonho ficou caro demais de repente." Verifique se falta reserva: os meses da reserva saem do prazo do sonho.
- "Reserva zerada." O campo de meses de reserva ou os gastos ficaram vazios.
- "O cliente tem um imóvel de R$ 1 milhão e mesmo assim falta reserva." Imóvel não conta. Só dinheiro com liquidez.

Fórmula no sistema: `fnReservaAlvo`, `$plLiquidoSonhos`

---

## 7. Sonhos

**O que significa:** quanto o cliente precisa guardar por mês para cada sonho, quanto de fato consegue destinar e quando ele vai chegar lá.

**Os sonhos recebem do que sobra.** A única fonte de aporte mensal para os sonhos é a sobra mensal (tópico 5). O "aporte disponível" é essa sobra. Rendas eventuais não entram nessa divisão.

**A conta, passo a passo:**

1. **Custo do sonho:** valor estimado. Com IPCA 0, não muda até a data-alvo.
2. **Já poupado:** o valor guardado para o sonho rende 4% ao ano desde a data da clínica. O que falta diminui com o tempo, mesmo sem novo aporte.
3. **Valor que falta** = custo − já poupado corrigido (nunca negativo).
4. **Aporte ideal:** parcela mensal que, rendendo 4% ao ano, junta o valor que falta até a data-alvo. O prazo conta a partir da data de início do sonho ou da data da clínica (a mais tarde), menos os meses da reserva, se faltar reserva.
5. **Prioridade:** cada sonho ganha uma nota que combina urgência (34%), peso no orçamento (33%) e progresso (33%), multiplicada pela prioridade informada (padrão 5).
6. **Divisão:** a sobra é dividida proporcionalmente à nota. Quando um sonho recebe todo o aporte ideal, ele trava, e o resto volta para os demais.
7. **Cobertura** = aporte recebido ÷ aporte ideal.

**Semáforo:**

| Cobertura | Status |
| --- | --- |
| 100% ou mais | Verde |
| De 75% a 99% | Amarelo |
| Abaixo de 75%, e o patrimônio disponível (acima da reserva) cobre a diferença | Vermelho |
| Abaixo de 75%, e o patrimônio disponível não cobre | Vermelho forte |

**Prazo realista vs. prazo desejado:**

- **Prazo desejado** é a data-alvo informada.
- **Prazo realista** é quando o sonho seria atingido com o aporte que ele de fato recebe, rendendo 4% ao ano. Se o aporte recebido é menor que o ideal, a data realista fica depois da desejada.
- **Percentual real:** quanto do sonho o cliente atinge na data-alvo com o aporte recebido.
- **Percentual isolado:** quanto atingiria se esse sonho recebesse toda a sobra mais as rendas eventuais. Serve para mostrar o potencial, não o plano.

**Exemplo inventado:** sonho de um carro de R$ 100.000 em 60 meses, nada poupado, reserva completa.

- Aporte ideal ≈ R$ 1.511 por mês (rendendo 4% ao ano).
- O cliente tem dois sonhos e o carro recebe R$ 1.200 da sobra.
- Cobertura ≈ 79%: **amarelo**.
- Prazo realista: cerca de 74 meses, ou seja, uns 14 meses depois do desejado.

**Status fora da divisão:**

- Sonho conquistado: "concluído".
- Data-alvo igual ou anterior à data da clínica: "vencido".
- Sonho sem data de início ou data-alvo válida: **some do diagnóstico, sem aviso**.

**Confusões comuns:**

- "O sonho está vermelho, mas o cliente tem dinheiro investido." O semáforo olha o aporte mensal, não o patrimônio. O patrimônio só separa "vermelho" de "vermelho forte".
- "O aporte ideal está maior do que o valor ÷ meses." Pode faltar reserva (meses descontados do prazo). Se a reserva está completa, o aporte ideal deveria ser um pouco **menor** que valor ÷ meses, porque o dinheiro rende.
- "A soma dos aportes dos sonhos é menor que a sobra." Normal quando todos os sonhos travaram no aporte ideal: sobra dinheiro.
- "O sonho sumiu." Data de início ou data-alvo inválida.
- "Bônus não entrou no sonho." Rendas eventuais não entram na divisão mensal. Aparecem só no percentual isolado e no gráfico de evolução.

Fórmula no sistema: `fnValorFuturoSonho`, `fnPoupancaCorrigida`, `fnValorFaltanteSonho`, `fnPMTNecessarioSonho`, `fnCoberturaAporte`, `fnStatusViabilidade`, `fnPrazoRealSonho`, `fnDuracaoSonho`

---

## 8. Endividamento

**O que significa:** quanto o cliente ainda deve, comparado ao que ele tem.

**A conta:**

- Total de dívidas = para cada dívida, parcelas restantes × valor da parcela. Depois soma tudo.
- Endividamento = total de dívidas ÷ patrimônio total.

**É o valor nominal, com juros embutidos, não o saldo devedor.** O formulário pede número de parcelas e valor da parcela, não o saldo para quitar. Por isso o total costuma ser maior que o saldo que o banco mostraria para quitação antecipada.

**As parcelas não entram nos gastos mensais.** O custo de vida considera só moradia, alimentação, educação, saúde, lazer e outros. As dívidas são avaliadas à parte, aqui.

**Escala:** é gravado como razão. 0,06 = 6%. 0,7 = 70%.

**Exemplo inventado:** financiamento do carro com 24 parcelas restantes de R$ 2.000 = R$ 48.000. Patrimônio total R$ 800.000. Endividamento = 0,06, ou seja, 6%.

**Caso especial:** se o cliente tem dívidas e patrimônio zero, o endividamento aparece como 0 e o pilar de endividamento do score fica com nota 0 (o pior).

**Confusões comuns:**

- "A tela mostra 0,7%, mas a dívida é enorme." É 70%. Problema de rótulo conhecido.
- "O total da dívida está maior que o saldo devedor." Correto pela regra: parcelas × valor da parcela incluem os juros futuros.
- "A dívida não aparece nos gastos." Correto pela regra.
- "Endividamento 0 com dívidas." Verifique se o patrimônio está zerado.

Fórmula no sistema: `$totalDividas`

---

## 9. Score global e pilares

**O que significa:** uma nota de 0 a 10 para a saúde financeira, formada por três pilares, cada um de 0 a 10.

**Score global** = liquidez × 40% + acumulação × 35% + endividamento × 25%.

**Pilar liquidez** (meses de reserva = investimentos ÷ gastos mensais):

| Meses de reserva | Nota |
| --- | --- |
| Menos de 6 | meses × 0,833 |
| De 6 a menos de 12 | 5 + (meses − 6) × 0,833 |
| 12 ou mais | 10 |

Só investimentos contam aqui. Previdência, imóveis e espécie não entram.

**Pilar acumulação** (taxa de poupança, em %):

| Taxa de poupança | Nota |
| --- | --- |
| Menos de 10% | taxa × 0,3 |
| De 10% a menos de 20% | 3 + (taxa − 10) × 0,3 |
| De 20% a menos de 30% | 6 + (taxa − 20) × 0,2 |
| 30% ou mais | 8 + (taxa − 30) × 0,1, até no máximo 10 |

**Pilar endividamento** (dívidas ÷ patrimônio):

- Nota = 10 − (endividamento ÷ 0,5) × 10, com mínimo 0.
- Sem dívida: 10. Dívida igual a 25% do patrimônio: 5. Dívida de 50% ou mais: 0.
- Dívida com patrimônio zero: 0.

**Exemplo inventado:**

- Investimentos R$ 120.000 e gastos R$ 15.000: 8 meses de reserva. Liquidez = 5 + 2 × 0,833 ≈ **6,67**.
- Taxa de poupança 25%. Acumulação = 6 + 5 × 0,2 = **7,0**.
- Endividamento 0,06. Nota = 10 − (0,06 ÷ 0,5) × 10 = **8,8**.
- Global = 6,67 × 0,4 + 7,0 × 0,35 + 8,8 × 0,25 ≈ **7,32**.

**Confusões comuns:**

- "O score não considera seguros." Correto. Hoje só existem esses três pilares. Proteção não entra.
- "O cliente tem muito patrimônio e liquidez baixa." A liquidez olha só os investimentos, não imóveis nem previdência.
- "Score 8 é bom ou ruim?" Ainda não há faixas oficiais de leitura (bom, regular, ruim). Isso está em discussão (tópico 16).

Fórmula no sistema: o score é calculado no código. As fórmulas `fnScore*` que existem no banco **não são usadas**. As faixas ficam nas premissas `config-score-*`.

---

## 10. Patrimônio e distribuição patrimonial

**O que significa:** tudo o que o cliente tem, e como está dividido.

**Patrimônio total** = imóveis + bens móveis (carros etc.) + investimentos + previdência + participação em empresas.

- É **bruto**: não desconta dívidas.
- **Não inclui dinheiro em espécie.** O dinheiro em espécie só entra no patrimônio para sonhos e reserva.

**Distribuição patrimonial:** o percentual de cada classe (imóveis, investimentos, previdência, bens móveis, empresas) sobre o patrimônio total.

**Três "patrimônios" diferentes no sistema:**

| Nome | O que soma | Onde é usado |
| --- | --- | --- |
| Patrimônio total | Imóveis + bens + investimentos + previdência + empresas | Home, endividamento, sucessão, distribuição |
| Investimentos | Só investimentos líquidos | Liquidez, independência financeira, timeline, evolução patrimonial |
| Patrimônio para sonhos | Investimentos + previdência + espécie | Reserva de emergência e sonhos |

**Exemplo inventado:** imóvel R$ 600.000, carro R$ 80.000, investimentos R$ 120.000. Patrimônio total R$ 800.000. Distribuição: imóveis 75%, bens 10%, investimentos 15%. Se o cliente tem também R$ 10.000 em espécie, o patrimônio total continua R$ 800.000.

**Confusões comuns:**

- "O patrimônio não bate com a soma do cliente." Verifique se ele contou dinheiro em espécie (não entra) ou descontou dívidas (não desconta).
- "Patrimônio diferente em telas diferentes." Pode ser um dos três conceitos acima.

Fórmula no sistema: `$patrimonioTotal`, `$totalInvestimentos`, `$plLiquidoSonhos`, `fnDistribuicao*`

---

## 11. Evolução patrimonial

**O que significa:** gráfico que projeta, ano a ano, quanto o cliente terá investido, da idade atual até os 95 anos.

**Ponto de partida:** os **investimentos**, não o patrimônio total. Imóveis, empresas e previdência não entram no gráfico.

**Antes da aposentadoria (acumulação):** a cada ano, o saldo rende 4% e recebe a sobra mensal × 12. Sonhos saem no ano da data-alvo. Rendas eventuais entram no ano em que acontecem. Saldo negativo não rende.

**Depois da aposentadoria (consumo):** a cada ano, o saldo rende 4% e paga o saque anual (ver tópico 12). O saldo nunca fica negativo: para em zero.

**A virada acontece na idade de aposentadoria desejada**, informada no formulário.

**Três linhas:**

- **Plano atual:** com os sonhos saindo.
- **Sem sonhos:** o mesmo plano, só acumulando.
- **Com aporte extra:** o aporte mensal extra necessário para chegar na meta de independência financeira na idade desejada. Se o cliente já chega lá sem extra, a linha não aparece. Nesta linha, depois da aposentadoria, o patrimônio fica parado na meta.

**Por que o patrimônio pode crescer depois da aposentadoria?** Nas linhas "plano atual" e "sem sonhos", se o rendimento do ano for maior que o saque, o saldo sobe. Isso acontece quando o cliente chega à aposentadoria com mais do que a meta.

**Exemplo inventado:** o cliente se aposenta com R$ 7.000.000 investidos e precisa sacar R$ 216.000 por ano. Rendimento de 4% = R$ 280.000. Sobra R$ 64.000 no primeiro ano, e o patrimônio cresce.

**Confusões comuns:**

- "O gráfico começa num valor menor que o patrimônio." Começa nos investimentos, não no patrimônio total.
- "O patrimônio sobe depois da aposentadoria, está errado." Não está: o rendimento supera o saque.
- "Queda brusca num ano." É um sonho saindo naquele ano.
- "Salto para cima." Renda eventual entrando.

Fórmula no sistema: calculado no código, usando `$totalInvestimentos`, `$capacidadePoupanca`, `$taxaMensal`, `$rendaFuturaAposentadoria` e `fnCapitalNecessarioIF`

---

## 12. Independência financeira e aposentadoria

**O que significa:** quanto o cliente precisa ter investido para viver de renda, e em que idade chega lá.

**Saque mensal na aposentadoria** = renda mensal desejada − projeção do INSS − renda passiva atual (aluguéis, royalties etc.). O patrimônio só precisa cobrir a diferença, porque o resto já vem do INSS e da renda passiva.

**Meta de independência financeira** = saque mensal × 12 ÷ 4%. Na prática, 25 vezes o saque anual.

- A regra é de **perpetuidade**: o cliente vive só do rendimento e o dinheiro principal nunca acaba.
- A meta de aposentadoria e a meta de independência financeira usam a mesma conta.
- A taxa usada é IPCA + rentabilidade real. Com IPCA 0, é 4% ao ano.

**Idade estimada de independência financeira:** o sistema simula mês a mês a partir dos investimentos, somando a sobra mensal, rendendo 4% ao ano e tirando os sonhos nas datas-alvo, até atingir a meta. Se não atingir até 95 anos, fica sem idade. O card compara com a idade desejada ("X anos antes/depois" ou "na idade planejada").

**Exemplo inventado:** renda desejada R$ 25.000, INSS R$ 5.000, aluguéis R$ 2.000. Saque mensal R$ 18.000. Saque anual R$ 216.000. Meta = 216.000 ÷ 0,04 = **R$ 5.400.000**.

**Confusões comuns:**

- "A meta está muito alta." É a regra de perpetuidade: 25 vezes o saque anual.
- "A meta caiu quando o cliente informou o INSS." Correto: o INSS reduz o saque.
- "A idade estimada é diferente da idade desejada." São coisas diferentes: uma é o desejo, a outra é a simulação.
- "O diagnóstico não foi gerado." Se faltar a idade desejada ou a renda desejada na aposentadoria, o cálculo inteiro falha.
- "Sem idade estimada." A simulação não atingiu a meta até os 95 anos.

Fórmula no sistema: `$saqueMensalAposentadoria`, `fnCapitalNecessarioIF`, `fnCapitalNecessarioAposentadoria`, `$taxaAnual`, `$taxaMensal`

---

## 13. Proteção (capital protegido)

**O que significa:** quanto dinheiro os seguros pagariam.

**A conta:** soma do capital segurado de todas as apólices informadas.

**Exemplo inventado:** seguro de vida de R$ 1.000.000 + seguro de invalidez de R$ 500.000. Capital protegido R$ 1.500.000.

**Confusões comuns:**

- "O custo do seguro não aparece nos gastos." Correto: seguros não entram no custo de vida.
- "A proteção não entra no score." Correto pela regra atual.
- "Capital protegido zerado." O cliente não informou apólices ou o capital segurado ficou vazio.
- Se o time perguntar se o capital protegido é suficiente, não existe hoje uma meta calculada de proteção no diagnóstico. Conferir com produtos.

Fórmula no sistema: `fnCapitalProtegido`, `$totalSegurosCapital`

---

## 14. Sucessão (ITCMD e custos do inventário)

**O que significa:** estimativa do imposto sobre herança e do custo total do inventário.

**ITCMD:**

- Usa o estado do endereço do cliente.
- A base é o **patrimônio total bruto**, incluindo previdência.
- Estados com alíquota fixa: aplica a alíquota sobre tudo.
- Estados com faixas: o sistema acha a faixa em que o patrimônio cai e aplica essa alíquota **sobre o patrimônio inteiro**. Não é um cálculo por faixas (marginal).
- Estado sem alíquota cadastrada: ITCMD aparece como "não encontrado" e entra como zero.

**Alíquotas atuais:**

| Estado | Regra |
| --- | --- |
| SP | 2% até R$ 391.625; 4% até R$ 783.250; 6% até R$ 1.566.500; 8% acima |
| RJ | 1,5% até R$ 400.000; 4% até R$ 800.000; 6% até R$ 1.600.000; 8% acima |
| PR | 1% até R$ 200.000; 2% até R$ 400.000; 4% até R$ 600.000; 8% acima |
| SC | 1% até R$ 300.000; 3% até R$ 600.000; 6% até R$ 900.000; 8% acima |
| GO | 2% até R$ 200.000; 4% até R$ 400.000; 6% até R$ 600.000; 8% acima |
| BA | 2% até R$ 150.000; 4% até R$ 300.000; 6% até R$ 600.000; 8% acima |
| RS | 0% até R$ 200.000; 3% até R$ 600.000; 6% acima |
| MS | 6% |
| MG | 5% |
| AL, AP, DF, ES, MA, MT, PB, PI, RO, RR, SE | 4% |
| RN | 3% |
| AC, AM, CE, PA, PE, TO | 2% |

**Custo total do inventário** = ITCMD + honorários judiciais (8% do patrimônio) + honorários extras (3%) + custas (2%) + R$ 3.000 fixos.

**Exemplo inventado:** cliente em SP com patrimônio total de R$ 2.000.000.

- Faixa acima de R$ 1.566.500: alíquota 8% sobre tudo = R$ 160.000.
- Honorários judiciais 8% = R$ 160.000.
- Honorários extras 3% = R$ 60.000.
- Custas 2% = R$ 40.000.
- Custo fixo R$ 3.000.
- **Total R$ 423.000.**

**Projeção de renda até a aposentadoria:** o card de sucessão também deveria mostrar quanto o cliente vai ganhar e poupar até se aposentar. Hoje ele mostra R$ 0 para todos (bug conhecido, tópico 15).

**Confusões comuns:**

- "O ITCMD está alto demais para SP." A alíquota da faixa vale sobre o patrimônio todo, não por faixa.
- "ITCMD zerado." Estado não preenchido ou não reconhecido no endereço do cliente.
- "A previdência entrou na base." Correto pela regra atual. Se isso deve mudar, está em aberto com produtos.
- "Renda ativa e poupança acumuladas R$ 0." É bug conhecido.

Fórmula no sistema: ITCMD e custos são calculados no código com as premissas `config-premissas-itcmd-*` e `config-premissas-sucessao-*`. Projeção de renda: `fnRendaAtivaAcumuladaAposentadoria`, `fnPoupancaAcumuladaAposentadoria`.

---

## 15. Problemas conhecidos nos cálculos

Estes são erros reais, já conhecidos pelo time técnico. Ao receber um relato sobre eles, confirme que já é conhecido; não precisa investigar de novo.

**Sucessão: projeção de renda até a aposentadoria sempre zerada.**
No card Sucessão, "Projeção de renda até aposentadoria" mostra R$ 0 de renda ativa acumulada e R$ 0 de poupança acumulada para todos os clientes. A conta usada divide pela inflação, e com a inflação em 0 o resultado vira zero. A correção é trocar a conta por "valor mensal × meses até a aposentadoria" e recalcular os Mappas, inclusive os concluídos. Quem corrige ainda não está definido.

**Rótulo do endividamento.**
A tela mostra o endividamento com "%" sobre um número que é razão. "0,7%" na tela significa 70% do patrimônio. O cálculo está certo; o rótulo está errado.

**Sonho com data inválida some sem aviso.**
Se o sonho não tem data de início ou data-alvo válida, ele não aparece no diagnóstico e nenhum alerta é mostrado.

**Diagnóstico não gerado sem dados de aposentadoria.**
Se faltar a idade desejada ou a renda desejada na aposentadoria, o diagnóstico inteiro falha e não é gravado.

**Campos vazios zeram resultados em silêncio.**
Não é bem um bug, mas confunde: sem renda, a taxa de poupança vira 0; sem gastos, a reserva vira 0.

---

## 16. Pedidos de mudança já discutidos (não são bugs)

Os itens abaixo são a regra funcionando como foi desenhada. Existem pedidos para mudar, e eles estão **em discussão com produtos**. Ao receber um desses relatos, explique a regra atual e diga que a mudança já está em discussão.

**Descontar as parcelas de dívida da sobra mensal.**
Hoje a sobra é renda − custo de vida. As parcelas não são descontadas, então a sobra pode parecer maior do que o cliente realmente tem para guardar e dividir entre os sonhos.

**Índice de comprometimento de renda.**
Proposta: um indicador novo = parcelas mensais ÷ renda, com alerta acima de 30%. Hoje o sistema só compara o total da dívida com o patrimônio.

**Saldo devedor no formulário.**
Hoje o formulário pede parcelas restantes e valor da parcela, e o total inclui os juros futuros. A proposta é pedir o saldo devedor para quitação, que é o valor mais próximo do real.

**Bandas de leitura do score.**
Hoje o score é um número de 0 a 10, sem faixas oficiais de interpretação (por exemplo, "ruim", "regular", "bom"). A proposta é definir essas bandas.
