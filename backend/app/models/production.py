from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database.database import Base

class ProductionLine(Base):
    """
    Modelo que representa una línea de producción en la fábrica.
    """
    __tablename__ = "production_lines"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relación uno a muchos con ProductionData
    production_data = relationship("ProductionData", back_populates="production_line")

class ProductionData(Base):
    """
    Modelo que almacena los datos de producción en tiempo real.
    """
    __tablename__ = "production_data"

    id = Column(Integer, primary_key=True, index=True)
    line_id = Column(String, ForeignKey("production_lines.id"))
    product_count = Column(Integer, nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    status = Column(String, default="active")
    metadata = Column(JSON, nullable=True)  # Para datos adicionales

    # Relación muchos a uno con ProductionLine
    production_line = relationship("ProductionLine", back_populates="production_data")

class User(Base):
    """
    Modelo de usuario para autenticación y autorización.
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    role = Column(String, default="user")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
