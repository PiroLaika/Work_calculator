from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, relationship, mapped_column
from src.database import Base, int_pk, str_null_true, int_null_true



class Equipment(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]
    art: Mapped[str]
    name: Mapped[str]

    popularity: Mapped[int] = mapped_column(default=0, nullable=False)

    company_id: Mapped[int] = mapped_column(ForeignKey("companys.id", ondelete="CASCADE"), nullable=False)
    company: Mapped['Company'] = relationship("Company", lazy="raise", back_populates="equipments") # type: ignore
    
    unit_id: Mapped[int] = mapped_column(ForeignKey("units.id", ondelete="CASCADE"), nullable=False)
    unit: Mapped['Unit'] = relationship("Unit", lazy="raise") # type: ignore

    type_id: Mapped[int] = mapped_column(ForeignKey("types.id", ondelete="CASCADE"), nullable=False)
    type: Mapped['Type'] = relationship("Type", lazy="raise", back_populates="equipments") # type: ignore
   
    characteristic: Mapped['Characteristic'] = relationship("Characteristic", lazy="raise", cascade="all, delete-orphan") # type: ignore

    propertys: Mapped['EquipmentProperty'] = relationship('EquipmentProperty', lazy="raise", cascade="all, delete-orphan") # type: ignore

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, art={self.art!r}, name={self.name!r}, company_id={self.company_id}, unit_id={self.unit_id}, type_id={self.type_id})"


class Characteristic(Base):
    __table_args__ = {'extend_existing': True}

    id: Mapped[int_pk]

    DI: Mapped[int_null_true]
    DO: Mapped[int_null_true]
    AI: Mapped[int_null_true]
    AO: Mapped[int_null_true]
    RTD: Mapped[int_null_true]
    AIR: Mapped[int_null_true]
    WT: Mapped[int_null_true]
    protocol: Mapped[str_null_true]

    PS: Mapped[str_null_true]
    U: Mapped[int_null_true]
    I: Mapped[int_null_true]
    P: Mapped[int_null_true]
    type: Mapped[str_null_true]

    equipment_id: Mapped[int] = mapped_column(ForeignKey("equipments.id", ondelete='CASCADE'), nullable=False, unique=True)

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, DI={self.DI}, DO={self.DO}, AI={self.AI}, AO={self.AO}, RTD={self.RTD}, AIR={self.AIR}, WT={self.WT}, protocol={self.protocol!r}, PS={self.PS!r}, U={self.U}, I={self.I}, P={self.P}, type={self.type!r}, equipments_id={self.equipment_id})"
