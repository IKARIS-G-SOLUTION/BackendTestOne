from fastapi import FastAPI
from app.routes import api_router

app = FastAPI()

# Registrar los routers
app.include_router(api_router)

# Endpoint de prueba http://127.0.0.1:8000/
@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido a la API"}