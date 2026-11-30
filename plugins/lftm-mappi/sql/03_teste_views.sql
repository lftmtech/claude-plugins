/* =====================================================================
   Mappi - teste das views do schema "suporte"
   Rodar depois de criar as views e depois de cada release do Mappi
   (uma migration pode quebrar uma view sem avisar).
   Só conta linhas: não devolve dado de cliente.
   ===================================================================== */

SELECT 'franquias'                  AS view_name, COUNT(*) AS linhas FROM suporte.franquias
UNION ALL SELECT 'usuarios_hub',               COUNT(*) FROM suporte.usuarios_hub
UNION ALL SELECT 'clientes',                   COUNT(*) FROM suporte.clientes
UNION ALL SELECT 'mappas',                     COUNT(*) FROM suporte.mappas
UNION ALL SELECT 'mappa_respostas',            COUNT(*) FROM suporte.mappa_respostas
UNION ALL SELECT 'mappa_diagnostico_completo', COUNT(*) FROM suporte.mappa_diagnostico_completo
UNION ALL SELECT 'mappa_historico',            COUNT(*) FROM suporte.mappa_historico
UNION ALL SELECT 'sonhos',                     COUNT(*) FROM suporte.sonhos
UNION ALL SELECT 'melhorias',                  COUNT(*) FROM suporte.melhorias
UNION ALL SELECT 'oportunidades_sugar',        COUNT(*) FROM suporte.oportunidades_sugar
UNION ALL SELECT 'pagamentos',                 COUNT(*) FROM suporte.pagamentos
UNION ALL SELECT 'assinaturas',                COUNT(*) FROM suporte.assinaturas
UNION ALL SELECT 'cupons',                     COUNT(*) FROM suporte.cupons
UNION ALL SELECT 'formulas',                   COUNT(*) FROM suporte.formulas
UNION ALL SELECT 'parametros',                 COUNT(*) FROM suporte.parametros
UNION ALL SELECT 'metas_app_cliente',          COUNT(*) FROM suporte.metas_app_cliente;

/* Teste de permissão: conectado com a conta Entra de alguém do grupo
   grp-mappi-suporte-leitura (ex.: Danilo), estas DEVEM falhar com
   "The SELECT permission was denied" / "INSERT permission was denied":

SELECT TOP 1 * FROM client.clients;
INSERT INTO suporte.cupons (cupom) VALUES ('X');
*/
