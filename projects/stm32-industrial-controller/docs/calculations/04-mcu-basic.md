# 04 — MCU básico: BOOT0, NRST, clock e test points (T-004, Fase 3) — fecha M-04, B-02, B-03

**Agente:** `electronics-component-engineer` · **Data:** 2026-12-08

---

## 1. BOOT0 — modo de boot seguro (fecha parte de M-04)

Requisito clássico ST (prática de família, confirmar com AN2606/datasheet — **PENDENTE DE VALIDAÇÃO**): BOOT0 não pode flutuar.

**Decisão:**
- R BOOT0 = **10 kΩ pull-down para GND** (estado de boot: Flash principal por padrão).
- Jumper/push-button opcional BOOT0→3V3 (poderia ser footprint pop; sem BOM obrigatória além do R).
- Capacitor 100 nF entre BOOT0 e GND é prática comum para imunidade — manter como footprint pop (não BOM mínima).

## 2. NRST (reset)

- R pull-up NRST = **10 kΩ a 3V3** (prática ST — valor típico; confirmar).
- C = **100 nF** para GND (supressão de pulso no pino de reset).
- Push-button "reset" footprint pop (opcional, não BOM mínima).
- Supervisor de reset dedicado (ex. classe MAX809/TPS3808): **não incluído** na BOM mínima — HSI interno do STM32 já tem POR/PDR (confirmar por datasheet — `PENDENTE DE VALIDAÇÃO`). Footprint reserva opcional.

## 3. Clock

- **HSI 16 MHz (RC interno)** do STM32G474 é suficiente para o escopo: PWM 20 kHz, I2C 400 kHz, USB FS (com PLL/CRS se necessário — confirmar por datasheet se HSI+CRS habilita USB sem cristal — `PENDENTE DE VALIDAÇÃO` via RM0440).
- **Decisão:** sem cristal externo na BOM mínima (custo, área, confiabilidade de partida de oscilador). Cristal 8 MHz como **footprint reserva** caso USB revele problema de precisão.

## 4. Decuplagem do MCU (bloqueia propagação de erro no esquema)

- Por par VDD/GND: **100 nF** cerâmico 0603/0402, colocado no mínimo trilha-indutor entre pino e plano.
- Bulk: **4,7–10 µF** × 1–2 junto ao LQFP64.
- VDDA/VREF+ filtrados com LC π (10 µF + 1 µF + 100 nF) se ADC for usado (memorial pede T/UR/pressão via I2C — ADC opcional; manter filtro como footprint pop).

## 5. Test points (fecha B-03)

Lista mínima exigida pelo memorial §8 item 12:

| TP | Net | Observação |
|---|---|---|
| TP1 | +24V | Pós-fusível, pré-P-FET |
| TP2 | +5V | Saída do buck |
| TP3 | +3V3 | Rail lógico |
| TP4 | GND | Referência |
| TP5 | GATE_CH1 | Saída driver CH1 |
| TP6 | GATE_CH2 | Saída driver CH2 |
| TP7 | PWM_CH1 | GPIO→driver |
| TP8 | PWM_CH2 | GPIO→driver |
| TP9 | SCL (I2C) | BME280 |
| TP10 | SDA (I2C) | BME280 |
| TP11 | SWDIO | Debug |
| TP12 | SWCLK | Debug |

Formato: pads 1 mm (pogo ou test point SMD). Não entram na BOM de componentes passivos — são footprints no layout.

## 6. Rascunho de pinmap preliminar (fecha B-02)

Base: STM32G474RETx LQFP64 (52 GPIO). Estimativa conservadora de uso (~35 GPIO):

| Função | GPIO propostos | Observação |
|---|---|---|
| PWM_CH1 → driver | PA8 (TIM1_CH1) ou PB13 | Alternar se colidir com USB |
| PWM_CH2 → driver | PA9 (TIM1_CH2) | Idem |
| I2C1 SCL/SDA → BME280 | PB6/PB7 (I2C1) ou PA9/PA10 remap | Conflitante com PWM acima; usar PB6/PB7 |
| Entrada isolada 1 | PA0 (EXTI) | Comparador opcional |
| Entrada isolada 2 | PA1 (EXTI) | Idem |
| USB DM/DP | PA11/PA12 | Nativo |
| SWDIO/SWCLK | PA13/PA14 | Debug |
| LED status ×2 | PG9/PC0 (exemplo) | S-02 |
| NRST | NRST pin | — |
| BOOT0 | BOOT0 pin | Pull-down |

**Status:** rascunho — o schematic-engineer deve fechar o pinmap real considerando remaps, colisões e a topologia final (bloqueado até a Fase 4).

---

## 7. Resumo

| Item | Decisão | Status |
|---|---|---|
| BOOT0 | 10 kΩ pull-down + jumper opcional | M-04 fechado (parcial) |
| NRST | 10 kΩ + 100 nF; supervisor opcional | M-04 fechado (parcial) |
| Clock | HSI 16 MHz; cristal = reserva | Decisão registrada |
| Test points | 10 TPs listados | B-03 fechado |
| Pinmap | Rascunho 6 tabelas | B-02 rascunho entregue; definitivo na Fase 4 |