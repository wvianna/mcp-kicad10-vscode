---
description: "Use when: trabalhando com arquivos de projeto KiCad (.kicad_pro, .kicad_sch, .kicad_pcb, .kicad_sym, .kicad_mod, .kicad_dru, .kicad_wks) — organização do projeto, bibliotecas, símbolos, footprints, ERC, DRC, BOM, fabricação e uso das ferramentas MCP."
applyTo: ["**/*.kicad_pro", "**/*.kicad_sch", "**/*.kicad_pcb", "**/*.kicad_sym", "**/*.kicad_mod", "**/*.kicad_dru", "**/*.kicad_wks"]
---

# Projeto KiCad

## 1. Arquivos e papéis
| Arquivo | Papel | Versionar |
|---|---|---|
| `.kicad_pro` | configuração do projeto, netclasses, regras | sim |
| `.kicad_sch` | esquemático (um por folha; hierarquia por folhas) | sim |
| `.kicad_pcb` | layout (uma placa por projeto) | sim |
| `.kicad_sym` / `.kicad_mod` | bibliotecas próprias (símbolo / footprint) | sim |
| `.kicad_dru`, `.kicad_wks` | regras de DRC, worksheet | sim |
| `.kicad_prl`, `~*.lck`, `*-backups/`, `*_autosave-*` | estado local | não |

Convenção: um diretório por projeto (`<projeto>/<projeto>.kicad_pro`), bibliotecas próprias em `<projeto>/lib/`.

## 2. Organização do esquemático
- Blocos funcionais separados e titulados; hierarquia quando passar de ~2 folhas.
- Nets nomeadas (`add_schematic_net_label`) em vez de fios longos atravessando o desenho.
- Alimentação e terra rotuladas em cada bloco; símbolos de power com referência do projeto.
- Sempre anotar (`annotate_schematic`) antes de gerar netlist.
- Netlist é o contrato com a PCB: `generate_netlist` deve refletir exatamente o esquemático.

## 3. Bibliotecas
- Prefira símbolos/footprints oficiais quando existirem e conferirem com o datasheet.
- Símbolo novo: `create_symbol` + `register_symbol_library` em biblioteca do projeto; nunca editar biblioteca global de terceiros.
- Footprint novo: `create_footprint` + `register_footprint_library`, com courtyard coerente.
- Verifique pinagem real (`get_symbol_info`, `list_symbol_pins`, `get_footprint_info`) antes de conectar.
- Símbolos "flat" de fornecedor quebram ferramentas baseadas em kicad-skip — `repair_flat_symbols` quando disponível.

## 4. ERC (esquemático)
- Rodar `run_erc` + `validate_schematic` após cada bloco, não só no fim.
- Erro de ERC é bloqueante; aviso precisa de justificativa registrada.
- Pinos não usados: `add_no_connect` explícito.
- Antes de fechar: `snap_to_grid`, `lint_offgrid`, `list_floating_labels`, `find_orphaned_wires`, `find_wires_crossing_symbols`.

## 5. DRC (PCB)
- Definir regras *antes* de rotear: `set_design_rules`, netclasses por corrente/classe, `set_layer_constraints`.
- `run_drc` + `get_drc_violations` + `check_clearance` a cada etapa de roteamento; `audit_via_nets` no fim.
- Refill de zonas após qualquer alteração de cobre (`refill_zones`).
- Zona fill via backend SWIG já causou segfault: prefira `refill_zones`/IPC com o KiCad aberto.

## 6. BOM
- Origem única: esquemático (referências e valores) + decisão do `electronics-component-engineer`.
- Exportar com `export_bom` / `export_sch_bom`; consolidar legível em `docs/bom/bom.md`.
- Campo de fornecedor/MPN preenchido para montagem terceirizada (JLCPCB: `search_jlcpcb_parts`, `get_jlcpcb_part`).

## 7. Fabricação
- Entregar: Gerbers (`export_gerbers` + `export_drill`), posição (`export_position_file`), BOM, desenho de montagem.
- Conferir unidades, origem dos furos (`get_board_origin`), stackup (`get_stackup`) e camadas antes de gerar.
- Gerber só é confiável depois de DRC limpo e inspeção visual (`get_board_2d_view`, `export_pcb_svg`).

## 8. Uso do MCP (servidor `kicad`)
Ferramentas reais: ver `docs/architecture/mcp-kicad.md` e o inventário em `KiCAD-MCP-Server/docs/TOOL_INVENTORY.md` (v2.10.0, 263 ferramentas).

Antes de modificar:
1. `get_project_info` / `get_board_info` / `is_dirty` — estado atual.
2. `git status --short` — alterações não commitadas.
3. Se `is_dirty` ou houver alteração do usuário: não sobrescreva; use `discard_or_reload`/`reload_board` só com autorização.
4. Execute **uma** operação, verifique o resultado real, então prossiga.
5. Salve (`save_board`/`save_project`) e valide (ERC/DRC) ao fim de cada etapa.

Nunca invente nome de ferramenta: se não souber, use `search_tools` / `get_category_tools`.
