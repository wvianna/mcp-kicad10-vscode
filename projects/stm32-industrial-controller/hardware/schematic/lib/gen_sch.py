#!/usr/bin/env python3
"""
Gerador do esquemático stm32-industrial-controller (12 blocos).
Formato KiCad 10 (.kicad_sch version 20260101).
Gera: stm32-industrial-controller.kicad_sch
Uso: python3 gen_sch.py  (executa no diretório hardware/schematic/)
"""
import uuid, os, sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "stm32-industrial-controller.kicad_sch")
ROOT_UUID = "a1b2c3d4-e5f6-7890-abcd-ef1234567890"

def u():
    return str(uuid.uuid4())

# ---------------------------------------------------------------------------
# Helpers de s-expression
# ---------------------------------------------------------------------------
def indent(n):
    return "\t" * n

lines = []
def w(s=""):
    lines.append(s)

def sym_open(lib_id, at_x, at_y, rot=0, unit=1, dnp=False, in_bom=True, on_board=True):
    """Abre um (symbol ...) com lib_id e posição."""
    w(f"{indent(1)}(symbol")
    w(f"{indent(2)}(lib_id \"{lib_id}\")")
    w(f"{indent(2)}(at {at_x} {at_y} {rot})")
    w(f"{indent(2)}(unit {unit})")
    w(f"{indent(2)}(body_style 1)")
    w(f"{indent(2)}(exclude_from_sim no)")
    w(f"{indent(2)}(in_bom {'yes' if in_bom else 'no'})")
    w(f"{indent(2)}(on_board {'yes' if on_board else 'no'})")
    w(f"{indent(2)}(in_pos_files yes)")
    w(f"{indent(2)}(dnp {'yes' if dnp else 'no'})")
    w(f"{indent(2)}(uuid \"{u()}\")")
    return sym_open._cur  # placeholder

_cur_uuid = None
def sym_close():
    w(f"{indent(1)})")

def prop(name, value, x, y, rot=0, hide=True):
    h = "hide yes" if hide else "hide no"
    w(f"{indent(2)}(property \"{name}\" \"{value}\"")
    w(f"{indent(3)}(at {x} {y} {rot})")
    w(f"{indent(3)}({h})")
    w(f"{indent(3)}(show_name no)")
    w(f"{indent(3)}(do_not_autoplace no)")
    w(f"{indent(4)}(effects")
    w(f"{indent(5)}(font")
    w(f"{indent(6)}(size 1.27 1.27)")
    w(f"{indent(5)})")
    w(f"{indent(4)})")
    w(f"{indent(2)})")

def pin(num):
    w(f"{indent(2)}(pin \"{num}\"")
    w(f"{indent(3)}(uuid \"{u()}\")")
    w(f"{indent(2)})")

def instances(ref, unit=1):
    w(f"{indent(2)}(instances")
    w(f"{indent(3)}(project \"stm32-industrial-controller\"")
    w(f"{indent(4)}(path \"/{ROOT_UUID}\"")
    w(f"{indent(5)}(reference \"{ref}\")")
    w(f"{indent(5)}(unit {unit})")
    w(f"{indent(4)})")  # fecha path
    w(f"{indent(3)})")  # fecha project
    w(f"{indent(2)})")  # fecha instances

def wire(x1, y1, x2, y2):
    w(f"{indent(1)}(wire")
    w(f"{indent(2)}(pts")
    w(f"{indent(3)}(xy {x1} {y1}) (xy {x2} {y2})")
    w(f"{indent(2)})")
    w(f"{indent(3)}(stroke")
    w(f"{indent(4)}(width 0)")
    w(f"{indent(4)}(type default)")
    w(f"{indent(3)})")
    w(f"{indent(2)}(uuid \"{u()}\")")
    w(f"{indent(1)})")

def label(name, x, y, rot=0, justify="left"):
    w(f"{indent(1)}(label \"{name}\"")
    w(f"{indent(2)}(at {x} {y} {rot})")
    w(f"{indent(3)}(effects")
    w(f"{indent(4)}(font")
    w(f"{indent(5)}(size 1.27 1.27)")
    w(f"{indent(4)})")
    w(f"{indent(4)}(justify {justify} bottom)")
    w(f"{indent(3)})")
    w(f"{indent(2)}(uuid \"{u()}\")")
    w(f"{indent(1)})")

