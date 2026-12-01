# 1️⃣ O transacional e o histórico

> ⬅️ [README principal](../../README.md) · Etapa 1 de 6

O banco transacional é onde o site da Liga Sudoers grava cada venda. Nesta
etapa você conhece as tabelas dele e gera seis meses de pedidos, que são a
matéria-prima de todas as etapas seguintes.

> 📺 **Para assistir antes** (opcional):
> - [Data Modeling 02 - DER e ambiente transacional](https://www.youtube.com/watch?v=_fgJFmmQVaU&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8)
> - [Aula 02 - Transacional](https://www.youtube.com/watch?v=e5jm15ui1T0&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT)

---

## 1.1 As tabelas

![O DER do transacional](../../mer.png "O modelo transacional, em 3ª forma normal")

Abra o `psql` dentro do container do banco transacional:

```bash
make psql-oltp
```

Você verá o prompt `liga_sudoers=#`. Os blocos SQL desta página são para
colar ali. Para sair, digite `\q`.

**Liste as tabelas:**

<!-- rodar: oltp -->
```sql
\dt
```

```
                List of tables
 Schema |       Name        | Type  |  Owner
--------+-------------------+-------+---------
 public | auditoria_pedidos | table | sudoers
 public | categorias        | table | sudoers
 public | itens_pedidos     | table | sudoers
 public | pedidos           | table | sudoers
 public | pessoas           | table | sudoers
 public | produtos          | table | sudoers
(6 rows)
```

São 6 tabelas em **3ª forma normal**: cada informação mora num lugar só. O
nome da categoria, por exemplo, não está em `produtos`; está em `categorias`.

**Veja o que já vem carregado:**

<!-- rodar: oltp -->
```sql
SELECT (SELECT count(*) FROM categorias) AS categorias,
       (SELECT count(*) FROM produtos)   AS produtos,
       (SELECT count(*) FROM pessoas)    AS pessoas,
       (SELECT count(*) FROM pedidos)    AS pedidos;
```

```
 categorias | produtos | pessoas | pedidos
------------+----------+---------+---------
          9 |      160 |      20 |       0
(1 row)
```

O cadastro está pronto e **não há nenhum pedido**. Saia com `\q`.

---

## 1.2 O histórico

Gere 100 pedidos para cada uma das 20 pessoas, espalhados pelos últimos 180
dias:

<!-- rodar: shell -->
```bash
make historico n=100
```

```
Gerando dados aleatórios no banco de dados.
Inserção de dados históricos finalizada.
Conexão encerrada.
```

São 2000 pedidos, e leva poucos segundos. (O `n` é quantos pedidos **por
pessoa**. Pode rodar de novo: cada vez acrescenta mais.)

> O `make` roda o [`liga_sudoers_historico.py`](../../data_simulator/liga_sudoers_historico.py)
> dentro de um container, então você não precisa instalar Python. Prefere
> rodar na sua máquina? Veja [docs/comandos.md](../../docs/comandos.md).

---

## 1.3 O que entrou

Volte ao banco (`make psql-oltp`) e veja um pedido por inteiro:

<!-- rodar: oltp -->
```sql
SELECT p.id, pes.nome, p.dt_venda::date AS venda, pr.descricao AS produto, i.valor_total
FROM pedidos p
JOIN pessoas pes       ON pes.id = p.id_pessoa
JOIN itens_pedidos i   ON i.id_pedido = p.id
JOIN produtos pr       ON pr.id = i.id_produto
WHERE p.id = 1;
```

```
 id |     nome     |   venda    |     produto     | valor_total
----+--------------+------------+-----------------+-------------
  1 | Carlos Silva | 2026-06-23 | Chapéu Fedora   |      406.04
  1 | Carlos Silva | 2026-06-23 | Monitor Gamer   |      843.54
  1 | Carlos Silva | 2026-06-23 | Lanterna Tática |      894.32
  1 | Carlos Silva | 2026-06-23 | Sabonete 90g    |        4.20
(4 rows)
```

(Os dados são sorteados: o seu pedido 1 é outro.)

Cada pedido tem também uma linha de **auditoria**, com o aparelho e o lugar
da compra (o `geohash`). É ali que a fraude aparece:

<!-- rodar: oltp -->
```sql
SELECT dispositivo, count(*) AS pedidos
FROM auditoria_pedidos
GROUP BY dispositivo
ORDER BY pedidos DESC;
```

```
 dispositivo | pedidos
-------------+---------
 Iphone      |     994
 Samsung     |     992
 Motorola    |       7
 Nokia       |       5
 Xaomi       |       2
(5 rows)
```

Quase tudo é `Samsung` ou `Iphone`. Os outros aparelhos são as fraudes que o
gerador plantou (1% dos pedidos). Saia com `\q`.

---

## ✔️ Confira a etapa 1

Toda etapa termina com o mesmo comando: `make conferir e=N`, em que `N` é o
número da etapa. Ele olha o ambiente e diz o que já está certo. No terminal,
**fora do `psql`** e na pasta do repositório:

<!-- rodar: shell -->
```bash
make conferir e=1
```

```
Conferindo a etapa 1 - O transacional e o histórico (etapas/01_transacional/README.md)

  ✅ histórico gerado: 2000 pedidos, com 5997 itens
  ✅ todo pedido tem itens
  ✅ todo pedido tem auditoria (aparelho, geohash e telefone)
  ✅ o valor do pedido é a soma dos itens
  ✅ as vendas cobrem 180 dias diferentes

✅ Etapa 1 conferida. Roteiro seguinte: etapas/02_dw_local/README.md
```

O que cada linha quer dizer:

* **histórico gerado** — há pedidos no banco;
* **todo pedido tem itens** e **tem auditoria** — o gerador terminou sem ser
  interrompido;
* **o valor do pedido é a soma dos itens** — os números fecham;
* **as vendas cobrem N dias** — há dias suficientes para os gráficos da
  etapa 5. Com poucos pedidos, esta linha vem como ⚠️.

Saiu algum ❌? O texto entre parênteses diz qual trecho deste roteiro resolve.
Corrija e rode de novo: o comando só **lê** o ambiente.

---

## 🆘 Se algo deu errado

| O que apareceu | O que fazer |
|---|---|
| `Erro ao conectar` no `make historico` | Os containers estão parados: `make subir` |
| `o container postgres_liga_sudoers não existe` | `make subir` |
| O `psql` mostra `liga_sudoers-#` e nada acontece | Faltou o `;`. Aperte `Ctrl+C` e cole o bloco inteiro |

Mais em [docs/faq.md](../../docs/faq.md).

---

## ✅ Antes de seguir

* [ ] Listei as 6 tabelas e sei dizer por que o nome da categoria não está em `produtos`
* [ ] `make historico n=100` terminou com **Inserção de dados históricos finalizada**
* [ ] Vi um pedido por inteiro e os aparelhos fora do padrão
* [ ] `make conferir e=1` termina com **✅ Etapa 1 conferida**

---

# ➡️ Continue em [etapas/02_dw_local/README.md](../02_dw_local/README.md)
