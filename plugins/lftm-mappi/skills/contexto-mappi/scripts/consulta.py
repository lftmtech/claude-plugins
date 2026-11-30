#!/usr/bin/env python3
"""Consulta somente leitura às views do schema `suporte` do banco do Mappi.

Login pela conta Microsoft (Entra ID) de quem está usando: primeiro tenta o modo
integrado (conta do Windows, sem tela); se não der, abre o login da Microsoft no
navegador. Não existe senha de banco em lugar nenhum.

Uso:
    python consulta.py --teste                 # confere instalação e acesso
    python consulta.py --views                 # lista as views e colunas
    python consulta.py "SELECT ... FROM suporte.mappas WHERE ..."
    python consulta.py --limite 1000 "SELECT ..."   # listas maiores (máx. 2000)

Travas (além da permissão do banco, que só libera SELECT no schema suporte):
- só aceita SELECT / WITH; recusa qualquer comando de escrita ou administração;
- só aceita objetos do schema `suporte`;
- limita o número de linhas devolvidas (padrão 200, máximo 2000).

Configuração opcional (variável de ambiente ou arquivo .env em
~/.config/mappi-contexto/.env):
    MAPPI_SERVER=sql-mappi-prd-brs-01.database.windows.net
    MAPPI_DATABASE=db-mappi-prd
    MAPPI_AUTH=auto | integrated | interactive
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

# Nome antigo da skill mantido de propósito: evita reinstalar (ver setup.py).
CONFIG_DIR = Path.home() / ".config" / "mappi-contexto"
VENV_DIR = CONFIG_DIR / ".venv"
DEFAULTS = {
    "MAPPI_SERVER": "sql-mappi-prd-brs-01.database.windows.net",
    "MAPPI_DATABASE": "db-mappi-prd",
    "MAPPI_AUTH": "auto",
}
LIMITE_PADRAO, LIMITE_MAX = 200, 2000

PROIBIDOS = re.compile(
    r"\b(insert|update|delete|merge|drop|alter|create|truncate|exec|execute|grant|revoke|deny|"
    r"backup|restore|dbcc|shutdown|kill|openrowset|opendatasource|openquery|bulk|into|"
    r"sp_\w+|xp_\w+|waitfor|reconfigure|use)\b",
    re.IGNORECASE,
)


def venv_python() -> Path:
    return VENV_DIR / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def garantir_ambiente() -> None:
    """Reexecuta no venv da skill quando o driver não está no Python atual."""
    try:
        import mssql_python  # noqa: F401
        return
    except ImportError:
        pass
    py = venv_python()
    if py.exists() and Path(sys.executable).resolve() != py.resolve():
        sys.exit(subprocess.call([str(py), __file__, *sys.argv[1:]]))
    sys.exit(
        "ERRO_INSTALACAO: o driver do banco não está instalado. Rode uma vez:\n"
        f'  python "{Path(__file__).with_name("setup.py")}"'
    )


def carregar_config() -> dict[str, str]:
    cfg = dict(DEFAULTS)
    env_file = CONFIG_DIR / ".env"
    if env_file.exists():
        for linha in env_file.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\s*([A-Z_]+)\s*=\s*(.*?)\s*$", linha)
            if m and not linha.lstrip().startswith("#"):
                cfg[m.group(1)] = m.group(2).strip('"').strip("'")
    cfg.update({k: v for k, v in os.environ.items() if k.startswith("MAPPI_")})
    return cfg


# Funções de tabela permitidas depois de FROM/JOIN/APPLY (sem schema).
FUNCOES_TABELA = {"openjson", "string_split"}
# Palavras que encerram a lista de tabelas de um FROM (os JOINs fazem parte dela).
FIM_DO_FROM = {"where", "group", "order", "having", "union", "except", "intersect", "option", "for"}
NOME = r"\w+(?:\s*\.\s*\w+)*"


# Comentário, texto ('...'), [nome] ou "nome", lidos da esquerda para a direita
# numa passada só: assim um -- dentro de um texto ou um ' dentro de [nome] não
# confunde a análise.
_TRECHOS = re.compile(
    r"--[^\n]*|/\*.*?\*/|'(?:[^']|'')*'|\[(?:[^\]]|\]\])*\]|\"(?:[^\"]|\"\")*\"",
    re.S,
)


def _trocar_trecho(m: re.Match) -> str:
    t = m.group(0)
    if t.startswith(("--", "/*")):
        return " "
    if t.startswith("'"):
        return "''"
    # [db-mappi-prd] vira db_mappi_prd: continua sendo um nome, e não é "suporte".
    return re.sub(r"\W", "_", t[1:-1]) or "_"


def _normalizar(sql: str) -> str:
    """Versão só para a análise: sem comentários e textos, [nome] vira nome.

    Nunca é esta versão que vai para o banco (ela perde os textos dos filtros).
    """
    return _TRECHOS.sub(_trocar_trecho, sql)


def _bloquear(motivo: str) -> None:
    raise ValueError(f"BLOQUEADO: {motivo}")


def validar(sql: str) -> str:
    """Recusa o que não for leitura das views do schema suporte; devolve a original.

    Lista do que passa (o resto é recusado): objetos `suporte.<view>`, nomes de
    CTE, subconsultas e as funções de FUNCOES_TABELA. A permissão do banco é a
    trava principal; esta é a segunda camada e por isso erra para o lado de recusar.
    """
    corpo = _normalizar(sql).strip().rstrip(";").strip()
    if re.search(r"['\"\[]|/\*", corpo.replace("''", "")):
        _bloquear("texto, nome ou comentário sem fechamento.")
    if ";" in corpo:
        _bloquear("só uma consulta por vez.")
    if not re.match(r"(?is)^(select|with)\b", corpo):
        _bloquear("só consultas de leitura (SELECT) são permitidas.")
    if m := PROIBIDOS.search(corpo):
        _bloquear(f"comando não permitido ({m.group(0).upper()}).")
    # Nome com 3 ou mais partes (banco.schema.objeto) em qualquer lugar.
    if m := re.search(r"\b\w+\s*\.\s*\w+\s*\.\s*\w+", corpo):
        _bloquear(f"'{m.group(0)}': use só suporte.<view>, sem nome de banco.")
    # Função com schema (ex.: sys.fn_x(...)) em qualquer lugar.
    if m := re.search(r"\b\w+\s*\.\s*\w+\s*\(", corpo):
        _bloquear(f"'{m.group(0)}': função fora do permitido.")

    nomes_cte = ctes(corpo)
    for m in re.finditer(rf"(?i)\b(?:from|join|apply)\s+(?!\()({NOME})(\s*\()?", corpo):
        partes = [p.strip().lower() for p in m.group(1).split(".")]
        eh_funcao = m.group(2) is not None
        if eh_funcao:
            if len(partes) == 1 and partes[0] in FUNCOES_TABELA:
                continue
            _bloquear(f"'{m.group(1)}': função fora do permitido.")
        if len(partes) == 1 and partes[0] in nomes_cte:
            continue
        if len(partes) != 2 or partes[0] != "suporte":
            _bloquear(f"'{m.group(1)}' não é uma view do schema suporte. "
                      "Use só suporte.<view> (veja --views).")
    if _tem_virgula_no_from(corpo):
        _bloquear("junção por vírgula (FROM a, b) não é aceita; use JOIN.")
    # Vai para o banco a consulta original, com os textos dos filtros.
    return sql.strip()


def _tem_virgula_no_from(corpo: str) -> bool:
    """True se algum FROM lista tabelas separadas por vírgula, no mesmo nível."""
    tokens = re.findall(r"\(|\)|,|\w+", corpo.lower())
    for i, tok in enumerate(tokens):
        if tok != "from":
            continue
        nivel = 0
        for t in tokens[i + 1:]:
            if t == "(":
                nivel += 1
            elif t == ")":
                nivel -= 1
                if nivel < 0:
                    break
            elif nivel == 0 and (t in FIM_DO_FROM):
                break
            elif nivel == 0 and t == ",":
                return True
    return False


def ctes(corpo: str) -> set[str]:
    return {n.lower() for n in re.findall(r"(?i)(?:with|,)\s*(\w+)\s+as\s*\(", corpo)}


def conectar(cfg: dict[str, str]):
    import mssql_python

    # Sem "Connection Timeout" na string: o mssql-python 1.19 recusa a chave
    # ("Connection string parsing failed"). O tempo limite vai em timeout=.
    base = (
        f"Server=tcp:{cfg['MAPPI_SERVER']},1433;Database={cfg['MAPPI_DATABASE']};"
        "Encrypt=yes;TrustServerCertificate=no;"
    )
    modos = {
        "integrated": ["ActiveDirectoryIntegrated"],
        "interactive": ["ActiveDirectoryInteractive"],
    }.get(cfg["MAPPI_AUTH"].lower(), ["ActiveDirectoryIntegrated", "ActiveDirectoryInteractive"])
    erros = []
    for modo in modos:
        try:
            return mssql_python.connect(base + f"Authentication={modo};", timeout=30)
        except Exception as e:  # noqa: BLE001
            erros.append(f"{modo}: {str(e).splitlines()[0][:300]}")
    raise ConnectionError("ERRO_CONEXAO\n" + "\n".join(erros))


def imprimir(cols: list[str], linhas: list, truncado: bool, limite: int) -> None:
    def fmt(v):
        if v is None:
            return ""
        return str(v).replace("|", "/").replace("\n", " ")

    print("|".join(cols))
    for row in linhas:
        print("|".join(fmt(v) for v in row))
    print(f"\n({len(linhas)} linhas{'; LIMITE ATINGIDO, há mais linhas' if truncado else ''}"
          f"{'' if not truncado else f' (limite {limite})'})")


def main(argv: list[str]) -> int:
    garantir_ambiente()
    limite = LIMITE_PADRAO
    if "--limite" in argv:
        i = argv.index("--limite")
        valor = argv[i + 1] if i + 1 < len(argv) else ""
        if not valor.isdigit() or int(valor) < 1:
            print(f"ERRO_USO: --limite precisa de um número de 1 a {LIMITE_MAX}.", file=sys.stderr)
            return 2
        limite = min(int(valor), LIMITE_MAX)
        argv = argv[:i] + argv[i + 2:]

    cfg = carregar_config()
    if argv == ["--teste"]:
        sql = "SELECT COUNT(*) AS mappas FROM suporte.mappas"
    elif argv == ["--views"]:
        sql = ("SELECT TABLE_NAME AS view_name, STRING_AGG(COLUMN_NAME, ', ') "
               "WITHIN GROUP (ORDER BY ORDINAL_POSITION) AS colunas "
               "FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_SCHEMA = 'suporte' "
               "GROUP BY TABLE_NAME ORDER BY TABLE_NAME")
    elif len(argv) == 1:
        try:
            sql = validar(argv[0])
        except ValueError as e:
            print(e, file=sys.stderr)
            return 2
    else:
        print(__doc__, file=sys.stderr)
        return 2

    try:
        con = conectar(cfg)
    except ConnectionError as e:
        print(e, file=sys.stderr)
        print("Confira: está na rede da Lifetime? A conta está no grupo "
              "grp-mappi-suporte-leitura?", file=sys.stderr)
        return 3

    try:
        cur = con.cursor()
        cur.execute(sql)
        cols = [c[0] for c in cur.description]
        linhas = cur.fetchmany(limite + 1)
    except Exception as e:  # noqa: BLE001
        # Mensagem curta e estável (ex.: "Invalid object name 'suporte.x'"), sem traceback.
        print(f"ERRO_CONSULTA: {str(e).splitlines()[0][:500]}", file=sys.stderr)
        return 4
    finally:
        con.close()

    truncado = len(linhas) > limite
    imprimir(cols, linhas[:limite], truncado, limite)
    if argv == ["--teste"]:
        print("OK: acesso ao banco do Mappi funcionando.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
