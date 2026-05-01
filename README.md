# 🛒 API REST de Inventario — FastAPI

API REST completa para gestión de inventario de productos, desarrollada con FastAPI y SQLAlchemy.

## Tecnologías
- Python 3.14 + FastAPI
- SQLAlchemy + SQLite
- Uvicorn
- Pydantic v2

## Endpoints
| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | /productos | Listar todos los productos |
| GET | /productos/{id} | Obtener un producto |
| POST | /productos | Crear producto |
| PUT | /productos/{id} | Actualizar producto |
| DELETE | /productos/{id} | Eliminar producto |

## Instalación local
```bash
git clone https://github.com/Luisbravo-TI/api-inventario.git
cd api-inventario
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Documentación interactiva: http://127.0.0.1:8000/docs

## Autor
**Luis Fernando Bravo** — [GitHub](https://github.com/Luisbravo-TI)