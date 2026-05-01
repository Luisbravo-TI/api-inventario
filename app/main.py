from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routes import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Inventario",
    description="API REST para gestion de inventario de productos. Desarrollado por Luis Fernando Bravo.",
    version="1.0.0",
    contact={
        "name": "Luis Fernando Bravo",
        "url": "https://github.com/Luisbravo-TI",
    }
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

@app.get("/")
def root():
    return {
        "mensaje": "API de Inventario funcionando",
        "version": "1.0.0",
        "docs": "/docs",
        "autor": "Luis Fernando Bravo - github.com/Luisbravo-TI"
    }