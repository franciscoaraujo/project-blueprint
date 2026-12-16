## Regras compartilhadas (fonte: <REPOSITÓRIO CENTRAL>)

As regras transversais deste projeto ficam num lugar só, o repositório central. **Não copie o texto delas para cá:
aponte.** Uma cópia envelhece sem ninguém perceber. Na máquina, os repositórios são irmãos (`../<central>/`); fora
dela, use os links do GitHub.

- **Decisões (ADRs):** `../<central>/docs/adr/` ou [GitHub](<link para docs/adr da central>):
  - <NNNN>: <a decisão em uma frase>.
- **Skills:** `../<central>/.claude/skills/` (`<nome>`: <quando usar>).
- **Mudou uma regra destas?** O PR é na central; depois, `python -I tools/agents/sync_regras.py` de lá atualiza este
  bloco em todos os repositórios. O CI da central acusa quem ficar para trás, e o hook de início de sessão daqui avisa
  quando este bloco está velho.
- **Aprendeu uma regra no meio de uma tarefa aqui?** Se pode valer para os outros repositórios, registre em
  [`docs/agents/licoes.md`](docs/agents/licoes.md) deste repositório, com status `proposta` e a fonte (PR, commit,
  incidente). Se vale só para este repositório, escreva no `AGENTS.md` daqui, fora deste bloco. Se contradiz uma skill
  ou um ADR, não mude o comportamento: registre e avise a pessoa. A memória do agente é pessoal e por projeto, não
  chega aos outros: regra do time vai para o repositório.
