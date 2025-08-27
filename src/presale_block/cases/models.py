from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, relationship, mapped_column
from src.database import Base, int_pk



class Case(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    short_name: Mapped[str]
    full_name: Mapped[str]

    presale_id: Mapped[int] = mapped_column(ForeignKey("presales.id"), nullable=False)
    presale: Mapped['PreSale'] = relationship("PreSale", lazy="raise", back_populates="cases") # type: ignore

    areas: Mapped[list['Area']] = relationship("Area", lazy="raise", back_populates="case") # type: ignore

    sets: Mapped[list['Set']] = relationship("Set", lazy="raise", back_populates="case") # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, short_name={self.short_name!r}, full_name={self.full_name!r})"

