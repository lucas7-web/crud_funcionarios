from datetime import datetime
from crud.db import db
from flask_login import UserMixin
import hashlib

class Funcionarios(db.Model):
    __tablename__ = 'Funcionarios'
    
    id = db.Column(db.Integer, autoincrement=True, primary_key=True)
    cpf = db.Column(db.String(), nullable=False, unique=True)
    nome_completo = db.Column(db.String(50), nullable=False)
    data_nascimento = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    sexo = db.Column(db.String(10), nullable=False)
    telefone = db.Column(db.String(15), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    funcao = db.Column(db.String(100), nullable=False)
    departamento = db.Column(db.String(100), nullable=False)
    data_emissao = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    contrato = db.Column(db.String(100), nullable=False)
    salario = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(10), nullable=False)
    foto = db.Column(db.String(100))

    def __repr__(self):
        return f"<funcionarios {self.nome_completo}>"

class Usuario(UserMixin,db.Model):
    __tablename__ = 'Usuario'

    id = db.Column(db.Integer, autoincrement=True, primary_key=True)
    nome_usuario = db.Column(db.String(50), nullable=False)
    email_usuario = db.Column(db.String(100), nullable=False, unique=True)
    senha_usuario = db.Column(db.String(100), nullable=False)


def hash(txt):
    hash_obj = hashlib.sha256(txt.encode('utf-8'))
    return hash_obj.hexdigest()

def __repr__(self):
    return f"<funcionarios {self.email_usuario}>"