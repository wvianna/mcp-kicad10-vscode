---
description: "Use when: qualquer agente da equipe de engenharia eletrônica for planejar ou executar trabalho neste repositório. Define economia de contexto, leitura seletiva, segurança nas modificações, controle de versão, rastreabilidade e regras de handoff."
---

# Regras do projeto

## 1. Economia de contexto
1. **Nível 1 — estado:** `tasks/tasks.md` + handoff ativo. Nada mais.
2. **Nível 2 — atividade:** objetivo, entregável, dependências, restrições.
3. **Nível 3 — arquivos:** só os diretamente envolvidos e suas dependências imediatas.
4. **Nível 4 — referências:** datasheets, bibliotecas e docs técnicas apenas sob demanda.

Regras:
- Não leia o repositório inteiro nem faça `find`/`grep` recursivo sem alvo definido.
- Pare de ler assim que tiver informação suficiente para agir com segurança.
- Não repita análise de arquivo que não mudou.
- Não carregue datasheet completo para responder uma dúvida pontual: busque o parâmetro.
- Prefira citar caminho + linha a copiar conteúdo para o handoff.
- O histórico da conversa não é fonte de continuidade: `tasks/` e `handoffs/` são.

## 2. Leitura seletiva de arquivos
- Use `grep_search`/`file_search` para localizar antes de abrir.
- Abra faixas de linha amplas o suficiente para não precisar reler em sequência.
- Neste workspace, `KiCAD-MCP-Server/` é clone externo gitignorado: consulte só quando o trabalho for sobre o servidor.

## 3. Segurança nas modificações
Antes de qualquer escrita relevante:
1. `git status --short` e `git diff -- <arquivo>` do que pretende alterar.
2. Se houver alteração não commitada do usuário no mesmo arquivo, **pare** e reporte.
3. Altere em blocos pequenos e verificáveis.
4. Depois de alterar, rode a verificação correspondente (ERC, DRC, export, validação de esquema).

Nunca, sem autorização explícita: sobrescrever arquivo existente, excluir arquivo, `git push`, release, alterar histórico remoto, mudar `.vscode/mcp.json`.

## 4. Controle de versão
- Preserve `.kicad_pro`, `.kicad_sch`, `.kicad_pcb`, `.kicad_sym`, `.kicad_mod`, `.kicad_dru`, `.kicad_wks` no versionamento.
- Backups, autosave, locks, relatórios de ERC/DRC e saídas de fabricação são descartáveis (ver `.gitignore`).
- Um commit por mudança lógica; mensagem dizendo o que mudou no circuito/placa, não "update".

## 5. Comunicação entre agentes
- Especialistas retornam resultado + evidência; não editam `tasks/`.
- O orquestrador é o único que escreve `tasks/tasks.md`, `tasks/backlog.md` e decide que uma tarefa fechou.
- Resultado sem evidência (chamada/ferramenta + saída real) não é resultado.

## 6. Rastreabilidade
- Toda decisão técnica relevante gera registro em `docs/architecture/decisions.md` (contexto → decisão → consequência).
- Todo achado de revisão cita evidência e severidade.
- Diagramas são documentação: escritos em Mermaid inline pelo `electronics-documentation` e atualizados no mesmo commit que altera o circuito, a placa ou o texto correspondente.
- Números (tensão, corrente, temperatura, preço) precisam de origem; sem origem: `PENDENTE DE VALIDAÇÃO`.

## 7. Preservação do trabalho do usuário
- Arquivos do usuário são intocáveis fora do escopo declarado da tarefa.
- Não reformate arquivos alheios à tarefa.
- Não reescreva `README-KiCAD-MCP-SERVER.md` nem conteúdo de `KiCAD-MCP-Server/`.

## 8. Handoff
- Modelo: `handoffs/HANDOFF-TEMPLATE.md`.
- Criar em `handoffs/active/` só quando a tarefa atravessar sessões ou trocar de agente no meio.
- O agente de destino lê o handoff **antes** de começar e não repete o que já está concluído.
- Concluído: mover para `handoffs/archive/`. Nunca apagar.
- Não criar handoff para tarefa trivial já encerrada.
