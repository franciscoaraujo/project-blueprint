# ADR 0001: decisões ficam em ADRs, versionados com o código

- **Status:** aceito (<AAAA-MM-DD: data em que o projeto nasceu>)
- **Fonte:** `project-blueprint`

## Contexto

Decisões tomadas em conversa, chat ou na memória de um agente se perdem. Meses depois, uma pessoa ou um agente de IA
"corrige" uma escolha feita de propósito, ou a mesma discussão é refeita do zero. A memória do agente é pessoal e
separada por projeto: não chega ao time.

## Decisão

Toda decisão que escolhe entre alternativas vira um ADR em `docs/adr/`, no formato de [`README.md`](README.md), com
fonte. ADR aceito não se edita; uma mudança é um ADR novo que substitui o antigo. O `AGENTS.md` manda ler os ADRs
antes de mexer no que eles cobrem, e o agente para e avisa quando uma tarefa contraria um ADR.

## Consequências

- O porquê das escolhas fica junto com o código e passa pelo mesmo PR.
- Custa alguns minutos por decisão, e é preciso disciplina para não criar ADR do óbvio.
- Repositórios que seguem estas regras recebem a lista de ADRs pelo bloco de regras compartilhadas.

## Alternativas descartadas

- **Wiki ou documento externo:** fica fora do PR e envelhece separado do código.
- **Só a memória do agente:** é pessoal e não tem revisão.
