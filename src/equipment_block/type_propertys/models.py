from __future__ import annotations

from sqlalchemy import ForeignKey, Table, Column, String
from sqlalchemy.orm import Mapped, mapped_column
from src.database import Base, int_pk, str_null_true



class TypeProperty(Base):
    __tablename__ = "typepropertys"
    __table_args__ = {'extend_existing': True}

    type_id: Mapped[int] = mapped_column(ForeignKey("types.id"), primary_key=True)
    property_id: Mapped[int] = mapped_column(ForeignKey("propertys.id"), primary_key=True)
    value: Mapped[str]

    def __repr__(self):
        return f"{self.__class__.__name__}(type_id={self.type_id}, property_id={self.property_id}, value={self.value!r})"
