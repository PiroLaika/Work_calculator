from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from src.database import Base, int_pk



class PatternType(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    quantity: Mapped[int]= mapped_column(nullable=False, default=1, server_default="1")

    pattern_id: Mapped[int] = mapped_column(ForeignKey("setpatterns.id"))
    type_property_id: Mapped[int] = mapped_column(ForeignKey("typepropertys.id"))


    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, pattern_id={self.pattern_id}, type_property_id={self.type_property_id}, quantity={self.quantity})"
