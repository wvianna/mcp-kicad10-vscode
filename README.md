# Equipe multiagente de engenharia eletrônica — KiCad + MCP

Workspace de desenvolvimento de **esquemáticos eletrônicos e PCBs no KiCad 10**, operado por uma equipe de seis agentes do GitHub Copilot que executam o trabalho pelas ferramentas do **KiCAD-MCP-Server** (MCP, 263 ferramentas registradas).

Objetivo: transformar requisitos elétricos em projeto pronto para fabricação — com seleção de componentes justificada, esquemático validado por ERC, PCB validada por DRC, revisão técnica independente e documentação rastreável — mantendo o consumo de contexto baixo.

O runbook de instalação/operação do servidor MCP está em [`README-KiCAD-MCP-SERVER.md`](./README-KiCAD-MCP-SERVER.md).

---

## 1. Arquitetura multiagente

```mermaid
flowchart TB
    U[Usuário] --> O["electronics-orchestrator<br/>tasks/ + handoffs/"]
    O --> E[Especialista responsável]
    E --> R["electronics-reviewer<br/>somente leitura"]
    R -->|"CRÍTICO/ALTO"| E
    R -->|"aprovado"| D[electronics-documentation]
    D --> F[Consolidação e handoff]
```

Especialistas: `electronics-component-engineer`, `schematic-engineer`, `pcb-layout-engineer` e `electronics-documentation`.

Princípio: **cada agente conhece apenas o necessário para sua responsabilidade**. O orquestrador vê o estado geral, não os detalhes de implementação. Continuidade entre sessões fica em arquivos (`tasks/`, `handoffs/`), nunca no histórico da conversa.

| Agente (`.github/agents/`) | Responsabilidade | Ferramentas |
|---|---|---|
| `electronics-orchestrator` | Interpreta o pedido, decompõe, delega, controla tarefas e handoffs, aciona a revisão, pede aprovação humana | `read`, `search`, `edit`, `execute`, `agent`, `todo` |
| `electronics-component-engineer` | Requisitos elétricos, seleção/dimensionamento, datasheets, BOM preliminar, riscos elétricos | `read`, `search`, `edit`, `web`, `todo` + ferramentas de catálogo/datasheet do MCP |
| `schematic-engineer` | `.kicad_sch`, símbolos, conectividade, ERC, netlist | `read`, `search`, `edit`, `execute`, `todo`, `kicad/*` |
| `pcb-layout-engineer` | `.kicad_pcb`: camadas, regras, footprints, roteamento, cobre, DRC, fabricação | `read`, `search`, `edit`, `execute`, `todo`, `kicad/*` |
| `electronics-reviewer` | Revisão independente; classifica CRÍTICO/ALTO/MÉDIO/BAIXO; não corrige | `read`, `search`, `execute`, `todo`, `kicad/*` (só leitura) |
| `electronics-documentation` | README, arquitetura, decisões, BOM consolidada, relatórios, índice de datasheets, diagramas Mermaid | `read`, `search`, `edit`, `todo` |

Fronteiras duras: o orquestrador não faz trabalho técnico; o esquemático não edita PCB; o PCB não edita esquemático; o revisor não escreve em nenhum arquivo.

## 2. Instruções compartilhadas

| Arquivo | Aplicação | Conteúdo |
|---|---|---|
| `.github/instructions/project-rules.instructions.md` | Sob demanda (referência explícita dos agentes) | economia de contexto, leitura seletiva, segurança, Git, comunicação, rastreabilidade, handoff |
| `.github/instructions/kicad.instructions.md` | `applyTo` dos arquivos `.kicad_pro/.kicad_sch/.kicad_pcb/.kicad_sym/.kicad_mod/.kicad_dru/.kicad_wks` | papéis dos arquivos, esquemático, bibliotecas, ERC, DRC, BOM, fabricação, uso do MCP |

Não há instrução específica de PCB carregada em trabalho de esquemático: o `applyTo` só a ativa quando o arquivo KiCad correspondente entra em contexto.

## 3. Estrutura de diretórios

```text
.github/
  agents/           6 perfis .agent.md
  instructions/     project-rules + kicad
  skills/           skills existentes (LaTeX, monografia, SDD) — não fazem parte desta equipe
docs/
  architecture/     arquitetura eletrônica, decisions.md, mcp-kicad.md (diagramas Mermaid inline)
  bom/              BOM consolidada
  reviews/          relatórios de revisão
  datasheets/       INDEX.md com links e resumos
  memorial.txt      briefing original da equipe
handoffs/
  HANDOFF-TEMPLATE.md
  active/           handoffs em aberto
  archive/          handoffs concluídos (nunca apagados)
tasks/
  tasks.md          tarefas ativas
  backlog.md        atividades futuras
KiCAD-MCP-Server/   clone do servidor MCP (gitignorado)
.vscode/mcp.json    definição do servidor MCP `kicad`
```

Diretórios de `docs/` são criados na primeira necessidade real; não há stubs vazios.

Diagramas de arquitetura, alimentação, interfaces e fluxo de revisão são escritos em **Mermaid inline** pelo `electronics-documentation` (convenção completa em `.github/agents/electronics-documentation.agent.md`). Diagrama divergente do estado real conta como documentação incorreta.

## 4. Requisitos de software

| Componente | Versão validada |
|---|---|
| KiCad + `kicad-cli` | 10.0.8 |
| Python (`KICAD_PYTHON`) | `.venv` do `KiCAD-MCP-Server` (3.14.4) |
| Node.js / npm | 22.23.5 / 10.9.9 |
| KiCAD-MCP-Server | 2.10.0 (protocolo `2025-06-18`) |
| Freerouting | 2.6.0 (`~/.kicad-mcp/freerouting.jar`, Java 25) |
| VS Code + GitHub Copilot (agentes customizados e MCP) | — |

