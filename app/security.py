import bcrypt
from datetime import datetime, timedelta
from typing import Optional
from jose import jwt

# Configurações do Token JWT (Pode manter as mesmas)
SECRET_KEY = "sua_chave_secreta_muito_segura"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# FUNÇÃO PARA CRIPTOGRAFAR A SENHA
def get_password_hash(password: str) -> str:
    # Transforma a senha em bytes, gera um 'salt' e cria o hash
    pwd_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(pwd_bytes, salt)
    # Retorna como string para salvar no banco
    return hashed_password.decode('utf-8')

# FUNÇÃO PARA VERIFICAR SE A SENHA ESTÁ CORRETA
def verify_password(plain_password: str, hashed_password: str) -> bool:
    # Compara a senha digitada com o hash salvo no banco
    password_byte = plain_password.encode('utf-8')
    hashed_byte = hashed_password.encode('utf-8')
    return bcrypt.checkpw(password_byte, hashed_byte)

# FUNÇÃO PARA CRIAR O TOKEN JWT (Permanece igual)
def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt