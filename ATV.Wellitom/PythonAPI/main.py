from fastapi import FastAPI

# Inicializa a aplicação FastAPI
app = FastAPI()

# Endpoint para verificar o status da aplicação
@app.get("/health")
def health_check():
    return {"status": "A aplicação está funcionando!"}

# Endpoint que retorna suas informações pessoais
@app.get("/me")
def get_personal_info():
    return {
        "nome": "Fábio Leon Barbosa Tavares",
        "email": "leonfabio161@gmail.com",
        "curso": "Sistemas de Informação",
        "github": "Fabio684",
        "cidade": "Juazeiro do Norte",
        "interesses": ["TI", "SI", "Computação", "Programação"]
    }