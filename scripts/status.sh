#!/usr/bin/env bash
# ==========================================================================
# make status - "onde eu parei?"
#
# Mostra os servicos e, para cada etapa da trilha, o que ja foi feito. E o
# comando do comeco de cada sessao de estudo. So le: nao altera nada.
#
# O detalhe de uma etapa, item por item:  make conferir e=N
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh

docker_ok || exit 1

echo
prontos=0; criados=0; linha=""
for s in $SERVICOS; do
  case "$(saude "$s")" in
    healthy)  prontos=$((prontos + 1)); criados=$((criados + 1)); bola="${V}●${F}" ;;
    starting) criados=$((criados + 1)); bola="${A}●${F}" ;;
    ausente)  bola="${C}○${F}" ;;
    *)        criados=$((criados + 1)); bola="${R}●${F}" ;;
  esac
  linha="$linha${linha:+   }$bola $s"
done

if [ "$criados" = 0 ]; then
  echo -e "  ${N}serviços${F}  ${C}nenhum no ar${F}"
  echo
  echo -e "  Suba o ambiente com ${N}make subir${F} (o seu progresso fica guardado entre uma aula e outra)."
  echo; exit 0
fi

echo -e "  ${N}serviços${F}  $prontos de 5 prontos"
echo -e "   $linha"
if [ "$prontos" -lt 5 ]; then
  echo -e "   ${C}● verde: pronto   ● amarelo: iniciando (espere e rode de novo)   ● vermelho: parado   ○ não criado${F}"
  echo -e "   ${C}Parado ou não criado? Rode make subir. O motivo de um serviço não subir: make logs s=NOME${F}"
fi
echo

if [ "$(saude postgres_liga_sudoers)" != healthy ] || [ "$(saude postgres_liga_sudoers_dw)" != healthy ]; then
  echo -e "  ${A}Os dois bancos (postgres_liga_sudoers e postgres_liga_sudoers_dw) precisam estar prontos para mostrar as etapas.${F}"
  echo; exit 0
fi

ferramentas python tests/trilha.py status
