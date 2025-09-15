# fastAPI-learning

## Setup Up
1. Create and activate a virtual environment
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
2. Install FastAPI and Uvicorn
   ```bash
   pip install fastapi uvicorn
   ```

   Or use the provided `requirements.txt` file:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the FastAPI application
   ```bash
   uvicorn 01_Lesson.main:api --reload
   ```  
    -- Use of main:api where api is the instance of FastAPI class in main.py file.
    -- The --reload flag is used for development purposes to auto-reload the server on code changes.

4. @api.get("/") is a decorator that defines a GET endpoint at the root URL ("/"). When this endpoint is accessed, the greet function is called, which returns a JSON response with a greeting message.
5. Open your browser and navigate to `http://localhost:8000/` to see the greeting message.  
6. You can also access the automatic interactive API documentation provided by FastAPI at `http://localhost:8000/docs` or `http://localhost:8000/redoc`.

## SQLAlchemy Overview
SQLAlchemy is a SQL toolkit and Object-Relational Mapping (ORM) library for Python. It provides a full suite of well-known enterprise-level persistence patterns, designed for efficient and high-performing database access. SQLAlchemy allows developers to work with databases in a more Pythonic way by mapping database tables to Python classes.

## SQLAlchemy Models
In SQLAlchemy, you define your database schema as Python classes. Each class corresponds to a table in the database, and each attribute of the class corresponds to a column in the table. SQLAlchemy provides a powerful ORM that allows you to interact with the database using these Python objects.

## SQLAlchemy Setup
1. Install SQLAlchemy and a database driver (e.g., SQLite, PostgreSQL)
    ```bash
    pip install sqlalchemy databases[sqlite]  # For SQLite
    # or for PostgreSQL
    pip install sqlalchemy databases[postgresql] asyncpg
    ```
2. Create a database connection and define models in `database.py` and `models.py`
3. Use the database session in your FastAPI routes to interact with the database
4. Example of a simple CRUD operation in FastAPI using SQLAlchemy
   ```python
   from fastapi import FastAPI, Depends, HTTPException
   from sqlalchemy.orm import Session
   from . import models, schemas, database  
    from .database import SessionLocal, engine
    models.Base.metadata.create_all(bind=engine)
    app = FastAPI()
    def get_db():
         db = SessionLocal()
         try:
              yield db
         finally:
              db.close()    
    @app.post("/items/", response_model=schemas.Item)
    def create_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
         db_item = models.Item(**item.dict())
         db.add(db_item)
         db.commit()
         db.refresh(db_item)
         return db_item     
    ```
5. Run the FastAPI application and test the CRUD endpoints using the interactive API docs or tools like Postman.    


## Action - Lesson 02
1. Model Building
2. API Creation
3. Streamlit Frontend


