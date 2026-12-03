# Modelo Entidade-Relacionamento — nassauTickets

## Visão geral
O banco MySQL `nassau_tickets` organiza usuários atendentes, guichês, senhas emitidas, registros de atendimento e controle da alternância da fila.

## Entidades e atributos principais

### usuarios
- `id` — chave primária.
- `nome` — nome do atendente.
- `matricula` — identificador único.
- `senha_hash` — hash da senha de acesso.
- `perfil` — ATENDENTE ou GERENTE.
- `ativo` — indica se o usuário está ativo.

### guiches
- `id` — chave primária.
- `nome` — identificação do guichê.
- `ativo` — indica se o guichê está ativo.

### senhas
- `id` — chave primária.
- `numero` — número único no padrão `YYMMDD-PPSQ`.
- `tipo` — SP, SE ou SG.
- `sequencia_dia` — sequência do tipo no dia.
- `data_referencia` — data usada para reiniciar a sequência.
- `status` — estado atual da senha.
- `data_emissao` — data e hora da emissão.

### atendimentos
- `id` — chave primária.
- `senha_id` — chave estrangeira única para `senhas`.
- `usuario_id` — chave estrangeira para `usuarios`.
- `guiche_id` — chave estrangeira para `guiches`.
- `primeira_chamada`, `segunda_chamada`, `inicio_atendimento`, `fim_atendimento` — datas e horas de auditoria.

### controle_fila
- `id` — identificador do registro de controle.
- `ultimo_grupo` — último grupo chamado (SP ou SECUNDARIA), usado para controlar a alternância da fila.

## Relacionamentos
- Uma senha pode possuir zero ou um registro de atendimento (`senhas` 1 — 0..1 `atendimentos`).
- Um usuário pode realizar vários atendimentos (`usuarios` 1 — N `atendimentos`).
- Um guichê pode realizar vários atendimentos (`guiches` 1 — N `atendimentos`).
- `controle_fila` mantém o estado global de alternância e não representa um atendimento individual.

## Diagrama ER (Mermaid)
```mermaid
erDiagram
    USUARIOS ||--o{ ATENDIMENTOS : realiza
    GUICHES ||--o{ ATENDIMENTOS : recebe
    SENHAS ||--o| ATENDIMENTOS : gera
    USUARIOS {
        int id PK
        varchar nome
        varchar matricula UK
        varchar senha_hash
        enum perfil
        boolean ativo
    }
    GUICHES {
        int id PK
        varchar nome
        boolean ativo
    }
    SENHAS {
        int id PK
        varchar numero UK
        enum tipo
        int sequencia_dia
        date data_referencia
        enum status
        datetime data_emissao
    }
    ATENDIMENTOS {
        int id PK
        int senha_id FK
        int usuario_id FK
        int guiche_id FK
        datetime primeira_chamada
        datetime segunda_chamada
        datetime inicio_atendimento
        datetime fim_atendimento
    }
    CONTROLE_FILA {
        int id PK
        enum ultimo_grupo
    }
```

## Observação de consistência
O diagrama foi elaborado a partir das tabelas e campos implementados durante o desenvolvimento. Antes da entrega, compare-o com `backend/schema.sql` para confirmar se os nomes e restrições continuam iguais.
