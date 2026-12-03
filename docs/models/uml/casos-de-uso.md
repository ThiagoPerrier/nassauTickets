# Diagramas UML — nassauTickets

## Atores
- **Agente Cliente (AC):** emite senha anonimamente no totem e acompanha o painel.
- **Agente Atendente (AA):** chama senhas e executa o atendimento no guichê.
- **Agente Sistema (AS):** processa regras, persiste dados e atualiza informações.

## Casos de uso
- Emitir senha.
- Consultar painel de chamadas.
- Chamar próxima senha.
- Chamar senha novamente.
- Registrar não comparecimento.
- Iniciar atendimento.
- Finalizar atendimento.
- Consultar histórico de chamadas.

## Diagrama de casos de uso (Mermaid)
```mermaid
flowchart LR
    AC[Agente Cliente] --> E[Emitir senha]
    AC --> P[Consultar painel]
    AA[Agente Atendente] --> C[Chamar próxima senha]
    AA --> R[Chamar novamente]
    AA --> N[Registrar não comparecimento]
    AA --> I[Iniciar atendimento]
    AA --> F[Finalizar atendimento]
    AS[Agente Sistema] --> Q[Aplicar regra de prioridade]
    AS --> DB[(Banco de dados)]
    E --> DB
    C --> Q
    C --> DB
    R --> DB
    N --> DB
    I --> DB
    F --> DB
    P --> DB
```

## Diagrama de estados da senha (Mermaid)
```mermaid
stateDiagram-v2
    [*] --> EMITIDA
    EMITIDA --> AGUARDANDO
    AGUARDANDO --> CHAMADA
    CHAMADA --> CHAMADA_NOVAMENTE
    CHAMADA_NOVAMENTE --> EM_ATENDIMENTO
    CHAMADA_NOVAMENTE --> NAO_COMPARECEU
    EM_ATENDIMENTO --> ATENDIDA
    NAO_COMPARECEU --> [*]
    ATENDIDA --> [*]
```

## Fluxo principal de atendimento (Mermaid)
```mermaid
flowchart TD
    A[Atendente solicita próxima senha] --> B[Sistema aplica prioridade e bloqueio transacional]
    B --> C{Existe senha disponível?}
    C -- Não --> D[Informar fila vazia]
    C -- Sim --> E[Registrar primeira chamada e guichê]
    E --> F{Cliente compareceu?}
    F -- Sim --> G[Iniciar atendimento]
    G --> H[Finalizar atendimento]
    H --> I[Marcar senha como ATENDIDA]
    F -- Não --> J[Chamar novamente]
    J --> K{Compareceu após segunda chamada?}
    K -- Sim --> G
    K -- Não --> L[Marcar NAO_COMPARECEU]
```

## Observação
Os diagramas descrevem o fluxo previsto e os estados tratados pelo backend atual. Recursos ainda não implementados, como autenticação completa, relatórios e encerramento automático do expediente, não devem ser considerados concluídos apenas por constarem como evolução prevista.
