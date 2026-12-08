# 03 — Proteções, Entradas Isoladas e PCB de Potência (T-004, Fase 3) — resolve A-02

**Agente:** `electronics-component-engineer` · **Data:** 2026-12-08

---

## 1. Fusível de entrada (F1) — fecha M-02

Base: I_24_proj ≈ 12 A (`01-power-budget.md` §2), tolerância da fonte 18–32 V (premissa pendente).

$$I_{fuse} \ge 1{,}25 \times 12\ \text{A} = 15\ \text{A}$$

**Decisão:** fusível de ação lenta (time-lag) de **15 A / 32 V…  no mínimo 50 V de rating** (o rating de tensão do fusível deve cobrir o bus + transientes — classe 58 V ou superior; `PENDENTE DE VALIDAÇÃO` por catálogo do fusível). Alternativa: PTC resetável não é adequado para 12 A contínuos (corrente de holding e resistência — rejeitado).

- Montagem: fusível de lâmina/blade (automotivo industrial) ou chip fusível de 32 V é **rejeitado** (tensão insuficiente para um bus que pode ver clamp de TVS). Formato: holder + element 15 A 58 V.
- O fusível protege a **placa** contra falha na fonte/carga; a fonte externa (≥ 12 A, não dimensionada aqui) deve ter proteção própria.

## 2. TVS e proteção de transientes (TVS1) — coerente com doc 02

| Item | Valor | Fonte |
|---|---|---|
| TVS de bus | **SMBJ33A** (unidir., SMB) | Escolha: clamp ~50,8 V < Vds classe 100 V — dado de catálogo típico, `PENDENTE DE VALIDAÇÃO` |
| Posição | Entre +24 V e GND, o mais próximo possível do conector/fusível | Boa prática |
| Sequência de entrada | J_IN → fusível → **P-FET inversão de polaridade (M-01)** → TVS → bulk | O P-FET protege a jusante de tudo; TVS a montante do P-FET para absorver inversão (ver §5) |
| Bulk 24 V | 100–220 µF (eletrítico) + 10 µF cerâmico | Prática; valor exato depende do buck (datasheet TPS54260 — pendente V1) |

Nota: com SMBJ33A o clamp (~50,8 V) fica **abaixo** do rating típico de 63 V de DPAKs 100 V... na verdade abaixo do Vds(100 V) do MOSFET escolhido — consistente com doc 02 §1.

## 3. Entradas digitais isoladas — resistor de entrada, LED e CTR (RESOLVE A-02)

### 3.1 Dimensionamento do lado de campo (LED do PC817)

Parâmetros hipotéticos do PC817 (`PENDENTE DE VALIDAÇÃO` — datasheet Toshiba): Vf(LED) ≈ 1,2 V; If necessário para saturação com CTR mínimo da faixa 50 % — adotando **If = 10 mA** por canal (folga ≥ 5× sobre a corrente de coletor necessária ~1–2 mA, conforme regra do §5 do componente-selection).

Faixa de tensão de entrada: 18–32 V (tolerância industrial declarada na seleção).

$$R_{in} = \frac{V_{in} - V_f - V_{protecao}}{I_f}$$

Com diodo de proteção série (queda 0,7 V) e Worst-case Vin = 18 V:

$$R_{in} = \frac{18 - 1{,}2 - 0{,}7}{0{,}010} = 1{,}61\ \text{k}\Omega$$

**Decisão:** R_in = **1,5 kΩ** por canal (padrão E24 próximo por baixo — garante If ≥ 10 mA no worst case baixo; verificar If no worst case alto: (32 − 1,9)/1500 ≈ 20 mA — abaixo de If máx típico de classe ~50 mA; `PENDENTE DE VALIDAÇÃO` pelo datasheet).

Dissipação no resistor (worst case 32 V):

$$P_R = I^2 R = 0{,}02^2 \times 1500 = 0{,}6\ \text{W}$$

**Decisão:** resistor de **1 W** (derating ≥ 1,6× — regra conservadora de projeto; pacote 2512 ou 2× 0,75 kΩ em série/paralelo 1206 p/ área). Usar 2 resistores 750 Ω... não padronizado: **2512 1,5 kΩ 1 W** ou **1 kΩ + 500 Ω**.

### 3.2 Proteção de inversão de polaridade no LED (A-02)

Rating de tensão reversa do LED é tipicamente ~5–6 V (dado típico de classe opto — **PENDENTE DE VALIDAÇÃO**). Solução mínima e barata:

- **D3/D4: diodo em antiparalelo com o LED** (ex. 1N4148W ou classe — reversa ~75 V >> 32 V): na inversão de polaridade o diodo conduz e **gruda** a tensão reversa do LED em ~0,7 V. Simples, um componente por canal.
- Alternativa descartada: ponte reta (4 diodos, mais área; desnecessária para um LED).

Corrente no diodo de antiparalelo durante inversão: limitada por R_in (32 V / 1,5 kΩ ≈ 21 mA — dentro do If do 1N4148... valor típico 200 mA contínuo; ok, `PENDENTE DE VALIDAÇÃO` confirmado).

**A-02 resolvido.**

### 3.3 Lado lógico e CTR

