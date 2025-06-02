from __future__ import annotations

from sqlalchemy import text
from sqlalchemy.orm import Mapped
from src.database import Base, int_pk, str_uniq



class Unit(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]    
    short_name: Mapped[str_uniq]
    full_name: Mapped[str_uniq]

           
    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, short_name={self.short_name!r}, full_name={self.full_name!r})"
