# Flaskr — Sistema Web com Flask e SQLAlchemy

Projeto acadêmico desenvolvido para a atividade prática de Backend, utilizando Flask e o padrão MVC.

## Tecnologias utilizadas

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- Bootstrap 5
- HTML e CSS
- Werkzeug
- Pillow

## Funcionalidades

- Cadastro e autenticação de usuários.
- Armazenamento seguro de senhas com hash.
- Upload de fotos de perfil.
- Criação, edição e exclusão de publicações.
- Upload de imagens nas publicações.
- Persistência de dados utilizando SQLAlchemy.
- Calculadora estimada de IRPF.
- Cálculo proporcional de 13º salário.
- Interface responsiva com Bootstrap 5.

## Como executar

1. Clone o repositório.
2. Crie um ambiente virtual:

   `python -m venv venv`

3. Ative o ambiente virtual no Windows:

   `venv\Scripts\activate`

4. Instale as dependências:

   `pip install -r requirements.txt`

5. Execute a aplicação:

   `flask --app flaskr run --debug`

6. Acesse `http://127.0.0.1:5000`.

## Banco de dados

O banco SQLite é inicializado automaticamente pelo Flask-SQLAlchemy.

## Observação

Os cálculos financeiros são estimativas didáticas e não substituem cálculos oficiais.