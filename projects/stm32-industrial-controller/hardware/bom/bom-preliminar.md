# BOM preliminar consolidada — Controlador industrial STM32 (T-005/T-006)

**Agente:** `electronics-documentation` · **Data:** 2026-12-08
**Fontes (consolidadas, sem dados novos):**
- `docs/architecture/component-selection.md` v0.1 (T-003) — BOM base.
- `docs/calculations/01-power-budget.md`, `02-power-stage.md`, `03-protections-and-pcb.md`, `04-mcu-basic.md` (T-004, Fase 3) — mudanças e valores fechados.
- `docs/reviews/T-003-bom-review.md` — condições A-01..A-04 (resolvidas) e achados M-01..M-06.

**Legenda de status:**
- `PENDENTE DE VALIDAÇÃO (V1)` — depende de datasheet (nenhum datasheet baixado nesta fase).
- `PENDENTE DE SOURCING (V2)` — MPN/estoque/preço não verificados; base JLCPCB local **vazia** (`get_jlcpcb_database_stats` = 0 partes, reconfirmado 2026-12-08). Nenhum MPN comprável foi inventado neste documento.
- `OK` — valor/decisão fechada por cálculo ou prática consolidada, sem dependência de datasheet para esta fase.

> **Conflito de referências (registrar antes do esquema):** o documento T-003 usava `D3/D4` para o antiparalelo das entradas e `D2/D3` para os diodos de roda-livre; `U5` era driver e `U6` buck, sem haver segundo driver. Nesta consolidação: diodos de roda-livre `D2/D3`, antiparalelos `D4/D5`, drivers `U5/U6`, buck `U7`, LDO `U8`. Conferir contra o esquema na Fase 4.

---

## 1. Tabela BOM consolidada

