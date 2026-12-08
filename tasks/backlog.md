# Backlog

> Atividades futuras que ainda não são tarefa ativa. Mantido pelo `electronics-orchestrator`.
> Formato: descrição — valor esperado — pré-requisito.

- Modelos de bloco reutilizáveis (regulador, proteção de entrada, interface digital) em biblioteca própria do projeto — acelera projetos futuros — depende do primeiro projeto validado.
- Templates de BOM para JLCPCB com campos de MPN/LCSC — reduz retrabalho de montagem — depende de BOM consolidada.
- Checklist de revisão automatizável via chamadas MCP (ERC+DRC+ratsnest em um passo) — padroniza a revisão — depende do fluxo manual estabilizado.

## Projeto stm32-industrial-controller (backlog específico)

- Simulação SPICE do estágio PWM (switching, flyback, snubber) — validar transientes antes do protótipo — depende de modelos SPICE dos componentes (ausente no ambiente; exigir download manual).
- Biblioteca própria de footprints IPC-7351 para o projeto — reuso em projetos futuros — depende da definição do stackup e do acabamento superficial.
- Teste HIL das entradas digitais isoladas (injeção de 24V com limites de creepage) — depende de hardware físico.
- Avaliação EMI pré-fabricação (simulação de malha de comutação) — depende de definição da frequência PWM e topologia.
