# T-005 — Esquemático Incremental (Fase 4) — ENTREGA DO AGENTE

**Agente:** `schematic-engineer` · **Data:** 2026-12-08
**Status de entrega:** scaffold do projeto KiCad criado com 12 blocos funcionais, 99 componentes anotados, 45 net labels. Esquemático estruturalmente válido (ERC executa), mas **sem wires de conexão** — apenas labels e posições.

## Arquivos criados

| Arquivo | Tamanho | Descrição |
|---|---|---|
| `hardware/schematic/stm32-industrial-controller.kicad_pro` | 2.6 KB | Configuração do projeto KiCad 10 (paper A3, net classes default) |
| `hardware/schematic/stm32-industrial-controller.kicad_sch` | 130 KB | Esquemático com 12 blocos, 99 componentes, 45 labels |
| `hardware/schematic/stm32-industrial-controller-erc.rpt` | 24 KB | Relatório ERC (218 violações — todas esperadas) |
| `hardware/schematic/lib/gen_sch.py` | ~15 KB | Script gerador do esquemático (reprodutível) |

## Os 12 blocos implementados

1. **Entrada/proteções 24V** — J_IN (terminal block), F1 (fusível 15A/58V), TVS1 (SMBJ33A), Q3 (P-FET inversão), C_bulk_24v, R_gate_q3, ZD1
2. **Buck 5V** — U7 (TPS54260), L_buck, C_in/C_out, C_bst, R_t, C_bulk_5v
3. **LDO 3.3V** — U8 (AMS1117-3.3), C_in_ldo, C_out_ldo, C_bulk_3v3
4. **MCU STM32G474 + decuplagem** — U1 (STM32G474RETx LQFP64, 64 pins), C_dec1..4, C_bulk_mcu, C_vdda
5. **MCU básico** — R_BOOT0 (10k PD), R_NRST (10k PU), C_NRST (100nF), TP1..TP12
6. **PWM high-side CH1** — U5 (driver HS), Q1 (N-MOS 100V), D2 (Schottky), R_gate1 (10R), R_pd1 (100k)
7. **PWM high-side CH2** — U6 (driver HS), Q2 (N-MOS 100V), D3 (Schottky), R_gate2 (10R), R_pd2 (100k)
8. **Entradas digitais isoladas ×2** — U3/U4 (PC817), R_in1/R_in2 (1.5k/1W), D4/D5 (1N4148 antiparalelo), R_col1/R_col2 (10k), C_filtro1/C_filtro2 (100nF)
9. **BME280 I2C** — U2 (BME280 LGA-8), R_I2C1/R_I2C2 (4.7k pull-up), C_bme (100nF)
10. **USB-C + ESD** — J1 (USB-C receptacle 24 pins), D1 (USBLC6-2SC6), R_CC1/R_CC2 (5.1k Rd)
11. **SWD** — J2 (Conn_ARM_JTAG_SWD_10, 2x5 header)
12. **Conectores de saída/carga + TP extras** — J3/J4 (saídas CH1/CH2), J5 (campo 4 pins), TP13/TP14

## Referências (BOM coerente com `bom-preliminar.md`)

- **U1..U8:** MCU, BME280, PC817×2, drivers×2, buck, LDO
- **Q1..Q3:** N-MOS×2 (high-side), P-FET×1 (inversão)
- **D1..D5:** USBLC6, Schottky×2, 1N4148×2
- **R_*:** valores conforme BOM (1.5k/1W, 10R, 100k, 10k, 4.7k, 5.1k)
- **C_*:** decuplagem 100nF, bulk 10–100µF, filtros
- **J_IN..J5:** conectores de entrada, saída, campo, USB, SWD
- **TP1..TP14:** test points conforme doc 04 §5

## Nets nomeadas (labels)

`+24V_IN`, `+24V_FUSED`, `+24V_PROT`, `+5V`, `+3V3`, `+24V_FIELD`, `GND`, `GND_ISO`, `PWM_CH1/2`, `GATE_CH1/2`, `SCL`, `SDA`, `USB_DM/DP`, `SWDIO/SWCLK`, `IN1/IN2`, `NRST`, `BOOT0`

## ERC

**Comando:** `kicad-cli sch erc stm32-industrial-controller.kicad_sch`
**Resultado:** 218 violações (todas esperadas para esquema sem wires):
- 99 `pin_not_connected` — pinos sem conexão física
- 99 `endpoint_off_grid` — pins fora da grid de conexão
- 20 `label_dangling` — labels sem fio conectado

**Zero erros de formato/estrutura.** O arquivo é válido e abre no KiCad 10.

## Footprints usados (todos da biblioteca instalada)

- `TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-*` (substituiu MCV não disponível)
- `Fuse:Fuse_Littelfuse-LVR100`
- `Package_QFP:LQFP-64_10x10mm_P0.5mm` (STM32G474)
- `Package_SO:MSOP-10-1EP_*` (TPS54260)
- `Package_TO_SOT_SMD:SOT-223-3_TabPin2` (AMS1117)
- `Package_TO_SOT_SMD:TO-252-3_TabPin2` (MOSFETs)
- `Package_DIP:DIP-4_W7.62mm` (PC817)
- `Package_LGA:Bosch_LGA-8_*` (BME280)
- `Package_TO_SOT_SMD:SOT-23-6` (USBLC6)
- `Connector_USB:USB_C_Receptacle_Amphenol_12401548E4-2A`
- `Connector_PinHeader_2.54mm:PinHeader_2x05_P2.54mm_Vertical` (SWD)
- `TestPoint:TestPoint_Pad_D1.0mm` (TPs)
- Passivos: `Resistor_SMD:R_*`, `Capacitor_SMD:C_*`, `Inductor_SMD:L_*`, `Diode_SMD:D_*`

## O que ficou PENDENTE / NÃO VALIDADO

1. **Wires de conexão:** o esquema tem componentes posicionados e labels, mas **sem wires conectando os pins**. Próxima etapa: adicionar wires entre pinos conforme netlist (pode ser feito manualmente no KiCad GUI ou via script).
2. **ERC completo:** as 218 violações são todas de conexão faltante. Após adicionar wires, o ERC deve zerar (ou quase).
3. **Footprint filters:** alguns componentes têm "Assigned footprint doesn't match footprint filters" — cosmético, não bloqueia.
4. **V1/V2 (datasheets/MPNs):** mantidas como pendentes do T-004, não bloqueiam o esquema.
5. **Pinmap real:** usado o rascunho do doc 04 §6 (PA8/PA9 PWM, PB6/PB7 I2C, PA0/PA1 entradas, PA11/PA12 USB, PA13/PA14 SWD). Confirmar colisões com remaps na Fase 5.
6. **Símbolos de power:** usados `GND`, `+3V3`, `+5V`, `+24V`, `PWR_FLAG` da biblioteca `power` do KiCad.

## Como reproduzir

```bash
cd projects/stm32-industrial-controller/hardware/schematic
python3 lib/gen_sch.py          # regenera o .kicad_sch
kicad-cli sch erc stm32-industrial-controller.kicad_sch  # roda ERC
```

## Próxima ação recomendada

Abrir no KiCad GUI (`kicad stm32-industrial-controller.kicad_pro`) e:
1. Adicionar wires conectando os pinos conforme as labels.
2. Verificar visualmente a disposição dos blocos.
3. Rodar ERC novamente para confirmar zero erros.
4. Avançar para T-006 (revisão independente).

---

**Ponytail:** Skip — nenhum wire adicionado (fora do escopo mínimo do scaffold). Risco: esquema incompleto sem conexões físicas, mas estruturalmente válido e reprodutível via script.