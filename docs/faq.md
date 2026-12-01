# ❓ FAQ de aula — erros comuns e soluções

> ⬅️ [README principal](../README.md)

Antes de qualquer coisa, três comandos resolvem ou explicam a maioria dos
problemas:

```bash
make status         # os 5 serviços estão prontos? em que etapa eu parei?
make conferir e=2   # o que falta na etapa 2? (troque o 2 pela sua etapa)
make diagnostico    # relatório completo para mandar ao instrutor
```

---

## Subindo o ambiente

### `make: command not found`

No Windows, você provavelmente está no PowerShell: abra o terminal do **Ubuntu**
e veja [Preparando o Windows](./windows.md). No Linux, `sudo apt install make`.

### `make verificar` diz que uma porta está ocupada

Outro programa da sua máquina está usando a porta. Pode ser **outro repositório da
Jornada** no ar: rode um de cada vez (`make derruba` no outro). Para usar os dois,
abra o arquivo `.env` e troque o número que a mensagem indica.

### `permission denied while trying to connect to the Docker daemon`

No Linux, o seu usuário não está no grupo do Docker:

```bash
sudo usermod -aG docker $USER
```

Depois, **saia da sessão e entre de novo**.

### `in 18+, these Docker images...` ou `make verificar` fala da versão do banco

O seu banco foi criado por outra versão do PostgreSQL. Os dados estão guardados:
siga [Atualizando o repositório](./atualizar.md).

### O Metabase ou o Hop demoram a abrir

Eles levam de 1 a 2 minutos. Se passar disso, `make logs s=metabase` (ou
`s=etl_scripts`). A causa mais comum é pouca memória: no Mac, dê 6 GB ao Docker
Desktop (Settings → Resources).

### Quero recomeçar do zero

⚠️ Isto **apaga** os bancos e os dashboards:

```bash
make limpar && make subir
```

O `make limpar` mostra o que vai apagar e pede que você digite `APAGAR`.

---

## Onde eu parei? Fiz certo?

### Voltei depois de uns dias e não lembro onde parei

`make subir` e, em seguida, `make status`. A linha com ➡️ diz qual roteiro abrir.

### O `make conferir` termina com `make: *** [...] Error 1`

Não é um erro novo. Essa linha aparece sempre que a conferência acha um ❌. O que
importa são as linhas com ❌ acima dela: cada uma diz como resolver.

### O `make status` mostra uma bolinha amarela ou vermelha

**Amarela:** o serviço ainda está iniciando; espere e rode de novo. **Vermelha:**
está parado; rode `make subir`, e se não resolver, `make logs s=NOME` mostra o
motivo. **Cinza (○):** nunca foi criado; `make subir`.

### As etapas 5 e 6 não têm ✅ no `make status`

Elas são de olhar e de ler: não mudam nada no ambiente. A prova é a lista
"✅ Antes de seguir", no fim de cada roteiro.

### Depois do streaming, a etapa 2 ou a 3 mostra ⚠️

É o esperado: entraram pedidos depois da sua carga. Um DW só se atualiza quando o
ETL roda de novo.

---

## Etapas 1 a 3

### `Erro ao conectar` no `make historico`

Os containers estão parados: `make subir`.

### O `psql` mostra `liga_sudoers-#` e não responde

Ficou um comando pela metade (faltou o `;`). Aperte `Ctrl+C` e cole de novo.

### A tela do `psql` travou com `(END)` ou `:` no canto

É o paginador, com um resultado grande. Aperte `q`.

### A fato recebeu `INSERT 0 0`

As dimensões ou a staging estão vazias: rode os passos na ordem do roteiro.

### A soma das vendas não fecha

A carga ficou pela metade ou repetida. Esvazie e refaça: `make reset-dw-local`
(etapa 2) ou `make reset-dw` (etapa 3).

---

## Etapa 4 — Apache Hop

### `❌ o pipeline move_... falhou`

Veja se os 5 serviços estão prontos (`make status`). Se estiverem, recrie o
container, que recebe as conexões de novo: `make consertar`.

### A conferência diz que o Hop está sem as conexões

`make consertar`. Ele recria os containers e **não** apaga dados.

### A conferência fala em cópias em `dim_produtos`

Os pipelines antigos repetiam os produtos a partir da terceira execução.
`make reset-dw` (⚠️ apaga o DW) e `make hop`.

---

## Etapa 5 — Dashboards

### Não consigo entrar no Metabase

E-mail `contato@sudoers.com.br`, senha `*liga01` (com o asterisco). O endereço é
http://localhost:3000, ou a `PORTA_METABASE` do seu `.env`.

### Um gráfico aparece vazio

Pode ser normal: o de *churn* só lista clientes sumidos. Se quase todos estiverem
vazios, falta carregar: `make conferir e=5` diz qual etapa refazer.

### Estraguei os dashboards

O banco interno do Metabase volta ao original assim (⚠️ **apaga** só os
dashboards, não os bancos das vendas):

```bash
make derruba
docker volume rm liga_sudoers_metabase_db_data
make subir
```

---

## Geral

### Posso usar DBeaver, pgAdmin ou outro cliente?

Pode. Transacional: `localhost`, porta `5434`, banco `liga_sudoers`. DW: porta
`5433`, banco `liga_sudoers_dw`. Usuário `sudoers`, senha `password`.

### Como peço ajuda?

Rode `make diagnostico`, copie a saída inteira e mande ao instrutor com a etapa em
que você está.
