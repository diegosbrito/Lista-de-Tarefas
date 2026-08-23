# Gerenciador de Tarefas 

Uma aplicação de linha de comando completa e interativa desenvolvida em Python para gerenciamento de tarefas diárias. O projeto aplica os conceitos fundamentais de **CRUD** (Create, Read, Update, Delete) e utiliza persistência de dados local via formato **JSON**.

#  Funcionalidades

**Adicionar Tarefa**: Cadastro de tarefas com validação contra entradas vazias.
**Listar Tarefas**: Exibição organizada com identificador numérico e status visual ([✔️] para concluída / [❌] para pendente).
**Concluir Tarefa**: Alteração de status da tarefa escolhida por ID.
**Remover Tarefa**: Exclusão de tarefas por ID com **reorganização dinâmica e automática de numeração sequencial**.
**Persistência de Dados**: Salvamento automático em arquivo `tarefas.json` para manter as informações salvas após o encerramento da aplicação.
**Tratamento de Erros**: Validação de entradas do usuário contra erros de digitação (e.g., inserção de letras em campos numéricos) evitando *crashes*.

# Conceitos Técnicos Aplicados

**CRUD Completo**: Implementação completa das quatro operações fundamentais.
**Estruturas de Dados**: Uso de Listas para ordenação e Dicionários para representação estruturada de cada tarefa (`id`, `titulo`, `concluida`).
**Manipulação de Arquivos**: Leitura/escrita usando `open()` com contexto seguro (`with`) e codificação `UTF-8`.
**Módulo `json`**: Serialização (`json.dump`) e desserialização (`json.load`) de dados estruturados.
**Controle de Fluxo e Funções**: Modularização do código com funções focadas em responsabilidade única, loops `while` e tratamento de exceções (`try / except ValueError`).
**Indexação Dinâmica**: Utilização de `enumerate(start=1)` para reajustar IDs sequencialmente após deleções.

# Estrutura do Projeto

# text
├── tarefas.json    # Banco de dados local em formato JSON (gerado automaticamente)
├── main.py         # Código-fonte principal da aplicação
└── README.md       # Documentação do projeto