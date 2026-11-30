# Regras de negócio da Mappi

Este arquivo reúne as regras de negócio do produto Mappi em linguagem simples. Ele serve para responder perguntas do time de negócio da Mappi sem depender do time de produtos. As regras foram conferidas contra o sistema em produção em novembro de 2026. Quando uma regra ainda está em aberto, o texto diz "Ainda não definido: encaminhar ao Pedro". Nesses casos, não responda com suposição.

Os exemplos com números são inventados. Servem só para ilustrar a regra.

## Índice

1. O que é a Mappi e o modelo de negócio
2. Jornada: de lead a cliente
3. Mappa da Vida: ciclo de vida e status
4. O formulário do Mappa (as cinco etapas MAPPI)
5. Sonhos
6. Iara e melhorias
7. Melhorias viram oportunidades no Sugar
8. Franquias e franqueados
9. Assinatura, pagamento e renovação
10. Cupons
11. Divisão do dinheiro (split 90/10)
12. Frentes em andamento: Omie e prova de vida
13. Regras em aberto (encaminhar ao Pedro)

---

## 1. O que é a Mappi e o modelo de negócio

- A Mappi é uma plataforma de planejamento financeiro. O produto central é o **Mappa da Vida**: um retrato da vida financeira do cliente (quanto ganha, gasta, tem, deve, sonha e quer na aposentadoria).
- A partir do Mappa, o sistema calcula um diagnóstico: evolução do patrimônio, idade da independência financeira, se cada sonho cabe no plano, score de saúde financeira e sucessão.
- **Missão:** democratizar o planejamento financeiro. O foco são pessoas de renda menor, que nunca tiveram acesso a planejamento. Mas o produto serve para qualquer pessoa.
- **Tese:** a vida financeira funciona como um GPS. O cliente diz o destino (os sonhos), a Mappi calcula a rota e, quando a vida muda, recalcula.
- **Frase usada com os franqueados:** a tecnologia faz a conta, o franqueado faz a conexão.

### Estrutura

- A Lifetime é dona da Mappi.
- A Mappi é uma franqueadora. Os franqueados são ligados só à Mappi.
- O papel do franqueado é fazer o Mappa da Vida com os clientes dele.
- O franqueado tem leads. Quando o lead compra o Mappa da Vida, ele vira cliente por um ano.

### Fontes de receita

| Fonte | Como funciona | Situação |
| --- | --- | --- |
| Taxa de franquia | O franqueado paga cerca de R$ 15 mil para comprar a franquia. | Não vale para os primeiros franqueados. |
| Mappa da Vida | Assinatura de R$ 19,90 por mês, por 12 meses. O franqueado fica com 90% e a Mappi com 10% (royalties). | Em produção. |
| Produtos financeiros | As contas dos clientes são contas Lifetime. Seguros, consórcios e investimentos ficam ligados a essa conta. A receita é da Mappi, e parte vai para o franqueado. | O percentual que vai para o franqueado ainda não foi definido. |

**Por que é assim:** a Mappi está nascendo. Os primeiros franqueados são também os primeiros usuários de verdade, por isso não pagaram taxa de franquia.

### Decisões que diferenciam o diagnóstico

Estas regras são da Mappi, não são padrão de mercado. Ajudam a explicar "por que o número saiu assim".

