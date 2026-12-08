# Registro de Decisões de Arquitetura — Controlador Industrial STM32

> Formato: contexto → decisão → consequência. Mantido pelo orquestrador.
> Fonte das decisões D-01..D-08: anotações do usuário em `docs/architecture/initial-assessment.md` §6, 2026-12-08.

## D-01 — MCU: STM32G474RET6 confirmado como candidato inicial

- **Contexto:** memorial §5.1 pede comparação G4/F4/H5. Análise em `component-selection.md` §2.
- **Decisão:** STM32G474RET6 (LQFP64) — usuário confirmou. Comparação F4/H5 já registrada (F4 exigiria LQFP100; H5 overkill).
- **Consequência:** bootloader USB via DFU **pendente de verificação AN2606**; SWD permanece o caminho primário garantido.

## D-02 — Topologia PWM: high-side (carga aterrada)

- **Contexto:** memorial §5.3 exige 2 canais 24 V/5 A.
- **Decisão:** high-side N-MOSFET com driver de gate dedicado. Carga com negativo aterrado.
- **Consequência:** driver bootstrap não sustenta duty 100 % (limitação A-04 do relatório T-003) — se duty 100 % for exigido no futuro, usar driver de carga (charge pump). Freewheeling obrigatório para cargas indutivas.

## D-03 — Alimentação: terra comum, sem isolação galvânica 24 V→5 V/3,3 V

- **Contexto:** memorial §5.6.
- **Decisão:** barramentos 5 V/3,3 V **não isolados** do 24 V (terra comum único).
- **Consequência:** o isolation galvânico do projeto fica **apenas nas entradas digitais isoladas** (memorial §5.5), que devem manter o ground split e creepage próprios (ver D-08). Menos BOM e menos área.

## D-04 — PCB: 4 camadas

- **Contexto:** 2×5 A + switchers + EMI (risco R-01/R-03).
- **Decisão:** **4 camadas** (Signal–GND–Power–Signal).
- **Consequência:** custo de fabricação maior que 2 camadas; stackup definido na Fase 6 pelo pcb-layout-engineer (Fase 7 destravada).

## D-05 — Conector de entrada 24 V: barrier strip (parafuso)

- **Contexto:** memorial §5.6.
- **Decisão:** barrier strip de parafuso para 24 V de entrada (e, por coerência, saídas e entradas de campo — a confirmar no esquema).
- **Consequência:** footprint de parafuso (ex.: 5,08 mm pitch — confirmar corrente nominal do parafuso na Fase 3).

## D-06 — Frequência PWM: 20 kHz

- **Contexto:** memorial §5.3.
- **Decisão:** 20 kHz (fora do auditivo).
- **Consequência:** perdas de comutação desprezíveis nessa faixa; MOSFETs priorizam Rds(on)/térmica em vez de fsw alta.

## D-07 — Frequência de comutação DC/DC: livre

- **Contexto:** memorial §5.6.
- **Decisão:** livre — sem restrição EMI externa.
- **Consequência:** escolher conversor por eficiência/disponibilidade (TPS54260 candidato; fsw típica do datasheet — confirmar).

## D-08 — Norma-alvo: requisitos internos apenas

- **Contexto:** memorial §6 (IPC) e §5.5 (isolamento).
- **Decisão:** sem certificação IEC 61010/UL. Apenas requisitos internos + boas práticas IPC-2221/2152 como referência de engenharia.
- **Consequência:** creepage/clearance das entradas isoladas seguem boa prática conservadora (≥ 3 mm sugerido no R-02), sem exigência normativa declarada. Conformidade IPC **não declarável** integralmente (textos normativos inacessíveis — ver `initial-assessment.md` §3.3).

---

## Status de aprovação

| Decisão | Aprovada pelo usuário | Data |
|---|---|---|
| D-01..D-08 | Sim (anotações em `initial-assessment.md` §6) | 2026-12-08 |