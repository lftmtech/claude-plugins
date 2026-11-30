# Dúvidas comuns e falsos problemas

Este arquivo reúne o que o time de negócio da Mappi costuma relatar como "erro", mas que na verdade é regra de negócio, configuração ou algo que eles mesmos resolvem. Use para a pré-triagem: antes de encaminhar qualquer coisa para o Pedro, veja se o relato bate com algum caso daqui. Se bater, explique a regra e mande a resposta modelo. Se não bater, ou se a confirmação mostrar que a regra não explica o que aconteceu, consulte `problemas-conhecidos.md` e, se ainda assim não fechar, encaminhe para o Pedro. Os casos vêm do grupo "Sprint Mappi" (jul a nov/2026). As datas entre parênteses indicam quando o assunto apareceu.

---

## Cálculos do Mappa e da calculadora

### "O somatório dos aportes está errado" / "A calculadora não está distribuindo o dinheiro para os sonhos"

**O que está acontecendo:** o Mappa sempre completa a Base de Segurança (a reserva de emergência) antes de mandar dinheiro para os sonhos. Primeiro o patrimônio que o cliente já tem é usado para formar a reserva. Se não der, a sobra mensal vai para a reserva até ela ficar completa, e só depois começa a ir para os sonhos. Por isso, num cliente sem reserva, os aportes nos sonhos parecem "faltar" dinheiro. (06/11/2026)

**Como confirmar:**
- O cliente tem reserva de emergência completa?
- Ele tem patrimônio guardado, ou o patrimônio dele é baixo perto do custo de vida?
- Ele tem dívidas em aberto?
Se a reserva não está completa, a diferença dos aportes é essa.

**Resposta modelo:** Fala! Tudo bem? Isso acontece porque o Mappa completa primeiro a Base de Segurança, que é a reserva de emergência, e só depois começa a destinar dinheiro para os sonhos. Como esse cliente ainda não tem a reserva completa, parte da sobra mensal está indo para ela, e por isso a soma dos aportes nos sonhos fica menor. Quando a reserva fecha, o valor passa a ir para os sonhos. Já está no nosso radar colocar um aviso na tela deixando isso mais claro.

---

### "As parcelas das dívidas não estão entrando nos gastos"

**O que está acontecendo:** é proposital. O valor de gastos considera só o custo de vida do cliente (moradia, alimentação, educação, saúde, lazer e outros). As parcelas de financiamentos e empréstimos ficam fora dos gastos e são avaliadas à parte, no indicador de endividamento. (18/11/2026)

**Como confirmar:**
- A pessoa está olhando o total de gastos e esperando ver as parcelas ali?
- O cliente tem compromissos em aberto cadastrados (financiamento, empréstimo, parcelamento)?
Se sim, é a regra.

**Resposta modelo:** Fala! Tudo bem? As parcelas não entram na soma dos gastos mensais mesmo. O valor de gastos considera só o custo de vida (moradia, alimentação, educação, saúde, lazer e outros). As dívidas são avaliadas à parte, no indicador de endividamento. Sabemos que isso faz a sobra mensal parecer maior para quem tem parcela, e estamos discutindo a melhor forma de mostrar isso. Por enquanto, vale o franqueado comentar com o cliente que a poupança mostrada ainda não desconta os compromissos em aberto.

---

### "A nota de endividamento do cliente está zerada" / "O endividamento está muito alto"

**O que está acontecendo:** o Mappa soma o que o cliente ainda vai pagar: número de parcelas restantes vezes o valor de cada parcela. Esse total é comparado com o patrimônio do cliente. Se as dívidas são uma parte grande do patrimônio, a nota de endividamento cai, podendo chegar a zero. Como o valor da parcela já tem juros embutidos, a conta usa o total que ainda vai ser pago, e não o saldo devedor de hoje. Em financiamentos longos (imóvel, carro), o endividamento aparece bem acima do saldo devedor real. (18 e 23/11/2026)

**Como confirmar:**
- Quantas parcelas restam e qual o valor de cada uma? Multiplique e some.
- Compare com o patrimônio informado.
- Tem financiamento longo? Se sim, é esperado que o número fique alto.

**Resposta modelo:** Fala! Tudo bem? O Mappa calcula o total das dívidas multiplicando as parcelas que faltam pelo valor de cada parcela, e compara isso com o patrimônio do cliente. Quando as dívidas são uma parte grande do patrimônio, a nota de endividamento zera. Um detalhe: como a parcela já tem juros, a conta usa o total que ainda vai ser pago, e não o saldo devedor. Em financiamento longo isso pesa bastante. Já estamos discutindo pedir o saldo devedor no formulário para deixar esse número mais justo.

