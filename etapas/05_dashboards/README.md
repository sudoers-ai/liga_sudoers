# 5️⃣ Dashboards

> ⬅️ [README principal](../../README.md) · Etapa 5 de 6

O dado só vira decisão quando alguém consegue **ver**. Os dois dashboards da
empresa já estão prontos no Metabase; nesta etapa você os explora com os dados
que carregou.

> 📺 **Para assistir antes** (opcional):
> - [Data Modeling 04 - Dashboards operacionais](https://www.youtube.com/watch?v=ZLtfLNKB3l4&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8)
> - [Data Modeling 09 - Brincando com as ferramentas de BI](https://www.youtube.com/watch?v=BgMohyMNDxo&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8)
> - [Data Modeling 10 - Fazendo dashboards analíticos](https://www.youtube.com/watch?v=pW93kToeiUE&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8)
> - [Aula 09 - OLTP vs OLAP](https://www.youtube.com/watch?v=gELwHl7hJEM&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT)

**Antes de começar:** as etapas 3 e 4 têm que estar feitas.

---

## 5.1 Entre no Metabase

Abra **http://localhost:3000** no navegador (ou a `PORTA_METABASE` do seu
`.env`):

* E-mail: `contato@sudoers.com.br`
* Senha: `*liga01`

No menu da esquerda, abra **Nossas análises** (*Our analytics*).

---

## 5.2 O dashboard Transacional

Abra o **Transacional**. Ele lê o banco de vendas, **ao vivo**.

* Quantas vendas houve nos últimos 7 dias?
* Qual é o ticket médio?
* Rode `make streaming ciclos=1` no terminal e atualize a página. Os números
  mudaram?

---

## 5.3 O dashboard do DW

Abra o **Datawehoure** (o nome veio escrito errado do legado). Ele lê o banco
dimensional.

* Qual foi o crescimento do faturamento nos últimos 6 meses?
* Que categoria tem o maior ticket médio?
* Você acabou de rodar o streaming. Este dashboard mudou? Por quê?

A resposta da última é a lição da etapa: o DW é uma **cópia transformada**, tão
recente quanto a última carga. Rode `make hop` e atualize a página.

> O gráfico de *churn* pode aparecer vazio: ele lista clientes sumidos, e no
> seu histórico talvez ninguém tenha sumido.

---

## ✔️ Confira a etapa 5

No terminal, na pasta do repositório:

<!-- rodar: shell -->
```bash
make conferir e=5
```

```
Conferindo a etapa 5 - Dashboards (etapas/05_dashboards/README.md)

  ✅ dashboard Transacional: os 7 gráficos rodam sem erro
  ✅ dashboard Datawehoure: os 6 gráficos rodam sem erro
  ⚠️  gráfico "Quais clientes têm maior probabilidade de churn?" não tem linhas agora: pode ser normal (ele só mostra o que atende à regra dele)

  Ver os gráficos e responder às perguntas do roteiro é com você: confira pela lista
  "✅ Antes de seguir", no fim dele.

✅ Etapa 5 conferida. Veja o lembrete acima (⚠️). Roteiro seguinte: modelagem/demandas/README.md
```

O comando roda cada gráfico dos dois dashboards. Um ⚠️ de gráfico sem linhas
costuma ser normal; um ❌ diz qual etapa refazer.

---

## 🆘 Se algo deu errado

| O que apareceu | O que fazer |
|---|---|
| A página não abre | `make status`. O Metabase leva de 1 a 2 minutos para subir |
| O Datawehoure está vazio | O DW está sem dados: refaça a etapa 3 ou rode `make hop` |
| O Metabase pede para criar uma conta | O banco interno dele foi apagado: veja "Estraguei os dashboards" em [docs/faq.md](../../docs/faq.md) |

---

## ✅ Antes de seguir

* [ ] Abri os dois dashboards e respondi às perguntas
* [ ] Sei por que um muda na hora e o outro só depois da carga
* [ ] `make conferir e=5` termina com **✅ Etapa 5 conferida**

---

# ➡️ Continue em [modelagem/demandas/README.md](../../modelagem/demandas/README.md)
