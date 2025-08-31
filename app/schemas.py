from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from bson import ObjectId

class AtletaIn(BaseModel):
    nome: str
    cpf: str
    idade: Optional[int] = None
    peso: Optional[float] = None
    altura: Optional[float] = None
    sexo: Optional[str] = None
    categoria: str
    centro_treinamento: str

class AtletaOut(AtletaIn):
    id: str = Field(alias="_id")
    created_at: datetime

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str, datetime: lambda dt: dt.isoformat()}

class CategoriaIn(BaseModel):
    nome: str

class CategoriaOut(CategoriaIn):
    id: str = Field(alias="_id")

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

class CentroTreinamentoIn(BaseModel):
    nome: str
    endereco: str
    proprietario: str

class CentroTreinamentoOut(CentroTreinamentoIn):
    id: str = Field(alias="_id")

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}


