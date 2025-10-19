"""
Configuração do banco de dados PostgreSQL com SQLAlchemy assíncrono
"""
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
from typing import AsyncGenerator
import os

# URL de conexão com o banco de dados
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+asyncpg://postgres:postgres@db:5432/iot_platform"
)

# Engine assíncrono para alta performance
engine = create_async_engine(
    DATABASE_URL,
    echo=False,  # Mudar para True para debug SQL
    pool_size=20,  # Pool de conexões para alta concorrência
    max_overflow=40,
    pool_pre_ping=True,  # Verificar conexões antes de usar
    pool_recycle=3600,  # Reciclar conexões a cada hora
)

# Session factory assíncrona
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)

# Base para modelos SQLAlchemy
Base = declarative_base()


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """
    Dependency para obter sessão do banco de dados
    
    Gerencia automaticamente o ciclo de vida da sessão
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


# Alias para compatibilidade
SessionLocal = AsyncSession