Obs.: se o relato for sobre o texto "0,7% de endividamento" quando deveria ser 70%, isso é um problema real. Veja `problemas-conhecidos.md`.

---

### "A capacidade de poupança está alta demais" / "A taxa de poupança não bate"

**O que está acontecendo:** a poupança mostrada é a sobra de hoje (renda menos custo de vida) e não desconta as parcelas das dívidas. Esse mesmo valor é usado como aporte mensal em todas as projeções (aposentadoria, sonhos, evolução do patrimônio). Descontar as parcelas para sempre também estaria errado, porque as parcelas acabam. Existe uma discussão aberta com produtos sobre a melhor forma de resolver. (18 e 23/11/2026)

**Como confirmar:**
- O cliente tem parcelas em aberto? Se tem, a poupança vai parecer maior do que a sobra real do mês.
- Se não tem parcelas e mesmo assim o valor não bate com renda menos gastos, aí vale encaminhar.

**Resposta modelo:** Fala! Tudo bem? Hoje a poupança mostrada é a renda menos o custo de vida, sem descontar as parcelas das dívidas. A gente não subtrai as parcelas direto porque esse valor vira o aporte das projeções pelos próximos 20, 30 anos, e as parcelas acabam antes disso. Estamos alinhando a melhor solução. Enquanto isso, o ideal é o franqueado deixar claro para o cliente que a poupança mostrada ainda não desconta os compromissos em aberto.

---

### "O patrimônio continua crescendo depois da aposentadoria" / "O gráfico não mostra o consumo do patrimônio"

**O que está acontecendo:** depois da aposentadoria, o patrimônio continua rendendo. Se o rendimento anual do patrimônio for maior do que o cliente retira por ano para viver, o patrimônio cresce mesmo, em vez de ser consumido. Isso é comum para quem chega na aposentadoria com patrimônio alto e retirada baixa. (17/07/2026)

**Como confirmar:**
- Qual o patrimônio do cliente na aposentadoria e quanto ele quer retirar por mês?
- Faça a conta de cabeça: o rendimento de um ano do patrimônio é maior do que 12 vezes a retirada mensal? Se sim, o patrimônio cresce.
- Se a retirada é bem maior que o rendimento e mesmo assim o patrimônio cresce, aí vale encaminhar.

**Resposta modelo:** Fala! Tudo bem? Depois da aposentadoria o patrimônio continua rendendo. Nesse caso, o rendimento do patrimônio é maior do que o valor que o cliente retira por ano, então o patrimônio cresce em vez de diminuir. Se a retirada fosse maior que o rendimento, o gráfico mostraria o patrimônio sendo consumido até acabar.

Obs.: em jul/2026 o Lucas comentou que a taxa usada na calculadora deixava os valores irreais e que seria ajustada. Se o relato for "os valores estão absurdos", veja `problemas-conhecidos.md`.

---

## Leads, clientes e vínculo com o franqueado

### "Não consigo criar um lead" / "Dá erro ao adicionar um novo lead"

**O que está acontecendo:** o Mappi não deixa existir dois cadastros com o mesmo CPF, o mesmo telefone ou o mesmo e-mail. Se qualquer um dos três já está cadastrado (em qualquer lead ou cliente), a criação falha. Isso acontece muito em teste, quando a pessoa reaproveita os próprios dados ou os de um colega. (16/11/2026)

**Como confirmar:**
- O CPF, o telefone ou o e-mail já foram usados em outro lead ou cliente, inclusive em testes antigos?
- Peça para tentar de novo com CPF, e-mail e telefone que nunca foram usados.
- Se mesmo com dados totalmente novos der erro, aí é problema. Veja `problemas-conhecidos.md` (houve um caso assim na franquia de teste em 18/11).

**Resposta modelo:** Fala! Tudo bem? Esse erro costuma aparecer quando o lead já existe. O sistema não aceita dois cadastros com o mesmo CPF, telefone ou e-mail. Consegue tentar com um lead novo, com CPF, e-mail e telefone diferentes? Se mesmo assim der erro, me manda um print que a gente olha.

---

### "O cliente não aparece vinculado ao franqueado" / "Precisamos de um link para o cliente cair no franqueado certo"

