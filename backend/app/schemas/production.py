from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Dict, Any

class ProductionDataBase(BaseModel):
    line_id: str
    product_count: int
    timestamp: Optional[datetime] = None
    status: Optional[str] = "active"
    metadata: Optional[Dict[str, Any]] = None

class ProductionDataCreate(ProductionDataBase):
    pass

class ProductionDataUpdate(BaseModel):
    product_count: Optional[int] = None
    status: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None

class ProductionDataInDB(ProductionDataBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class ProductionLineBase(BaseModel):
    id: str
    name: str
    description: Optional[str] = None

class ProductionLineCreate(ProductionLineBase):
    pass

class ProductionLineUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None

class ProductionLineInDB(ProductionLineBase):
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
