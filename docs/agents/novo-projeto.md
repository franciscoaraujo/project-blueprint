# Passo a passo: projeto novo

Modelo para começar qualquer projeto, em qualquer linguagem. O objetivo: uma pessoa nova, ou um agente de IA, entende
o projeto, segue as regras do time e devolve o que aprender, sem depender de alguém lembrar de algo.

Regra geral: **comece pelo mínimo e cresça por necessidade.** ADR nasce de uma decisão; skill nasce de uma regra que se
repete. Não crie documento vazio "para preencher depois".

## 1. Criar o repositório a partir do modelo

1. No GitHub, abra o `project-blueprint` → **Use this template** → **Create a new repository**.
2. Nome no padrão do time; visibilidade **privada**.
3. Clone na mesma pasta dos outros repositórios do projeto (eles precisam ser irmãos para o sync e o hook).
4. Crie a branch `develop` a partir da `main`; o trabalho sai de `develop`.

## 2. O papel do projeto, antes do código

Preencha a seção **Papel do projeto** do `AGENTS.md`:
- o que o projeto faz e o que não faz;
- com quem conversa e por qual contrato;
- de quem é cada dado;
- se trata dado sensível ou dinheiro.

Se alguma resposta for uma escolha entre alternativas, ela é o ADR 0002.

## 3. Ajustar os arquivos do primeiro dia

| Arquivo | O que fazer |
|---|---|
| `AGENTS.md` | Trocar os `<...>`: build, testes, ambiente local. Apagar as linhas de instrução (`>`). |
| `README.md` | Trocar pelo README do projeto: o que é, como subir, onde está a documentação. |
| `docs/BACKLOG.md` | Os primeiros itens, com IDs. |
| `docs/adr/0001-...` | Pôr a data. Os próximos ADRs nascem das decisões. |
| `agents.config.json` | `central` = nome da pasta deste repositório. `repositorios` = os outros repositórios do projeto (vazio se for um só). |
| `docs/agents/regras-compartilhadas.md` | Trocar `<REPOSITÓRIO CENTRAL>` e os links; listar os ADRs e as skills que valem para todos. |
| `.gitignore` | Acrescentar o que for da stack. |

## 4. Um repositório ou vários

- **Um repositório só:** ele é a central e a lista `repositorios` fica vazia. O CI e o hook rodam, mas não têm o que
  conferir até entrar o segundo repositório.
- **Vários** (API, app, painel...): um deles é a central e guarda a pasta `tools/agents`. Nos outros, crie só o
  `AGENTS.md` (com a parte própria de cada um) e o `CLAUDE.md`; o resto vem da central:
  1. Acrescente o repositório em `repositorios` no `agents.config.json` da central (`pasta` e `github`).
  2. Rode na central `python -I tools/agents/sync_regras.py`. Ele grava o bloco no `AGENTS.md` do repositório e cria o
     `docs/agents/licoes.md` e o hook de sessão (`.claude/settings.json`).
  3. No CI da central: crie o segredo `REGRAS_SYNC_TOKEN`, um token fine-grained com **Contents: Read-only** nos
     outros repositórios. Pelo terminal: `gh secret set REGRAS_SYNC_TOKEN -R <dono>/<central>`. Sem o segredo, o job
     só avisa.
  4. Mande o PR de cada repositório junto com o da central e faça o merge **primeiro nos outros**, depois na central.

## 5. ADRs: quando decidir algo

Siga [`docs/adr/README.md`](../adr/README.md):
- o ADR nasce de uma decisão entre alternativas, com fonte;
- ADR aceito não se edita, um ADR novo o substitui;
- se a decisão vale para os outros repositórios, entra no bloco de regras compartilhadas.

## 6. Skills: quando a regra se repete

Siga [`skills.md`](skills.md):
- primeiro reaproveite o que existe;
- crie uma skill quando a stack, o domínio ou o tipo de tarefa pedir.

## 7. Dia a dia: o que se aprende volta para a central

1. **Aprendeu uma regra no meio de uma tarefa?**
   - Vale só para o repositório: `AGENTS.md` dele.
   - Pode valer para todos: `docs/agents/licoes.md` como `proposta`, com fonte.
2. **Contradiz uma skill ou um ADR?** Não mude o comportamento: registre a lição e avise a pessoa.
3. **Na central:** o hook de sessão e o `--licoes` mostram as propostas. A pessoa decide:
   - vira skill ou ADR, citando a lição como fonte;
   - fica só no repositório;
   - é recusada.

   Depois, marque o status na lição, que nunca é apagada.
4. **A memória do agente é pessoal e por projeto.** O que vale para o time vai para o repositório.

## 8. Checklist

- [ ] Repositório criado do modelo, privado, com `main` e `develop`.
- [ ] Papel do projeto escrito no `AGENTS.md`.
- [ ] `AGENTS.md` sem `<...>` nem linhas de instrução; `README.md`, `BACKLOG.md` e ADR 0001 ajustados.
- [ ] `agents.config.json` com a central e os outros repositórios; sync rodado.
- [ ] Segredo `REGRAS_SYNC_TOKEN` criado, se houver mais de um repositório.
- [ ] Decisões já tomadas viraram ADR, com fonte.
- [ ] O primeiro PR seguiu o fluxo: teste vermelho, branch, Summary, Evidence e Merge Danger.