**O que está acontecendo:** não precisa de link. Se o franqueado criou um lead para esse cliente antes, quando o cliente se cadastrar no app ele já aparece com aquele franqueado selecionado na tela "já tenho um parceiro em mente". Para o vínculo automático funcionar, pelo menos um destes dados precisa bater exatamente entre o lead e o cadastro do cliente: telefone, CPF ou e-mail. (21/09/2026)

**Como confirmar:**
- O franqueado criou o lead antes de o cliente se cadastrar?
- O telefone, o CPF ou o e-mail do lead são os mesmos que o cliente usou no app? Um dígito diferente no telefone ou um e-mail digitado errado quebra o vínculo.
- Se o cliente veio de anúncio e ninguém criou o lead antes, o vínculo automático não tem como acontecer. Nesse caso, o caminho é o QR code ou o link da franquia.

**Resposta modelo:** Fala! Tudo bem? Não precisa de link. Se o franqueado criar o lead desse cliente, ele já aparece selecionado automaticamente na tela "já tenho um parceiro em mente". Para isso funcionar, precisa bater pelo menos uma das informações: telefone, CPF ou e-mail. Vale conferir se os dados do lead estão iguais aos que o cliente usou no app.

---

### "O cliente X caiu no painel de vocês?" / "O cliente fez o Mappa e não aparece"

**O que está acontecendo:** o cliente só passa a existir no Mappi quando conclui o cadastro no app. Se ele baixou o app mas parou antes de terminar, ele não aparece em lugar nenhum. (04/08/2026)

**Como confirmar:**
- O cliente terminou o cadastro no app?
- Ele se cadastrou pelo QR code ou link de qual franquia?
- Procure pelo nome no CRM da Mappi (veja "Onde fica cada coisa" abaixo).

**Resposta modelo:** Fala! Tudo bem? Não encontrei esse cliente cadastrado. Provavelmente ele não chegou a finalizar o cadastro no app. Vale falar com ele para concluir. Assim que terminar, ele aparece para o franqueado.

---

### "Os colaboradores conseguem ver os leads uns dos outros"

**O que está acontecendo:** hoje o acesso é separado por franquia. Todo mundo da mesma franquia vê os leads daquela franquia. Colaboradores de franquias diferentes não veem os leads uns dos outros. O Lucas pediu um ajuste para separar também por franqueado, mas até a última conversa estava em desenvolvimento. (03/11/2026)

**Como confirmar:**
- Os colaboradores que estão vendo os leads um do outro são da mesma franquia? Se sim, é a regra atual.
- Se alguém de outra franquia está vendo leads que não são dela, aí é problema e vai para o Pedro.

**Resposta modelo:** Fala! Tudo bem? Hoje o acesso é separado por franquia, então quem está na mesma franquia enxerga os mesmos leads. Pessoas de franquias diferentes não se veem. Já pedimos um ajuste para separar também por franqueado. Vou confirmar com o time se já entrou.

Obs.: confirmar com o Pedro se a separação por franqueado já foi entregue.

---

### "Quero passar os leads/clientes do meu Hub para outro franqueado"

**O que está acontecendo:** o app não tem uma tela para transferir cliente de uma franquia para outra. Isso é feito pelo time de produtos, que faz a troca por fora. Junto com o cliente vão o Mappa, os sonhos, os pagamentos e a assinatura. (06/11/2026)

**Como confirmar:**
- Quais clientes e para qual franquia/franqueado?
- A franquia de destino já está ativa e operando? (Em nov/2026 um cliente teve que mudar de destino porque a franquia ainda não estava operante.)

**Resposta modelo:** Fala! Tudo bem? Essa transferência ainda não dá para fazer pelo app, a gente faz por aqui. Me manda uma lista com o nome de cada cliente e a franquia de destino que eu peço para o time de produtos. Só confirma antes se a franquia de destino já está ativa.

Encaminhar para o Pedro. Veja `o-que-voce-resolve.md`.

---

## Onde fica cada coisa

### "Onde fica o QR code da franquia?" / "Não recebi os QR codes"

**O que está acontecendo:** o QR code não é enviado por e-mail. Ele fica no Hub da Mappi (hub.mappibrasil.com.br). Cada franqueado entra com o próprio acesso e copia o seu. (04/11/2026)

**Como confirmar:**
- O franqueado consegue entrar no Hub da Mappi?
- A franquia dele está ativa? Franquia inativa não mostra o Hub direito e o QR code não funciona.

**Resposta modelo:** Fala! Tudo bem? O QR code fica no Hub da Mappi (hub.mappibrasil.com.br). Cada franqueado consegue acessar o próprio e copiar por lá.

---

