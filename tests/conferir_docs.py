# -*- coding: utf-8 -*-
"""
Confere se a documentacao e os arquivos dizem a MESMA coisa.

Ferramenta de quem MANTEM o repositorio. Roda sem banco e sem Docker:

    python3 tests/conferir_docs.py

O que e conferido:
  1. todo SQL da etapa 2 existe, igual, em datawarehouse_local.sql, e todo
     comando de la (inclusive os do exercicio comentado) aparece no roteiro;
  2. os INSERT da etapa 3 existem em datawarehouse_extern.sql;
  3. todo `make alvo` citado nos .md existe no Makefile;
  4. todo link relativo, imagem e ancora do proprio arquivo existe;
  5. o gabarito (alvos, arquivos e oferta) nao voltou ao repositorio publico.
"""
import os
import re
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R, F = "\033[92m", "\033[91m", "\033[0m"
erros = []


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as fh:
        return fh.read()


def normalizar(sql):
    sql = re.sub(r"--[^\n]*", "", sql)
    return re.sub(r"\s+", " ", sql).strip().lower()


def comandos(sql):
    return [c for c in (normalizar(p) for p in sql.split(";")) if c]


def conferir_local():
    arquivo = ler("modelagem/datawarehouse_simulator/datawarehouse_local.sql").replace("/*", "").replace("*/", "")
    do_arquivo = comandos(arquivo)
    md = ler("etapas/02_dw_local/README.md")
    do_roteiro = [c for b in re.findall(r"<!--\s*rodar:\s*oltp[^>]*-->\s*\n```sql\n(.*?)\n```", md, re.S) for c in comandos(b)]
    for c in do_roteiro:
        if c not in do_arquivo:
            erros.append("etapa 2: comando que nao esta igual em datawarehouse_local.sql:\n      %s" % c[:110])
    sem_limite = {re.sub(r" limit \d+$", "", c) for c in do_roteiro}
    for c in do_arquivo:
        if c not in do_roteiro and re.sub(r" limit \d+$", "", c) not in sem_limite:
            erros.append("datawarehouse_local.sql: comando que nao aparece na etapa 2:\n      %s" % c[:110])
    return len(do_roteiro)


def conferir_externo():
    def alvo(c):
        m = re.search(r"insert into (\w+)", c)
        return m.group(1) if m else None
    no_arquivo = {alvo(c) for c in comandos(ler("modelagem/datawarehouse_simulator/datawarehouse_extern.sql"))} - {None}
    no_roteiro = set(re.findall(r'-c "INSERT INTO (\w+)', ler("etapas/03_dw_externo/README.md")))
    if no_arquivo != no_roteiro:
        erros.append("etapa 3: INSERT do roteiro %s x datawarehouse_extern.sql %s" % (sorted(no_roteiro), sorted(no_arquivo)))
    if "truncate" in normalizar(ler("modelagem/datawarehouse_simulator/datawarehouse_extern.sql")):
        erros.append("datawarehouse_extern.sql esvazia a staging de novo: a fato ficaria vazia")
    return len(no_roteiro)


def arquivos_md():
    for pasta, _, nomes in os.walk(RAIZ):
        if ".git" in pasta.split(os.sep) or ".venv" in pasta.split(os.sep):
            continue
        for nome in nomes:
            if nome.endswith(".md"):
                yield os.path.join(pasta, nome)


def conferir_make():
    alvos = set(re.findall(r"^([a-zA-Z0-9_-]+):", ler("Makefile"), re.M))
    n = 0
    for caminho in arquivos_md():
        texto = open(caminho, encoding="utf-8").read()
        for alvo in re.findall(r"(?:`|^)make ([a-z][a-z0-9-]*)", texto, re.M):
            n += 1
            if alvo not in alvos:
                erros.append("%s: make %s nao existe no Makefile" % (os.path.relpath(caminho, RAIZ), alvo))
    return n


def ancora(titulo):
    titulo = re.sub(r"[`*]", "", titulo.strip().lower())
    titulo = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", titulo)
    return re.sub(r"[^\w\- ]", "", titulo).replace(" ", "-")


def conferir_sem_gabarito():
    """O gabarito e privado: nem os alvos, nem os arquivos, nem a oferta podem voltar."""
    for pasta, subpastas, nomes in os.walk(RAIZ):
        subpastas[:] = [s for s in subpastas if s not in (".git", ".venv", "__pycache__")]
        for nome in sorted(subpastas + nomes):
            rel = os.path.relpath(os.path.join(pasta, nome), RAIZ)
            if "gabarito" in nome.lower():
                erros.append("%s: arquivo de gabarito no publico" % rel)
            elif nome in nomes and nome.endswith((".md", ".py", ".sh")) and not rel.startswith("tests"):
                if "make gabarito" in ler(rel):
                    erros.append("%s: oferece `make gabarito`" % rel)
    for alvo in re.findall(r"^(gabarito[\w-]*):", ler("Makefile"), re.M):
        erros.append("Makefile: o alvo `make %s` voltou ao publico" % alvo)


def conferir_links():
    n = 0
    for caminho in arquivos_md():
        pasta = os.path.dirname(caminho)
        texto = open(caminho, encoding="utf-8").read()
        texto = re.sub(r"```.*?```", "", texto, flags=re.S)
        titulos = {ancora(t) for t in re.findall(r"^#+ (.+)$", texto, re.M)}
        for alvo in re.findall(r"\]\(([^)\s]+)", texto):
            if re.match(r"(https?:|mailto:)", alvo):
                continue
            n += 1
            rel = os.path.relpath(caminho, RAIZ)
            if alvo.startswith("#"):
                if unquote(alvo[1:]) not in titulos:
                    erros.append("%s: ancora quebrada -> %s" % (rel, alvo))
                continue
            if not os.path.exists(os.path.normpath(os.path.join(pasta, unquote(alvo.split("#")[0])))):
                erros.append("%s: link quebrado -> %s" % (rel, alvo))
    return n


def main():
    conferir_sem_gabarito()
    print("  SQL da etapa 2 x datawarehouse_local.sql ... %d comandos" % conferir_local())
    print("  INSERT da etapa 3 x datawarehouse_extern ... %d" % conferir_externo())
    print("  comandos make citados nos .md .............. %d" % conferir_make())
    print("  links, imagens e ancoras nos .md ........... %d" % conferir_links())
    print()
    for e in erros:
        print("  %s❌%s %s" % (R, F, e))
    if erros:
        print()
        print("%s%d divergencia(s).%s" % (R, len(erros), F))
        return 1
    print("%s✅ Documentacao e arquivos dizem a mesma coisa.%s" % (V, F))
    return 0


if __name__ == "__main__":
    sys.exit(main())
