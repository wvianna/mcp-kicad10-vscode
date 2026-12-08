# T-003 — Seleção e Justificativa de Componentes (Fase 2)

**Agente:** `electronics-component-engineer`
**Data:** 2026-12-08
**Dependências:** Fase 0 (concluída). Fase 1 (T-002) **não concluída formalmente** — decisões D-01..D-08 ainda sem aprovação humana; este trabalho usa as premissas padrão listadas em §1 e é condicional à sua confirmação.
**Status:** BOM preliminar entregue. Itens marcados `PENDENTE DE VALIDAÇÃO` exigem datasheet antes da Fase 3 (cálculos).

---

## 1. Requisitos (extraídos do memorial §5) e premissas

| Função | Faixa/elétrico | Interface | Ambiente | Restrições |
|---|---|---|---|---|
| MCU | 3,3 V, 170 MHz (proposto) | USB FS nativo, SWD, I2C, PWM, GPIO | Industrial −40..85 °C (TIPICO de família; confirmar por datasheet) | Montagem manual, custo moderado |
| Saída PWM ×2 | 24 Vcc, 5 A contínuos/canal, 240 W total | PWM isolado logicamente do pino do MCU | Cargas resistivas e indutivas | SOA, transientes, inversão de polaridade |
| Sensor ambiental | 1,71–3,6 V (BME280) | I2C (ADDR 0x76) ou SPI | Longe de fontes de calor | T, UR, pressão atmosférica |
| Entradas digitais ×2 | 24 Vcc nominal | Isolação galvânica | Campo industrial | Creepage/clearance (norma-alvo pendente: D-08) |
| Alimentação | 24 Vcc nominal (tolerância industrial típica 18–32 V — **PENDENTE DE VALIDAÇÃO** pela fonte real) | — | — | Barramentos 24V/5V/3,3V, proteções |

**Premissas não confirmadas (D-01..D-08 pendentes):**
- D-01: STM32G474 como candidato inicial (este documento mantém a comparação F4/H5 conforme pedido).
- D-02: topologia PWM **high-side** (carregador aterrado pelo lado negativo — padrão industrial).
- D-06: PWM 20 kHz (fora do auditivo).

---

## 2. Comparação de famílias STM32 (pedido do memorial §5.1)

Fonte: catálogo de símbolos KiCad locais (`MCU_ST_STM32G4`, verificação `search_symbols`, 2026-12-08) + tabela de decodificação de familias (Wikipedia STM32 — dado secundário, **TIPICO**, não substitui datasheet).

| Critério | STM32G474RET6 | STM32F407VGT6 (F4) | STM32H563 (H5) |
|---|---|---|---|
| Core | Cortex-M4F 170 MHz | Cortex-M4F 168 MHz | Cortex-M33 250 MHz |
| Flash / RAM | 512 KB / 128 KB | 1 MB / 192 KB (+64 KB CCM) | até 2 MB / 640 KB |
| GPIO em LQFP64 | **52 GPIO (simbolo KiCad confirma LQFP64)** | 100 pinos em LQFP100 (não existe F407 LQFP64 relevante) | variantes 64+ |
| USB | USB FS nativo (G4 tem PHY USB-C/PD na família — **PENDENTE DE VALIDAÇÃO** por datasheet, AN4585) | USB OTG FS + HS | USB FS |
| Timers PWM | TIM1/TIM8 avançados c/ deadtime, HRTIM, TIM15/16/17 | TIM1/TIM8 avançados | TIM1/TIM8 + HRTIM |
| ADC | 12-bit até 4 Msps, oversampler HW | 12-bit 2,4 MSPS | 16-bit — superior |
| Símbolo KiCad disponível | **Sim** (`MCU_ST_STM32G4:STM32G474RETx`) | Sim (família F4 padrão) | Não verificado nesta sessão |
| Montagem | LQFP64 10×10 mm, 0,5 mm pitch — viável hand-solder e JLCPCB | LQFP100 14×14 | LQFP64/100 |

