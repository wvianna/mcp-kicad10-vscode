# T-003 — Revisão independente do BOM preliminar v0.1 (Fase 2)

**Revisor:** `electronics-reviewer`
**Data:** 2026-12-08
**Escopo revisado:**
- `projects/stm32-industrial-controller/docs/architecture/component-selection.md` (entregável T-003)
- `projects/stm32-industrial-controller/docs/architecture/initial-assessment.md` (contexto Fase 0)
- `docs/memorial-prompt-test.md` §5 e §7 (requisitos de referência)

**Estado dos arquivos no momento da revisão:**
- Repo em HEAD `68a0a2b` (2026-12-08 13:34:59 -0300); arquivos do projeto `untracked` (`?? projects/`) — nenhuma alteração commitada do autor sob revisão.
- `component-selection.md`: 142 linhas, mtime 2026-12-08 14:03:18.
- Nenhuma ferramenta MCP de escrita foi usada; nenhuma leitura de `.kicad_sch`/`.kicad_pcb` foi possível (Fase 4 ainda não executada — inexistem arquivos KiCad do projeto a revisar).

**Natureza da revisão:** revisão documental de seleção de componentes. Verificações elétricas foram feitas por análise de coerência interna e confronto com o memorial; **nenhum datasheet foi consultado nesta revisão** (por instrução, não se inventam parâmetros de datasheet; parâmetros do autor marcados como `PENDENTE DE VALIDAÇÃO` foram aceitos como tal).

---

## 1. Contagem de achados por severidade

| Severidade | Qtd |
|---|---|
| CRÍTICO | 0 |
| ALTO | 4 |
| MÉDIO | 6 |
| BAIXO | 3 |
| SUGESTÃO | 3 |
| **Total** | **16** |

---

## 2. Achados

### ALTO

| ID | Item | Evidência | Risco | Recomendação |
|---|---|---|---|---|
| A-01 | Candidatos de MOSFET violam o próprio critério de tensão do documento | `component-selection.md` §4 linha Q1/Q2 exige "Vds ≥ 60 V" mas lista candidatos "Vishay SiR620DP / Infineon BSC010N04NS". Pelas convenções de nomenclatura dos fabricantes (a confirmar no datasheet na Fase 3), `BSC010N04NS` é classe **40 V** e `SiR620DP` classe **30 V** — ambos abaixo do critério declarado | Se um candidato 40 V for adotado com o TVS previsto (SMBJ33A, clamp típico ~50 V), o clamp de transiente **excede o Vds** do MOSFET → destruição em campo. Contradição interna não sinalizada pelo autor | Na Fase 3, exigir Vds ≥ 60 V (ideal 80–100 V p/ margem com clamp) e **renomear/re-substituir os candidatos**; verificar clamp do TVS < Vds derated (a 100 °C). Marcar explicitamente a incompatibilidade dos candidatos listados |
| A-02 | Entrada digital isolada sem proteção de inversão de polaridade no lado do LED | Memorial §5.5 exige "Proteção contra inversão de polaridade" e §5.6 "Proteção contra inversão de polaridade"; `component-selection.md` §4 (PC817, U3/U4) e §4.1 não mencionam nenhum dispositivo. O rating de tensão reversa do LED de optoacopladores DIP/SO-4 pequenos é tipicamente da ordem de poucos volts (verificar no datasheet PS817 — **não confirmado nesta revisão**) | Em campo industrial, 24 V invertidos podem destruir o LED do optoacoplador; falha silenciosa de entrada | Adicionar à Fase 3: diodo em antiparalelo com o LED, ponte, ou diodo série + resistor dimensionado; registrar o V_R do opto escolhido. Entrar em §4.1 da seleção |
| A-03 | Rail de alimentação do driver de gate inexistente na arquitetura | `component-selection.md` §4 (U5 "Driver bootstrap (LM5140 / LM5101)") pressupõe driver high-side bootstrap, mas nenhum rail intermediário (típico 10–15 V para gate) aparece na topologia de alimentação (§6 item 2: "24 V → fuse/TVS → buck 5 V → 3,3 V") nem no BOM | Driver bootstrap não tem tensão de gate suficiente a partir de 5 V/3,3 V; risco de arquitetura incompleta bloquear Fase 3 ou forçar mudança de topologia (driver isolado, driver integrado, ou rail 12–15 V) | Definir na Fase 3 a origem do Vgate (buck 24→12/15 V, ou driver com regulador interno/charge-pump confirmado por datasheet) e atualizar a topologia de alimentação e o BOM |
| A-04 | Limitação de ciclo de trabalho do driver bootstrap não declarada | `component-selection.md` §3 ("bootstrap") e §5 não mencionam que bootstrap não sustenta 100 % duty / on-time contínuo; memorial §5.3 exige "Controle independente por PWM" e cargas resistivas/indutivas (atuadores podem exigir energização contínua) | Cargas que exigam 100 % duty (válvulas, resistivos contínuos) não funcionariam; descoberta tardia na Fase 3 invalida o candidato U5 | Declarar o risco; na Fase 3 decidir entre driver bootstrap com refresh mínimo de duty, driver com charge-pump/DC interno, ou topologia com enable+refresh — documentar em `docs/calculations/` |

