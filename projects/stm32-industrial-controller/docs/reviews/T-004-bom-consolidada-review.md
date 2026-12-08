# T-004 — Revisão independente da BOM preliminar consolidada

**Revisor:** `electronics-reviewer`
**Data:** 2026-12-08
**Escopo revisado:**
- `hardware/bom/bom-preliminar.md` (entregável sob revisão, T-005/T-006)
- Cruzado com: `docs/architecture/component-selection.md` (v0.1), `docs/calculations/01-power-budget.md`, `02-power-stage.md`, `03-protections-and-pcb.md`, `04-mcu-basic.md`, `docs/reviews/T-003-bom-review.md`, `docs/architecture/decisions.md`, `handoffs/active/T-004-delivery.md`

**Estado dos arquivos:**
- Repo em HEAD `68a0a2b` (2026-12-08 13:34:59 -0300); `projects/` untracked — nada commitado sob revisão.
- `bom-preliminar.md`: sha256 `595078cd69b3ae9a71c1cfad03d5904b3396d0bde5ba22e1a5ed7f0d570eb176`, mtime 2026-12-08 14:49:17 -0300 (posterior a todos os documentos-fonte, mtimes 14:30–14:43).
- Nenhuma ferramenta de escrita usada fora deste relatório; nenhuma alteração em arquivos existentes.

**Natureza da revisão:** revisão documental. Não existem `.kicad_sch`/`.kicad_pcb` do projeto e `docs/datasheets/` está **vazia** (verificado nesta revisão) — nenhuma verificação elétrica por ferramenta KiCad (ERC/DRC/netlist) foi possível. Nenhum parâmetro de datasheet foi consultado; afirmações do autor marcadas `PENDENTE` foram aceitas como tal.

---

## 1. Veredito

**APROVADO COM CONDIÇÕES.**

A BOM consolidada é fiel às fontes, honesta nas marcações V1/V2 (nenhum MPN inventado — conferido), fecha corretamente as condições A-01..A-04 e exclui corretamente os itens descartados. Três omissões de componentes que as próprias fontes exigem (MÉDIO) devem ser resolvidas antes ou no início da Fase 4, e uma contradição térmica entre `01-power-budget.md` e `02-power-stage.md` deve ser reconciliada. Nenhum CRÍTICO, nenhum ALTO.

## 2. Contagem de achados por severidade

| Severidade | Qtd |
|---|---|
| CRÍTICO | 0 |
| ALTO | 0 |
| MÉDIO | 3 |
| BAIXO | 4 |
| **Total** | **7** |

## 3. Achados

### MÉDIO

| ID | Item | Evidência | Impacto | Recomendação |
|---|---|---|---|---|
| R-01 | Capacitor do filtro RC das entradas isoladas (100 nF) ausente da tabela BOM | A própria BOM §2 declara "M-05 fechado … RC de filtro 10 kΩ/100 nF" e `03-protections-and-pcb.md` §3.3 exige "RC simples no coletor (10 kΩ + 100 nF)"; o handoff T-004 lista "RC 10 k/100 n por entrada". Na tabela §1 existe apenas R_col (linha 19); não há linha para C_filtro | M-05 declarado fechado, mas o componente que fecha o RC não está na BOM — omissão propaga ao esquemático da Fase 4 | Adicionar linha "C_filtro1, C_filtro2 — 100 nF (RC no coletor, τ ≈ 1 ms)" ou reclassificar explicitamente como footprint pop, com justificativa |
| R-02 | Zener de gate do Q3 (12–15 V gate-fonte) ausente da BOM | `03-protections-and-pcb.md` §5 exige "Gate com TVS zener 12–15 V gate-fonte para limitar Vgs em transientes de inversão (Vgs máx típico ±20 V)". Busca por "zener" na BOM: nenhum match; o item também não está na lista §4 (footprints pop) | Proteção do gate do P-FET de inversão (M-01) fica sem componente na BOM consolidada; risco de Vgs > ±20 V em inversão destruí-lo | Adicionar à BOM (1× zener 12–15 V, V1) ou registrar decisão formal de exclusão com justificativa |
| R-03 | Resistores Rd 5,1 kΩ de CC1/CC2 do USB-C sem linha própria | Linha 10 (J1) descreve "CC1/CC2 com Rd 5,1 kΩ externos"; `component-selection.md` §3 e §4 confirmam o requisito. Não há linha de resistor correspondente na tabela §1 | Componentes físicos (2× 5.1 kΩ) não contam na BOM; omissão fácil no esquemático | Adicionar linha R_CC1/R_CC2 (ou consolidar na descrição de J1 com quantidade explícita 2) |