### "Onde vejo quais leads estão se cadastrando?" / "Não aparece o módulo da Mappi para mim"

**O que está acontecendo:** os leads do Mappa da Vida ficam no CRM da Mappi, dentro do Hub da Lifetime (hub.lftm.com.br/mappi/crm). O acompanhamento geral fica em hub.lftm.com.br/mappi/home. Se o módulo da Mappi não aparece no menu, é o perfil de acesso da pessoa que precisa ser revisto. (30/10 e 09/11/2026)

**Como confirmar:**
- A pessoa está no Hub da Lifetime ou no Hub da Mappi? São lugares diferentes.
- O módulo da Mappi aparece no menu dela? Se não, o perfil precisa ser liberado.

**Resposta modelo:** Fala! Tudo bem? Os leads ficam no CRM da Mappi: hub.lftm.com.br/mappi/crm. Para acompanhar o geral, use hub.lftm.com.br/mappi/home. Se o módulo da Mappi não aparecer para você, me avisa que eu peço para revisarem seu perfil.

Se o problema for perfil sem o módulo, quem tem acesso ajusta em hub.lftm.com.br/mappi/access (`o-que-voce-resolve.md`, item 12). Sem acesso a essa página, encaminhar para o Pedro.

---

### "Qual é o endereço do Hub?"

**O que está acontecendo:** são dois Hubs. O Hub da Mappi (hub.mappibrasil.com.br) é onde o franqueado trabalha: leads, Mappas, QR code. O Hub da Lifetime (hub.lftm.com.br/mappi) é onde o time da franqueadora acompanha os leads e os números. (24/09 e 30/10/2026)

**Como confirmar:** pergunte o que a pessoa quer fazer. Se é atender cliente, é o Hub da Mappi. Se é acompanhar a rede, é o Hub da Lifetime.

**Resposta modelo:** Fala! Tudo bem? O franqueado usa o Hub da Mappi: hub.mappibrasil.com.br. Para acompanhar os leads e os números da rede, o caminho é o Hub da Lifetime: hub.lftm.com.br/mappi/home.

---

### "O Hub da nossa franquia não funciona" / "O QR code da nossa franquia dá erro"

**O que está acontecendo:** quando a franquia está inativa, o acesso ao Hub fica com problema e o cadastro pelo QR code ou pelo link dela não funciona. O QR code só aceita cadastros de franqueado ativo. Isso já aconteceu com a franquia de teste da Lifetime. (04/11/2026)

**Como confirmar:**
- A franquia está ativa?
- O mesmo QR code funciona para outra franquia ativa? Se funciona para as outras e não para essa, o motivo é a franquia inativa.

**Resposta modelo:** Fala! Tudo bem? Essa franquia está inativa, por isso o Hub e o QR code dela não funcionam direito. Para as franquias ativas o fluxo está funcionando normal. Se essa franquia precisa voltar a operar, me avisa.

---

## Treino, testes e pagamento

### "Como os franqueados treinam sem gerar cobrança?" / "Converter lead em cliente dispara cobrança"

**O que está acontecendo:** cada franqueado cria o próprio lead fictício. Na hora de converter em cliente, ele usa o cupom de teste de 100% de desconto. Com cupom de 100%, o pagamento não passa pelo cartão e o cliente fica com uma assinatura de cortesia. O cupom só pode ser usado uma vez por franquia. (03/11/2026)

**Como confirmar:**
- O franqueado está usando o cupom na conversão?
- A franquia já usou o cupom antes? Se já usou, não vai funcionar de novo.
- O cliente fictício está na franquia certa? O cupom só vale para a franquia em que o cliente está.

**Resposta modelo:** Fala! Tudo bem? É só cada franqueado criar o próprio lead fictício e, na hora de converter em cliente, usar o cupom de teste de 100% (o código fica com o Pedro). Ele dá 100% de desconto e não gera cobrança. Só lembrando que ele vale uma vez por franquia.

Se a franquia já usou o cupom e precisa de outro, encaminhar para o Pedro (criar cupom não tem tela).

---

### "O pagamento foi recusado" / "Não consigo colocar o cartão"

**O que está acontecendo:** em teste, é comum usar número de cartão gerado em site de teste. Esse cartão não existe de verdade, então o pagamento é recusado. Também acontece quando algum dado do cartão foi digitado errado. Para testar sem pagar, o caminho é o cupom de teste. (28 e 29/07/2026)

