/* =====================================================================
   Mappi - schema "suporte" (views de leitura para a skill do time de negócio)
   Banco: db-mappi-prd (Azure SQL)

   - Só views. Nenhuma tabela, procedure ou dado novo.
   - Fora das EF migrations de propósito: o schema "suporte" não é do EF.
     Se uma migration renomear ou remover coluna usada aqui, a view quebra
     (não usamos SCHEMABINDING para não travar deploy). Depois de cada
     release, rode 03_teste_views.sql.
   - Nomes de coluna em português, para a skill e o time lerem sem tradução.
   - Todas filtram IsDeleted = 0.
   - Datas: colunas *_utc estão em UTC; *_brt já convertidas para Brasília.
   - Ficam DE FORA: hash de senha, tokens, ids e payloads do gateway,
     dados de cartão, dados de saúde do formulário.
   - Quem lê: o grupo do Entra grp-mappi-suporte-leitura, via papel
     suporte_leitura (ver 02_usuarios_e_permissoes.sql).
   ===================================================================== */

IF SCHEMA_ID('suporte') IS NULL EXEC('CREATE SCHEMA suporte AUTHORIZATION dbo');
GO

/* ---------------------------------------------------------------------
   1. Franquias: cadastro, Pagar.me e contagens
   --------------------------------------------------------------------- */
CREATE OR ALTER VIEW suporte.franquias AS
SELECT
    f.Id                                        AS franquia_id,
    f.Name                                      AS franquia,
    f.Cnpj                                      AS cnpj,
    CASE WHEN LEN(REPLACE(REPLACE(REPLACE(f.Cnpj,'.',''),'/',''),'-','')) = 14
         THEN 'sim' ELSE 'não' END              AS cnpj_com_14_digitos,
    f.ContractStartDate                         AS inicio_contrato,
    f.Email                                     AS email,
    f.Phone                                     AS telefone,
    f.Address_City                              AS cidade,
    f.Address_State                             AS uf,
    f.TransferPercentage                        AS percentual_repasse_franquia,
    CASE WHEN f.payment_recipient_id IS NULL OR f.payment_recipient_id = ''
         THEN 'não' ELSE 'sim' END              AS recebedor_criado_pagarme,
    CAST(SWITCHOFFSET(f.recipient_synced_at, '-03:00') AS datetime2(0)) AS recebedor_sincronizado_brt,
    f.SugarRecordId                             AS sugar_id,
    (SELECT COUNT(*) FROM [identity].users u
      WHERE u.FranchiseId = f.Id AND u.IsDeleted = 0)                    AS usuarios_hub,
    (SELECT COUNT(*) FROM client.clients c
      WHERE c.FranchiseId = f.Id AND c.IsDeleted = 0 AND c.Type = 'Lead')   AS leads,
    (SELECT COUNT(*) FROM client.clients c
      WHERE c.FranchiseId = f.Id AND c.IsDeleted = 0 AND c.Type = 'Client') AS clientes,
    (SELECT COUNT(*) FROM clinic.assessments a
      WHERE a.FranchiseId = f.Id AND a.IsDeleted = 0)                    AS mappas,
    (SELECT COUNT(*) FROM clinic.assessments a
      WHERE a.FranchiseId = f.Id AND a.IsDeleted = 0 AND a.Status = 4)   AS mappas_concluidos,
    CAST(SWITCHOFFSET(f.CreatedAtUtc, '-03:00') AS datetime2(0))         AS criada_brt
FROM franchise.franchises f
WHERE f.IsDeleted = 0;
GO

/* ---------------------------------------------------------------------
   2. Usuários do Hub (franqueados, planejadores, operadores)
      Útil para "não consigo logar": bloqueio e tentativas falhas.
   --------------------------------------------------------------------- */
