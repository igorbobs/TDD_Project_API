from fastapi import FastAPI, HTTPException, Depends, status
from typing import List, Optional
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo.errors import DuplicateKeyError
from bson import ObjectId
from contextlib import asynccontextmanager

from . import models, schemas
from .database import database

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    yield
    # Shutdown
    if database.client:
        database.client.close()

app = FastAPI(lifespan=lifespan)

async def get_database():
    return database

@app.post("/categorias/", response_model=schemas.CategoriaOut)
async def create_categoria(categoria: schemas.CategoriaIn, db: AsyncIOMotorClient = Depends(get_database)):
    try:
        result = await db.categorias.insert_one(categoria.model_dump(by_alias=True))
        new_categoria = await db.categorias.find_one({"_id": result.inserted_id})
        if new_categoria:
            new_categoria["_id"] = str(new_categoria["_id"])
            return schemas.CategoriaOut(**new_categoria)
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoria não encontrada após a criação")
    except DuplicateKeyError:
        raise HTTPException(status_code=status.HTTP_303_SEE_OTHER, detail="Já existe uma categoria com o nome: " + categoria.nome)

@app.get("/categorias/", response_model=List[schemas.CategoriaOut])
async def read_categorias(skip: int = 0, limit: int = 100, db: AsyncIOMotorClient = Depends(get_database)):
    categorias = await db.categorias.find().skip(skip).limit(limit).to_list(length=limit)
    for cat in categorias:
        cat["_id"] = str(cat["_id"])
    return [schemas.CategoriaOut(**cat) for cat in categorias]

@app.post("/centros_treinamento/", response_model=schemas.CentroTreinamentoOut)
async def create_centro_treinamento(centro_treinamento: schemas.CentroTreinamentoIn, db: AsyncIOMotorClient = Depends(get_database)):
    try:
        result = await db.centros_treinamento.insert_one(centro_treinamento.model_dump(by_alias=True))
        new_centro_treinamento = await db.centros_treinamento.find_one({"_id": result.inserted_id})
        if new_centro_treinamento:
            new_centro_treinamento["_id"] = str(new_centro_treinamento["_id"])
            return schemas.CentroTreinamentoOut(**new_centro_treinamento)
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Centro de treinamento não encontrado após a criação")
    except DuplicateKeyError:
        raise HTTPException(status_code=status.HTTP_303_SEE_OTHER, detail="Já existe um centro de treinamento com o nome: " + centro_treinamento.nome)

@app.get("/centros_treinamento/", response_model=List[schemas.CentroTreinamentoOut])
async def read_centros_treinamento(skip: int = 0, limit: int = 100, db: AsyncIOMotorClient = Depends(get_database)):
    centros_treinamento = await db.centros_treinamento.find().skip(skip).limit(limit).to_list(length=limit)
    for ct in centros_treinamento:
        ct["_id"] = str(ct["_id"])
    return [schemas.CentroTreinamentoOut(**ct) for ct in centros_treinamento]

@app.post("/atletas/", response_model=schemas.AtletaOut)
async def create_atleta(atleta: schemas.AtletaIn, db: AsyncIOMotorClient = Depends(get_database)):
    try:
        result = await db.atletas.insert_one(atleta.model_dump(by_alias=True))
        new_atleta = await db.atletas.find_one({"_id": result.inserted_id})
        if new_atleta:
            new_atleta["_id"] = str(new_atleta["_id"])
            return schemas.AtletaOut(**new_atleta)
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Atleta não encontrado após a criação")
    except DuplicateKeyError:
        raise HTTPException(status_code=status.HTTP_303_SEE_OTHER, detail="Já existe um atleta cadastrado com o cpf: " + atleta.cpf)

@app.get("/atletas/", response_model=List[schemas.AtletaOut])
async def read_atletas(
    nome: Optional[str] = None,
    cpf: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: AsyncIOMotorClient = Depends(get_database)
):
    query = {}
    if nome:
        query["nome"] = nome
    if cpf:
        query["cpf"] = cpf
    
    atletas = await db.atletas.find(query).skip(skip).limit(limit).to_list(length=limit)
    for atleta in atletas:
        atleta["_id"] = str(atleta["_id"])
    return [schemas.AtletaOut(**atleta) for atleta in atletas]


