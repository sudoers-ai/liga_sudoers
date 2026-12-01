# ==========================================================================
# Liga Sudoers - do transacional ao dimensional - atalhos
#
#   make ajuda      lista tudo
#
# Nada aqui e obrigatorio: todo `make` corresponde a um comando `docker` que
# esta em docs/comandos.md. Dois atalhos acompanham a trilha inteira:
#   make status          onde eu parei?  (os servicos e o resumo de cada etapa)
#   make conferir e=N    fiz certo?      (uma etapa, item por item)
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose
FERR  := $(DC) --progress quiet run --rm ferramentas
PSQL_OLTP := psql -P pager=off -v ON_ERROR_STOP=1 -U sudoers -d liga_sudoers
PSQL_DW   := psql -P pager=off -v ON_ERROR_STOP=1 -U sudoers -d liga_sudoers_dw
HOP_RUN   := /usr/local/tomcat/webapps/ROOT/hop-run.sh
SIM       := modelagem/datawarehouse_simulator

# Cria o .env na primeira vez (so para voce poder trocar uma porta ocupada).
$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)

.PHONY: ajuda verificar subir status conferir derruba limpar logs consertar diagnostico \
        psql-oltp psql-dw sql-oltp sql-dw historico streaming hop \
        gabarito-dw-local gabarito-dw-externo reset-dw-local reset-dw

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - do transacional ao dimensional"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-20s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  Etapas do make conferir: 0 ambiente, 1 transacional, 2 DW local, 3 DW externo,"
	@echo "  4 Apache Hop, 5 dashboards, 6 demandas"
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, portas e memoria ANTES de subir
	@bash scripts/verificar.sh

subir:       ## sobe os bancos, o Hop e o Metabase e espera ficarem prontos
	$(DC) up -d
	@$(DC) build -q ferramentas
	@echo "aguardando os containers ficarem prontos (o Metabase leva 1 a 2 minutos)..."
	@bash scripts/esperar.sh tudo
	@echo ""
	@echo "  Tudo no ar."
	@echo "  Primeira vez? Continue em etapas/01_transacional/README.md"
	@echo "  Voltando?     make status mostra onde voce parou"
	@echo ""

status:      ## onde eu parei? os servicos e o que ja foi feito em cada etapa
	@bash scripts/status.sh

conferir:    ## fiz certo? confere UMA etapa, item por item (make conferir e=2)
	@bash scripts/conferir.sh $(e)

derruba:     ## para os containers (MANTEM os dados)
	$(DC) --profile ferramentas down

limpar:      ## para tudo e APAGA os dados (recomeca do zero)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs de um servico (make logs s=metabase)
	@test -n "$(s)" || (echo "uso: make logs s=metabase   (postgres_liga_sudoers, postgres_liga_sudoers_dw, etl_scripts, metabase_db, metabase)" && exit 1)
	$(DC) logs -f --tail 80 $(s)

consertar:   ## recria os containers (NAO apaga os dados)
	$(DC) up -d --force-recreate
	@bash scripts/esperar.sh tudo

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

# ------------------------------------------------------------------ bancos
psql-oltp:   ## abre o psql no banco TRANSACIONAL (saia com \q)
	@docker exec -it postgres_liga_sudoers $(PSQL_OLTP)

psql-dw:     ## abre o psql no banco DIMENSIONAL (saia com \q)
	@docker exec -it postgres_liga_sudoers_dw $(PSQL_DW)

sql-oltp:    ## roda um arquivo .sql no TRANSACIONAL (make sql-oltp f=caminho.sql)
	@test -n "$(f)" || (echo "uso: make sql-oltp f=caminho/do/arquivo.sql" && exit 1)
	@docker exec -i postgres_liga_sudoers $(PSQL_OLTP) -f /repo/$(f)

sql-dw:      ## roda um arquivo .sql no DIMENSIONAL (make sql-dw f=caminho.sql)
	@test -n "$(f)" || (echo "uso: make sql-dw f=caminho/do/arquivo.sql" && exit 1)
	@docker exec -i postgres_liga_sudoers_dw $(PSQL_DW) -f /repo/$(f)

# ---------------------------------------------------------- geracao de dados
historico:   ## gera pedidos dos ultimos 180 dias (make historico n=100)
	@bash scripts/esperar.sh
	@$(FERR) python data_simulator/liga_sudoers_historico.py $(or $(n),100)

streaming:   ## gera clientes e pedidos sem parar (Ctrl+C para; ciclos=3 limita)
	@bash scripts/esperar.sh
	@$(DC) --progress quiet run --rm -e CICLOS=$(ciclos) ferramentas python data_simulator/liga_sudoers_streaming.py

# --------------------------------------------------------------------- ETL
hop:         ## roda os 3 pipelines do Hop no terminal (pessoas, produtos, pedidos)
	@for p in move_pessoas move_produtos move_pedidos; do \
	  echo "▶ $$p"; \
	  saida=$$(docker exec etl_scripts $(HOP_RUN) -f /files/$$p.hpl --project default --runconfig local 2>&1) \
	    || { echo "$$saida" | grep -iE "error|caused by" | head -5; echo "❌ o pipeline $$p falhou (docs/faq.md)"; exit 1; }; \
	done
	@echo "✅ pipelines concluidos."

# ----------------------------------------------------------------- gabaritos
gabarito-dw-local:   ## aplica a RESPOSTA da etapa 2 (datawarehouse_local.sql)
	@docker exec -i postgres_liga_sudoers $(PSQL_OLTP) -q -o /dev/null -f /repo/$(SIM)/datawarehouse_local.sql
	@echo "✅ DW local carregado."

gabarito-dw-externo: ## aplica a RESPOSTA da etapa 3 (o ETL manual inteiro)
	@bash scripts/gabarito_dw_externo.sh

reset-dw-local: ## esvazia o DW local, schema dw (APAGA os dados dele)
	@docker exec -i postgres_liga_sudoers $(PSQL_OLTP) -q -c "TRUNCATE dw.fato_pedidos, dw.dim_pessoas, dw.dim_produtos, dw.stg_pedidos RESTART IDENTITY CASCADE;"
	@echo "✅ DW local vazio. Refaca a etapa 2."

reset-dw:    ## esvazia o DW externo (APAGA os dados dele)
	@docker exec -i postgres_liga_sudoers_dw $(PSQL_DW) -q -c "TRUNCATE fato_pedidos, dim_pessoas, dim_produtos, stg_pessoas, stg_produtos, stg_pedidos RESTART IDENTITY CASCADE;"
	@echo "✅ DW externo vazio. Refaca a etapa 3 (ou rode make hop)."
