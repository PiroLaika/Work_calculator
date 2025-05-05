from __future__ import annotations

from sqlalchemy import text
from sqlalchemy.orm import Mapped, relationship
from src.database import Base, int_pk, str_null_true



class PreSale(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    presale_name: Mapped[str]
    presale_description: Mapped[str_null_true]
    
    cases: Mapped[list['Case']] = relationship("Case", back_populates="presale") # type: ignore



    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, presale_name={self.presale_name!r})"
