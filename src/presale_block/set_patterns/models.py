from __future__ import annotations

from sqlalchemy.orm import Mapped, relationship, mapped_column
from sqlalchemy import ForeignKey

from src.database import Base, int_pk, str_null_true



class SetPattern(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    name: Mapped[str]
    description: Mapped[str_null_true]

    set_pattern_types: Mapped[list["SetPatternType"]] = relationship("SetPatternType", lazy="raise")  # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, name={self.name!r}, description={self.description!r})"
    

class SetPatternType(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    quantity: Mapped[int]= mapped_column(nullable=False, default=1, server_default="1")

    pattern_id: Mapped[int] = mapped_column(ForeignKey("setpatterns.id"))
    type_property_id: Mapped[int] = mapped_column(ForeignKey("typepropertys.id"))


    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, pattern_id={self.pattern_id}, type_property_id={self.type_property_id}, quantity={self.quantity})"

    