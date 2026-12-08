# PROMPT MESTRE — DESENVOLVIMENTO DE CONTROLADOR INDUSTRIAL STM32 COM KICAD E MCP

## 1. Objetivo

Desenvolver um projeto eletrônico real, completo e documentado, composto por esquemático eletrônico e PCB, utilizando o KiCad e os recursos MCP (Model Context Protocol) disponíveis no ambiente.

O projeto será utilizado como estudo de caso para avaliar a capacidade da equipe de agentes de IA especializada em engenharia eletrônica.

O desenvolvimento deverá seguir boas práticas de engenharia, considerar as normas IPC aplicáveis, apresentar cálculos elétricos e térmicos, documentar decisões e realizar revisões independentes.

**O trabalho deverá ser coordenado pelo agente `electronics-orchestrator`, que deverá delegar as atividades aos agentes especializados já existentes no workspace.**

Não crie novos agentes sem justificativa técnica.

---

## 2. Regras fundamentais de execução

1. Trabalhe exclusivamente dentro da subpasta:

   `projects/stm32-industrial-controller/`

2. Não modifique arquivos externos a essa pasta, exceto quando houver autorização explícita.

3. Antes de criar ou modificar qualquer arquivo:
   - Verifique se a pasta já existe.
   - Identifique os arquivos existentes.
   - Preserve integralmente o conteúdo útil já existente.
   - Não sobrescreva arquivos sem antes compreender sua finalidade.

4. Utilize o KiCad como ferramenta principal de desenvolvimento eletrônico.

5. Utilize MCP para interagir com o KiCad, respeitando as ferramentas efetivamente disponíveis.

6. Não invente ferramentas, comandos, parâmetros ou funcionalidades MCP.

7. Antes de executar uma operação de escrita:
   - Identifique a ferramenta MCP adequada.
   - Verifique seu esquema de argumentos.
   - Entenda os efeitos da operação.
   - Execute uma alteração incremental.
   - Verifique o resultado.

8. Priorize economia de contexto:
   - Leia somente os arquivos necessários à tarefa atual.
   - Não faça varreduras indiscriminadas do workspace.
   - Não carregue datasheets completos quando somente algumas características forem necessárias.
   - Registre informações técnicas importantes em arquivos Markdown.
   - Utilize referências e caminhos para evitar repetir conteúdo entre agentes.
   - Não reproduza desnecessariamente o histórico de conversas.

9. Não considere uma atividade concluída apenas porque um agente declarou que a executou. Verifique os arquivos e resultados efetivos.

10. Não simule validações que não foram executadas.

---

## 3. Arquitetura de agentes

O agente `electronics-orchestrator` deverá coordenar o trabalho e distribuir as atividades entre os agentes especializados existentes.

Utilize preferencialmente os seguintes perfis:

| Agente | Responsabilidade |
|---|---|
| `electronics-orchestrator` | Coordenação, planejamento, delegação e integração |
| `electronics-component-engineer` | Seleção e dimensionamento dos componentes |
| `schematic-engineer` | Desenvolvimento do esquemático |
| `pcb-layout-engineer` | Desenvolvimento do layout da PCB |
| `electronics-reviewer` | Revisão independente do projeto |
| `electronics-documentation` | Documentação técnica e organização dos resultados |

### Responsabilidades do orquestrador

O orquestrador deverá:

- Manter a visão global do projeto.
- Dividir o trabalho em etapas pequenas e verificáveis.
- Delegar tarefas aos agentes especializados.
- Controlar dependências entre atividades.
- Manter o arquivo de tarefas atualizado.
- Registrar decisões de arquitetura.
- Controlar os handoffs entre agentes.
- Evitar que agentes diferentes modifiquem simultaneamente os mesmos arquivos.
- Solicitar revisão independente antes de aprovar etapas críticas.
- Consolidar os resultados.

### Comunicação entre agentes

Utilize arquivos de handoff persistentes.

Cada handoff deverá informar:

- Identificação da tarefa.
- Agente de origem.
- Agente de destino.
- Objetivo.
- Status.
- Arquivos envolvidos.
- Alterações realizadas.
- Decisões tomadas.
- Problemas encontrados.
- Pendências.
- Próxima ação recomendada.

