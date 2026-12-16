# Decisões (ADRs)

Cada ADR (*Architecture Decision Record*) registra **uma** decisão: o contexto, o que ficou decidido e as
consequências. É a memória das decisões do projeto, versionada junto com o código e lida antes de mudar o que ela
cobre.

## Quando criar

- **Crie** quando escolher entre alternativas e alguém poderia, sem saber o porquê, "corrigir" a escolha depois.
- **Não crie** para o que o código ou o framework já deixa óbvio.

## Regras

- **Numeração sequencial** (`NNNN-assunto.md`), nunca reaproveitada.
- **Imutável depois de aceito.** Mudou a decisão? Escreva um ADR novo que **substitui** o antigo. No antigo, só o status
  muda (`substituído pelo ADR NNNN`); o texto fica, para o histórico mostrar o que valia e por quê.
- **Fonte obrigatória:** o item do backlog, o PR, o incidente ou a lição (`docs/agents/licoes.md`) que levou à decisão.
- **ADR que vale para outros repositórios:** atualize a lista em `docs/agents/regras-compartilhadas.md` e rode
  `python -I tools/agents/sync_regras.py` (o CI acusa se ficar para trás).

## Modelo

```markdown
# ADR NNNN: <a decisão em uma frase>

- **Status:** proposto | aceito (AAAA-MM-DD) | substituído pelo ADR NNNN (AAAA-MM-DD)
- **Itens:** <IDs do backlog>
- **Fonte:** <PR, incidente ou lição que levou à decisão>
- **Substitui:** <ADR NNNN, se for o caso>
- **Depende de:** <ADRs>

## Contexto
<o problema, com o caso concreto que o mostrou>

## Decisão
<o que passa a valer>

## Consequências
<o que melhora, o que fica mais difícil, o que precisa mudar em outros lugares>

## Alternativas descartadas
<o que foi considerado e por que não>
```

## Índice

| ADR | Decisão | Status |
|---|---|---|
| [0001](0001-registrar-decisoes-em-adr.md) | Decisões ficam em ADRs, versionados com o código | aceito |
