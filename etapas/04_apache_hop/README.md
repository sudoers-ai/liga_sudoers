# 4️⃣ ETL com o Apache Hop

> ⬅️ [README principal](../../README.md) · Etapa 4 de 6

O **Apache Hop** faz o que você fez na mão na etapa 3, com caixas ligadas por
setas. Cada conjunto de caixas é um **pipeline**.

> 📺 **Para assistir antes** (opcional):
> - [Aula 08 - Apache Hop](https://www.youtube.com/watch?v=2sKr_Ok6o-M&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT)
> - [Data Modeling 08 - Movendo dados com ETL](https://www.youtube.com/watch?v=QoO1Q0JsrBs&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8)

**Antes de começar:** a etapa 3 tem que estar feita (`make conferir e=3`).

> **Assistiu aos vídeos?** Duas coisas ficaram mais fáceis: as conexões com os
> bancos já vêm prontas no Hop (não precisa copiar arquivo nenhum), e cada
> pipeline carrega tudo em **uma** execução (antes era preciso rodar duas
> vezes). A seção 4.2 explica o motivo.

---

## 4.1 Movimento novo na loja

O DW está em dia com o transacional. Faça a loja vender mais um pouco:

<!-- rodar: shell -->
```bash
make streaming ciclos=3
```

```
Iniciando geração de dados aleatórios para Streaming.
Gerando dados para Streaming.
	 Registro com fraude no dispositivo foi adicionado.
Gerando dados para Streaming.
	 Registro com fraude no geohash foi adicionado.
	 Registro com fraude no dispositivo foi adicionado.
Gerando dados para Streaming.
	 Registro com fraude no dispositivo foi adicionado.
Streaming concluído: 3 ciclos.
Conexão encerrada.
```

Cada ciclo cria 10 clientes e 10 pedidos, com a data de agora. (As linhas de
fraude são sorteadas: as suas podem ser outras, ou nenhuma.)

Veja que o DW ficou para trás:

<!-- rodar: shell falha-esperada -->
```bash
make conferir e=4
```

```
Conferindo a etapa 4 - ETL com o Apache Hop (etapas/04_apache_hop/README.md)

  ✅ Apache Hop no ar, com as conexões para os dois bancos
  ✅ movimento novo no transacional: 30 clientes criados pelo streaming
  ❌ nenhum dos clientes novos chegou ao DW: os pipelines ainda não rodaram (4.3 na interface, ou 4.4 no terminal: make hop)

1 item a corrigir. O texto entre parênteses diz como resolver. Roteiro desta etapa: etapas/04_apache_hop/README.md

make: *** [Makefile:57: conferir] Error 1
```

---

## 4.2 O que há num pipeline

Os pipelines ficam na pasta [`etl_sudoers/`](../../etl_sudoers), que o Hop
enxerga como `/files`:

| Pipeline | O que leva |
|---|---|
| `move_pessoas.hpl` | `pessoas` → `stg_pessoas` → `dim_pessoas` |
| `move_produtos.hpl` | `produtos` + `categorias` → `stg_produtos` → `dim_produtos` |
| `move_pedidos.hpl` | `pedidos` + itens + auditoria → `stg_pedidos` → `fato_pedidos` |

Todos têm as mesmas quatro caixas:

```
 ┌───────────┐     ┌──────────────┐     ┌──────────────────┐     ┌───────────────┐
 │  leitura  │ ──► │   staging    │ ──► │ espera a staging │ ──► │ dimensão/fato │
 │  (OLTP)   │     │ (esvazia e   │     │  (só passa no    │     │ (INSERT ...   │
 │           │     │   carrega)   │     │       fim)       │     │  NOT EXISTS)  │
 └───────────┘     └──────────────┘     └──────────────────┘     └───────────────┘
```

**Por que esperar?** As caixas de um pipeline trabalham **ao mesmo tempo**. Sem
a terceira, o `INSERT` rodaria antes de a staging encher, e o dado só chegaria
na execução seguinte. Era por isso que os vídeos pediam para rodar duas vezes.

> ⚠️ **A ordem importa:** pessoas e produtos primeiro, **pedidos por último**. A
> fato precisa achar as chaves nas dimensões.

---

## 4.3 Rodando na interface

1. Abra **http://localhost:8080** no navegador (ou a `PORTA_HOP` do seu
   `.env`). O Hop leva alguns segundos para abrir.
2. Abra o arquivo **`/files/move_pessoas.hpl`** (menu *File → Open*).
3. Olhe as quatro caixas e clique duas vezes em cada uma para ver o que faz.
4. Execute o pipeline (o botão ▶️). Se ele perguntar a configuração de
   execução, escolha **local**.
5. Repita com **`/files/move_produtos.hpl`** e, **por último**, com
   **`/files/move_pedidos.hpl`**.

> Se a página pedir usuário e senha, use `cluster` e `cluster`.

---

## 4.4 Rodando no terminal

O mesmo, sem abrir o navegador:

<!-- rodar: shell -->
```bash
make hop
```

```
▶ move_pessoas
▶ move_produtos
▶ move_pedidos
✅ pipelines concluidos.
```

Por trás do atalho está o `hop-run`, o executor do Hop. É assim que um
pipeline roda em produção, agendado e sem ninguém olhando:

<!-- rodar: shell -->
```bash
docker exec etl_scripts /usr/local/tomcat/webapps/ROOT/hop-run.sh -f /files/move_pessoas.hpl --project default --runconfig local | grep "stg_pessoas.0 - Finished"
```

```
2026/12/01 04:23:53 - stg_pessoas.0 - Finished processing (I=0, O=50, R=50, W=50, U=0, E=0)
```

O `O=50` são as 50 pessoas que a caixa `stg_pessoas` gravou na staging: as 20
do cadastro e as 30 do streaming, e `E=0` quer dizer nenhum erro. (A data e a
hora serão as suas.)

**Pode rodar quantas vezes quiser.** O `NOT EXISTS` não deixa repetir:

<!-- rodar: shell -->
```bash
make hop
```

<!-- rodar: dw -->
```sql
SELECT (SELECT count(*) FROM dim_pessoas)  AS dim_pessoas,
       (SELECT count(*) FROM dim_produtos) AS dim_produtos;
```

```
 dim_pessoas | dim_produtos
-------------+--------------
          50 |          160
(1 row)
```

(Esta consulta é no DW: `make psql-dw`.)

---

## 4.5 Carga incremental

Os três de cima leem **tudo** a cada vez. Os `_incremental` leem só o dia que
você pedir, no parâmetro `REFERENCE_DATE`. Peça o dia de hoje:

<!-- rodar: shell -->
```bash
for p in pessoas produtos pedidos; do
  docker exec etl_scripts /usr/local/tomcat/webapps/ROOT/hop-run.sh -f /files/move_${p}_incremental.hpl --project default --runconfig local --parameters REFERENCE_DATE=$(date +%F) > /dev/null && echo "move_${p}_incremental: ok"
done
```

```
move_pessoas_incremental: ok
move_produtos_incremental: ok
move_pedidos_incremental: ok
```

Quantas linhas vieram desta vez? No DW (`make psql-dw`):

<!-- rodar: dw -->
```sql
SELECT (SELECT count(*) FROM stg_pedidos)  AS lidas_hoje,
       (SELECT count(*) FROM fato_pedidos) AS total_na_fato;
```

```
 lidas_hoje | total_na_fato
------------+---------------
         94 |          6091
(1 row)
```

Só os itens de hoje foram lidos, e a fato continua igual, porque eles já
estavam lá. Com milhões de pedidos, ler só o dia é a diferença entre minutos e
horas.

---

## ✔️ Confira a etapa 4

No terminal, na pasta do repositório:

<!-- rodar: shell -->
```bash
make conferir e=4
```

```
Conferindo a etapa 4 - ETL com o Apache Hop (etapas/04_apache_hop/README.md)

  ✅ Apache Hop no ar, com as conexões para os dois bancos
  ✅ movimento novo no transacional: 30 clientes criados pelo streaming
  ✅ os pipelines levaram tudo: 30 clientes novos no DW, 6091 itens na fato, soma igual à do transacional
  ✅ DW em dia com o transacional

✅ Etapa 4 conferida. Roteiro seguinte: etapas/05_dashboards/README.md
```

O que cada linha quer dizer:

* **Apache Hop no ar, com as conexões** — ele conhece os dois bancos;
* **movimento novo** — o streaming da seção 4.1 rodou;
* **os pipelines levaram tudo** — os clientes novos chegaram ao DW, e a soma
  das vendas é a do transacional;
* **DW em dia** — não há pedido que o DW ainda não viu. Se o streaming rodou
  depois dos pipelines, esta linha vem como ⚠️: `make hop` traz o que falta.

(Os seus números serão outros: o histórico e o streaming são sorteados.)

Saiu algum ❌? O texto entre parênteses diz como resolver. Corrija e rode de
novo: o comando só **lê** o ambiente.

---

## 🆘 Se algo deu errado

| O que apareceu | O que é | O que fazer |
|---|---|---|
| `❌ o pipeline move_... falhou` | O Hop não achou um dos bancos, ou ainda está abrindo | `make status`; espere os 5 serviços ficarem prontos e rode de novo. Se continuar, `make consertar` |
| `http://localhost:8080` não abre | O Hop ainda está subindo, ou a porta é outra | `make status` e a `PORTA_HOP` do seu `.env` |
| A fato não recebeu os pedidos novos | `move_pedidos` rodou antes dos outros dois | Rode os três na ordem (`make hop`) |
| A conferência fala em **cópias** em `dim_produtos` | Você rodou os pipelines antigos, que repetiam os produtos | `make reset-dw` e `make hop` |
| Mudei um pipeline e quero voltar | — | `git checkout etl_sudoers/` (⚠️ desfaz as suas mudanças nessa pasta) |

Mais em [docs/faq.md](../../docs/faq.md).

---

## ✅ Antes de seguir

* [ ] Abri um pipeline na interface e sei o que cada caixa faz
* [ ] Rodei os três, com `move_pedidos` por último
* [ ] Sei por que existe a caixa "espera a staging"
* [ ] Sei a diferença entre a carga completa e a incremental
* [ ] `make conferir e=4` termina com **✅ Etapa 4 conferida**

---

# ➡️ Continue em [etapas/05_dashboards/README.md](../05_dashboards/README.md)