| # | Ref | Descrição / classe | Valor | Pacote | Qtd | Função | Status |
|---|-----|--------------------|-------|--------|-----|--------|--------|
| 1 | U1 | MCU STM32G474RET6 (Cortex-M4F 170 MHz, 512 KB, USB FS) | — | LQFP64 10×10 | 1 | Controle geral | PENDENTE DE VALIDAÇÃO (V1) |
| 2 | U2 | Sensor ambiental BME280 (T/UR/P, I2C 0x76) | — | LGA-8 | 1 | Sensor | PENDENTE DE VALIDAÇÃO (V1) |
| 3 | U3, U4 | Optoacoplador PC817C (alternativa ILD213T p/ CTR maior) | CTR 50–300 % (símbolo; confirmar) | SO-4 | 2 | Entradas digitais isoladas 24 V | PENDENTE DE VALIDAÇÃO (V1) |
| 4 | Q1, Q2 | N-MOSFET high-side, classe **100 V**, Rds(on) ≤ 20 mΩ @ Vgs 10 V, Id ≥ 20 A | Rds(on) hipotético 10 mΩ (P_D ≈ 0,38 W/canal @ 100 % duty) | DPAK / PowerPAK SO-8 | 2 | PWM 24 V / 5 A por canal | PENDENTE DE VALIDAÇÃO (V1) + PENDENTE DE SOURCING (V2) |
| 5 | Q3 | P-MOSFET, Vds ≥ −100 V, Id ≥ 20 A, Rds(on) ≤ ~20 mΩ (hipotético 10 mΩ → ~1 W) | — | DPAK / PowerPAK | 1 | Inversão de polaridade 24 V (M-01) | PENDENTE DE VALIDAÇÃO (V1) + PENDENTE DE SOURCING (V2) |
| 6 | U5, U6 | Driver de gate high-side **com charge-pump interno**, Vih 3,3 V, duty 100 % (classe LTC7000/LM5062 — nomenclatura de mercado, não verificada) | — | SOIC-8 / TSSOP | 2 | Gate de Q1/Q2 (resolve A-03/A-04) | PENDENTE DE VALIDAÇÃO (V1) + PENDENTE DE SOURCING (V2) |
| 7 | U7 | Buck 24→5 V (candidato TPS54260 — 3,5–60 V, 2,5 A no símbolo) | Carga real ~0,1 A (margem ~10×) | MSOP-10 / VSON-10 | 1 | Barramento 5 V (lógica) | PENDENTE DE VALIDAÇÃO (V1) |
| 8 | U8 | LDO 500 mA 3,3 V (candidato AMS1117-3.3; P ≈ 0,37 W) ou buck 5→3,3 V | — | SOT-223 | 1 | Rail 3V3 | PENDENTE DE VALIDAÇÃO (V1) |
| 9 | D1 | ESD USB USBLC6-2SC6 | Vrwm 5,25 V (símbolo; confirmar) | SOT-23-6 | 1 | Proteção USB | PENDENTE DE VALIDAÇÃO (V1) |
| 10 | J1 | Conector USB-C receptacle, 16 pinos SMT | CC1/CC2 com Rd 5,1 kΩ externos | — | 1 | USB (programação/sinal) | PENDENTE DE VALIDAÇÃO (V1) |
| 11 | F1 | Fusível time-lag (lâmina) — holder + element | **15 A, rating ≥ 58 V** (1,25 × 12 A — doc 03 §1) | Holder + element lâmina | 1 | Proteção 24 V (M-02 fechado) | PENDENTE DE VALIDAÇÃO (V1, catálogo) + PENDENTE DE SOURCING (V2) |
| 12 | TVS1 | TVS unidirecional SMBJ33A | Clamp típico ~50,8 V (dado de catálogo; confirmar) | SMB | 1 | Clamp do bus 24 V (após F1, antes de Q3) | PENDENTE DE VALIDAÇÃO (V1) |
| 13 | D2, D3 | Schottky de roda-livre, classe **100 V / 5–10 A** (SMA rejeitado: P_D indutivo até ~2,4 W) | — | SMC / DPAK | 2 | Continuação indutiva dos canais (M-06 fechado) | PENDENTE DE VALIDAÇÃO (V1) + PENDENTE DE SOURCING (V2) |
| 14 | D4, D5 | Diodo 1N4148 (W ou classe) em **antiparalelo com o LED** das entradas | Reversa típica ~75 V (classe; confirmar) | SMD pequeno | 2 | Proteção de inversão de polaridade dos optos (A-02) | PENDENTE DE VALIDAÇÃO (V1) |
| 15 | R_in1, R_in2 | Resistor de entrada das ópticas | **1,5 kΩ, 1 W** (P ≈ 0,6 W worst case 32 V; If ≥ 10 mA @ 18 V) | 2512 | 2 | Limitação de corrente do LED PC817 | OK (valor calculado — doc 03 §3.1) |
| 16 | R_gate1, R_gate2 | R de gate | 10 Ω (a confirmar com Qg real do MOSFET) | 0603 | 2 | Gate drive | PENDENTE DE VALIDAÇÃO (V1) |
| 17 | R_pd1, R_pd2 | R pull-down gate-fonte | 100 kΩ | 0603 | 2 | Desligamento se driver tristado | PENDENTE DE VALIDAÇÃO (V1) |
| 18 | R_I2C1, R_I2C2 | Pull-ups I2C | 4,7 kΩ (confirmar p/ 400 kHz no datasheet BME280) | 0603 | 2 | I2C | PENDENTE DE VALIDAÇÃO (V1) |
| 19 | R_col1, R_col2 | Pull-up coletor dos optos (lado lógico) | 10 kΩ a 3V3 | 0603 | 2 | Saída das entradas isoladas | OK (prática — doc 03 §3.3) |
| 20 | R_BOOT0 | Pull-down BOOT0 | 10 kΩ a GND | 0603 | 1 | Boot por padrão em Flash (M-04 parcial) | PENDENTE DE VALIDAÇÃO (V1) |
| 21 | R_NRST | Pull-up NRST | 10 kΩ a 3V3 | 0603 | 1 | Reset (M-04 parcial) | PENDENTE DE VALIDAÇÃO (V1) |
| 22 | C_NRST | Capacitor NRST | 100 nF a GND | 0603 | 1 | Supressão de pulso no reset | OK (prática — doc 04 §2) |
| 23 | C_dec | Desacoplamento do MCU | 100 nF por par VDD/GND (0603/0402) | 0603/0402 | N/D — por pino VDD (fechar no esquema) | Decuplagem | OK (prática — doc 04 §4) |
| 24 | C_bulk_mcu | Bulk do MCU | 4,7–10 µF × 1–2 junto ao LQFP64 | 0805/cerâmico | 1–2 | Bulk local | OK (prática — doc 04 §4) |
| 25 | C_bulk_5v, C_bulk_3v3 | Bulk dos rails 5 V e 3,3 V | 10 µF cerâmico + 47–100 µF por rail | 0805/radial | 4 | Estabilidade dos rails | OK (prática — seleção §4) |
| 26 | C_bulk_24v | Bulk do bus 24 V | **100–220 µF** eletrítico + 10 µF cerâmico | radial/0805 | 2 | Energia de entrada (valor exato depende do datasheet do buck) | PENDENTE DE VALIDAÇÃO (V1) |
| 27 | L_buck, C_in/C_out, C_bst, R_t | Periféricos obrigatórios do buck TPS54260 (indutor, caps de entrada/saída, cap de bootstrap, R de timing) | — | — | 1 jogo | Buck 24→5 V | **PENDENTE DE VALIDAÇÃO (V1) — M-03 parcial: valores só com datasheet TPS54260** |
| 28 | J_IN | Conector de entrada 24 V (terminal/bloco) | Corrente ≥ 12 A (I_24_proj) | — | 1 | Entrada de potência | **PENDENTE** — especificação não fechada (seleção §4.1; dimensionamento junto com trilhas, doc 03 §4) |
| 29 | SWD | Header de debug | 2×5, 1,27 mm (SWDIO/SWCLK/NRST/3V3/GND) | — | 1 | Programação/debug | OK (convenção ST-Link) |
| 30 | C_filtro1, C_filtro2 | Capacitor do filtro RC no coletor das entradas isoladas | 100 nF (com R_col 10 kΩ, τ ≈ 1 ms — um por canal) | 0603 | 2 | Filtro RC das entradas isoladas (M-05) | OK (prática — doc 03 §3.3) |
| 31 | ZD1 | Zener de gate do Q3 (limitação Vgs gate-fonte em transientes de inversão; Vgs máx típico ±20 V) | 12–15 V | SOD-123 / SOD-323 | 1 | Proteção de gate do P-FET de inversão (M-01) | PENDENTE DE VALIDAÇÃO (V1) |
| 32 | R_CC1, R_CC2 | Rd das linhas CC1/CC2 do USB-C | 5,1 kΩ | 0603 | 2 | Pull-down CC do conector J1 | OK (requisito USB-C — seleção §3) |

