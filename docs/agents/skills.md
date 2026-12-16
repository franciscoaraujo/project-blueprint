# Skills: quando e como criar

Uma skill é um arquivo de instruções que o agente carrega quando a tarefa pede (`.claude/skills/<nome>/SKILL.md`).
ADR guarda **uma decisão**; skill guarda **como fazer bem um tipo de tarefa que se repete**.

## Quando criar

- **Primeiro reaproveite:** se já existe uma skill que cobre a tarefa (neste projeto ou na central), aponte para ela
  em vez de copiar o texto.
- **Crie** quando o mesmo tipo de tarefa pede sempre as mesmas regras e elas não cabem numa skill existente: outra
  stack (Node, Java, C++, Android), outro domínio ou outro tipo de trabalho (testes, migrations, integrações).
- **Não crie** para uma regra só: ela vai no `AGENTS.md` ou num ADR.

## Como escrever

- O que fazer e o que **não** fazer, sempre com o porquê e um exemplo concreto (de preferência do próprio código).
- Aponte os ADRs em que a skill se apoia, em vez de repetir a decisão.
- Curta e direta: o agente lê a skill inteira a cada uso.
- Lição promovida a skill cita a lição como fonte.

## Modelo

Crie `.claude/skills/<nome>/SKILL.md`:

```markdown
---
name: <nome-em-kebab-case>
description: <quando usar, em uma frase com as palavras que a tarefa costuma ter (o agente decide por ela)>
---

# <Título>

## Antes de começar
- Leia: <ADRs e documentos>.

## Regras
- **<Regra>.** <Por quê.> Exemplo: <...>
- **Não <faça X>.** <O que quebra.>

## Como provar que está certo
- <O teste ou a verificação esperada.>
```
