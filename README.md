# nassauTickets

## Descrição
Sistema Web para controle de atendimento de clientes em um Laboratório de Análises Clínicas.

## Objetivo
Desenvolver um sistema capaz de gerenciar a emissão, organização, chamada e finalização de senhas de atendimento, proporcionando maior organização e agilidade no atendimento aos clientes.

## Tecnologias utilizadas
- Frontend: React 19 e Vite
- Backend: Python e Flask
- Banco de dados: MySQL 8.0
- Controle de versão: Git e GitHub

## Arquitetura do sistema
O sistema é dividido em três partes principais:

- Frontend: interface utilizada para emissão e acompanhamento das senhas e operações de atendimento.
- Backend: responsável pelas regras de negócio, gerenciamento das filas e comunicação com o banco de dados.
- Banco de dados: responsável pelo armazenamento das senhas, atendimentos, usuários e guichês.

## Funcionalidades implementadas
- Emissão de senhas prioritárias (SP).
- Emissão de senhas gerais (SG).
- Emissão de senhas para retirada de exames (SE).
- Gerenciamento da fila de atendimento.
- Chamada da próxima senha.
- Repetição de chamadas.
- Registro de não comparecimento.
- Registro do início e término dos atendimentos.
- Painel com as últimas chamadas.

## Instalação e execução

### Pré-requisitos
- Python 3.14 ou superior.
- Node.js 22 ou superior.
- MySQL 8.0.
- Git.

### Banco de dados
1. Inicie o serviço MySQL.
2. Configure as credenciais de acesso no arquivo `backend/.env`.
3. Crie e configure o banco de dados utilizando o arquivo `backend/schema.sql`, conforme a configuração do projeto.

### Backend
No terminal, entre na pasta do backend:

```powershell
cd backend
```

Ative o ambiente virtual:

```powershell
.\venv\Scripts\Activate.ps1
```

Inicie o servidor:

```powershell
python app.py
```

O backend ficará disponível em:

`http://127.0.0.1:5000`

### Frontend
Abra outro terminal e entre na pasta do frontend:

```powershell
cd frontend
```

Instale as dependências:

```powershell
npm install
```

Inicie a aplicação:

```powershell
npm run dev
```

Acesse o endereço apresentado pelo Vite, normalmente:

`http://localhost:5173`

## Estrutura do projeto

```text
nassauTickets/
├── backend/
├── docs/
│   ├── branding/
│   ├── mer/
│   ├── mockups/
│   ├── models/
│   │   └── uml/
│   └── requirements/
├── frontend/
├── .gitignore
├── LICENSE
└── README.md
```

## Branches
- main: versão principal do projeto.
- dev: branch utilizada para desenvolvimento.

As alterações são realizadas inicialmente na branch dev e posteriormente integradas à main por meio de merge.

## Membros

| Nome | Matrícula | Papel |
|---|---|---|
| Thiago Perrier | 01934443 | Desenvolvedor, Scrum Master, Documentador e Testador |

## Licença
Este projeto está disponibilizado sob a licença MIT.
