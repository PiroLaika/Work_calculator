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

    characteristic: Mapped['Characteristic'] = relationship("Characteristic", lazy="raise") # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, art={self.art!r}, name={self.name!r}, company_id={self.company_id}, unit_id={self.unit_id}, type_id={self.type_id}, characteristics_id={self.characteristics_id})"


class Characteristic(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]

    DI: Mapped[int]
    DO: Mapped[int]
    AI: Mapped[int]
    AO: Mapped[int]
    RTD: Mapped[int]
    AIR: Mapped[int]
    WT: Mapped[int]
    protocol: Mapped[str]

    PS: Mapped[str]
    U: Mapped[int]
    I: Mapped[int]
    P: Mapped[int]
    type: Mapped[str]


    equipment_id: Mapped[int] = mapped_column(ForeignKey("equipments.id"), nullable=False)

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, DI={self.DI}, DO={self.DO}, AI={self.AI}, AO={self.AO}, RTD={self.RTD}, AIR={self.AIR}, WT={self.WT}, protocol={self.protocol!r}, PS={self.PS!r}, U={self.U}, I={self.I}, P={self.P}, type={self.type!r}, equipment_id={self.equipment_id})"