### MÉDIO

| ID | Item | Evidência | Risco | Recomendação |
|---|---|---|---|---|
| M-01 | Sem proteção de inversão de polaridade na entrada 24 V | Memorial §5.6 lista "Proteção contra inversão de polaridade"; `component-selection.md` §4 tem F1/TVS1 mas nenhum P-FET ideal-diode/diodo série | Inversão de fonte destrói conversores e MCU; fusível sozinho só salva se a corrente de falha for alta o bastante | Definir na Fase 3 (P-MOSFET ideal-diode é padrão para 10 A+); adicionar ao BOM |
| M-02 | Arquitetura de alimentação/conectores ambígua; F1 sem conclusão | `component-selection.md` §4 linha F1 contém texto contraditório embutido ("fusível de 12,5–15 A na entrada? NÃO: ...") e não fecha o dimensionamento; §4.1 afirma que conectores ficam para Fase 3, mas memorial §5.3/§5.6 exige dimensionar conectores e trilhas para 2×5 A simultâneos; nenhum J_IN/J_OUT aparece no BOM | Ambiguidade se os 10 A+ dos dois canais passam pelo mesmo conector/pista de entrada; risco de subdimensionar entrada | Fechar em §4.1/Fase 3: corrente total na entrada (~11 A + auxiliares), conector e trilha únicos vs. separados, e concluir F1 |
| M-03 | Periféricos do buck 24→5 V ausentes | §4 linha U6 (TPS54260) e §4.1 listam apenas indutor/filtro como pendente de Fase 3; faltam no BOM: diodo de roda-livre do buck, capacitor de bootstrap (BST), capacitores de entrada/saída, resistor RT | BOM incompleto para a Fase 4; omissão fácil de propagar ao esquemático | Listar explicitamente em §4.1 os periféricos obrigatórios do TPS54260 (conforme datasheet) |
| M-04 | Circuitos de BOOT0, reset e clock do MCU ausentes | Memorial §8 item 4 exige "circuito de reset, clock, boot"; `component-selection.md` não menciona BOOT0, pull-up/cap de NRST, oscilador/cristal nem supervisor de reset em nenhum lugar | Erros clássicos de boot (BOOT0 flutuante) e de reset indeterminado; USB DFU (pendência V1/AN2606) depende de BOOT0 correto | Adicionar bloco "MCU básico" à Fase 3/4: BOOT0 com pull-down + opção de jumper, RC de NRST, decisão de clock (HSI vs. cristal), supervisor opcional |
| M-05 | Entradas isoladas sem resistor de entrada dimensionado nem filtro/TVS no BOM | Memorial §5.5 exige "Resistores de entrada" com "Dissipação dos resistores", "Proteção contra transientes", "Filtragem"; `component-selection.md` §4 (U3/U4) só traz o opto; §4.1 não lista esses itens | Com 24 V sobre resistor único, a dissipação (e o valor para ~5–20 mA de If) precisa de cálculo; sem RC/filtro, entradas industriais ficam suscetíveis a ruído; risco ligado a A-02 | Listar em §4.1: R de entrada (valor/potência/pacote), TVS ou varistor no campo, RC de filtro, e recalcular If com CTR do opto escolhido |
| M-06 | Diodo de roda-livre com pacote possivelmente insuficiente | `component-selection.md` §4 linha D2/D3 propõe "SMA/SMC" para cargas indutivas de até 5 A; a condução contínua de 5 A com Vf ~0,5 V implica ~2,5 W — inviável em SMA sem cálculo | Superaquecimento do diodo em canal indutivo de 5 A | Fase 3: calcular duty e corrente média do diodo; provavelmente SMC/SMA com plano de cobre, ou Schottky de pacote maior — decidir com dados térmicos reais |

### BAIXO