### BAIXO

| ID | Item | Evidência | Impacto | Recomendação |
|---|---|---|---|---|
| R-04 | Contradição térmica herdada entre fontes não sinalizada | `01-power-budget.md` §3: Q1/Q2 "~2,6 W total (2 × ~1,3 W)" e diodos roda-livre "~0,5 W total"; `02-power-stage.md` §2–4: P_D ≈ 0,38 W/canal e §5: P_D indutivo até ~2,4 W/diodo. A BOM adota apenas o valor do doc 02 (0,38 W; linha 4) sem registrar a divergência. Idem resistores de entrada: doc 01 "~0,25 W" vs. doc 03 "0,6 W" (BOM adota 0,6 W — conservador, correto) | Orçamento térmico total (~5 W) e a decisão de cobre/plano da Fase 7 ficam com base incerta; a divergência de 3,4× nos MOSFETs não é trivial | Reconciliar doc 01 §3 com doc 02 (doc 02 é o cálculo detalhado e parece autoritativo) e registrar a correção; na BOM, uma nota citando a divergência encerraria o item |
| R-05 | J_IN não cita D-05 | `decisions.md` D-05 já decidiu "barrier strip de parafuso … 5,08 mm pitch" para entrada 24 V; BOM linha 28 diz "especificação não fechada (seleção §4.1)" sem mencionar D-05 | O tipo do conector já está decidido (só corrente nominal pendente); a redação sugere indecisão maior do que existe | Citar D-05 na linha 28; pendência residual = corrente nominal do parafuso (V1/V2) |
| R-06 | "PC817C" com "CTR 50–300 %" | O sufixo **C** do PC817 indica bin de CTR mais estreito que a faixa completa 50–300 % do dispositivo genérico (dado de catálogo — confirmar no datasheet Toshiba, V1). BOM linha 3 mistura o part number com bin-specific do símbolo `Isolator:PC817` | Classificação de CTR ambígua na Fase 4 (mínimo de CTR afeta saturação — doc 03 §3.3 usa 50 %) | Decidir: PC817 genérico (faixa 50–300 %) ou PC817C/bin específico, e unificar a notação |
| R-07 | S-01/S-02/S-03 do review T-003 sem destino na BOM | Sugestões do T-003 (filtro EMI, LED de status, fusíveis por rail). `04-mcu-basic.md` §6 propõe "LED status ×2" no pinmap e `01-power-budget.md` §1 inclui "10 LEDs × 2 mA" na estimativa de 3V3, mas a BOM não traz LEDs nem qualquer nota de disposition | Estimativa de corrente inclui LEDs que não existem na BOM; sugestões ficam sem rastro | Registrar disposition curta (adotar footprint pop / rejeitar / adiar) para S-01/S-02/S-03 |

## 4. Respostas às perguntas da revisão

