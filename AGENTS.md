# AGENTS.md: <NOME DO PROJETO>

Instruções para qualquer agente de IA (Claude, GPT/Codex, Gemini e outros) e para pessoas novas no projeto. É a fonte
única: `CLAUDE.md` e `GEMINI.md` só apontam para cá.

> Criado a partir do `project-blueprint`. Troque os `<...>` e apague as linhas de instrução (as que começam com `>`).
> Passo a passo completo: [`docs/agents/novo-projeto.md`](docs/agents/novo-projeto.md).

<Uma frase: o que o sistema faz e para quem. Stack principal.>

## Papel do projeto

> Responda antes do código. Se alguma resposta for uma escolha entre alternativas, ela é o primeiro ADR.

- **Faz:** <...>
- **Não faz:** <o que parece ser dele, mas é de outro sistema>
- **Conversa com:** <sistema> por <API, fila, arquivo, protocolo>
- **Dados:** <o que guarda e quem é o dono de cada dado>
- **Dado sensível ou dinheiro:** <sim ou não. Se sim, quais regras valem (ADRs, skills)>

## Antes de mexer no código

Leia a regra que cobre a sua tarefa:

- **Decisão já tomada:** [`docs/adr/`](docs/adr/). Não contrarie um ADR. Se a tarefa pede isso, pare e avise a
  pessoa.
- **Tarefa recorrente com regras próprias:** skills em `.claude/skills/` (ver [`docs/agents/skills.md`](docs/agents/skills.md)).
- **O que falta fazer e o que já foi feito:** [`docs/BACKLOG.md`](docs/BACKLOG.md). Cite o ID em commits e PRs.

## Build e testes

> Comandos exatos, versão da linguagem e dependências externas (banco, fila, Docker).

- Build: `<comando>`
- Testes: `<comando>`
- Pré-requisitos: <...>

## Como entregar uma mudança

1. **Teste vermelho primeiro:** escreva o teste que reproduz o problema e confirme que ele falha antes de corrigir.
2. Uma **branch por correção**, a partir de `develop` (`fix/<id>-<assunto>`, `feat/<assunto>`, `docs/<assunto>`).
3. Commits em português, no formato `tipo(escopo): descrição (IDs)`, com o porquê no corpo.
4. **PR para `develop`** com Summary, Evidence (antes e depois) e Merge Danger (one-way ou two-way, blast radius),
   mais um comentário com os pontos para revisão e o que ficou fora.
5. **Merge commit**, e a branch fica.
6. Marque o que foi feito no `docs/BACKLOG.md`; registre decisão como ADR novo.

## Regras compartilhadas e lições

Este repositório é a **central** das regras do projeto: skills, ADRs e o bloco de
[`docs/agents/regras-compartilhadas.md`](docs/agents/regras-compartilhadas.md). Os outros repositórios do projeto,
listados em [`agents.config.json`](agents.config.json), não copiam o texto: recebem o bloco, só com links para cá,
gravado pelo `tools/agents/sync_regras.py`.

- Mudou uma skill, criou ou substituiu um ADR: ajuste o bloco se o resumo mudou e rode
  `python -I tools/agents/sync_regras.py` (repositórios irmãos na mesma pasta). Mande o PR de cada repositório junto.
- `--check` só confere. Roda no CI (`.github/workflows/regras-compartilhadas.yml`) e, resumido, no início de cada
  sessão do Claude Code (`.claude/settings.json`).
- **Caminho de volta:** o que se aprende num repositório e pode valer para todos fica proposto no
  `docs/agents/licoes.md` dele ([modelo](docs/agents/licoes-modelo.md)). O `--licoes` lista as propostas, e o hook de
  sessão avisa: mostre à pessoa e decida com ela. Nunca apague uma lição; ADR muda por substituição
  ([`docs/adr/README.md`](docs/adr/README.md)).
- Regra que só vale para um repositório fica no `AGENTS.md` dele, fora do bloco.
- A memória do agente é pessoal e separada por projeto. O que vale para o time vai para o repositório.

## Ambiente local

> Portas, variáveis de ambiente, usuário de teste e como subir as dependências.

- **Segredos:** nunca versionados. Use variáveis de ambiente ou um arquivo ignorado pelo git, e deixe um `*.example`
  com os nomes.

## Armadilhas conhecidas

> O que já fez alguém perder tempo. Uma linha cada, com a causa e o que fazer.
