from __future__ import annotations

from sqlalchemy import text
from sqlalchemy.orm import Mapped, relationship
from src.database import Base, int_pk, str_null_true, str_uniq



class Company(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]    
    short_name: Mapped[str_uniq]
    full_name: Mapped[str_uniq]
    description: Mapped[str_null_true]

    equipments: Mapped[list['Equipment']] = relationship("Equipment", lazy="raise", back_populates="company", cascade="all, delete-orphan") # type: ignore

        
    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, short_name={self.short_name!r}, full_name={self.full_name!r}, description={self.description!r})"
