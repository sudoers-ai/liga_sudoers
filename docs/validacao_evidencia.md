# 🔎 Guia de validação por evidências

> ⬅️ [README principal](../README.md)

"Rodou sem erro" não é evidência. Evidência é um **resultado que você consegue
mostrar** e que só existe se a etapa deu certo.

| Etapa | Comando de prova | Evidência de sucesso |
|---|---|---|
| 0 | `make conferir e=0` | `✅ Etapa 0 conferida` |
| 1 | `make conferir e=1` | `✅ Etapa 1 conferida`, com os pedidos coerentes |
| 2 | `make conferir e=2` | `✅ Etapa 2 conferida`, com a soma igual à do transacional |
| 3 | `make conferir e=3` | `✅ Etapa 3 conferida`, com a soma igual à do transacional |
| 4 | `make conferir e=4` | `✅ Etapa 4 conferida`, com o DW em dia |
| 5 | `make conferir e=5` | `✅ Etapa 5 conferida`, com todos os gráficos rodando |

O `make status` resume tudo numa tela. Os dois comandos só **leem** o ambiente.

---

## O que os comandos não conseguem provar

Eles olham o **rastro** de cada etapa: a linha carregada, o gráfico rodando. O
que só você consegue mostrar:

* **Etapa 2:** que a mesma pergunta usa 5 tabelas no transacional e 2 no
  dimensional, e por que a pessoa 1 tem duas versões.
* **Etapa 3:** onde estão o E, o T e o L. Como o resultado no DW é o mesmo, a
  conferência não sabe se quem carregou foi você, à mão, ou o gabarito.
* **Etapa 4:** para que serve a caixa "espera a staging" e por que `move_pedidos`
  é o último.
* **Etapa 5:** por que um dashboard muda na hora e o outro só depois da carga.

---

## As mesmas provas, com SQL

A soma das vendas nos dois servidores:

```bash
docker exec postgres_liga_sudoers psql -U sudoers -d liga_sudoers -c \
  "SELECT count(*) AS itens, sum(valor_total) AS vendas FROM itens_pedidos;"
docker exec postgres_liga_sudoers_dw psql -U sudoers -d liga_sudoers_dw -c \
  "SELECT count(*) AS itens, sum(valor_unit) AS vendas FROM fato_pedidos;"
```

As duas versões da pessoa 1, no DW local:

```bash
docker exec postgres_liga_sudoers psql -U sudoers -d liga_sudoers -c \
  "SELECT sk_pessoa, id, nome FROM dw.dim_pessoas WHERE id = 1 ORDER BY 1;"
```

> Na fato, a coluna `valor_unit` guarda o **total do item**, e `total` guarda o
> total do **pedido**, repetido em cada item. Somar `total` conta o pedido várias
> vezes. É um dos defeitos que o
> [`jornada_dados_modelagem`](https://github.com/sudoers-ai/jornada_dados_modelagem)
> conserta.

---

## Para entregar

Um bom relatório tem, para cada etapa, o comando de prova com a saída e uma frase
dizendo **o que aquela saída prova**.
