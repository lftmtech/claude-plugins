/* =====================================================================
   Mappi - acesso de leitura ao schema "suporte" via Microsoft Entra ID
   Banco: db-mappi-prd (servidor sql-mappi-prd-brs-01)

   Modelo:
   - Ninguém tem usuário e senha no banco. O acesso é por um GRUPO do
     Entra ID: quem está no grupo lê as views; quem sai do grupo (ou tem
     a conta desativada na saída da empresa) perde o acesso sozinho.
   - O grupo vira um "usuário externo" no banco e entra no papel
     suporte_leitura, que só tem SELECT no schema suporte.
   - As views são do dbo, assim como as tabelas, então o encadeamento de
     posse deixa a view ler a tabela sem o grupo ter acesso à tabela.

   Pré-requisitos (ver README.md, seção "Checklist de acesso"):
   1. O servidor sql-mappi-prd-brs-01 tem um "Microsoft Entra admin".
   2. O grupo grp-mappi-suporte-leitura existe no Entra, com Danilo e Fedato.
   3. Este script roda conectado com uma conta Entra (o admin do Entra
      do servidor ou alguém que ele autorizar). Com usuário SQL comum,
      o CREATE USER ... FROM EXTERNAL PROVIDER falha.
   4. 01_schema_e_views.sql já foi rodado.
   ===================================================================== */

IF DATABASE_PRINCIPAL_ID('suporte_leitura') IS NULL
    CREATE ROLE suporte_leitura AUTHORIZATION dbo;
GO

GRANT SELECT ON SCHEMA::suporte TO suporte_leitura;
GO

/* O nome entre colchetes é o nome de exibição do grupo no Entra.
   Se houver dois grupos com o mesmo nome no tenant, use:
   CREATE USER [grp-mappi-suporte-leitura] FROM EXTERNAL PROVIDER
       WITH OBJECT_ID = '<object id do grupo>';                       */
IF DATABASE_PRINCIPAL_ID('grp-mappi-suporte-leitura') IS NULL
    CREATE USER [grp-mappi-suporte-leitura] FROM EXTERNAL PROVIDER
        WITH DEFAULT_SCHEMA = suporte;
GO

ALTER ROLE suporte_leitura ADD MEMBER [grp-mappi-suporte-leitura];
GO

/* ---------------------------------------------------------------------
   Conferência: o que o papel e o grupo enxergam.
   Deve aparecer só SELECT no schema suporte.
   --------------------------------------------------------------------- */
SELECT pr.name AS principal, pr.type_desc, pe.permission_name, pe.state_desc,
       pe.class_desc, SCHEMA_NAME(pe.major_id) AS alvo
FROM sys.database_permissions pe
JOIN sys.database_principals pr ON pr.principal_id = pe.grantee_principal_id
WHERE pr.name IN ('suporte_leitura', 'grp-mappi-suporte-leitura');

SELECT r.name AS papel, m.name AS membro, m.type_desc
FROM sys.database_role_members rm
JOIN sys.database_principals r ON r.principal_id = rm.role_principal_id
JOIN sys.database_principals m ON m.principal_id = rm.member_principal_id
WHERE r.name = 'suporte_leitura';
GO

/* ---------------------------------------------------------------------
   Dar ou tirar acesso de alguém: NÃO é aqui. É só incluir ou remover a
   pessoa do grupo grp-mappi-suporte-leitura no Entra.

   Desligar o acesso de todo mundo de uma vez (emergência):
   REVOKE CONNECT FROM [grp-mappi-suporte-leitura];
   --------------------------------------------------------------------- */