- **Tudo em reais de hoje.** O diagnóstico não projeta inflação. Por que é assim: com inflação, um sonho de R$ 100 mil vira milhões na data-alvo e o cliente perde a noção do dinheiro.
- **Viver de renda para sempre.** A meta de aposentadoria é ter um patrimônio cujo rendimento paga a renda desejada, sem gastar o principal. Exemplo: para sacar R$ 2.000 por mês, a meta é R$ 2.000 × 12 ÷ 4% = R$ 600 mil.
- **O patrimônio só cobre a diferença.** A renda desejada é descontada do INSS e da renda passiva. Exemplo: quer R$ 5.000, tem R$ 1.500 de INSS e R$ 500 de aluguel. O patrimônio precisa cobrir R$ 3.000.
- **Independência só com dinheiro investido.** Casa, carro e empresa entram no patrimônio total, mas não contam para a independência financeira. Por que é assim: a casa onde o cliente mora não paga a aposentadoria.
- **Dívida pelo que falta pagar.** Conta o número de parcelas restantes vezes o valor da parcela. Exemplo: faltam 10 parcelas de R$ 300, a dívida é R$ 3.000.
- **Sonho que não cabe fica vermelho.** O sistema não refaz o plano para salvar um sonho. Por que é assim: o diagnóstico mostra a realidade, e a conversa com o planejador decide o que ceder.
- **A idade que o cliente escolheu manda no gráfico.** A virada de "juntar" para "gastar" no gráfico acontece na idade de aposentadoria escolhida pelo cliente. A idade calculada da independência é só um indicador.

---

## 2. Jornada: de lead a cliente

### Lead e cliente

- Todo cadastro começa como **lead**. Vira **cliente** quando paga o Mappa da Vida.
- O CPF identifica a pessoa. Só existe um cliente ativo por CPF.
- **O lead sempre nasce no app da Mappi, nunca no Sugar.** O sistema cria o lead no Sugar, já ligado ao franqueado. Quando o lead paga, o sistema o converte em cliente (Contact) no Sugar.

### Como o lead entra

| Caminho | O que acontece |
| --- | --- |
| Link do franqueado (pré-cadastro) | O lead já nasce ligado ao franqueado e à franquia do link. |
| Cadastro feito pelo franqueado no Hub | A franquia é a do franqueado que fez o cadastro. |
| Cliente se cadastra sozinho no app | O cliente cria o próprio login e escolhe o planejador. |

- **Dado repetido no link do franqueado:** se o CPF, o e-mail ou o telefone já existem, o cadastro é recusado com uma mensagem genérica. Por que é assim: a mensagem genérica evita revelar que aquela pessoa já tem cadastro.

### As três etapas do cadastro

1. **Planejador:** definir quem é o planejador do cliente.
2. **Pagamento:** pagar o Mappa da Vida.
3. **Concluído:** pagamento aprovado. O lead vira cliente.

- Sem planejador definido, o pagamento não começa. O cliente volta para a etapa de escolher o planejador.
- Números em 27/11/2026 (incluem cadastros de teste): 369 leads parados na escolha do planejador, 41 que começaram o pagamento e 28 clientes.

### Depois do cadastro: a jornada com o franqueado

1. O cliente chega como lead e entra na carteira do franqueado.
2. O franqueado monta o Mappa com o cliente, em reunião.
3. Ao enviar o Mappa, o sistema calcula o diagnóstico e a Iara devolve as melhorias.
4. O franqueado revisa. Pode recusar a análise da Iara ou concluir o Mappa.
5. Na conclusão, as melhorias viram oportunidades no Sugar.
6. Acompanhamento: na tela inicial do Hub, o franqueado vê clientes, Mappas por status, patrimônio em gestão, receita e quem ainda está sem Mappa.

**Por que é assim:** a Mappi quer ser o escritório do franqueado. Clientes, leads, Mappas e resultados ficam no mesmo lugar, sem planilha paralela.

---

## 3. Mappa da Vida: ciclo de vida e status

O Mappa da Vida é o que o cliente compra. Na prática, é o formulário que o franqueado preenche com o cliente na reunião.

### Os status

| Status | O que significa | O que permite |
| --- | --- | --- |
| Rascunho | Formulário salvo sem enviar. | Editar à vontade. Não tem cálculo, não vai para a Iara e não grava os sonhos. |
| Em andamento | Formulário enviado. Diagnóstico calculado, esperando a Iara. | Esperar a análise da Iara. Também volta para cá quando o franqueado recusa a análise. |
| Diagnóstico pronto | A Iara devolveu as melhorias. | Editar (cada edição recalcula e reenvia para a Iara), recusar a análise da Iara ou concluir. |
| Concluído | O franqueado concluiu o Mappa. | Nada. O Mappa fica congelado para sempre. |
| Recusado | Recusa do Mappa inteiro. | Existe no sistema, mas não é usado hoje. Nenhum Mappa está nesse status. |

