# 3️⃣ Modelagem dimensional externa

> ⬅️ [README principal](../../README.md) · Etapa 3 de 6

Na etapa 2 o Data Warehouse morava dentro do banco de vendas. Na vida real ele
fica em **outro servidor**, para que as análises não atrapalhem quem vende. O
dado precisa então viajar, e esse caminho é o **ETL**: *Extract* (extrair),
*Transform* (transformar) e *Load* (carregar).

Nesta etapa você faz o ETL **na mão**, um passo de cada vez.

![O caminho dos dados](../../modelagem/datawarehouse_simulator/old_school.png "Do transacional ao dimensional")

> 📺 **Para assistir antes** (opcional):
> - [Aula 07 - DW Externo](https://www.youtube.com/watch?v=YvG3cfjZTPo&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT)
> - [Data Modeling 06 - Construindo meu Data Warehouse (DW)](https://www.youtube.com/watch?v=7iB8tvWbVpw&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8)
> - [Data Modeling 07 - O poder do ETL e do SQL para manipular os dados](https://www.youtube.com/watch?v=DHinno_tFmc&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8)

**Antes de começar:** a etapa 1 tem que estar feita (`make conferir e=1`).

---

## Como trabalhar nesta etapa

Quase tudo aqui é digitado **dentro do container do banco transacional**. No
seu terminal:

```bash
docker exec -it postgres_liga_sudoers bash
```

O prompt muda para algo como `root@3f2a...:/#`. Para não digitar a senha
(`password`) a cada comando, guarde-a nesta sessão:

<!-- rodar: bash-oltp -->
```bash
export PGPASSWORD=password
```

> Os blocos marcados com **🐚 no container** são para colar aí. Para sair,
> digite `exit`.

---

## 3.1 Pessoas: extrair, transformar e carregar

Comece com a staging do DW vazia. **🐚 no container:**

<!-- rodar: bash-oltp -->
```bash
psql -U sudoers -d liga_sudoers_dw -h postgres_liga_sudoers_dw -c "TRUNCATE stg_pessoas, stg_pedidos, stg_produtos;"
```

```
TRUNCATE TABLE
```

Repare no `-h postgres_liga_sudoers_dw`: você está no container do
transacional, mas o comando foi para o **outro** servidor.

**E — Extract.** Extraia a tabela `pessoas` para um arquivo. **🐚 no container:**

![Extract](../../modelagem/datawarehouse_simulator/oltp.png "Extraindo do transacional")

<!-- rodar: bash-oltp -->
```bash
pg_dump -a -U sudoers -d liga_sudoers --table=pessoas > /tmp/pessoas.sql
grep "^COPY" /tmp/pessoas.sql
```

```
COPY public.pessoas (id, nome, sexo, dt_nasc, created_at, updated_at) FROM stdin;
```

O arquivo quer gravar numa tabela `pessoas`, que **não existe** no DW. Lá ela
se chama `stg_pessoas`.

**T — Transform.** Troque o nome. **🐚 no container:**

![Transform](../../modelagem/datawarehouse_simulator/etl.png "Transformando")

<!-- rodar: bash-oltp -->
```bash
cat /tmp/pessoas.sql | sed s'/pessoas/stg_pessoas/g' > /tmp/pessoas_transform.sql
grep "^COPY" /tmp/pessoas_transform.sql
```

```
COPY public.stg_pessoas (id, nome, sexo, dt_nasc, created_at, updated_at) FROM stdin;
```

**L — Load.** Carregue no DW. **🐚 no container:**

![Load](../../modelagem/datawarehouse_simulator/olap.png "Carregando no DW")

<!-- rodar: bash-oltp -->
```bash
psql -U sudoers -d liga_sudoers_dw -h postgres_liga_sudoers_dw < /tmp/pessoas_transform.sql
```

```
SET
SET
SET
SET
SET
SET
 set_config
------------

(1 row)

SET
SET
SET
SET
COPY 20
```

A última linha, `COPY 20`, são as 20 pessoas.

---

## 3.2 Produtos e pedidos: a transformação na consulta

Estes dois pedem uma transformação maior: o produto leva a categoria, e o
pedido leva os itens e a auditoria. É mais fácil transformar já na extração,
com um `SELECT`. **🐚 no container:**

<!-- rodar: bash-oltp -->
```bash
psql -U sudoers -d liga_sudoers -h postgres_liga_sudoers -c 'COPY
(SELECT p.id, c.descricao, p.descricao, p.created_at, p.updated_at
    FROM produtos p INNER JOIN categorias c ON c.id = p.id_categoria)
TO STDOUT WITH (FORMAT text);' > /tmp/produtos.sql
```

<!-- rodar: bash-oltp -->
```bash
psql -U sudoers -d liga_sudoers -h postgres_liga_sudoers -c 'COPY
(SELECT p.id AS id_pedido, p.id_pessoa, i.id_produto, a.dispositivo, a.geohash, a.telefone, p.dt_venda, i.qtde, i.valor_total AS valor_unit, p.valor_total
        FROM pedidos p
            INNER JOIN itens_pedidos i
            ON p.id = i.id_pedido
            INNER JOIN auditoria_pedidos a
            ON p.id = a.id_pedido)
    TO STDOUT WITH (FORMAT text);' > /tmp/pedidos.sql
```

Os dois não mostram nada: o resultado foi para os arquivos. Conte as linhas.
**🐚 no container:**

<!-- rodar: bash-oltp -->
```bash
wc -l /tmp/produtos.sql /tmp/pedidos.sql
```

```
   160 /tmp/produtos.sql
  5997 /tmp/pedidos.sql
  6157 total
```

---

## 3.3 Carregar na staging

**🐚 no container:**

<!-- rodar: bash-oltp -->
```bash
psql -U sudoers -d liga_sudoers_dw -h postgres_liga_sudoers_dw -c "COPY stg_produtos FROM STDIN;" < /tmp/produtos.sql
psql -U sudoers -d liga_sudoers_dw -h postgres_liga_sudoers_dw -c "COPY stg_pedidos FROM STDIN;" < /tmp/pedidos.sql
```

```
COPY 160
COPY 5997
```

---

## 3.4 Da staging para as dimensões e a fato

São os mesmos três comandos da etapa 2, agora no servidor do DW. Eles também
estão no arquivo
[`datawarehouse_extern.sql`](../../modelagem/datawarehouse_simulator/datawarehouse_extern.sql).

**Pessoas. 🐚 no container:**

<!-- rodar: bash-oltp -->
```bash
psql -U sudoers -d liga_sudoers_dw -h postgres_liga_sudoers_dw -c "INSERT INTO dim_pessoas (id, nome, sexo, dt_nasc, created_at, updated_at)
    SELECT id, nome, sexo, dt_nasc, created_at, updated_at
    FROM stg_pessoas pessoas
    WHERE NOT EXISTS (
        SELECT 1
        FROM dim_pessoas dp
        WHERE pessoas.id = dp.id
        AND pessoas.nome = dp.nome
        AND pessoas.sexo = dp.sexo
        AND pessoas.dt_nasc = dp.dt_nasc
        AND pessoas.created_at = dp.created_at
        AND pessoas.updated_at = dp.updated_at
    );"
```

```
INSERT 0 20
```

**Produtos. 🐚 no container:**

<!-- rodar: bash-oltp -->
```bash
psql -U sudoers -d liga_sudoers_dw -h postgres_liga_sudoers_dw -c "INSERT INTO dim_produtos(id, cat_desc, descricao, created_at, updated_at)
    SELECT p.id, p.cat_desc, p.descricao, p.created_at, p.updated_at
    FROM stg_produtos p
    WHERE NOT EXISTS (
        SELECT 1
        FROM dim_produtos dp
        WHERE p.id = dp.id
        AND p.cat_desc = dp.cat_desc
        AND p.descricao = dp.descricao
        AND p.created_at = dp.created_at
        AND p.updated_at = dp.updated_at
);"
```

```
INSERT 0 160
```

**Fato. 🐚 no container:**

<!-- rodar: bash-oltp -->
```bash
psql -U sudoers -d liga_sudoers_dw -h postgres_liga_sudoers_dw -c "INSERT INTO fato_pedidos(id_pedido, sk_pessoa, sk_produto, dispositivo, geohash, telefone, dt_venda, qtde, valor_unit, total)
    SELECT s.id_pedido, sk_pessoa, sk_produto, dispositivo, geohash, telefone, dt_venda, qtde, valor_unit, valor_total
        FROM stg_pedidos s
            INNER JOIN dim_pessoas dp
                ON dp.id = s.id_pessoa
            INNER JOIN dim_produtos pr
                ON pr.id = s.id_produto
WHERE NOT EXISTS (
    SELECT 1
    FROM fato_pedidos
    WHERE fato_pedidos.id_pedido = s.id_pedido
      AND fato_pedidos.sk_pessoa = dp.sk_pessoa
      AND fato_pedidos.sk_produto = pr.sk_produto
      AND fato_pedidos.dt_venda = s.dt_venda
      AND fato_pedidos.total = s.valor_total
);"
```

```
INSERT 0 5997
```

---

## 3.5 A mesma pergunta nos dois servidores

No **transacional. 🐚 no container:**

<!-- rodar: bash-oltp -->
```bash
psql -U sudoers -d liga_sudoers -h postgres_liga_sudoers -c "SELECT geohash, cat_desc, EXTRACT(MONTH FROM dt_venda) as mes, avg(COALESCE(valor_unit, 0 )) as media, sum(COALESCE(valor_unit, 0 )) as total
FROM ( -- VIEW
    SELECT c.descricao as cat_desc, *
    FROM pedidos p
            INNER JOIN auditoria_pedidos a ON a.id_pedido = p.id
            INNER JOIN itens_pedidos ip
                INNER JOIN produtos pr
                    INNER JOIN categorias c ON c.id = pr.id_categoria
                ON pr.id = ip.id_produto
            ON ip.id_pedido = p.id
) fato_pedidos
GROUP BY 1, 2, 3, mes
ORDER BY 1, 3, 2, mes LIMIT 5;"
```

```
 geohash |    cat_desc    | mes |        media         |  total
---------+----------------+-----+----------------------+----------
 6gyc    | Brinquedos     |   6 | 578.9420000000000000 | 17368.26
 6gyc    | Construção     |   6 | 633.4960526315789474 | 24072.85
 6gyc    | Moda Feminina  |   6 | 535.9062500000000000 |  8574.50
 6gyc    | Moda Masculina |   6 | 605.1175000000000000 | 29045.64
 6gyc    | Supermecado    |   6 |  15.1812500000000000 |   607.25
(5 rows)
```

No **dimensional. 🐚 no container:**

<!-- rodar: bash-oltp -->
```bash
psql -U sudoers -d liga_sudoers_dw -h postgres_liga_sudoers_dw -c "SELECT geohash, cat_desc, EXTRACT(MONTH FROM dt_venda) as mes, avg(COALESCE(valor_unit, 0 )) as media, sum(COALESCE(valor_unit, 0 )) as total
FROM fato_pedidos fp
    INNER JOIN dim_produtos dpr ON dpr.sk_produto = fp.sk_produto
GROUP BY 1, 2, 3, mes
ORDER BY 1, 3, 2, mes LIMIT 5;"
```

```
 geohash |    cat_desc    | mes |        media         |  total
---------+----------------+-----+----------------------+----------
 6gyc    | Brinquedos     |   6 | 578.9420000000000000 | 17368.26
 6gyc    | Construção     |   6 | 633.4960526315789474 | 24072.85
 6gyc    | Moda Feminina  |   6 | 535.9062500000000000 |  8574.50
 6gyc    | Moda Masculina |   6 | 605.1175000000000000 | 29045.64
 6gyc    | Supermecado    |   6 |  15.1812500000000000 |   607.25
(5 rows)
```

Os mesmos números, em servidores diferentes. Saia do container com `exit`.

---

## ✔️ Confira a etapa 3

No seu terminal, **fora do container** e na pasta do repositório:

<!-- rodar: shell -->
```bash
make conferir e=3
```

```
Conferindo a etapa 3 - Modelagem dimensional externa (etapas/03_dw_externo/README.md)

  ✅ dim_pessoas carregada: 20 pessoas
  ✅ dim_produtos carregada: 160 produtos, com a categoria junto
  ✅ fato_pedidos tem todos os itens vendidos até a carga: 5997
  ✅ a soma das vendas no dimensional é igual à do transacional: 2872508.37

✅ Etapa 3 conferida. Roteiro seguinte: etapas/04_apache_hop/README.md
```

O que cada linha quer dizer:

* **dim_pessoas** e **dim_produtos** — as dimensões chegaram inteiras;
* **fato_pedidos tem todos os itens** — nenhum item se perdeu na viagem;
* **a soma das vendas** — o total dos dois servidores é o mesmo.

Saiu algum ❌? O texto entre parênteses diz qual seção resolve. Corrija e rode
de novo: o comando só **lê** o ambiente.

---

## 🆘 Se algo deu errado

| O que apareceu | O que é | O que fazer |
|---|---|---|
| `psql: error: ... fe_sendauth: no password supplied` ou pede senha | Faltou o `export PGPASSWORD=password` nesta sessão | Rode o `export` (a senha é `password`) |
| `pg_dump: command not found` | Você está no seu terminal, e não no container | `docker exec -it postgres_liga_sudoers bash` |
| `relation "public.pessoas" does not exist` no Load | Você carregou o arquivo sem a transformação | Rode o `sed` (3.1) e carregue o `pessoas_transform.sql` |
| `INSERT 0 0` na fato | A staging ou as dimensões estão vazias | Confira os `COPY` (3.3) e os dois primeiros `INSERT` (3.4) |
| A staging ficou com o dobro de linhas | Os `COPY` rodaram duas vezes | Rode o `TRUNCATE` (3.1) e recomece a etapa |
| Baguncei tudo | — | `make reset-dw` esvazia o DW, e você refaz a etapa |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se algo deu errado» da etapa, rode `make conferir e=3` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

Mais em [docs/faq.md](../../docs/faq.md).

---

## ✅ Antes de seguir

* [ ] Sei apontar, nesta etapa, o que foi E, T e L
* [ ] Vi os mesmos números nos dois servidores
* [ ] Sei por que o DW fica em outro servidor
* [ ] `make conferir e=3` termina com **✅ Etapa 3 conferida**

Deu certo, e deu trabalho. Imagine fazer isso todo dia.

---

# ➡️ Continue em [etapas/04_apache_hop/README.md](../04_apache_hop/README.md)
