from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, relationship, mapped_column
from src.database import Base, int_pk, str_null_true



class PreSale(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    name: Mapped[str]
    description: Mapped[str_null_true]
    cases: Mapped[list['Case']] = relationship("Case", lazy="raise", back_populates="presale") # type: ignore

    preset_id: Mapped[int] = mapped_column(ForeignKey("presets.id"), nullable=False)
    preset: Mapped['PreSale'] = relationship("PreSet", lazy="raise", back_populates="presets") # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, name={self.name!r}, description={self.description!r}, preset_id={self.preset_id})"
