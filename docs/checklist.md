# ✅ Checklist do aluno

> ⬅️ [README principal](../README.md)

Marque cada item **somente depois de ver a evidência** correspondente. Dois
comandos ajudam: `make status` mostra onde você parou, e `make conferir e=N`
confere a etapa `N`, item por item.

### 0) Preparação do ambiente

* [ ] **Windows:** segui o guia [Preparando o Windows](./windows.md) e estou no terminal do Ubuntu (WSL)
* [ ] `make --version` mostra a versão do `make`
* [ ] `make verificar` terminou com **Tudo certo**
* [ ] `make subir` terminou com **Tudo no ar**
* [ ] `make status` mostra **5 de 5 prontos**
* [ ] `make conferir e=0`: **Etapa 0 conferida**

### 1) O transacional e o histórico

* [ ] Listei as 6 tabelas e contei 9 categorias, 160 produtos, 20 pessoas e 0 pedidos
* [ ] `make historico n=100` gerou 2000 pedidos
* [ ] Vi um pedido por inteiro e os aparelhos fora do padrão
* [ ] `make conferir e=1`: **Etapa 1 conferida**

### 2) Modelagem dimensional local

* [ ] Executei, um por um, os comandos do `datawarehouse_local.sql`
* [ ] Vi o mesmo resultado sair de 5 tabelas e de 2
* [ ] Fiz o exercício do histórico: a pessoa 1 tem duas versões
* [ ] `make conferir e=2`: **Etapa 2 conferida**, sem ⚠️

### 3) Modelagem dimensional externa

* [ ] Levei pessoas, produtos e pedidos para a staging do DW
* [ ] Sei apontar o que foi E, T e L
* [ ] Vi os mesmos números nos dois servidores
* [ ] `make conferir e=3`: **Etapa 3 conferida**

### 4) ETL com o Apache Hop

* [ ] `make streaming ciclos=3` criou 30 clientes
* [ ] Abri um pipeline na interface e sei o que cada caixa faz
* [ ] Rodei os três pipelines, com `move_pedidos` por último
* [ ] Rodei a carga incremental de hoje
* [ ] `make conferir e=4`: **Etapa 4 conferida**

### 5) Dashboards

* [ ] Entrei no Metabase e abri **Transacional** e **Datawehoure**
* [ ] Sei por que um muda na hora e o outro só depois da carga
* [ ] `make conferir e=5`: **Etapa 5 conferida**

### 6) As demandas da diretoria

* [ ] Li as [demandas](../modelagem/demandas/README.md) e sei o que falta no modelo
* [ ] `make status` termina com **🏁**

### Ao fim de cada aula

* [ ] `make derruba` (para os containers e **mantém** o seu progresso)
