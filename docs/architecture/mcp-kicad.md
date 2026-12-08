# Integração MCP — KiCad

Estado: **IMPLEMENTADO** (servidor respondendo nesta máquina, validado em 2026-12-08).
Fonte dos nomes de ferramentas: `KiCAD-MCP-Server/docs/TOOL_INVENTORY.md` (v2.10.0) + `src/tools/*.ts`.

## 1. Servidor identificado

| Item | Valor verificado |
|---|---|
| Cliente | VS Code / GitHub Copilot — `.vscode/mcp.json` |
| Nome do servidor (chave) | `kicad` → em agentes: `tools: ["kicad/*"]` |
| Transporte | `stdio` |
| Comando | `node ${workspaceFolder}/KiCAD-MCP-Server/dist/index.js` |
| Env | `NODE_ENV=production`, `KICAD_PYTHON=<ws>/KiCAD-MCP-Server/.venv/bin/python`, `LOG_LEVEL=info`, `KICAD_AUTO_LAUNCH=false`, `KICAD_MCP_DEV=0` |
| Versão do servidor | 2.10.0, protocolo `2025-06-18` |
| Ferramentas registradas | **263** em 21 categorias (260 expostas por padrão: 3 controles de toolbox ficam ocultos) |
| Recursos MCP | 21 expostos — conteúdo não detalhado aqui (**NÃO VALIDADO** item a item) |
| Backend Python | `swig` (API `pcbnew`) por padrão; `ipc` quando o KiCad está aberto |
| KiCad / `kicad-cli` | 10.0.8 |
| Freerouting | 2.6.0 (`~/.kicad-mcp/freerouting.jar`) |

O servidor é um clone externo gitignorado (`/KiCAD-MCP-Server/`). Documentação oficial: `KiCAD-MCP-Server/README.md`.

## 2. Como descobrir uma ferramenta
Nunca presuma nome nem comportamento. Use primeiro:
- `search_tools` — busca por palavra-chave.
- `list_tool_categories` / `get_category_tools` — navegação por categoria.
- `list_toolboxes` / `open_toolbox` / `close_toolbox` — quando `KICAD_MCP_TOOLBOXES` está definido.

## 3. Categorias e ferramentas principais

R/W: **L** leitura · **E** escrita no projeto · **S** saída para disco (não altera o projeto).

