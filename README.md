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

Deixe seu like e comentário nos vídeos do YouTube, isso ajuda e incentiva nosso trabalho.


## Estrutura da Fraude

A fraude é usada para treinar o modelo de Machine Learning que será usado para identificar fraudes em tempo real. O ambiente dimensional (DataWarehouse) extrai os dados via ETL (Apache Hop) e popula as informações em outro database para ser usado como ambiente analitico. Esse é um processo tradicional de manipulação de dados.

A fraude é encontrada no geohash (Lat/Lon) da pessoa que fez o pedido. Será considerado fraude qualquer posição geohash fora dos estados de SP, MG e RJ. Ou seja, caso a compra seja de uma posição fora dos estados, deverá ser marcada como fraude. 

A fraude é encontrar no dispositivo da pessoa que fez o pedido. Será considerado fraude qualquer pedido que tenha um dispositivo diferente dos anteriores na hora da compra. Ou seja, se a pessoas comprou anteriormente com Iphone, e agora tentou comprar com um Samsung o pedido será marcado como fraude. 

## Estrutura do Projeto
```bash
├─modelagem
    ├── data_simulator
    │   ├── `functions.py`: Funções reutilizáveis para manipulação de banco de dados e geração de dados.
    │   ├── __init__.py
    │   ├── `liga_sudoers_historico.py`: Gera dados históricos e os insere no banco de dados.
    │   └── `liga_sudoers_streaming.py`: Gera dados para simulação de streaming de forma contínua.
    ├── datawarehouse_simulator
        ├── `datawarehouse_extern.sql`: Gera fluxos para criação do ETL externo
        ├── `datawarehouse_local.sql`: Gera fluxos para criação do ETL interno        
    ├───├── ddl
    │   ├── `liga_sudoers_dw.sql`: Script SQL para criação do banco de dados e tabelas do dimensional.
    │   ├── `liga_sudoers.sql`: Script SQL para criação do banco de dados e tabelas do transacional.
    │   └── `modelagem.txt`: Diagrama Entidade Relacionamento que foi desenvolvido usando o [dbdiagram.io](https://dbdiagram.io/)
    ├── docker-compose.yml: Imagens somente com o PostgreSQL
    ├── etl_sudoers
    │   ├── `move_pedidos.hpl`: Pipeline para ETL da tabelas pedidos
    │   ├── `move_pessoas.hpl`: Pipeline para ETL da tabelas pessoas
    │   ├── `move_produtos.hpl`: Pipeline para ETL da tabelas produtos
    │   ├── `postgres_liga_sudoers_dw.json`: Conexão para banco PostgreSQL DataWahouse (OLAP)
    │   └── `postgres_liga_sudoers.json`: Conexão para banco PostgreSQL Transacional (OLTP)
    ├── liga_sudoers
    │   └── .....: Vários arquivos que serão usados para subir as imagens
    ├── liga_sudoers_dw
    │   └── .....: Vários arquivos que serão usados para subir as imagens
    ├── metabase_db
    │   └── .....: Vários arquivos que serão usados para subir as imagens
    └── README.md: Detalhes de como executar as etapas 
├── docker-compose.yml: Imagens para todo o processo do OLD_SCHOOL    
├── README.md
├── Desafio - Jornada Engenheiro de Dados: Imagem da jornada do engenheiro de dados
└── Virada-AWS.excalidraw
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

## Pré-requisitos

- Python 3.x
- Docker e Docker Compose
- Biblioteca `psycopg2`
- Biblioteca `Faker`

### Instalação das dependências:
```bash
pip install psycopg2 faker
```

## Antes de Executar

### Dar permissão de execução
```bash
chmod +x modelagem/liga_sudoers/*.sh modelagem/liga_sudoers_dw/*.sh
```

### Instalação do Docker Compose
```bash
sudo apt update
sudo apt install docker-compose-plugin
```

### Verificação da Versão (opcional)
```bash
docker compose version
```

### Parar o PostgreSQL se estiver usando na máquina local (opcional)
```bash
sudo systemctl stop postgresql
```


## Como Executar

### Iniciar Docker pela primeira vez (somente a primeira vez que rodar o processo)
```bash
docker compose up --build
```

### Iniciar Docker pela segunda vez
```bash
docker compose up 
```


### Já usava este repositório? Leia antes do `git pull`

> Está começando agora? Pule esta seção.

Duas coisas mudaram no `docker-compose.yml`:

* **A versão do PostgreSQL agora é fixa (18).** Antes o repositório pegava sempre
  a mais nova. Quando saía outra versão, o PostgreSQL se recusava a abrir os dados
  gravados pela anterior.
* **O Data Warehouse passa a guardar os dados.** Antes eles se perdiam a cada
  `docker compose down`.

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

**6. Restaure a cópia do DW:**
```bash
docker exec -i postgres_liga_sudoers_dw psql -q -U sudoers -d liga_sudoers_dw < dw_salvo.sql
```

Só se a sua versão era a **17 ou mais antiga**, restaure também o OLTP:
```bash
docker exec -i postgres_liga_sudoers psql -q -U sudoers -d liga_sudoers < oltp_salvo.sql
```

### 🆘 Já atualizei e o container não sobe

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

### Validar se as bases de dados foram criadas corretamente
```bash
docker exec -it postgres_liga_sudoers psql -U sudoers -d liga_sudoers -c "\dt"
docker exec -it postgres_liga_sudoers_dw psql -U sudoers -d liga_sudoers_dw -c "\dt"
```

### Parar o Docker Compose caso esteja rodando
```bash
docker compose stop
```

## Rodando inserção dos dados

### Inserção de dados Históricos
```bash
#python3 data_simulator/liga_sudoers_historico.py <qtde_registros> 
python3 data_simulator/liga_sudoers_historico.py 100
```

`<qtde_registros>` é 10 por padrão, que é pouco, tente usar algo em torno de 1000 para gerar uma massa grande de dados. 1000 registros podem demorar até 5 minutos para gerar todos os dados. E na execução do ETL pode demorar mais tempo ainda devido a movimentação inicial do histórico, então use esse valor com sabedoria. 

### Inserção de dados Streaming (opcional)
```bash
python3 data_simulator/liga_sudoers_streaming.py 1
```

Esse python roda infinitamente, caso queira finalizá-lo será necessário executar o comando CTRL+C

## Modelagem Dimensional Local
```bash
docker exec -it postgres_liga_sudoers bash 
psql -U sudoers -d liga_sudoers -h postgres_liga_sudoers
```

Acesse o arquivo [`modelagem/datawarehouse_simulator/datawarehouse_local.sql`](./modelagem/datawarehouse_simulator/datawarehouse_local.sql) e execute os comandos do arquivo dentro do banco OLTP.  

## Modelagem Dimensional Externa
Vamos agora para o banco OLAP para simular o ETL e a movimentação de dados. 

Os comandos SQL que carregam as dimensões e a fato nesta etapa também estão no arquivo [`modelagem/datawarehouse_simulator/datawarehouse_extern.sql`](./modelagem/datawarehouse_simulator/datawarehouse_extern.sql).

### Apagamos manualmente a tabela stg_pessoas
```bash
docker exec -it postgres_liga_sudoers_dw psql -U sudoers -d liga_sudoers_dw -c "TRUNCATE stg_pessoas; TRUNCATE stg_pedidos; TRUNCATE stg_produtos;"
```

### Vamos logar na máquina origem, com a modelagem transacional
```bash
docker exec -it postgres_liga_sudoers bash
```

Logado na máquina vamos fazer o dump (E) da tabela Pessoa

![Ambiente Transacional](modelagem/datawarehouse_simulator/oltp.png "OLTP")

```bash
pg_dump -a -U sudoers -d liga_sudoers --table=pessoas > /tmp/pessoas.sql
```

Verifique que o arquivo /tmp/pessoas.sql possui o nome da tabela pessoas, porém essa tabela não existe na origem. Com isso precisaremos fazer uma leve transformação (T) . 

Fazemos a transformação básica para transmitir o arquivo para o destino

![ETL](modelagem/datawarehouse_simulator/etl.png "ETL")

```bash
cat /tmp/pessoas.sql | sed s'/pessoas/stg_pessoas/g'  > /tmp/pessoas_transform.sql
```


Enviei o arquivo para o servidor de destino, o servidor de DW irá armazenar a informação enviada na tabela de Staging. Com isso faremos o carregamento do arquivo (L).

![Ambiente Analítco](modelagem/datawarehouse_simulator/olap.png "OLAP")


```bash
psql -U sudoers -d liga_sudoers_dw -h postgres_liga_sudoers_dw < /tmp/pessoas_transform.sql
```
- password : `password`


### Para produtos e pedidos preciso fazer um ETL um pouco diferente
É importante que já tenha populado a base com informações iniciais. 

```bash
psql -U sudoers -d liga_sudoers -h postgres_liga_sudoers -c 'COPY 
(SELECT p.id, c.descricao, p.descricao, p.created_at, p.updated_at 
    FROM produtos p INNER JOIN categorias c ON c.id = p.id_categoria) 
TO STDOUT WITH (FORMAT text);' > /tmp/produtos.sql
```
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


### Importa tabela
```bash
psql -U sudoers -d liga_sudoers_dw -h postgres_liga_sudoers_dw -c "COPY stg_produtos FROM STDIN;" < /tmp/produtos.sql
```

```bash
psql -U sudoers -d liga_sudoers_dw -h postgres_liga_sudoers_dw -c "COPY stg_pedidos FROM STDIN;" < /tmp/pedidos.sql
```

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

### Query validação modelagm transacional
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

### Query validação modelagem dimensional
```bash
psql -U sudoers -d liga_sudoers_dw -h postgres_liga_sudoers_dw -c "SELECT geohash, cat_desc, EXTRACT(MONTH FROM dt_venda) as mes, avg(COALESCE(valor_unit, 0 )) as media, sum(COALESCE(valor_unit, 0 )) as total
FROM fato_pedidos fp
    INNER JOIN dim_produtos dpr ON dpr.sk_produto = fp.sk_produto
GROUP BY 1, 2, 3, mes
ORDER BY 1, 3, 2, mes LIMIT 5;"
```

## Rodar Apache Hop
### Rodar Apache Hop na interface UI

Abra o Apache HOP no Browser antes de mover os arquivos para o diretório de conexões. 
```bash
localhost:8080
ou 
127.0.0.1:8080
```
`user: cluster`
`password: cluster`


### Rodar o ETL na interface UI
Abra o arquivo move_pessoas, move_produtos ou move_pedidos dentro do `/files` e execute o pipeline. Os arquivos .hpl (pipelines) estão localizados no diretório `/files`, que é a pasta [`etl_sudoers/`](./etl_sudoers) deste repositório. Executar o move_pedidos por último, e executar os processos pelo menos 2 vezes seguidas. 

### Rodar Apache Hop no terminal
```bash
docker exec -it etl_scripts bash
/usr/local/tomcat/webapps/ROOT/hop-run.sh -f /files/move_pessoas.hpl --project default --runconfig local
/usr/local/tomcat/webapps/ROOT/hop-run.sh -f /files/move_produtos.hpl --project default --runconfig local
/usr/local/tomcat/webapps/ROOT/hop-run.sh -f /files/move_pedidos.hpl --project default --runconfig local
# 2x 
/usr/local/tomcat/webapps/ROOT/hop-run.sh -f /files/move_pessoas_incremental.hpl --project default --runconfig local --parameters REFERENCE_DATE=2025-01-19
/usr/local/tomcat/webapps/ROOT/hop-run.sh -f /files/move_produtos_incremental.hpl --project default --runconfig local --parameters REFERENCE_DATE=2025-01-19
/usr/local/tomcat/webapps/ROOT/hop-run.sh -f /files/move_pedidos_incremental.hpl --project default --runconfig local --parameters REFERENCE_DATE=2025-01-19

/usr/local/tomcat/webapps/ROOT/hop-run.sh -f /files/move_pessoas_reprocessamento.hpl --project default --runconfig local --parameters REFERENCE_DATE=2025-01-10
/usr/local/tomcat/webapps/ROOT/hop-run.sh -f /files/move_produtos_reprocessamento.hpl --project default --runconfig local --parameters REFERENCE_DATE=2025-01-10
/usr/local/tomcat/webapps/ROOT/hop-run.sh -f /files/move_pedidos_reprocessamento.hpl --project default --runconfig local --parameters REFERENCE_DATE=2025-01-10
```

 Obs.: Por algum motivo, a imagem docker precisa que rode o HOP duas vezes para os dados serem escritos corretamente. (Rode o HOP pelo menos 2 vezes)


### Validar o ETL
```bash
docker exec -it postgres_liga_sudoers_dw psql -U sudoers -d liga_sudoers_dw -c "SELECT * FROM dim_pessoas LIMIT 5;"
docker exec -it postgres_liga_sudoers_dw psql -U sudoers -d liga_sudoers_dw -c "SELECT * FROM dim_produtos LIMIT 5;"
docker exec -it postgres_liga_sudoers_dw psql -U sudoers -d liga_sudoers_dw -c "SELECT * FROM fato_pedidos LIMIT 5;"
```

## Dashboards

### Criar database
```bash
localhost:3000
ou
127.0.0.1:3000
```
`user: contato@sudoers.com.br`
`senha: *liga01`


## Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou enviar pull requests.

## Licença

Este projeto está licenciado sob a Licença SUDOERS.

