from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, relationship, mapped_column
from src.database import Base, int_pk, str_null_true



class Equipment(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    art: Mapped[str]
    name: Mapped[str]

    company_id: Mapped[int] = mapped_column(ForeignKey("companys.id"), nullable=False)
    company: Mapped['Company'] = relationship("Company", lazy="raise", back_populates="equipments") # type: ignore
    
    unit_id: Mapped[int] = mapped_column(ForeignKey("units.id"), nullable=False)
    unit: Mapped['Unit'] = relationship("Unit", lazy="raise") # type: ignore

    type_id: Mapped[int] = mapped_column(ForeignKey("types.id"), nullable=False)
    type: Mapped['Type'] = relationship("Type", lazy="raise", back_populates="equipments") # type: ignore

    characteristics_id: Mapped[int] = mapped_column(ForeignKey("characteristics.id"), nullable=True)
    characteristic: Mapped['Characteristics'] = relationship("Characteristics", lazy="raise") # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, art={self.art!r}, name={self.name!r}, company_id={self.company_id}, unit_id={self.unit_id}, type_id={self.type_id}, characteristics_id={self.characteristics_id})"
