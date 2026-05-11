from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# URL para MySQL: mysql+mysqlconnector://usuario:senha@host/nome_do_banco
SQLALCHEMY_DATABASE_URL = "mysql+mysqlconnector://root:root@127.0.0.1:3306/todo_db"

# O MySQL lida com conexões de forma um pouco diferente, então o engine é simples
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()