### Mudanças de status permitidas

| De | Para |
| --- | --- |
| Rascunho | Em andamento |
| Em andamento | Diagnóstico pronto |
| Diagnóstico pronto | Em andamento (recusa da análise da Iara) ou Concluído |
| Concluído | Nenhum. É definitivo. |

### O que acontece ao enviar o Mappa

Ao enviar, o sistema faz quatro coisas de uma vez:

1. Grava os sonhos do formulário.
2. Calcula o diagnóstico.
3. Manda o Mappa para a Iara.
4. Marca o franqueado como responsável pelo cliente.

### Concluído é definitivo

- O Mappa concluído não pode ser editado nem reaberto.
- Se o franqueado concluiu com erro, a correção é fazer um Mappa novo.
- Por que é assim: o Mappa concluído é o que o cliente vê e o que gerou as oportunidades no Sugar. Ele precisa ficar como foi entregue.

### Mappa novo vem preenchido com o anterior

- Quando o franqueado cria um Mappa novo para um cliente, o formulário já vem com as respostas do último Mappa.
- Por que é assim: cada Mappa novo é uma atualização da vida do cliente, não um começo do zero (a ideia do GPS que recalcula a rota).
- Exemplo: o cliente fez o Mappa em março com renda de R$ 4.000. Em setembro mudou de emprego. O franqueado abre um Mappa novo, que já vem com tudo de março, e só troca a renda para R$ 5.500.
- Não existe limite de Mappas por ano de assinatura.

### O que o cliente vê no app

- O cliente vê só o **último Mappa concluído**.
- Enquanto o Mappa novo está em rascunho, em andamento ou com diagnóstico pronto, o cliente continua vendo o anterior. Se for o primeiro Mappa, ele não vê nada até a conclusão.
- Exemplo: o cliente tem um Mappa concluído em maio. Em outubro o franqueado começa um novo e deixa em diagnóstico pronto. O cliente continua vendo o de maio até o de outubro ser concluído.

### Recusa da análise da Iara

Existem dois tipos de recusa no sistema. Só um é usado.

- **Recusar a análise da Iara (o usado):** o franqueado não concorda com as melhorias e escreve o motivo. O Mappa volta para "Em andamento". O motivo vai para a Iara refazer a análise. A recusa fica em aberto até a Iara devolver a análise nova. É o único botão de recusa do app.
- A recusa vale para a análise inteira, não para uma melhoria isolada.
- **Recusar o Mappa inteiro:** existe no sistema, mas não acontece hoje.
- Exemplo: a Iara sugeriu um seguro de vida, mas o cliente acabou de contratar um. O franqueado recusa a análise e escreve "cliente já tem seguro de vida contratado em novembro". A Iara gera uma lista nova de melhorias.

### Toda edição recalcula

- Qualquer edição no Mappa ou nos sonhos recalcula o diagnóstico e manda o Mappa de novo para a Iara, que recomeça a análise.

### Números de produção (27/11/2026)

- 62 Mappas de 20 clientes (incluem clientes de teste): 53 concluídos, 6 com diagnóstico pronto, 2 em andamento, 1 rascunho, 0 recusados. 15 recusas da análise da Iara. Primeiro Mappa: 29/07/2026.

---

## 4. O formulário do Mappa (as cinco etapas MAPPI)

O formulário segue a conversa da reunião em cinco etapas. As iniciais formam MAPPI.

