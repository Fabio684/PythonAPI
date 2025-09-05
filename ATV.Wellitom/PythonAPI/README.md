# Atividade - API Simples em Python com Deploy no Render

Este projeto é uma API simples em Python com dois endpoints do tipo GET, desenvolvida com o framework FastAPI. A API foi publicada na plataforma Render.

## Endpoints da API

-   `/health`: Retorna um status indicando que a aplicação está funcionando.
-   `/me`: Retorna informações pessoais do aluno (nome, e-mail, curso, GitHub, cidade e interesses).

## Como Rodar a API Localmente

1.  **Pré-requisitos:** Certifique-se de que você tem o Python 3.7 ou superior instalado.
2.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/SeuUsuarioDoGitHub/NomeDoSeuRepositorio.git](https://github.com/SeuUsuarioDoGitHub/NomeDoSeuRepositorio.git)
    cd NomeDoSeuRepositorio
    ```
3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Execute a aplicação:**
    ```bash
    uvicorn main:app --reload
    ```
5.  A API estará disponível em `http://127.0.0.1:8000`. Você pode testar os endpoints acessando `http://127.0.0.1:8000/health` e `http://127.0.0.1:8000/me` no seu navegador ou usando ferramentas como o Postman.

## Link Público da API no Render

Acesse a API publicada no Render através do seguinte link:

[Link da Sua API no Render](https://nome-da-sua-api.onrender.com)