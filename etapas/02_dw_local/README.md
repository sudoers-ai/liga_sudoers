# 2️⃣ Modelagem dimensional local

> ⬅️ [README principal](../../README.md) · Etapa 2 de 6

Aqui você constrói um Data Warehouse **dentro do próprio banco transacional**,
no schema `dw`, só com SQL. É o jeito mais simples de ver a ideia: as mesmas
vendas, em outro desenho, sem sair do lugar.

Todos os comandos desta etapa estão no arquivo
[`datawarehouse_local.sql`](../../modelagem/datawarehouse_simulator/datawarehouse_local.sql).
**Execute um por um**, na ordem, e leia o que cada um faz.

> 📺 **Para assistir antes** (opcional):
> - [Aula 06 - DW Local](https://www.youtube.com/watch?v=VWcZICFUXks&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT)
> - [Data Modeling 03 - Entendendo o transacional e suas limitações na modelagem analítica](https://www.youtube.com/watch?v=5o1Dxz91rKY&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8)
> - [Data Modeling 05 - Avançando para uma modelagem dimensional](https://www.youtube.com/watch?v=DZi_7rLBguk&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8)

**Antes de começar:** a etapa 1 tem que estar feita (`make conferir e=1`).

---

## Como trabalhar nesta etapa

Use **dois terminais**, os dois na pasta do repositório. No primeiro, abra o
banco transacional e deixe aberto; é nele que você cola os blocos SQL:

```bash
make psql-oltp
```

No segundo, peça a conferência quando quiser saber o que falta:

<!-- rodar: shell falha-esperada -->
```bash
make conferir e=2
```

```
Conferindo a etapa 2 - Modelagem dimensional local (etapas/02_dw_local/README.md)

  ❌ dw.dim_pessoas tem 0 das 20 pessoas (2.2: INSERT INTO dw.dim_pessoas)
  ❌ dw.dim_produtos tem 0 dos 160 produtos (2.3: INSERT INTO dw.dim_produtos)
  ❌ dw.stg_pedidos e dw.fato_pedidos estão vazias (2.4: TRUNCATE e INSERT INTO dw.stg_pedidos)

3 itens a corrigir. O texto entre parênteses diz como resolver. Roteiro desta etapa: etapas/02_dw_local/README.md

make: *** [Makefile:57: conferir] Error 1
```

São as três coisas que você vai fazer. Cada ❌ diz em que seção está a solução.

> **Prefere entrar como nos vídeos?** Dá no mesmo:
> `docker exec -it postgres_liga_sudoers bash` e, lá dentro,
> `psql -U sudoers -d liga_sudoers -h postgres_liga_sudoers` (senha `password`).

> Se o resultado de uma consulta ocupar a tela inteira, o `psql` abre um
> paginador: aperte `q` para voltar.

---

## 2.1 O que o transacional responde bem (e o que não)

**Consulta operacional:** poucas linhas, direto ao ponto.

<!-- rodar: oltp -->
```sql
SELECT * FROM pessoas LIMIT 10;
```

```
     id      |      nome       | sexo |  dt_nasc   |         created_at         |         updated_at
-------------+-----------------+------+------------+----------------------------+----------------------------
 12345678901 | Carlos Silva    | M    | 1985-05-15 | 2025-01-12 20:04:17.585687 | 2026-12-01 04:22:45.59496
 23456789012 | Maria Oliveira  | F    | 1990-03-22 | 2025-01-12 20:04:17.585687 | 2026-12-01 04:22:45.595272
 34567890123 | José Santos     | M    | 1978-12-10 | 2025-01-12 20:04:17.585687 | 2026-12-01 04:22:45.595603
 45678901234 | Ana Souza       | F    | 1980-07-30 | 2025-01-12 20:04:17.585687 | 2026-12-01 04:22:45.595846
...
```

**Quem comprou nos últimos 2 dias:**

<!-- rodar: oltp -->
```sql
SELECT p.nome, MAX(pe.dt_venda)
FROM pessoas p INNER JOIN pedidos pe ON pe.id_pessoa = p.id
WHERE dt_venda >= now() - interval '2 days'
GROUP BY 1 LIMIT 10;
```

```
       nome       |            max
------------------+----------------------------
 Carolina Freitas | 2026-11-30 04:23:21.067497
 Daniel Teixeira  | 2026-11-30 04:23:21.296997
 Maria Oliveira   | 2026-11-30 04:23:20.669588
 Carlos Silva     | 2026-11-30 04:23:20.12424
...
```

(As suas linhas serão outras; pode até não haver nenhuma.)

**Consulta analítica simples:** o total por cliente nos últimos 7 dias.

<!-- rodar: oltp -->
```sql
SELECT pes.nome, sum(p.valor_total)
FROM pedidos p
        INNER JOIN pessoas pes ON pes.id = p.id_pessoa
WHERE dt_venda >= now() - interval '7 days'
GROUP BY 1 ORDER BY 2 DESC LIMIT 10;
```

```
       nome       |   sum
------------------+----------
 Carlos Silva     | 12201.94
 Pedro Lima       | 12114.37
 José Santos      |  9497.93
 Paulo Pereira    |  7284.14
...
```

**Consulta analítica de verdade:** valor médio e total por mês, categoria e
lugar.

<!-- rodar: oltp -->
```sql
SELECT geohash, cat_desc, EXTRACT(MONTH FROM dt_venda) as mes, avg(COALESCE(valor_unit, 0 )) as media, sum(COALESCE(valor_unit, 0 )) as total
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
ORDER BY 1, 3, 2, mes;
```

```
 geohash |    cat_desc    | mes |        media         |  total
---------+----------------+-----+----------------------+----------
 6gyc    | Brinquedos     |   6 | 578.9420000000000000 | 17368.26
 6gyc    | Construção     |   6 | 633.4960526315789474 | 24072.85
 6gyc    | Moda Feminina  |   6 | 535.9062500000000000 |  8574.50
 6gyc    | Moda Masculina |   6 | 605.1175000000000000 | 29045.64
...
```

Funcionou, mas conte: são **5 tabelas** juntas para uma pergunta só. Com
milhões de pedidos, essa consulta fica lenta e disputa o banco com quem está
vendendo. É esse o problema que o modelo dimensional resolve.

---

## 2.2 A dimensão de pessoas

Uma **dimensão** guarda *quem*, *o quê*, *onde*. O comando abaixo leva para
`dw.dim_pessoas` as pessoas que ainda não estão lá:

<!-- rodar: oltp -->
```sql
INSERT INTO dw.dim_pessoas (id, nome, sexo, dt_nasc, created_at, updated_at)
    SELECT id, nome, sexo, dt_nasc, created_at, updated_at
    FROM pessoas
    WHERE NOT EXISTS (
        SELECT 1
        FROM dw.dim_pessoas
        WHERE pessoas.id = dw.dim_pessoas.id
        AND pessoas.nome = dw.dim_pessoas.nome
        AND pessoas.sexo = dw.dim_pessoas.sexo
        AND pessoas.dt_nasc = dw.dim_pessoas.dt_nasc
        AND pessoas.created_at = dw.dim_pessoas.created_at
        AND pessoas.updated_at = dw.dim_pessoas.updated_at
    );
```

```
INSERT 0 20
```

Repare no `WHERE NOT EXISTS`: ele compara **todos** os campos. Uma pessoa que
já está lá igual não entra de novo; uma que mudou entra como **outra linha**,
com outra `sk_pessoa`. Cole o bloco outra vez e veja `INSERT 0 0`:

<!-- rodar: oltp -->
```sql
INSERT INTO dw.dim_pessoas (id, nome, sexo, dt_nasc, created_at, updated_at)
    SELECT id, nome, sexo, dt_nasc, created_at, updated_at
    FROM pessoas
    WHERE NOT EXISTS (
        SELECT 1
        FROM dw.dim_pessoas
        WHERE pessoas.id = dw.dim_pessoas.id
        AND pessoas.nome = dw.dim_pessoas.nome
        AND pessoas.sexo = dw.dim_pessoas.sexo
        AND pessoas.dt_nasc = dw.dim_pessoas.dt_nasc
        AND pessoas.created_at = dw.dim_pessoas.created_at
        AND pessoas.updated_at = dw.dim_pessoas.updated_at
    );
```

```
INSERT 0 0
```

---

## 2.3 A dimensão de produtos

<!-- rodar: oltp -->
```sql
INSERT INTO dw.dim_produtos(id, cat_desc, descricao, created_at, updated_at)
    SELECT p.id, c.descricao, p.descricao, p.created_at, p.updated_at
    FROM produtos p
        INNER JOIN categorias c ON c.id = p.id_categoria
    WHERE NOT EXISTS (
        SELECT 1
        FROM dw.dim_produtos
        WHERE p.id = dw.dim_produtos.id
        AND c.descricao = dw.dim_produtos.cat_desc
        AND p.descricao = dw.dim_produtos.descricao
        AND p.created_at = dw.dim_produtos.created_at
        AND p.updated_at = dw.dim_produtos.updated_at
);
```

```
INSERT 0 160
```

Aqui a categoria vem **junto** do produto (`cat_desc`), repetida em cada
linha. No transacional isso seria um erro de normalização. Na dimensão é de
propósito: a consulta não precisa mais da tabela `categorias`.

---

## 2.4 A staging

A fato precisa das chaves das dimensões (`sk_`), e os pedidos só têm os `id`
do transacional. A **staging** é a mesa de trabalho: os dados chegam nela, e
dela saem transformados. Primeiro, limpe a mesa:

<!-- rodar: oltp -->
```sql
TRUNCATE dw.stg_pedidos;
```

```
TRUNCATE TABLE
```

Depois, traga uma linha por **item** vendido:

<!-- rodar: oltp -->
```sql
INSERT INTO dw.stg_pedidos (id_pedido, id_pessoa, id_produto, dispositivo, geohash, telefone, dt_venda, qtde, valor_unit, valor_total)
    SELECT p.id AS id_pedido, p.id_pessoa, i.id_produto, a.dispositivo, a.geohash, a.telefone, p.dt_venda, i.qtde, i.valor_total AS valor_unit, p.valor_total
    FROM pedidos p
        INNER JOIN itens_pedidos i
        ON p.id = i.id_pedido
        INNER JOIN auditoria_pedidos a
        ON p.id = a.id_pedido;
```

```
INSERT 0 5997
```

---

## 2.5 A fato

A **fato** guarda *o que aconteceu*: uma linha por item vendido, com as chaves
das dimensões no lugar dos `id`:

<!-- rodar: oltp -->
```sql
INSERT INTO dw.fato_pedidos(id_pedido, sk_pessoa, sk_produto, dispositivo, geohash, telefone, dt_venda, qtde, valor_unit, total)
    SELECT s.id_pedido, sk_pessoa, sk_produto, dispositivo, geohash, telefone, dt_venda, qtde, valor_unit, valor_total
        FROM dw.stg_pedidos s
            INNER JOIN dw.dim_pessoas dp
                ON dp.id = s.id_pessoa
            INNER JOIN dw.dim_produtos pr
                ON pr.id = s.id_produto
WHERE NOT EXISTS (
    SELECT 1
    FROM dw.fato_pedidos
    WHERE dw.fato_pedidos.id_pedido = s.id_pedido
      AND dw.fato_pedidos.sk_pessoa = dp.sk_pessoa
      AND dw.fato_pedidos.sk_produto = pr.sk_produto
      AND dw.fato_pedidos.dt_venda = s.dt_venda
      AND dw.fato_pedidos.total = s.valor_total
);
```

```
INSERT 0 5997
```

Agora compare. A pergunta de antes, no modelo transacional:

<!-- rodar: oltp -->
```sql
SELECT geohash, cat_desc, EXTRACT(MONTH FROM dt_venda) as mes, avg(COALESCE(valor_unit, 0 )) as media, sum(COALESCE(valor_unit, 0 )) as total
FROM (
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
ORDER BY 1, 3, 2, mes LIMIT 5;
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

E a mesma pergunta no modelo dimensional:

<!-- rodar: oltp -->
```sql
SELECT geohash, cat_desc, EXTRACT(MONTH FROM dt_venda) as mes, avg(COALESCE(valor_unit, 0 )) as media, sum(COALESCE(valor_unit, 0 )) as total
FROM dw.fato_pedidos fp
    INNER JOIN dw.dim_produtos dpr ON dpr.sk_produto = fp.sk_produto
GROUP BY 1, 2, 3, mes
ORDER BY 1, 3, 2, mes LIMIT 5;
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

**O mesmo resultado, com 2 tabelas em vez de 5.** É para isso que serve o star
schema.

---

## 2.6 Exercício: o histórico da dimensão

O que acontece quando uma pessoa **muda**? Esta parte está no fim do
`datawarehouse_local.sql`, dentro de um comentário (`/* ... */`), para não
rodar sem querer. Cole aqui um bloco por vez.

**Uma pessoa nova entra na dimensão:**

<!-- rodar: oltp -->
```sql
INSERT INTO dw.dim_pessoas (id, nome, sexo, dt_nasc, created_at, updated_at)
SELECT id, nome, sexo, dt_nasc, created_at, updated_at
FROM (
    SELECT 1 as id, 'Liga Sudoers' as nome, 'M' as sexo, cast('1985-10-01' as date) as dt_nasc, CAST('2025-01-01' as date) created_at, CAST('2025-01-10' as date) updated_at
) pessoas
WHERE NOT EXISTS (
    SELECT 1
    FROM dw.dim_pessoas
    WHERE pessoas.id = dw.dim_pessoas.id
      AND pessoas.nome = dw.dim_pessoas.nome
      AND pessoas.sexo = dw.dim_pessoas.sexo
      AND pessoas.dt_nasc = dw.dim_pessoas.dt_nasc
      AND pessoas.created_at = dw.dim_pessoas.created_at
      AND pessoas.updated_at = dw.dim_pessoas.updated_at
);
```

```
INSERT 0 1
```

**A mesma pessoa, igual:** não entra de novo.

<!-- rodar: oltp -->
```sql
INSERT INTO dw.dim_pessoas (id, nome, sexo, dt_nasc, created_at, updated_at)
SELECT id, nome, sexo, dt_nasc, created_at, updated_at
FROM (
    SELECT 1 as id, 'Liga Sudoers' as nome, 'M' as sexo, cast('1985-10-01' as date) as dt_nasc, CAST('2025-01-01' as date) created_at, CAST('2025-01-10' as date) updated_at
) pessoas
WHERE NOT EXISTS (
    SELECT 1
    FROM dw.dim_pessoas
    WHERE pessoas.id = dw.dim_pessoas.id
      AND pessoas.nome = dw.dim_pessoas.nome
      AND pessoas.sexo = dw.dim_pessoas.sexo
      AND pessoas.dt_nasc = dw.dim_pessoas.dt_nasc
      AND pessoas.created_at = dw.dim_pessoas.created_at
      AND pessoas.updated_at = dw.dim_pessoas.updated_at
);
```

```
INSERT 0 0
```

**A pessoa mudou de nome:** entra como uma linha nova.

<!-- rodar: oltp -->
```sql
INSERT INTO dw.dim_pessoas (id, nome, sexo, dt_nasc, created_at, updated_at)
SELECT id, nome, sexo, dt_nasc, created_at, updated_at
FROM (
    SELECT 1 as id, 'Vinicius Vale - Sudoers' as nome, 'M' as sexo, cast('1985-10-01' as date) as dt_nasc, CAST('2025-01-01' as date) created_at, CAST('2025-01-18' as date) updated_at
) pessoas
WHERE NOT EXISTS (
    SELECT 1
    FROM dw.dim_pessoas
    WHERE pessoas.id = dw.dim_pessoas.id
      AND pessoas.nome = dw.dim_pessoas.nome
      AND pessoas.sexo = dw.dim_pessoas.sexo
      AND pessoas.dt_nasc = dw.dim_pessoas.dt_nasc
      AND pessoas.created_at = dw.dim_pessoas.created_at
      AND pessoas.updated_at = dw.dim_pessoas.updated_at
);
```

```
INSERT 0 1
```

**Veja as duas versões:**

<!-- rodar: oltp -->
```sql
SELECT * FROM dw.dim_pessoas WHERE id = 1;
```

```
 sk_pessoa | id |          nome           | sexo |  dt_nasc   |     created_at      |     updated_at
-----------+----+-------------------------+------+------------+---------------------+---------------------
        21 |  1 | Liga Sudoers            | M    | 1985-10-01 | 2025-01-01 00:00:00 | 2025-01-10 00:00:00
        22 |  1 | Vinicius Vale - Sudoers | M    | 1985-10-01 | 2025-01-01 00:00:00 | 2025-01-18 00:00:00
(2 rows)
```

O mesmo `id`, duas `sk_pessoa`. Uma venda feita **antes** da mudança aponta
para a versão antiga; uma feita **depois**, para a nova. Simule quatro vendas,
duas em cada versão (cole **uma vez só**: estes dois blocos não verificam
repetição):

<!-- rodar: oltp -->
```sql
INSERT INTO dw.fato_pedidos(id_pedido, sk_pessoa, sk_produto, dispositivo, geohash, telefone, dt_venda, qtde, valor_unit, total)
SELECT * FROM (SELECT 1, 21, 6, 'dispositivo', 'geohash', 'telefone', CAST('2025-01-10' as date), 1, 2, 4 UNION ALL  SELECT 1, 21, 16, 'dispositivo', 'geohash', 'telefone', CAST('2025-01-10' as date), 1, 2, 4) x;
```

```
INSERT 0 2
```

<!-- rodar: oltp -->
```sql
INSERT INTO dw.fato_pedidos(id_pedido, sk_pessoa, sk_produto, dispositivo, geohash, telefone, dt_venda, qtde, valor_unit, total)
SELECT * FROM (SELECT 1, 22, 19, 'dispositivo', 'geohash', 'telefone', CAST('2025-01-10' as date), 1, 3, 6 UNION ALL  SELECT 1, 22, 28, 'dispositivo', 'geohash', 'telefone', CAST('2025-01-18' as date), 1, 3, 6) x;
```

```
INSERT 0 2
```

**Agrupando por nome**, a pessoa aparece como se fossem duas (procure as linhas do `id` 1):

<!-- rodar: oltp -->
```sql
SELECT dp.id, dp.nome, avg(valor_unit), sum(valor_unit)
    FROM dw.fato_pedidos fp INNER JOIN dw.dim_pessoas dp ON dp.sk_pessoa = fp.sk_pessoa
GROUP BY 1, 2;
```

```
     id      |          nome           |         avg          |    sum
-------------+-------------------------+----------------------+-----------
...
           1 | Liga Sudoers            |   2.0000000000000000 |      4.00
           1 | Vinicius Vale - Sudoers |   3.0000000000000000 |      6.00
...
```

**Agrupando por `id`**, ela volta a ser uma só, com os dois nomes:

<!-- rodar: oltp -->
```sql
SELECT dp.id, max(dp.nome), min(dp.nome), avg(valor_unit), sum(valor_unit)
    FROM dw.fato_pedidos fp INNER JOIN dw.dim_pessoas dp ON dp.sk_pessoa = fp.sk_pessoa
GROUP BY 1;
```

```
     id      |           max           |       min        |         avg          |    sum
-------------+-------------------------+------------------+----------------------+-----------
...
           1 | Vinicius Vale - Sudoers | Liga Sudoers     |   2.5000000000000000 |     10.00
...
```

Guardar o histórico de uma dimensão tem nome: *Slowly Changing Dimension*
(SCD) tipo 2. Aqui falta uma peça, a **data de validade** de cada versão, e é
isso que você conserta no
[`jornada_dados_modelagem`](https://github.com/sudoers-ai/jornada_dados_modelagem).

> Os números `21` e `22` são as `sk_pessoa` das duas versões, as que vêm
> depois das 20 pessoas do cadastro. Se as suas forem outras, veja o "Se algo
> deu errado".

Saia do `psql` com `\q`.

---

## ✔️ Confira a etapa 2

No terminal, **fora do `psql`** e na pasta do repositório:

<!-- rodar: shell -->
```bash
make conferir e=2
```

```
Conferindo a etapa 2 - Modelagem dimensional local (etapas/02_dw_local/README.md)

  ✅ dw.dim_pessoas carregada: 20 pessoas
  ✅ dw.dim_produtos carregada: 160 produtos, com a categoria junto
  ✅ dw.fato_pedidos tem todos os itens vendidos até a carga: 5997
  ✅ a soma das vendas no dimensional é igual à do transacional: 2872508.37
  ✅ exercício do histórico feito: a pessoa 1 tem as duas versões na dimensão (seção 2.6)

✅ Etapa 2 conferida. Roteiro seguinte: etapas/03_dw_externo/README.md
```

O que cada linha quer dizer:

* **dim_pessoas** e **dim_produtos** — as dimensões têm todo o cadastro (a
  pessoa do exercício não entra nessa conta);
* **fato_pedidos tem todos os itens** — nenhum item vendido ficou de fora;
* **a soma das vendas** — o total do dimensional é igual ao do transacional:
  nada se perdeu nem foi contado em dobro;
* **exercício do histórico** — a seção 2.6. Se você a pulou, vem como ⚠️ e não
  impede de seguir.

Saiu algum ❌? O texto entre parênteses diz qual seção resolve. Corrija e rode
de novo: o comando só **lê** o ambiente.

---

## 🆘 Se algo deu errado

| O que apareceu | O que é | O que fazer |
|---|---|---|
| `relation "dw.dim_pessoas" does not exist` | Você está no DW, e não no transacional | Saia com `\q` e entre com `make psql-oltp` |
| `INSERT 0 0` na fato | As dimensões ou a staging estão vazias | Rode 2.2, 2.3 e 2.4, nesta ordem, e depois 2.5 |
| `violates foreign key constraint "fk_pessoa"` na 2.6 | As suas versões da pessoa 1 não são a 21 e a 22 | Veja as suas com `SELECT sk_pessoa, nome FROM dw.dim_pessoas WHERE id = 1;` e troque o 21 e o 22 por elas |
| Colei as vendas da 2.6 mais de uma vez | Elas repetiram na fato | `DELETE FROM dw.fato_pedidos WHERE dispositivo = 'dispositivo';` e cole uma vez só |
| Baguncei tudo | — | `make reset-dw-local` esvazia o schema `dw`, e você refaz a etapa |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se algo deu errado» da etapa, rode `make conferir e=2` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

Mais em [docs/faq.md](../../docs/faq.md).

---

## ✅ Antes de seguir

* [ ] Rodei cada comando do `datawarehouse_local.sql`, um por um
* [ ] Vi o mesmo resultado sair de 5 tabelas e de 2
* [ ] Sei dizer o que é dimensão, staging e fato
* [ ] Sei por que a pessoa 1 tem duas linhas na dimensão
* [ ] `make conferir e=2` termina com **✅ Etapa 2 conferida**

---

# ➡️ Continue em [etapas/03_dw_externo/README.md](../03_dw_externo/README.md)