**Justificativa da escolha: STM32G474RET6 (LQFP64).**
1. Recursos misturados (comparadores, OPAMPS, HRTIM, ADC rápido) sobram para o escopo (PWM×2, I2C, 2 entradas isoladas, USB, SWD) sem exigir LQFP100.
2. 52 GPIO em LQFP64 confirmados pelo símbolo KiCad — mapeamento de pinos viável com folga para todos os blocos do memorial (§8 lista 12 blocos; estimativa de ~40 GPIO — **a validar no esquemático**).
3. Bootloader ROM STM32 suporta DFU via USB em toda a família (fonte: Wikipedia/ST — "All STM32 microcontrollers have a ROM'ed bootloader"; a habilitação USB específica do G474 é **PENDENTE DE VALIDAÇÃO** via AN2606 antes de projetar o USB-C como caminho de programação; SWD permanece o caminho primário).
4. F407 exigiria LQFP100 (maior custo, maior área, montagem mais difícil) sem ganho real para este escopo.
5. H5 (M33, 16-bit ADC) é overkill para o memorial; custo/simbolização superiores. Se a equipe aceitar custo maior, H563 é alternativa defensível — decisão final do orquestrador.

---

## 3. Verificações elétricas entre blocos (regra do agente)

| Par de blocos | Nível/checagem | Resultado |
|---|---|---|
| BME280 ↔ STM32 (I2C) | VDD sensor 3,3 V; Vih/Vil STM32 em VDD=3,3 V | Compatível (mesmo barramento); pull-ups 4,7 kΩ para 3V3; desacoplamento 100 nF + 10 µF junto ao sensor |
| PC817 saída ↔ STM32 GPIO | Lado fototransistor: coletor puxado a 3V3; Vil do STM32 < 0,8 V típico (VDD 3,3 V — **PENDENTE DE VALIDAÇÃO** por datasheet) | Ok com resistor de pull-up; CTR 50–300 % (dado do símbolo KiCad — confirmar no datasheet PS817) garante saturação se If dimensionado (§4.5) |
| PWM STM32 → driver de gate | 3,3 V logic; driver deve aceitar Vih=3,3 V | Exige driver logic-level; MOSFET bare não pode ir direto do pino (regra do memorial §5.3) |
| Driver → gate MOSFET | Vgs drive precisa ser ≥ 4,5 V (logic-level) ou 10 V (não-logic) | Se driver for high-side bootstrap (ex.: LM5140), gate é ligado acima do 24 V — verificar Vgs máx (típico ±20 V) — **PENDENTE DE VALIDAÇÃO** |
| USB-C ↔ STM32 | CC1/CC2 com Rd 5,1 kΩ; D+/D− com ESD USBLC6-2SC6 (símbolo disponível) | Ok; VBUS 5 V não deve ir direto ao MCU (só se VBUS monitoring divider for projetado) |
| 24 V → 5 V (buck) → 3,3 V (LDO ou buck) | Corrente 3,3 V estimada: MCU ~100 mA + BME280 ~1 mA + pull-ups + periferia ≈ 200–300 mA | LDO 3,3 V de 5 V: P = (5−3,3) × 0,3 A ≈ 0,5 W → SOT-223 viável, mas buck 5→3,3 é mais térmico — decisão na Fase 3 |

---

## 4. BOM preliminar (v0.1)

> Regra dura aplicada: sem fonte verificada = `PENDENTE DE VALIDAÇÃO`. Base local JLCPCB **vazia** (0 partes — `get_jlcpcb_database_stats`), logo **nenhum preço/stock foi verificado**; coluna "Fonte" cita o que foi realmente consultado nesta sessão.

