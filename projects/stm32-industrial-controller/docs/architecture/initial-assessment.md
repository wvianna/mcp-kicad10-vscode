# Fase 0 — Diagnóstico Inicial: Controlador Industrial STM32

**Data:** 2026-12-08
**Escopo:** Diagnóstico e planejamento. Nenhuma escrita em `.kicad_sch`/`.kicad_pcb`.
**Coordenação:** `electronics-orchestrator`

---

## 1. Estado inicial do workspace

### 1.1 Raiz do workspace

`/home/william/git/mcp-kicad10-vscode`

### 1.2 Pasta do projeto

`projects/stm32-industrial-controller/` **não existia** — criada nesta Fase 0.

### 1.3 Estado do git (verificado em 2026-12-08)

```text
 M .gitignore
 D docs/memorial.txt
?? .github/agents/
?? .github/instructions/
?? README.md
?? docs/architecture/
?? docs/memorial-agents.md
?? docs/memorial-prompt-test.md
?? handoffs/
?? tasks/
```

Arquivos não commitados do usuário — **intocáveis** (`.gitignore` modificado, memorial apagado, diversos untracked).

### 1.4 Ferramentas de sistema verificadas

| Item | Valor |
|---|---|
| `kicad` | `/usr/bin/kicad` — versão 10.0.8 |
| `kicad-cli` | `/usr/bin/kicad-cli` — versão 10.0.8 |
| KiCad em execução | Sim (PID 160943, projeto de exemplo `projeto-kicad-exemplo-qwen4.0`) |

---

## 2. Agentes identificados

Definições em `.github/agents/`:

| Agente | Papel no projeto |
|---|---|
| `electronics-orchestrator` | Coordenação, delegação, integração (este agente) |
| `electronics-component-engineer` | Seleção/dimensionamento de componentes, BOM preliminar, cálculos |
| `schematic-engineer` | `.kicad_sch`, conectividade, ERC |
| `pcb-layout-engineer` | `.kicad_pcb`, footprints, roteamento, DRC, fabricação |
| `electronics-reviewer` | Revisão independente com severidade |
| `electronics-documentation` | README, arquitetura, decisões, BOM final, relatórios, Mermaid |

**Limitação de delegação identificada:** os subagentes disponíveis para execução nesta sessão são `Electronics-component-engineer`, `Electronics-documentation`, `Electronics-reviewer`, `Pcb-layout-engineer` e `Schematic-engineer`. Não existe subagente `electronics-orchestrator` — o orquestrador opera como agente principal da sessão. Isso é suficiente para o fluxo completo do memorial.

---

## 3. Recursos MCP disponíveis (KiCad)

Fonte: `docs/architecture/mcp-kicad.md` (validado em 2026-12-08) + `KiCAD-MCP-Server/docs/TOOL_INVENTORY.md` v2.10.0.

### 3.1 Servidor

| Item | Valor |
|---|---|
| Servidor | `kicad` — stdio, `node KiCAD-MCP-Server/dist/index.js` v2.10.0 |
| Ferramentas | 263 registradas, 260 expostas |
| Backend | `swig` (API pcbnew) padrão; `ipc` quando KiCad está aberto |
| KiCad | 10.0.8 |
| Freerouting | 2.6.0 |

### 3.2 Capacidades relevantes para este projeto (todas confirmadas na documentação interna)

- **Projeto KiCad:** `create_project`, `open_project`, `save_project`, `get_project_info`.
- **Esquemático (escrita incremental):** `create_schematic`, `add_schematic_component`, `batch_add_and_connect`, `add_schematic_wire`, `add_schematic_net_label`, `annotate_schematic`, `run_erc`, `generate_netlist`, `export_schematic_svg/pdf`.
- **PCB:** `set_board_size`, `add_board_outline`, `place_component`, `route_trace`, `add_via`, `add_zone`, `set_design_rules`, `run_drc`, `get_drc_violations`, `refill_zones`.
- **Autoset de roteamento:** `autoroute` (Freerouting), `export_dsn`, `import_ses`.
- **Exportação fabricação:** `export_gerbers`, `export_drill`, `export_position_file`, `export_bom`, `export_sch_bom`.
- **Bibliotecas:** `list_symbol_libraries`, `search_symbols`, `get_symbol_info`, `list_library_symbols`, `create_footprint`, `create_symbol`.
- **Datasheets/JLCPCB:** `get_datasheet_url`, `enrich_datasheets`, `search_jlcpcb_parts`, `suggest_jlcpcb_alternatives`.
- **UI:** `launch_kicad_ui`, `check_kicad_ui`, `kicad_gui_screenshot`, `get_backend_state`.

### 3.3 Recursos MCP ausentes / limitações