## 5. Configuração MCP

`.vscode/mcp.json` define o servidor **`kicad`** (stdio, `node KiCAD-MCP-Server/dist/index.js`, `KICAD_AUTO_LAUNCH=false`). Os agentes que usam MCP declaram `kicad/*`; o agente de componentes declara ferramentas específicas de catálogo/datasheet.

Se o servidor aparecer com outro nome no seu ambiente, ajuste a entrada `tools:` dos agentes para `<nome>/*`.

Ferramentas, separação leitura/escrita, ferramentas destrutivas e limitações: [`docs/architecture/mcp-kicad.md`](./docs/architecture/mcp-kicad.md).

## 6. Como usar

1. Abra o seletor de agentes do Copilot Chat e escolha **`electronics-orchestrator`**.
2. Descreva o objetivo (ex.: "placa de aquisição com ESP32-C3, entrada 12 V, 4 saídas digitais 24 V, alimentação por buck").
3. O orquestrador cria/atualiza `tasks/tasks.md` e delega. Você pode também acionar um especialista direto (ex.: `electronics-reviewer` sobre um esquemático existente).
4. Aprove o que for pedido (sobrescrita, exclusão, operações destrutivas, `git push`).
5. Ao fim, peça: "consolide e atualize a documentação".

Para retomar em outra sessão: "continue a tarefa T-00X — leia o handoff ativo".

## 7. Fluxo operacional

1. O orquestrador interpreta o pedido e atualiza `tasks/tasks.md`.
2. Um agente especializado implementa via MCP.
3. `electronics-reviewer` reexecuta as verificações de forma independente.
4. Achados CRÍTICO/ALTO voltam ao responsável; depois, nova revisão.
5. `electronics-documentation` atualiza texto e diagramas.
6. Handoff (se atravessar sessão) e consolidação final.

Uma tarefa só é `CONCLUÍDA` com evidência: saída real de ERC/DRC/export, achados de revisão resolvidos e documentação atualizada.

## 8. Handoff entre sessões

Modelo: [`handoffs/HANDOFF-TEMPLATE.md`](./handoffs/HANDOFF-TEMPLATE.md) (identificação, objetivo, contexto mínimo, arquivos, concluídas/pendentes, decisões, validações, problemas, próxima ação, restrições).

Regras: origem grava; destino lê antes de começar; não repetir o que está concluído; concluído vai para `handoffs/archive/`; nada é apagado; tarefa trivial encerrada na mesma sessão não gera handoff.

## 9. Gestão de tarefas

`tasks/tasks.md` — apenas ID, descrição, agente responsável, status, dependências e próxima ação. `tasks/backlog.md` — atividades futuras. Ambos são escritos somente pelo orquestrador e não funcionam como diário.

## 10. Revisão técnica

`electronics-reviewer` é independente de quem implementou, reexecuta as verificações e **não corrige**. Relatório em tabela com severidade e evidência:

- **CRÍTICO** — risco de falha, dano ou não funcionamento.
- **ALTO** — problema técnico relevante.
- **MÉDIO** — inconsistência a corrigir.
- **BAIXO** — organização/documentação.

## 11. Controle de versão

- `git status --short` antes de qualquer escrita relevante; alteração não commitada do usuário é intocável.
- Versionados: `.kicad_pro`, `.kicad_sch`, `.kicad_pcb`, `.kicad_sym`, `.kicad_mod`, `.kicad_dru`, `.kicad_wks`, bibliotecas próprias, BOM, docs e configurações.
- Ignorados: `*-backups/`, `*_autosave-*`, `*-save.kicad_*`, `*.bak`, `*.rpt`, `*.erc`, `~*.lck`, `.kicad_prl`, `fp-info-cache`, Gerbers/Drill/posição (`.gbr`, `.drl`, `.pos`, `gerbers/`), ambientes virtuais, `node_modules`, caches.
- Sem `git push`, release ou alteração de histórico remoto sem autorização.

## 12. Limitações conhecidas

- `KiCAD-MCP-Server/` é clone externo gitignorado; não é versionado neste repositório.
- Zona fill pelo backend SWIG pode causar segfault — usar `refill_zones` com o KiCad aberto (IPC).
- Backend SWIG exige reload manual da UI do KiCad; IPC sincroniza ao vivo.
- `delete_trace` cai para SWIG no backend IPC; `add_copper_keepout` é IPC-only.
- Detalhes e demais limitações: [`docs/architecture/mcp-kicad.md`](./docs/architecture/mcp-kicad.md) §5.

## 13. Estado atual da implementação

| Item | Estado |
|---|---|
| 6 perfis de agente em `.github/agents/` | IMPLEMENTADO |
| Instruções compartilhadas (`project-rules`, `kicad`) | IMPLEMENTADO |
| `handoffs/` (template, active, archive) | IMPLEMENTADO |
| `tasks/tasks.md` + `tasks/backlog.md` | IMPLEMENTADO |
| Documentação MCP com ferramentas reais | IMPLEMENTADO |
| `.gitignore` adequado a KiCad | IMPLEMENTADO (acréscimo; conteúdo anterior preservado) |
| README | IMPLEMENTADO |
| Projeto KiCad neste workspace | **PENDENTE** — nenhum `.kicad_pro/.kicad_sch/.kicad_pcb` existe ainda (T-001) |
| Validação dos agentes em execução real (delegação ponta a ponta) | **NÃO VALIDADO** |
