#!/usr/bin/env bash
# ==========================================================================
# Confere o terreno ANTES de subir a stack: Docker, Compose v2, portas e
# memoria. A maior parte dos problemas de aula e porta ocupada - e e bem
# mais facil corrigir antes do que depois.
# ==========================================================================
set -uo pipefail
V="\033[92m"; A="\033[93m"; R="\033[91m"; N="\033[1m"; F="\033[0m"
[ -f .env ] && set -a && . ./.env && set +a

PORTA_OLTP="${PORTA_OLTP:-5434}"
PORTA_DW="${PORTA_DW:-5433}"
PORTA_HOP="${PORTA_HOP:-8080}"
PORTA_METABASE="${PORTA_METABASE:-3000}"
PORTA_METABASE_DB="${PORTA_METABASE_DB:-5436}"
erros=0

ok()    { echo -e "  ${V}✅${F} $1"; }
aviso() { echo -e "  ${A}⚠️ ${F} $1"; }
erro()  { echo -e "  ${R}❌${F} $1"; erros=$((erros + 1)); }

echo
echo -e "${N}Conferindo o ambiente${F}"
echo

if ! command -v docker >/dev/null 2>&1; then
  erro "Docker não encontrado. Instale: https://docs.docker.com/get-docker/"
  echo; exit 1
fi
if ! docker info >/dev/null 2>&1; then
  erro "O Docker está instalado, mas não responde. Ele está aberto? (no Linux: sudo systemctl start docker)"
  echo; exit 1
fi
ok "Docker respondendo ($(docker --version | awk '{print $3}' | tr -d ','))"

if docker compose version >/dev/null 2>&1; then
  ok "Docker Compose v2 ($(docker compose version --short 2>/dev/null))"
else
  erro "Falta o Docker Compose v2. O comando é 'docker compose' (com espaço), não 'docker-compose'."
  echo "       Linux: sudo apt install docker-compose-v2 (Docker do Ubuntu) ou docker-compose-plugin (Docker instalado pelo site da Docker)"
fi

porta_ocupada() {
  local p="$1"
  if command -v ss >/dev/null 2>&1; then
    ss -ltn 2>/dev/null | awk '{print $4}' | grep -qE "[:.]${p}\$"
  elif command -v lsof >/dev/null 2>&1; then
    lsof -iTCP:"$p" -sTCP:LISTEN >/dev/null 2>&1
  else
    (exec 3<>"/dev/tcp/127.0.0.1/$p") >/dev/null 2>&1
  fi
}

conferir_porta() {
  local nome="$1" porta="$2" container="$3" variavel="$4"
  if docker ps --format '{{.Names}}' 2>/dev/null | grep -qx "$container"; then
    ok "porta $porta ($nome) em uso pelo próprio $container — já está no ar"
  elif porta_ocupada "$porta"; then
    erro "porta $porta ($nome) está ocupada por outro programa."
    echo "       Abra o arquivo .env e troque $variavel=$porta por outra, ex.: $variavel=$((porta + 100))"
  else
    ok "porta $porta livre ($nome)"
  fi
}
conferir_porta "PostgreSQL transacional" "$PORTA_OLTP"        postgres_liga_sudoers    PORTA_OLTP
conferir_porta "PostgreSQL dimensional"  "$PORTA_DW"          postgres_liga_sudoers_dw PORTA_DW
conferir_porta "Apache Hop"              "$PORTA_HOP"         etl_scripts              PORTA_HOP
conferir_porta "Metabase"                "$PORTA_METABASE"    metabase                 PORTA_METABASE
conferir_porta "banco do Metabase"       "$PORTA_METABASE_DB" metabase_db              PORTA_METABASE_DB

mem_kb=$(docker info --format '{{.MemTotal}}' 2>/dev/null || echo 0)
mem_gb=$(( mem_kb / 1024 / 1024 / 1024 ))
if [ "$mem_gb" -ge 6 ]; then
  ok "memória disponível para o Docker: ${mem_gb} GB"
elif [ "$mem_gb" -ge 4 ]; then
  aviso "memória disponível para o Docker: ${mem_gb} GB. Funciona, mas o Hop e o Metabase vão demorar a abrir."
else
  aviso "memória para o Docker abaixo de 4 GB. Aumente em Docker Desktop > Settings > Resources (docs/faq.md)."
fi

# quem ja usava o repositorio: o banco antigo foi gravado por qual versao?
vol=$(docker volume ls -q --filter "label=com.docker.compose.volume=pgdata_liga_sudoers" --filter "label=com.docker.compose.project=$(docker compose config 2>/dev/null | sed -n 's/^name: *//p' | head -1)" 2>/dev/null | head -1)
if [ -n "$vol" ] && docker image inspect "postgres:${VERSAO_POSTGRES:-18}" >/dev/null 2>&1; then
  gravado=$(docker run --rm -v "$vol":/v:ro --entrypoint sh "postgres:${VERSAO_POSTGRES:-18}" -c 'cat /v/PG_VERSION /v/*/docker/PG_VERSION 2>/dev/null | head -1' 2>/dev/null)
  if [ -n "$gravado" ] && [ "$gravado" != "${VERSAO_POSTGRES:-18}" ]; then
    erro "o seu banco foi criado pelo PostgreSQL $gravado e este repositório usa o ${VERSAO_POSTGRES:-18}. Os dados estão guardados: siga docs/atualizar.md"
  elif [ -n "$gravado" ]; then
    ok "o banco que você já tinha é da versão certa (PostgreSQL $gravado)"
  fi
fi

echo
if [ "$erros" -gt 0 ]; then
  echo -e "${R}${erros} problema(s) acima.${F} Corrija e rode ${N}make verificar${F} de novo."
  echo "Dúvidas: docs/faq.md"
  echo; exit 1
fi
echo -e "${V}Tudo certo.${F} Próximo passo: ${N}make subir${F}"
echo
