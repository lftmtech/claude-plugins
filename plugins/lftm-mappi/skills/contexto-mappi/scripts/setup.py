#!/usr/bin/env python3
"""Instala o acesso da skill contexto-mappi ao banco do Mappi (uma vez por máquina).

O que faz:
1. cria um ambiente Python só da skill em ~/.config/mappi-contexto/.venv
   (fora da pasta do plugin, para sobreviver a atualizações);
2. instala o driver oficial da Microsoft (mssql-python) e o azure-identity,
   só com pip: não precisa de ODBC nem de permissão de administrador;
3. cria ~/.config/mappi-contexto/.env com servidor e banco (sem senha: o login
   é pela conta Microsoft);
4. testa o acesso.

Uso (Windows: `python`; macOS/Linux: `python3`):
    python setup.py
"""
from __future__ import annotations

import subprocess
import sys
import venv
from pathlib import Path

# Pasta mantida com o nome antigo da skill (mappi-contexto) para não obrigar
# quem já instalou a reinstalar. Se mudar aqui, mude também em consulta.py.
CONFIG_DIR = Path.home() / ".config" / "mappi-contexto"
VENV_DIR = CONFIG_DIR / ".venv"
ENV_FILE = CONFIG_DIR / ".env"
AQUI = Path(__file__).resolve().parent
ENV_MODELO = """# Acesso da skill contexto-mappi ao banco do Mappi.
# Não há senha: o login é pela sua conta Microsoft da Lifetime.
MAPPI_SERVER=sql-mappi-prd-brs-01.database.windows.net
MAPPI_DATABASE=db-mappi-prd
# auto = tenta a conta do Windows e, se não der, abre o login no navegador
MAPPI_AUTH=auto
"""


def main() -> int:
    if sys.version_info < (3, 10):
        print("ERRO: precisa de Python 3.10 ou mais novo (python.org/downloads).")
        return 1

    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    py = VENV_DIR / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
    if not py.exists():
        print("1/4 Criando o ambiente da skill...")
        venv.EnvBuilder(with_pip=True).create(VENV_DIR)
    else:
        print("1/4 Ambiente já existe.")

    print("2/4 Instalando o driver do banco (pode levar 1 minuto)...")
    r = subprocess.run([str(py), "-m", "pip", "install", "-q", "--upgrade",
                        "-r", str(AQUI / "requirements.txt")])
    if r.returncode != 0:
        print("ERRO: a instalação do driver falhou. Veja a mensagem acima.")
        return 1

    if not ENV_FILE.exists():
        ENV_FILE.write_text(ENV_MODELO, encoding="utf-8")
        print(f"3/4 Configuração criada em {ENV_FILE}")
    else:
        print(f"3/4 Configuração já existe em {ENV_FILE}")

    print("4/4 Testando o acesso (pode abrir o login da Microsoft no navegador)...")
    r = subprocess.run([str(py), str(AQUI / "consulta.py"), "--teste"])
    if r.returncode == 0:
        print("\nPronto! A skill já consegue consultar o banco do Mappi.")
    else:
        print("\nA instalação terminou, mas o acesso ao banco ainda não funcionou.\n"
              "Confira: você está na rede da Lifetime? Sua conta está no grupo "
              "grp-mappi-suporte-leitura? Se continuar, fale com o Pedro.")
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