**Como confirmar:**
- O cartão é real ou foi gerado num site de teste?
- Os dados (número, validade, código) foram digitados corretamente?
- Se é cartão real, com dados certos, e mesmo assim recusou, aí vale encaminhar.

**Resposta modelo:** Fala! Tudo bem? Esse pagamento deu como recusado. Como foi usado um cartão gerado para teste, ele não existe de verdade e a operadora recusa. Para testar sem pagar, o melhor é usar o cupom de teste de 100% na conversão.

---

### "Como é dividido o pagamento do Mappa?" / "Quem paga as taxas?"

**O que está acontecendo:** o valor pago pelo cliente é dividido: 90% para a franquia e 10% para a Mappi. As taxas do meio de pagamento são divididas na mesma proporção (90% franquia, 10% Mappi). (10/06/2026)

**Como confirmar:** se a dúvida é sobre um valor específico, peça o valor pago e confira a divisão 90/10.

**Resposta modelo:** Fala! Tudo bem? O pagamento é dividido em 90% para a franquia e 10% para a Mappi, e as taxas seguem a mesma proporção.

Obs.: como fica a divisão quando há cupom de desconto comercial foi discutido em ago/2026, mas a decisão final não está no grupo. Confirmar com o Pedro.

---

## Franquias e Pagar.me

### "A franquia não aparece no Pagar.me" / "Cadastrei a franquia no Sugar e ela não espelhou"

**O que está acontecendo:** a franquia é criada no Pagar.me (como recebedor) a partir do cadastro dela no Sugar. Isso não é na hora: existe uma rotina que roda de madrugada, então leva até um dia. E a rotina só consegue criar a franquia se o cadastro no Sugar estiver completo e dentro das regras do Pagar.me. Os erros mais comuns já vistos foram: data de início de contrato vazia, CNPJ com 13 dígitos em vez de 14 (geralmente falta o zero do começo) e nome do titular da conta com mais de 29 caracteres. (03, 05 e 06/11/2026)

**Como confirmar:**
- A franquia foi cadastrada ou corrigida no Sugar há menos de um dia? Se sim, espere a próxima madrugada.
- No Sugar, todos os campos estão preenchidos? Principalmente a data de início de contrato.
- O CNPJ tem 14 dígitos?
- O nome do titular da conta tem no máximo 29 caracteres (contando espaços)?

**Resposta modelo:** Fala! Tudo bem? A franquia é criada no Pagar.me a partir do cadastro no Sugar, por uma rotina que roda de madrugada, então leva até um dia. Ela só é criada se o cadastro estiver completo. Vale conferir no Sugar: data de início de contrato preenchida, CNPJ com 14 dígitos e nome do titular da conta com até 29 caracteres (pode abreviar, tipo "PLANEJ." ou "LTDA"). Ajustando, ela entra na próxima execução.

Passo a passo em `o-que-voce-resolve.md`. Se tudo estiver certo e depois de dois dias ainda não aparecer, encaminhar para o Pedro (quem olha a integração é o dev das integrações).

---

### "Todas as franquias aparecem como recusadas no Pagar.me"

**O que está acontecendo:** quando o Pagar.me cria o recebedor, ele exige uma prova de vida do responsável. Em out/2026 as franquias da primeira turma ficaram como "recusado" por causa disso. O time de negócio resolveu direto com o suporte do Pagar.me, que ativou essas franquias sem a prova de vida. O fluxo de prova de vida pelo próprio app está sendo preparado para as próximas turmas. (29/10 a 11/11/2026)

**Como confirmar:**
- É uma franquia nova (depois da primeira turma)?
- O cadastro no Sugar está completo (veja o caso anterior)?
- O status no Pagar.me é "recusado" ou "pendente"?

**Resposta modelo:** Fala! Tudo bem? Isso está ligado à prova de vida que o Pagar.me pede na criação do recebedor. Na primeira turma, resolvemos direto com o suporte do Pagar.me, que ativou as franquias. Vale abrir o mesmo pedido com eles para essa franquia. O fluxo de prova de vida pelo app ainda está em construção.

Obs.: confirmar com o Pedro se o fluxo de prova de vida pelo app já foi entregue.

---

## Mappa da Vida e oportunidades

### "O Mappa não gerou oportunidade para a Melânia" / "A oportunidade não chegou no Sugar"

**O que está acontecendo:** quando um Mappa é concluído, as melhorias recomendadas viram oportunidades no Sugar para o comercial. Para isso funcionar, o cliente precisa existir no Sugar como contato com conta. Se o cliente ainda está como Lead no Sugar, ou se o cadastro dele lá está incompleto, a oportunidade fica esperando e não chega. Assim que o cadastro é corrigido no Sugar, ela é enviada sozinha. (17/11 e 27/11/2026)

