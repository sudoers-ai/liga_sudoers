# ⌨️ Comandos

> ⬅️ [README principal](../README.md)

Todo `make` deste repositório é um atalho para um ou mais comandos `docker`. Rode
sempre na **pasta raiz** do repositório.

## Ambiente

| `make` | Comando equivalente |
|---|---|
| `make verificar` | `bash scripts/verificar.sh` |
| `make subir` | `docker compose up -d` e `docker compose build ferramentas` |
| `make status` | `bash scripts/status.sh` (a lista crua: `docker compose ps -a`) |
| `make conferir e=2` | `bash scripts/conferir.sh 2` |
| `make derruba` | `docker compose --profile ferramentas down` |
| `make limpar` | `bash scripts/limpar.sh`: mostra o que vai apagar, pede `APAGAR` e roda `docker compose --profile ferramentas down -v` (**apaga os dados**) |
| `make logs s=metabase` | `docker compose logs -f --tail 80 metabase` |
| `make consertar` | `docker compose up -d --force-recreate` |
| `make diagnostico` | `bash scripts/diagnostico.sh` |

## Entrar nos bancos

| `make` | Comando equivalente |
|---|---|
| `make psql-oltp` | `docker exec -it postgres_liga_sudoers psql -P pager=off -U sudoers -d liga_sudoers` |
| `make psql-dw` | `docker exec -it postgres_liga_sudoers_dw psql -P pager=off -U sudoers -d liga_sudoers_dw` |
| `make sql-oltp f=arquivo.sql` | `docker exec -i postgres_liga_sudoers psql -v ON_ERROR_STOP=1 -U sudoers -d liga_sudoers -f /repo/arquivo.sql` |
| `make sql-dw f=arquivo.sql` | o mesmo, em `postgres_liga_sudoers_dw` |

> Dentro dos containers dos bancos, a pasta do repositório aparece em `/repo`
> (somente leitura).

| No `psql` | Faz |
|---|---|
| `\dt` | lista as tabelas |
| `\dt dw.*` | lista as tabelas do schema `dw` (o DW local) |
| `\d tabela` | descreve uma tabela |
| `q` | sai do paginador, quando o resultado ocupa a tela inteira |
| `\q` | sai do `psql` |

## Geração de dados

| `make` | Comando equivalente |
|---|---|
| `make historico n=100` | `docker compose run --rm ferramentas python data_simulator/liga_sudoers_historico.py 100` |
| `make streaming` | `docker compose run --rm ferramentas python data_simulator/liga_sudoers_streaming.py` |
| `make streaming ciclos=3` | o mesmo, com `-e CICLOS=3` |

Prefere rodar na sua máquina, como nos vídeos? Com Python 3 instalado:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install psycopg2-binary faker
python3 data_simulator/liga_sudoers_historico.py 100
```

## ETL

| `make` | Comando equivalente |
|---|---|
| `make hop` | `docker exec etl_scripts /usr/local/tomcat/webapps/ROOT/hop-run.sh -f /files/move_pessoas.hpl --project default --runconfig local` (e os outros dois) |

## Gabaritos e recomeços

| `make` | O que faz |
|---|---|
| `make gabarito-dw-local` | Roda o `datawarehouse_local.sql` inteiro no transacional |
| `make gabarito-dw-externo` | Faz o ETL da etapa 3 inteiro |
| `make reset-dw-local` | Esvazia o schema `dw`. **Apaga os dados dele** |
| `make reset-dw` | Esvazia o banco do DW. **Apaga os dados dele** |

## Trocar uma porta

Se `make verificar` disser que uma porta está ocupada, edite o arquivo `.env` (ele
é criado sozinho na primeira vez) e rode `make subir` de novo:

```bash
PORTA_OLTP=5434
PORTA_DW=5433
PORTA_HOP=8080
PORTA_METABASE=3000
PORTA_METABASE_DB=5436
```
