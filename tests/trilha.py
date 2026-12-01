# -*- coding: utf-8 -*-
"""
Onde eu parei? Fiz certo?

    python tests/trilha.py status         -> make status
        O resumo de cada etapa da trilha e qual e a proxima a fazer.

    python tests/trilha.py conferir N     -> make conferir e=N
        O detalhe de UMA etapa (0 a 6), item por item. Cada ❌ diz, entre
        parenteses, qual trecho do roteiro resolve.

Os dois olham o ESTADO do ambiente (tabelas, linhas, dashboards), e nao o
que voce digitou. Eles so LEEM: nada e alterado nos bancos nem no Metabase.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request

import psycopg2

V, A, R, C, N, F = "\033[92m", "\033[93m", "\033[91m", "\033[90m", "\033[1m", "\033[0m"

# (numero, nome curto, titulo, roteiro)
ETAPAS = [
    (0, "ambiente",     "Ambiente",                         "README.md"),
    (1, "transacional", "O transacional e o histórico",     "etapas/01_transacional/README.md"),
    (2, "DW local",     "Modelagem dimensional local",      "etapas/02_dw_local/README.md"),
    (3, "DW externo",   "Modelagem dimensional externa",    "etapas/03_dw_externo/README.md"),
    (4, "Apache Hop",   "ETL com o Apache Hop",             "etapas/04_apache_hop/README.md"),
    (5, "dashboards",   "Dashboards",                       "etapas/05_dashboards/README.md"),
    (6, "demandas",     "As demandas da diretoria",         "modelagem/demandas/README.md"),
]
FIM = "modelagem/demandas/README.md"
SERVICOS = ("postgres_liga_sudoers", "postgres_liga_sudoers_dw", "etl_scripts", "metabase_db", "metabase")
TABELAS_OLTP = ("pessoas", "categorias", "produtos", "pedidos", "itens_pedidos", "auditoria_pedidos")
TABELAS_DW_LOCAL = ("dim_pessoas", "dim_produtos", "stg_pedidos", "fato_pedidos")
TABELAS_DW = ("dim_pessoas", "dim_produtos", "fato_pedidos", "stg_pessoas", "stg_produtos", "stg_pedidos")
DASHBOARDS = ("Transacional", "Datawehoure")          # o segundo nome vem assim do legado

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def pessoas_de_partida():
    """Os ids das pessoas que ja vem no banco (as outras quem cria e o streaming)."""
    with open(os.path.join(RAIZ, "modelagem", "ddl", "liga_sudoers.sql"), encoding="utf-8") as fh:
        return tuple(int(i) for i in re.findall(r"INSERT INTO public\.pessoas VALUES \((\d+),", fh.read()))


BASE = pessoas_de_partida()
METABASE = os.getenv("METABASE_URL", "http://metabase:3000").rstrip("/")
HOP = os.getenv("HOP_URL", "http://etl_scripts:8080").rstrip("/")
USUARIO, SENHA = "contato@sudoers.com.br", "*liga01"

falhas = avisos = 0


# --------------------------------------------------------------------------
# Saida
# --------------------------------------------------------------------------
def passou(texto):
    print("  %s✅%s %s" % (V, F, texto))


def falhou(texto):
    global falhas
    falhas += 1
    print("  %s❌%s %s" % (R, F, texto))


def lembrete(texto):
    global avisos
    avisos += 1
    print("  %s⚠️ %s %s" % (A, F, texto))


def nota(*linhas):
    """Explicacao que nao e conferencia: nao conta como acerto nem como erro."""
    for linha in linhas:
        print("  %s%s%s" % (C, linha, F))


def plural(n, um_so, varios):
    return "%d %s" % (n, um_so if n == 1 else varios)


def lista(nomes):
    return ", ".join(nomes)


# --------------------------------------------------------------------------
# Leitura do ambiente
# --------------------------------------------------------------------------
BANCOS = {
    "oltp": dict(host=os.getenv("OLTP_HOST", "localhost"), port=os.getenv("OLTP_PORTA", "5434"), dbname="liga_sudoers"),
    "dw": dict(host=os.getenv("DW_HOST", "localhost"), port=os.getenv("DW_PORTA", "5433"), dbname="liga_sudoers_dw"),
}
NOME = {"oltp": "PostgreSQL transacional (OLTP)", "dw": "PostgreSQL dimensional (DW)"}
SERVICO = {"oltp": "postgres_liga_sudoers", "dw": "postgres_liga_sudoers_dw"}


def ligar(banco):
    """Cursor somente leitura, ou None se o banco nao responde."""
    try:
        conn = psycopg2.connect(user="sudoers", password="password", connect_timeout=8, **BANCOS[banco])
    except psycopg2.OperationalError:
        return None
    conn.set_session(readonly=True, autocommit=True)
    return conn.cursor()


def um(cur, sql, parametros=None):
    cur.execute(sql, parametros)
    return cur.fetchone()[0]


def existe(cur, tabela):
    return um(cur, "SELECT to_regclass(%s) IS NOT NULL", (tabela,))


def linhas(cur, tabela):
    """Quantas linhas a tabela tem; 0 se ela nao existe."""
    return um(cur, "SELECT count(*) FROM %s" % tabela) if existe(cur, tabela) else 0


def api(metodo, caminho, corpo=None, sessao=None, limite=60):
    req = urllib.request.Request(METABASE + caminho, method=metodo,
                                 data=None if corpo is None else json.dumps(corpo).encode("utf-8"))
    req.add_header("Content-Type", "application/json")
    if sessao:
        req.add_header("X-Metabase-Session", sessao)
    with urllib.request.urlopen(req, timeout=limite) as resp:
        texto = resp.read().decode("utf-8")
        return json.loads(texto) if texto.strip() else None


def metabase_sessao():
    """(sessao, None) ou (None, 'fora' | 'senha')"""
    try:
        if api("GET", "/api/health", limite=6).get("status") != "ok":
            return None, "fora"
    except Exception:                                   # noqa: BLE001
        return None, "fora"
    try:
        return api("POST", "/api/session", {"username": USUARIO, "password": SENHA})["id"], None
    except Exception:                                   # noqa: BLE001
        return None, "senha"


def graficos(sessao):
    """{dashboard: [(grafico, linhas, erro)]} dos dashboards da empresa."""
    resultado = {}
    for d in api("GET", "/api/dashboard", sessao=sessao):
        if d.get("archived") or d["name"] not in DASHBOARDS:
            continue
        resultado[d["name"]] = []
        completo = api("GET", "/api/dashboard/%d" % d["id"], sessao=sessao)
        for dc in completo.get("dashcards", []):
            card = dc.get("card") or {}
            if not card.get("id"):
                continue
            try:
                r = api("POST", "/api/card/%d/query" % card["id"], {}, sessao=sessao, limite=90)
                erro = str(r["error"]).strip().splitlines()[0] if r.get("error") else None
                n = 0 if erro else len(r.get("data", {}).get("rows", []))
            except Exception as e:                      # noqa: BLE001
                n, erro = 0, str(e)
            resultado[d["name"]].append((card["name"], n, erro))
    return resultado


def hop_responde():
    try:
        # o servidor do Hop recusa nomes com "_" (etl_scripts) no cabecalho Host
        req = urllib.request.Request(HOP + "/ui", headers={"Host": "localhost"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            return resp.status == 200
    except Exception:                                   # noqa: BLE001
        return False


# --------------------------------------------------------------------------
# O que cada DW ja tem. As mesmas contas servem ao status e ao conferir.
# --------------------------------------------------------------------------
def retrato_oltp(cur):
    return dict(
        pessoas=linhas(cur, "public.pessoas"), produtos=linhas(cur, "public.produtos"),
        pedidos=linhas(cur, "public.pedidos"), itens=linhas(cur, "public.itens_pedidos"),
        max_pedido=um(cur, "SELECT coalesce(max(id), 0) FROM pedidos"),
        novas=um(cur, "SELECT count(*) FROM pessoas WHERE NOT (id = ANY(%s))", (list(BASE),)))


# as vendas de brincadeira do exercicio de historico (secao 2.6) tem este aparelho
REAIS = "dispositivo <> 'dispositivo'"


def retrato_dw(cur, schema):
    """schema: 'dw.' (local, dentro do OLTP) ou '' (o banco dimensional).

    A pessoa 1 nao existe no transacional: ela e a do exercicio do historico.
    """
    return dict(
        pessoas=um(cur, "SELECT count(DISTINCT id) FROM %sdim_pessoas WHERE id <> 1" % schema),
        base=um(cur, "SELECT count(DISTINCT id) FROM %sdim_pessoas WHERE id = ANY(%%s)" % schema, (list(BASE),)),
        produtos=um(cur, "SELECT count(DISTINCT id) FROM %sdim_produtos" % schema),
        versoes=um(cur, "SELECT count(*) FROM %sdim_pessoas" % schema),
        linhas_produtos=um(cur, "SELECT count(*) FROM %sdim_produtos" % schema),
        copias=um(cur, """SELECT coalesce(sum(n - 1), 0) FROM (SELECT count(*) AS n FROM %sdim_produtos
                          GROUP BY id, cat_desc, descricao, created_at, updated_at HAVING count(*) > 1) x""" % schema),
        novas=um(cur, "SELECT count(DISTINCT id) FROM %sdim_pessoas WHERE id <> 1 AND NOT (id = ANY(%%s))" % schema, (list(BASE),)),
        stg=um(cur, "SELECT count(*) FROM %sstg_pedidos" % schema),
        fato=um(cur, "SELECT count(*) FROM %sfato_pedidos WHERE %s" % (schema, REAIS)),
        itens=um(cur, """SELECT count(*) FROM (SELECT DISTINCT f.id_pedido, p.id FROM %sfato_pedidos f
                         JOIN %sdim_produtos p ON p.sk_produto = f.sk_produto WHERE f.%s) x""" % (schema, schema, REAIS)),
        max_pedido=um(cur, "SELECT coalesce(max(id_pedido), 0) FROM %sfato_pedidos WHERE %s" % (schema, REAIS)),
        soma=um(cur, """SELECT coalesce(sum(v), 0) FROM (SELECT DISTINCT f.id_pedido, p.id, f.valor_unit AS v
                        FROM %sfato_pedidos f JOIN %sdim_produtos p ON p.sk_produto = f.sk_produto
                        WHERE f.%s) x""" % (schema, schema, REAIS)))


def soma_itens(cur, ate_pedido):
    return um(cur, "SELECT coalesce(sum(valor_total), 0) FROM itens_pedidos WHERE id_pedido <= %s", (ate_pedido,))


def itens_ate(cur, ate_pedido):
    return um(cur, "SELECT count(*) FROM itens_pedidos WHERE id_pedido <= %s", (ate_pedido,))


def scd_feito(cur):
    """O exercicio de historico: a pessoa 1 com os dois nomes do roteiro."""
    return um(cur, """SELECT count(DISTINCT nome) FROM dw.dim_pessoas
                      WHERE id = 1 AND nome IN ('Liga Sudoers', 'Vinicius Vale - Sudoers')""")


# --------------------------------------------------------------------------
# As etapas
# --------------------------------------------------------------------------
def etapa0(estados):
    prontos = {s: not estados or estados.get(s) == "healthy" for s in SERVICOS}
    if estados and all(prontos.values()):
        passou("os 5 serviços estão prontos (healthy): %s" % lista(SERVICOS))
    for s in SERVICOS:
        estado = estados.get(s, "ausente") if estados else "healthy"
        if estado == "healthy":
            continue
        if estado == "starting":
            falhou("serviço %s ainda está iniciando: espere e confira de novo "
                   "(o Hop e o Metabase levam de 1 a 2 minutos depois do make subir)" % s)
        elif estado == "ausente":
            falhou("serviço %s não foi criado (passo 4 do README: make subir)" % s)
        else:
            falhou("serviço %s está parado ou com problema (%s). Rode make subir; o motivo aparece em "
                   "make logs s=%s" % (s, estado, s))

    cur = ligar("oltp")
    if cur is None:
        if prontos[SERVICO["oltp"]]:
            falhou("%s não respondeu (make logs s=%s)" % (NOME["oltp"], SERVICO["oltp"]))
    else:
        faltam = [t for t in TABELAS_OLTP if not existe(cur, "public." + t)]
        faltam += ["dw." + t for t in TABELAS_DW_LOCAL if not existe(cur, "dw." + t)]
        if faltam:
            falhou("%s responde, mas falta(m) %s (docs/faq.md: \"Quero recomeçar do zero\")" % (NOME["oltp"], lista(faltam)))
        elif not linhas(cur, "public.pessoas") or not linhas(cur, "public.produtos"):
            falhou("%s responde, mas o cadastro de partida está vazio (docs/faq.md: \"Quero recomeçar do zero\")" % NOME["oltp"])
        else:
            passou("%s responde: 6 tabelas, o schema dw com 4, e o cadastro carregado (%d categorias, %d produtos, %d pessoas)"
                   % (NOME["oltp"], linhas(cur, "public.categorias"), linhas(cur, "public.produtos"), linhas(cur, "public.pessoas")))

    cur = ligar("dw")
    if cur is None:
        if prontos[SERVICO["dw"]]:
            falhou("%s não respondeu (make logs s=%s)" % (NOME["dw"], SERVICO["dw"]))
    else:
        faltam = [t for t in TABELAS_DW if not existe(cur, "public." + t)]
        if faltam:
            falhou("%s responde, mas falta(m) %s (docs/faq.md: \"Quero recomeçar do zero\")" % (NOME["dw"], lista(faltam)))
        else:
            passou("%s responde: 2 dimensões, 1 fato e 3 tabelas de staging" % NOME["dw"])

    if not prontos["etl_scripts"]:
        pass
    elif not hop_responde():
        falhou("o Apache Hop não respondeu (make logs s=etl_scripts)")
    elif estados and estados.get("hop_conexoes") != "2":
        falhou("o Apache Hop está no ar, mas sem as conexões com os dois bancos (make consertar recria o container com elas)")
    else:
        passou("Apache Hop responde, com as conexões para os dois bancos")

    if prontos["metabase"]:
        sessao, motivo = metabase_sessao()
        if sessao:
            passou("Metabase responde e aceita o usuário padrão (%s)" % USUARIO)
        elif motivo == "senha":
            falhou("o Metabase não aceitou o usuário padrão (%s / %s)" % (USUARIO, SENHA))
        else:
            falhou("o Metabase não respondeu (make logs s=metabase; docs/faq.md)")


def abrir(*bancos):
    cursores = []
    for b in bancos:
        cur = ligar(b)
        if cur is None:
            falhou("%s não respondeu. Os containers estão no ar? (make status; make subir)" % NOME[b])
            return None
        cursores.append(cur)
    return cursores


def etapa1():
    abertos = abrir("oltp")
    if not abertos:
        return
    cur = abertos[0]
    o = retrato_oltp(cur)
    if not o["pedidos"]:
        falhou("o transacional ainda não tem pedidos (1.2 O histórico: make historico n=100)")
        return
    passou("histórico gerado: %d pedidos, com %d itens" % (o["pedidos"], o["itens"]))
    contas = [
        ("todo pedido tem itens", "SELECT count(*) FROM pedidos p WHERE NOT EXISTS (SELECT 1 FROM itens_pedidos i WHERE i.id_pedido = p.id)"),
        ("todo pedido tem auditoria (aparelho, geohash e telefone)",
         "SELECT count(*) FROM pedidos p WHERE NOT EXISTS (SELECT 1 FROM auditoria_pedidos a WHERE a.id_pedido = p.id)"),
        ("o valor do pedido é a soma dos itens",
         """SELECT count(*) FROM pedidos p JOIN (SELECT id_pedido, sum(valor_total) AS s FROM itens_pedidos GROUP BY 1) i
            ON i.id_pedido = p.id WHERE abs(i.s - p.valor_total) > 0.01"""),
    ]
    for texto, sql in contas:
        n = um(cur, sql)
        if n == 0:
            passou(texto)
        else:
            falhou("%s: %s fora da regra (o gerador foi interrompido no meio? Rode make historico n=1 e confira de novo; "
                   "se continuar, docs/faq.md)" % (texto, plural(n, "pedido", "pedidos")))
    dias = um(cur, "SELECT count(DISTINCT dt_venda::date) FROM pedidos")
    if o["pedidos"] < 200:
        lembrete("são só %d pedidos, em %d dias: os gráficos da etapa 5 vão ficar ralos (make historico n=100 gera mais 2000)"
                 % (o["pedidos"], dias))
    else:
        passou("as vendas cobrem %d dias diferentes" % dias)


def conferir_dw(cur, o, cur_oltp, schema, nomes):
    """As contas comuns as etapas 2 e 3. nomes: onde, no roteiro, esta cada passo."""
    d = retrato_dw(cur, schema)
    faltou = False
    if d["base"] >= len(BASE):
        passou("%sdim_pessoas carregada: %s" % (schema, plural(d["pessoas"], "pessoa", "pessoas")))
    else:
        faltou = True
        falhou("%sdim_pessoas tem %d das %d pessoas (%s)" % (schema, d["pessoas"], o["pessoas"], nomes["pessoas"]))
    if d["produtos"] >= o["produtos"]:
        passou("%sdim_produtos carregada: %d produtos, com a categoria junto" % (schema, d["produtos"]))
    else:
        faltou = True
        falhou("%sdim_produtos tem %d dos %d produtos (%s)" % (schema, d["produtos"], o["produtos"], nomes["produtos"]))
    if d["copias"]:
        falhou("%sdim_produtos tem %s de produtos que não mudaram: cada venda deles é contada de novo (%s)"
               % (schema, plural(d["copias"], "cópia", "cópias"), nomes["reset"]))
    if not d["fato"]:
        faltou = True
        if d["stg"]:
            falhou("%sfato_pedidos está vazia; a staging já tem %d linhas (%s)" % (schema, d["stg"], nomes["fato"]))
        else:
            falhou("%sstg_pedidos e %sfato_pedidos estão vazias (%s)" % (schema, schema, nomes["staging"]))
    if faltou:
        return None
    ate = itens_ate(cur_oltp, d["max_pedido"])
    if d["itens"] >= ate:
        passou("%sfato_pedidos tem todos os itens vendidos até a carga: %d" % (schema, d["itens"]))
    else:
        falhou("%sfato_pedidos tem %d dos %d itens vendidos até o pedido %d (%s)"
               % (schema, d["itens"], ate, d["max_pedido"], nomes["fato"]))
    oltp = soma_itens(cur_oltp, d["max_pedido"])
    if abs(float(oltp) - float(d["soma"])) < 0.01:
        passou("a soma das vendas no dimensional é igual à do transacional: %s" % d["soma"])
    else:
        # com todos os itens la, rodar o INSERT de novo nao corrige: so esvaziando
        falhou("a soma das vendas não fecha: %s no dimensional e %s no transacional (%s)"
               % (d["soma"], oltp, nomes["reset"] if d["itens"] >= ate else nomes["fato"]))
    if d["fato"] > d["itens"] and not d["copias"]:
        lembrete("a fato tem %s: alguma pessoa tem mais de uma versão na dimensão, e cada venda dela casou com todas. É o preço "
                 "de guardar histórico sem data de validade; o jornada_dados_modelagem resolve isso"
                 % plural(d["fato"] - d["itens"], "linha repetida", "linhas repetidas"))
    return d


def etapa2():
    abertos = abrir("oltp")
    if not abertos:
        return
    cur = abertos[0]
    o = retrato_oltp(cur)
    if not o["pedidos"]:
        falhou("o transacional ainda não tem pedidos: faça a etapa 1 antes (make conferir e=1)")
        return
    d = conferir_dw(cur, o, cur, "dw.", dict(
        pessoas="2.2: INSERT INTO dw.dim_pessoas", produtos="2.3: INSERT INTO dw.dim_produtos",
        staging="2.4: TRUNCATE e INSERT INTO dw.stg_pedidos", fato="2.5: INSERT INTO dw.fato_pedidos",
        reset="make reset-dw-local e refaça a etapa"))
    if d is None:
        return
    if d["max_pedido"] < o["max_pedido"]:
        lembrete("entraram pedidos no transacional depois da carga: o DW local só se atualiza quando você roda o ETL de novo")
    n = scd_feito(cur)
    if n == 2:
        passou("exercício do histórico feito: a pessoa 1 tem as duas versões na dimensão (seção 2.6)")
    elif n == 1:
        lembrete("exercício do histórico pela metade: só uma das duas versões da pessoa 1 está na dimensão (seção 2.6)")
    else:
        lembrete("o exercício do histórico da dimensão ainda não foi feito (seção 2.6)")


def etapa3():
    abertos = abrir("oltp", "dw")
    if not abertos:
        return
    oltp, dw = abertos
    o = retrato_oltp(oltp)
    if not o["pedidos"]:
        falhou("o transacional ainda não tem pedidos: faça a etapa 1 antes (make conferir e=1)")
        return
    d = conferir_dw(dw, o, oltp, "", dict(
        pessoas="3.1 e 3.4: levar stg_pessoas e o INSERT na dimensão", produtos="3.2 a 3.4: stg_produtos e o INSERT na dimensão",
        staging="3.2 e 3.3: os dois COPY", fato="3.4: INSERT INTO fato_pedidos", reset="make reset-dw e refaça a etapa"))
    if d and d["max_pedido"] < o["max_pedido"]:
        lembrete("entraram pedidos no transacional depois da carga: é o que a etapa 4 resolve com o Apache Hop")


def etapa4(estados):
    abertos = abrir("oltp", "dw")
    if not abertos:
        return
    oltp, dw = abertos
    if not hop_responde():
        falhou("o Apache Hop não respondeu (make status; ele leva cerca de 1 minuto para abrir)")
    elif estados and estados.get("hop_conexoes") != "2":
        falhou("o Apache Hop está no ar, mas sem as conexões com os dois bancos (make consertar)")
    else:
        passou("Apache Hop no ar, com as conexões para os dois bancos")
    o, d = retrato_oltp(oltp), retrato_dw(dw, "")
    if not o["novas"]:
        falhou("ainda não há movimento novo no transacional para o Hop levar (4.1: make streaming ciclos=3)")
        return
    passou("movimento novo no transacional: %s pelo streaming" % plural(o["novas"], "cliente criado", "clientes criados"))
    if not d["novas"]:
        falhou("nenhum dos clientes novos chegou ao DW: os pipelines ainda não rodaram (4.3 na interface, ou 4.4 no terminal: make hop)")
        return
    if d["copias"]:
        falhou("dim_produtos tem %s de produtos que não mudaram (make reset-dw e make hop)" % plural(d["copias"], "cópia", "cópias"))
    ate = itens_ate(oltp, d["max_pedido"])
    if d["itens"] < ate:
        falhou("o DW tem %d dos %d itens vendidos até o pedido %d: o move_pedidos rodou antes dos outros dois? "
               "(4.3: ele é sempre o último)" % (d["itens"], ate, d["max_pedido"]))
    elif abs(float(soma_itens(oltp, d["max_pedido"])) - float(d["soma"])) >= 0.01:
        falhou("a soma das vendas não fecha entre o transacional e o DW (make reset-dw e make hop)")
    else:
        passou("os pipelines levaram tudo: %d clientes novos no DW, %d itens na fato, soma igual à do transacional"
               % (d["novas"], d["itens"]))
    if d["max_pedido"] < o["max_pedido"]:
        lembrete("já entraram pedidos depois da última rodada dos pipelines (para trazer: make hop)")
    elif d["itens"] >= ate:
        passou("DW em dia com o transacional")


def etapa5():
    sessao, motivo = metabase_sessao()
    if not sessao:
        falhou("o Metabase não respondeu ou recusou o usuário padrão (make conferir e=0 mostra o motivo)")
        return
    achados = graficos(sessao)
    for nome in DASHBOARDS:
        if nome not in achados:
            falhou("não achei o dashboard %s (docs/faq.md: \"Estraguei os dashboards\")" % nome)
            continue
        ruins = [(g, e) for g, _, e in achados[nome] if e]
        vazios = [g for g, n, e in achados[nome] if not e and n == 0]
        for g, e in ruins:
            falhou("dashboard %s, gráfico \"%s\" quebrado: %s" % (nome, g, e[:110]))
        total = len(achados[nome])
        if vazios and len(vazios) * 2 > total:
            falhou("dashboard %s: %d dos %d gráficos estão sem dados (%s)" % (
                nome, len(vazios), total, "faça a etapa 1" if nome == "Transacional" else "faça a etapa 3 ou a 4"))
        elif not ruins:
            passou("dashboard %s: os %d gráficos rodam sem erro" % (nome, total))
            for g in vazios:
                lembrete("gráfico \"%s\" não tem linhas agora: pode ser normal (ele só mostra o que atende à regra dele)" % g)
    print()
    nota("Ver os gráficos e responder às perguntas do roteiro é com você: confira pela lista",
         "\"✅ Antes de seguir\", no fim dele.")


def etapa6():
    nota("Esta etapa é de leitura: as demandas são o ponto de partida da próxima disciplina, o",
         "jornada_dados_modelagem, onde você muda a modelagem e o ETL. Não há o que conferir aqui.")


# --------------------------------------------------------------------------
# make conferir e=N
# --------------------------------------------------------------------------
def cmd_conferir(e, estados):
    numero, _, titulo, arquivo = ETAPAS[e]
    print()
    print("%sConferindo a etapa %d - %s%s (%s)" % (N, numero, titulo, F, arquivo))
    print()
    if e == 0:
        etapa0(estados)
    elif e == 4:
        etapa4(estados)
    else:
        {1: etapa1, 2: etapa2, 3: etapa3, 5: etapa5, 6: etapa6}[e]()
    print()
    if falhas:
        print("%s%s a corrigir.%s O texto entre parênteses diz como resolver. Roteiro desta etapa: %s"
              % (R, plural(falhas, "item", "itens"), F, arquivo))
        print()
        return 1
    if e == 6:
        print("%sEtapa 6: nada a conferir no ambiente.%s" % (N, F))
        print()
        return 0
    final = "%s✅ Etapa %d conferida.%s" % (V, numero, F)
    if avisos:
        final += " %sVeja %s acima (⚠️).%s" % (A, "o lembrete" if avisos == 1 else "os %d lembretes" % avisos, F)
    print("%s Roteiro seguinte: %s" % (final, ETAPAS[e + 1][3]))
    print()
    return 0


# --------------------------------------------------------------------------
# make status
# --------------------------------------------------------------------------
def item(feito, texto):
    return "%s %s" % ("%s✅%s" % (V, F) if feito else "%s⬜%s" % (C, F), texto)


def cmd_status():
    oltp, dw = ligar("oltp"), ligar("dw")
    sessao, _ = metabase_sessao()
    texto = {0: "   ".join([item(oltp is not None, "transacional responde"), item(dw is not None, "dimensional responde"),
                            item(hop_responde(), "Hop responde"), item(sessao is not None, "Metabase responde")])}
    if oltp is None or dw is None or not existe(oltp, "dw.fato_pedidos") or not existe(dw, "public.fato_pedidos"):
        print("  %s0 %-12s%s  %s" % (N, "ambiente", F, texto[0]))
        print()
        print("  %sOs dois bancos precisam responder, com as tabelas do curso (make conferir e=0 diz o motivo).%s" % (A, F))
        print()
        return 0

    o, local, externo = retrato_oltp(oltp), retrato_dw(oltp, "dw."), retrato_dw(dw, "")
    feita = {}

    feita[1] = o["pedidos"] > 0
    texto[1] = item(feita[1], "histórico (%d pedidos)" % o["pedidos"] if feita[1] else "histórico")

    def dimensoes(d):
        return d["base"] >= len(BASE) and d["produtos"] >= o["produtos"] > 0

    feita[2] = feita[1] and dimensoes(local) and local["fato"] > 0
    texto[2] = "   ".join([item(dimensoes(local), "dimensões"), item(local["stg"] > 0, "staging"),
                           item(local["fato"] > 0, "fato"), item(scd_feito(oltp) == 2, "exercício do histórico")])

    feita[3] = feita[1] and dimensoes(externo) and externo["fato"] > 0
    texto[3] = "   ".join([item(externo["stg"] > 0 or feita[3], "staging"), item(dimensoes(externo), "dimensões"),
                           item(externo["fato"] > 0, "fato")])

    feita[4] = o["novas"] > 0 and externo["novas"] > 0
    texto[4] = "   ".join([item(o["novas"] > 0, "movimento novo (streaming)"), item(feita[4], "pipelines levaram ao DW")])
    if feita[4] and externo["max_pedido"] < o["max_pedido"]:
        texto[4] += "   %s(há pedidos novos no transacional: make hop)%s" % (C, F)

    texto[5] = "%sexploração: não deixa rastro (confira por make conferir e=5 e pelo fim do roteiro)%s" % (C, F)
    texto[6] = "%sleitura: não deixa rastro%s" % (C, F)

    for e, nome, _, _ in ETAPAS:
        print("  %s%d %-12s%s  %s" % (N, e, nome, F, texto[e]))
    print()
    proxima = next((e for e in sorted(feita) if not feita[e]), None)
    if proxima is None:
        print("  %s🏁 As etapas 1 a 4 estão feitas.%s Faltam as de olhar e ler, que não deixam rastro:" % (V, F))
        print("     a 5 - Dashboards (%s) e a 6 - As demandas (%s)" % (ETAPAS[5][3], FIM))
        proxima = 5
    else:
        print("  %s➡️  Continue na etapa %d - %s:%s %s" % (N, proxima, ETAPAS[proxima][2], F, ETAPAS[proxima][3]))
    print("  %sO detalhe de uma etapa, item por item: make conferir e=%d   (de 0 a 6)%s" % (C, proxima, F))
    print()
    return 0


def main():
    args = sys.argv[1:]
    if args[:1] == ["status"]:
        return cmd_status()
    if args[:1] == ["conferir"] and len(args) >= 2 and args[1].isdigit() and int(args[1]) < len(ETAPAS):
        estados = dict(p.split("=", 1) for p in args[2].split(",") if "=" in p) if len(args) > 2 else {}
        return cmd_conferir(int(args[1]), estados)
    print("uso: python tests/trilha.py status")
    print("     python tests/trilha.py conferir N [servico=estado,...]     (N de 0 a %d)" % (len(ETAPAS) - 1))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
