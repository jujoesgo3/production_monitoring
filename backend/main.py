from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer
from datetime import datetime, timedelta
from typing import List, Optional
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

app = FastAPI(
    title="Sistema de Monitoreo de Producción",
    description="API para el monitoreo en tiempo real de producción industrial",
    version="1.0.0"
)

# Configuración CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especifica los dominios permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modelos de datos (a implementar en database/models.py)
from pydantic import BaseModel

class ProductionData(BaseModel):
    line_id: str
    product_count: int
    timestamp: datetime = datetime.utcnow()
    status: str = "active"
    metadata: Optional[dict] = None

# Rutas de la API
@app.get("/")
async def root():
    return {"message": "Bienvenido al Sistema de Monitoreo de Producción"}

@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.utcnow()}

# Incluir routers adicionales
# from .routers import production, auth
# app.include_router(production.router, prefix="/api/production", tags=["production"])
# app.include_router(auth.router, prefix="/api/auth", tags=["authentication"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
