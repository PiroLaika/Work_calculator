from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, relationship, mapped_column
from src.database import Base, int_pk



class TypeProperty(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]

    type_id: Mapped[int] = mapped_column(ForeignKey("types.id", ondelete="CASCADE"))
    type: Mapped["Type"] = relationship("Type", lazy="raise", back_populates="type_propertys")  # type: ignore

    property_id: Mapped[int] = mapped_column(ForeignKey("propertys.id", ondelete="CASCADE"))
    property: Mapped["Property"] = relationship("Property", lazy="raise", back_populates="type_propertys")  # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, type_id={self.type_id}, property_id={self.property_id})"