| Ref | Função | Valor/MPN candidato | Encapsulamento | Critério / margem | Fonte do dado | Status |
|---|---|---|---|---|---|---|
| U1 | MCU | STM32G474RET6 | LQFP64 10×10 | 52 GPIO ≥ demanda estimada (~40); 512 KB flash | Símbolo KiCad `MCU_ST_STM32G4:STM32G474RETx` (verificado) | PENDENTE DE VALIDAÇÃO (datasheet ST) |
| U2 | Sensor ambiental | BME280 | LGA-8 | T/UR/P; I2C 0x76 | Símbolo KiCad `Sensor:BME280` (verificado); datasheet Bosch pendente | PENDENTE DE VALIDAÇÃO |
| U3, U4 | Optoacopladores entradas | PC817C (ou ILD213T p/ CTR maior) | SO-4 / DIP-4 | If = 10 mA c/ R_in = 1,5 kΩ 1 W + antiparalelo 1N4148 por canal (A-02 resolvido, `03-protections-and-pcb.md` §3); CTR ≥ 50 % garante saturação c/ pull-up 10 k | Símbolo KiCad `Isolator:PC817` (verificado) | PENDENTE DE VALIDAÇÃO (curva CTR × If, V_R do LED — datasheet) |
| Q1, Q2 | MOSFET high-side 24V/5A | N-MOS **Vds classe 100 V**, Rds(on) ≤ 20 mΩ @ Vgs=10 V, Id ≥ 20 A, package PowerPAK SO-8 or DPAK | SO-8 / DPAK | 5 A contínuos; P_D ≈ 0,38 W @ duty 100 % (Fase 3, `02-power-stage.md` §2–4); **candidatos SiR620DP (30 V) e BSC010N04NS (40 V) REJEITADOS — abaixo do clamp do TVS** (A-01 resolvido) | Cálculo Fase 3; MPN ainda sem verificação | PENDENTE DE VALIDAÇÃO (datasheet/MPN — V1/V2) |
| U5 | Driver de gate high-side | **Driver high-side com charge-pump interno** (um por canal; classe LTC7000/LM5062 — não verificado) | SOIC-8 / TSSOP | Vih compatível 3,3 V; sustenta duty 100 %; sem rail extra (A-03/A-04 resolvidos em `02-power-stage.md` §6) | Cálculo Fase 3; MPN sem verificação | PENDENTE DE VALIDAÇÃO (datasheet/MPN — V1/V2) |
| U6 | Buck 24→5 V | TPS54260 (candidato) | MSOP-10 / VSON-10 / SSOP-10 (variants TPS54260DGQ/DRC no KiCad) | Vin 3,5–60 V (símbolo), Iout 2,5 A (símbolo) → cobre 5 V × ~1 A + margem para carga lógica; se corrente de 5 V crescer, migrar p/ 3 A+ | Símbolo KiCad `Converter_DCDC:TPS54260DGQ` (verificado existência) | PENDENTE DE VALIDAÇÃO (datasheet TI) |
| U7 | 5→3,3 V | LDO 500 mA (ex.: AMS1117-3.3 — verificar dissipação; ou buck TPS563201) | SOT-223 / SOT-563 | P = 1,7 V × 0,3 A ≈ 0,5 W | Não verificado nesta sessão | PENDENTE DE VALIDAÇÃO |
| D1 | ESD USB | USBLC6-2SC6 | SOT-23-6 | Vrwm 5,25 V USB — confirmar por datasheet ST | Símbolo KiCad `Power_Protection:USBLC6-2SC6` (verificado) | PENDENTE DE VALIDAÇÃO |
| J1 | USB-C receptacle | USB-C 16 pinos (montagem SMT) | — | CC Rd 5,1 kΩ externos; ESD D1 | Não verificado (footprint a escolher) | PENDENTE DE VALIDAÇÃO |
| F1 | Fusível 24 V | **Fusível time-lag 15 A, rating ≥ 58 V** (holder + element; chip fusível e PTC rejeitados) | Lâmina/holder | I_24_proj ≈ 12 A × 1,25 (Fase 3, `03-protections-and-pcb.md` §1) | Cálculo Fase 3 | PENDENTE DE VALIDAÇÃO (catálogo — V2) |
| TVS1 | Proteção 24 V | **SMBJ33A** (unidirecional, SMB) — SMBJ36A descartada (clamp ~58 V deixaria margem menor) | SMB | Clamp hipotético ~50,8 V < Vds classe 100 V; sequência J_IN→F1→TVS→P-FET | Cálculo Fase 3; clamp típico de catálogo — confirmar datasheet | PENDENTE DE VALIDAÇÃO (datasheet — V1) |
| D2..D3 | Flyback/continuação indutiva | **Schottky classe 100 V / 5–10 A em SMC ou DPAK** (SMA rejeitado: P_D indutivo até ~2,4 W) | SMC / DPAK | Cargas indutivas — obrigatório por canal (`02-power-stage.md` §5) | Cálculo Fase 3; MPN sem verificação | PENDENTE DE VALIDAÇÃO (datasheet/MPN — V1/V2) |
| R_gate, R_pulldown | Gate drive | 10 Ω / 100 kΩ (valores típicos a confirmar com driver) | 0603 | — | Proposta — validar Fase 3 | PENDENTE DE VALIDAÇÃO |
| SWD | Conector debug | Header 2×5 1,27 mm (SWDIO/SWCLK/NRST/3V3/GND) | — | Padrão ST-Link | Convenção de mercado | OK (não crítico) |
| R_I2C | Pull-ups I2C | 4,7 kΩ ×2 | 0603 | 400 kHz max BME280 — confirmar datasheet | Proposta | PENDENTE DE VALIDAÇÃO |
| C_* | Desacoplamento | 100 nF por VDD + 10 µF por rail + bulk 47–100 µF nos rails 5 V/24 V | 0603/0805/radial | Regra geral; valores finais Fase 3 | Prática consolidada | OK (prática) |