CREATE OR ALTER VIEW suporte.usuarios_hub AS
SELECT
    u.Id                                        AS usuario_id,
    u.Name                                      AS nome,
    u.Email                                     AS email,
    f.Name                                      AS franquia,
    u.FranchiseId                               AS franquia_id,
    (SELECT STRING_AGG(r.Name, ', ')
       FROM [identity].users_roles ur
       JOIN [identity].roles r ON r.Id = ur.RoleId
      WHERE ur.UserId = u.Id)                   AS papeis,
    u.AccessFailedCount                         AS tentativas_login_falhas,
    CASE WHEN u.LockoutEnd > SYSDATETIMEOFFSET() THEN 'sim' ELSE 'não' END AS bloqueado_agora,
    CAST(SWITCHOFFSET(u.LockoutEnd, '-03:00') AS datetime2(0))           AS bloqueado_ate_brt,
    CASE WHEN u.MicrosoftId IS NULL THEN 'não' ELSE 'sim' END            AS login_microsoft,
    CAST(SWITCHOFFSET(u.PasswordChangedAt, '-03:00') AS datetime2(0))    AS senha_alterada_brt,
    CAST(SWITCHOFFSET(u.CreatedAtUtc, '-03:00') AS datetime2(0))         AS criado_brt
FROM [identity].users u
LEFT JOIN franchise.franchises f ON f.Id = u.FranchiseId AND f.IsDeleted = 0
WHERE u.IsDeleted = 0;
GO

/* ---------------------------------------------------------------------
   3. Clientes e leads (a lista principal)
   --------------------------------------------------------------------- */
CREATE OR ALTER VIEW suporte.clientes AS
SELECT
    c.Id                                        AS cliente_id,
    c.FullName                                  AS nome,
    c.Cpf                                       AS cpf,
    c.Email                                     AS email,
    c.Phone                                     AS telefone,
    CAST(c.BirthDate AS date)                   AS nascimento,
    c.Address_City                              AS cidade,
    c.Address_State                             AS uf,
    CASE c.Type WHEN 'Lead' THEN 'Lead' WHEN 'Client' THEN 'Cliente' ELSE c.Type END AS tipo,
    CASE c.RegisterStep
         WHEN 'Planner' THEN 'Escolha do planejador'
         WHEN 'Payment' THEN 'Pagamento'
         WHEN 'Done'    THEN 'Concluído'
         ELSE c.RegisterStep END                AS etapa_cadastro,
    f.Name                                      AS franquia,
    c.FranchiseId                               AS franquia_id,
    p.Name                                      AS planejador,
    c.AdvisorName                               AS assessor,
    c.NetWorth                                  AS patrimonio_informado,
    c.SugarRecordId                             AS sugar_id,
    CAST(SWITCHOFFSET(c.CreatedAtUtc, '-03:00') AS datetime2(0))         AS cadastrado_brt,
    CAST(SWITCHOFFSET(c.ConvertedToClientAt, '-03:00') AS datetime2(0))  AS virou_cliente_brt,
    (SELECT COUNT(*) FROM clinic.assessments a
      WHERE a.ClientId = c.Id AND a.IsDeleted = 0)                       AS mappas,
    (SELECT TOP 1 CASE a.Status WHEN 1 THEN 'Rascunho' WHEN 2 THEN 'Em andamento'
                  WHEN 3 THEN 'Diagnóstico pronto' WHEN 4 THEN 'Concluído'
                  WHEN 5 THEN 'Recusado' END
       FROM clinic.assessments a
      WHERE a.ClientId = c.Id AND a.IsDeleted = 0
      ORDER BY a.CreatedAtUtc DESC)                                      AS status_ultimo_mappa,
    (SELECT MAX(CAST(SWITCHOFFSET(s.ExpiresAt, '-03:00') AS date))
       FROM billing.subscriptions s
      WHERE s.ClientId = c.Id AND s.IsDeleted = 0 AND s.CanceledAt IS NULL) AS assinatura_valida_ate
FROM client.clients c
LEFT JOIN franchise.franchises f ON f.Id = c.FranchiseId AND f.IsDeleted = 0
LEFT JOIN [identity].users p     ON p.Id = c.PlannerId   AND p.IsDeleted = 0
WHERE c.IsDeleted = 0;
GO

/* ---------------------------------------------------------------------
   4. Mappas: status, link do Hub, Iara e os indicadores do diagnóstico
   --------------------------------------------------------------------- */
