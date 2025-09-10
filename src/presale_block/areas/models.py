from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, relationship, mapped_column
from src.database import Base, int_pk, str_null_true


class Area(Base):
    __table_args__ = {"extend_existing": True}

    id: Mapped[int_pk]
    name: Mapped[str]
    pos_name: Mapped[str_null_true]
    description: Mapped[str_null_true]

    path: Mapped[str] = mapped_column(default="")
    parent_id: Mapped[int] = mapped_column(ForeignKey("areas.id"), nullable=True)
    parent: Mapped["Area | None"] = relationship("Area", remote_side="Area.id", foreign_keys=[parent_id], back_populates="childrens", lazy="raise")  # type: ignore

    childrens: Mapped[list["Area"]] = relationship("Area", back_populates="parent", lazy="raise")  # type: ignore

    case_id: Mapped[int] = mapped_column(ForeignKey("cases.id"), nullable=True)
    case: Mapped["Case"] = relationship("Case", lazy="raise", back_populates="areas")  # type: ignore

    sets: Mapped[list["Set"]] = relationship("Set", lazy="raise", back_populates="area")  # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, name={self.name!r}, pos_name={self.pos_name!r}, description={self.description!r}, case_id={self.case_id}, parent_id={self.parent_id})"