Não transfira grandes blocos de contexto entre agentes quando um arquivo de handoff puder fornecer as informações necessárias.

---

## 4. Organização do projeto

Crie ou adapte a seguinte estrutura:

```text
projects/
└── stm32-industrial-controller/
    ├── README.md
    ├── .gitignore
    ├── requirements/
    │   ├── requirements.md
    │   └── design-constraints.md
    ├── hardware/
    │   ├── schematic/
    │   ├── pcb/
    │   ├── libraries/
    │   ├── fabrication/
    │   └── bom/
    ├── docs/
    │   ├── architecture/
    │   ├── calculations/
    │   ├── datasheets/
    │   ├── ipc/
    │   └── reviews/
    ├── simulation/
    ├── tests/
    ├── handoffs/
    │   ├── active/
    │   └── archive/
    └── tasks/
        ├── tasks.md
        └── backlog.md
```

Adapte a estrutura caso já existam arquivos ou diretórios relevantes.

### Regras para arquivos

- O README deverá refletir o estado real do projeto.
- O `.gitignore` deverá ignorar arquivos temporários, backups, caches e resultados descartáveis.
- Não ignore arquivos nativos importantes do KiCad.
- Preserve arquivos `.kicad_pro`, `.kicad_sch`, `.kicad_pcb`, `.kicad_sym`, `.kicad_mod` e demais arquivos necessários ao projeto.
- Não crie documentação duplicada.
- Mantenha cálculos e decisões de engenharia em arquivos próprios.

---

# 5. Especificação funcional do hardware

Desenvolver um controlador eletrônico industrial alimentado por 24 Vcc, baseado em microcontrolador STM32.

O projeto deverá contemplar os seguintes blocos funcionais.

## 5.1 Microcontrolador

Utilizar um microcontrolador da família STM32.

Avaliar inicialmente alternativas das famílias:

- STM32G4.
- STM32F4.
- STM32H5.

O STM32G474 poderá ser considerado como candidato inicial, mas a seleção deverá ser fundamentada tecnicamente.

Comparar:

- Quantidade de GPIOs.
- Timers disponíveis.
- Canais PWM.
- Recursos de comunicação.
- USB nativo.
- ADCs.
- Memória Flash.
- RAM.
- Encapsulamento.
- Disponibilidade.
- Custo.
- Facilidade de montagem.
- Suporte e documentação.

Apresentar uma justificativa técnica para a escolha final.

## 5.2 Programação e depuração

O projeto deverá possuir:

- Interface USB, preferencialmente USB-C.
- Interface SWD dedicada.
- Conector para ST-Link ou depurador compatível.
- Sinais SWDIO e SWCLK.
- NRST.
- GND.
- Alimentação de referência, quando aplicável.

Avaliar a implementação da USB considerando:

- Compatibilidade com o STM32 escolhido.
- Suporte do microcontrolador a USB nativo.
- Circuito de proteção ESD.
- Resistores e componentes auxiliares necessários.
- Alimentação e configuração dos pinos CC do USB-C.
- Possibilidade real de programação pela USB.

Não presumir que qualquer STM32 permite programação USB diretamente sem verificar o bootloader e os recursos disponíveis no modelo escolhido.

A interface SWD deverá continuar disponível independentemente da implementação USB.

## 5.3 Saídas PWM de potência

Implementar duas saídas PWM independentes.

Características obrigatórias:

- Tensão nominal da carga: 24 Vcc.
- Corrente máxima por canal: 5 A.
- Funcionamento simultâneo dos dois canais.
- Controle independente por PWM.
- Potência máxima total nas cargas: 240 W.

Cada canal deverá ser projetado para suportar 5 A continuamente, respeitando os limites térmicos e elétricos dos componentes.

Avaliar:

- MOSFETs de potência.
- Drivers de gate.
- Resistores de gate.
- Resistores de pull-down.
- Dissipação térmica.
- Resistência de condução.
- Tensão máxima dreno-fonte.
- Corrente contínua admissível.
- SOA.
- Comutação PWM.
- Proteção contra transientes.
- Proteção contra curto-circuito.
- Proteção contra inversão de polaridade.
- Proteção para cargas indutivas.