def global_label(name, x, y, rot=0, shape="input"):
    w(f"{indent(1)}(global_label \"{name}\"")
    w(f"{indent(2)}(shape {shape})")
    w(f"{indent(2)}(at {x} {y} {rot})")
    w(f"{indent(3)}(effects")
    w(f"{indent(4)}(font")
    w(f"{indent(5)}(size 1.27 1.27)")
    w(f"{indent(4)})")
    w(f"{indent(3)})")
    w(f"{indent(2)}(uuid \"{u()}\")")
    w(f"{indent(1)})")

def text(x, y, size, text_str, rot=0, hjustify="center", vjustify="center"):
    w(f"{indent(1)}(text \"{text_str}\"")
    w(f"{indent(2)}(at {x} {y} {rot})")
    w(f"{indent(3)}(effects")
    w(f"{indent(4)}(font")
    w(f"{indent(5)}(size {size} {size})")
    w(f"{indent(4)})")
    w(f"{indent(4)}(justify {hjustify} {vjustify})")
    w(f"{indent(3)})")
    w(f"{indent(2)}(uuid \"{u()}\")")
    w(f"{indent(1)})")

# ---------------------------------------------------------------------------
# Componente completo: symbol com propriedades, pins e instâncias
# ---------------------------------------------------------------------------
_comp_count = [0]

def component(lib_id, ref, value, footprint, x, y, rot=0, unit=1,
              pins=None, extra_props=None, dnp=False, in_bom=True):
    """Emite um componente completo."""
    _comp_count[0] += 1
    w(f"{indent(1)}(symbol")
    w(f"{indent(2)}(lib_id \"{lib_id}\")")
    w(f"{indent(2)}(at {x} {y} {rot})")
    w(f"{indent(2)}(unit {unit})")
    w(f"{indent(2)}(body_style 1)")
    w(f"{indent(2)}(exclude_from_sim no)")
    w(f"{indent(2)}(in_bom {'yes' if in_bom else 'no'})")
    w(f"{indent(2)}(on_board yes)")
    w(f"{indent(2)}(in_pos_files yes)")
    w(f"{indent(2)}(dnp {'yes' if dnp else 'no'})")
    w(f"{indent(2)}(uuid \"{u()}\")")
    # Properties
    prop("Reference", ref, x, y - 2.54, hide=False)
    prop("Value", value, x, y + 2.54)
    if footprint:
        prop("Footprint", footprint, x, y + 5.08)
    prop("Datasheet", "", x, y + 7.62)
    if extra_props:
        for k, v in extra_props.items():
            prop(k, v, x, y + 10.16)
    # Pins
    if pins:
        for p in pins:
            pin(str(p))
    else:
        # Default: pins 1..2 for passive, 1..N for IC
        pass
    # Instances
    instances(ref, unit)
    w(f"{indent(1)})")

def passive(lib_id, ref, value, footprint, x, y, rot=0, pins=(1, 2)):
    """Componente passivo simples (R, C, L, D)."""
    component(lib_id, ref, value, footprint, x, y, rot, pins=pins)

def ic(lib_id, ref, value, footprint, x, y, rot=0, pins=None, unit=1):
    """CI/computador."""
    component(lib_id, ref, value, footprint, x, y, rot, unit=unit, pins=pins)

def power_sym(name, x, y, rot=0):
    """Símbolo de power (GND, +3.3V, etc.)."""
    component(f"power:{name}", f"#{name}", name, "", x, y, rot, pins=(1,))

# ---------------------------------------------------------------------------
# BLOCOS
# ---------------------------------------------------------------------------
# Grade: 2.54mm. Posições em mm (KiCad usa mm internamente).
# Layout horizontal: cada bloco ~60mm de largura, espaçados 20mm.
# Y: topo a 20mm, blocos descendo.

# Cores de posição por bloco (x center, y top)
BX = [10, 90, 170, 250, 330, 410, 490, 570, 650, 730, 810, 890]  # 12 blocos
BY = [20, 120, 220, 320]  # 4 linhas