**Como confirmar:**
- O Mappa foi concluído?
- No Sugar, o cliente está como Lead ou como contato com conta?
- Faz pouco tempo que o Mappa foi concluído? O envio não é instantâneo.

**Resposta modelo:** Fala! Tudo bem? A oportunidade só vai para o Sugar quando o cliente já está lá como contato com conta. Se ele ainda estiver como Lead, ela fica esperando. Vale conferir o cadastro dele no Sugar. Ajustando, a oportunidade é enviada sozinha.

Passo a passo em `o-que-voce-resolve.md`. Se o cadastro no Sugar estiver certo e a oportunidade não chegar, veja `problemas-conhecidos.md`.

---

### "Apaguei um sonho e ele continua aparecendo" / "Não consigo marcar um sonho como concluído"

**O que está acontecendo:** na revisita do Mappa ainda não existe a opção de marcar um sonho como concluído. Apagar um sonho que já foi para o planejamento também não é algo que o franqueado consegue fazer pela tela. (16/11/2026)

**Como confirmar:** qual cliente, qual sonho e o que a pessoa quer (apagar ou marcar como concluído).

**Resposta modelo:** Fala! Tudo bem? Hoje ainda não dá para marcar um sonho como concluído na revisita, nem apagar um sonho que já está no planejamento. Me manda o link do Mappa e o nome do sonho que eu peço para o time de produtos ver.

Encaminhar para o Pedro.

---

### "A análise da Iara está demorando" / "A análise da Iara falhou"

**O que está acontecendo:** depois que o formulário é enviado, a Iara faz a análise do Mappa. Normalmente leva pouco tempo. Às vezes a análise da Iara demora ou falha. (12/11/2026)

**Como confirmar:**
- Há quanto tempo está esperando? Atualize a página antes de concluir que houve falha.
- Se continua igual depois de atualizar, mande o link do Mappa.

**Resposta modelo:** Fala! Tudo bem? Nesse momento a Iara está fazendo a análise. Consegue atualizar a página e ver se mudou? Se continuar igual, me manda o link do Mappa que eu peço para o time olhar.

Se continuar igual depois de atualizar, encaminhar para o Pedro com o link.

---

### "As melhorias novas não aparecem"

**O que está acontecendo:** as melhorias geradas pela Iara podem só aparecer depois de atualizar a página. É um comportamento conhecido. (15/09/2026)

**Como confirmar:** peça para atualizar a página (F5) e ver de novo.

**Resposta modelo:** Fala! Tudo bem? Consegue atualizar a página? As melhorias novas às vezes só aparecem depois de recarregar.

---

## Outras dúvidas

### "Dá para importar leads em lote (Excel/CSV)?"

**O que está acontecendo:** hoje não existe importação de leads em lote no CRM da Mappi. A ideia foi aceita como melhoria e entrou no backlog. (09/11/2026)

**Como confirmar:** não precisa. Se a pessoa precisa subir muitos contatos agora, encaminhar para o Pedro avaliar.

**Resposta modelo:** Fala! Tudo bem? Ainda não temos importação em lote no CRM. A ideia está no nosso backlog. Se tiver uma necessidade urgente, me fala o volume que vemos o melhor caminho com o time de produtos.

---

### "Tem cliente pago que ainda não fez o Mappa"

**O que está acontecendo:** não existe um relatório no app que mostre os clientes que pagaram e ainda não fizeram o Mappa. Essa lista é tirada pelo time de produtos quando o negócio pede, para cobrar os franqueados. (10/11/2026)

**Como confirmar:** não precisa. É um pedido de lista.

**Resposta modelo:** Fala! Tudo bem? Ainda não temos esse relatório no app. Peço para o time de produtos tirar a lista e te mando.

Encaminhar para o Pedro.

---

### "Podem passar o código do app / dados do app para um parceiro?"

**O que está acontecendo:** o código do Mappi é confidencial e não é compartilhado. Métricas de uso podem ser avaliadas caso a caso. (03/11/2026)

**Como confirmar:** o que exatamente a pessoa precisa (métricas, acesso, código)?

**Resposta modelo:** Fala! Tudo bem? O código do app é confidencial e não podemos compartilhar. Se a necessidade for de métricas de uso, me explica o que precisa que eu vejo com o time o que dá para disponibilizar.

Encaminhar para o Pedro se for pedido de métricas.