**Total: 32 linhas** (contagem por linha da tabela; quantidades de componentes variam dentro de cada linha).

---

## 2. Mudanças introduzidas pela Fase 3 (T-004)

| Mudança | O que entrou / mudou | Origem |
|---|---|---|
| TVS de bus | **SMBJ33A** adotado (SMBJ36A descartada — clamp ~58 V deixaria margem menor); posição: após F1, antes de Q3 | `02-power-stage.md` §1; `03-protections-and-pcb.md` §2 |
| Fusível de entrada | F1 fechado como **time-lag 15 A / rating ≥ 58 V**, holder + element; chip fusível 32 V rejeitado (tensão insuficiente) | `03-protections-and-pcb.md` §1 (fecha M-02) |
| Inversão de polaridade 24 V | Novo **Q3 (P-FET classe −100 V / 20 A)** na entrada, sequência corrigida: J_IN → F1 → TVS1 → Q3 → resto | `03-protections-and-pcb.md` §5 (fecha M-01) |
| Diodos de roda-livre | Schottky **100 V / 5–10 A em SMC ou DPAK**; SMA rejeitado (P_D indutivo até ~2,4 W) | `02-power-stage.md` §5 (fecha M-06) |
| Drivers de gate | **Charge-pump interno, ×2 (um por canal)**; opção bootstrap rejeitada; sem rail extra | `02-power-stage.md` §6 (resolve A-03/A-04) |
| MOSFETs de saída | Critério Vds corrigido para **classe 100 V** (clamp TVS × 1,3); candidatos 30/40 V rejeitados | `02-power-stage.md` §1 (resolve A-01) |
| Entradas isoladas | **R_in 1,5 kΩ 1 W por canal** + **antiparalelo 1N4148** + RC de filtro 10 kΩ/100 nF | `03-protections-and-pcb.md` §3 (resolve A-02, fecha M-05) |
| MCU básico | **R BOOT0 10 kΩ pull-down; R NRST 10 kΩ + C 100 nF; decuplagem 100 nF/VDD + bulk 4,7–10 µF**; clock por HSI 16 MHz | `04-mcu-basic.md` §1–4 (fecha parte de M-04) |
| Test points | 12 TPs especificados (nets listadas em `04-mcu-basic.md` §5) — footprints de layout, **não entram na BOM** | `04-mcu-basic.md` §5 (fecha B-03) |
| Correntes dos rails | I_5V ~0,1 A e I_3V3 ~0,22 mA→ ~0,22 A; canais alimentados direto do 24 V — risco "5 V insuficiente" do §5 da seleção descartado | `01-power-budget.md` §1 |

