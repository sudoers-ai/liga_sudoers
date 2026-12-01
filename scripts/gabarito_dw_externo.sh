#!/usr/bin/env bash
# ==========================================================================
# A resposta da etapa 3: o ETL manual inteiro, com os mesmos comandos do
# roteiro etapas/03_dw_externo/README.md.
# ==========================================================================
set -euo pipefail
cd "$(dirname "$0")/.."
bash scripts/esperar.sh
DW="psql -v ON_ERROR_STOP=1 -q -U sudoers -d liga_sudoers_dw -h postgres_liga_sudoers_dw"
OLTP="psql -v ON_ERROR_STOP=1 -q -U sudoers -d liga_sudoers -h postgres_liga_sudoers"
docker exec -i -e PGPASSWORD=password postgres_liga_sudoers bash -euo pipefail <<FIM
$DW -c "TRUNCATE stg_pessoas, stg_produtos, stg_pedidos;"
pg_dump -a -U sudoers -d liga_sudoers --table=pessoas | sed 's/pessoas/stg_pessoas/g' > /tmp/pessoas_transform.sql
$DW -o /dev/null < /tmp/pessoas_transform.sql
$OLTP -c "COPY (SELECT p.id, c.descricao, p.descricao, p.created_at, p.updated_at FROM produtos p INNER JOIN categorias c ON c.id = p.id_categoria) TO STDOUT" > /tmp/produtos.sql
$OLTP -c "COPY (SELECT p.id, p.id_pessoa, i.id_produto, a.dispositivo, a.geohash, a.telefone, p.dt_venda, i.qtde, i.valor_total, p.valor_total FROM pedidos p INNER JOIN itens_pedidos i ON p.id = i.id_pedido INNER JOIN auditoria_pedidos a ON p.id = a.id_pedido) TO STDOUT" > /tmp/pedidos.sql
$DW -c "COPY stg_produtos FROM STDIN;" < /tmp/produtos.sql
$DW -c "COPY stg_pedidos FROM STDIN;" < /tmp/pedidos.sql
FIM
docker exec -i postgres_liga_sudoers_dw psql -v ON_ERROR_STOP=1 -q -o /dev/null -U sudoers -d liga_sudoers_dw \
  -f /repo/modelagem/datawarehouse_simulator/datawarehouse_extern.sql
echo "✅ DW externo carregado."