| Etapa | O que coleta |
| --- | --- |
| **M**apeamento | Quem é o cliente e a família. |
| **A**companhamento | Renda e gastos. |
| **P**lanejamento | Patrimônio e proteção (seguros e saúde). |
| **P**ropósito | Sonhos. |
| **I**ndependência | Aposentadoria. |

- O formulário é um só para todos. Mudar um campo, uma opção ou um texto de ajuda é pedido ao dono do produto e feito pelo time de dev, sem precisar de versão nova do app.

### Mapeamento

- Obrigatórios: cliente, ID do Sugar, CPF, data de nascimento, estado civil, ocupação e endereço completo (CEP, rua, cidade e UF).
- "Principal responsável financeiro da família" já vem marcado como sim.
- Família: cônjuge (com regime de casamento), filhos, dependentes (pais, avós, irmãos, outros) e pets. Essas pessoas aparecem depois como opção em "de quem é a educação" e em "titular" de um bem.
- A idade do cliente, calculada pela data de nascimento, é a base de toda a projeção.

### Acompanhamento

- Gastos por categoria. Moradia, alimentação e saúde são obrigatórias. O franqueado pode informar só o total ou detalhar item por item.
- Educação por pessoa: valor mensal e até quando será pago. Depois dessa data, o gasto sai da projeção. Exemplo: escola de R$ 800 até dez/2030. A partir de 2031, esse gasto some da conta.
- Reserva de emergência: quantos meses de gasto guardar. Padrão: 6 meses.
- Dívidas e parcelamentos: entram pelo que falta pagar (parcelas restantes × valor da parcela).
- Renda ativa líquida é obrigatória. Para renda variável, a orientação é usar a média dos últimos 6 meses.
- Renda passiva (aluguéis, royalties) e renda esporádica (bônus, 13º, venda de bem, herança). A esporádica pode ser pontual ou recorrente.

### Planejamento

- Patrimônio: imóveis, bens, investimentos, empresas, previdência e dinheiro em espécie. Cada item tem um titular (o cliente ou alguém da família).
- **A previdência fica separada dos investimentos.** Por que é assim: para a Iara conseguir analisar portabilidade de previdência.
- Proteção: seguros, com valor mensal e capital segurado.
- Saúde: altura e peso são obrigatórios. Servem para o IMC e para dimensionar o seguro. Antecedentes e histórico de saúde também ajudam na recomendação de seguros.

### Independência

- Idade desejada para aposentar. Padrão: 65 anos.
- Renda mensal desejada (obrigatória).
- Projeção do INSS, que é descontada da meta de aposentadoria.

---

## 5. Sonhos

Cada sonho tem tipo, nome, valor total, quanto do patrimônio atual já vai para ele, data de início da poupança, data de realização, prioridade (padrão 5), descrição e se já foi realizado.

- **O sonho é do cliente, não do Mappa.** Ele passa de um Mappa para o outro. Também pode ser cadastrado ou editado fora do formulário.
- **Rascunho não grava sonho.** Os sonhos só são gravados quando o Mappa é enviado.
- **Ao enviar o Mappa:** se já existe um sonho com o mesmo nome e a mesma data de realização, ele é atualizado. Se não existe, é criado.
- **Tirar o sonho do formulário não apaga o sonho.** Para apagar, é preciso usar a ação de excluir sonho.
  - Exemplo: o cliente tinha o sonho "Viagem Europa". O franqueado apaga a linha no Mappa novo e envia. O sonho continua existindo. Só some se o franqueado usar "excluir sonho".
- **Nome repetido é ignorado.** Se o cliente já tem um sonho com o mesmo nome (mas outra data), o sonho do formulário não é gravado.
  - Exemplo: o cliente tem "Carro novo" para 2027. O franqueado cadastra no formulário outro "Carro novo" para 2029. O segundo é ignorado. Para ter os dois, use nomes diferentes, como "Carro novo 2029".
