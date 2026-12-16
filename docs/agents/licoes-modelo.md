# Lições para as regras compartilhadas

Caminho de volta das regras: o que um agente (ou uma pessoa) aprende numa tarefa **neste repositório** e que pode
valer para os outros. As regras compartilhadas moram no repositório central (skills, ADRs); este arquivo é a caixa de
entrada delas. Na central, o `python -I tools/agents/sync_regras.py --licoes` lista o que está proposto aqui, e o hook
de início de sessão de lá avisa o agente.

## Quando registrar

- Descobriu, no meio da tarefa, uma regra que **não está** nas skills nem nos ADRs e que valeria também para outro
  repositório: registre aqui com status `proposta`.
- Vale só para este repositório: escreva no `AGENTS.md` daqui, fora do bloco de regras compartilhadas, e não registre
  aqui.
- Contradiz uma skill ou um ADR: **não mude o comportamento**. Registre aqui como `proposta` e avise a pessoa. A
  decisão sai como ADR novo na central, que substitui o antigo e guarda o histórico.
- A memória do agente (por exemplo, a do Claude Code) é pessoal e separada por projeto: não chega aos outros
  repositórios nem às outras pessoas. Regra do time vai para o repositório.

## Formato

Uma seção por lição, a mais nova em cima. A fonte é obrigatória: sem ela, ninguém consegue conferir a regra depois.

```markdown
### AAAA-MM-DD: <a regra em uma frase>
- **Status:** proposta
- **Fonte:** <PR, commit, item do backlog ou incidente onde apareceu>
- **Regra:** <o que fazer ou não fazer, com o exemplo concreto>
- **Por quê:** <o que quebra sem ela>
- **Vale para:** <repositórios ou fluxos>
```

Ao decidir na central, troque o status aqui (no mesmo par de PRs) e nunca apague a lição:

- `promovida: <ADR NNNN | skill <nome>> (<PR>)`
- `só deste repositório: movida para o AGENTS.md (<PR>)`
- `recusada: <motivo> (<PR>)`

## Lições
