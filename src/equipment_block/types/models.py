from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, relationship, mapped_column
from src.database import Base, int_pk, str_null_true, str_uniq


class Type(Base):
    __table_args__ = {"extend_existing": True}

    id: Mapped[int_pk]
    name: Mapped[str_uniq]
    description: Mapped[str_null_true]

    equipments: Mapped[list["Equipment"]] = relationship("Equipment", lazy="raise", back_populates="type")  # type: ignore

    group_id: Mapped[int] = mapped_column(ForeignKey("typegroups.id"), nullable=False)
    group: Mapped["TypeGroup"] = relationship("TypeGroup", lazy="raise", back_populates="types")  # type: ignore

    properties: Mapped[list["Property"]] = relationship("Property", lazy="raise", secondary="typepropertys", back_populates="types")  # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, name={self.name!r}, description={self.description!r})"
