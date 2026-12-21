# Token_Demo_02

Layered FastAPI + SQLAlchemy project scaffold.

## Structure

- `Database/`: database engine, session factory, Base, and `get_db()`
- `Models/`: SQLAlchemy ORM models
- `Schemas/`: Pydantic request/response schemas
- `DAO/`: database access operations
- `Services/`: business logic and transaction handling
- `Exceptions/`: custom exceptions and exception handlers
- `Routers/`: HTTP endpoints
- `main.py`: FastAPI application entry point

## Implementation order

1. Exceptions and exception handlers
2. DAO layer
3. Service layer
4. Router layer
5. Register everything in `main.py`
6. Test the API

This ZIP contains the folder/file scaffold and starter docstrings, not a completed
application implementation. Create your virtual environment locally and install
the dependencies you choose for your project.
