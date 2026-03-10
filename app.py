from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
    return {"status": "Seguro", "mensaje": "Infraestructura Proteguida"}
