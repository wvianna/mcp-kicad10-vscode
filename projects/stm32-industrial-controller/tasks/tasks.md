# Tarefas — Controlador Industrial STM32

> Mantido pelo `electronics-orchestrator`. Espelha as tarefas do workspace raiz com detalhamento específico do projeto.
> Status: `PENDENTE` · `EM ANDAMENTO` · `AGUARDANDO REVISÃO` · `BLOQUEADA` · `CONCLUÍDA`

| ID | Descrição | Agente | Status | Dependências | Critério de conclusão |
|---|---|---|---|---|---|
| P-00 | Fase 0: Diagnóstico (workspace, agentes, MCP, estrutura) | orchestrator | CONCLUÍDA | — | `docs/architecture/initial-assessment.md` criado; estrutura de diretórios criada; decisões D-01..D-08 registradas |
| P-01 | Fase 1: Requisitos e arquitetura | orchestrator + component-engineer | PENDENTE | P-00 + aprovação D-01..D-08 | `requirements/requirements.md` e `requirements/design-constraints.md` preenchidos e aprovados |
| P-02 | Fase 2: Seleção de componentes | component-engineer | PENDENTE | P-01 | Comparação STM32 fundamentada; MOSFETs, reguladores, sensor e optos escolhidos; BOM preliminar em `hardware/bom/` |
| P-03 | Fase 3: Cálculos elétricos e térmicos | component-engineer | PENDENTE | P-02 | Documentos em `docs/calculations/` cobrindo todos os itens da seção 7 do memorial |
| P-04 | Fase 4: Esquemático incremental | schematic-engineer | PENDENTE | P-03 | `.kicad_sch` completo com 12 blocos; ERC executado; netlist gerada |
| P-05 | Fase 5: Revisão do esquemático | reviewer | PENDENTE | P-04 | Relatório em `docs/reviews/`; zero CRÍTICO/ALTO ou justificativa formal |
| P-06 | Fase 6: Stackup da PCB | pcb-layout + reviewer | PENDENTE | P-05 | Decisão 2×4 camadas justificada em `docs/architecture/` |
| P-07 | Fase 7: Layout e roteamento | pcb-layout-engineer | PENDENTE | P-06 | `.kicad_pcb` roteada, zonas preenchidas, DRC limpo |
| P-08 | Fase 8: Revisão da PCB | reviewer | PENDENTE | P-07 | Relatório em `docs/reviews/` |
| P-09 | Fase 9: Correções e validações | todos | PENDENTE | P-08 | ERC+DRC finais documentados |
| P-10 | Fase 10: Fabricação e documentação | documentation + pcb-layout | PENDENTE | P-09 | `hardware/fabrication/` completo; README reflete estado real |