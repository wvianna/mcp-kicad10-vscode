# Tarefas ativas

> Mantido **apenas** pelo `electronics-orchestrator`. Sem diário de conversa.
> Status: `PENDENTE` · `EM ANDAMENTO` · `BLOQUEADA` · `CONCLUÍDA` · `NÃO VALIDADO`

| ID | Descrição | Agente responsável | Status | Dependências | Próxima ação |
|---|---|---|---|---|---|
| T-001 | Fase 0: Diagnóstico do workspace, agentes e recursos MCP | electronics-orchestrator | CONCLUÍDA | — | — |
| T-002 | Fase 1: Requisitos e arquitetura do controlador STM32 | electronics-orchestrator | CONCLUÍDA | T-001 | `docs/architecture/decisions.md` criado; D-01..D-08 aprovadas pelo usuário (2026-12-08, anotações em `initial-assessment.md` §6) |
| T-003 | Fase 2: Seleção e justificativa de componentes (MCU, MOSFETs, reguladores, sensor, opto) | electronics-component-engineer | CONCLUÍDA (com condições) | T-002 | `component-selection.md` + revisão `docs/reviews/T-003-bom-review.md` (APROVADO COM CONDIÇÕES: 4 ALTO, 6 MÉDIO); condições resolvidas na Fase 3 (A-01..A-04) |
| T-004 | Fase 3: Cálculos elétricos e térmicos + BOM consolidada | electronics-component-engineer + documentation + reviewer | CONCLUÍDA | T-003 | `docs/calculations/01–04.md` (A-01..A-04 resolvidos); BOM consolidada `hardware/bom/bom-preliminar.md` (32 linhas) revisada em `docs/reviews/T-004-bom-consolidada-review.md` — APROVADO COM CONDIÇÕES (0 CRÍTICO, 0 ALTO, 3 MÉDIO R-01..R-03 corrigidos, 4 BAIXO); R-04 sinalizado; R-05..R-07 não bloqueiam Fase 4 |
| T-005 | Fase 4: Esquemático incremental (12 blocos) | schematic-engineer | EM ANDAMENTO | T-004 | Usuário aprovou scaffold + bloco a bloco (2026-12-08). Entradas: `handoffs/archive/T-004-delivery.md` (nets, sequência de entrada, valores fechados) + `hardware/bom/bom-preliminar.md` |
| T-006 | Fase 5: Revisão independente do esquemático | electronics-reviewer | PENDENTE | T-005 | Relatório em `docs/reviews/`, correções até zero CRÍTICO/ALTO |
| T-007 | Fase 6: Definição da PCB (stackup 2 vs 4 camadas) | pcb-layout-engineer + electronics-reviewer | PENDENTE | T-006 | Justificativa de stackup em `docs/architecture/` |
| T-008 | Fase 7: Layout e roteamento da PCB | pcb-layout-engineer | PENDENTE | T-007 | `.kicad_pcb` completo, DRC limpo |
| T-009 | Fase 8: Revisão independente da PCB | electronics-reviewer | PENDENTE | T-008 | Relatório em `docs/reviews/` |
| T-010 | Fase 9: Correções e validações finais (ERC+DRC) | schematic-engineer + pcb-layout-engineer + electronics-reviewer | PENDENTE | T-009 | ERC/DRC documentados |
| T-011 | Fase 10: Documentação e pacote de fabricação | electronics-documentation + pcb-layout-engineer | PENDENTE | T-010 | Gerbers, drill, BOM, README, handoffs arquivados |