1. **Fidelidade:** 26 das 29 linhas têm lastro direto e verificável nas fontes, com valores idênticos aos documentos de origem (100 V, 15 A/58 V, SMBJ33A, 1,5 kΩ 1 W, 10 Ω, 100 kΩ, 4,7 kΩ, 10 kΩ, BOOT0/NRST/decuplagem etc.). Nenhum dado novo inventado detectado; nomes de candidatos (TPS54260, AMS1117, USBLC6-2SC6, PC817, ILD213T, 1N4148, LTC7000/LM5062 como classe) existem nas fontes e estão marcados V1/V2. Exceções: R-01/R-02/R-03 (fonte exige, BOM omite) e R-05 (D-05 não citado).
2. **Coerência elétrica:** sem contradições internas na BOM. Verificações: Vds 100 V > 50,8 × 1,3 ≈ 66 V ✓; rating do fusível 58 V ≥ clamp 50,8 V ✓; If ≥ 10 mA @ 18 V → Ic ≈ 5 mA (CTR 50 %) ≫ 0,33 mA do pull-up de 10 kΩ ✓; P_R 0,6 W em resistor de 1 W (derating 1,67×) ✓; sequência J_IN → F1 → TVS1 → Q3 coincide com a correção de `03 §5` ✓. Contradições existem **entre as fontes** (R-04) — a BOM não é a causa, mas deveria sinalizá-las.
3. **Descartados:** MOSFETs 30/40 V (SiR620DP, BSC010N04NS), SMA, PTC, chip fusível 32 V, SMBJ36A, driver bootstrap, ponte reta — todos constam da tabela §3 com motivo e origem corretos. Os 7 itens de footprint pop da §4 estão corretamente fora da BOM, incluindo test points TP1–TP12 (B-03 fechado coerente).
4. **Conflito de referências D2–D5/U5–U8:** **é real**, não é invenção do autor. Evidência: `component-selection.md` §4 usa D2/D3 para Schottky de roda-livre e U5=driver/U6=buck/U7=LDO; `03-protections-and-pcb.md` §3.2 usa "D3/D4" para os antiparalelos (colisão com D3 de roda-livre). A resolução da BOM (D2/D3 roda-livre, D4/D5 antiparalelo, U5/U6 drivers, U7 buck, U8 LDO) é consistente e a nota de topo está correta. Severidade BAIXO — basta a verificação declarada na Fase 4.
5. **A-01..A-04:** todas permanecem **resolvidas** na BOM: A-01 (classe 100 V + rejeição formal dos candidatos, linhas 4–5 e §3); A-02 (D4/D5 + R_in 1,5 kΩ 1 W, linhas 14–15); A-03 (drivers com charge-pump, linha 6); A-04 (100 % duty por construção, linha 6).
6. **V1/V2 honestidade:** confirmado. Nenhum MPN comprável foi declarado; todos os itens sem datasheet estão marcados V1; a alegação "base JLCPCB vazia" foi **reexecutada nesta revisão** (`search_jlcpcb_parts` com duas consultas distintas — "STM32G474" e "resistor" — ambas retornaram base vazia). Pendências V1/V2 declaradas de forma completa e honesta, incluindo M-03 parcial e J_IN.

## 5. O que NÃO pôde ser verificado (NÃO VALIDADO)

| Item | Motivo |
|---|---|
| Todos os parâmetros de datasheet (clamp real SMBJ33A, V_R/CTR do PC817, Vgs(max), curva do fusível 15 A, θja, Vrwm USBLC6, periféricos TPS54260, disipação AMS1117) | `docs/datasheets/` verificada e **vazia**; nenhuma consulta a datasheet permitida |
| Estoque/preço/tier JLCPCB e MPNs | Base local vazia (reconfirmado por reexecução); sourcing fora do escopo desta fase |
| Conectividade/elétrico real (nets, drivers, conectividade de pads) | Não existem `.kicad_sch`/`.kicad_pcb` (Fase 4 não executada) — `run_erc`, `list_schematic_nets`, `query_traces` etc. sem alvo |
| Divergência real doc 01 vs. doc 02 (R-04) sobre qual valor térmico é o correto | Exige recálculo pelo autor das fontes; revisão não refaz cálculo |
| Creepage/clearance e EMI | D-08 (requisitos internos) e ausência de filtro EMI na BOM; item depende de Fase 7 |
| Corrente nominal do barrier strip (D-05) e do J_IN | Não dimensionada nas fontes; BOM declara corretamente |

## 6. Recomendações objetivas (condições para a Fase 4)

1. Corrigir R-01, R-02 e R-03 (adicionar as 3 linhas omitidas ou registrar exclusão justificada) — antes de iniciar o esquemático.
2. Reconciliar R-04 nas fontes (doc 01 §3 × doc 02) e atualizar a nota da BOM — antes da Fase 7 (térmica/layout).
3. R-05..R-07 podem ser corrigidos junto com os itens 1–2; não bloqueiam o início da Fase 4.
4. Na Fase 4, verificar contra o esquema a numeração D2–D5/U5–U8 conforme a nota da BOM (conflito real, resolução registrada).

---

*Relatório gerado por `electronics-reviewer` em 2026-12-08. Nenhuma escrita fora deste arquivo; nenhum arquivo existente do projeto foi alterado (verificado por `git status` antes e depois — somente este novo arquivo untracked foi criado).*