CREATE OR ALTER VIEW suporte.mappas AS
SELECT
    a.Id                                        AS mappa_id,
    a.ClientId                                  AS cliente_id,
    COALESCE(c.FullName, a.ClientName)          AS cliente,
    f.Name                                      AS franquia,
    a.FranchiseId                               AS franquia_id,
    p.Name                                      AS planejador,
    CASE a.Status WHEN 1 THEN 'Rascunho' WHEN 2 THEN 'Em andamento'
                  WHEN 3 THEN 'Diagnóstico pronto' WHEN 4 THEN 'Concluído'
                  WHEN 5 THEN 'Recusado' END    AS status,
    'https://hub.mappibrasil.com.br/planner/clinics/follow-up/client/'
      + LOWER(CONVERT(varchar(36), a.ClientId)) + '/clinic/'
      + LOWER(CONVERT(varchar(36), a.Id))       AS link_hub,
    CAST(SWITCHOFFSET(a.CreatedAtUtc, '-03:00') AS datetime2(0))         AS criado_brt,
    CAST(SWITCHOFFSET(a.UpdatedAtUtc, '-03:00') AS datetime2(0))         AS atualizado_brt,
    CASE WHEN a.DiagnosisSnapshot IS NULL THEN 'não' ELSE 'sim' END      AS tem_diagnostico,
    -- Iara (última análise do Mappa)
    CASE ia.Status WHEN 1 THEN 'Processando' WHEN 2 THEN 'Concluída'
                   WHEN 3 THEN 'Falhou' END     AS iara_status,
    ia.ErrorMessage                             AS iara_erro,
    CASE WHEN ia.Status = 1
         THEN DATEDIFF(MINUTE, ia.CreatedAtUtc, SYSUTCDATETIME()) END   AS iara_processando_ha_min,
    (SELECT COUNT(*) FROM clinic.advisory_recommendations r
      WHERE r.AdvisoryId = ia.Id AND r.IsDeleted = 0)                    AS melhorias,
    (SELECT COUNT(*) FROM clinic.refused_assessments rf
      WHERE rf.AssessmentId = a.Id AND rf.IsDeleted = 0)                 AS recusas,
    -- Indicadores do diagnóstico (NULL quando não há diagnóstico).
    -- Escalas como o motor grava: scores de 0 a 10; taxa_poupanca já em %
    -- (0 a 100); endividamento é razão dívidas/patrimônio (0,7 = 70%).
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.diagnosis.score.scoreGlobal') AS decimal(9,2))                         AS score_global,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.diagnosis.score.pilares.liquidez.score') AS decimal(9,2))              AS score_liquidez,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.diagnosis.score.pilares.liquidez.mesesReserva') AS decimal(9,2))       AS meses_de_reserva,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.diagnosis.score.pilares.acumulacao.score') AS decimal(9,2))            AS score_acumulacao,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.diagnosis.score.pilares.acumulacao.taxaPoupanca') AS decimal(9,4))     AS taxa_poupanca,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.diagnosis.score.pilares.endividamento.score') AS decimal(9,2))         AS score_endividamento,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.diagnosis.score.pilares.endividamento.endividamento') AS decimal(9,4)) AS endividamento,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.diagnosis.score.pilares.endividamento.totalDividas') AS decimal(18,2)) AS total_dividas,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.home.patrimonio') AS decimal(18,2))                                    AS patrimonio,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.analysis.fluxoCaixaMensal.receita') AS decimal(18,2))                  AS receita_mensal,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.analysis.fluxoCaixaMensal.despesas') AS decimal(18,2))                 AS despesas_mensais,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.analysis.fluxoCaixaMensal.economia') AS decimal(18,2))                 AS sobra_mensal,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.home.cards.capacidadePoupancaMensal') AS decimal(18,2))                AS capacidade_poupanca_mensal,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.home.sonhos.reservaEmergencia.valorNecessario') AS decimal(18,2))      AS reserva_necessaria,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.home.sonhos.reservaEmergencia.valorAtual') AS decimal(18,2))           AS reserva_atual,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.home.sonhos.reservaEmergencia.valorFaltante') AS decimal(18,2))        AS reserva_faltante,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.home.sonhos.reservaEmergencia.mesesParaCompletar') AS decimal(9,1))    AS meses_para_completar_reserva,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.home.sonhos.aporteDisponivel') AS decimal(18,2))                       AS aporte_disponivel_sonhos,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.home.cards.metaIndependenciaFinanceira') AS decimal(18,2))             AS meta_independencia,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.home.cards.capitalProtegido') AS decimal(18,2))                        AS capital_protegido,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.diagnosis.evolucaoPatrimonial.idadeAtual') AS int)                     AS idade_atual,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.diagnosis.evolucaoPatrimonial.idadeAposentadoria') AS int)             AS idade_aposentadoria,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.diagnosis.evolucaoPatrimonial.plPicoAposentadoria') AS decimal(18,2))  AS patrimonio_pico_aposentadoria,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.succession.patrimonioSucessao.total') AS decimal(18,2))                AS patrimonio_sucessao,
    JSON_VALUE(a.DiagnosisSnapshot,'$.succession.itcmd.uf')                                                           AS itcmd_uf,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.succession.itcmd.aliquota') AS decimal(9,4))                           AS itcmd_aliquota,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.succession.itcmd.impostoEstimado') AS decimal(18,2))                   AS itcmd_imposto_estimado,
    TRY_CAST(JSON_VALUE(a.DiagnosisSnapshot,'$.succession.estimativaCustos.total') AS decimal(18,2))                  AS custos_sucessao
