# Instalação do acesso ao banco

Uma vez por máquina. Sem isso a skill funciona do mesmo jeito para explicar regras e fórmulas; só não confere casos reais.

Guie a pessoa um passo por vez, esperando ela confirmar. Rode você mesmo os comandos que der para rodar.

## Pré-requisitos

- **Python 3.10 ou mais novo.** Teste com `python --version` (Windows) ou `python3 --version`. Se não tiver, a pessoa instala pelo site python.org/downloads, marcando **"Add python.exe to PATH"** na primeira tela do instalador. Depois, feche e abra o Claude Code.
- **Estar na rede da Lifetime** (no escritório ou na VPN). O banco só aceita conexões de lá.
- **Conta no grupo `grp-mappi-suporte-leitura`.** Quem inclui é a TI, a pedido do Pedro.

## Instalar

```
python "<pasta da skill>/scripts/setup.py"
```

O script:
1. cria um ambiente Python só da skill em `~/.config/mappi-contexto/.venv`;
2. instala o driver da Microsoft (`mssql-python`), só com pip, sem precisar de administrador;
3. cria `~/.config/mappi-contexto/.env` com o servidor e o banco (não tem senha);
4. testa o acesso. Pode abrir o login da Microsoft no navegador: a pessoa entra com a conta da Lifetime.

## Se der erro

| Sintoma | Causa provável | O que fazer |
| --- | --- | --- |
| `python` não é reconhecido | Python não instalado ou fora do PATH | Instalar pelo python.org marcando "Add python.exe to PATH" |
| Falha no `pip install` | Rede bloqueando o PyPI ou proxy | Tentar de outra rede ou encaminhar ao Pedro |
| Login abre, mas depois "Login failed" | Conta fora do grupo de acesso | Pedir ao Pedro para incluir no grupo |
| Demora e dá timeout | Fora da rede da Lifetime | Conectar na VPN ou testar no escritório |
| Abre o navegador toda vez | O login automático pela conta do Windows não funciona nessa máquina | Normal. Para fixar o login pelo navegador, pôr `MAPPI_AUTH=interactive` no `.env` |

## Testar depois

```
python "<pasta da skill>/scripts/consulta.py" --teste
```

Deve terminar com "OK: acesso ao banco do Mappi funcionando."