| ID | Item | Evidência | Risco | Recomendação |
|---|---|---|---|---|
| B-01 | Critério "Vce ≥ 32 V ok p/ 24 V" do PC817 mal aplicado | `component-selection.md` §4 linha U3/U4 justifica Vce ≥ 32 V; na topologia usual (LED alimentado do lado de campo, fototransistor no lado lógico com pull-up a 3,3 V), a tensão de 24 V estressa o **LED** (ver A-02), não o Vce | Critério de seleção pode dar falsa sensação de cobertura; reforça A-02 | Corrigir a justificativa na próxima revisão do documento |
| B-02 | Orçamento de GPIO (~40 de 52) estimado sem pinmap | `component-selection.md` §2 item 2: "~40 GPIO — a validar no esquemático"; nenhum mapa de pinos entregue | Risco de colisão de periféricos descoberto só na Fase 4 (memorial pede comparação de GPIO como critério) | Produzir pinmap preliminar (rascunho de tabela) na Fase 3 |
| B-03 | Test points ausentes | Memorial §8 item 12 exige test points; nada em `component-selection.md` | Depuração de protótipo harder | Incluir test points (24 V, 5 V, 3V3, GND, GATE_CH1/2, PWM_CH1/2, I2C, SWD) na Fase 4 |

### SUGESTÃO

| ID | Item | Evidência | Observação |
|---|---|---|---|
| S-01 | Filtro EMI de entrada ausente | Memorial §5.6 "Filtragem EMI"; §4 não prevê common-mode choke/filtro π | Considerar na Fase 3 (2 switchers + 2 PWM 20 kHz na mesma placa) |
| S-02 | LED de status | Ausente do BOM; memorial não exige, mas padrão industrial | Opcional: power, status MCU, atividade CH1/CH2 |
| S-03 | Fusíveis por rail auxiliar (5 V/3,3 V) | §6 fala em fusível na entrada; memorial §5.6 pede "Fusíveis ou dispositivos equivalentes" (plural implícito) | Considerar PTC por rail lógico |

---

## 3. Cobertura dos `PENDENTE DE VALIDAÇÃO` do autor

As marcações do autor são, em geral, **corretas e prudentes** (datasheets, JLCPCB, bootloader AN2606, D-01..D-08, corrente de 5 V, thermals). O que **não** estava marcado e virou achado nesta revisão:

- A-01: contradição de Vds nos candidatos MOSFET (a própria linha está marcada pendente, mas a inconsistência lógica não foi sinalizada).
- A-02/A-03/A-04: ausências estruturais (reverse-polarity no opto, rail de gate, duty do bootstrap).
- M-01 a M-06: ausências de BOM/§4.1.

Nenhum item **CRÍTICO** passou sem marcação — não há, neste momento, componente selecionado que garanta falha por si; os riscos ALTOS são de arquitetura e de coerência que **bloqueiam o avanço limpo da Fase 3**, não defeitos fatais do BOM tal como está.

## 4. O que NÃO foi possível verificar (NÃO VALIDADO)

| Item | Motivo |
|---|---|
| Parâmetros reais de todos os datasheets (Vds dos candidatos MOSFET, V_R do PC817, Vgs(max), CTR, SOA, θja) | Nenhuma consulta a datasheet permitida nesta revisão; afirmações de voltagem dos candidatos baseiam-se em convenção de nomenclatura e devem ser confirmadas na Fase 3 |
| Estoque/preço/tier JLCPCB | Base declarada vazia pelo autor (`get_jlcpcb_database_stats` = 0); reexecução dependeria de download externo |
| Conectividade/elétrico real | Não existem `.kicad_sch`/`.kicad_pcb` do projeto (Fases 3–4 não executadas); `run_erc`, `run_drc`, `list_schematic_nets`, `query_traces` etc. não têm alvo |
| D-01..D-08 | Decisões humanas pendentes; revisões de isolamento (creepage/clearance) ficam condicionadas a D-08 |
| Termal de MOSFETs/diodos | Sem θja verificado e sem cálculo — conferido apenas como pendência declarada (coerente) |

## 5. Veredito

**APROVADO COM CONDIÇÕES.**

O entregável é honesto sobre o que não verificou, as marcações `PENDENTE DE VALIDAÇÃO` cobrem bem os riscos de sourcing/datasheet, e o memorial foi atendido nos requisitos centrais (2×5 A, 240 W, BME280, USB/SWD, comparações exigidos). Não há CRÍTICOS. Condições para avançar à Fase 3:

1. **A-01** — resolver a contradição Vds dos candidatos MOSFET (≥ 60 V ou rejeitar candidatos).
2. **A-02** — projetar proteção de inversão de polaridade das entradas isoladas.
3. **A-03** — definir o rail de alimentação do driver de gate.
4. **A-04** — declarar/mitigar a limitação de duty do driver bootstrap.

Sem as condições 1–4 resolvidas em `docs/calculations/` antes do esquemático, o trabalho **deve** ser reclassificado como REPROVADO na próxima checagem.

---

*Relatório gerado por `electronics-reviewer` em 2026-12-08. Nenhuma escrita fora deste arquivo; nenhum `component-selection.md` ou outro arquivo existente foi alterado.*
