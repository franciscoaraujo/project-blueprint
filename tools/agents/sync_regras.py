"""Regras compartilhadas entre os repositórios de um projeto: leva o bloco da central e traz as lições de volta.

O projeto tem um repositório **central** (onde moram as skills, os ADRs e o bloco de regras) e, opcionalmente, outros
repositórios que seguem as mesmas regras. Quem é a central e quem são os outros está em `agents.config.json`, na raiz
da central. Este script mora na central.

Ida (central -> repositórios): o AGENTS.md de cada repositório recebe o bloco de `bloco` entre marcadores, só com links
para a central (nada de copiar o texto das regras). O sync também cria, se faltar, o arquivo de lições e o hook de
início de sessão do Claude Code.

Volta (repositórios -> central): o que um agente aprende num repositório e pode valer para todos fica proposto no
arquivo de lições daquele repositório; `--licoes` lista as propostas em aberto para a pessoa decidir se viram skill ou
ADR na central.

Uso (repositórios irmãos na mesma pasta):
    python -I tools/agents/sync_regras.py              # grava o bloco e cria o que faltar
    python -I tools/agents/sync_regras.py --check      # só confere; sai com 1 se algum está desatualizado
    python -I tools/agents/sync_regras.py --licoes     # lista as lições propostas
    python -I tools/agents/sync_regras.py --sessao [--repo <pasta>]
        # resumo para o hook de início de sessão: não grava, nunca falha, fica calado quando está tudo em dia
    --repos-dir <pasta com os repositórios>   --config <agents.config.json>
"""
import argparse
import json
import pathlib
import re
import sys

AQUI = pathlib.Path(__file__).resolve().parents[2]

HOOK_SATELITE = {
    "hooks": {
        "SessionStart": [{
            "matcher": "startup|resume",
            "hooks": [{
                "type": "command",
                "command": "python -I ../{central}/tools/agents/sync_regras.py --sessao --repo {pasta} 2>/dev/null || true",
                "timeout": 30,
            }],
        }]
    }
}


def ler(arquivo: pathlib.Path) -> str:
    """Texto com quebras LF: no Windows, o checkout com core.autocrlf traz CRLF, e isso não é bloco velho."""
    return arquivo.read_text(encoding="utf-8").replace("\r\n", "\n")


def carregar_config(caminho: pathlib.Path) -> dict:
    cfg = json.loads(ler(caminho))
    cfg.setdefault("bloco", "docs/agents/regras-compartilhadas.md")
    cfg.setdefault("licoes", "docs/agents/licoes.md")
    cfg.setdefault("licoes_modelo", "docs/agents/licoes-modelo.md")
    cfg.setdefault("repositorios", [])
    if not cfg.get("central"):
        raise SystemExit(f"{caminho}: falta o campo 'central' (nome da pasta do repositório central)")
    return cfg


def marcadores(central: str, bloco: str) -> tuple[str, str]:
    inicio = (f"<!-- regras-compartilhadas:inicio. Gerado a partir de {central}/{bloco} por "
              "tools/agents/sync_regras.py; não edite aqui. -->")
    return inicio, "<!-- regras-compartilhadas:fim -->"


def com_bloco(atual: str, novo: str, inicio: str, fim: str) -> str:
    """AGENTS.md com o bloco novo: troca o que está entre os marcadores ou, sem eles, acrescenta no fim."""
    i, f = atual.find(inicio[:40]), atual.find(fim)
    if i >= 0 and f > i:
        inicio_linha = atual.rfind("\n", 0, i) + 1
        return atual[:inicio_linha] + novo + atual[f + len(fim):]
    return atual.rstrip("\n") + "\n\n" + novo + "\n"