---

## 3. Itens explicitamente descartados

| Item descartado | Motivo | Origem |
|---|---|---|
| MOSFETs SiR620DP (classe 30 V) e BSC010N04NS (classe 40 V) | Abaixo do clamp do TVS SMBJ33A (~50,8 V) e do critério Vds ≥ clamp × 1,3 | `02-power-stage.md` §1 (A-01) |
| Diodo SMA de roda-livre | P_D indutivo até ~2,4 W — inviável em SMA | `02-power-stage.md` §5 (M-06) |
| PTC resetável como F1 | Inadequado para 12 A contínuos (holding/resistência) | `03-protections-and-pcb.md` §1 |
| Chip fusível 32 V | Rating de tensão insuficiente para o bus | `03-protections-and-pcb.md` §1 |
| SMBJ36A (TVS) | Clamp ~58 V deixaria margem menor sobre o Vds | `02-power-stage.md` §1 |
| Driver bootstrap (classe LM5140) | Não sustenta 100 % duty (A-04); substituído por charge-pump | `02-power-stage.md` §6 |
| Ponte reta de diodos (proteção do LED) | Desnecessária para um LED; antiparalelo basta | `03-protections-and-pcb.md` §3.2 |

---

## 4. Footprints pop / reserva — NÃO entram na BOM

| Item | Observação | Origem |
|---|---|---|
| Snubber RC por canal (R 100 Ω / C 1 nF) | Opcional; valores a ajustar por medida de ringing no protótipo | `02-power-stage.md` §5 |
| Cristal 8 MHz | HSI 16 MHz suficiente no escopo; reserva caso USB revele problema de precisão | `04-mcu-basic.md` §3 |
| Supervisor de reset (classe MAX809/TPS3808) | POR/PDR internos do STM32 bastam (confirmar datasheet) | `04-mcu-basic.md` §2 |
| Jumper/botão BOOT0→3V3 + C 100 nF BOOT0–GND | Opcional; BOM mínima só do R BOOT0 | `04-mcu-basic.md` §1 |
| TVS/varistor de campo por entrada digital | Footprint reserva opcional (D-08 não exige normativo) | `03-protections-and-pcb.md` §3.4 |
| Filtro LC π do VDDA/VREF+ (10 µF + 1 µF + 100 nF) | Só se ADC for usado; manter como footprint pop | `04-mcu-basic.md` §4 |
| Test points TP1–TP12 | Pads 1 mm — footprints de layout, explicitamente fora da BOM de componentes | `04-mcu-basic.md` §5 |

---

## 5. Notas de pendências

- **V1 — datasheets (ABERTO):** nenhum datasheet foi baixado nesta fase; todos os itens `PENDENTE DE VALIDAÇÃO` dependem dele. Inclui STM32G474RE, BME280, PC817, MOSFET 100 V (Q1/Q2), P-FET (Q3), driver charge-pump, TPS54260, AMS1117, USBLC6, 1N4148, fusível, SMBJ33A.
- **V2 — sourcing (ABERTO):** base JLCPCB local vazia (0 partes, reconfirmado 2026-12-08). Nenhum preço/estoque/tier Basic/Extended foi verificado; nenhum MPN comprável foi declarado neste documento.
- **M-03 (parcial):** os periféricos obrigatórios do buck TPS54260 (linha 27) permanecem sem valores até o datasheet TI.
- **J_IN (linha 28):** especificação do conector de entrada não fechada nas fontes — fica pendente.
- **Conflito de referências** D2–D5 e U5–U8 (ver nota no topo): reconciliar no esquemático da Fase 4.
- **Divergência térmica entre fontes (R-04):** `01-power-budget.md` §3 estima Q1/Q2 ~1,3 W cada (2,6 W total) e diodos roda-livre ~0,5 W total; `02-power-stage.md` §2/§5 calcula P_D ≈ 0,38 W/canal (MOSFET) e P_D indutivo até ~2,4 W/diodo. Este documento adota os valores de `02-power-stage.md` — é o cálculo detalhado e **prevalece**. Correção formal em doc 01 §3 fica pendente (antes da Fase 7 térmica/layout).
- **Não validado:** todo o conteúdo térmico/elétrico é cálculo sobre parâmetros **hipotéticos** declarados em `docs/calculations/` — nada confirmado por fabricante até V1 fechar.