# project-blueprint

Modelo de repositório para começar qualquer projeto, em qualquer linguagem, já com a **governança de agentes de IA e
do time**:
- onde ficam as decisões e as regras;
- como elas chegam a todos os repositórios do projeto;
- como o que se aprende numa tarefa volta para a fonte.

Não tem código de aplicação nem regra de domínio. Cada projeto põe as próprias regras dentro desta estrutura.

## Como usar

1. **Use this template** → **Create a new repository** (privado).
2. Siga [`docs/agents/novo-projeto.md`](docs/agents/novo-projeto.md). O checklist no fim diz o que trocar.
3. Substitua este README pelo do projeto.

## O que vem pronto

| Caminho | Para quê |
|---|---|
| `AGENTS.md` (+ `CLAUDE.md`) | Fonte única de instruções para pessoas e agentes (Claude, Codex, Gemini...). Esqueleto para preencher. |
| `docs/adr/` | Decisões (ADRs): regras, modelo, índice e o ADR 0001 (decisões ficam em ADRs). |
| `docs/agents/skills.md` | Quando criar uma skill e como escrevê-la (modelo de `SKILL.md`). |
| `docs/agents/regras-compartilhadas.md` | O bloco que os outros repositórios do projeto recebem, só com links para a central. |
| `docs/agents/licoes-modelo.md` | O caminho de volta: formato das lições propostas por cada repositório. |
| `docs/agents/novo-projeto.md` | Passo a passo e checklist. |
| `docs/BACKLOG.md` | O que falta e o que foi feito, com IDs. |
| `agents.config.json` | Quem é a central e quais são os outros repositórios do projeto. |
| `tools/agents/sync_regras.py` | Grava o bloco, cria as lições e o hook que faltarem, confere (`--check`), lista as lições (`--licoes`) e resume para o hook (`--sessao`). Só biblioteca padrão do Python 3.10+. |
| `.claude/settings.json` | Hook de início de sessão do Claude Code: avisa bloco velho e lições em aberto; calado quando está tudo em dia. |
| `.github/workflows/regras-compartilhadas.yml` | CI: testa o script e confere os outros repositórios (segredo `REGRAS_SYNC_TOKEN`). |
| `.gitattributes`, `.gitignore` | Quebras LF nos arquivos comparados; segredos e build fora do git. |

## Como funciona

```
                 central (este repositório)
        ADRs · skills · regras-compartilhadas.md
                │                        ▲
   sync_regras  │ bloco (só links)       │ --licoes
                ▼                        │
   outro repositório: AGENTS.md + docs/agents/licoes.md
                ▲
   CI (--check) e hook de sessão (--sessao) avisam quando algo fica para trás
```

- **Ida:** a regra muda na central; o sync atualiza o bloco nos outros repositórios; o CI e o hook acusam quem ficar
  para trás.
- **Volta:** o agente aprende algo num repositório e propõe em `licoes.md`, com a fonte. Na central, a pessoa decide:
  - vira skill ou ADR;
  - fica só no repositório;
  - é recusada.

  Nada vira regra sem decisão humana.
- **Histórico:** ADR não se edita; um ADR novo o substitui. Lição não se apaga, só muda de status.

## Testes do mecanismo

```bash
python -I -m unittest discover -s tools/agents -v
```

## Melhorias no modelo

O **Use this template** copia os arquivos uma vez só, e o projeto criado não fica ligado ao modelo. Uma melhoria aqui
(no script, por exemplo) chega aos projetos existentes copiando o arquivo, num PR em cada central. Por isso, mudanças no
script precisam manter a compatibilidade com o `agents.config.json`.
