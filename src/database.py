from datetime import datetime
from typing import Annotated

from sqlalchemy import func, event
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncAttrs, AsyncSession
from sqlalchemy.orm import DeclarativeBase, declared_attr, Mapped, mapped_column, Session

from src.config import get_db_url

DATABASE_URL = get_db_url()


engine = create_async_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_size=20,
    max_overflow=10,
    echo_pool=True  
)

async_session_maker = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
    autoflush=False,
    class_=AsyncSession,
    future=True,
    enable_baked_queries=False,
    twophase=False 
)

int_pk = Annotated[int, mapped_column(primary_key=True, autoincrement=True)]
created_at = Annotated[datetime, mapped_column(server_default=func.now(), nullable=False)]
updated_at = Annotated[datetime, mapped_column(
    server_default=func.now(),
    onupdate=func.now(),
    nullable=False
)]
str_uniq = Annotated[str, mapped_column(unique=True, index=True, nullable=False)]
str_null_true = Annotated[str, mapped_column(nullable=True, default=None)]


class Base(AsyncAttrs, DeclarativeBase):
    __abstract__ = True    
    __mapper_args__ = {
        "always_refresh": False,       # Запрет авто-обновления
        "passive_updates": True        # Оптимизация для UPDATE
    }

    @declared_attr.directive
    def __tablename__(cls) -> str:
        return f"{cls.__name__.lower()}s"

    created_at: Mapped[created_at]
    updated_at: Mapped[updated_at]

    def __repr__(self):
        return f"<{self.__class__.__name__}(id={getattr(self, 'id', None)})>"


@event.listens_for(Session, "do_orm_execute")
def block_lazy_loading(execute_state):
    if execute_state.is_relationship_load:
        from sqlalchemy.exc import InvalidRequestError
        raise InvalidRequestError(
            "Ленивая загрузка отношений запрещена."
        )