# O que o time de negócio resolve sozinho

Este arquivo tem o passo a passo do que o time de negócio da Mappi (franqueadora) consegue resolver sem depender de produtos. Use quando a pré-triagem mostrar que o caso é de cadastro, configuração ou orientação ao franqueado. No fim há uma lista curta do que não dá para fazer sozinho e precisa ir para o Pedro (time de produtos). As regras por trás de cada caso estão em `duvidas-comuns.md`.

---

## 1. Franquia que não aparece no Pagar.me

A franquia só vira recebedor no Pagar.me se o cadastro dela no Sugar estiver completo. A atualização acontece uma vez por dia, de madrugada.

1. Abra a franquia no Sugar.
2. Confira se todos os campos estão preenchidos. O que mais falta é a **data de início de contrato**.
3. Confira o **CNPJ**: precisa ter 14 dígitos. Se tiver 13, quase sempre falta o zero do começo.
4. Confira o **nome do titular da conta**: no máximo 29 caracteres, contando espaços. Se passar, abrevie (ex.: "PLANEJ.", "LTDA").
5. Confira se a conta bancária é a que foi indicada para a franquia.
6. Salve e espere a próxima madrugada.
7. No dia seguinte, veja se a franquia apareceu no Pagar.me.

Se depois de dois dias com tudo preenchido ela ainda não aparecer, encaminhe para o Pedro com o nome da franquia e a data da última correção. Quem cuida da integração com o Pagar.me é o dev das integrações (ver "Quem é quem" no SKILL.md).

## 2. Franquia "recusada" no Pagar.me por prova de vida

Na primeira turma, as franquias ficaram como recusadas porque o Pagar.me pede prova de vida do responsável.

1. Confirme primeiro que o cadastro no Sugar está completo (item 1).
2. Abra um pedido com o suporte do Pagar.me (o time já tem um contato de suporte lá) informando a franquia e pedindo a ativação.
3. Na primeira turma, o Pagar.me aceitou ativar as franquias sem a prova de vida.
4. Se o Pagar.me pedir detalhes técnicos de como os dados são enviados, aí envolva o Pedro, que aciona o dev das integrações.

## 3. Lead de teste para treino, sem cobrança

Converter lead em cliente gera cobrança. Para treinar sem pagar, cada franquia tem um cupom de 100% de uso único.

1. O franqueado cria um lead fictício no Hub da Mappi, com CPF, telefone e e-mail que nunca foram usados.
2. Ele converte o lead em cliente.
3. Na hora do pagamento, usa o cupom de teste de 100% (o código fica com o Pedro).
4. O cliente fica com assinatura de cortesia e o franqueado segue para o formulário do Mappa normalmente.

Atenção:
- O cupom vale **uma vez por franquia**. Se a franquia já usou, precisa de um cupom novo (vai para o Pedro).
- O cupom só funciona para cliente da própria franquia.
- Não use cartão gerado em site de teste: o pagamento é recusado.

## 4. Achar o QR code e o link da franquia

1. O franqueado entra no Hub da Mappi: hub.mappibrasil.com.br.
2. Lá ele encontra o QR code e o link de convite da própria franquia e pode copiar.
3. Se o Hub não abrir direito ou o QR code der erro, confira se a franquia está ativa. Franquia inativa não aceita cadastro pelo QR code.
4. Se a franquia está ativa e o QR code dá erro com um cliente novo, mande print e link para o Pedro.

## 5. Achar os leads e acompanhar a rede

1. Leads do Mappa da Vida: hub.lftm.com.br/mappi/crm.
2. Acompanhamento geral: hub.lftm.com.br/mappi/home.
3. Se o módulo da Mappi não aparecer no menu, o perfil de acesso da pessoa precisa ser revisto (item 12).

## 6. "Não consigo criar lead"

1. Pergunte se o CPF, o telefone ou o e-mail já foram usados em algum lead ou cliente, inclusive em testes.
2. Peça para tentar com CPF, telefone e e-mail totalmente novos.
3. Se mesmo assim der erro, peça um print da mensagem e o nome da franquia e encaminhe para o Pedro.

## 7. Cliente que não aparece vinculado ao franqueado

1. Confira se o franqueado criou o lead **antes** de o cliente se cadastrar no app.
2. Compare os dados do lead com os do cliente: telefone, CPF ou e-mail. Pelo menos um precisa ser exatamente igual.
3. Se o cliente ainda não se cadastrou, corrija o lead para os dados certos.
4. Se o cliente veio de anúncio e não havia lead, oriente o franqueado a usar o QR code ou o link da franquia nos próximos casos.
5. Se o cliente já se cadastrou vinculado à franquia errada, a troca é transferência e vai para o Pedro.

