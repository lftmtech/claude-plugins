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


def validar(sql: str) -> str:
    """Recusa o que não for leitura das views do schema suporte."""
    sem_comentarios = re.sub(r"--[^\n]*|/\*.*?\*/", " ", sql, flags=re.S)
    sem_textos = re.sub(r"'(?:[^']|'')*'", "''", sem_comentarios)
    corpo = sem_textos.strip().rstrip(";").strip()
    if ";" in corpo:
        raise ValueError("BLOQUEADO: só uma consulta por vez.")
    if not re.match(r"(?is)^(select|with)\b", corpo):
        raise ValueError("BLOQUEADO: só consultas de leitura (SELECT) são permitidas.")
    if m := PROIBIDOS.search(corpo):
        raise ValueError(f"BLOQUEADO: comando não permitido ({m.group(0).upper()}).")
    # Objetos depois de FROM/JOIN/APPLY. Funções (seguidas de "(", ex.: OPENJSON) passam.
    objetos = re.findall(r"(?i)\b(?:from|join|apply)\s+(\[?\w+\]?(?:\.\[?\w+\]?)?)(?![\w\].])(?!\s*\()", corpo)
    for obj in objetos:
        partes = [p.strip("[]").lower() for p in obj.split(".")]
        if partes[0] in {"select", "("} or (len(partes) == 1 and partes[0] in ctes(corpo)):
            continue
        if len(partes) != 2 or partes[0] != "suporte":
            raise ValueError(
                f"BLOQUEADO: '{obj}' não é uma view do schema suporte. "
                "Use só suporte.<view> (veja --views)."
            )
    return corpo


def ctes(corpo: str) -> set[str]:
    return {n.lower() for n in re.findall(r"(?i)(?:with|,)\s*(\w+)\s+as\s*\(", corpo)}


def conectar(cfg: dict[str, str]):
    import mssql_python

    base = (
        f"Server=tcp:{cfg['MAPPI_SERVER']},1433;Database={cfg['MAPPI_DATABASE']};"
        "Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;"
    )
    modos = {
        "integrated": ["ActiveDirectoryIntegrated"],
        "interactive": ["ActiveDirectoryInteractive"],
    }.get(cfg["MAPPI_AUTH"].lower(), ["ActiveDirectoryIntegrated", "ActiveDirectoryInteractive"])
    erros = []
    for modo in modos:
        try:
            return mssql_python.connect(base + f"Authentication={modo};")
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
        limite = min(int(argv[i + 1]), LIMITE_MAX)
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

    cur = con.cursor()
    cur.execute(sql)
    cols = [c[0] for c in cur.description]
    linhas = cur.fetchmany(limite + 1)
    truncado = len(linhas) > limite
    imprimir(cols, linhas[:limite], truncado, limite)
    if argv == ["--teste"]:
        print("OK: acesso ao banco do Mappi funcionando.")
    con.close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