Não conectar as cargas diretamente aos pinos do microcontrolador.

O projeto deverá considerar tanto cargas resistivas quanto indutivas, deixando explícito o comportamento e as proteções necessárias para cada aplicação.

Dimensionar trilhas, planos de cobre, conectores e componentes para operação simultânea dos dois canais.

## 5.4 Sensores ambientais

Utilizar preferencialmente o sensor BME280, caso seja adequado à aplicação.

O sensor deverá permitir a medição de:

- Temperatura.
- Umidade relativa.
- Pressão atmosférica.

Avaliar:

- Comunicação I2C ou SPI.
- Endereçamento.
- Pull-ups.
- Desacoplamento.
- Alimentação.
- Compatibilidade lógica com o STM32.
- Posicionamento físico na PCB.
- Influência térmica dos componentes de potência.

O sensor deverá ficar fisicamente afastado de fontes de calor, especialmente dos estágios de potência e dos reguladores.

Verificar a necessidade de ventilação ou abertura no gabinete para permitir medições ambientais representativas.

## 5.5 Entradas digitais isoladas

Implementar duas entradas digitais galvanicamente isoladas.

Especificação preliminar:

- Entrada nominal: 24 Vcc.
- Duas entradas independentes.
- Isolamento galvânico entre o circuito de campo e o circuito lógico.
- Proteção contra transientes.
- Condicionamento de sinal.
- Compatibilidade com sinais industriais.

Avaliar:

- Optoacopladores ou isoladores digitais.
- Resistores de entrada.
- Dissipação dos resistores.
- Corrente mínima de acionamento.
- Faixa de tensão de entrada.
- Proteção contra inversão de polaridade.
- Filtragem.
- Distâncias de isolação.
- Creepage e clearance.

A implementação deverá garantir que o isolamento seja efetivo em todo o caminho elétrico, não apenas pela presença de um optoacoplador.

## 5.6 Alimentação

A alimentação principal será:

- 24 Vcc.

Implementar os barramentos:

- 24 Vcc.
- 5 Vcc.
- 3,3 Vcc.

Avaliar:

- Proteção contra inversão de polaridade.
- Proteção contra sobretensão.
- Proteção contra transientes.
- Fusíveis ou dispositivos equivalentes.
- TVS.
- Filtragem EMI.
- Reguladores DC/DC.
- LDOs, quando apropriados.
- Dissipação térmica.
- Sequenciamento e estabilidade das alimentações.

Considerar a potência consumida pelos dois canais de saída e pelos circuitos auxiliares.

Não dimensionar a fonte ou os conectores apenas pela corrente do circuito lógico.

---

# 6. Normas IPC e boas práticas

O desenvolvimento deverá considerar as normas IPC aplicáveis ao projeto.

Avaliar especialmente:

| Norma | Aplicação |
|---|---|
| IPC-2221 | Requisitos gerais para projeto de PCB |
| IPC-2222 | Projeto de placas rígidas |
| IPC-2152 | Capacidade de condução de corrente das trilhas |
| IPC-7351 | Footprints e padstacks para componentes SMD |
| IPC-6012 | Qualificação e desempenho de placas rígidas |
| IPC-A-600 | Critérios de aceitação de placas |
| IPC-A-610 | Critérios de aceitação de montagens eletrônicas |
| IPC-4761 | Proteção de vias |

### Regras de conformidade

1. Verifique a edição e a aplicabilidade das normas.
2. Não invente requisitos normativos.
3. Não declare conformidade integral sem acesso aos critérios aplicáveis e sem validação.
4. Diferencie recomendações de engenharia de exigências normativas.
5. Registre as referências utilizadas.
6. Documente as decisões relacionadas a:
   - Largura de trilhas.
   - Espessura do cobre.
   - Corrente admissível.
   - Temperatura.
   - Isolamento.
   - Distâncias elétricas.
   - Vias.
   - Footprints.
   - Acabamento superficial.
   - Requisitos de fabricação.