- **Data de início da poupança:** se o franqueado não preencher, o app usa a data do dia do envio.
- **Sonho realizado:** marcar "Sonho realizado" muda o sonho para realizado. Desmarcar volta para ativo.
- **Prioridade:** define o peso do sonho na divisão do dinheiro que o cliente consegue poupar entre os sonhos.
  - Exemplo: o cliente poupa R$ 1.000 por mês e tem dois sonhos. O sonho de prioridade maior recebe uma parte maior desses R$ 1.000.
- **Sonho que não cabe fica vermelho.** O plano não é refeito para encaixá-lo (veja a seção 1).

Números em 27/11/2026: 54 sonhos de 20 clientes (50 ativos, 4 realizados). Os tipos mais comuns são casa, viagem e carro.

---

## 6. Iara e melhorias

### O que a Iara faz

- A Iara é a inteligência artificial da Mappi.
- Princípio: **a IA é o motor, a inteligência é da Mappi.** As lógicas e as fórmulas são da Mappi, não vêm da internet nem do mercado.
- Quando o diagnóstico é calculado, o sistema manda para a Iara as respostas do formulário e o diagnóstico.
- A Iara cruza as áreas do Mappa (sonhos, gastos, proteção, score e patrimônio) com os produtos da Mappi e devolve uma lista de melhorias.
- Cada melhoria vem com prioridade (Alta, Média ou Baixa) e com o porquê.
- A meta é a análise chegar em menos de 1 minuto, para o franqueado sair da reunião com ela em mãos.
- Cada análise nova substitui a lista anterior.
- Quem analisa o Mappa é só a Iara. Não existe análise manual do franqueado no produto.

**Atenção:** a Iara parte do diagnóstico pronto. Se um número do diagnóstico estiver errado, a recomendação também sai errada.

### O que cada melhoria traz

- Posição na lista e prioridade.
- Área e produto recomendado.
- A recomendação em uma frase.
- Como explicar o benefício para o cliente.
- Valor e prazo sugeridos (por exemplo, o capital do seguro).
- Impacto: risco exposto, lacuna coberta, quanto precisa aportar por mês, custo mensal estimado e se precisa de cotação.
- O sonho que a melhoria ajuda, quando há um.
- Os motivos da recomendação, ligados ao que está no Mappa.

Exemplo: cliente com dois filhos pequenos e seguro de vida abaixo do necessário. A Iara recomenda "Seguro de vida tradicional", prioridade Alta, capital sugerido de R$ 300 mil, com o motivo "filhos dependentes e proteção atual cobre só 1 ano de gastos".

### Catálogo de produtos

- A Iara só recomenda produtos de um catálogo fechado de 27 produtos.
- **Quem mantém o catálogo é o time de negócio da Mappi.**
- Um produto só aparece quando o Mappa do cliente precisa dele. Essa decisão é da Iara. Por isso é normal um produto nunca ter sido recomendado.

| Área | Produtos |
| --- | --- |
| Proteção (seguros de pessoa) | Seguro de vida sucessório, tradicional, temporário decrescente, resgatável e universal; diária por incapacidade; invalidez; doenças graves; diária por internação; assistência funeral; estrutura societária e sucessória |
| Seguros gerais | Seguro pet, viagem, residencial e automóvel |
| Crédito | Consórcio, financiamento imobiliário, home equity, reorganização de dívida cara |
| Captação | Portabilidade de carteira, portabilidade de previdência |
| Investimentos | Base de segurança, Caixinhas Mappi, carteira de investimentos, previdência PGBL, VGBL e para dependentes |
| Câmbio | Serviço de câmbio |

### Números de produção (27/11/2026)

- 61 análises da Iara e 181 melhorias atuais (cerca de 3 por Mappa).
- Por prioridade: 113 altas, 55 médias, 13 baixas.
- Mais recomendados: seguro de vida sucessório (49), financiamento imobiliário (39), seguro de vida tradicional (39), seguro temporário decrescente (27), portabilidade de carteira (18), câmbio (7).
- 20 dos 27 produtos ainda não foram recomendados, entre eles consórcio, previdência e investimentos. É esperado.