- Coletor com pull-up 10 kΩ a 3V3; Vil/Vih do STM32 já verificados na seleção §3 (pendência datasheet mantida).
- Com If = 10 mA e CTR mínimo da faixa 50 % (hipótese): Ic disponível ≈ 5 mA — satura bem o pull-up de 10 kΩ (I needed ≈ 0,33 mA). Mesmo com CTR degradado a 20 % ao longo da vida (dado típico de envelhecimento de classe — `PENDENTE DE VALIDAÇÃO`), Ic ≈ 2 mA > 0,33 mA. OK.
- Filtro: RC simples no coletor (10 kΩ + 100 nF → τ ≈ 1 ms — debounce de campo) ou firmware; decidir no esquema (M-05 fechado: R de entrada = 1,5 kΩ 1 W, antiparalelo 1N4148, RC de filtro 10 k/100 n).

### 3.4 TVS/varistor no lado de campo

Para transientes de campo, adicionar por entrada um TVS unidir. classe 33 V (SMBJ33A repetido) ou varistor — `PENDENTE DE VALIDAÇÃO` se o ambiente exigir; D-08 dispensa requisito normativo, então deixo como **footprint reserva opcional** (não entra na BOM mínima).

## 4. Trilhas de potência (IPC-2152 como referência de engenharia — D-08)

Parâmetros de projeto: **cobre 2 oz (70 µm)**, 4 camadas (D-04), ΔT admisso de 10 °C (conservador; IPC-2152 como referência — texto normativo inacessível, limitação registrada na seleção §1/D-08).

| Net | Corrente | Decisão de cobre |
|---|---|---|
| 24 V entrada (após fusível, até P-FET e distrib) | 12 A | **Plano de cobre (camada Power) ou trilha ≥ 15 mm**; via camada 2 oz. Trilha de 15 mm/2 oz a 10 °C ΔT: capacidade típica de classe ~10–12 A (gráfico de classe — **PENDENTE DE VALIDAÇÃO**: gráfico IPC-2152; sem ele, dimensionar por plano, não por trilha fina) |
| CH1 (24 V→dreno→carga) | 5 A | Trilha ≥ 6 mm 2 oz, ou melhor: **plano dedicado** com via para o DPAK |
| CH2 | 5 A | Idem |
| Saída para conectores | 5 A/canal | Conector e trilha dimensionados juntos |

Regra prática desta placa (registrar como decisão de layout): **correntes de canal usam camada Power (plano) e troncos curtos; nada de 5 A em trilha fina de sinal.** Comprimento e ΔT finais pertencem à Fase 7.

### 4.1 Vias

Via única 0,5 mm perfuração + cobre 2 oz plating: capacidade ~2 A (regra de classe — `PENDENTE DE VALIDAÇÃO` por IPC-2152). Para 5 A: **≥ 4 vias 0,5 mm** (ou 2× 0,8 mm) por passagem de plano→componente, incluindo as térmicas do DPAK. Vias de 0,3 mm ficam só para sinal.

### 4.2 Creepage das entradas isoladas (D-08)

Boa prática conservadora (sem norma declarada): **creepage/clearance ≥ 3 mm** entre o lado de campo (R_in, cathodes do opto, net +24V_FIELD) e o lado lógico (GND/3V3), incluindo sob o corpo do optoacoplador (slot/moat no plano GND se a distância de trilha não bastar). Ground split: `GND` (lógica/potência, terra comum — D-03) e `GND_ISO` (retorno do coletor das entradas isoladas, conectado a 3V3-GND em **um** ponto ou deixado como retorno lógico curto — decidir no esquema; o memorial exige isolação efetiva em todo o caminho: LED isolado pelo opto, coletor no lado lógico).

## 5. P-FET de inversão de polaridade (M-01) — complementa fusível

P-MOSFET high-side na entrada: Vds ≥ −100 V (simétrico ao N), Id ≥ 20 A, Rds(on) hipotético 10 mΩ → P = 10² × 0,01 = 1 W (doc 01 §3). DPAK/PowerPAK com plano. Gate com TVS zener 12–15 V gate-fonte para limitar Vgs em transientes de inversão (Vgs máx típico ±20 V — `PENDENTE DE VALIDAÇÃO`). O TVS de bus a montante (§2) absorve a energia; sem TVS a montante, P-FET sozinho em inversão vê clamp do seu body diode... por isso a ordem J_IN → fusível → P-FET → TVS não é suficiente: **TVS de bus deve ficar entre fusível e P-FET** ou o fusível opera na inversão via TVS. Correção da sequência: **J_IN → fusível → TVS (clamp inverso/uni) → P-FET → resto da placa**.

## 6. Resumo

| Item | Decisão | Status |
|---|---|---|
| F1 | Fusível time-lag 15 A, rating ≥ 58 V, holder + element | Dimensionado (catálogo pendente V1/V2) |
| TVS1 | SMBJ33A após fusível, antes do P-FET | Coerente com Vds 100 V |
| Polaridade reversa 24 V | P-FET classe −100 V/20 A | M-01 fechado (MPN pendente) |
| Entradas isoladas | R 1,5 kΩ 1 W + antiparalelo 1N4148 + RC 10k/100n | **A-02 resolvido** (valores de datasheet pendentes) |
| Trilhas | Plano Power 2 oz para 12 A/5 A; ≥ 4 vias 0,5 mm por 5 A | Diretrizes Fase 7 |
| Creepage | ≥ 3 mm campo↔lógica | D-08 (boa prática) |

---

*Pendências: MPNs e parâmetros de datasheet (fusível, P-FET, TVS, 1N4148, PC817) — V1/V2; gráficos IPC-2152 inacessíveis (limitação registrada).*