#!/usr/bin/env bash
# Cores e funcoes usadas pelo status.sh e pelo conferir.sh.
# Tudo aqui so LE o ambiente: nenhum container e criado, parado ou alterado.
V="\033[92m"; A="\033[93m"; R="\033[91m"; C="\033[90m"; N="\033[1m"; F="\033[0m"

# neste repositorio o nome do servico e o do container sao iguais
SERVICOS="postgres_liga_sudoers postgres_liga_sudoers_dw etl_scripts metabase_db metabase"

# healthy (pronto), starting (iniciando), exited (parado), ausente (nao criado)...
saude() {
  local e
  e=$(docker inspect -f '{{if eq .State.Status "running"}}{{if .State.Health}}{{.State.Health.Status}}{{else}}running{{end}}{{else}}{{.State.Status}}{{end}}' "$1" 2>/dev/null | tr -d '[:space:]')
  echo "${e:-ausente}"
}

# quantas conexoes com os bancos o Hop conhece? (sao 2)
conexoes_hop() {
  docker exec etl_scripts sh -c 'ls /usr/local/tomcat/webapps/ROOT/config/projects/default/metadata/rdbms/*.json 2>/dev/null | wc -l' 2>/dev/null | tr -d '[:space:]'
}

ferramentas() { docker compose --progress quiet run --rm ferramentas "$@"; }

docker_ok() {
  docker info >/dev/null 2>&1 && return 0
  echo; echo -e "  ${R}❌${F} O Docker não está respondendo. Ele está aberto? (make verificar)"; echo
  return 1
}
