# 01 — Orçamento de Potência e Correntes (T-004, Fase 3)

**Agente:** `electronics-component-engineer` · **Data:** 2026-12-08
**Base:** decisões D-01..D-08 (`decisions.md`), memorial §5 e §7, BOM `component-selection.md` v0.1.
**Regra dura:** todo número sem fonte de datasheet é fórmula + parâmetro **hipotético** marcado `PENDENTE DE VALIDAÇÃO`. Nenhuma corrente de consumo de chip é inventada — os valores abaixo são estimativas de projeto a confirmar com os datasheets (pendência V1).

---

## 1. Hipóteses de consumo (estimar ≠ medir)

Todos os valores de consumo abaixo são **estimativas de arquitetura**, não parâmetros de datasheet. Cada item herda o `PENDENTE DE VALIDAÇÃO` V1 do `component-selection.md`.

| Bloco | Rail | Corrente máx. estimada | Base da estimativa |
|---|---|---|---|
| STM32G474RET6 (170 MHz, sem periféricos extras) | 3V3 | 150 mA | Estimativa de projeto típica de M4F a alta frequência — **PENDENTE DE VALIDAÇÃO** (datasheet ST, seção de consumo) |
| BME280 | 3V3 | ~1 mA | Símbolo/local (modo ambiente) — confirmar datasheet Bosch |
| Pull-ups I2C, LEDs de status, GPIO carga lógica | 3V3 | ~20 mA | Projeto (10 LEDs × 2 mA hipotético) |
| Margem de desacoplamento/periféricos (transceptores, etc.) | 3V3 | ~30 mA | Projeto |
| Optoacopladores (2 entradas) — ver doc 03 | 24 V e 3V3 | ~30 mA (10 mA If × 2 no lado campo + 20 mA no lado lógico) | Dimensionado em `03-protections-and-pcb.md` §3 |
| Driver de gate high-side ×2 (Qgd + quiescência) | Vgate | ver doc 02 §4 | ~20 mA somados |

### Totais por barramento (máximo simultâneo de projeto)

| Rail | Corrente máx. | Corrente típica | Fonte |
|---|---|---|---|
| **3V3** | **~220 mA** | ~100 mA | Estimativas acima — confirmar com datasheets |
| **5V** | **~100 mA** (só lógica + periferia USB; canais de potência **não** passam pelo 5 V) | ~50 mA | Estimativa de projeto |

> Nota de arquitetura (D-03): os canais PWM de 5 A são alimentados **direto do 24 V**, não pelo 5 V. O buck 24→5 V alimenta apenas lógica auxiliar (USB, periféricos de sinal). Isso mantém I_5V baixo e o TPS54260 (2,5 A no símbolo) com margem de ~10× — o risco MÉDIO do §5 da seleção (corrente 5 V maior) fica descartado por esta topologia.

## 2. Corrente total no barramento 24 V (caso pior)

Dois canais com cargas resistivas de 5 A cada + consumos auxiliares:

| Componente | Corrente |
|---|---|
| Canal CH1 | 5,0 A |
| Canal CH2 | 5,0 A |
| Buck 24→5 V: P_5V = 5 V × 0,1 A = 0,5 W; com η hipotético de 85 % (valor típico de classe — **PENDENTE DE VALIDAÇÃO**): I_24 = 0,5/0,85/24 ≈ 25 mA | 0,03 A |
| LDO/buck 3,3 V (cascata do 5 V) | incluído acima |
| Entradas isoladas (lado 24 V) | 0,03 A |
| Driver de gate (a partir de Vgate gerado a partir de 24 V, se charge-pump interno) | ~0,02 A |
| **Total 24 V (máximo)** | **≈ 10,1 A** |

Com tolerância de projeto de +20 % (envelhecimento, carga resistiva fria mais condutiva que nominal, ruído): **I_24_proj ≈ 12 A**. O valor nominal de fonte externa permanece 24 V / ≥ 12 A (fora do escopo desta placa).

## 3. Potência dissipada (resumo para a Fase 4)

| Ponto | Potência | Detalhe |
|---|---|---|
| MOSFETs Q1/Q2 | **~2,6 W total** (2 × ~1,3 W) | Condução + comutação — cálculo completo em `02-power-stage.md` §2–3 |
| Diodos de roda-livre D2/D3 | **~0,5 W total** | Cargas indutivas — `02-power-stage.md` §5 |
| LDO 3,3 V (se LDO linear) | P = (5 − 3,3) × 0,22 A ≈ **0,37 W** | SOT-223 viável; buck 5→3,3 preferível se térmica apertar — decisão final no layout |
| Resistores de entrada isolada | 2 × ~0,25 W | `03-protections-and-pcb.md` §3 |
| P-FET inversão de polaridade (M-01) | I²·Rds(on) com Rds(on) hipotético 10 mΩ → 10² × 0,01 = **1 W** | Pacote DPAK/PowerPAK ou 2 P-FETs em paralelo — **PENDENTE DE VALIDAÇÃO** (Rds(on) real) |
| **Total dissipado na placa (pior caso)** | **≈ 5 W** | Distribuição térmica é trabalho da Fase 7 (layout) |

## 4. Conclusões que destravam a Fase 4

1. **F1 (fusível de entrada):** dimensionado em `03-protections-and-pcb.md` §1 (base: I_24_proj ≈ 12 A).
2. **Trilhas/planos de 24 V:** 12 A de entrada — dimensionamento em `03-protections-and-pcb.md` §4.
3. **Buck 5 V (U6 TPS54260):** carga real ~0,1 A → qualquer conversor 2–3 A serve; manter candidato.
4. A corrente de 5 V/3,3 V **não é limitante** em nenhum ponto do projeto.

---

*Pendências herdadas: V1 (datasheets), V2 (JLCPCB vazio — confirmado nesta sessão: `get_jlcpcb_database_stats` = 0 partes), V4 (periferia extra no 5 V — nesta topologia é irrelevante; os canais são alimentados do 24 V).*