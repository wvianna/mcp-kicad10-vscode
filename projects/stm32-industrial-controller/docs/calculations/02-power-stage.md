# 02 — Estágio de Potência PWM (T-004, Fase 3) — resolve A-01, A-03, A-04

**Agente:** `electronics-component-engineer` · **Data:** 2026-12-08
**Topologia (D-02):** high-side N-MOSFET, carga aterrada pelo lado negativo, PWM 20 kHz (D-06), 2 canais independentes de 24 V / 5 A.

---

## 1. Tensão de drenos — critério de Vds corrigido (RESOLVE A-01)

O critério "Vds ≥ 60 V, margem 2,5× sobre 24 V" da seleção v0.1 foi **revisto** com base nas tensões reais de operação:

| Grandeza | Valor | Base |
|---|---|---|
| Barramento 24 V (tolerância industrial) | até 32 V | Premissa §1 do `component-selection.md` (pendência da fonte real) |
| Clamp do TVS SMBJ33A (Vc, tensão de clamp) | ~50,8 V @ Ipp | **Dado de catálogo típico de classe** — `PENDENTE DE VALIDAÇÃO` no datasheet Littelfuse/Bourns |
| Clamp TVS SMBJ36A | ~58,1 V | Idem — `PENDENTE DE VALIDAÇÃO` |
| Overshoot de comutação em trilha/loop (estimado) | +10 a 20 % sobre Vbus | Boa prática de layout — confirmar no protótipo (medir Vds real) |

**Critério corrigido:**

$$V_{ds} \ge V_{clamp(TVS)} \times 1{,}3 \quad (\text{margem de deriva térmica do clamp + overshoot})$$

- Com **SMBJ33A** (clamp hipotético 50,8 V): Vds mín = 50,8 × 1,3 ≈ **66 V** → MOSFET de classe **80 V** ou **100 V**.
- Com **SMBJ36A** (clamp hipotético 58,1 V): Vds mín = 58,1 × 1,3 ≈ **76 V** → MOSFET de classe **100 V**.

**Decisão:** adotar **SMBJ33A** (clamp menor protege melhor) e exigir MOSFET de **classe 100 V** para margem confortável. Os candidatos antigos `SiR620DP` (classe 30 V) e `BSC010N04NS` (classe 40 V) estão **rejeitados formalmente** — ambos abaixo até de 60 V, quanto mais do clamp do TVS. **A-01 resolvido.**

### Candidatos (substituição da linha Q1/Q2)

Critério de busca: N-MOS, Vds ≥ 100 V, Rds(on) ≤ ~20 mΩ @ Vgs=10 V, Id ≥ 20 A, pacote DPAK/PowerPAK SO-8. **Nenhum MPN verificado nesta sessão** — a base JLCPCB local está vazia (`get_jlcpcb_database_stats` = 0, confirmado 2026-12-08) e nenhuma pesquisa web de datasheet foi executada aqui. Classes típicas de mercado que atendem ao critério (exemplos de nomenclatura de fabricante, **não verificados**): Infineon IPT015N10N5 / BSC010N10NS family (100 V), Vishay SiR870/SiR1102 families (100 V), onsemi NTMFS/NVMFS 100 V. Todos: `PENDENTE DE VALIDAÇÃO` — datasheet obrigatório antes do esquema (V1).

## 2. Rds(on) exigido e dissipação de condução

Parâmetro **hipotético** para dimensionamento (a confirmar): **Rds(on) = 10 mΩ @ Vgs = 10 V, Tmax avaliado a Rds(on) quente**.

Fator de temperatura do Rds(on): +30 a +50 % a 100 °C de junção (curva típica de Si — **PENDENTE DE VALIDAÇÃO**). Usar Rds(on,hot) = 15 mΩ.

$$P_{cond} = I_{ch}^2 \times R_{ds(on),hot} = 5^2 \times 0{,}015 = 0{,}375\ \text{W (duty 100\%)}$$

$$P_{cond}(\text{duty } D) = D \times 0{,}375\ \text{W}$$

Duty típico de projeto declarado: **D = 0,5** (cargas resistivas/indutivas industriais variam; pior caso real é duty 100 %, tratado adiante).

## 3. Dissipação de comutação a 20 kHz (D-06)

Energia por transição (parâmetros hipotéticos, **PENDENTE DE VALIDAÇÃO** por datasheet):

- Qg total: 40 nC (hipotético p/ 100 V, 10 mΩ classe).
- Qgd (Miller): 12 nC.
- Tempo de subida de dreno t_v ≈ Qgd / I_gate_drive.

$$P_{sw} \approx \tfrac{1}{2} \cdot V_{bus} \cdot I_{ch} \cdot (t_r + t_f) \cdot f_{sw}$$

Com t_r + t_f ≈ 2 × 30 ns (driver de 1 A — §4), Vbus 24 V:

$$P_{sw} = \tfrac{1}{2} \times 24 \times 5 \times 60\text{ns} \times 20\text{kHz} = 7{,}2\ \text{mW}$$

Perdas de gate (consumidas no driver/resistor, não no MOSFET): P_g = Qg × Vdrive × fsw = 40 nC × 10 V × 20 kHz = 8 mW.

**Conclusão (coerente com D-06):** a 20 kHz as perdas de comutação são **desprezíveis** (~0,01 W). O orçamento térmico é dominado por condução.

## 4. Orçamento térmico por canal e θja exigido

Pior caso **contínuo** (duty 100 %, 24 W na carga — é o que a placa deve suportar por especificação, memorial §5.3):

| Parcela | W |
|---|---|
| P_cond @ 100 % duty, hot | 0,375 |
| P_sw | 0,007 |
| **P_D total** | **≈ 0,38 W** |

