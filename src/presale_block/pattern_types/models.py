from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.database import Base,int_pk



class PatternType(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    pattern_id: Mapped[int] = mapped_column(ForeignKey("setpatterns.id"))

    type_id: Mapped[int] = mapped_column(ForeignKey("types.id"))
    type: Mapped['Type'] = relationship("Type", lazy="raise") # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, pattern_id={self.pattern_id}, type_id={self.type_id})"