### Para onde a Iara vai (visão, ainda não existe)

| Momento | O que a Iara fará |
| --- | --- |
| Na reunião | Escutar a conversa e preencher o Mappa. |
| Na análise | Apontar o que merece atenção e sugerir caminhos. |
| No app do cliente | Responder perguntas do cliente olhando o Mappa dele (ex.: "posso trocar de carro?"). |

Se perguntarem se alguma dessas três já começou: Ainda não definido: encaminhar ao Pedro.

---

## 7. Melhorias viram oportunidades no Sugar

- **Quando:** só quando o franqueado conclui o Mappa. Antes disso, nada vai para o Sugar.
- **Como:** cada melhoria vira uma oportunidade no Sugar. O sistema envia as oportunidades a cada 5 minutos, sozinho.
- **Para quem:** toda oportunidade nova é atribuída ao comercial responsável no Sugar (ver "Quem é quem" no SKILL.md).
- **Uma por produto, por Mappa.** Se a Iara recomenda o mesmo produto duas vezes no mesmo Mappa, só uma oportunidade é criada.
- **Mappa novo, oportunidades novas.** Cada Mappa novo do cliente gera oportunidades novas, numeradas por versão.
- **Desde quando:** o envio começou no início de novembro de 2026. Mappas concluídos antes disso não geraram oportunidades.

### Tipo de oportunidade por área

| Área do produto | Tipo de oportunidade no Sugar |
| --- | --- |
| Proteção (seguros de pessoa) | Seguro (o valor vai só na descrição) |
| Seguros gerais | Seguro geral (o valor vai no campo de valor) |
| Crédito | Corporate, com o tipo de crédito |
| Captação | New Business (custódia externa) |
| Investimentos | Alocação |
| Câmbio | Câmbio |

### Oportunidade travada

- Se o Sugar não encontra o cliente como Contact, ou o Contact não tem conta, a oportunidade não é criada. Isso acontece, por exemplo, quando o cliente ainda é Lead no Sugar.
- O sistema tenta de novo a cada 5 minutos, mas a oportunidade só chega ao comercial depois que o cadastro do cliente é corrigido no Sugar.
- Em 27/11/2026: 26 oportunidades de 9 Mappas, 13 criadas e 13 travadas desde 16/11.
- Quem corrige o cadastro no Sugar: Ainda não definido: encaminhar ao Pedro.

---

## 8. Franquias e franqueados

- **O Sugar é a fonte.** Franquias e franqueados são cadastrados no Sugar, hoje pelo time de negócio da Mappi. O sistema da Mappi copia esses dados do Sugar sozinho.
- Nome, CNPJ, contato, endereço, dados bancários e percentual de repasse são editados **só no Sugar**.
- **Ativo ou inativo:** inativar no Sugar desativa no sistema da Mappi. Reativar no Sugar reativa.
- **Dados bancários ficam só no Sugar.** O sistema da Mappi guarda apenas a identificação da franquia como recebedora no Pagar.me. Por que é assim: LGPD, para não espalhar dados bancários.
- **Um registro de franqueado, um login.** Se a mesma pessoa é dona de vários registros de franqueado no Sugar, ela tem um login para cada.
- **Assessores Lifetime:** cada franquia tem assessores da Lifetime ligados a ela. São eles que atendem os clientes da franquia na Lifetime (contas e produtos financeiros). Uma franquia pode ter vários assessores, e um assessor pode atender várias franquias. Esse vínculo é feito por um administrador.
- **Franquias de teste:** Lifetime Tech e Mappi Franqueadora são de teste. Estão inativas, sem recebedor no Pagar.me, e ficam fora de qualquer número de negócio.
- Em 27/11/2026: 11 franquias ativas (todas com repasse de 90% e recebedor no Pagar.me), 24 franqueados ativos e 23 vínculos de assessores Lifetime.

---

