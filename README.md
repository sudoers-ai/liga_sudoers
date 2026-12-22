# Jornada Engenharia de dados
![Desafio Engenheiro de Dados](Desafio%20-%20Jornada%20Engenharia%20de%20Dados.png "Desafio Engenheiro de Dados")

Bem-vindo ao Mapa do Engenheiro de Dados, um programa prático e desafiador que recria situações reais enfrentadas por profissionais da área de dados. Neste módulo, você será guiado na construção de uma arquitetura robusta e paralela, que simula um ambiente dinâmico e ininterrupto, tal como ocorre no mercado.

Ao longo do curso, você aprenderá os fundamentos e aplicará técnicas avançadas de modelagem de dados, desenvolvendo consultas transacionais e analíticas em SQL, alcançando um nível de maestria.

# Liga Sudoers - Dados Transacionais e Dados Dimensionais

Este repositório visa mostrar o processo trandicional de geração de dados em ambiente transacionais e ETL para ambiente analiticos. Ao subir os containeres serão:
  * 1 ambiente PostgreSQL com modelagem transacional, usando 3 forma normal (3FN)
  * 1 ambiente PostgreSQL com modelagem dimensional. usando star schema. 
  * 1 ambiente com Apache Hop para processos de ETL entre os servidores PostgreSQL. 
  * 1 ambiente com Metabase para construção de dashboards que serão usados para analytics. 
  
  Dentro do repositório teremos os scripts em Python que irão simular a entrada de dados:
  * [`liga_sudoers_historico.py`](./data_simulator/liga_sudoers_historico.py) - Gera dados históricos com pedidos com data retroativas, não gera novos produtos nem novos clientes. Gera 1% de dados que serão considerados fraude para treinamento do modelo. 
  * [`liga_sudoers_streaming.py`](./data_simulator/liga_sudoers_streaming.py) - Gera dados streamind com pedidos com data atual, gera novos clientes e registra novos pedidos. Gera 5% de dados que serão considerados fraude para treinamento do modelo. 

  [Vídeo Explicativo](https://youtu.be/Kc-mmy8eMcA)

## 📺 Recursos complementares

O curso [do Transacional ao Big Data](https://www.youtube.com/watch?v=ynrL9EMXX5A&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT) acompanha a Jornada inteira em vídeo. A introdução e o Mapa 01 usam este repositório; a continuação (Big Data, Delta Lake, DBT, Airflow e governança) usa o [`jornada_dados`](https://github.com/sudoers-ai/jornada_dados).

**Introdução à Jornada**
- [Aula 01 - Introdução: do Transacional ao Big Data](https://www.youtube.com/watch?v=ynrL9EMXX5A&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=1)  
- [Aula 02 - Usando o repositório Git](https://www.youtube.com/watch?v=wpVAiUiqTFQ&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=2)  
- [Aula 03 - Rodando Docker](https://www.youtube.com/watch?v=JjW6LEd0ExM&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=3)  
- [Aula 04 - Um pouco de história dos dados](https://www.youtube.com/watch?v=AXk_OtuqO8E&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=4)  
- [Aula 05 - Mitos e verdades no mundo dos dados](https://www.youtube.com/watch?v=z9XmbYXEZR8&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=5)  
- [Aula 06 - Estudo de caso e história de projetos reais](https://www.youtube.com/watch?v=FThS6l5Q270&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=6)  
- [Aula 07 - Evolução do Engenheiro de Dados](https://www.youtube.com/watch?v=4GNSD_ycyh8&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=7)  
- [Aula 08 - O papel do Engenheiro de Dados](https://www.youtube.com/watch?v=ACSPII_4x1k&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=8)  
- [Aula 09 - Perfil do Engenheiro de Dados](https://www.youtube.com/watch?v=Bkkk_ykCvTA&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=9)  
- [Aula 10 - Uso da Cloud](https://www.youtube.com/watch?v=jYb3bO_-6sA&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=10)  
- [Aula 11 - O dia a dia do Engenheiro de Dados](https://www.youtube.com/watch?v=GXz5BNzqZlQ&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=11)  

**Mapa Engenharia de Dados 01 — Transacional e Dimensional (este repositório)**
- [Aula 01 - Roadmap de aprendizado](https://www.youtube.com/watch?v=5kRAXMmogT4&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=12)  
- [Aula 02 - Transacional](https://www.youtube.com/watch?v=e5jm15ui1T0&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=13)  
- [Aula 03 - A importância do ACID](https://www.youtube.com/watch?v=3GlHqI0LP9w&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=14)  
- [Aula 04 - Limitação do Transacional](https://www.youtube.com/watch?v=0jdFniqu-pE&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=15)  
- [Aula 05 - Dimensional](https://www.youtube.com/watch?v=xNRn1fO6GHY&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=16)  
- [Aula 06 - DW Local](https://www.youtube.com/watch?v=VWcZICFUXks&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=17)  
- [Aula 07 - DW Externo](https://www.youtube.com/watch?v=YvG3cfjZTPo&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=18)  
- [Aula 08 - Apache Hop](https://www.youtube.com/watch?v=2sKr_Ok6o-M&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=19)  
- [Aula 09 - OLTP vs OLAP](https://www.youtube.com/watch?v=gELwHl7hJEM&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=20)  
- [Aula 10 - Dashboard](https://www.youtube.com/watch?v=abdkaZMI46U&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT&index=21)  

A playlist [Data Modeling](https://www.youtube.com/watch?v=Kc-mmy8eMcA&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8) mostra este mesmo ambiente em vídeos curtos: do DER do transacional até o dashboard analítico, passando pelo DW e pelo ETL no Apache Hop.

**Data Modeling — este ambiente, passo a passo**
- [Data Modeling 01 - Introdução ao ambiente](https://www.youtube.com/watch?v=Kc-mmy8eMcA&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8&index=1)  
- [Data Modeling 02 - DER e ambiente transacional](https://www.youtube.com/watch?v=_fgJFmmQVaU&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8&index=3)  
- [Data Modeling 03 - Entendendo o transacional e suas limitações na modelagem analítica](https://www.youtube.com/watch?v=5o1Dxz91rKY&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8&index=4)  
- [Data Modeling 04 - Dashboards operacionais](https://www.youtube.com/watch?v=ZLtfLNKB3l4&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8&index=5)  
- [Data Modeling 05 - Avançando para uma modelagem dimensional](https://www.youtube.com/watch?v=DZi_7rLBguk&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8&index=6)  
- [Data Modeling 06 - Construindo meu Data Warehouse (DW)](https://www.youtube.com/watch?v=7iB8tvWbVpw&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8&index=7)  
- [Data Modeling 07 - O poder do ETL e do SQL para manipular os dados](https://www.youtube.com/watch?v=DHinno_tFmc&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8&index=8)  
- [Data Modeling 08 - Movendo dados com ETL](https://www.youtube.com/watch?v=QoO1Q0JsrBs&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8&index=9)  
- [Data Modeling 09 - Brincando com as ferramentas de BI](https://www.youtube.com/watch?v=BgMohyMNDxo&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8&index=10)  
- [Data Modeling 10 - Fazendo dashboards analíticos](https://www.youtube.com/watch?v=pW93kToeiUE&list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8&index=11)  

**📖 Artigos**

Para ler com calma, no Medium, ou assistir na playlist
[A História do Bit](https://www.youtube.com/playlist?list=PLN6BLxkzCZuM) (opcional):

- [A importância da modelagem](https://medium.com/@aquino.vale/a-import%C3%A2ncia-da-modelagem-359a7df80d80): Star Schema, Snowflake e Data Vault
- [Da Tábua de Argila ao Data Vault](https://medium.com/@aquino.vale/cap%C3%ADtulo-4-a-forma-do-conhecimento-da-t%C3%A1bua-de-argila-ao-data-vault-7ab29ea18c50): do registro transacional ao dimensional · [📺 vídeo](https://www.youtube.com/watch?v=N4nfVag-UWY&list=PLN6BLxkzCZuM)

Deixe seu like e comentário nos vídeos do YouTube, isso ajuda e incentiva nosso trabalho.


## Estrutura da Fraude

A fraude é usada para treinar o modelo de Machine Learning que será usado para identificar fraudes em tempo real. O ambiente dimensional (DataWarehouse) extrai os dados via ETL (Apache Hop) e popula as informações em outro database para ser usado como ambiente analitico. Esse é um processo tradicional de manipulação de dados.

A fraude é encontrada no geohash (Lat/Lon) da pessoa que fez o pedido. Será considerado fraude qualquer posição geohash fora dos estados de SP, MG e RJ. Ou seja, caso a compra seja de uma posição fora dos estados, deverá ser marcada como fraude. 

A fraude é encontrar no dispositivo da pessoa que fez o pedido. Será considerado fraude qualquer pedido que tenha um dispositivo diferente dos anteriores na hora da compra. Ou seja, se a pessoas comprou anteriormente com Iphone, e agora tentou comprar com um Samsung o pedido será marcado como fraude. 

## Estrutura do Projeto
```bash
├── Makefile                   # atalhos: make verificar, make status, make conferir e=N
├── docker-compose.yml         # os 5 serviços
├── etapas                     # os roteiros, na ordem da trilha
│   ├── 01_transacional        # as tabelas e o histórico de pedidos
│   ├── 02_dw_local            # o DW dentro do transacional, com SQL
│   ├── 03_dw_externo          # o ETL na mão, entre dois servidores
│   ├── 04_apache_hop          # o ETL com pipelines
│   └── 05_dashboards          # o Metabase
├── modelagem
│   ├── ddl                    # os scripts que criam os dois bancos
│   ├── datawarehouse_simulator
│   │   ├── datawarehouse_local.sql    # os comandos da etapa 2
│   │   └── datawarehouse_extern.sql   # os comandos da etapa 3
│   └── demandas               # o que a diretoria pediu (a próxima disciplina)
├── data_simulator             # os geradores de dados (histórico e streaming)
├── etl_sudoers                # os pipelines do Hop e as conexões com os bancos
├── dashboard                  # o backup dos dashboards do Metabase
├── docs                       # checklist, FAQ, comandos, Windows...
├── scripts e tests            # o que está por trás do make
└── mer.png                    # o diagrama do transacional
```

## Perfil e responsabilidades

Perfis de profissionais e suas responsabilidades no dia a dia dos processos mostrados.
 - Database Administrator (DBA)
 - Data Warehouse Specialist ou Data Engineer
 - Data Analyst ou Business Intelligence (BI) Analyst

### Database Administrator (DBA) ou Data Architect
Modelagem de Banco de Dados Transacional

    Profissional: Database Administrator (DBA)
        Responsabilidades:
            Planejar e implementar a estrutura de bancos de dados relacionais.
            Garantir normalização, integridade referencial e alta performance em operações transacionais.
            Criar índices, restrições, triggers e stored procedures para otimizar operações.
            Monitorar e otimizar o desempenho do banco. 

### Data Warehouse Specialist
Modelagem Dimensional

    Profissional: Data Warehouse Specialist ou Data Engineer
        Responsabilidades:
            Projetar esquemas dimensionais como Star Schema e Snowflake Schema.
            Criar tabelas de fato e dimensão para facilitar consultas analíticas.
            Trabalhar com conceitos como surrogate keys, granularidade e hierarquias.
            Garantir que os modelos atendam às necessidades de relatórios e análises.
            Desenvolver processos de ETL/ELT para extrair, transformar e carregar dados em Data Warehouses.
            Automação e orquestração de fluxos de dados usando ferramentas como Apache Hop, Talend ou Pentaho.
            Integrar dados de múltiplas fontes e garantir qualidade e consistência.
            Monitorar e corrigir falhas nos pipelines para garantir alta disponibilidade.

### Data Analyst ou Business Intelligence (BI) Analyst
Criação de Dashboards

    Profissional: Data Analyst ou Business Intelligence (BI) Analyst
        Responsabilidades:
            Criar visualizações e relatórios interativos para tomada de decisão.
            Utilizar ferramentas de BI como Power BI, Tableau, Looker ou Metabase.
            Definir métricas e KPIs com base nos requisitos de negócios.
            Trabalhar diretamente com as partes interessadas para transformar dados em insights acionáveis.

## ✅ Pré-requisitos

* [ ] **Docker** e **Docker Compose v2** (o comando é `docker compose`, com espaço)
* [ ] **`make`** — todos os comandos da trilha começam com ele
* [ ] ~6 GB de RAM livres e ~6 GB de disco para as imagens

> **Você não precisa instalar Python nem biblioteca nenhuma.** Os simuladores
> rodam dentro de um container.

### 🪟 Estou no Windows

Siga primeiro o guia **[Preparando o Windows](./docs/windows.md)**. Ele instala
o WSL2, o Docker Desktop e o `make`, e baixa o repositório no lugar certo.

> ⚠️ No Windows, **todos os comandos da trilha são digitados no terminal do
> Ubuntu (WSL)**, nunca no PowerShell.

### 🐧 Estou no Linux ou no Mac

Além do Docker, falta só o `make`:

| Sistema | Como instalar |
|---|---|
| Ubuntu / Debian | `sudo apt update && sudo apt install make` |
| Fedora | `sudo dnf install make` |
| Mac | `xcode-select --install` |

Se `docker compose version` responder com erro, falta o Compose v2: no Ubuntu,
`sudo apt install docker-compose-v2`; se o Docker veio do site da Docker,
`sudo apt install docker-compose-plugin`.

No Mac, dê pelo menos 6 GB de memória ao Docker Desktop (Settings → Resources).

### 🔁 Já usava este repositório?

Leia **[Atualizando o repositório](./docs/atualizar.md)** antes do `git pull`: a
versão do PostgreSQL mudou, e há um passo a passo para não perder os seus dados.

Já baixou em outra pasta e ainda não clicou em **Instalar**? No terminal, crie a pasta com `mkdir -p ~/jornada`, mova o curso com `mv ~/liga_sudoers ~/jornada/` (se você baixou em outro lugar, troque `~/liga_sudoers` por ele) e recarregue a página. Se já clicou, peça ajuda na Recepção da Liga antes de mover.

---

## ▶️ Começando em 5 minutos

### 1. Baixe o repositório

Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/liga_sudoers.git
cd liga_sudoers
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

### 2. Confira se você tem o `make`

<!-- rodar: shell -->
```bash
make --version
```

Tem que aparecer a versão, em algo como:

```text
GNU Make 4.3
```

Se aparecer `make: command not found`: no Windows, você provavelmente está no
PowerShell (abra o terminal do **Ubuntu**); no Linux ou no Mac, instale com o
comando da tabela acima.

### 3. Confira o terreno

<!-- rodar: shell -->
```bash
make verificar
```

Ele checa Docker, Compose, portas e memória, e diz em português o que fazer se
algo estiver errado. Saída esperada:

```
Conferindo o ambiente

  ✅ Docker respondendo (29.10.1)
  ✅ Docker Compose v2 (5.8.1)
  ✅ porta 5434 livre (PostgreSQL transacional)
  ✅ porta 5433 livre (PostgreSQL dimensional)
  ✅ porta 8080 livre (Apache Hop)
  ✅ porta 3000 livre (Metabase)
  ✅ porta 5436 livre (banco do Metabase)
  ✅ memória disponível para o Docker: 31 GB

Tudo certo. Próximo passo: make subir
```

> Se alguma porta estiver ocupada, a mensagem diz qual linha do arquivo `.env`
> trocar. Não precisa mexer em mais nada.

### 4. Suba o ambiente

<!-- rodar: shell -->
```bash
make subir
```

Na primeira vez ele baixa as imagens (uns 5 GB) e leva alguns minutos. No fim:

```
...
  Tudo no ar.
  Primeira vez? Continue em etapas/01_transacional/README.md
  Voltando?     make status mostra onde voce parou
```

### 5. Confira que subiu

<!-- rodar: shell -->
```bash
make status
```

```
  serviços  5 de 5 prontos
   ● postgres_liga_sudoers   ● postgres_liga_sudoers_dw   ● etl_scripts   ● metabase_db   ● metabase

  0 ambiente      ✅ transacional responde   ✅ dimensional responde   ✅ Hop responde   ✅ Metabase responde
  1 transacional  ⬜ histórico
  2 DW local      ⬜ dimensões   ⬜ staging   ⬜ fato   ⬜ exercício do histórico
  3 DW externo    ⬜ staging   ⬜ dimensões   ⬜ fato
  4 Apache Hop    ⬜ movimento novo (streaming)   ⬜ pipelines levaram ao DW
  5 dashboards    exploração: não deixa rastro (confira por make conferir e=5 e pelo fim do roteiro)
  6 demandas      leitura: não deixa rastro

  ➡️  Continue na etapa 1 - O transacional e o histórico: etapas/01_transacional/README.md
  O detalhe de uma etapa, item por item: make conferir e=1   (de 0 a 6)
```

Leia assim:

* **serviços** — tem que dizer `5 de 5 prontos`, com as bolinhas verdes. Amarela
  é serviço ainda iniciando: espere um minuto e rode de novo. Vermelha é serviço
  parado: veja o [❓ FAQ](./docs/faq.md).
* **as linhas numeradas** são as etapas da trilha. ✅ é o que já está feito e ⬜ o
  que falta.
* **a linha com ➡️** diz qual é a próxima etapa e qual roteiro abrir.

Guarde este comando: é com ele que você começa toda aula.

### 6. Confira a etapa

Toda etapa termina com `make conferir e=N`, em que `N` é o número da etapa. A
preparação do ambiente é a etapa 0:

<!-- rodar: shell -->
```bash
make conferir e=0
```

```
Conferindo a etapa 0 - Ambiente (README.md)

  ✅ os 5 serviços estão prontos (healthy): postgres_liga_sudoers, postgres_liga_sudoers_dw, etl_scripts, metabase_db, metabase
  ✅ PostgreSQL transacional (OLTP) responde: 6 tabelas, o schema dw com 4, e o cadastro carregado (9 categorias, 160 produtos, 20 pessoas)
  ✅ PostgreSQL dimensional (DW) responde: 2 dimensões, 1 fato e 3 tabelas de staging
  ✅ Apache Hop responde, com as conexões para os dois bancos
  ✅ Metabase responde e aceita o usuário padrão (contato@sudoers.com.br)

✅ Etapa 0 conferida. Roteiro seguinte: etapas/01_transacional/README.md
```

Se aparecer um ❌, o texto entre parênteses diz o que fazer.

---

## 🚪 O que subiu

| Serviço | Endereço | Credenciais |
|---|---|---|
| PostgreSQL **transacional** (OLTP) | `localhost:5434`, banco `liga_sudoers` | `sudoers` / `password` |
| PostgreSQL **dimensional** (DW) | `localhost:5433`, banco `liga_sudoers_dw` | `sudoers` / `password` |
| **Apache Hop** (ETL) | http://localhost:8080 | abre direto |
| **Metabase** (dashboards) | http://localhost:3000 | `contato@sudoers.com.br` / `*liga01` |

Para entrar nos bancos você não precisa de cliente instalado: `make psql-oltp` e
`make psql-dw`. Dentro do `psql`, `\dt` lista as tabelas e `\q` sai.

---

## 🗺️ A trilha

**Siga na ordem** — cada etapa termina dizendo para onde ir.

| # | Etapa | O que você faz | A prova de que deu certo |
|---|---|---|---|
| 1 | [O transacional e o histórico](./etapas/01_transacional/README.md) | Conhece as 6 tabelas e gera seis meses de pedidos | `make conferir e=1` |
| 2 | [Modelagem dimensional local](./etapas/02_dw_local/README.md) | Executa, um por um, os comandos do [`datawarehouse_local.sql`](./modelagem/datawarehouse_simulator/datawarehouse_local.sql) | `make conferir e=2` |
| 3 | [Modelagem dimensional externa](./etapas/03_dw_externo/README.md) | Faz o ETL na mão, entre dois servidores | `make conferir e=3` |
| 4 | [ETL com o Apache Hop](./etapas/04_apache_hop/README.md) | Faz o mesmo ETL com pipelines | `make conferir e=4` |
| 5 | [Dashboards](./etapas/05_dashboards/README.md) | Explora os dashboards no Metabase | `make conferir e=5` |
| 6 | [As demandas da diretoria](./modelagem/demandas/README.md) | Lê o que vem a seguir | — |

Tempo estimado: 3 a 4 horas, que podem ser divididas em várias aulas. O ambiente
guarda o seu progresso entre uma aula e outra.

### 📐 Depois da trilha: Parte 3, Modelagem de Dados

As demandas da etapa 6 viram trabalho na **Parte 3**:

👉 **[sudoers-ai/jornada_dados_modelagem](https://github.com/sudoers-ai/jornada_dados_modelagem)**

Lá a Liga Sudoers volta com o modelo antigo, e você evolui o transacional e o dimensional até responder às
demandas da diretoria (antifraude, logística e operações), com o ETL em SQL puro e os dashboards que faltam.
É **autocontido**: sobe com Docker e `make`, nas próprias portas, e não depende deste ambiente.

---

## 🧭 Onde eu parei? Fiz certo?

Dois comandos acompanham você pela trilha inteira. Eles olham o **estado** do
ambiente (as tabelas, as linhas, os dashboards), e não o que você digitou. E só
**leem**: nada é alterado, então pode rodar quantas vezes quiser.

```bash
make status          # onde eu parei?  os serviços e o resumo de cada etapa
make conferir e=2    # fiz certo?      uma etapa (aqui, a 2), item por item
```

### `make status` — onde eu parei?

É o comando do começo de cada aula. Este é o de quem terminou a etapa 2:

```
  serviços  5 de 5 prontos
   ● postgres_liga_sudoers   ● postgres_liga_sudoers_dw   ● etl_scripts   ● metabase_db   ● metabase

  0 ambiente      ✅ transacional responde   ✅ dimensional responde   ✅ Hop responde   ✅ Metabase responde
  1 transacional  ✅ histórico (2000 pedidos)
  2 DW local      ✅ dimensões   ✅ staging   ✅ fato   ✅ exercício do histórico
  3 DW externo    ⬜ staging   ⬜ dimensões   ⬜ fato
  4 Apache Hop    ⬜ movimento novo (streaming)   ⬜ pipelines levaram ao DW
  5 dashboards    exploração: não deixa rastro (confira por make conferir e=5 e pelo fim do roteiro)
  6 demandas      leitura: não deixa rastro

  ➡️  Continue na etapa 3 - Modelagem dimensional externa: etapas/03_dw_externo/README.md
  O detalhe de uma etapa, item por item: make conferir e=3   (de 0 a 6)
```

### `make conferir e=N` — fiz certo?

É o comando do **fim** de cada etapa. Ele mostra um item por linha:

| Símbolo | Quer dizer | O que fazer |
|---|---|---|
| ✅ | Está feito e está certo | Nada |
| ❌ | Falta fazer, ou ficou diferente do esperado | O texto entre parênteses diz qual seção do roteiro resolve. Corrija e confira de novo |
| ⚠️ | Um lembrete (um passo opcional, um dado que ainda não chegou) | Leia; não impede de seguir |

Por exemplo, quem terminou a etapa 2 e ainda não começou a 3 vê:

```
Conferindo a etapa 3 - Modelagem dimensional externa (etapas/03_dw_externo/README.md)

  ❌ dim_pessoas tem 0 das 20 pessoas (3.1 e 3.4: levar stg_pessoas e o INSERT na dimensão)
  ❌ dim_produtos tem 0 dos 160 produtos (3.2 a 3.4: stg_produtos e o INSERT na dimensão)
  ❌ stg_pedidos e fato_pedidos estão vazias (3.2 e 3.3: os dois COPY)

3 itens a corrigir. O texto entre parênteses diz como resolver. Roteiro desta etapa: etapas/03_dw_externo/README.md

make: *** [Makefile:57: conferir] Error 1
```

> A última linha, `make: *** [...] Error 1`, aparece sempre que há um ❌. Não é um
> erro novo: é só o `make` avisando que a conferência não passou.

O que cada conferência olha:

| Comando | O que é conferido |
|---|---|
| `make conferir e=0` | os 5 serviços prontos, os dois bancos, o Hop com as conexões e o Metabase |
| `make conferir e=1` | os pedidos gerados e a coerência entre pedido, itens e auditoria |
| `make conferir e=2` | o schema `dw` carregado, a soma igual à do transacional e o exercício do histórico |
| `make conferir e=3` | o banco do DW carregado e a soma igual à do transacional |
| `make conferir e=4` | o movimento novo levado ao DW pelos pipelines, sem repetição |
| `make conferir e=5` | todos os gráficos dos dois dashboards rodando |
| `make conferir e=6` | nada: a etapa é de leitura |

### Voltando para a aula seguinte

1. Na pasta do repositório, suba o ambiente: `make subir`. Os seus dados
   continuam onde você deixou.
2. Rode `make status` e leia a linha com ➡️.
3. Abra o roteiro que ela indica e continue de onde parou. Na dúvida,
   `make conferir e=N` mostra item por item.
4. Ao terminar a etapa, rode o `make conferir e=N` dela.
5. Ao fim da aula, `make derruba` para os containers e **mantém** o seu progresso.

---

## 📚 Material de apoio

* [✅ Checklist do aluno](./docs/checklist.md) — para marcar o que já fez
* [🔎 Validação por evidências](./docs/validacao_evidencia.md) — como provar que cada etapa funcionou
* [❓ FAQ de aula](./docs/faq.md) — erros comuns e como resolver
* [⌨️ Comandos](./docs/comandos.md) — todo `make` e o `docker` equivalente
* [🪟 Preparando o Windows](./docs/windows.md) — WSL2, Docker Desktop e `make`
* [🔁 Atualizando o repositório](./docs/atualizar.md) — para quem já usava

---

## 🧰 Comandos do dia a dia

```bash
make ajuda          # lista todos os comandos
make status         # onde eu parei?
make conferir e=2   # fiz certo? confere uma etapa (aqui, a 2)
make derruba        # para tudo, MANTENDO os dados (use ao fim da aula)
make subir          # volta de onde parou
make limpar         # para tudo e APAGA os dados (recomeça do zero)
make diagnostico    # relatório completo para mandar ao instrutor
```

---

## Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou enviar pull requests.

## Licença

Este projeto está licenciado sob a Licença SUDOERS.

---

# ➡️ Comece em [etapas/01_transacional/README.md](./etapas/01_transacional/README.md)