### 4.1 O que o esquema ainda não tem e a Fase 3 precisa fechar
- **Corrente total 24 V** (2×5 A + consumos auxiliares) → define F1, trilha de entrada, conector J_IN.
- **Dissipação por canal** (Rds(on) a 100 °C, θja do package, PWM duty) → define se Q1/Q2 precisam de plano de cobre ampliado ou dissipador.
- **Frequência de chaveamento do buck** (TPS54260: 500 kHz típico segundo símbolo — confirmar) → indutor e filtro.

---

## 5. Riscos elétricos classificados

| Severidade | Risco | Evidência / mitigação |
|---|---|---|
| **CRÍTICO** | Nenhuma seleção final pode ser travada enquanto a base JLCPCB estiver vazia — não há verificação de estoque/Basic/Extended nem preço | `get_jlcpcb_database_stats` = 0 partes. **Mitigação:** rodar `download_jlcpcb_database` (requer credenciais?) ou validar manualmente na Fase 3. |
| **ALTO** | MOSFET de potência: sem MPN verificado, o dimensionamento térmico de 5 A/canal (240 W total) depende de escolha com SOA e θja reais | Fase 3 obrigatória antes do esquemático (regra do memorial §7) |
| **ALTO** | Bootloader USB do G474 não confirmado — risco de projetar USB-C esperando programar via DFU e não conseguir | Confirmar AN2606; manter SWD como caminho garantido (memorial §5.2 exige isso) |
| MÉDIO | PC817 tem CTR baixo (50–300 % faixa larga e degradável com tempo) — entradas industriais podem exigir If alto ou opto com CTR maior (ILD213T) | Dimensionar If ≥ 5× I_LED_needed na Fase 3; alternativa escolhida na Fase 3 |
| MÉDIO | Ground split e creepage das entradas isoladas dependem da norma-alvo (D-08 pendente) | Sem D-08 não há distância de isolação fundamentada |
| MÉDIO | TPS54260 (2,5 A no símbolo) pode ser insuficiente se o 5 V alimentar mais carga prevista na Fase 3 | Recalcular I_5V na Fase 3; alternativa: TPS54531/TPS54331 |
| BAIXO | USBLC6-2SC6 capacitância ~poucos pF — ok p/ USB FS | Símbolo KiCad confirma aplicação |

---

## 6. O que o `schematic-engineer` precisa saber (handoff verbal)

1. **Nets sugeridas:** `+24V`, `+5V`, `+3V3`, `GND` (plano único, sem split se D-03 confirmar terra comum), `GND_ISO` (se isolação total das entradas — decisão D-03/D-08), `USB_D+`, `USB_D-`, `SWDIO`, `SWCLK`, `NRST`, `I2C_SDA`, `I2C_SCL`, `DI_1`, `DI_2`, `PWM_CH1`, `PWM_CH2`, `GATE_CH1`, `GATE_CH2`, `OUT_1`, `OUT_2`, `VBUS`.
2. **Alimentação:** 24 V → fuse/TVS → buck 5 V → LDO/buck 3,3 V. MCU e BME280 em 3,3 V.
3. **Pinagens a extrair dos datasheets antes de posicionar símbolos:** STM32G474RE (LQFP64, pinos VDD/VDDA/BOOT0/NRST/PA11/PA12 USB, PB timers), TPS54260 (VIN/EN/RT/VSENSE/COMP/BST/SW), USBLC6-2SC6 (IO1/IO2/GND/VBUS), PC817 (pinos LED/anodo-cátodo e fototransistor).
4. **Nunca ligar carga diretamente ao pino do MCU** (memorial §5.3): todo canal passa por driver + MOSFET.
5. **Não presumir VGS do MOSFET**: driver bootstrap eleva gate acima de 24 V; conferir Vgs(max) do MOSFET escolhido.

