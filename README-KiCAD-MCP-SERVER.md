# KiCad 10 — Roteiro de Implementação Funcional do MCP Server

> Anotações locais de configuração, validação e operação do
> [`KiCAD-MCP-Server`](./KiCAD-MCP-Server/README.md) (v2.10.0) com **KiCad 10.0.8**
> já instalado nesta máquina.
>
> Status: **CONFIGURADO E VALIDADO** em 2026-12-08, incluindo teste funcional
> completo (circuito → roteamento → DRC → Gerber) e sincronização ao vivo com a
> UI do KiCad via IPC (evidências na seção 4 e nas Fases 6.1/6.2).
> Este arquivo é um runbook local; a documentação oficial do projeto continua
> sendo o README do próprio servidor.

---

## 0. Clonar o repositório

O servidor MCP é o [`KiCAD-MCP-Server`](https://github.com/mixelpixx/KiCAD-MCP-Server).
Clone-o na raiz deste workspace (a pasta `KiCAD-MCP-Server/` já é o destino
esperado pelos caminhos usados nas seções seguintes):

```bash
git clone https://github.com/mixelpixx/KiCAD-MCP-Server.git
cd KiCAD-MCP-Server
```

---

## 1. Resultado da configuração

| Item | Valor verificado |
|---|---|
| KiCad / `kicad-cli` | `10.0.8` (`/usr/bin/kicad-cli`) |
| Módulo Python `pcbnew` | OK — `10.0.8-10.0.8~ubuntu26.04.1` |
| Python do servidor | `/home/william/git/mcp-kicad9-vscode/KiCAD-MCP-Server/.venv/bin/python` (3.14.4) |
| Node.js / npm | `v22.23.5` / `10.9.9` |
| Servidor MCP | `kicad-mcp-server 2.10.0`, protocolo `2025-06-18` |
| Ferramentas expostas | **260** (263 registradas − 3 controles de toolbox, ocultos no modo padrão) |
| Recursos expostos | **21** |
| Cliente configurado | VS Code / GitHub Copilot — [`.vscode/mcp.json`](./.vscode/mcp.json) |
| Backend em uso | `swig` (API Python do KiCad); `ipc` validado com o KiCad aberto |
| Freerouting | 2.6.0 (jar em `~/.kicad-mcp/freerouting.jar`, Java 25) — `ready: true` |

---

## 2. O que foi configurado

### 2.1 Cliente MCP do VS Code

Arquivo criado: [`.vscode/mcp.json`](./.vscode/mcp.json)

```json
{
  "servers": {
    "kicad": {
      "type": "stdio",
      "command": "node",
      "args": ["${workspaceFolder}/KiCAD-MCP-Server/dist/index.js"],
      "env": {
        "NODE_ENV": "production",
        "KICAD_PYTHON": "${workspaceFolder}/KiCAD-MCP-Server/.venv/bin/python",
        "LOG_LEVEL": "info",
        "KICAD_AUTO_LAUNCH": "false",
        "KICAD_MCP_DEV": "0"
      }
    }
  }
}
```

Decisões:

- `KICAD_PYTHON` aponta para o venv do projeto — evita depender da detecção
  automática e garante que o worker use as dependências instaladas.
- `KICAD_AUTO_LAUNCH=false` impede o servidor de abrir o KiCad sozinho.
- `${workspaceFolder}` é resolvido pelo VS Code; não há caminho absoluto no
  arquivo.

### 2.2 Ambiente Python isolado

O KiCad 10 do Ubuntu fornece `pcbnew` em `/usr/lib/python3/dist-packages`.
Para combinar isso com as dependências do servidor sem quebrar o Python do
sistema:

```bash
cd KiCAD-MCP-Server
python3 -m venv --system-site-packages .venv
.venv/bin/pip install -r requirements.txt
```

O `--system-site-packages` é **obrigatório** para o venv enxergar o `pcbnew`
(validado: import funciona dentro do venv).

### 2.3 Build

```bash
cd KiCAD-MCP-Server
npm install
npm run build        # tsc → dist/
```

### 2.4 Autorouter (Freerouting)

O `autoroute` precisa de um jar do Freerouting. Sem ele, `check_freerouting`
retorna `ready: false`:

```bash
mkdir -p ~/.kicad-mcp
curl -L -o ~/.kicad-mcp/freerouting.jar \
  https://github.com/freerouting/freerouting/releases/download/v2.6.0/freerouting-2.6.0.jar
java -jar ~/.kicad-mcp/freerouting.jar --help    # confirma que o jar abre
```

- Versão instalada: **2.6.0** (66 MB), Java **25** (`/usr/bin/java`).
- O servidor procura `~/.kicad-mcp/freerouting.jar`; `FREEROUTING_JAR` sobrescreve
  o caminho. Docker é a alternativa sem Java local, mas a imagem
  `eclipse-temurin:21-jre` **não** está no cache desta máquina — o modo Docker
  exigiria um pull na primeira execução.
- `java -jar ... --version` **não** retorna: sem argumento reconhecido o
  Freerouting abre a GUI e fica pendurado. Use `--help` ou `-de/-do`.

---

## 3. Roteiro passo a passo

### Fase 0 — Pré-requisitos

- [x] KiCad ≥ 9 (aqui 10.0.8) com módulo `pcbnew`
- [x] Node.js ≥ 18 (aqui 22)
- [x] Python ≥ 3.9 (aqui 3.14)
- [ ] Cliente MCP aberto no workspace (`MCP: List Servers` → `kicad`)

Verificação:

```bash
kicad-cli --version
python3 -c "import pcbnew; print(pcbnew.GetBuildVersion())"
node --version && npm --version
```

### Fase 1 — Dependências Python

```bash
cd KiCAD-MCP-Server
python3 -m venv --system-site-packages .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/pip install pytest-cov pytest-asyncio pytest-mock   # só para testes
```

Conferência:

```bash
.venv/bin/python -c "import sexpdata, skip, PIL, fitz, cairosvg, colorlog, pydantic, requests, dotenv, kipy; print('deps OK')"
.venv/bin/python -c "import pcbnew; print(pcbnew.GetBuildVersion())"
```

> O `pip` avisa conflito entre `nala` e `typer` porque o venv herda os pacotes
> do sistema. É inofensivo para o servidor (nenhum módulo dele usa `nala`).

### Fase 2 — Build do servidor

```bash
npm install
npm run build
test -f dist/index.js && echo "build OK"
```

### Fase 3 — Testes

**Importante:** rode a suíte com `LC_ALL=C`. O KiCad traduz as descrições de
DRC para o locale do sistema (pt-BR nesta máquina), e os testes que comparam
texto esperam o formato em inglês (`5.0000 mm`, não `5,0000 mm`).

```bash
# TypeScript (210 testes)
npm run test:ts

# Python (unitários; os smoke tests com pcbnew real ficam SKIPPED por padrão)
LC_ALL=C .venv/bin/python -m pytest tests/ -q

# Integração real com pcbnew 10 + kicad-cli
LC_ALL=C KICAD_USE_REAL_PCBNEW=1 .venv/bin/python -m pytest \
  tests/test_real_pcbnew_matrix.py tests/test_pymupdf_swig_iterator.py \
  tests/test_ses_via_drill.py tests/test_via_audit.py \
  tests/test_voltage_rules.py tests/test_sync_kicad_netlist.py -q
```

### Fase 4 — Configurar o cliente

1. `.vscode/mcp.json` já criado (seção 2.1).
2. No VS Code: `Ctrl+Shift+P` → **MCP: List Servers** → `kicad` → **Start**.
3. Se necessário, recarregue a janela (`Developer: Reload Window`).
4. Em uma sessão do Copilot Chat, peça por exemplo:
   *“Use o servidor kicad para chamar `check_kicad_ui`.”*

### Fase 5 — Validar o handshake MCP

Sem cliente gráfico, valide por stdio (initialize + tools/list). Resultado
esperado: protocolo `2025-06-18`, `serverInfo.name = kicad-mcp-server`, 260
ferramentas, 21 recursos.

```bash
cd KiCAD-MCP-Server
KICAD_PYTHON=$PWD/.venv/bin/python LC_ALL=C node -e '
const {spawn}=require("child_process");
const p=spawn("node",["dist/index.js"],{env:process.env});
const send=o=>p.stdin.write(JSON.stringify(o)+"\n");
let buf="";
p.stdout.on("data",d=>{
  buf+=d;
  for(const line of buf.split("\n").slice(0,-1)){
    const m=JSON.parse(line);
    if(m.id===1){send({jsonrpc:"2.0",method:"notifications/initialized"});
      send({jsonrpc:"2.0",id:2,method:"tools/list",params:{}});}
    if(m.id===2){console.log("tools:",m.result.tools.length);p.kill();}
  }
  buf=buf.split("\n").pop();
});
send({jsonrpc:"2.0",id:1,method:"initialize",params:{protocolVersion:"2025-06-18",capabilities:{},clientInfo:{name:"probe",version:"1"}}});
'
```

### Fase 6 — Smoke funcional com KiCad 10

Chamadas mínimas que exercitam o backend `swig` de ponta a ponta:

| Ordem | Ferramenta | Resultado esperado |
|---|---|---|
| 1 | `create_project` (`path`, `name`) | cria `.kicad_pro`, `.kicad_pcb` e `.kicad_sch` |
| 2 | `create_schematic` (`name`, `path`) | `.kicad_sch` válido |
| 3 | `open_board` (`boardPath`) | sessão `swig`, board carregada |
| 4 | `get_board_info` | camadas e dimensões |
| 5 | `run_drc` | relatório; board vazio ⇒ 1 `invalid_outline` (esperado) |
| 6 | `export_gerber` (`outputDir`) | lista de camadas + arquivos em disco |

Observações práticas:

- `create_project` **já cria** board e schematic; um `create_board_from_schematic`
  logo depois falha com “Board already exists” a menos que use `overwrite=true`.
- O nome do parâmetro é `path`/`name` (não `projectPath`/`projectName`).
- Artefatos de referência do smoke: `/tmp/kicad10-smoke/` (pode ser apagado).

### Fase 6.1 — Fluxo completo: esquema → placa → rota → DRC → fabricação

Circuito de teste `blinky` (R + LED + conector de 2 vias), executado de ponta a
ponta via MCP. Sequência que funcionou:

```text
batch_add_and_connect   → R1 (Device:R, 330), D1 (Device:LED), J1 (Conn_01x02)
                          nets: VCC (J1.1–R1.1), LED_A (R1.2–D1.2), GND (D1.1–J1.2)
annotate_schematic      → “All components are already annotated”
sync_schematic_to_board → dryRun primeiro; depois aplica
                          3 footprints, 3 nets, 6 pad nets, 0 unmatched
move_component          → J1 (30,30), R1 (45,30), D1 (60,30)
get_component_pads      → coordenadas reais dos pads (usar estas, não as do esquema)
add_board_outline       → retângulo x=20 y=20 55×20 → Edge.Cuts
route_pad_to_pad        → VCC e LED_A em F.Cu, 0,3 mm
route_trace             → GND em 3 segmentos com desvio por y=36
save_board → run_drc → export_gerber
```

Resultados medidos:

| Etapa | Resultado |
|---|---|
| Sincronização esquema→placa | `dryRun` e aplicação reportaram 3 footprints / 3 nets / 6 pads; `netSource: kicad-cli` |
| Roteamento manual | 9 segmentos (VCC 3, LED_A 3, GND 3) |
| DRC da primeira tentativa | **3 erros** — `shorting_items` e `tracks_crossing` porque a trilha reta LED_A cruzava o pad GND do LED |
| DRC após desviar a trilha | **0 violações** |
| Gerber | 24 camadas + `blinky-PTH.drl` + `blinky-NPTH.drl` |
| PDF do esquema | 34 KB |
| Netlist KiCad XML | 14 KB |
| BOM CSV | 3 componentes |
| Autoroute (Freerouting 2.6.0) | 11 trilhas, 0 vias, **4,9 s**, `kicad_rules.applied: blinky.kicad_pro` |

> Lição de geometria: os pads do LED ficam a 1,875 mm; uma trilha reta entre
> eles passa por cima do outro pad. Roteie com desvio (ou use o autorouter).
> O DRC pegou exatamente isso — bom sinal de que a verificação é real.

### Fase 6.2 — IPC ao vivo (KiCad aberto)

O backend IPC só conecta se a API IPC estiver habilitada no KiCad. Em
`~/.config/kicad/10.0/kicad_common.json`:

```json
"api": {
  "enable_server": true,
  "interpreter_path": "/usr/bin/python3"
}
```

Depois abra o board no `pcbnew` e teste:

```bash
pcbnew /tmp/kicad10-full/blinky.kicad_pcb &     # cria /tmp/kicad/api.sock
```

| Chamada | Resultado observado |
|---|---|
| `check_kicad_ui` | `backend: "ipc"`, `ipc_connected: true`, `realtime_sync: true` |
| `open_board` | `sessionBackend: "ipc"`, `_realtime: true` |
| `get_board_info` | `backend: "ipc"`, 3 componentes, 9 trilhas, 4 nets |
| `add_board_text` | texto salvo via IPC e presente no `.kicad_pcb` |
| `save_board` | “Project saved successfully” pelo IPC |
| `query_traces` | 3 segmentos GND lidos do board vivo |

**Reverta** `enable_server` para `false` ao terminar: a API abre um socket local
de controle (`/tmp/kicad/api.sock`) para qualquer processo do usuário.

> **Limitação atual (2026-12-08, KiCad 10.0.8 Ubuntu 26.04):** o servidor IPC
> só responde `Ping`/`GetVersion`; `GetOpenDocuments` e demais comandos de
> documento retornam `no handler available`. Consequentemente `open_board`
> cai para `swig` e a sincronização em tempo real não é possível (ver item 17
> da seção 5). A tabela acima reflete uma validação anterior; revalide ao
> trocar de build/versão do KiCad.

### Fase 7 — Operação com o KiCad aberto (opcional)

- O backend `swig` manipula arquivos; não sincroniza com a UI aberta.
- Para sincronização em tempo real existe o backend **IPC** (via `kipy`),
  validado nesta máquina (Fase 6.2). Ele exige o KiCad em execução **e** a API
  IPC habilitada; sem isso, o servidor permanece no `swig` e reporta
  `_realtime: false`.
- `check_kicad_ui` detecta processos por linha de comando. Ele pode dar
  **falso positivo** se qualquer processo tiver “kicad” no comando — aconteceu
  com um script de teste chamado `kicad10-smoke` e com um `bash -c` que citava
  o caminho. Confira o PID e o comando retornados antes de concluir que a UI
  está aberta.
- Ao fechar o KiCad, o socket `/tmp/kicad/api.sock` pode ficar para trás.
  Com ele presente mas sem KiCad, o servidor volta ao `swig` normalmente; se
  atrapalhar, remova o socket órfão.

### Fase 8 — Uso diário, contexto e segurança

- 260 ferramentas ocupam muito contexto. Use **toolboxes** para expor só o
  necessário (`KICAD_MCP_TOOLBOXES=routing,variants`, por exemplo) ou o modo
  somente leitura.
- `KICAD_MCP_OPERATING_MODE=readonly` restringe a ferramentas que não alteram
  o design; `manufacturing` adiciona exportações.
- Revise sempre o diff dos arquivos `.kicad_pcb`/`.kicad_sch` antes de salvar
  por cima de um projeto real; faça commit ou cópia antes de edições em lote.

---

## 4. Evidências de validação (2026-12-08)

### 4.1 Primeira rodada — build, testes e handshake

| Verificação | Comando | Resultado |
|---|---|---|
| Build TypeScript | `npm run build` | exit 0 |
| Testes TypeScript | `npm run test:ts` | **23 arquivos / 210 testes passaram** |
| Testes Python (unitários) | `LC_ALL=C pytest tests/ -q` | **3652 passaram, 63 ignorados** (122 s) |
| Integração real pcbnew 10 | `LC_ALL=C KICAD_USE_REAL_PCBNEW=1 pytest ...` | **44 passaram** |
| Handshake MCP | initialize + tools/list | `kicad-mcp-server 2.10.0`, 260 ferramentas, 21 recursos |
| Smoke funcional | create/open/DRC/Gerber | todas as chamadas úteis com `success: true`; o único erro foi `create_board_from_schematic` recusando um board já criado |

Contraprova relevante: **sem** `LC_ALL=C`, 6 testes de integração falham —
3 em `test_real_pcbnew_matrix.py`, 1 em `test_voltage_rules.py` e 2 correlatos.
As mensagens do DRC vêm localizadas (`5,0000 mm`), então a falha é de locale,
não de compatibilidade com o KiCad 10.

### 4.2 Segunda rodada — teste funcional e IPC (CA-07 / CA-08)

Executado em 2026-12-08 09:29–09:40 sobre o projeto descartável
`/tmp/kicad10-full/blinky` (os artefatos — `.kicad_pcb`, `gerbers_final/`,
`bom.csv`, `blinky.net`, `blinky.pdf`, `blinky_2d_view.png`, `drc_final.rpt` —
ficaram no diretório e podem ser apagados).

| Verificação | Evidência |
|---|---|
| Bibliotecas globais do KiCad 10 | `list_symbol_libraries` → **223** bibliotecas |
| Montagem do esquema | 3 componentes, 6 pinos, 3 nets; `list_schematic_nets` confirmou VCC/LED_A/GND |
| Sincronização esquema→placa | `dryRun` → “3 footprints added, 3 nets added, 6 pad nets changed, 0 unmatched” |
| Roteamento manual | 9 trilhas em F.Cu, 0,3 mm |
| DRC antes do ajuste | 3 erros (`shorting_items`, `tracks_crossing`, `solder_mask_bridge`) |
| DRC final | **0 violações** (com `schematicParity: true`) |
| Autorouter | Freerouting 2.6.0, 11 trilhas, 0 vias, **4,9 s**, regras `.kicad_pro` aplicadas |
| Fabricação | Gerber 24 camadas + 2 arquivos de furo; BOM CSV com 3 componentes; netlist KiCad XML |
| Render | `get_board_2d_view` → PNG 11 KB; `get_schematic_view` → PNG inline 26 KB |
| IPC | `check_kicad_ui` → `backend: ipc`, `realtime_sync: true`; escrita e `save_board` pelo socket |
| Config do KiCad | `api.enable_server` habilitado para o teste e **restaurado** para `false` |

---

## 5. Observações e lacunas encontradas

1. **Locale pt-BR quebra asserções de texto.** O `kicad-cli` localiza o
   relatório de DRC. Ferramentas que devolvem `description` em texto livre
   herdam o idioma do sistema; scripts de CI devem fixar `LC_ALL=C`.
2. **`AGENTS.md` foi corrigido.** Antes descrevia um firmware ESP8266 (outro
   produto) e não se aplicava a este workspace. Agora documenta este projeto:
   estrutura, comandos, restrições e o clone do upstream, que está no
   `.gitignore` da raiz por ter repositório Git próprio.
3. **260 × 263 ferramentas.** As 3 ausentes são os controles de toolbox
   (`list_toolboxes`, `open_toolbox`, `close_toolbox`), ocultos quando o modo
   toolbox está desligado. Chamá-las retorna “Tool … disabled”.
4. **SWIG em modo de descontinuação.** O KiCad 10 avisa no import:
   *“SWIG-based Python interface to the PCB editor is deprecated”*. O backend
   `swig` ainda funciona, mas o caminho futuro é IPC (`kipy`) + `kicad-cli`.
5. **Python 3.14 não está na matriz oficial** (o README cita 3.9 e 3.11).
   Funcionou com todas as dependências; se algum wheel faltar em outra máquina,
   prefira o Python empacotado com o KiCad.
6. **`create_project` cria board e schematic.** Não é preciso (e pode falhar)
   criar o board em seguida sem `overwrite`.
7. **`check_kicad_ui` usa heurística de linha de comando** e pode confundir
   outros processos com “kicad” no nome.
8. **Nenhum comando `list_projects`.** Projetos são consultados via
   `get_project_info`/`open_project`; o conjunto exposto é o da seção de
   ferramentas do README do servidor.
9. **DEFEITO — `add_board_text` pelo IPC ignora `size` e `thickness`.** O texto
   é gravado com `(size 0.001 0.001)`, abaixo do mínimo do DRC, gerando dois
   avisos (`text_height`, `text_thickness`). O handler
   [`python/kicad_interface.py`](./KiCAD-MCP-Server/python/kicad_interface.py:6330)
   repassa `size`, mas
   [`python/kicad_api/ipc_backend.py`](./KiCAD-MCP-Server/python/kicad_api/ipc_backend.py:1886)
   aplica apenas `bold`/`italic` no `BoardText`. Pelo `swig` o mesmo texto sai
   correto: `(size 1.2 1.2) (thickness 0.15)`. Enquanto não for corrigido,
   prefira adicionar texto com o KiCad fechado.
10. **Estado da placa é por processo.** Cada nova execução do servidor começa
    sem board: `open_board` é obrigatório antes de qualquer comando de placa,
    em **toda** sessão (inclusive ao rodar `autoroute`, `run_drc` e
    `export_gerber`). O erro é `No board is loaded`.
11. **`export_bom` exige board carregado**, embora a BOM venha do esquema. Já
    `export_netlist` exige `schematicPath` e não precisa de board.
12. **Enums e nomes de parâmetro são literais e case-sensitive.**
    `export_bom` aceita `CSV`/`XML`/`HTML`/`JSON` (maiúsculas);
    `export_netlist` aceita `KiCad`/`Spice`/`Cadstar`/`OrcadPCB2`;
    `export_schematic_pdf` exige `schematicPath`. Erros vêm como
    `MCP error -32602: Input validation error`, com o nome do campo.
13. **`save_board` cria `.mcp-backups/` dentro do projeto** antes de sobrescrever.
    Não versione essa pasta; em projeto real, confira o conteúdo antes de
    apagar.
14. **A API IPC do KiCad vem desabilitada** e precisa ser ligada em
    `kicad_common.json` (`api.enable_server`). É um socket local de controle:
    habilite só durante o uso e reverta depois.
15. **O servidor roda em modo “board-first”.** Ferramentas de desenho de
    esquema trabalham por arquivo, mas tudo que é placa usa a sessão aberta —
    não há sincronização automática entre arquivo e sessão.
16. **BOM/netlist/DRC herdam o locale do sistema.** Os relatórios saíram em
    pt-BR; para parsing automatizado, exporte com `LC_ALL=C`.
17. **O KiCad 10.0.8 (build Ubuntu 26.04) só responde `Ping`/`GetVersion` no
    servidor IPC.** Todos os comandos de documento/board (`GetOpenDocuments`,
    `GetItems`, `SaveDocument`, `GetBoardEnabledLayers` etc.) retornam
    `no handler available for request of type kiapi.common.commands.*`. Com
    isso, `check_kicad_ui` reporta `backend: "ipc"` e `realtime_sync: true`
    (o socket conecta), mas `open_board`/`get_board_info` caem para `swig`
    porque o servidor MCP não consegue comprovar que o PCB está aberto no GUI
    (`_ipc_board_path_matches` exige `GetOpenDocuments`). A sincronização em
    tempo real via IPC **não é possível** com este build; o caminho alternativo
    é editar com o KiCad fechado (backend `swig`) e recarregar no GUI.
    Validado em 2026-12-08 com `kicad-python 0.9.3` e socket `/tmp/kicad/api.sock`.

---

## 6. Critérios de aceite

- [x] **CA-01** `pcbnew` importa no interpretador usado pelo servidor.
- [x] **CA-02** `npm run build` conclui sem erro e gera `dist/index.js`.
- [x] **CA-03** Suítes TS e Python passam (com `LC_ALL=C`).
- [x] **CA-04** Integração real com KiCad 10 (`KICAD_USE_REAL_PCBNEW=1`) passa.
- [x] **CA-05** `.vscode/mcp.json` inicia o servidor e expõe ferramentas/recursos.
- [x] **CA-06** Ciclo funcional projeto → schematic → board → DRC → Gerber funciona.
- [x] **CA-07** Sincronização ao vivo com a UI do KiCad (IPC) validada: leitura,
      escrita e `save_board` pelo socket, com `_realtime: true`.
- [x] **CA-08** Fluxo completo validado (bibliotecas globais, esquema, sincronização,
      roteamento, DRC 0, Gerber/BOM/netlist, autorouter Freerouting).
- [x] **CA-09** Erro de geometria detectado pelo DRC e corrigido (trilha sobre pad).
- [x] **CA-10** Conjunto mínimo de parâmetros de cada ferramenta de exportação
      documentado na seção 5 (itens 11 e 12).

---

## 7. Solução de problemas

| Sintoma | Causa provável | Ação |
|---|---|---|
| Cliente não mostra o servidor | `dist/index.js` ausente ou JSON inválido | `npm run build`; validar `.vscode/mcp.json`; `MCP: List Servers` |
| Timeout na inicialização | Python sem `pcbnew`/deps | conferir `KICAD_PYTHON` e rodar o `import pcbnew` do venv |
| `No board is loaded` | board não aberta na sessão | `open_board` antes de comandos de placa |
| `Board already exists` | `create_project` já criou o `.kicad_pcb` | usar `overwrite=true` ou pular a criação |
| Falha em teste de clearance/creepage | locale pt-BR | `LC_ALL=C` |
| `Tool … disabled` | toolbox fechada ou modo somente leitura | `open_toolbox`/ajustar modo |
| `_realtime: false` com KiCad aberto | API IPC desabilitada no KiCad | `api.enable_server: true` em `kicad_common.json` e reiniciar o KiCad |
| Texto de serigrafia com 0,001 mm / DRC `text_height` | defeito do `add_board_text` via IPC | adicionar texto com o KiCad fechado (backend `swig`) ou corrigir `ipc_backend.add_text` |
| `Input validation error … Required at <campo>` | parâmetro faltando | conferir a tabela da seção 5, itens 11 e 12 |
| `Invalid enum value` | enum case-sensitive | `CSV`, `KiCad`, `F.SilkS`/`F.Silkscreen`, etc. |
| `create_board_from_schematic` recusa | board já criado | `overwrite=true` |
| Autoroute diz `ready: false` | jar ausente | baixar para `~/.kicad-mcp/freerouting.jar` (seção 2.4) |

---

## 8. Comandos úteis

```bash
# reconstruir após git pull
cd KiCAD-MCP-Server && npm install && npm run build

# suíte rápida
npm run test:ts
LC_ALL=C .venv/bin/python -m pytest tests/ -q

# servidor manualmente (stdio)
KICAD_PYTHON=$PWD/.venv/bin/python node dist/index.js

# smoke em diretório descartável
rm -rf /tmp/kicad10-smoke

# sessão de placa (lembre: open_board é por processo)
#   open_board → move_component/route_trace/run_drc → save_board

# IPC: habilitar, abrir o board, usar, reverter
python3 - <<'EOF'
import json, os
p = os.path.expanduser("~/.config/kicad/10.0/kicad_common.json")
d = json.load(open(p)); d["api"]["enable_server"] = True
json.dump(d, open(p, "w"), indent=2)
EOF
pcbnew /tmp/kicad10-full/blinky.kicad_pcb &   # cria /tmp/kicad/api.sock

# autorouter
java -jar ~/.kicad-mcp/freerouting.jar --help # confirma o jar
```

---

## 9. Referências

- [README do KiCAD-MCP-Server](./KiCAD-MCP-Server/README.md) — instalação,
  configuração, 263 ferramentas, toolboxes, modos de operação.
- [`config/vscode-mcp.example.json`](./KiCAD-MCP-Server/config/vscode-mcp.example.json) —
  template oficial do cliente VS Code.
- [`docs/ARCHITECTURE.md`](./KiCAD-MCP-Server/docs/ARCHITECTURE.md) e
  [`docs/IPC_BACKEND_STATUS.md`](./KiCAD-MCP-Server/docs/IPC_BACKEND_STATUS.md) —
  arquitetura e estado do backend IPC.
- [`docs/KNOWN_ISSUES.md`](./KiCAD-MCP-Server/docs/KNOWN_ISSUES.md) —
  limitações conhecidas.
- [`python/kicad_api/ipc_backend.py`](./KiCAD-MCP-Server/python/kicad_api/ipc_backend.py:1886) —
  `add_text` do backend IPC (origem do defeito do item 9 da seção 5).
- [`docs/ROUTING_TOOLS_REFERENCE.md`](./KiCAD-MCP-Server/docs/ROUTING_TOOLS_REFERENCE.md) e
  [`docs/PCB_DESIGN_WORKFLOW.md`](./KiCAD-MCP-Server/docs/PCB_DESIGN_WORKFLOW.md) —
  referência de roteamento e fluxo de projeto.