## 8. Oportunidade que não chegou para o comercial no Sugar

A oportunidade só vai para o Sugar quando o cliente está lá como contato com conta.

1. Confirme que o Mappa foi concluído.
2. No Sugar, procure o cliente.
3. Se ele ainda estiver como **Lead**, converta para contato com conta, seguindo o processo normal do Sugar. (Esse passo a passo no Sugar ainda não está documentado: se tiver dúvida, confirme com o Pedro.)
4. Se ele estiver como contato, confira se o cadastro está completo e ligado a uma conta.
5. Depois de corrigir, a oportunidade é enviada sozinha. Não precisa refazer o Mappa.
6. Se o cadastro no Sugar está certo e a oportunidade não chega, encaminhe para o Pedro com o link do Mappa e o nome do cliente no Sugar.

## 9. Pagamento recusado em teste

1. Pergunte se o cartão é real ou gerado em site de teste. Cartão gerado é recusado.
2. Se é real, peça para conferir número, validade e código.
3. Para teste, use o cupom de 100% (item 3).
4. Se um cartão real com dados certos for recusado, encaminhe para o Pedro com print e horário.

## 10. Melhorias que não aparecem na tela

1. Peça para atualizar a página.
2. Se depois de atualizar ainda faltar alguma melhoria, mande o link do Mappa para o Pedro.

## 11. Listas de clientes (ex.: quem pagou e ainda não fez o Mappa)

Não existe relatório no app, mas a própria skill monta a lista consultando o banco, sem precisar do Pedro. Use as consultas prontas de `consultas.md` e responda com uma tabela curta (nome, franquia e o que importa para a pergunta). Se o acesso ao banco não estiver instalado, ofereça instalar (`instalacao.md`).

## 12. Dar acesso a outra pessoa

Primeiro pergunte **acesso a quê**: ao Hub (franqueado ou colaborador que vai usar o sistema) ou a esta skill (alguém do time de negócio que vai tirar dúvidas e consultar casos).

**Acesso ao Hub (criar usuário, liberar o módulo da Mappi, revisar perfil):**

1. Entre em hub.lftm.com.br/mappi/access.
2. Crie ou ajuste o acesso da pessoa por lá.
3. Se você não tiver acesso a essa página, peça ao Pedro, mandando: nome, e-mail, franquia e o que a pessoa precisa fazer no Hub.

**Acesso a esta skill:**

1. A pessoa entra no Claude com a conta da Lifetime. A skill vem pela organização: no chat ela explica regras; para consultar o banco, é preciso usar o **Claude Code**.
2. Peça ao Pedro para incluir a conta Microsoft da pessoa no grupo de acesso ao banco do Mappi. Quem faz a inclusão é a TI.
3. Com a inclusão feita, a pessoa abre o Claude Code na rede da Lifetime (escritório ou VPN) e pede: "instala o acesso ao banco do Mappi". A skill segue `instalacao.md`.

Sem os passos 2 e 3, a skill funciona para explicar regras e fórmulas, mas não confere casos no banco.

---

## O que não dá para fazer sozinho (vai para o Pedro)

Estas operações não têm tela no app. Hoje são feitas pelo time de produtos, por fora do app, e cada uma depende de alguém com acesso especial. Mande o pedido para o Pedro já com as informações listadas.

- **Transferir clientes entre franquias.** Mande: nome de cada cliente e a franquia (e o franqueado) de destino. Confirme antes que a franquia de destino está ativa. Junto com o cliente vão o Mappa, os sonhos, os pagamentos, a assinatura e os cupons usados.
- **Criar cupom de desconto**, inclusive um novo cupom de teste quando a franquia já usou o dela. Mande: franquia, percentual ou valor, quantos usos e validade.
- **Apagar um sonho ou marcar sonho como concluído.** Mande: link do Mappa e nome do sonho.
- **Limpar ou "zerar" um Mappa** (por exemplo, para montar um exemplo de marketing).
- **Corrigir qualquer dado direto na base** (CPF, franquia de um cliente, dados de assinatura). Atenção: mudar dado por fora do app não recalcula o diagnóstico nem chama a Iara de novo.
- **Liberar ou revisar perfil de acesso, quando a pessoa não consegue entrar em hub.lftm.com.br/mappi/access** (item 12). Mande: nome, e-mail, franquia e o que a pessoa precisa fazer no Hub.
- **Qualquer erro que continua depois dos passos acima.**

Ao encaminhar, mande sempre: o que a pessoa estava fazendo, o que esperava, o que apareceu (print), o link do Mappa ou o nome da franquia, e a data e hora.
