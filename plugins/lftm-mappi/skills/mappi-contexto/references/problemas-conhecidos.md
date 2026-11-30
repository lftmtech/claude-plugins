# Problemas conhecidos

Este arquivo lista os problemas reais do Mappi que já são conhecidos: coisas que não são regra de negócio nem confusão de uso. Use na pré-triagem para não encaminhar de novo algo que produtos já sabe, e para passar o contorno quando existir. Cada item tem a data em que foi visto, o sintoma como o usuário vê, a situação com produtos e o contorno. Quando não sabemos se já foi resolvido, está escrito "Situação: confirmar com o Pedro". Antes de dizer que algo é problema conhecido, confira em `duvidas-comuns.md` se não é só a regra.

---

### Sucessão zerada no diagnóstico
**Visto em:** 26/11/2026
**Sintoma:** no bloco de sucessão do diagnóstico, a renda acumulada e a poupança acumulada até a aposentadoria aparecem zeradas. Acontece em todos os diagnósticos.
**Com produtos:** registrado na documentação. Quem vai corrigir ainda não foi definido. A correção é no cálculo e depois os Mappas precisam ser recalculados.
**Contorno:** nenhum. Não usar esses dois números na conversa com o cliente até a correção.
**Situação:** confirmar com o Pedro.

### Oportunidades que não chegam ao Sugar
**Visto em:** 27/11/2026
**Sintoma:** o Mappa foi concluído, mas a oportunidade nunca chega para a Melânia no Sugar. Em nov/2026 eram 13 oportunidades nessa situação.
**Com produtos:** sim, registrado.
**Contorno:** quase sempre o motivo é o cadastro do cliente no Sugar: ele ainda está como Lead ou o contato não tem conta. Corrigindo no Sugar, a oportunidade é enviada sozinha (passo a passo em `o-que-voce-resolve.md`). Ainda não está definido quem é o dono dessa correção no Sugar.
**Situação:** confirmar com o Pedro.

### Oportunidades chegando incompletas para a Melânia
**Visto em:** 09/11/2026 e de novo em 23/11/2026
**Sintoma:** a oportunidade chega no Sugar sem telefone, sem e-mail e com pouca informação. A Melânia não tem acesso ao Mappa do cliente. Em reuniões que levantaram várias oportunidades, chegam poucas ou chegam muito resumidas.
**Com produtos:** sim. O Lucas levou para o time em 23/11.
**Contorno:** nenhum. Mandar o link do Mappa para a Melânia por fora.
**Situação:** confirmar com o Pedro.

### Mappa que não gerou nenhuma oportunidade
**Visto em:** 17/11/2026
**Sintoma:** um Mappa concluído não gerou nenhuma oportunidade para a Melânia.
**Com produtos:** sim. Foi para o time de IA e uma correção subiu em 18/11.
**Contorno:** se acontecer de novo, conferir primeiro o cadastro do cliente no Sugar (item anterior). Se estiver certo, mandar o link do Mappa para o Pedro.
**Situação:** confirmar com o Pedro se a correção de 18/11 resolveu.

### Recusa da recomendação da Iara não gera nova recomendação
**Visto em:** 15/09/2026 e de novo em 06/11/2026
**Sintoma:** o planejador recusa uma recomendação da Iara explicando o que quer no lugar (ex.: outro tipo de seguro, outro produto). O card some, mas nenhuma recomendação nova aparece e a lacuna continua aberta no diagnóstico. A Iara também não responde ao que foi pedido.
**Com produtos:** sim, desde set/2026.
**Contorno:** nenhum. O planejador trata a alternativa por fora, na conversa com o cliente.
**Situação:** confirmar com o Pedro.

### Rótulo "0,7% de endividamento"
**Visto em:** 18/11/2026
**Sintoma:** a tela mostra "0,7% de endividamento" quando o certo seria 70%. O número está certo, só o percentual está mal exibido.
**Com produtos:** sim. Em 23/11 o Lucas confirmou que vai ser corrigido. O marketing estava esperando essa correção para um post.
**Contorno:** ler o número multiplicado por 100 (0,7% é 70%). Para peças de marketing, o Lucas ofereceu um ajuste provisório.
**Situação:** confirmar com o Pedro a data da correção.

### Melhorias da Iara só aparecem depois de atualizar a página
**Visto em:** 15/09/2026
**Sintoma:** as melhorias novas geradas pela Iara não aparecem até a pessoa atualizar a página.
**Com produtos:** sim.
**Contorno:** atualizar a página (F5).
**Situação:** confirmar com o Pedro.

### CPF do cliente apagado ao criar o Mappa
**Visto em:** 12/11/2026
**Sintoma:** ao abrir o formulário do Mappa, o campo de CPF do cliente vem vazio e não dá para avançar nem salvar rascunho. O CPF estava certo no cadastro do cliente.
**Com produtos:** sim. O Lucas achou a causa no mesmo dia e corrigiu os dados daquele cliente. Não está claro se a causa foi corrigida para todos.
**Contorno:** não tem contorno pelo franqueado. Mandar o link do cliente para o Pedro na hora.
**Situação:** confirmar com o Pedro se foi resolvido de vez ou só para aquele cliente.

