# Mockups — nassauTickets

Os wireframes abaixo representam a organização funcional da interface React atual e a evolução prevista para o painel.

## 1. Emissão de senha (totem)

```text
+--------------------------------------------------+
|                  nassauTickets                   |
|           Sistema de Controle de Atendimento     |
|                                                  |
|                  EMITIR SENHA                    |
|                                                  |
|       [ Prioritária (SP)                 v ]     |
|                                                  |
|                 [ Emitir senha ]                |
|                                                  |
|             Senha emitida: SP...                 |
+--------------------------------------------------+
```

## 2. Área de atendimento

```text
+--------------------------------------------------+
|                   ATENDIMENTO                    |
|                                                  |
|             [ Chamar próxima senha ]             |
|                                                  |
|              Senha chamada: SP...                |
|                                                  |
| [ Iniciar ] [ Finalizar ] [ Chamar novamente ]   |
|                 [ Não compareceu ]               |
+--------------------------------------------------+
```

## 3. Painel das últimas chamadas

```text
+--------------------------------------------------+
|             ÚLTIMAS CINCO SENHAS CHAMADAS        |
|                                                  |
|  1. YYMMDD-SP001 — Tipo SP — Guichê 01            |
|  2. YYMMDD-SE001 — Tipo SE — Guichê 01            |
|  3. YYMMDD-SG001 — Tipo SG — Guichê 02            |
|  4. ...                                          |
|  5. ...                                          |
+--------------------------------------------------+
```

## Observações de interface
- A próxima senha da fila não deve ser exibida antes de ser chamada.
- O painel mostra somente chamadas já registradas.
- Mensagens de sucesso e erro devem ser apresentadas ao usuário.
- Os botões de iniciar/finalizar e ações de chamada devem respeitar o estado da senha.
- Os exemplos de números e guichês são ilustrativos, não dados fixos.