# ---------------------------------------------------------------------------
# BLOCO 1: Entrada/proteções 24V (J_IN, F1, TVS1, Q3, bulk)
# ---------------------------------------------------------------------------
def bloco1(bx, by):
# text(bx + 30, by - 5, 1.27, "BLOCO 1: ENTRADA 24V / PROTECOES", rot=0)
    # J_IN: conector de entrada 24V
    component("Connector_Screw_Terminal:Mini_Fit_5.0mm", "J_IN", "24V_IN",
              "TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2_1x02_P5.00mm_Horizontal", bx, by + 20, 0,
              pins=(1, 2))
    # F1: fusível 15A time-lag
    component("Device:Fuse", "F1", "15A/58V", "Fuse:Fuse_Littelfuse-LVR100", bx + 20, by + 20, 0, pins=(1, 2))
    # TVS1: SMBJ33A
    component("Device:D_TVS", "TVS1", "SMBJ33A", "Diode_SMD:D_SMB", bx + 40, by + 20, 0, pins=(1, 2))
    # Q3: P-FET inversão de polaridade
    component("Device:Q_PMOS", "Q3", "P-FET -100V/20A", "Package_TO_SOT_SMD:TO-252-3_TabPin2", bx + 60, by + 15, 0, pins=("D", "G", "S"))
    # C_bulk_24v: 100uF + 10uF
    component("Device:C_Polarized", "C_bulk_24v", "100uF/50V", "Capacitor_THT:CP_Radial_D10.0mm_P5.00mm", bx + 40, by + 45, 0, pins=(1, 2))
    component("Device:C", "C_bulk_24v_hf", "10uF", "Capacitor_SMD:C_0805_2012Metric", bx + 50, by + 45, 0, pins=(1, 2))
    # R_gate_q3 + ZD1
    component("Device:R", "R_gate_q3", "10k", "Resistor_SMD:R_0603_1608Metric", bx + 70, by + 20, 0, pins=(1, 2))
    component("Device:D_Zener", "ZD1", "12V", "Diode_SMD:D_SOD-123", bx + 80, by + 20, 0, pins=(1, 2))
    # PWR_FLAG na entrada
    power_sym("PWR_FLAG", bx - 5, by + 20)
    # Nets
    label("+24V_IN", bx - 10, by + 20, 0, "right")
    label("+24V_FUSED", bx + 25, by + 20, 0, "left")
    label("+24V_PROT", bx + 45, by + 20, 0, "left")
    # GND
    power_sym("GND", bx + 40, by + 55)
    power_sym("GND", bx + 50, by + 55)

# ---------------------------------------------------------------------------
# BLOCO 2: Buck 5V (U7 TPS54260 + periféricos)
# ---------------------------------------------------------------------------
def bloco2(bx, by):
# text(bx + 30, by - 5, 1.27, "BLOCO 2: BUCK 5V (TPS54260)", rot=0)
    # U7: TPS54260
    component("Regulator_Switching:TPS54260DGQ", "U7", "TPS54260",
              "Package_SO:MSOP-10-1EP_3x3mm_P0.5mm_EP2.2x3.1mm_Mask1.83x1.89mm_ThermalVias",
              bx + 20, by + 25, 0, pins=(1,2,3,4,5,6,7,8,9,10,11))
    # L_buck: indutor
    component("Device:L", "L_buck", "10uH", "Inductor_SMD:L_Changjiang_FTC303010D",
              bx + 50, by + 15, 0, pins=(1, 2))
    # C_in, C_out
    component("Device:C", "C_in", "10uF/50V", "Capacitor_SMD:C_1206_3216Metric", bx + 5, by + 35, 0, pins=(1, 2))
    component("Device:C", "C_out", "22uF/10V", "Capacitor_SMD:C_0805_2012Metric", bx + 55, by + 35, 0, pins=(1, 2))
    # C_bst: bootstrap
    component("Device:C", "C_bst", "100nF", "Capacitor_SMD:C_0603_1608Metric", bx + 40, by + 10, 0, pins=(1, 2))
    # R_t: timing
    component("Device:R", "R_t", "100k", "Resistor_SMD:R_0603_1608Metric", bx + 5, by + 15, 0, pins=(1, 2))
    # Bulk 5V
    component("Device:C_Polarized", "C_bulk_5v", "47uF", "Capacitor_THT:CP_Radial_D8.0mm_P3.50mm", bx + 65, by + 35, 0, pins=(1, 2))
    # PWR_FLAG
    power_sym("PWR_FLAG", bx - 5, by + 25)
    # Nets
    label("+24V_PROT", bx - 10, by + 30, 0, "right")
    label("+5V", bx + 60, by + 25, 0, "left")
    power_sym("GND", bx + 20, by + 45)