| Limitação | Impacto | Mitigação |
|---|---|---|
| Backend SWIG exige reload manual da UI; IPC sincroniza ao vivo | Visualização em tempo real só com KiCad aberto via IPC | Manter KiCad aberto durante trabalho no esquemático; `kicad_gui_screenshot` para verificação |
| Zone fill via SWIG pode segfault | Preenchimento de zonas de cobre | Usar `refill_zones` com KiCad aberto (backend IPC) |
| IPC não implementa tudo (`delete_trace` cai para SWIG) | Operações destrutivas podem falhar | Evitar deleções; planejar o layout corretamente desde o início |
| `sync_schematic_to_board` com substituição de footprints recusado sem `dryRun` quando placa aberta no KiCad | Sync esquema→placa | Fazer sync com `dryRun` primeiro, ou placa fechada |
| Sem SPICE/simulação embutida | Análise térmica/elétrica limitada | `simulation/` com cálculo documentado; revisão independente obrigatória |
| Normas IPC (IPC-2152, IPC-2221 etc.) não acessíveis integralmente | Conformidade não declarável | Registrar limitação em `docs/ipc/`; usar valores conservadores documentados |
| Sem acesso a protótipo físico | Funcionamento não comprovável | Distinguir claramente validação automatizada × ensaio físico em toda documentação |

### 3.4 Integração com GUI do KiCad

Existe (`launch_kicad_ui`, `check_kicad_ui`, `kicad_gui_tree`, `kicad_gui_click`, `kicad_gui_screenshot`). **Não declarar "visualização em tempo real"**: sincronização é via IPC com KiCad aberto; com SWIG é necessário reload manual. Documentar em cada bloco.

---

## 4. Estrutura de diretórios criada

```text
projects/stm32-industrial-controller/
├── requirements/          # requirements.md, design-constraints.md (Fase 1)
├── hardware/
│   ├── schematic/         # .kicad_sch (Fase 4)
│   ├── pcb/               # .kicad_pcb, .kicad_pro (Fase 7)
│   ├── libraries/         # bibliotecas próprias do projeto
│   ├── fabrication/       # gerbers, drill, BOM, position (Fase 10)
│   └── bom/               # BOM preliminar (Fase 2)
├── docs/
│   ├── architecture/      # Este documento + decisions.md (Fase 1+)
│   ├── calculations/      # Cálculos elétricos/térmicos (Fase 3)
│   ├── datasheets/        # Referências externas
│   ├── ipc/               # Registro de normas aplicáveis e limitações
│   └── reviews/           # Relatórios do electronics-reviewer
├── simulation/            # Notas de simulação/ensaios (sem SPICE nativo)
├── tests/                 # Procedimentos de bancada/HIL
├── handoffs/
│   ├── active/
│   └── archive/
└── tasks/
    ├── tasks.md
    └── backlog.md
```

`README.md` e `.gitignore` do projeto serão criados pelo `electronics-documentation` quando houver conteúdo real (Fase 1), não nesta fase de diagnóstico.

---

## 5. Proposta de arquitetura eletrônica inicial

> **Proposta para aprovação** — nenhuma decisão é definitiva antes da Fase 2 (componentes) e Fase 3 (cálculos).

### 5.1 Blocos funcionais

```mermaid
graph TB
    J1[Conector 24V<br/>proteções + fusível + TVS] --> PWR[DC/DC 24V→5V<br/>buck isolation optional]
    PWR --> LDO[3.3V LDO / buck]
    PWR --> OUT1[Canal PWM 1<br/>high-side MOSFET 5A]
    PWR --> OUT2[Canal PWM 2<br/>high-side MOSFET 5A]
    LDO --> MCU[STM32<br/>USB-C + SWD]
    MCU --> I2C[BME280<br/>I2C pull-ups]
    DI1[Entrada digital isolada 1] --> MCU
    DI2[Entrada digital isolada 2] --> MCU
    MCU --> PWM1[PWM CH1]
    MCU --> PWM2[PWM CH2]
    PWM1 --> OUT1
    PWM2 --> OUT2
```

### 5.2 Decisões iniciais propostas (pendentes de justificativa técnica na Fase 2)