FROM clinic.assessments a
LEFT JOIN client.clients c       ON c.Id = a.ClientId    AND c.IsDeleted = 0
LEFT JOIN franchise.franchises f ON f.Id = a.FranchiseId AND f.IsDeleted = 0
LEFT JOIN [identity].users p     ON p.Id = a.PlannerId   AND p.IsDeleted = 0
OUTER APPLY (SELECT TOP 1 ad.Id, ad.Status, ad.ErrorMessage, ad.CreatedAtUtc
               FROM clinic.advisories ad
              WHERE ad.AssessmentId = a.Id AND ad.IsDeleted = 0
              ORDER BY ad.CreatedAtUtc DESC) ia
WHERE a.IsDeleted = 0;
GO

/* ---------------------------------------------------------------------
   5. Respostas do formulário (chave/valor), sem dados de saúde
      Para conferir "o que foi preenchido" contra o que o diagnóstico mostra.
   --------------------------------------------------------------------- */
CREATE OR ALTER VIEW suporte.mappa_respostas AS
SELECT
    a.Id                                        AS mappa_id,
    j.[key]                                     AS campo,
    CASE j.type WHEN 0 THEN 'vazio' WHEN 1 THEN 'texto' WHEN 2 THEN 'número'
                WHEN 3 THEN 'sim/não' WHEN 4 THEN 'lista' WHEN 5 THEN 'grupo' END AS formato,
    j.value                                     AS valor
FROM clinic.assessments a
CROSS APPLY OPENJSON(CAST(a.RawData AS nvarchar(max))) j
WHERE a.IsDeleted = 0
  AND j.[key] NOT LIKE 'planning-healthData-%';
GO

/* ---------------------------------------------------------------------
   6. Diagnóstico completo (JSON) para os casos que os indicadores não cobrem
   --------------------------------------------------------------------- */
CREATE OR ALTER VIEW suporte.mappa_diagnostico_completo AS
SELECT
    a.Id                                        AS mappa_id,
    CAST(a.DiagnosisSnapshot AS nvarchar(max))  AS diagnostico_json
FROM clinic.assessments a
WHERE a.IsDeleted = 0 AND a.DiagnosisSnapshot IS NOT NULL;
GO

/* ---------------------------------------------------------------------
   7. Histórico de status e recusas do Mappa
   --------------------------------------------------------------------- */
CREATE OR ALTER VIEW suporte.mappa_historico AS
SELECT
    h.AssessmentId                              AS mappa_id,
    CAST(SWITCHOFFSET(h.CreatedAtUtc, '-03:00') AS datetime2(0))         AS quando_brt,
    'Mudança de status'                         AS evento,
    CASE h.FromStatus WHEN 1 THEN 'Rascunho' WHEN 2 THEN 'Em andamento' WHEN 3 THEN 'Diagnóstico pronto'
                      WHEN 4 THEN 'Concluído' WHEN 5 THEN 'Recusado' END
      + ' → ' +
    CASE h.ToStatus   WHEN 1 THEN 'Rascunho' WHEN 2 THEN 'Em andamento' WHEN 3 THEN 'Diagnóstico pronto'
                      WHEN 4 THEN 'Concluído' WHEN 5 THEN 'Recusado' END AS detalhe