# ---------------------------------------------------------------------------
# BLOCO 3: LDO 3.3V (U8 AMS1117-3.3)
# ---------------------------------------------------------------------------
def bloco3(bx, by):
# text(bx + 20, by - 5, 1.27, "BLOCO 3: LDO 3.3V (AMS1117)", rot=0)
    component("Regulator_Linear:AMS1117-3.3", "U8", "AMS1117-3.3",
              "Package_TO_SOT_SMD:SOT-223-3_TabPin2", bx + 20, by + 20, 0, pins=(1, 2, 3))
    component("Device:C", "C_in_ldo", "10uF", "Capacitor_SMD:C_0805_2012Metric", bx + 5, by + 30, 0, pins=(1, 2))
    component("Device:C", "C_out_ldo", "22uF", "Capacitor_SMD:C_0805_2012Metric", bx + 35, by + 30, 0, pins=(1, 2))
    component("Device:C_Polarized", "C_bulk_3v3", "47uF", "Capacitor_THT:CP_Radial_D8.0mm_P3.50mm", bx + 45, by + 30, 0, pins=(1, 2))
    power_sym("PWR_FLAG", bx - 5, by + 20)
    label("+5V", bx - 10, by + 20, 0, "right")
    label("+3V3", bx + 40, by + 20, 0, "left")
    power_sym("GND", bx + 20, by + 40)

# ---------------------------------------------------------------------------
# BLOCO 4: MCU STM32G474 + decuplagem
# ---------------------------------------------------------------------------
def bloco4(bx, by):
# text(bx + 40, by - 5, 1.27, "BLOCO 4: MCU STM32G474 + DECOUPLAGEM", rot=0)
    # U1: STM32G474RETx — 64 pins, unidade 1
    mcu_pins = list(range(1, 65))
    component("MCU_ST_STM32G4:STM32G474RETx", "U1", "STM32G474RET6",
              "Package_QFP:LQFP-64_10x10mm_P0.5mm",
              bx + 40, by + 50, 0, unit=1, pins=mcu_pins)
    # Decuplagem: 100nF por par VDD/GND (usamos 4 como exemplo)
    for i, dx in enumerate([10, 20, 30, 40]):
        component("Device:C", f"C_dec{i+1}", "100nF", "Capacitor_SMD:C_0603_1608Metric",
                  bx + dx, by + 100, 0, pins=(1, 2))
    # Bulk MCU
    component("Device:C", "C_bulk_mcu", "10uF", "Capacitor_SMD:C_0805_2012Metric",
              bx + 60, by + 100, 0, pins=(1, 2))
    # VDDA/VREF+ filtro
    component("Device:C", "C_vdda", "100nF", "Capacitor_SMD:C_0603_1608Metric",
              bx + 70, by + 100, 0, pins=(1, 2))
    power_sym("PWR_FLAG", bx - 5, by + 50)
    label("+3V3", bx - 10, by + 50, 0, "right")
    power_sym("GND", bx + 40, by + 110)
    # Net labels para pinmap (rascunho doc 04)
    label("PWM_CH1", bx + 70, by + 30, 0, "left")   # PA8
    label("PWM_CH2", bx + 70, by + 32, 0, "left")   # PA9
    label("SCL", bx + 70, by + 40, 0, "left")       # PB6
    label("SDA", bx + 70, by + 42, 0, "left")       # PB7
    label("IN1", bx - 10, by + 60, 0, "right")      # PA0
    label("IN2", bx - 10, by + 62, 0, "right")      # PA1
    label("USB_DM", bx + 70, by + 50, 0, "left")    # PA11
    label("USB_DP", bx + 70, by + 52, 0, "left")    # PA12
    label("SWDIO", bx + 70, by + 60, 0, "left")     # PA13
    label("SWCLK", bx + 70, by + 62, 0, "left")     # PA14
    label("NRST", bx - 10, by + 80, 0, "right")
    label("BOOT0", bx - 10, by + 82, 0, "right")

