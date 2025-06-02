from __future__ import annotations

from sqlalchemy import text
from sqlalchemy.orm import Mapped, relationship
from src.database import Base, int_pk, str_null_true, str_uniq



class Property(Base):

    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    name: Mapped[str_uniq]
    description: Mapped[str_null_true]
    
    types: Mapped[list['Type']] = relationship('Type', lazy="raise", secondary="typepropertys", back_populates="properties")# type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, name={self.name!r}, description={self.description!r})"