FROM clinic.assessments_status_history h
WHERE h.IsDeleted = 0
UNION ALL
SELECT
    r.AssessmentId,
    CAST(SWITCHOFFSET(r.RefusedAt, '-03:00') AS datetime2(0)),
    CASE WHEN r.ResolvedAt IS NULL THEN 'Recusa (em aberto)' ELSE 'Recusa (resolvida)' END,
    r.Justification
FROM clinic.refused_assessments r
WHERE r.IsDeleted = 0;
GO

/* ---------------------------------------------------------------------
   8. Sonhos do cliente
   --------------------------------------------------------------------- */
CREATE OR ALTER VIEW suporte.sonhos AS
SELECT
    d.Id                                        AS sonho_id,
    d.ClientId                                  AS cliente_id,
    c.FullName                                  AS cliente,
    f.Name                                      AS franquia,
    d.Name                                      AS sonho,
    d.Type                                      AS tipo,
    d.Description                               AS descricao,
    d.EstimatedTotalValue                       AS valor_total,
    d.AlreadySaved                              AS ja_guardado,
    d.SavingsStartDate                          AS inicio_poupanca,
    d.TargetDate                                AS data_desejada,
    d.Priority                                  AS prioridade,
    CASE d.Status WHEN 1 THEN 'Ativo' WHEN 2 THEN 'Realizado' END       AS status,
    CAST(SWITCHOFFSET(d.CreatedAtUtc, '-03:00') AS datetime2(0))         AS criado_brt
FROM clinic.dreams d
LEFT JOIN client.clients c       ON c.Id = d.ClientId    AND c.IsDeleted = 0
LEFT JOIN franchise.franchises f ON f.Id = d.FranchiseId AND f.IsDeleted = 0
WHERE d.IsDeleted = 0;
GO

/* ---------------------------------------------------------------------
   9. Melhorias da Iara (só as da análise mais recente de cada Mappa)
   --------------------------------------------------------------------- */
CREATE OR ALTER VIEW suporte.melhorias AS
SELECT
    ad.AssessmentId                             AS mappa_id,
    TRY_CAST(JSON_VALUE(r.Data,'$.rank') AS int)                       AS ordem,
    JSON_VALUE(r.Data,'$.priority')             AS prioridade,
    JSON_VALUE(r.Data,'$.area')                 AS area,
    JSON_VALUE(r.Data,'$.subcategory')          AS subcategoria,
    JSON_VALUE(r.Data,'$.product')              AS produto,
    JSON_VALUE(r.Data,'$.productId')            AS produto_id,
    JSON_VALUE(r.Data,'$.headline')             AS titulo,
    JSON_VALUE(r.Data,'$.clientAngle')          AS angulo_cliente,
    TRY_CAST(JSON_VALUE(r.Data,'$.suggestedValueBrl') AS decimal(18,2)) AS valor_sugerido,
    TRY_CAST(JSON_VALUE(r.Data,'$.suggestedTermYears') AS decimal(9,1)) AS prazo_sugerido_anos,
    JSON_VALUE(r.Data,'$.relatedGoal')          AS sonho_relacionado,
    CAST(SWITCHOFFSET(r.GeneratedAt, '-03:00') AS datetime2(0))         AS gerada_brt
FROM clinic.advisories ad
JOIN clinic.advisory_recommendations r ON r.AdvisoryId = ad.Id AND r.IsDeleted = 0
WHERE ad.IsDeleted = 0
  AND ad.Id = (SELECT TOP 1 x.Id FROM clinic.advisories x
                WHERE x.AssessmentId = ad.AssessmentId AND x.IsDeleted = 0
                ORDER BY x.CreatedAtUtc DESC);
GO

/* ---------------------------------------------------------------------
   10. Oportunidades enviadas (ou travadas) para o Sugar
   --------------------------------------------------------------------- */