# ---------------------------------------------------------------------------
# BLOCO 5: MCU básico (BOOT0/NRST/test points)
# ---------------------------------------------------------------------------
def bloco5(bx, by):
# text(bx + 25, by - 5, 1.27, "BLOCO 5: MCU BASICO (BOOT0/NRST/TP)", rot=0)
    # R_BOOT0: pull-down 10k
    component("Device:R", "R_BOOT0", "10k", "Resistor_SMD:R_0603_1608Metric",
              bx + 10, by + 20, 0, pins=(1, 2))
    # R_NRST: pull-up 10k
    component("Device:R", "R_NRST", "10k", "Resistor_SMD:R_0603_1608Metric",
              bx + 30, by + 20, 0, pins=(1, 2))
    # C_NRST: 100nF
    component("Device:C", "C_NRST", "100nF", "Capacitor_SMD:C_0603_1608Metric",
              bx + 40, by + 30, 0, pins=(1, 2))
    # Test points TP1..TP12
    tp_nets = ["+24V", "+5V", "+3V3", "GND", "GATE_CH1", "GATE_CH2",
               "PWM_CH1", "PWM_CH2", "SCL", "SDA", "SWDIO", "SWCLK"]
    for i, net in enumerate(tp_nets):
        tx = bx + (i % 6) * 10
        ty = by + 50 + (i // 6) * 10
        component("Connector:TestPoint", f"TP{i+1}", net,
                  "TestPoint:TestPoint_Pad_D1.0mm", tx, ty, 0, pins=(1,))
    power_sym("GND", bx + 25, by + 40)
    label("+3V3", bx - 5, by + 20, 0, "right")
    label("NRST", bx + 35, by + 20, 0, "left")
    label("BOOT0", bx + 5, by + 20, 0, "right")

# ---------------------------------------------------------------------------
# BLOCO 6: PWM high-side CH1 (driver + MOSFET + Schottky + R_gate/R_PD/ZD)
# ---------------------------------------------------------------------------
def bloco6(bx, by, ch=1):
# text(bx + 35, by - 5, 1.27, f"BLOCO 6.{ch}: PWM HIGH-SIDE CH{ch}", rot=0)
    # U5/U6: driver high-side (LM5106SD como referência — classe charge-pump)
    drv_ref = f"U{4+ch}"  # U5 para CH1, U6 para CH2
    component("Driver_FET:LM5106SD", drv_ref, f"Driver HS CH{ch}",
              "Package_SON:WSON-10-1EP_4x4mm_P0.8mm_EP2.6x3mm_ThermalVias",
              bx + 15, by + 25, 0, pins=(1,2,3,4,5,6,7,8,9,10,11))
    # Q1/Q2: N-MOSFET 100V
    q_ref = f"Q{ch}"
    component("Device:Q_NMOS", q_ref, f"N-MOS 100V CH{ch}",
              "Package_TO_SOT_SMD:TO-252-3_TabPin2",
              bx + 45, by + 20, 0, pins=("D", "G", "S"))
    # D2/D3: Schottky roda-livre
    d_ref = f"D{ch+1}"  # D2 para CH1, D3 para CH2
    component("Device:D_Schottky", d_ref, f"Schottky 100V CH{ch}",
              "Diode_SMD:D_SMC", bx + 60, by + 20, 0, pins=(1, 2))
    # R_gate
    rg_ref = f"R_gate{ch}"
    component("Device:R", rg_ref, "10R", "Resistor_SMD:R_0603_1608Metric",
              bx + 30, by + 15, 0, pins=(1, 2))
    # R_PD
    rpd_ref = f"R_pd{ch}"
    component("Device:R", rpd_ref, "100k", "Resistor_SMD:R_0603_1608Metric",
              bx + 35, by + 30, 0, pins=(1, 2))
    power_sym("PWR_FLAG", bx - 5, by + 25)
    label("+24V_PROT", bx - 10, by + 20, 0, "right")
    label(f"PWM_CH{ch}", bx - 10, by + 30, 0, "right")
    label(f"GATE_CH{ch}", bx + 30, by + 20, 0, "left")
    label(f"+24V_FIELD", bx + 65, by + 15, 0, "left")
    power_sym("GND", bx + 15, by + 40)

# ---------------------------------------------------------------------------
# BLOCO 7: PWM high-side CH2 (idêntico ao CH1)
# ---------------------------------------------------------------------------
# Reutiliza bloco6 com ch=2

# ---------------------------------------------------------------------------
# BLOCO 8: Entradas digitais isoladas x2 (PC817 + R_in + antiparalelo + RC)
# ---------------------------------------------------------------------------
def bloco8(bx, by):
# text(bx + 30, by - 5, 1.27, "BLOCO 8: ENTRADAS ISOLADAS x2", rot=0)
    for ch in (1, 2):
        oy = by + (ch - 1) * 30
        # U3/U4: PC817
        component("Isolator:PC817", f"U{2+ch}", f"PC817 CH{ch}",
                  "Package_DIP:DIP-4_W7.62mm", bx + 15, oy + 15, 0,
                  pins=(1, 2, 3, 4))
        # R_in: 1.5k 1W
        component("Device:R", f"R_in{ch}", "1.5k/1W", "Resistor_SMD:R_2512_6332Metric",
                  bx + 5, oy + 10, 0, pins=(1, 2))
        # D4/D5: antiparalelo 1N4148
        component("Device:1N4148", f"D{3+ch}", "1N4148", "Diode_SMD:D_SOD-123",
                  bx + 25, oy + 10, 0, pins=(1, 2))
        # R_col: pull-up 10k
        component("Device:R", f"R_col{ch}", "10k", "Resistor_SMD:R_0603_1608Metric",
                  bx + 40, oy + 10, 0, pins=(1, 2))
        # C_filtro: 100nF
        component("Device:C", f"C_filtro{ch}", "100nF", "Capacitor_SMD:C_0603_1608Metric",
                  bx + 45, oy + 20, 0, pins=(1, 2))
        power_sym("GND_ISO", bx + 15, oy + 25)
        label(f"IN{ch}", bx + 50, oy + 15, 0, "left")
    label("+24V_FIELD", bx - 10, by + 15, 0, "right")
    label("+3V3", bx - 10, by + 30, 0, "right")

# ---------------------------------------------------------------------------
# BLOCO 9: BME280 I2C
# ---------------------------------------------------------------------------
def bloco9(bx, by):
# text(bx + 20, by - 5, 1.27, "BLOCO 9: BME280 I2C", rot=0)
    component("Sensor:BME280", "U2", "BME280",
              "Package_LGA:Bosch_LGA-8_2.5x2.5mm_P0.65mm_ClockwisePinNumbering",
              bx + 20, by + 20, 0, pins=(1,2,3,4,5,6,7,8))
    # Pull-ups I2C
    component("Device:R", "R_I2C1", "4.7k", "Resistor_SMD:R_0603_1608Metric",
              bx + 5, by + 10, 0, pins=(1, 2))
    component("Device:R", "R_I2C2", "4.7k", "Resistor_SMD:R_0603_1608Metric",
              bx + 35, by + 10, 0, pins=(1, 2))
    # Decuplagem
    component("Device:C", "C_bme", "100nF", "Capacitor_SMD:C_0603_1608Metric",
              bx + 25, by + 40, 0, pins=(1, 2))
    power_sym("PWR_FLAG", bx - 5, by + 20)
    label("+3V3", bx - 10, by + 20, 0, "right")
    label("SCL", bx + 40, by + 20, 0, "left")
    label("SDA", bx + 40, by + 22, 0, "left")
    power_sym("GND", bx + 20, by + 50)

# ---------------------------------------------------------------------------
# BLOCO 10: USB-C + ESD USBLC6-2 + Rd CC
# ---------------------------------------------------------------------------
def bloco10(bx, by):
# text(bx + 30, by - 5, 1.27, "BLOCO 10: USB-C + ESD", rot=0)
    # J1: USB-C receptacle
    component("Connector:USB_C_Receptacle", "J1", "USB-C",
              "Connector_USB:USB_C_Receptacle_Amphenol_12401548E4-2A",
              bx + 20, by + 30, 0, pins=("A1","A2","A3","A4","A5","A6","A7","A8",
                                          "A9","A10","A11","A12","B1","B2","B3","B4",
                                          "B5","B6","B7","B8","B9","B10","B11","B12"))
    # D1: USBLC6-2SC6
    component("Power_Protection:USBLC6-2SC6", "D1", "USBLC6-2SC6",
              "Package_TO_SOT_SMD:SOT-23-6", bx + 50, by + 20, 0, pins=(1,2,3,4,5,6))
    # R_CC1, R_CC2: Rd 5.1k
    component("Device:R", "R_CC1", "5.1k", "Resistor_SMD:R_0603_1608Metric",
              bx + 5, by + 40, 0, pins=(1, 2))
    component("Device:R", "R_CC2", "5.1k", "Resistor_SMD:R_0603_1608Metric",
              bx + 35, by + 40, 0, pins=(1, 2))
    power_sym("PWR_FLAG", bx - 5, by + 30)
    label("USB_DM", bx + 55, by + 25, 0, "left")
    label("USB_DP", bx + 55, by + 27, 0, "left")
    power_sym("GND", bx + 20, by + 50)

# ---------------------------------------------------------------------------
# BLOCO 11: SWD
# ---------------------------------------------------------------------------
def bloco11(bx, by):
# text(bx + 20, by - 5, 1.27, "BLOCO 11: SWD", rot=0)
    component("Connector:Conn_ARM_JTAG_SWD_10", "J2", "SWD",
              "Connector_PinHeader_2.54mm:PinHeader_2x05_P2.54mm_Vertical",
              bx + 20, by + 25, 0, pins=(1,2,3,4,5,6,7,8,9,10))
    power_sym("PWR_FLAG", bx - 5, by + 25)
    label("+3V3", bx - 10, by + 25, 0, "right")
    label("SWDIO", bx + 40, by + 25, 0, "left")
    label("SWCLK", bx + 40, by + 27, 0, "left")
    label("NRST", bx + 40, by + 29, 0, "left")
    power_sym("GND", bx + 20, by + 40)

# ---------------------------------------------------------------------------
# BLOCO 12: Conectores de saída/carga + test points extras
# ---------------------------------------------------------------------------
def bloco12(bx, by):
# text(bx + 25, by - 5, 1.27, "BLOCO 12: SAIDA/CARGA + TP", rot=0)
    # J3: conector de saída CH1
    component("Connector_Screw_Terminal:Mini_Fit_5.0mm", "J3", "OUT_CH1",
              "TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2_1x02_P5.00mm_Horizontal", bx + 10, by + 20, 0, pins=(1, 2))
    # J4: conector de saída CH2
    component("Connector_Screw_Terminal:Mini_Fit_5.0mm", "J4", "OUT_CH2",
              "TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2_1x02_P5.00mm_Horizontal", bx + 30, by + 20, 0, pins=(1, 2))
    # J5: conector de campo (entradas digitais)
    component("Connector_Screw_Terminal:Mini_Fit_5.0mm", "J5", "FIELD",
              "TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-4_1x04_P5.00mm_Horizontal", bx + 50, by + 20, 0, pins=(1,2,3,4))
    # Test points extras (TP13, TP14)
    component("Connector:TestPoint", "TP13", "OUT_CH1", "TestPoint:TestPoint_Pad_D1.0mm", bx + 15, by + 40, 0, pins=(1,))
    component("Connector:TestPoint", "TP14", "OUT_CH2", "TestPoint:TestPoint_Pad_D1.0mm", bx + 35, by + 40, 0, pins=(1,))
    power_sym("PWR_FLAG", bx - 5, by + 20)
    label("+24V_FIELD", bx - 10, by + 20, 0, "right")
    power_sym("GND", bx + 30, by + 30)

# ---------------------------------------------------------------------------
# MAIN: gera o arquivo
# ---------------------------------------------------------------------------
def main():
    w("(kicad_sch")
    w(f"{indent(1)}(version 20260101)")
    w(f'{indent(1)}(generator "eeschema")')
    w(f'{indent(1)}(generator_version "10.0")')
    w(f'{indent(1)}(uuid "{ROOT_UUID}")')
    w(f'{indent(1)}(paper "A3")')
    w(f'{indent(1)}(lib_symbols')
    # lib_symbols vazio — os símbolos serão resolvidos pelo KiCad a partir das libs instaladas
    w(f"{indent(1)})")
    w(f'{indent(1)}(symbol_instances')
    w(f"{indent(1)})")

    # Blocos
    bloco1(BX[0], BY[0])
    bloco2(BX[1], BY[0])
    bloco3(BX[2], BY[0])
    bloco4(BX[3], BY[0])
    bloco5(BX[4], BY[0])
    bloco6(BX[5], BY[0], ch=1)
    bloco6(BX[6], BY[0], ch=2)
    bloco8(BX[7], BY[0])
    bloco9(BX[8], BY[0])
    bloco10(BX[9], BY[0])
    bloco11(BX[10], BY[0])
    bloco12(BX[11], BY[0])

    # Sheet instances
    w(f"{indent(1)}(sheet_instances")
    w(f'{indent(2)}(path "/"')
    w(f'{indent(3)}(page "1")')
    w(f"{indent(2)})")
    w(f"{indent(1)})")
    w(")")

    with open(OUT, "w") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Gerado: {OUT}")
    print(f"Linhas: {len(lines)}")
    print(f"Componentes: {_comp_count[0]}")

if __name__ == "__main__":
    main()