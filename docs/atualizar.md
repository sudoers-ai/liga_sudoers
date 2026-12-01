# 🔁 Atualizando o repositório

> ⬅️ [README principal](../README.md)

Para quem já tinha o `liga_sudoers` na máquina. Está começando agora? Pule esta
página.

## Antes do `git pull`

Duas coisas mudaram nos bancos:

* **A versão do PostgreSQL agora é fixa (18).** Antes o repositório pegava sempre
  a mais nova. Quando saía outra versão, o PostgreSQL se recusava a abrir os dados
  gravados pela anterior.
* **O Data Warehouse passa a guardar os dados.** Antes eles se perdiam a cada
  `docker compose down`.

> Já tinha atualizado em dezembro de 2026 ou depois? Os seus bancos já estão no
> formato novo: basta o `git pull` e o `docker compose up -d`.

O OLTP continua no mesmo lugar, mas **o DW vai aparecer vazio** depois da
atualização. Por isso, faça uma cópia antes. Com os containers no ar, na pasta do
repositório:

**1. Veja a sua versão e anote o primeiro número:**
```bash
docker exec postgres_liga_sudoers psql -U sudoers -d liga_sudoers -c "SHOW server_version;"
```

**2. Guarde uma cópia dos dois bancos:**
```bash
docker exec postgres_liga_sudoers pg_dump -U sudoers -d liga_sudoers --clean --if-exists > oltp_salvo.sql
docker exec postgres_liga_sudoers_dw pg_dump -U sudoers -d liga_sudoers_dw --clean --if-exists > dw_salvo.sql
```

Confira que os dois arquivos **não estão vazios** antes de continuar:
```bash
ls -lh oltp_salvo.sql dw_salvo.sql
```

**3. Atualize o repositório:**
```bash
git pull
```

**4. Faça o passo da sua versão:**

| A sua versão | O que fazer |
|---|---|
| **18** | Nada. Vá para o passo 5 |
| **19** ou mais nova | Diga ao Docker para continuar nela (troque o 19 pela sua): `echo "VERSAO_POSTGRES=19" >> .env` |
| **17** ou mais antiga | O banco antigo não abre na 18: é preciso recriá-lo e restaurar a cópia. Rode `docker compose down` e depois `docker volume rm liga_sudoers_pgdata_liga_sudoers` (⚠️ **apaga o OLTP antigo**: só rode com o `oltp_salvo.sql` conferido no passo 2) |

**5. Suba de novo:**
```bash
docker compose up -d
```

> Se o Docker reclamar de porta ocupada, rode `make verificar`: ele diz o que trocar.

**6. Restaure a cópia do DW:**
```bash
docker exec -i postgres_liga_sudoers_dw psql -q -U sudoers -d liga_sudoers_dw < dw_salvo.sql
```

Só se a sua versão era a **17 ou mais antiga**, restaure também o OLTP:
```bash
docker exec -i postgres_liga_sudoers psql -q -U sudoers -d liga_sudoers < oltp_salvo.sql
```

## 🆘 Já atualizei e o container não sobe

Os dados do OLTP **continuam guardados**. Veja qual versão os gravou:
```bash
docker logs postgres_liga_sudoers
```

Procure a linha `there appears to be PostgreSQL data in` e olhe a pasta que vem
logo abaixo dela. Siga só o caso que for o seu.

**Caso 1 — a pasta tem um número, como `/var/lib/postgresql/19/docker`.** O número
é a sua versão (no exemplo, a 19). O DW foi criado vazio na 18 durante a
atualização, então é preciso removê-lo antes de voltar para a sua versão:

```bash
docker compose down
docker volume rm liga_sudoers_pgdata_liga_sudoers_dw
echo "VERSAO_POSTGRES=19" >> .env
docker compose up -d
```

> ⚠️ O `docker volume rm` **apaga o DW**. Neste caso ele é o DW vazio que a
> atualização acabou de criar. Se você já carregou dados nele **depois** de
> atualizar, rode o ETL de novo no fim.

Depois rode o ETL para carregar o DW.

**Caso 2 — a pasta é só `/var/lib/postgresql`, sem número.** A sua versão é a **17
ou mais antiga**. Copie o OLTP com um container temporário:

```bash
docker compose down
docker run -d --name resgate -v liga_sudoers_pgdata_liga_sudoers:/var/lib/postgresql/data postgres:17
sleep 5
docker exec resgate pg_dump -U sudoers -d liga_sudoers --clean --if-exists > oltp_salvo.sql
docker rm -f resgate
ls -lh oltp_salvo.sql
```

Se o `pg_dump` reclamar que o container não está rodando, `docker logs resgate`
diz com qual versão os dados foram gravados: rode `docker rm -f resgate` e repita
trocando o `17` por ela.

**Só continue se o `oltp_salvo.sql` não estiver vazio.** Agora recrie o OLTP na 18 e
restaure a cópia:

```bash
docker volume rm liga_sudoers_pgdata_liga_sudoers
docker compose up -d
sleep 15
docker exec -i postgres_liga_sudoers psql -q -U sudoers -d liga_sudoers < oltp_salvo.sql
```

> ⚠️ O `docker volume rm` **apaga o OLTP antigo**: a partir daí, o que existe é o
> `oltp_salvo.sql`.

Depois rode o ETL para carregar o DW.

---

## O que mais mudou

* **Apache Hop:** a versão é fixa, e as conexões com os bancos já vêm prontas: não
  é mais preciso copiar os arquivos `.json` para dentro do container. Os pipelines
  carregam tudo em uma execução.
* **Pipelines antigos rodados mais de duas vezes** repetiam os produtos no DW.
  `make conferir e=3` avisa; para consertar, `make reset-dw` (⚠️ apaga o DW) e
  `make hop`.
* **Simuladores:** `make historico n=100` e `make streaming` rodam num container.
  O `python3 data_simulator/...` continua funcionando.
* **Portas:** as mesmas de antes, agora só em `localhost`. Para trocar, use o `.env`.

Depois de atualizar, confira tudo com `make verificar`, `make subir` e
`make conferir e=0`.
