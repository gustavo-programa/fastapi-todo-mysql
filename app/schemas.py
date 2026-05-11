from pydantic import BaseModel, EmailStr
from typing import Optional

# --- ESQUEMAS DE USUÁRIO ---
# O que é comum ao criar e ao ler um usuário
class UserBase(BaseModel):
    email: EmailStr

# O que recebemos no cadastro (Email + Senha)
class UserCreate(UserBase):
    password: str

# O que a API devolve (Não devolvemos a senha por segurança!)
class UserOut(UserBase):
    id: int

    class Config:
        from_attributes = True # Permite que o Pydantic leia dados do banco (SQLAlchemy)

# --- ESQUEMAS DE TAREFA ---
# Campos básicos de uma tarefa
class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None

# O que recebemos ao criar uma tarefa
class TaskCreate(TaskBase):
    pass

# O que a API devolve ao listar tarefas
class TaskOut(TaskBase):
    id: int
    completed: bool
    owner_id: int # ID do dono da tarefa

    class Config:
        from_attributes = True

# --- ESQUEMAS DE SEGURANÇA (TOKEN) ---
# O que a API devolve quando o login dá certo
class Token(BaseModel):
    access_token: str
    token_type: str

# O que guardamos dentro do Token
class TokenData(BaseModel):
    email: Optional[str] = None