Quando não houver acesso ao texto integral de uma norma, registre essa limitação.

---

# 7. Dimensionamento elétrico e térmico

Antes de concluir o esquemático, o agente de componentes deverá elaborar os cálculos necessários.

Criar documentos específicos em:

`docs/calculations/`

Incluir, no mínimo:

- Consumo total estimado.
- Corrente da alimentação de 24 Vcc.
- Correntes dos barramentos de 5 V e 3,3 V.
- Dissipação dos reguladores.
- Dissipação dos MOSFETs.
- Dimensionamento dos drivers.
- Dimensionamento dos resistores.
- Dimensionamento das trilhas de potência.
- Dimensionamento dos conectores.
- Avaliação de temperatura.
- Avaliação de vias.
- Dimensionamento de fusíveis.
- Proteções contra transientes.

### Corrente e trilhas

Considerar:

- Dois canais operando simultaneamente.
- Corrente de 5 A em cada canal.
- Espessura do cobre.
- Largura das trilhas.
- Comprimento.
- Elevação de temperatura.
- Distribuição de corrente em planos.
- Quantidade e capacidade de vias.

Utilizar a IPC-2152 como referência para a avaliação da capacidade de corrente.

Não utilizar regras simplificadas de calculadoras online como única justificativa de dimensionamento.

### Análise térmica

Avaliar os pontos de maior dissipação:

- MOSFETs.
- Drivers.
- Conversores DC/DC.
- Resistores de potência.
- Proteções de entrada.
- Conectores.

Identificar se serão necessários:

- Planos de cobre ampliados.
- Áreas térmicas.
- Dissipadores.
- Distanciamento entre componentes.
- Limitação de corrente.
- Redução da frequência PWM.

---

# 8. Arquitetura do esquemático

O esquemático deverá ser desenvolvido incrementalmente, em blocos funcionais.

Não criar todo o circuito em uma única operação.

A ordem recomendada é:

1. Alimentação de entrada e proteções.
2. Conversores de alimentação de 5 V e 3,3 V.
3. Microcontrolador STM32.
4. Circuito de reset, clock, boot e desacoplamento.
5. Interface SWD.
6. USB-C.
7. Sensor BME280.
8. Entradas digitais isoladas.
9. Saída PWM 1.
10. Saída PWM 2.
11. Conectores.
12. Test points.

Cada bloco deverá ser validado antes da implementação do próximo.

### Visualização do esquemático

A interface gráfica do KiCad deverá ser utilizada para acompanhar a evolução do esquemático.

Antes de iniciar o desenvolvimento:

1. Verifique se o MCP consegue abrir, criar e modificar o esquemático.
2. Verifique se as alterações realizadas via MCP são refletidas na instância gráfica aberta.
3. Identifique se existe suporte real à sincronização ou atualização da interface.
4. Documente eventuais limitações.

Após concluir cada bloco:

- Salve os arquivos.
- Verifique o resultado no KiCad.
- Atualize a documentação.
- Execute as verificações aplicáveis.
- Registre o handoff, se houver mudança de agente.

**Não declare visualização em tempo real se o MCP não oferecer esse recurso.**

Se não houver sincronização automática, utilize a melhor alternativa suportada pelo KiCad, mantendo os arquivos nativos atualizados e verificáveis.

---

# 9. Desenvolvimento da PCB

A PCB somente deverá ser iniciada após a revisão e aprovação do esquemático.

O agente responsável deverá avaliar:

- PCB de duas camadas.
- PCB de quatro camadas.

A escolha deverá ser justificada tecnicamente.

Considerar:

- Correntes de potência.
- Retorno de corrente.
- Integridade de sinais.
- Ruído de comutação.
- Isolamento galvânico.
- Dissipação térmica.
- Distribuição de alimentação.
- Facilidade de fabricação.
- Custo.

### Regras de layout