## 9. Assinatura, pagamento e renovação

### Preço e duração

- Plano único: **R$ 19,90 por mês durante 12 meses (R$ 238,80 por ano)**.
- Sempre parcelado em 12 vezes no cartão.
- A assinatura vale 12 meses.

### Como o pagamento funciona

- O app gera um link de pagamento do Pagar.me, válido por 30 minutos.
- Se o cliente não paga em 30 minutos, o pagamento expira. Uma nova tentativa gera um pagamento novo.
- Sem planejador definido, o pagamento não começa.
- Quando o Pagar.me aprova, o sistema ativa a assinatura e o lead vira cliente (no app e no Sugar).
- A assinatura só existe se houver um pagamento aprovado.
- Situações de um pagamento: pendente, aprovado, recusado, expirado. Um pagamento aprovado pode ser estornado depois.
- A assinatura está ativa enquanto não vence nem é cancelada.

### Renovação

- A renovação é automática e vem ligada para todo cliente.
- O sistema cobra o cartão salvo **12 dias antes do vencimento**.
  - Exemplo: assinatura feita em 10/03/2027 vence em 10/03/2028. A cobrança da renovação acontece em 27/02/2028.
- Se a cobrança falha, o sistema tenta de novo depois de 1, 3 e 7 dias.
- Se não houver cartão válido, o sistema gera um link de pagamento para o cliente pagar manualmente.
- O cliente pode desligar a renovação automática. Até hoje ninguém desligou.
- **A renovação nunca rodou em produção.** A primeira assinatura é de 29/07/2026, então a primeira renovação será em 29/07/2027 (com cobrança a partir de 17/07/2027).
- Se perguntarem se a renovação automática já está ligada em produção: Ainda não definido: encaminhar ao Pedro.

### Assinatura vencida

- O cliente perde o acompanhamento do planejador.
- O cliente não pode mais fazer Mappas da Vida.

---

## 10. Cupons

- O cupom pertence a uma franquia. O cliente só pode usar cupom da própria franquia.
- O desconto pode ser em percentual (de 1% a 100%) ou em valor fixo.
- Todo cupom tem validade e limite de usos.
- **O desconto sai todo da parte do franqueado.** A parte da Mappi não muda.
  - Exemplo: cupom de R$ 20 numa venda de R$ 238,80. A Mappi continua com os mesmos R$ 23,88 (10% do preço cheio). Os R$ 20 de desconto saem da parte do franqueado.
- **Cupom que zera o preço (cortesia):** o pagamento não passa pelo Pagar.me. É aprovado na hora com valor zero. A assinatura nasce **sem renovação automática**, porque não há cartão salvo.
- **Cupom de 100% para treino:** cada franqueado recebeu um cupom de 100% para criar um cliente fictício e testar o app sem gastar. Esses clientes devem ficar fora dos números de negócio.
- Em 27/11/2026: 12 cupons, 11 de 100% (os de treino) e 1 de 20%. Ainda não houve cupom comercial. Existem 5 assinaturas de cortesia.
- Se perguntarem o que acontece no vencimento de uma cortesia comercial (não de teste): Ainda não definido: encaminhar ao Pedro.

---

## 11. Divisão do dinheiro (split 90/10)

- Cada pagamento do Mappa é dividido automaticamente no Pagar.me: **90% para a franquia e 10% para a Mappi.**
- O percentual de 90% vem do Sugar e hoje é igual em todas as franquias.
- Para receber, a franquia precisa estar cadastrada e aprovada como recebedora no Pagar.me.
- A taxa do cartão é sempre 4,69%, porque o Mappa é sempre parcelado em 12 vezes.
- **Regra de negócio combinada:** a taxa do cartão é dividida na mesma proporção (90/10) entre franqueado e Mappi.
  - Exemplo com a regra: venda de R$ 238,80, taxa de R$ 11,20. O franqueado recebe R$ 204,84 e a Mappi R$ 22,76.