def licoes_em_aberto(texto: str) -> list[str]:
    """Títulos das lições com status "proposta" (seções "### ..." com uma linha "- **Status:** ...")."""
    texto = re.sub(r"^```.*?^```", "", texto, flags=re.M | re.S)  # o exemplo do formato não é lição
    abertas = []
    for secao in re.split(r"^### ", texto, flags=re.M)[1:]:
        status = re.search(r"^- \*\*Status:\*\*\s*(.+)$", secao, flags=re.M)
        if status and status.group(1).strip().lower().startswith("proposta"):
            abertas.append(secao.splitlines()[0].strip())
    return abertas


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    modo = ap.add_mutually_exclusive_group()
    modo.add_argument("--check", action="store_true", help="só confere, não grava")
    modo.add_argument("--licoes", action="store_true", help="lista as lições propostas pelos repositórios")
    modo.add_argument("--sessao", action="store_true", help="resumo para o hook de início de sessão; nunca falha")
    ap.add_argument("--config", type=pathlib.Path, default=AQUI / "agents.config.json")
    ap.add_argument("--repos-dir", type=pathlib.Path, default=AQUI.parent,
                    help="pasta com os repositórios irmãos (padrão: a pasta da central)")
    ap.add_argument("--repo", action="append", help="confere só este repositório (nome da pasta; pode repetir)")
    args = ap.parse_args(argv)

    try:
        cfg = carregar_config(args.config)
        central = cfg["central"]
        inicio, fim = marcadores(central, cfg["bloco"])
        novo = f"{inicio}\n{ler(AQUI / cfg['bloco']).strip()}\n{fim}"
    except (OSError, ValueError, SystemExit) as erro:
        if args.sessao:
            return 0
        print(f"ERRO    {erro}")
        return 2

    pastas = [r["pasta"] for r in cfg["repositorios"]]
    desconhecidos = set(args.repo or []) - set(pastas)
    if desconhecidos:
        print(f"ERRO    fora do agents.config.json: {', '.join(sorted(desconhecidos))}")
        return 0 if args.sessao else 2

    problemas, avisos = 0, []
    for pasta in args.repo or pastas:
        raiz = args.repos_dir / pasta
        agents, licoes, hook = raiz / "AGENTS.md", raiz / cfg["licoes"], raiz / ".claude" / "settings.json"

        if args.licoes or args.sessao:
            for titulo in licoes_em_aberto(ler(licoes)) if licoes.exists() else []:
                avisos.append(f"LIÇÃO   {pasta}: {titulo} (em {pasta}/{cfg['licoes']})")
            if args.licoes:
                continue

        if not agents.exists():
            avisos.append(f"FALTA   {pasta}: sem AGENTS.md (crie um, com o CLAUDE.md apontando para ele)")
            problemas += 1
            continue
        atual = ler(agents)
        desejado = com_bloco(atual, novo, inicio, fim)
        faltas = [nome for nome, arq in (("lições", licoes), ("hook de sessão", hook)) if not arq.exists()]

        if desejado == atual and not faltas:
            if not args.sessao:
                print(f"ok      {pasta}")
        elif args.check or args.sessao:
            if desejado != atual:
                avisos.append(f"VELHO   {pasta}: bloco de regras compartilhadas desatualizado ou ausente")
            for nome in faltas:
                avisos.append(f"FALTA   {pasta}: sem {nome}")
            problemas += 1
        else:
            if desejado != atual:
                agents.write_text(desejado, encoding="utf-8", newline="\n")
                print(f"gravado {pasta}")
            if not licoes.exists():
                licoes.parent.mkdir(parents=True, exist_ok=True)
                licoes.write_text(ler(AQUI / cfg["licoes_modelo"]), encoding="utf-8", newline="\n")
                print(f"criado  {pasta}/{cfg['licoes']}")
            if not hook.exists():
                hook.parent.mkdir(parents=True, exist_ok=True)
                texto = json.dumps(HOOK_SATELITE, indent=2, ensure_ascii=False)
                hook.write_text(texto.replace("{central}", central).replace("{pasta}", pasta) + "\n",
                                encoding="utf-8", newline="\n")
                print(f"criado  {pasta}/.claude/settings.json (hook de sessão)")

    if args.sessao:
        if avisos:
            print(f"Regras compartilhadas (central: {central}):")
            print("\n".join(f"  {a}" for a in avisos))
            if any(not a.startswith("LIÇÃO") for a in avisos):
                print(f"  Para acertar: `python -I tools/agents/sync_regras.py` em {central}, e um PR por repositório."
                      " Até lá, valem as regras da central, não a cópia velha.")
            if any(a.startswith("LIÇÃO") for a in avisos):
                print(f"  Lição proposta: mostre à pessoa e decida com ela se vira skill ou ADR em {central}"
                      " (com a lição como fonte), se fica só no repositório, ou se é recusada.")
        return 0
    for a in avisos:
        print(a)
    if args.licoes and not avisos:
        print("nenhuma lição proposta em aberto")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