### Erro ao cadastrar lead pelo QR code
**Visto em:** 09/11/2026
**Sintoma:** ao usar o QR code de uma franquia ativa, o pré-cadastro do lead dá erro, mesmo com um lead novo. Mais de um franqueado relatou.
**Com produtos:** sim. No mesmo dia o Lucas disse que o erro foi identificado e estava sendo corrigido.
**Contorno:** nenhum. Se a franquia estiver inativa, o erro é esperado (veja `duvidas-comuns.md`).
**Situação:** provavelmente corrigido em 09/11. Confirmar com o Pedro.

### Erro ao criar lead na franquia de teste mesmo com dados novos
**Visto em:** 16 e 18/11/2026
**Sintoma:** na franquia de teste da Lifetime, criar um lead dá erro mesmo com CPF, telefone e e-mail novos. Em outras franquias, o erro de "lead já existe" é a regra de duplicidade.
**Com produtos:** sim. O Lucas abriu um registro com o time em 18/11.
**Contorno:** fazer o teste numa franquia ativa.
**Situação:** confirmar com o Pedro.

### Valores irreais na calculadora de aposentadoria
**Visto em:** 17/07/2026
**Sintoma:** a calculadora mostra patrimônio crescendo muito ao longo dos anos, com valores que parecem irreais. Parte disso é regra (o patrimônio rende mais do que o cliente retira), mas o Lucas reconheceu que a taxa usada estava alta e pediu ajuste, igual ao que já tinha sido feito no Mappa.
**Com produtos:** sim, desde jul/2026.
**Contorno:** explicar a regra (veja `duvidas-comuns.md`).
**Situação:** confirmar com o Pedro se o ajuste da taxa foi feito.

### Parcelas não descontadas da poupança nas projeções
**Visto em:** 18/11/2026
**Sintoma:** para cliente com parcelas em aberto, a poupança, a taxa de poupança e o quanto vai para os sonhos ficam maiores do que a sobra real do mês. Também falta o índice de comprometimento da renda (parcelas sobre a renda).
**Com produtos:** sim, em discussão desde 23/11. O índice de comprometimento foi aceito. A forma de tratar as parcelas nas projeções ainda está em definição.
**Contorno:** o franqueado avisa o cliente que a poupança mostrada não desconta os compromissos em aberto.
**Situação:** confirmar com o Pedro.

### Dívida calculada pelo total a pagar, e não pelo saldo devedor
**Visto em:** 18/11/2026
**Sintoma:** em financiamentos longos, o endividamento aparece muito acima do real e a nota pode zerar.
**Com produtos:** sim. O negócio pediu para incluir o saldo devedor no formulário. Ainda há pontos a definir.
**Contorno:** explicar ao cliente que o índice usa o total que ainda vai ser pago.
**Situação:** confirmar com o Pedro.

### Falta aviso de que o dinheiro está indo para a Base de Segurança
**Visto em:** 06/11/2026 (cobrado de novo em 10/11)
**Sintoma:** quando o cliente não tem reserva, o dinheiro vai primeiro para a Base de Segurança, mas a tela não avisa. Franqueado e cliente acham que os aportes estão errados.
**Com produtos:** sim, em refinamento.
**Contorno:** explicar a regra (veja `duvidas-comuns.md`).
**Situação:** confirmar com o Pedro.

### Sonhos na revisita do Mappa
**Visto em:** 16/11/2026
**Sintoma:** na revisita não dá para marcar um sonho como concluído. Sonhos apagados do planejamento continuam aparecendo junto com os sonhos novos.
**Com produtos:** o pedido chegou ao Lucas, mas não há registro no grupo de que virou demanda.
**Contorno:** pedir ao Pedro para apagar o sonho.
**Situação:** confirmar com o Pedro.

### Campo "Necessidade de poupança" mostra o que o cliente já poupa
**Visto em:** 15/09/2026
**Sintoma:** o campo mostra quanto o cliente poupa hoje, e não quanto ele precisaria poupar.
**Com produtos:** estava no backlog enviado em ago/2026 e não tinha entrado até set/2026.
**Contorno:** nenhum.
**Situação:** confirmar com o Pedro.

### Colaboradores da mesma franquia veem os leads uns dos outros
**Visto em:** 03/11/2026
**Sintoma:** dentro de uma franquia, todos os colaboradores veem todos os leads. Hoje isso é a regra, mas o negócio quer separar por franqueado.
**Com produtos:** sim, ajuste passado para desenvolvimento em 03/11.
**Contorno:** nenhum.
**Situação:** confirmar com o Pedro se já foi entregue.
