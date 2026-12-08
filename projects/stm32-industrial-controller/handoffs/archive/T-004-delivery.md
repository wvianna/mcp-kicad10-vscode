# T-004 — Cálculos Elétricos e Térmicos (Fase 3) — ENTREGA DO AGENTE

**Agente:** `electronics-component-engineer` · **Data:** 2026-12-08
**Status de entrega:** documentos produzidos em `docs/calculations/` (01–04). Status no board é do orquestrador.

## Entregáveis produzidos nesta fase

| Doc | Conteúdo | Resolve |
|---|---|---|
| `docs/calculations/01-power-budget.md` | Hipóteses de consumo por rail, corrente total 24 V ≈ 12 A proj., potência dissipada ≈ 5 W | M-02 (parcial), base para F1 e trilhas |
| `docs/calculations/02-power-stage.md` | Vds classe 100 V, Rds(on), P_sw a 20 kHz desprezível, θja, Schottky SMC, driver c/ charge-pump | **A-01, A-03, A-04, M-06** |
| `docs/calculations/03-protections-and-pcb.md` | Fusível 15 A/58 V, TVS SMBJ33A, sequência de entrada corrigida, R_in 1,5 kΩ 1 W + antiparalelo + RC, trilhas/vias, creepage | **A-02**, M-01, M-02, M-05 (parcial) |
| `docs/calculations/04-mcu-basic.md` | BOOT0 10 kΩ PD, NRST 10 kΩ+100 nF, HSI sem cristal, 12 test points, rascunho pinmap | M-04, B-02 (rascunho), B-03 |

## Condições do review T-003 — status

1. **A-01** (Vds MOSFET) — RESOLVIDO: classe 100 V; candidatos 30/40 V rejeitados formalmente.
2. **A-02** (inversão nas entradas isoladas) — RESOLVIDO: diodo antiparalelo + R_in dimensionado.
3. **A-03** (rail de gate) — RESOLVIDO: driver high-side com charge-pump interno, sem rail novo.
4. **A-04** (duty bootstrap) — RESOLVIDO por decisão (b); restrição bootstrap documentada.

Itens MÉDIOS: M-01, M-02, M-05, M-06 fechados nos docs; **M-03 e M-04 parciais** — os periféricos do buck TPS54260 (M-03) ainda dependem do datasheet (V1) e o bloco MCU básico está especificado em valor típico a confirmar (04-mcu-basic.md).

## Pendências que seguem vivas (bloqueiam datasheets, não a topologia)

- **V1:** nenhum parâmetro de datasheet foi verificado nesta fase — todos os números dimensionais usam parâmetros *hipotéticos/típicos de classe* marcados. Nenhum item é "GARANTIDO PELO FABRICANTE" sem fonte.
- **V2:** base JLCPCB local confirmada vazia (`get_jlcpcb_database_stats` = 0 partes, 2026-12-08) — sourcing de MPNs não executável sem download externo.
- IPC-2152: texto normativo inacessível — dimensionamento por plano de cobre (conservador) em vez de gráficos.

## O que o `schematic-engineer` precisa saber (handoff para T-005)

- **Nets de alimentação:** `+24V_IN` (pós-J_IN), `+24V_FUSED`, `+24V_PROT` (pós P-FET M-01), `+5V`, `+3V3`, `+24V_FIELD` (retornos de campo), `GND`, `GND_ISO`.
- **Sequência de entrada corrigida:** J_IN → F1 → TVS SMBJ33A → P-FET M-01 → bulk (doc 03 §2/§5 — a ordem anterior do doc 03 §2 estava invertida e foi corrigida em §5).
- **Valores-chave do BOM fechado na Fase 3:** R_in 1,5 kΩ 1 W 2512 + 1N4148 antiparalelo + RC 10 k/100 n por entrada; pull-up coletor 10 k a 3V3; R_gate 10 Ω + R_PD 100 k; bootstrap/nada (driver charge-pump); BOOT0 10 k PD; NRST 10 k PU + 100 nF.
- **Restrições de layout já fixadas:** plano Power 2 oz ≥ 15 mm p/ 12 A, ≥ 4 vias 0,5 mm p/ 5 A, creepage ≥ 3 mm campo↔lógica, vias térmicas sob DPAK.
- **Duty:** 100 % contínuo suportado pela topologia escolhida.

## Riscos elétricos remanescentes (classificação)

| Severidade | Risco |
|---|---|
| ALTO | Todos os dimensionamentos dependem de datasheets não verificados (V1) — risco de recálculo na Fase 5 se parâmetros reais divergirem |
| MÉDIO | Sourcing MPNs (V2) — nenhum candidato confirmado como comprável; JLCPCB pode exigir Extended parts |
| MÉDIO | M-03: periféricos do buck sem lista fechada por datasheet |
| BAIXO | Snubber e supervisor de reset ficam como footprint pop, não BOM |