CREATE OR ALTER VIEW suporte.oportunidades_sugar AS
SELECT
    o.AssessmentId                              AS mappa_id,
    c.FullName                                  AS cliente,
    f.Name                                      AS franquia,
    o.ProductId                                 AS produto_id,
    o.Version                                   AS versao_mappa,
    CASE o.Status WHEN 'Pending' THEN 'Na fila' WHEN 'Created' THEN 'Criada no Sugar'
                  WHEN 'Skipped' THEN 'Ignorada' ELSE o.Status END     AS status,
    o.Attempts                                  AS tentativas,
    o.LastError                                 AS ultimo_erro,
    o.SugarOpportunityId                        AS sugar_oportunidade_id,
    CAST(SWITCHOFFSET(o.CreatedAtUtc, '-03:00') AS datetime2(0))         AS entrou_na_fila_brt,
    CAST(SWITCHOFFSET(o.UpdatedAtUtc, '-03:00') AS datetime2(0))         AS ultima_tentativa_brt
FROM clinic.recommendation_opportunities o
LEFT JOIN clinic.assessments a   ON a.Id = o.AssessmentId AND a.IsDeleted = 0
LEFT JOIN client.clients c       ON c.Id = a.ClientId     AND c.IsDeleted = 0
LEFT JOIN franchise.franchises f ON f.Id = o.FranchiseId  AND f.IsDeleted = 0
WHERE o.IsDeleted = 0;
GO

/* ---------------------------------------------------------------------
   11. Pagamentos (sem dados de cartão nem ids do gateway)
   --------------------------------------------------------------------- */
CREATE OR ALTER VIEW suporte.pagamentos AS
SELECT
    pg.Id                                       AS pagamento_id,
    pg.ClientId                                 AS cliente_id,
    c.FullName                                  AS cliente,
    f.Name                                      AS franquia,
    CASE pg.Status WHEN 'Approved' THEN 'Aprovado' WHEN 'Refused' THEN 'Recusado'
                   WHEN 'Expired' THEN 'Expirado' WHEN 'Pending' THEN 'Pendente'
                   ELSE pg.Status END           AS status,
    CASE pg.InitiatorType WHEN 'Cit' THEN 'Compra do cliente' WHEN 'Mit' THEN 'Renovação automática'
                          WHEN 'Courtesy' THEN 'Cortesia (cupom 100%)' ELSE pg.InitiatorType END AS origem,
    pg.AmountCents / 100.0                      AS valor,
    pg.Installments                             AS parcelas,
    cp.Code                                     AS cupom,
    pg.FailureCode                              AS codigo_falha,
    pg.FailureMessage                           AS motivo_falha,
    CAST(SWITCHOFFSET(pg.CreatedAtUtc, '-03:00') AS datetime2(0))        AS criado_brt,
    CAST(SWITCHOFFSET(pg.PaidAt, '-03:00') AS datetime2(0))              AS pago_brt,
    CAST(SWITCHOFFSET(pg.RefusedAt, '-03:00') AS datetime2(0))           AS recusado_brt,
    CAST(SWITCHOFFSET(pg.ExpiredAt, '-03:00') AS datetime2(0))           AS expirado_brt,
    CAST(SWITCHOFFSET(pg.RefundedAt, '-03:00') AS datetime2(0))          AS estornado_brt
FROM billing.payments pg
LEFT JOIN client.clients c       ON c.Id = pg.ClientId    AND c.IsDeleted = 0
LEFT JOIN franchise.franchises f ON f.Id = pg.FranchiseId AND f.IsDeleted = 0
LEFT JOIN billing.coupon_redemptions cr ON cr.PaymentId = pg.Id AND cr.IsDeleted = 0
LEFT JOIN billing.coupons cp            ON cp.Id = cr.CouponId  AND cp.IsDeleted = 0
WHERE pg.IsDeleted = 0;
GO

/* ---------------------------------------------------------------------
   12. Assinaturas
   --------------------------------------------------------------------- */
CREATE OR ALTER VIEW suporte.assinaturas AS
SELECT
    s.Id                                        AS assinatura_id,
    s.ClientId                                  AS cliente_id,
    c.FullName                                  AS cliente,
    f.Name                                      AS franquia,
    s.AmountCents / 100.0                       AS valor,
    s.DurationMonths                            AS duracao_meses,
    CASE WHEN s.CanceledAt IS NOT NULL THEN 'Cancelada'
         WHEN s.ExpiresAt < SYSUTCDATETIME() THEN 'Vencida'
         WHEN s.ActivatedAt IS NULL THEN 'Não ativada'
         ELSE 'Ativa' END                       AS situacao,
    CASE WHEN s.AutoRenew = 1 THEN 'sim' ELSE 'não' END                AS renovacao_automatica,
    CAST(SWITCHOFFSET(s.ActivatedAt, '-03:00') AS datetime2(0))         AS ativada_brt,
    CAST(SWITCHOFFSET(s.ExpiresAt, '-03:00') AS datetime2(0))           AS vence_brt,
    CAST(SWITCHOFFSET(s.CanceledAt, '-03:00') AS datetime2(0))          AS cancelada_brt
