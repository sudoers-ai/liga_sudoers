#!/usr/bin/env bash
# ==========================================================================
# Junta, num relatorio so, tudo que o instrutor precisa para te ajudar.
# Copie a saida inteira e mande para ele.
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.."
linha() { echo; echo "==================== $1 ===================="; }
semcor() { sed 's/\x1b\[[0-9;]*m//g'; }

linha "sistema"
uname -a
docker --version 2>&1
docker compose version 2>&1
echo "memoria do Docker: $(( $(docker info --format '{{.MemTotal}}' 2>/dev/null || echo 0) / 1024 / 1024 )) MB"

linha "arquivo .env"
[ -f .env ] && cat .env || echo "(sem .env - usando os padroes)"

linha "containers"
docker compose ps -a

linha "onde o aluno esta na trilha (make status)"
bash scripts/status.sh 2>&1 | semcor

for e in 0 1 2 3 4; do
  linha "make conferir e=$e"
  bash scripts/conferir.sh $e 2>&1 | semcor
done

for c in postgres_liga_sudoers postgres_liga_sudoers_dw etl_scripts metabase; do
  linha "ultimas linhas do log: $c"
  docker logs --tail 15 "$c" 2>&1
done