| Categoria | Ferramentas principais | R/W |
|---|---|---|
| Projeto/arquivos | `create_project`, `open_project`, `open_board`, `reload_board`, `save_project`, `save_board`, `save_as`, `is_dirty`, `discard_or_reload`, `get_project_info`, `snapshot_project` | L+E |
| Placa | `set_board_size`, `add_layer`, `get_board_info`, `get_layer_list`, `get_stackup`, `set_stackup_layer`, `add_board_outline`, `clear_board_outline`, `replace_board_outline`, `add_mounting_hole`, `add_board_text`, `add_zone`, `add_copper_keepout`, `get_board_extents`, `get_board_2d_view`, `import_svg_logo`, `list_graphics`, `delete_graphic`, `update_graphic` | L+E |
| Componentes | `place_component`, `move_component`, `batch_move_components`, `rotate_component`, `delete_component`, `edit_component`, `set_footprint_type`, `find_component`, `get_component_properties`, `group_components`, `replace_component`, `get_component_pads`, `get_pads`, `get_net_pads`, `get_component_geometry`, `get_component_list`, `get_pad_position`, `get_ratsnest`, `estimate_airwire_lengths`, `check_placement_clearance`, `move_footprint_text`, `place_component_array`, `align_components`, `check_courtyard_overlaps`, `suggest_placement`, `duplicate_component`, `hierarchical_place` | L+E |
| Roteamento | `add_net`, `route_trace`, `route_arc_trace`, `add_via`, `add_copper_pour`, `delete_trace`, `query_traces`, `summarize_vias`, `summarize_net_copper`, `query_zones`, `add_gnd_stitching_vias`, `get_nets_list`, `modify_trace`, `create_netclass`, `set_net_color`, `route_differential_pair`, `refill_zones`, `route_pad_to_pad`, `copy_routing_pattern` | L+E |
| Regras/DRC | `set_design_rules`, `get_design_rules`, `run_drc`, `assign_net_to_class`, `set_layer_constraints`, `set_voltage_clearance_rules`, `check_clearance`, `audit_via_nets`, `get_drc_violations` | L+E(E só nas `set_*`) |
| Exportação | `export_gerber`, `export_gerbers`, `export_drill`, `export_bom`, `export_netlist`, `export_position_file`, `export_3d`, `export_pdf`, `export_svg`, `export_vrml`, `export_ipc2581`, `export_odb`, `export_ipcd356`, `export_gencad`, `export_pcb_pdf`, `export_pcb_svg`, `export_pcb_dxf`, `export_sch_bom`, `export_sch_pdf`, `export_sch_svg`, `export_sch_dxf`, `export_sch_python_bom` | S |
| Esquemático | `create_schematic`, `add_schematic_component`, `batch_add_components`, `batch_add_and_connect`, `batch_connect`, `batch_add_no_connects`, `delete_schematic_component`, `edit_schematic_component`, `set_schematic_component_property`, `get_schematic_component`, `add_schematic_wire`, `add_schematic_net_label`, `add_no_connect`, `connect_to_net`, `get_net_connections`, `get_wire_connections`, `get_schematic_pin_locations`, `connect_passthrough`, `list_schematic_components`, `list_schematic_nets`, `list_schematic_wires`, `list_schematic_labels`, `move_schematic_component`, `rotate_schematic_component`, `annotate_schematic`, `delete_schematic_wire`, `delete_schematic_net_label`, `move_schematic_net_label`, `export_schematic_svg`, `export_schematic_pdf`, `get_schematic_view`, `run_erc`, `generate_netlist`, `sync_schematic_to_board`, `backannotate_footprints`, `create_board_from_schematic`, `get_schematic_view_region`, `check_schematic_legibility`, `find_overlapping_elements`, `get_elements_in_region`, `find_wires_crossing_symbols`, `list_floating_labels`, `find_orphaned_wires`, `snap_to_grid`, `lint_offgrid`, `get_net_at_point`, `add_schematic_hierarchical_label`, `list_schematic_texts`, `set_schematic_paper`, `add_schematic_text`, `set_schematic_rectangle`, `list_schematic_rectangles`, `add_sheet_pin` | L+E |
| Esquemático (lote) | `batch_edit_schematic_components`, `update_symbol_from_library`, `add_library_symbol_property`, `replace_instance_lib_ids`, `replace_schematic_component` | E |
| Hierarquia | `add_hierarchical_sheet`, `remove_hierarchical_sheet`, `set_sheet_property`, `get_sheet_properties`, `create_hierarchical_subsheet` | L+E |
| Variantes | `list_variants`, `create_variant`, `get_component_variant`, `set_component_variant`, `export_variant_bom` | L+E+S |
| Cosméticos/layout do sch | `set_schematic_property_position`, `batch_set_schematic_property_positions`, `autoplace_schematic_fields`, `lint_schematic_cosmetic`, `suggest_schematic_declutter` | L+E |
| Validação de arquivo | `validate_schematic`, `validate_symbol_library` | L |
| Bibliotecas de footprint | `list_libraries`, `search_footprints`, `list_library_footprints`, `get_footprint_info`, `list_library_table`, `remove_library_table_entry`, `set_library_table_uri` | L+E |
| Bibliotecas de símbolo | `list_symbol_libraries`, `repair_flat_symbols`, `search_symbols`, `list_library_symbols`, `get_symbol_info`, `list_symbol_pins`, `batch_list_symbol_pins`, `set_symbol_pin_type`, `find_duplicate_symbols` | L+E(parcial) |
| Criador de footprint | `create_footprint`, `add_footprint_3d_model`, `import_3d_model`, `add_component_3d_model`, `edit_footprint_pad`, `register_footprint_library`, `list_footprint_libraries` | E |
| Criador de símbolo | `create_symbol`, `delete_symbol`, `list_symbols_in_library`, `register_symbol_library`, `add_symbol_property`, `import_symbol`, `export_symbol`, `rename_symbol` | E |
| Datasheet | `enrich_datasheets`, `get_datasheet_url` | L |
| JLCPCB | `download_jlcpcb_database`, `search_jlcpcb_parts`, `get_jlcpcb_part`, `get_jlcpcb_database_stats`, `suggest_jlcpcb_alternatives` | L (download grava base local) |
| Parts registry | `search_parts_registry`, `get_registry_part`, `download_registry_part` | L (download grava) |
| Freerouting | `autoroute`, `export_dsn`, `import_ses`, `check_freerouting` | E+S |
| Importação | `import_eagle_project`, `import_pcb` | E |
| UI / backend | `get_backend_state`, `check_kicad_ui`, `launch_kicad_ui`, `kicad_gui_tree`, `kicad_gui_click`, `kicad_gui_screenshot`, `kicad_pcb_snapshot`, `kicad_run_drc`, `kicad_run_action_plugin`, `kicad_gui_wait_for`, `kicad_gui_tree_atspi`, `kicad_gui_click_atspi`, `install_gui_driver`, `uninstall_gui_driver`, `kicad_reload_and_open_plugin` | L+E+GUI |
| Descoberta/toolbox | `search_tools`, `list_tool_categories`, `get_category_tools`, `list_toolboxes`, `open_toolbox`, `close_toolbox` | L |