FROM billing.subscriptions s
LEFT JOIN client.clients c       ON c.Id = s.ClientId    AND c.IsDeleted = 0
LEFT JOIN franchise.franchises f ON f.Id = s.FranchiseId AND f.IsDeleted = 0
WHERE s.IsDeleted = 0;
GO

/* ---------------------------------------------------------------------
   13. Cupons e quantas vezes foram usados
   --------------------------------------------------------------------- */
CREATE OR ALTER VIEW suporte.cupons AS
SELECT
    cp.Code                                     AS cupom,
    CASE cp.DiscountType WHEN 'Percentage' THEN 'Percentual' WHEN 'Fixed' THEN 'Valor fixo'
                         ELSE cp.DiscountType END AS tipo_desconto,
    cp.DiscountValue                            AS desconto,
    CASE cp.Status WHEN 'Active' THEN 'Ativo' WHEN 'Inactive' THEN 'Inativo' ELSE cp.Status END AS status,
    f.Name                                      AS franquia,
    cp.UsageLimit                               AS limite_de_usos,
    (SELECT COUNT(*) FROM billing.coupon_redemptions cr
      WHERE cr.CouponId = cp.Id AND cr.IsDeleted = 0)                  AS vezes_usado,
    CAST(SWITCHOFFSET(cp.ValidFrom, '-03:00') AS datetime2(0))          AS valido_de_brt,
    CAST(SWITCHOFFSET(cp.ValidUntil, '-03:00') AS datetime2(0))         AS valido_ate_brt
FROM billing.coupons cp
LEFT JOIN franchise.franchises f ON f.Id = cp.FranchiseId AND f.IsDeleted = 0
WHERE cp.IsDeleted = 0;
GO

/* ---------------------------------------------------------------------
   14. Regras de cálculo: fórmulas, parâmetros e ITCMD por estado
   --------------------------------------------------------------------- */
CREATE OR ALTER VIEW suporte.formulas AS
SELECT fo.[Key] AS chave, fo.Name AS nome, fo.Category AS categoria,
       fo.Description AS descricao, fo.Expression AS expressao
FROM clinic.formulas fo
WHERE fo.IsDeleted = 0;
GO

CREATE OR ALTER VIEW suporte.parametros AS
SELECT pr.[Key] AS chave, pr.Description AS descricao, pr.Value AS valor
FROM clinic.clinic_parameters pr
WHERE pr.IsDeleted = 0
UNION ALL
SELECT 'ITCMD_' + t.State, 'Alíquota de ITCMD do estado ' + t.State, CAST(t.Itcmd AS nvarchar(50))
FROM clinic.state_tax_rates t
WHERE t.IsDeleted = 0;
GO

/* ---------------------------------------------------------------------
   15. Metas do app do cliente (simulador de aposentadoria)
   --------------------------------------------------------------------- */
CREATE OR ALTER VIEW suporte.metas_app_cliente AS
SELECT
    g.ClientId                                  AS cliente_id,
    c.FullName                                  AS cliente,
    f.Name                                      AS franquia,
    g.MonthlyIncome                             AS renda_mensal,
    g.MonthlySavings                            AS poupanca_mensal,
    g.FinancialPatrimony                        AS patrimonio_financeiro,
    g.RetirementAge                             AS idade_aposentadoria,
    g.DesiredRetirementIncome                   AS renda_desejada_aposentadoria,
    CAST(SWITCHOFFSET(g.UpdatedAtUtc, '-03:00') AS datetime2(0))        AS atualizado_brt
FROM client.financial_goal g
LEFT JOIN client.clients c       ON c.Id = g.ClientId    AND c.IsDeleted = 0
LEFT JOIN franchise.franchises f ON f.Id = c.FranchiseId AND f.IsDeleted = 0
WHERE g.IsDeleted = 0;
GO