- **Atenção:** o sistema hoje pode estar tirando a taxa toda da parte do franqueado (nesse caso, o franqueado receberia R$ 203,72 e a Mappi R$ 23,88). Se perguntarem como a taxa está sendo dividida de fato no Pagar.me: Ainda não definido: encaminhar ao Pedro.

---

## 12. Frentes em andamento: Omie e prova de vida

Use esta seção para responder "isso já existe?". Resposta curta: **nenhuma das duas está em produção.**

### Omie (sistema do financeiro)

- **Hoje:** o financeiro (Cesar) lança à mão no Omie cada recebimento do Mappa. A matriz e cada franquia são empresas separadas no Omie.
- **Objetivo:** automatizar os lançamentos para o financeiro não fazer nada à mão.
- **Já decidido:**
  - A integração será feita dentro do sistema da Mappi (a ferramenta Pluga foi descartada em 27/10).
  - Os lançamentos usam o valor líquido, não o bruto.
  - Cada pagamento aprovado gera dois lançamentos: um no Omie da franquia (a receber do cliente) e um no Omie da matriz (a receber da franquia).
  - Vencimento em 30 dias, porque a antecipação automática fica ligada nos recebedores.
  - Cortesia gera lançamento de R$ 0 com o código do cupom.
  - Se o Omie estiver fora do ar, o lançamento fica pendente e é reenviado sozinho, sem duplicar.
  - Franquia nova: alguém da Mappi precisa criar a empresa e o acesso no Omie manualmente.
- **Custo:** R$ 49,90 por mês por franquia, mais um para a matriz. O financeiro já aprovou.
  - Exemplo: com 10 franquias, (10 + 1) × R$ 49,90 = R$ 548,90 por mês.
- **Fora do primeiro escopo:** estorno e chargeback, baixa e conciliação, emissão de nota fiscal e lançamento de vendas antigas.
- Se a nota fiscal será feita junto ou separada, e quando: Ainda não definido: encaminhar ao Pedro.

### Prova de vida no Pagar.me

- Para receber a parte dela, cada franquia precisa ser recebedora aprovada no Pagar.me. O Pagar.me exige uma prova de vida nesse cadastro.
- **Por que importa:** em outubro de 2026 o cadastro dos franqueados foi recusado no Pagar.me e nenhuma franquia conseguia receber. Isso já foi resolvido.
- **Objetivo:** colocar a prova de vida dentro do cadastro da franquia no sistema da Mappi, para franquias novas serem aprovadas sem esse problema.
- **Situação:** ainda não existe. Está com o dev das integrações e o time de negócio da Mappi.
- Enquanto isso, cada franquia nova precisa regularizar o cadastro direto com o Pagar.me, fora do sistema.

---

## 13. Regras em aberto (encaminhar ao Pedro)

Estas perguntas ainda não têm resposta oficial. Não responda com suposição: diga "Ainda não definido: encaminhar ao Pedro".

- Percentual da receita de produtos financeiros que vai para o franqueado.
- Como a taxa do cartão está sendo dividida de fato no Pagar.me (proporcional ou toda do franqueado).
- Se a renovação automática já está ligada em produção.
- O que acontece no vencimento de uma cortesia comercial.
- Quem corrige no Sugar o cadastro dos clientes com oportunidades travadas.
- Se a nota fiscal entra na integração com o Omie ou vira entrega separada.
- Detalhes do Omie ainda em decisão com o financeiro: vencimento em dias corridos ou úteis, categoria e conta da matriz.
- Como os nomes de status que aparecem no Hub correspondem aos status do sistema (por exemplo, se "Mappa Pronto" é "Diagnóstico pronto", "Concluído" ou os dois).
- Em que momento da jornada o cliente passa a acessar o próprio app.
- Se alguma das frentes da visão da Iara (reunião, análise, app do cliente) já começou.
- Quem será o dono das fórmulas e regras do produto a partir de janeiro de 2027.
