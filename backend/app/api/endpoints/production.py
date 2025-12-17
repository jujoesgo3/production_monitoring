from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timedelta

from ....database.database import get_db
from ....models.production import ProductionData, ProductionLine
from ....schemas.production import (
    ProductionDataCreate, ProductionDataInDB,
    ProductionLineCreate, ProductionLineInDB
)

router = APIRouter()

@router.post("/production/", response_model=ProductionDataInDB)
def create_production_data(
    data: ProductionDataCreate,
    db: Session = Depends(get_db)
):
    """
    Registrar un nuevo conteo de producción.
    """
    # Verificar si la línea de producción existe
    db_line = db.query(ProductionLine).filter(ProductionLine.id == data.line_id).first()
    if not db_line:
        raise HTTPException(status_code=404, detail="Línea de producción no encontrada")
    
    # Crear el registro de producción
    db_data = ProductionData(**data.dict())
    db.add(db_data)
    db.commit()
    db.refresh(db_data)
    return db_data

@router.get("/production/", response_model=List[ProductionDataInDB])
def read_production_data(
    line_id: str = None,
    start_time: datetime = None,
    end_time: datetime = None,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Obtener datos de producción con filtros opcionales.
    """
    query = db.query(ProductionData)
    
    if line_id:
        query = query.filter(ProductionData.line_id == line_id)
    if start_time:
        query = query.filter(ProductionData.timestamp >= start_time)
    if end_time:
        query = query.filter(ProductionData.timestamp <= end_time)
    
    return query.order_by(ProductionData.timestamp.desc()).limit(limit).all()

@router.post("/production/lines/", response_model=ProductionLineInDB)
def create_production_line(
    line: ProductionLineCreate,
    db: Session = Depends(get_db)
):
    """
    Crear una nueva línea de producción.
    """
    db_line = ProductionLine(**line.dict())
    db.add(db_line)
    db.commit()
    db.refresh(db_line)
    return db_line

@router.get("/production/lines/", response_model=List[ProductionLineInDB])
def read_production_lines(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Obtener todas las líneas de producción.
    """
    return db.query(ProductionLine).offset(skip).limit(limit).all()

@router.get("/production/summary/")
def get_production_summary(
    line_id: str = None,
    time_window: int = 60,  # minutos
    db: Session = Depends(get_db)
):
    """
    Obtener un resumen de producción para un período de tiempo.
    """
    end_time = datetime.utcnow()
    start_time = end_time - timedelta(minutes=time_window)
    
    query = db.query(
        ProductionData.line_id,
        ProductionLine.name,
        func.sum(ProductionData.product_count).label("total_products"),
        func.count(ProductionData.id).label("record_count")
    ).join(ProductionLine)
    
    if line_id:
        query = query.filter(ProductionData.line_id == line_id)
    
    query = query.filter(
        ProductionData.timestamp >= start_time,
        ProductionData.timestamp <= end_time
    ).group_by(ProductionData.line_id, ProductionLine.name)
    
    return query.all()
