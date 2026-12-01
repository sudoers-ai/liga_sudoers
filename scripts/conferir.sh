#!/usr/bin/env bash
# ==========================================================================
# make conferir e=N - "fiz certo?"
#
# Confere UMA etapa da trilha, item por item, olhando o ESTADO do ambiente
# (tabelas, linhas, dashboards), e nao o que voce digitou. So le: nao altera
# nada. Cada ❌ diz, entre parenteses, qual trecho do roteiro resolve.
#
#   scripts/conferir.sh 0   ambiente               (README.md)
#   scripts/conferir.sh 1   transacional           (etapas/01_transacional)
#   scripts/conferir.sh 2   DW local               (etapas/02_dw_local)
#   scripts/conferir.sh 3   DW externo             (etapas/03_dw_externo)
#   scripts/conferir.sh 4   Apache Hop             (etapas/04_apache_hop)
#   scripts/conferir.sh 5   dashboards             (etapas/05_dashboards)
#   scripts/conferir.sh 6   demandas               (modelagem/demandas)
#
# As conferencias em si estao em tests/trilha.py.
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh

e="${1:-}"
case "$e" in
  [0-6]) ;;
  *)
    echo "uso: make conferir e=N   (N é a etapa, de 0 a 6)"
    echo "     0 ambiente | 1 transacional | 2 DW local | 3 DW externo"
    echo "     4 Apache Hop | 5 dashboards | 6 demandas"
    exit 1 ;;
esac

docker_ok || exit 1

# o estado de cada servico, no formato servico=estado,servico=estado
estados=""; criados=0
for s in $SERVICOS; do
  st=$(saude "$s")
  [ "$st" != ausente ] && criados=$((criados + 1))
  estados="$estados${estados:+,}$s=$st"
done

if [ "$criados" = 0 ]; then
  echo
  echo -e "  ${R}❌${F} Nenhum serviço no ar. Suba o ambiente com ${N}make subir${F} e confira de novo."
  echo; exit 1
fi

# Da etapa 1 em diante os dois bancos precisam estar prontos. Se estiverem
# so iniciando, espera; se estiverem parados, diz o que fazer.
if [ "$e" != 0 ]; then
  fora=""
  for s in postgres_liga_sudoers postgres_liga_sudoers_dw; do
    case "$(saude "$s")" in healthy|starting) ;; *) fora="$fora $s" ;; esac
  done
  if [ -n "$fora" ]; then
    echo
    echo -e "  ${R}❌${F} Fora do ar:$fora. Rode ${N}make subir${F} (e veja o estado com: make status)"
    echo; exit 1
  fi
  bash scripts/esperar.sh || exit 1
fi

estados="$estados,hop_conexoes=$(conexoes_hop)"
ferramentas python tests/trilha.py conferir "$e" "$estados"