1. Separar circuitos de potência e lógica.
2. Manter os caminhos de corrente de potência curtos e adequados.
3. Evitar que correntes de comutação atravessem regiões sensíveis.
4. Posicionar capacitores de desacoplamento próximos aos pinos de alimentação.
5. Manter o BME280 afastado das fontes de calor.
6. Respeitar as distâncias de isolamento.
7. Evitar trilhas desnecessariamente longas.
8. Utilizar planos de GND de maneira coerente com a arquitetura elétrica.
9. Dimensionar conectores para as correntes previstas.
10. Prever pontos de teste acessíveis.

### Test points

Prever pontos de teste para:

- 24 Vcc.
- 5 Vcc.
- 3,3 Vcc.
- GND lógico.
- GND de potência, quando aplicável.
- SWDIO.
- SWCLK.
- NRST.
- Sinais PWM.
- Sinais I2C.
- Entradas digitais.
- Sinais de diagnóstico relevantes.

---

# 10. Revisão independente

O agente `electronics-reviewer` deverá realizar uma revisão independente.

A revisão deverá avaliar:

## Esquemático

- Alimentação.
- Proteções.
- Componentes.
- Valores.
- Pinagem.
- Conexões.
- Desacoplamento.
- Interfaces.
- Isolamento.
- Circuitos de potência.
- Compatibilidade elétrica.

## PCB

- Posicionamento.
- Roteamento.
- Larguras de trilhas.
- Planos de cobre.
- Vias.
- Distâncias de isolamento.
- Dissipação térmica.
- Conectores.
- Test points.
- Regras de fabricação.

## Documentação

- Consistência entre esquemático e PCB.
- BOM.
- Datasheets.
- Cálculos.
- Decisões de projeto.
- Limitações conhecidas.

O revisor deverá classificar os problemas:

- Crítico.
- Alto.
- Médio.
- Baixo.
- Sugestão.

Cada problema deverá conter:

- Identificação.
- Descrição.
- Evidência.
- Arquivo e localização.
- Risco.
- Correção recomendada.

O agente implementador deverá corrigir os problemas identificados e solicitar nova revisão.

Não aprovar o projeto enquanto houver problemas críticos ou altos sem resolução ou justificativa formal aceita.

---

# 11. Validação

Executar as verificações disponíveis no KiCad.

## Esquemático

- ERC.
- Verificação de conectividade.
- Verificação de alimentação.
- Verificação de pinos não conectados.
- Verificação de referências.
- Verificação de componentes.

## PCB

- DRC.
- Verificação de dimensões.
- Verificação de trilhas.
- Verificação de vias.
- Verificação de isolamento.
- Verificação de footprints.
- Verificação de conectividade.
- Verificação de zonas de cobre.

## Documentação de fabricação

Preparar, quando aplicável:

- Gerber.
- Arquivos de furação.
- BOM.
- Arquivos de posicionamento.
- Desenho de fabricação.
- Desenho de montagem.
- Notas de fabricação.

Distinguir claramente:

- Verificação automatizada.
- Revisão de engenharia.
- Simulação.
- Ensaio físico.

ERC e DRC aprovados não significam que o hardware foi validado funcionalmente.

Não declarar funcionamento comprovado sem protótipo e ensaios correspondentes.

---

# 12. Gestão de tarefas e handoffs

Manter atualizado:

- `tasks/tasks.md`
- `tasks/backlog.md`

Cada tarefa deverá possuir:

- Identificador.
- Descrição.
- Responsável.
- Dependências.
- Status.
- Critério de conclusão.
- Arquivos relacionados.

Utilizar os seguintes estados:

- Pendente.
- Em andamento.
- Aguardando revisão.
- Bloqueada.
- Concluída.

Criar handoffs em:

- `handoffs/active/`
- `handoffs/archive/`

Ao concluir uma atividade:

1. Atualize o status da tarefa.
2. Registre os arquivos alterados.
3. Documente as decisões.
4. Registre os testes executados.
5. Informe pendências.
6. Crie o handoff para o próximo agente, quando necessário.
7. Arquive handoffs concluídos.

O handoff deverá ser suficiente para que outro agente retome a atividade sem precisar ler todo o histórico da conversa.

---

# 13. Critérios de aceitação

O projeto será considerado concluído quando apresentar:

