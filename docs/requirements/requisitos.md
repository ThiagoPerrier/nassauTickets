# DOCUMENTO DE REQUISITOS — nassauTickets

## 1. Apresentação

O nassauTickets é um sistema Web para controle de atendimento de clientes em um Laboratório de Análises Clínicas.

O sistema será responsável pela emissão, organização, chamada e finalização de senhas.

## 2. Requisitos funcionais

**RF01 — Emissão de senhas**

O sistema deverá permitir a emissão de três tipos de senhas:
- SP: Senha Prioritária.
- SG: Senha Geral.
- SE: Senha para retirada de Exames.

**RF02 — Numeração**

O sistema deverá gerar senhas seguindo o padrão YYMMDD-PPSQ, com sequência reiniciada diariamente.

**RF03 — Gerenciamento de filas**

O sistema deverá organizar as senhas conforme as regras de prioridade estabelecidas.

**RF04 — Chamada de senhas**

O atendente deverá conseguir chamar a próxima senha disponível.

**RF05 — Repetição de chamada**

O atendente deverá conseguir chamar novamente uma senha, utilizando a indicação "Última chamada".

**RF06 — Atendimento**

O sistema deverá permitir iniciar e finalizar o atendimento.

**RF07 — Painel de chamadas**

O painel deverá apresentar as cinco últimas senhas chamadas.

**RF08 — Login**

O sistema deverá possuir login para o atendente.

**RF09 — Relatórios**

O sistema deverá disponibilizar relatórios diários e mensais.

**RF10 — Auditoria**

O sistema deverá registrar as informações das chamadas e dos atendimentos.

## 3. Requisitos não funcionais

**RNF01 — Tecnologia**

O frontend deverá utilizar React.

**RNF02 — Banco de dados**

O sistema deverá utilizar MySQL 8.0.

**RNF03 — Backend**

O backend deverá utilizar Python com Flask.

**RNF04 — Segurança**

O sistema deverá proteger as informações e controlar o acesso dos atendentes.

**RNF05 — Disponibilidade**

O sistema deverá tratar falhas de comunicação com o backend e banco de dados.

**RNF06 — Desempenho**

O sistema deverá organizar as filas e responder às solicitações de atendimento adequadamente.

**RNF07 — Acessibilidade**

As interfaces deverão considerar requisitos de acessibilidade.

**RNF08 — LGPD**

O sistema deverá considerar a proteção dos dados pessoais dos clientes.

## 4. Regras de negócio

**RN01:** O expediente funcionará das 7h às 17h.

**RN02:** A senha SP possui prioridade maior.

**RN03:** A senha SG possui prioridade menor.

**RN04:** A senha SE deverá ser chamada após uma SP, quando disponível.

**RN05:** A sequência de atendimento deverá respeitar o padrão SP, SE ou SG, SP, SE ou SG.

**RN06:** Qualquer guichê poderá atender qualquer tipo de senha.

**RN07:** Uma senha que não for atendida após duas chamadas deverá ser considerada abandonada.

**RN08:** Aproximadamente 5% das senhas emitidas deverão ser consideradas não atendidas.

**RN09:** Os atendimentos iniciados deverão ser concluídos pelo atendente.

**RN10:** Ao final do expediente, as senhas que permanecerem na fila deverão ser descartadas.

**RN11:** Os clientes deverão emitir suas senhas anonimamente por meio do totem.

## 5. Estados das senhas

As senhas deverão possuir os seguintes estados:

- EMITIDA
- AGUARDANDO
- CHAMADA
- CHAMADA_NOVAMENTE
- EM_ATENDIMENTO
- ATENDIDA
- NÃO_COMPARECEU

## 6. Relatórios

O sistema deverá disponibilizar:

- Quantidade de senhas emitidas.
- Quantidade de senhas atendidas.
- Quantidade de senhas por prioridade.
- Relatório detalhado das senhas.
- Tempo médio de atendimento.
- Relatório de auditoria.

## 7. Desafios adicionais

- Controle de concorrência entre atendentes.
- Reprodução de áudio durante as chamadas.
- Repetição de chamadas com indicação de última chamada.
- Tratamento de falhas do backend e banco de dados.
- Acompanhamento do desempenho dos atendimentos.