## 4. Separação leitura × escrita

**Somente leitura (seguras para revisão):** `get_*`, `list_*`, `query_*`, `find_*`, `summarize_*`, `search_*`, `check_clearance`, `check_placement_clearance`, `check_courtyard_overlaps`, `estimate_airwire_lengths`, `get_ratsnest`, `run_erc`, `run_drc`, `get_drc_violations`, `validate_*`, `lint_*`, `is_dirty`, `get_backend_state`, `suggest_*`, `check_schematic_legibility`, `audit_via_nets`.

**Alteram o projeto (exigem `git status` + verificação depois):** todo `create_*`, `add_*`, `set_*`, `edit_*`, `update_*`, `move_*`, `rotate_*`, `delete_*`, `remove_*`, `replace_*`, `clear_*`, `batch_*`, `annotate_schematic`, `snap_to_grid`, `refill_zones`, `route_*`, `autoroute`, `import_*`, `repair_flat_symbols`, `rename_symbol`, `set_symbol_pin_type`, `sync_schematic_to_board`, `backannotate_footprints`, `discard_or_reload`.

**Destrutivas — exigem aprovação humana explícita:** `clear_board_outline`, `replace_board_outline`, `delete_component`, `delete_trace`, `delete_graphic`, `delete_schematic_component`, `delete_schematic_wire`, `delete_schematic_net_label`, `delete_symbol`, `remove_hierarchical_sheet`, `remove_library_table_entry`, `discard_or_reload`, `replace_component`, `replace_schematic_component`, `import_eagle_project`, `import_pcb`, `uninstall_gui_driver`.

**Saída para disco (não altera o projeto):** `export_*`, `snapshot_project`, `kicad_gui_screenshot`, `kicad_pcb_snapshot`, `download_*`.

## 5. Limitações conhecidas (`KiCAD-MCP-Server/docs/KNOWN_ISSUES.md`)
1. `get_board_info` tem problema na API do KiCad 9 — nesta máquina (KiCad 10.0.8) foi validado funcionando; se falhar, use `get_layer_list` + `get_board_extents`.
2. **Zona fill via SWIG pode causar segfault** → usar `refill_zones` com o KiCad aberto (backend IPC).
3. Backend SWIG exige reload manual da UI para refletir alterações; IPC sincroniza ao vivo.
4. IPC não implementa tudo: `delete_trace` cai para SWIG; `add_copper_keepout` é IPC-only.
5. `net_settings` em `.kicad_pro` precisa de merge JSON, não edição textual.
6. Símbolos "flat" de fornecedor quebram ferramentas baseadas em kicad-skip.
7. Placa aberta no KiCad trava a sessão em IPC: `sync_schematic_to_board` com `replaceFootprints`/`deleteUnusedFootprints` é recusado sem `dryRun`.

## 6. Procedimento de validação (obrigatório)

Antes da primeira escrita de uma sessão:
1. `git status --short` (+ `git diff` do arquivo alvo).
2. `get_project_info`, `get_board_info`/`get_layer_list`, `is_dirty`.
3. Se `is_dirty` ou houver alteração do usuário: **não sobrescreva**; peça autorização.

Depois de cada etapa:
- Esquemático: `snap_to_grid`, `lint_offgrid`, `list_floating_labels`, `find_orphaned_wires`, `run_erc`, `validate_schematic`, `generate_netlist`, `export_schematic_svg`.
- PCB: `refill_zones` (se mexeu em cobre), `run_drc`, `get_drc_violations`, `check_clearance`, `audit_via_nets`, `query_traces`, `get_board_2d_view`.
- Fechamento: `save_board`/`save_project`, `export_gerbers` + `export_drill` + `export_position_file` quando a tarefa for fabricação.

Nenhum resultado é aceito sem saída real da ferramenta. Saída ausente = `NÃO VALIDADO`.