| Item | Proposta inicial | Justificativa preliminar |
|---|---|---|
| MCU | **STM32G474RET6** (LQFP64) | USB nativo (DFU/bootloader ROM), múltiplos timers avançados (TIM1/TIM2/TIM4/TIM8 com PWM complementar e deadtime), ADCs rápidos (5×12bit 2.5MSPS), comparadores, HRTIM para controle de fonte. LQFP64 viável para montagem manual e IPC-7351. 512 KB flash / 128 KB RAM. Custo moderado. **Comparação F4/H5 obrigatória na Fase 2.** |
| USB | USB-C com CC pull-downs (Rd 5.1 kΩ) + ESD (USBLC6-2SC6) | Bootloader STM32 ROM (AN2606) permite DFU via USB sem ST-Link. ESD obrigatório em campo industrial. |
| SWD | Header 2x5 pitch 1.27mm (SWDIO, SWCLK, NRST, 3V3, GND) | Independente da USB. ST-Link compatível. |
| Canal PWM | High-side N-MOSFET (24V/5A) com driver de gate dedicado (ex.: LM5140 ou similar), flyback diode, TVS, snubber | High-side facilita carga aterrada; driver garante Vgs suficiente e speed. 5A contínuos exigem Rds(on) baixo (<10 mΩ) e thermal design. |
| MOSFET candidates | Vishay SiR620DP / Infineon BSC010N04NS / similar logic-level | Verificar SOA, Rds(on) @ Vgs=4.5V/10V, thermal resistance, custo, JLCPCB availability na Fase 2. |
| Sensor | BME280 em I2C (ADDR baixo → 0x76), pull-ups 4.7 kΩ, desacoplamento 100 nF + 10 µF | I2C consome menos pinos. Afastar do MOSFETs e reguladores. |
| Entradas digitais | Optoacoplador AC/DC entrada (ex.: PC817 ou ILD213T) com resistor de entrada dimensionado para 24V, proteção TVS, filtro RC | Isolamento galvânico real: atenção ao ground split e distância de creepage/clearance. |
| Alimentação | 24V→5V buck (ex.: LM5164 / TPS54260), 5V→3.3V buck ou LDO. Fusível resetável em cada rail. | Buck para 5V (eficiência); LDO só se corrente 3.3V < 500 mA. |
| Camadas PCB | **Avaliar 4 camadas** (Signal-GND-Power-Signal) vs 2 camadas com pours | 2×5A + switchers + EMI → 4 camadas provavelmente necessário. Decisão na Fase 6 após layout inicial. |

### 5.3 Riscos técnicos identificados

| # | Risco | Severidade | Mitigação |
|---|---|---|---|
| R-01 | Dissipação térmica dos MOSFETs em 5A contínuos pode exigir heatsink ou cobre excessivo | ALTO | Cálculo térmico rigoroso (IPC-2152); considerar paralleling ou MOSFET com menor Rds(on) |
| R-02 | Isolamento galvânico nas entradas digitais pode ser apenas parcial se ground split for mal planejado | ALTO | Revisão independente específica para isolamento; creepage ≥ 3 mm (IEC 61010 presumido) |
| R-03 | Zona fill via SWIG pode segfault durante desenvolvimento da PCB | MÉDIO | Sempre manter KiCad aberto (IPC) quando preencher zonas |
| R-04 | STM32G474 em LQFP64 pode não ter GPIOs suficientes para todos os periféricos | MÉDIO | Mapear pinos na Fase 2 antes do esquemático; alternativa: LQFP100 ou STM32G474VET6 |
| R-05 | Ausência de SPICE no ambiente limita validação pré-fabricação | MÉDIO | Cálculos analíticos documentados + revisão independente + protótipo para validação real |
| R-06 | USB DFU pode não estar disponível em todos os STM32 (depende de bootloader ROM) | BAIXO | Verificar AN2606 na Fase 2; manter SWD como caminho primário de programação |
| R-07 | JLCPCB availability de componentes específicos pode mudar | BAIXO | `search_jlcpcb_parts` + `suggest_jlcpcb_alternatives` na Fase 2 |

---

## 6. Decisões pendentes de aprovação humana

| # | Decisão | Impacto se adiado |
|---|---|---|
| D-01 | **MCU:** confirmar STM32G474RET6 como candidato inicial | Bloqueia Fase 2 |
| D-02 | **Topologia PWM:** high-side (carga aterrada)  | Muda arquitetura do esquemático inteiro |
| D-03 | **Isolação alimentação:** os rails 5V/3.3V não precisam de isolação galvânica do 24V  | Impacta BOM, layout, custo |
| D-04 | **Camadas PCB:** 4 camadas(proposta: avaliar ambas na Fase 6) | Pode atrasar Fase 7 |
| D-05 | **Conector de entrada 24V:** parafuso (barrier strip),  | Define footprint e espaço |
| D-06 | **Frequência PWM:**  inicial 20 kHz (fora do audible). | Impacta MOSFET selection e EMI |
| D-07 | **Frequência de comutação DC/DC:** livre  | Impacta indutores e filter design |
| D-08 | **Certificação/alvo normativo:**  apenas internas | Define creepage/clearance e testes |

---

## 7. Próximas tarefas (Fase 1 — quando aprovada)

1. Formalizar requisitos em `requirements/requirements.md` e `requirements/design-constraints.md`.
2. Registrar decisões de arquitetura em `docs/architecture/decisions.md`.
3. Iniciar seleção de componentes com `electronics-component-engineer` (comparação STM32 + candidatos MOSFET + reguladores).
4. Cálculos elétricos e térmicos em `docs/calculations/`.

---

## 8. Evidências desta fase

| Verificação | Comando/ferramenta | Resultado |
|---|---|---|
| Git status | `git status --short` | 10 entradas (listadas §1.3) |
| KiCad versão | `kicad-cli --version` | 10.0.8 |
| MCP config | `cat .vscode/mcp.json` | Servidor `kicad` stdio configurado |
| Estrutura criada | `mkdir -p ... && find projects -type d` | 22 diretórios criados com sucesso |
| Agentes | `ls .github/agents/` | 6 arquivos .agent.md |

**Nenhum arquivo KiCad foi criado ou modificado. Nenhuma ferramenta MCP de escrita foi invocada.**