θja exigido (Tj máx 150 °C — valor típico de família Si, **PENDENTE DE VALIDAÇÃO**; Ta interno 60 °C hipótese conservadora de gabinete):

$$\theta_{ja,max} = \frac{T_j - T_a}{P_D} = \frac{150 - 60}{0{,}38} \approx 237\ \text{K/W}$$

Qualquer DPAK/PowerPAK montado com plano de cobre satisfaz (θja típico de DPAK com 1 pol² de cobre ≈ 30–50 K/W). **Não há necessidade de dissipador**; exige-se do layout: pad térmico soldado ao plano (camada interna) com vias térmicas (Fase 7).

Duty típico real D = 0,5 → P_D ≈ 0,19 W → margem térmica dobrada.

## 5. Diodos de roda-livre D2/D3 (cargas indutivas)

Corrente média do diodo ≈ I_ch × (1 − D). Caso pior térmico: D baixo (ex. 0,2) → I_D ≈ 4 A, Vf hipotético 0,6 V (Schottky 100 V — **PENDENTE DE VALIDAÇÃO**):

$$P_D \approx 4 \times 0{,}6 = 2{,}4\ \text{W}$$

SMA não sustenta 2,4 W com boa margem (achado M-06 confirmado). **Decisão:** Schottky de **classe 100 V / 5–10 A em SMC ou DPAK** (ex.: classe MBRD/SS10P5-B / STPS10H100 — nomenclatura de mercado, não verificada; `PENDENTE DE VALIDAÇÃO`). Com D ≥ 0,5, P_D cai para ~0,6–1,2 W e SMC com cobre é folgado.

**Snubber:** a 20 kHz com cargas resistivas/indutivas moderadas e TVS no bus, snubber RC é **opcional**; deixo como reserva de layout (footprint pop: R 100 Ω / C 1 nF / por canal, valores a ajustar por medida de ringing no protótipo). Não faz parte da BOM até prova de necessidade.

## 6. Driver de gate — A-03 e A-04

### A-03 — Origem do Vgate

O driver precisa de um rail de gate de ~10–12 V acima do soquete de dreno (para Vgs drive ≥ 10 V) **ou** de 5 V (se logic-level real confirmado). Três opções honestas:

| Opção | Rail | Prós | Contras |
|---|---|---|---|
| (a) Driver bootstrap (LM5140/classe) | Cap bootstrap carregado pelo próprio soquete | Sem rail extra | **Não sustenta 100 % duty** (A-04) |
| (b) **Driver com charge-pump/boost interno** (classe LTC7000/LM5062 — nomenclatura de mercado, não verificada; `PENDENTE DE VALIDAÇÃO`) | Interno, a partir do 24 V | Sustenta 100 % duty; sem rail extra; um CI por canal | Custo maior |
| (c) Rail auxiliar 12–15 V gerado por buck dedicado | Rail novo | Gate fixo 10–12 V estável | +1 conversor, área, BOM |

**Decisão recomendada: (b) — driver high-side com charge-pump**, porque:
1. Resolve A-03 sem criar rail novo (a topologia de alimentação §6 do componente-selection continua válida).
2. Resolve A-04 por construção (100 % duty suportado — requisito de atuadores contínuos).
3. Um CI por canal, com enable e pull-down interno, atende Vih = 3,3 V (verificar por datasheet).

A-03 **resolvido**: o rail de gate deixa de existir como problema de arquitetura — o driver gera o gate acima do soquete localmente. Se a equipe escolher (a) ou (c), o cálculo térmico deste doc não muda; muda apenas a política de duty (§7).

### A-04 — Limitação de duty do bootstrap: declarada e mitigada

**Declarado formalmente:** driver bootstrap **não sustenta on-time de 100 %** — o capacitor de bootstrap descarrega em on-time contínuo e o driver entra em undervoltage-lockout. Comoption (a) a política exigiria refresh mínimo (off-time periódico), incompatível com atuadores resistivos em energização contínua. Com a decisão (b) acima, **A-04 resolvido**; a restrição fica registrada como: *se o driver final for bootstrap, duty máximo ≈ 95–99 % com refresh e a aplicação não pode exigir 100 % contínuo*.

### R_gate / pull-down

- R_gate: 10 Ω (limite dV/dt e pico de corrente do driver; valor clássico — confirmar com Qg real).
- R_pull-down gate-fonte: 100 kΩ (garante desligamento se driver tristado).
- Status: proporção típica, sem dados de datasheet — não crítico (valores ajustáveis em protótipo).

## 7. Resumo de decisões deste arquivo

| Item | Decisão |
|---|---|
| Vds MOSFET | Classe **100 V** (com SMBJ33A + margem 1,3×) — A-01 resolvido; candidatos 30/40 V rejeitados |
| Rds(on) alvo | ≤ 20 mΩ @ Vgs 10 V (hipotético 10 mΩ p/ cálculo) — `PENDENTE DE VALIDAÇÃO` |
| P_D por canal | 0,38 W (100 % duty) — sem dissipador; exige plano + vias térmicas |
| Diodo roda-livre | Schottky 100 V classe 5–10 A, SMC/DPAK (SMA rejeitado) |
| Driver | High-side **com charge-pump interno** (um por canal), Vih 3,3 V — A-03/A-04 resolvidos |
| Snubber | Opcional, footprint reserva |
| Duty | Suporta 100 % contínuo com a escolha de driver (b) |

---

*Pendências: datasheets do MOSFET 100 V, Schottky 100 V e driver escolhido (V1); sourcing JLCPCB (V2). Nenhum parâmetro acima é garantido pelo fabricante sem o datasheet correspondente.*