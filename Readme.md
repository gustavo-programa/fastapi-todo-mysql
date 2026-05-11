# API de Gestão de Tarefas com FastAPI, MySQL & JWT

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)

Este projeto é uma API de gerenciamento de tarefas (To-do List) que demonstra a implementação de **Relacionamentos 1:N (Um para Muitos)** entre usuários e tarefas, utilizando **MySQL** para persistência e **JWT** para garantir que cada usuário acesse apenas seus próprios dados.


## 📌 Funcionalidades Principais

- **Relacionamento entre Tabelas:** Cada tarefa criada é vinculada automaticamente ao ID do usuário logado (`Foreign Key`).
- **Isolamento de Dados:** Filtro automático para que o usuário veja e gerencie apenas as suas próprias tarefas.
- **Segurança Avançada:** Uso direto da biblioteca **Bcrypt** para hashing de senhas, garantindo compatibilidade e performance.
- **Autenticação JWT:** Proteção de rotas via Token de acesso para operações de criação, listagem e exclusão..

## 🛠️ Tecnologias e Bibliotecas

- **Linguagem:** Python 3.12
- **Framework:** FastAPI
- **Banco de Dados:** MySQL (Relacional)
- **Segurança:** PyJWT & Bcrypt (Implementação direta)
- **ORM:** SQLAlchemy

## 📸 Demonstração do Projeto

### Interface de Testes (Swagger UI)
Aqui podemos ver as rotas criadas e os testes de sucesso (201 Created).
![Swagger Docs](./screenshots/swagger-full.png)


### Criação de Tarefa com Vínculo de Usuário
Exemplo de uma tarefa criada com sucesso, já vinculada ao `owner_id` do usuário logado.
![Task Created](./screenshots/Post_Token.png)
![Task Created](./screenshots/Post_Tasks.png)

### Persistência Relacional no MySQL
Visualização da tabela de tarefas no MySQL Workbench, demonstrando os dados salvos e a integridade referencial.
![MySQL Workbench](./screenshots/Mysql.png)


## 🚀 Como Rodar o Projeto

1. **Clonar o repositório:**
   ```bash
   git clone [https://github.com/seu-usuario/fastapi-todo-mysql.git](https://github.com/seu-usuario/fastapi-todo-mysql.git)


2. **Ativar o ambiente virtual e instalar dependências:**
    ```
    .\venv\Scripts\activate
    pip install -r requirements.txt

    ```


3. **Configurar o Banco de Dados:**
    Crie um banco no PostgreSQL chamado `todo_db.`


    Ajuste a string de conexão no arquivo `app/database.py.`


4. **Executar a API:**
    ```set PYTHONPATH=.
    python -m uvicorn app.main:app --reload```

    Acesse: `http://127.0.0.1:8000/docs`


Desenvolvido por [Gustavo Jeronimo] - Conecte-se comigo no LinkedIn: https://www.linkedin.com/in/gustavo-jeronimo/
