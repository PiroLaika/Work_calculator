from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, relationship, mapped_column
from src.database import Base, int_pk, str_null_true, str_uniq


class Type(Base):
    __table_args__ = {"extend_existing": True}

    id: Mapped[int_pk]
    name: Mapped[str_uniq]
    description: Mapped[str_null_true]

    group_id: Mapped[int] = mapped_column(ForeignKey("typegroups.id", ondelete="CASCADE"), nullable=False)
    group: Mapped["TypeGroup"] = relationship("TypeGroup", lazy="raise", back_populates="types")  # type: ignore

    type_propertys: Mapped[list["TypeProperty"]] = relationship("TypeProperty", lazy="raise", back_populates="type", cascade="all, delete-orphan")  # type: ignore

    equipments: Mapped[list["Equipment"]] = relationship("Equipment", lazy="raise", back_populates="type", cascade="all, delete-orphan")  # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, name={self.name!r}, description={self.description!r})"