---

## 7. Pendências de validação (bloqueiam Fase 3)

| # | Item | Ação | Status Fase 3 (T-004) |
|---|---|---|---|
| V1 | Datasheets ST (STM32G474RE, AN2606, AN4585), Bosch BME280, TI TPS54260, MOSFET 100 V, Schottky 100 V, driver de gate, Toshiba PC817, ST USBLC6, fusível, P-FET | Baixar/anexar em `docs/datasheets/` e preencher parâmetros nas tabelas acima | **ABERTO** — cálculos Feitos sobre hipóteses declaradas (`docs/calculations/01..03`) |
| V2 | Base JLCPCB vazia — verificar estoque/preço/tier Basic | Rodar download ou lookup manual | **ABERTO** — reconfirmado vazio nesta sessão (`get_jlcpcb_database_stats` = 0) |
| V3 | D-01..D-08 aprovadas pelo humano/orquestrador | Premissas deste documento são condicionais | **RESOLVIDO** — aprovadas, ver `decisions.md` (2026-12-08) |
| V4 | Corrente real do barramento 5 V e 3,3 V (periferia adicional fora do memorial?) | Confirmar na Fase 1/3 | **RESOLVIDO (parcial)** — canais alimentados do 24 V; 5 V ~0,1 A, 3V3 ~0,22 A (`01-power-budget.md`); restante depende de periferia extra declarada |

### 7.1 Condições T-003 (A-01..A-04) — status pós-Fase 3

| ID | Condição | Onde foi resolvido |
|---|---|---|
| A-01 | Contradição Vds dos MOSFET candidatos | `02-power-stage.md` §1–2: critério corrigido p/ classe 100 V (clamp TVS × 1,3); candidatos 30/40 V rejeitados na tabela §4 acima |
| A-02 | Proteção de inversão de polaridade das entradas isoladas | `03-protections-and-pcb.md` §3.2: antiparalelo 1N4148 + R_in 1,5 kΩ 1 W |
| A-03 | Rail de alimentação do driver de gate | `02-power-stage.md` §6: driver com charge-pump interno — sem rail extra |
| A-04 | Limitação de duty do bootstrap | `02-power-stage.md` §6: resolvido por construção (charge-pump); restrição bootstrap declarada caso a opção (a) seja reaberta |

---

## 8. Evidências desta execução

> Nota T-004 (Fase 3): cálculos elétricos/térmicos em `../calculations/01-power-budget.md`, `02-power-stage.md`, `03-protections-and-pcb.md`.

| Verificação | Ferramenta | Resultado |
|---|---|---|
| Base JLCPCB | `get_jlcpcb_database_stats` | 0 partes (vazia) |
| Símbolos STM32G474 | `search_symbols "STM32G474RE"` | `MCU_ST_STM32G4:STM32G474RETx` — LQFP64, 52 GPIO, 512 KB, 170 MHz |
| Símbolos BME280 | `search_symbols "BME280"` | `Sensor:BME280` — LGA-8, I2C/SPI, 1,71–3,6 V |
| Símbolos USBLC6 | `search_symbols "USBLC6-2SC6"` | `Power_Protection:USBLC6-2SC6` — SOT-23-6 |
| Símbolos PC817 | `search_symbols "PC817"` | `Isolator:PC817` — Vce 35 V, CTR 50–300 % |
| Símbolos buck | `search_symbols "TPS54"` | TPS54260DGQ/DRC disponíveis (3,5–60 V, 2,5 A) |
| LM5140 | `search_symbols "LM5140"` | Ausente nos símbolos locais (driver a escolher/importar) |
| Partes registry | `search_parts_registry` | Ferramenta indisponível nesta sessão (erro) |
| Wikipedia STM32 | fetch_webpage | Dados de família ( secundário) — usado só como TIPICO, marcado como tal |

Nenhum parâmetro elétrico final foi declarado sem fonte; todos os itens sem fonte estão marcados `PENDENTE DE VALIDAÇÃO` na tabela §4.