- Arquivos nativos do KiCad organizados.
- Esquemático completo.
- PCB roteada.
- Dois canais PWM independentes de 24 Vcc e 5 A cada.
- Alimentação de 24 Vcc com proteções.
- Barramentos de 5 V e 3,3 V.
- STM32 selecionado e devidamente dimensionado.
- USB-C implementada, se tecnicamente suportada.
- SWD funcional em termos de projeto elétrico.
- Sensor ambiental integrado.
- Duas entradas digitais galvanicamente isoladas.
- Dimensionamento elétrico documentado.
- Dimensionamento térmico documentado.
- Avaliação de duas versus quatro camadas.
- Test points.
- ERC executado e resultados documentados.
- DRC executado e resultados documentados.
- BOM.
- Arquivos de fabricação.
- Revisão independente.
- Documentação técnica.
- README atualizado.
- Handoffs arquivados.
- Pendências e limitações identificadas.

---

# 14. Plano de execução obrigatório

O trabalho deverá ser dividido nas seguintes fases:

| Fase | Atividade | Resultado esperado |
|---|---|---|
| 0 | Diagnóstico do workspace e agentes | Estado inicial documentado |
| 1 | Requisitos e arquitetura | Requisitos aprovados |
| 2 | Seleção de componentes | Componentes justificados |
| 3 | Cálculos elétricos e térmicos | Dimensionamento documentado |
| 4 | Esquemático incremental | Esquemático completo |
| 5 | Revisão do esquemático | Aprovação técnica |
| 6 | Definição da PCB | Stack-up e estratégia |
| 7 | Layout e roteamento | PCB completa |
| 8 | Revisão independente | Relatório de revisão |
| 9 | Correções e validações | ERC/DRC e revisões finais |
| 10 | Documentação e fabricação | Pacote técnico final |

Não avance automaticamente para uma fase que dependa de aprovação de uma fase anterior.

---

# 15. Primeira execução: iniciar pela Fase 0

**Neste primeiro momento, NÃO desenvolva o circuito eletrônico.**

O trabalho inicial deverá ser exclusivamente de diagnóstico e planejamento.

Execute as seguintes atividades:

1. Identifique a raiz do workspace.
2. Verifique se a pasta `projects/stm32-industrial-controller/` já existe.
3. Identifique os agentes especializados disponíveis.
4. Verifique os recursos MCP disponíveis para o KiCad.
5. Identifique as operações de leitura e escrita efetivamente suportadas.
6. Verifique se existe integração com a interface gráfica do KiCad.
7. Verifique as ferramentas disponíveis para ERC, DRC, exportação e manipulação de componentes.
8. Identifique limitações técnicas.
9. Crie ou atualize a estrutura de diretórios, preservando arquivos existentes.
10. Crie ou atualize `tasks/tasks.md`.
11. Crie ou atualize `tasks/backlog.md`.
12. Registre o diagnóstico em `docs/architecture/initial-assessment.md`.
13. Apresente uma proposta de arquitetura eletrônica inicial.
14. Apresente a lista de decisões que precisam de aprovação antes do desenvolvimento.

Ao final da Fase 0, apresente um relatório contendo:

- Agentes identificados.
- Recursos MCP disponíveis.
- Recursos MCP ausentes.
- Estado inicial do workspace.
- Estrutura de diretórios criada ou preservada.
- Proposta de arquitetura.
- Principais riscos técnicos.
- Decisões pendentes.
- Próximas tarefas.

**Aguarde aprovação para iniciar a Fase 1.**

---

## Diretriz final

Atue como uma equipe de engenharia eletrônica profissional, não como um gerador automático de esquemáticos.

A prioridade é produzir um projeto tecnicamente coerente, verificável, documentado e fabricável.

Prefira pequenas entregas verificáveis a grandes alterações difíceis de revisar.

Não invente componentes, especificações, resultados de testes ou capacidades do MCP.

Sempre que houver dúvida técnica relevante, registre a dúvida e apresente alternativas fundamentadas.

**A qualidade da engenharia, a rastreabilidade das decisões e a confiabilidade do hardware são mais importantes do que a velocidade de execução.**